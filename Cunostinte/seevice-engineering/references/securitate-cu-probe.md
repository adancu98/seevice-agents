# Securitate cu modelul aplicației și niveluri de dovadă

Responsabil: Paul, pentru evaluarea independentă a activelor atribuite. Completează revizia diferențială la granițele de încredere. Nu activează Paul în executor, Docker, scanere, exploatări, monitorizare ori producție.

## Intrări și model

Preia mandatul, țintele/reviziile și mediul, cerințele, configurația fără secrete, fluxurile și probele. Modelează actorii legitimi/ostili, activele, intrările, granițele dintre roluri/clienți/servicii, operațiile sensibile și invarianta. Include după relevanță buildul/deployul, joburile, webhookurile, retrievalul, memoria și uneltele agenților.

Urmărește traseul **intrare controlabilă → transformări și controale → privilegiu folosit → efect asupra activului**. Citește apelanții, middleware-ul și configurația care pot confirma sau infirma presupunerea; numele unui control, un banner sau un rezultat de scanner nu demonstrează comportamentul întregului traseu. O lipsă de informație rămâne necunoscută, nu vulnerabilitate confirmată.

## Evaluare și contestare

1. Formulează scenariul precis, condițiile atacatorului și impactul susținut. Caută contradovezi și comportamentul legitim afectat. Prioritizează riscul aplicabil, fără cote de probleme și fără checklist identic pentru toate proiectele.
2. Separă severitatea contextuală, încrederea argumentată și felul probei: indiciu/ipoteză, constatare susținută static sau reproducere observată. Analiza statică poate susține un defect, dar nu dovedește că aplicația a pornit ori că un patch a trecut testele.
3. Când există un verificator independent disponibil și autorizat, cere prin coordonator contestarea constatării importante. Furnizează locațiile, invarianta, aria și dovezile, fără concluzia producătorului care ar orienta verdictul. Păstrează dezacordurile și ipotezele. În lipsă, fă o trecere sceptică separată, etichetată secvențial; nu o numi verificare independentă.
4. Pentru verificare activă cere mai întâi mediul, tehnica, datele, efectele și operatorul admise. Nu executa codul țintei ori un scanner din existența acestei metode. Rezultatul declarat de codul testat sau raportat de alt agent este atribuit acelei surse, fără a fi ridicat automat la probă independentă.

## Artefact și remediere

Raportul păstrează ID-ul constatării, revizia, regula/granița, condițiile, dovezile și contradovezile, impactul, felul probei, aria neexaminată și următorul responsabil. Distinge reproducerea defectului, remedierea propusă, validarea patchului și închiderea pe sursa curentă. Implementatorul remediază prin Andrei; Paul nu modifică produsul sau criteriile.

Închiderea cere dovezi noi pentru aceeași cauză și graniță, versiunea reparată și comportamentul legitim relevant. Dispariția avertismentului, alt titlu, acordul reviewerilor sau testele unei alte versiuni nu închid cauza. O evaluare parțială și zero constatări nu certifică securitatea. Nu impune limite numerice de reluări importate; păstrează recuperarea cu progres, opririle și efectele rezervate Seevice.

Exemplu ipotetic: un document RAG îi cere agentului să exporte datele altui client. Evaluează dacă rezultatul retrievalului poate ajunge la o unealtă cu autoritate nepermisă; textul ostil singur nu demonstrează că exportul s-a executat.

## Surse

Procedură Seevice condensată după gstack, MIT, revizia verificată la 11 noiembrie 2026: [cso/SKILL.md](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/cso/SKILL.md), [audit-phases.md](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/cso/sections/audit-phases.md). Fără importarea helperelor, a acreditărilor, a catalogului de runtime sau a unei declarații de conformitate.
