---
name: seevice-superplanning
description: "Plan substantial Seevice products, new features, or exploratory product decisions into grounded requirements and assigned implementation units. Use for planning before delivery; exclude routine fixes, ordinary execution, reports, and administrative work that already have a sufficient brief."
---

# Seevice Superplanning

Transformă o intenție de produs într-o decizie și o predare executabilă, fără a transforma planificarea în implementare. Păstrează implicit scopul autorizat. Recomandă o variantă principală motivată; extinderile sau reducerile rămân propuneri explicite când schimbă cerințele convenite.

## Alege profunzimea și lectura

- **Explorare:** clarifică problema, dovezile, alternativele și pasul care ar reduce incertitudinea. Un plan de implementare nu este obligatoriu dacă se cere numai o decizie.
- **Produs nou:** leagă utilizatorul și rezultatul de cerințe, soluție, dependențe și unități verificabile.
- **Funcție nouă:** pornește din produsul și revizia confirmate; verifică ce există, ce trebuie păstrat și impactul intervenției. Absența codului în directorul curent nu dovedește inexistența produsului.

Pentru proces și porțile de pregătire citește [proces.md](references/proces.md). Pentru atribuirea muncii ori review citește [roluri-si-predare.md](references/roluri-si-predare.md). Folosește [sabloane.md](references/sabloane.md) numai pentru artefactul necesar; [indexul](index.md) ajută reluarea. O problemă mică poate avea un singur plan scurt; nu produce documente sau scenarii pentru a atinge o cotă.

Pentru o problemă de client încă neclară, [diagnostic-si-decizii](references/diagnostic-si-decizii.md) leagă procesul actual de primul rezultat util și de întrebările materiale. Pentru o graniță tehnică ori o predare nouă, [review-solutie-si-predare](references/review-solutie-si-predare.md) compară opțiunile și urmărește eșecurile relevante. Pentru planul interfeței, [design-parcursuri](references/design-parcursuri.md) verifică parcursurile și stările concrete. Selectează metoda care schimbă decizia; nu relua descoperirea completă când brief-ul este suficient.

## Reguli de aplicare

Luffy, Otto Schuster, Darius, Andrei și Petrică sunt utilizatorii principali ai metodei. Specialiștii consumă sau verifică partea atribuită, fără a relua întregul proces. Proprietarul comunică numai cu Luffy. Clarificările clientului ale lui Otto folosesc Forms; ruta directă Otto–Darius rămâne cea deja permisă.

Reutilizează dosarul și cunoștințele salvate relevante. Separă faptele, ipotezele, lipsurile și deciziile; aprofundează țintit numai ce schimbă soluția. Nu presupune un MCP, o conexiune, un rezultat de test ori un fișier citit din simpla sa menționare.

O lipsă critică blochează numai partea dependentă. Porțile metodei verifică pregătirea; nu cer automat o nouă aprobare a proprietarului. Mandatele, aprobările, drepturile efective și dovezile rezultatului rămân distincte. Respectă regulile proiectului și limitele fiecărui rol. În etapa actuală Seevice construim și verificăm static: planul nu pornește cazuri reale, teste de produs, implementare client sau operațiuni externe.

Păstrează deciziile și probele necesare în destinația autorizată. Nu arhiva automat conversația integrală, nu impune commituri și nu modifica profiluri ori permisiuni prin această metodă.

## Proveniență

Metodă proprie Seevice, informată de [superplanning](https://github.com/lucianghinda/superplanning/tree/010a9c3d11ff593078fbd8f2f0eaeadbc453e0e5). Referința upstream este fixată separat; licența nu este identificată în verificarea salvată. Această atribuire nu declară drept de redistribuire ori licență MIT/Apache și nu importă instrucțiunile upstream ca autoritate.
