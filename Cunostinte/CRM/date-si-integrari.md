# Date și integrări CRM

Acest modul oferă pași reutilizabili pentru modelarea schimbului de date, migrare și reconciliere. Nu cere recitirea tuturor surselor online pentru un proiect nou. Datele clientului, drepturile și semantica instrumentului folosit rămân intrări distincte. Etapa actuală produce planuri și artefacte statice; nu execută importuri, merge-uri sau apeluri API.

## Definește identitatea și autoritatea pe câmp

Identifică tenantul, obiectul, înregistrarea și sistemul sursă. Un nume nu este cheie; un domeniu poate fi comun mai multor entități, iar o adresă poate aparține unei căsuțe partajate. Păstrează cheia de integrare și corespondența cu ID-ul produsului. După o schimbare de identitate sau asociere, verifică și consumatorii care țineau vechea legătură.

Pentru fiecare informație schimbată între CRM, ERP și aplicație, numește autoritatea de scriere și regula conflictului. „Sincronizare în ambele sensuri” nu rezolvă singură cazul în care două persoane schimbă câmpul înainte de livrarea evenimentelor. Golirea intenționată, lipsa valorii în payload și valoarea necunoscută trebuie tratate separat.

Șablon de mapping, fără valori reale:

| Element | Ce se completează |
|---|---|
| Sursă și cheie | Sistemul/tenantul, obiectul și identificatorul stabil |
| Destinație | Obiectul/câmpul, compania și identificatorul asociat |
| Transformare | Tip, codare, vocabular, date/fus, monedă și regulă pentru lipsă |
| Autoritate | Cine poate modifica și cum se rezolvă conflictul |
| Validare | Regula, titularul și tratamentul excepției |
| Efecte | Workflow, notificare, cost sau operație dependentă |

Anita păstrează configurarea și semantica CRM atribuite, Robert modelele/transformările și pachetul de date atribuit, Ioana adaptorul/workflowul, Mateo regulile ERP. Andrei desemnează un responsabil pe mapping și pe operație, fără scrieri concurente incompatibile.

## Pregătește migrarea pe categorii

Mai întâi inventariază obiectele, relațiile și istoricul necesar. Decide cu titularii ce se migrează, ce se arhivează și ce rămâne în sistemul vechi. Activitățile, ownerii, fișierele și preferințele nu se presupun incluse fiindcă s-au mutat contactele. Păstrează originalul autorizat și separă derivatele de lucru.

Apoi pregătește ordinea dependențelor și verificările. De exemplu, o oportunitate importată fără compania sau persoanele asociate poate avea aceeași valoare numerică, dar context greșit. Manifestul identifică sursele și reviziile, transformarea, obiectele așteptate, excluderile și lipsurile. Datele sensibile nu intră în exemple publice sau loguri de depanare.

În etapa de execuție autorizată, planul trebuie să prevadă staging, repetiție izolată, controlul scrierilor concurente și reconcilierea. În această etapă nu se declară acești pași executați. Un fișier care trece validarea de format rămâne un fișier pregătit; nu dovedește import sau corectitudine de business.

## Reconciliază mai mult decât numărul rândurilor

Compară pe obiect, sursă, etapă și owner, apoi verifică asocierile și câmpurile critice. Unde există sume, păstrează moneda și semnificația lor: valoarea oportunității nu este încasare. Nu combina monede sau populații pentru a obține un total aparent egal. Un eșantion justificat poate completa controalele integrale potrivite riscului, fără să fie prezentat drept verificare exhaustivă.

Pachetul excepțiilor arată înregistrarea, sursa, regula și consecința, responsabilul și decizia cerută. O diferență acceptată are titular și motiv, nu dispare prin rotunjire sau introducerea unei valori fictive. O corecție păstrează revizia și invalidează verificările dependente.

## Separă deduplicarea de merge

Mai întâi identifică posibilele duplicate; apoi decide dacă reprezintă aceeași persoană, companie sau oportunitate. Similitudinea nu autorizează unirea. Pregătește câmpurile concurente, asocierile, istoricul și preferințele, apoi arată ce se păstrează și ce se pierde. Confirmă titularul și efectele înaintea oricărei operații permise ulterior.

Notă HubSpot salvată: regulile de identificare diferă între canale, iar crearea companiilor prin API nu trebuie tratată ca deduplicare automată după domeniu. Merge-ul poate afecta ID-uri, asocieri și workflowuri și nu oferă un simplu unmerge. De aceea, manifestul înainte/după și remaparea integrărilor sunt părți ale planului, nu presupuneri de recuperare. Vezi [CRM-P09–P11](../../PUBLIC_EXPORT.md#surse-excluse).

## Descrie contractul integrării

Contractul precizează operația și schema, cheile, revizia, autoritatea pe câmp, sensul sincronizării, limitele și rezultatul observabil. Include paginare, loturi, ordonare, joburi asincrone și erori. Nu inventa endpointuri, limite ori câmpuri pe care biblioteca nu le documentează.

```text
Intenție: [operația de business, stabilă la reluare]
Țintă și actor: [tenant/obiect și identitate autorizată]
Intrare și revizie: [schema, mappingul și sursa]
Succes observabil: [starea demonstrabilă în destinație]
Eșec cunoscut: [ce este sigur că nu s-a aplicat]
Rezultat incert: [ce trebuie reconciliat înainte de retry]
Oprire/recuperare: [operator, limite și efecte deja realizate]
```

Evenimentele pot fi duplicate sau sosite în altă ordine. Controlul atomic și verificarea stării reale trebuie implementate în afara afirmațiilor modelului. La timeout nu crea o cheie nouă aceleiași intenții. Un HTTP acceptat, o notificare primită și finalizarea procesului sunt probe diferite. Notele salvate despre webhooks și data sync arată de ce salvarea unei configurații poate produce efecte; nu este implicit un draft inofensiv. [CRM-P17–P18, P22](../../PUBLIC_EXPORT.md#surse-excluse).

## Acces și reutilizare

Drepturile aplicației se verifică separat de ce vede persoana în UI. Documentația HubSpot salvată descrie scopes OAuth care nu moștenesc pur și simplu restricțiile vizuale ale utilizatorului; Salesforce separă accesul la obiecte de alte niveluri. Acestea justifică identități minime și verificări pe tenant/obiect/înregistrare/câmp, nu administrator implicit. [CRM-P15–P16, P24](../../PUBLIC_EXPORT.md#surse-excluse).

Reutilizează contractul și controalele deja aprobate pentru același context. Dacă apare o eroare nouă, o schimbare de versiune, o funcție nedocumentată sau o contradicție, izolează punctul și cere dovada relevantă ori verificarea lui țintită. Restul cunoștințelor rămân utilizabile. Pachetul final prin Andrei/Luffy identifică artefactele, reconcilierile, lipsurile și operatorul următor; existența fișierului nu acordă import sau acces în producție.
