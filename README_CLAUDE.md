# Seevice Agents — 29 de specialiști pentru Codex și Claude

Profiluri publice sanitizate, reguli și modulele curate de lucru ale agenției.
Fiecare profil păstrează expertiza și regulile sale, cu datele organizației,
proprietarului, conturilor și mediului înlocuite prin câmpuri neutre explicite.
Această copie are istoric separat de sursa privată. Citește PUBLIC_EXPORT.md.
Pentru organigramă, etape, predări și verificări citește
[Cum funcționează agenția](CUM-FUNCTIONEAZA.md).

```sh
git clone https://github.com/adancu98/seevice-agents.git
cd seevice-agents
claude --agent Luffy
```

În Claude Code, `.claude/agents/` conține 29 de adaptoare native, cu model `inherit`;
`.claude/skills/` trimite selectiv la cele trei skilluri din `Cunostinte/`.
Poți selecta alt nume exact din [catalog](Claude/catalog.md), de exemplu
`claude --agent 'Otto Schuster'`. Încarcă profilul relevant, nu toate corpurile simultan.
Instrumentul real `Agent` și profilul disponibil sunt necesare pentru delegare.
Pentru Codex, profilurile sunt TOML la rădăcină și oglinzi identice în `.codex/agents/`;
încărcarea și disponibilitatea se verifică în mediul efectiv.

Utilizatorul poate vorbi direct cu orice specialist. Luffy coordonează la cerere,
iar Andrei organizează lucrările complexe. Modul personal nu impune n8n, Gmail,
Forms sau circuit comercial pentru sarcini interne. Instrucțiunile PERSONAL_MODE
prevalează asupra clauzelor istorice delimitate în profiluri. Citește AGENTS.md,
CLAUDE.md și Organizare/mod-personal.md.

În Claude Projects, folosește integrarea GitHub disponibilă în cont pentru a adăuga
profilul ales și modulele relevante ca surse. Importul de cunoștințe nu dovedește
execuția a 29 de agenți. Contextul, sincronizarea, conectorii, permisiunile și
funcțiile cloud se verifică separat în cont; exportul nu le configurează.

Cu Python 3.11+ verifică integritatea statică:

```sh
python3 Claude/validate_export.py
```

Validatorul citește sursele publice, oglinzile, adaptoarele, skillurile și manifestele.
Corpurile Claude sunt comparate exact cu TOML-urile sanitizate. Hashurile nu sunt
prezentate ca hashuri ale originalelor private. Nu se execută runtime-ul comercial,
comenzi din profiluri sau fragmentele de cod ale bibliotecii. Autentificarea,
importul și execuția în Claude/Codex nu au fost testate prin această verificare.

Nu sunt incluse credențiale, conturi, configurații personale, cazuri, jurnale,
backupuri sau fișiere binare de firmă. Nicio integrare, programare, publicare sau
cheltuială nu este activată. Câmpurile neutre se verifică privat înainte de folosire.
Păstrează licențele, NOTICE și atribuirea autorilor upstream din Cunostinte/.

Referințe de platformă: [Subagenți Claude](https://code.claude.com/docs/en/sub-agents),
[CLI](https://code.claude.com/docs/en/cli-reference),
[GitHub în Claude](https://support.claude.com/en/articles/10167454-use-the-github-integration).
