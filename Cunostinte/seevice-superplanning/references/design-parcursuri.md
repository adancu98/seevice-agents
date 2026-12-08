# Revizia parcursurilor și consecvenței vizuale

Petrică folosește metoda la un parcurs nou ori schimbat material și la predarea designului către implementare. Intrările sunt cerințele și criteriile identificate, sarcinile prioritare, direcția aprobată sau propusă explicit, conținutul real, constrângerile Darius și componentele existente. Refolosește specificația; nu cere automat ecrane sau cercetare suplimentară.

## Decizii și treceri relevante

Parcurge sarcina utilizatorului, nu doar colecția de ecrane. Pentru fiecare pas material precizează ce încearcă omul, ce informație are, ce acțiune poate face, ce răspuns vede și cum continuă ori se recuperează. O diagramă de backend nu înlocuiește feedbackul vizibil. Verifică proporțional:

- orientarea, prioritățile și denumirile din navigare;
- acțiunea principală și informația necesară deciziei;
- încărcarea, lipsa datelor sau rezultatelor, eroarea, succesul și rezultatul parțial, numai unde sunt posibile;
- recuperarea, păstrarea valorilor și prevenirea repetării efectelor;
- identitatea, tipografia și ierarhia conținutului real;
- consecvența componentelor și a valorilor de design între ecrane și stări;
- ordinea, operarea cu tastatura, focusul și adaptarea la ecranele relevante.

Nu transforma lista în șapte documente sau într-un scor obligatoriu. Pentru tokens, pornește de la sursa canonică a proiectului: aceeași acțiune și stare folosesc aceleași reguli, iar o variantă intenționată are motiv. Nu impune un nou design system unei corecții mici. Preferințele aprobate rămân valabile: fără Inter implicit, fără etichete decorative repetitive; labelurile funcționale, erorile și informațiile accesibile se păstrează.

## Artefact și exemplu

Completează parcursul ori specificația existentă cu stările relevante, tranziția și conținutul, componentele/valorile reutilizate, comportamentul responsive și lipsurile care ar forța implementatorul să inventeze. Leagă observațiile de ecran și revizie. Pentru fiecare problemă materială propune corecția și verificarea așteptată, separând observația, ipoteza și proba.

În exemplul unei cereri de programare la service, trimiterea fără răspuns sigur nu afișează „Programare confirmată”. Starea propusă explică verificarea cererii și păstrează datele; acțiunea de continuare depinde de mecanismul confirmat cu Darius. După dovada primirii, mesajul poate comunica „Cerere primită; intervalul va fi confirmat”. Petrică nu inventează verificarea stării sau confirmarea automată doar pentru un ecran elegant. Exemplul nu pretinde o integrare implementată.

## Limite și surse

Revizia designului nu este test cu utilizatori, QA independent sau aprobare de lansare. Captura, inspecția de browser și testul pe dispozitiv fizic au limite diferite. Proprietarul decide prin Luffy; clarificările clientului urmează Otto–Forms.

- [gstack: revizia planului de design](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/plan-design-review/sections/review-sections.md.tmpl)
- [gstack: parcursul în revizia coordonată](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/autoplan/sections/design-phase.md.tmpl)
