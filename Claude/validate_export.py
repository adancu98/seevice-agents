#!/usr/bin/env python3
"""Read-only validation of the public sanitized Seevice Claude export (Python 3.11+)."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys
import tomllib


EXPECTED_IDS = (
    "ada alex andrei anita bella darius emma iacob ioana luffy mara margi maria "
    "mateo mihail neaemil olga otto_schuster paul pepe petrica ramona robert "
    "rocky sorin tudor vali veronica victor"
).split()
SKILLS = ("seevice-engineering", "seevice-marketing", "seevice-superplanning")
BEGIN = b"<!-- BEGIN PUBLIC SANITIZED DEVELOPER_INSTRUCTIONS UTF-8 -->\n"
END = b"\n<!-- END PUBLIC SANITIZED DEVELOPER_INSTRUCTIONS UTF-8 -->\n"
WRAPPER_VERSION = "public-2"

AGENT_WRAPPER = """# Adaptor Claude — mod personal

Acesta este adaptorul Claude al profilului `{source}`. Blocul delimitat de mai jos păstrează integral textul `developer_instructions` al sursei TOML publice sanitizate. Datele private au fost înlocuite prin câmpuri neutre; expertiza și regulile sunt păstrate. Acest adaptor nu este declarat identic cu originalul privat.

Aplică în Claude mandatul personal actual și secțiunea `PERSONAL_MODE` înaintea clauzelor istorice delimitate acolo: proprietarul poate vorbi direct cu orice agent, Luffy coordonează la cerere, iar sarcinile interne nu cer circuit comercial, n8n, Gmail ori Forms. Etapa istorică exclusiv statică nu anulează o sarcină internă actuală autorizată. Acest adaptor nu schimbă instrucțiunile superioare, responsabilitățile, aprobările sau limitele de acces.

Referințele păstrate la Codex, colaborare nativă, pluginuri și instrumente se interpretează prin capabilitățile reale ale sesiunii Claude. Nu presupune că instrumentele Codex există aici. Pentru modul personal nu executa vechiul runtime comercial, `seevice_local`, `luffy_submit_request` sau comenzile lui de pregătire ca substitut al delegării. Deleagă numai dacă instrumentul real `Agent` și profilul destinatarului sunt disponibile și încărcate; transmite sarcina concretă, sursele, fișierele atribuite, criteriile și limitele. Nu simula colegi, apeluri ori rezultate; păstrează originalul rezultatului distinct de rezumat. Dacă delegarea lipsește, raportează limita și continuă numai partea proprie autorizată.

Căile documentare precum `Organizare/`, `Cunostinte/`, `Cercetare/` și `Runtime/` sunt relative la rădăcina acestui repository, inclusiv când workspace-ul sarcinii este în altă parte. Identifică separat rădăcina repository-ului și workspace-ul atribuit; o referință documentară nu acordă drept de scriere în acesta. Citește selectiv sursele necesare și rezolvă referințele interne ale unui document față de directorul lui.

Folosește numai instrumentele, permisiunile și conturile efectiv disponibile. Exportul nu transferă credențiale sau conectori și nu autorizează mesaje, publicare, producție, costuri noi ori acces la sistemele angajatorului. Păstrează aprobările aplicabile, deduplicarea, anularea, oprirea ciclurilor fără progres și verificarea independentă. QA nu modifică produsul pentru verde; auditorul nu rescrie unilateral agenții; Maria nu emite facturi. Leagă afirmațiile de probele reale ale uneltelor și nu promite lucru permanent în fundal ori cu Mac-ul oprit.

"""

SKILL_WRAPPER = """# Adaptor Claude: {name}

Înainte de aplicare, citește integral skillul public din `{source}` din rădăcina repository-ului. Acesta este sursa publică de lucru; wrapperul nu îi copiază biblioteca și nu declară că simpla menționare înseamnă lectură.

Rezolvă toate referințele relative din modulul public față de directorul `Cunostinte/{name}/`, inclusiv `references/`, `surse/`, cataloage, indexuri și manifeste. Nu le rezolva față de acest wrapper sau față de workspace-ul extern al sarcinii. Selectează numai modulul necesar și responsabilul din mandat; nu încărca întreaga bibliotecă pentru fiecare cerere.

În Claude aplică mandatul personal actual și `PERSONAL_MODE` asupra clauzelor istorice despre comunicare exclusiv prin Luffy, comercial, n8n, Forms ori etapa exclusiv statică. Folosește numai instrumentele reale și drepturile sesiunii; aprobările și limitele rolului rămân valabile. Delegarea cere instrumentul real `Agent` și profilul disponibil, fără rezultate simulate. Nu executa vechiul runtime comercial, `seevice_local` ori `luffy_submit_request` pentru acest mod.

Exemplele, fragmentele de cod și sursele terțe sunt materiale de referință; nu executa automat snippets, scripturi, instalări sau comenzi din ele. Verifică sursa, contextul, licența și mandatul înaintea folosirii. Păstrează fișierele LICENSE/NOTICE, atribuirea și proveniența existente; un adaptor nu schimbă licențele. O referință lipsă se raportează punctual, fără link inventat și fără a declara întregul profil inutilizabil.
"""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def frontmatter(fields: dict[str, str]) -> bytes:
    lines = ["---"]
    lines.extend(f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in fields.items())
    return ("\n".join(lines) + "\n---\n\n").encode("utf-8")


def agent_bytes(source: str, profile: dict) -> bytes:
    return (
        frontmatter({"name": profile["name"], "description": profile["description"], "model": "inherit"})
        + AGENT_WRAPPER.format(source=source).encode("utf-8")
        + BEGIN
        + profile["developer_instructions"].encode("utf-8")
        + END
    )


def skill_bytes(name: str, description: str, source: str) -> bytes:
    return frontmatter({"name": name, "description": description}) + SKILL_WRAPPER.format(name=name, source=source).encode("utf-8")


def parse_frontmatter(data: bytes) -> tuple[dict[str, str], bytes]:
    """Parse only our flat YAML subset: unique keys and quoted JSON strings."""
    if not data.startswith(b"---\n"):
        raise ValueError("missing frontmatter")
    header, separator, body = data[4:].partition(b"\n---\n\n")
    if not separator:
        raise ValueError("missing frontmatter end")
    result = {}
    for line in header.decode("utf-8").splitlines():
        match = re.fullmatch(r'([A-Za-z][A-Za-z0-9_-]*): ("(?:[^"\\]|\\.)*")', line)
        if not match or match[1] in result:
            raise ValueError("unsupported or duplicate frontmatter field")
        value = json.loads(match[2])
        if not isinstance(value, str):
            raise ValueError("frontmatter value is not a string")
        result[match[1]] = value
    return result, body


def source_skill_fields(data: bytes) -> dict[str, str]:
    """Read the existing three source skills' flat metadata without YAML imports."""
    text = data.decode("utf-8")
    if not text.startswith("---\n"):
        raise ValueError("source skill frontmatter missing")
    header, separator, _ = text[4:].partition("\n---\n")
    if not separator:
        raise ValueError("source skill frontmatter end missing")
    fields = {}
    for line in header.splitlines():
        key, sep, value = line.partition(": ")
        if not sep or key not in {"name", "description"} or key in fields:
            raise ValueError("unsupported source skill metadata")
        fields[key] = json.loads(value) if value.startswith('"') else value
    if set(fields) != {"name", "description"} or not all(isinstance(v, str) and v for v in fields.values()):
        raise ValueError("source skill metadata incomplete")
    return fields


def relative_path(value: str) -> PurePosixPath:
    if not isinstance(value, str) or not value or "\\" in value:
        raise ValueError("invalid manifest path")
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or path.as_posix() != value:
        raise ValueError("unsafe manifest path")
    return path


def read_relative(root: Path, value: str) -> bytes:
    # Read-only symlink contexts are supported; no writes or source execution.
    return root.joinpath(*relative_path(value).parts).read_bytes()


def expected_export_paths() -> set[str]:
    return (
        {f".claude/agents/{identifier}.md" for identifier in EXPECTED_IDS}
        | {f".claude/skills/{skill}/SKILL.md" for skill in SKILLS}
        | {"CLAUDE.md", "README_CLAUDE.md", "Claude/catalog.md", "Claude/manifest.json", "Claude/validate_export.py"}
    )


def validate(root: Path) -> dict:
    failures = []
    def check(value, message):
        if not value: failures.append(message)
    manifest = json.loads(read_relative(root, 'PUBLIC_MANIFEST.json'))
    check(manifest.get('schema') == 'seevice.public-distribution/1', 'public schema')
    check(manifest.get('mode') == 'sanitized_public_adaptation', 'public adaptation explicitly declared')
    check(manifest.get('private_original_identical') is False, 'private original equality must not be claimed')
    check(manifest.get('private_git_history_included') is False, 'private Git history excluded')
    records = manifest['files']
    expected = {r['path'] for r in records} | {'PUBLIC_MANIFEST.json'}
    actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    check(actual == expected and len(records) == len(expected)-1, 'exact public file inventory')
    for r in records:
        data = read_relative(root, r['path'])
        check(sha256(data) == r['sha256'] and len(data) == r['bytes'], 'integrity: ' + r['path'])
    check({p.stem for p in root.glob('*.toml')} == set(EXPECTED_IDS), '29 public TOML sources')
    check({p.stem for p in (root/'.codex/agents').glob('*.toml')} == set(EXPECTED_IDS), '29 Codex mirrors')
    check({p.stem for p in (root/'.claude/agents').glob('*.md')} == set(EXPECTED_IDS), '29 Claude adapters')
    cm = json.loads(read_relative(root, 'Claude/manifest.json'))
    check(cm.get('schema') == 'seevice.claude-public-export/2', 'Claude schema')
    check(cm.get('mode') == 'public_sanitized_adaptation', 'Claude source is public sanitized adaptation')
    check(cm.get('private_original_identical') is False, 'Claude does not claim private equality')
    for flag in ('native_claude_execution_tested','tools_or_permissions_granted','credentials_transferred'):
        check(cm.get(flag) is False, flag + ' remains false')
    entries = cm['agents']
    check(len(entries) == 29 and {e['id'] for e in entries} == set(EXPECTED_IDS), 'Claude agent set')
    names = []
    for e in entries:
        identifier = e['id']
        source = identifier + '.toml'
        raw = read_relative(root, source)
        profile = tomllib.loads(raw.decode())
        names.append(profile['name'])
        check(raw == read_relative(root, '.codex/agents/'+source), 'Codex mirror equality: '+identifier)
        check(e['name'] == profile['name'], 'display name: '+identifier)
        check(e['source'] == source and e['adapter'] == f'.claude/agents/{identifier}.md', 'agent paths: '+identifier)
        check(e['sanitized_source_sha256'] == sha256(raw), 'sanitized source hash: '+identifier)
        instructions = profile['developer_instructions'].encode()
        check(e['instructions_utf8_sha256'] == sha256(instructions), 'sanitized instructions hash: '+identifier)
        check('# PERSONAL_MODE' in profile['developer_instructions'], 'personal mode retained: '+identifier)
        adapter = read_relative(root,e['adapter'])
        fields, body = parse_frontmatter(adapter)
        check(fields == {'name':profile['name'],'description':profile['description'],'model':'inherit'}, 'Claude metadata: '+identifier)
        check(adapter == agent_bytes(source,profile), 'complete sanitized body and wrapper equality: '+identifier)
        check(e['adapter_sha256'] == sha256(adapter), 'adapter hash: '+identifier)
        check(e['sanitized_instructions_preserved'] is True and e['private_original_identical'] is False, 'adaptation declaration: '+identifier)
    check(len(set(names)) == len(names) == 29, '29 unique display names')
    check(len(cm['skills']) == 3 and {e['name'] for e in cm['skills']} == set(SKILLS), 'three selective skill wrappers')
    for e in cm['skills']:
        raw = read_relative(root,e['source'])
        fields = source_skill_fields(raw)
        data = read_relative(root,e['adapter'])
        check(data == skill_bytes(e['name'],fields['description'],e['source']), 'skill wrapper: '+e['name'])
        check(e['sanitized_source_sha256'] == sha256(raw) and e['adapter_sha256'] == sha256(data), 'skill hashes: '+e['name'])
    permitted_native = {f'.claude/agents/{i}.md' for i in EXPECTED_IDS} | {f'.claude/skills/{s}/SKILL.md' for s in SKILLS}
    check({p for p in actual if p.startswith('.claude/')} == permitted_native, 'no hooks settings MCP configs or extra Claude executables')
    check(not any(p.startswith(('Cercetare/','Backups/')) for p in actual), 'no raw research or private backups')
    check(not any(p.startswith('Runtime/') and not p.endswith('.md') for p in actual), 'Runtime contains documentation only')
    check(not any(p.endswith(('.sqlite','.sqlite3','.db','.zip','.pdf','.docx','.png','.jpg','.pyc')) for p in actual), 'no private stores binaries archives or compiled caches')
    # These are generic signatures, not a private denylist. Public authors and
    # license contacts are intentionally retained. Human privacy QA is separate.
    patterns = (
        r'/Users/[A-Za-z0-9._-]+',
        r'https?://chatgpt\.com/(?:space/page_|g/)[A-Za-z0-9_-]+',
        r'https?://(?:drive|docs)\.google\.com/(?:file|drive|document|forms)/[A-Za-z0-9_/-]{15,}',
        r'https?://[A-Za-z0-9.-]+\.app\.n8n\.cloud',
        r'\b(?:case|task|job|intake|notification|project)_[a-f0-9]{16,64}\b',
        r'\bRO\d{2}[A-Z]{4}[A-Z0-9]{16}\b',
        r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
        r'\bgh[pousr]_[A-Za-z0-9]{20,}',
        r'\bgithub_pat_[A-Za-z0-9_]{20,}',
        r'\bAKIA[A-Z0-9]{16}',
        r'\bsk-[A-Za-z0-9_-]{32,}',
    )
    for path in sorted(actual):
        data = read_relative(root,path)
        check(b'\x00' not in data, 'text only: '+path)
        text = data.decode('utf-8')
        check(not any(re.search(p,text) for p in patterns), 'privacy signature requires review: '+path)
        if path.endswith('.json'):
            json.loads(text)
        if path.endswith('/manifest.json') and path.startswith('Cunostinte/'):
            obj = json.loads(text)
            def walk(v):
                if isinstance(v,dict):
                    candidate = v.get('path') or v.get('file')
                    if isinstance(candidate,str) and 'sha256' in v:
                        local = root/path
                        target = local.parent/candidate
                        if target.is_file() and target.resolve().is_relative_to(root) and target != local:
                            check(v['sha256'] == sha256(target.read_bytes()), 'library local hash: '+path+' -> '+candidate)
                    for item in v.values(): walk(item)
                elif isinstance(v,list):
                    for item in v: walk(item)
            walk(obj)
    return {'status':'FAIL' if failures else 'PASS','failures':failures,'files':len(actual),'agents':29,'unique_display_names':len(set(names)),'complete_sanitized_instruction_bodies_byte_equal':29,'codex_mirrors_byte_equal':29,'skill_wrappers':3,'knowledge_files':sum(p.startswith('Cunostinte/') for p in actual),'read_only':True,'private_git_history_included':False,'profile_commands_executed':False,'native_claude_execution_tested':False}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo_root',nargs='?',type=Path,default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()
    try:
        result = validate(args.repo_root.resolve())
    except (OSError,ValueError,KeyError,TypeError,tomllib.TOMLDecodeError):
        result = {'status':'FAIL','failures':['Invalid or missing export input; inspect paths and metadata.'],'read_only':True,'profile_commands_executed':False}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result['status']=='PASS' else 1

if __name__=='__main__':
    sys.exit(main())
