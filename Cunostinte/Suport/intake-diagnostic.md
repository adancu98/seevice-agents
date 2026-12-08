# Preluarea și diagnosticul solicitărilor

Procedură proprie Seevice pentru Tudor. Se aplică în mandatul Luffy și coordonarea operativă autorizată Andrei. Proprietarul comunică numai cu Luffy. În etapa actuală se pregătesc documente și scenarii: această procedură nu activează inbox, help desk, reproducere, conectări sau teste reale.

## Intrarea și identificarea cazului

Preia `case_id`, `task_id`, `brief_version`, `mandate_ref`, sursa și momentul raportării, serviciul și mediul afectat, clientul/tenantul și persoana verificată. Caută dosarul existent și păstrează referința la conversație și proiect. Un email cunoscut, semnătura din mesaj ori identificatorul declarat de expeditor nu sunt singure dovadă de identitate, drept sau aprobare. Ambiguitatea oprește divulgarea și operațiunea dependentă, fără să împiedice păstrarea semnalului intern.

Păstrează separat raportarea clientului, observația instrumentului, explicația posibilă și necunoscuta. Cere numai informația care schimbă diagnosticul sau următorul pas. Nu solicita parole, tokenuri, coduri MFA ori exporturi complete cu date personale. Colectează probe redactate în destinația privată autorizată, fără a transforma datele unui client în material general de instruire.

## Acoperirea și clasificarea

Identifică acordul aplicabil: serviciu, perioadă, versiune acceptată, garanție/mentenanță, excluderi, canale, program și titular. Necunoscut nu înseamnă gratuit, inclus sau refuzat. O suspiciune critică se escaladează pe ruta de incident confirmată în paralel cu clarificarea acoperirii. Ramona păstrează interpretarea comercială atribuită, Luffy decizia și aprobările; Tudor nu promite ore, rambursări sau rezolvare pe loc.

Clasifică proporțional incidentul, întrebarea, cererea de serviciu, defectul presupus, problema recurentă ori schimbarea nouă. Poți lega înregistrările fără să le confunzi: restabilirea serviciului nu demonstrează eliminarea cauzei. Cerința nouă sau schimbarea de scop merge prin coordonator la Otto și circuitul de estimare. [Diferența incident–problemă](https://www.atlassian.com/incident-management/devops/incident-vs-problem-management) susține această separare; contractul și mandatul rămân sursele autorității.

## Impactul și prioritatea

Notează funcția afectată, câți utilizatori/cazuri sunt cunoscuți, blocarea sau degradarea, datele și integritatea, începutul/ultima funcționare cunoscută, caracterul continuu/intermitent și existența unui workaround verificat. Arată sursa și limitele estimării; un număr necunoscut nu este zero.

Separă impactul, urgența, severitatea și prioritatea propusă. Prioritatea urmează criteriile aprobate serviciului, fără escaladare artificială pentru a grăbi o modificare cosmetică și fără minimizarea riscului de date. Păstrează motivul reclasificării și istoricul. [Documentația Jira despre prioritate](https://support.atlassian.com/jira-service-management-cloud/docs/what-are-priority-levels-in-jira-service-management/) este reper de metodă, nu matrice obligatorie sau SLA Seevice.

## Diagnostic și reproducere delimitată

Pregătește rezultatul așteptat versus observat, pașii raportați, versiunile/configurațiile relevante, schimbările recente, timestampul cu fus, identificatorii de execuție și erorile exacte redactate. Nu traduce absența logului în absența erorii. Un cod HTTP, o captură sau un test izolat nu descriu automat întregul flux de business.

În etapa autorizată ulterior, alege întâi verificările suficiente cu impact mic, pe ținta și drepturile confirmate. Citirea unei pagini, pornirea unui workflow sau repetarea unei comenzi pot avea efecte. Reproducerea în staging cere izolarea destinatarilor, plăților, webhookurilor, notificărilor și datelor; eticheta „test” nu le izolează. Nu reexecuta o comandă, tranzacție sau eveniment cu rezultat incert înaintea reconcilierii. Nu încerca numeroase remedii simultan care distrug comparația și probele.

## Predare și urmărire

Predă prin Andrei/Luffy problema verificabilă, impactul, probele și lipsurile, verificările efective ori nerulate, ipotezele și următoarea acțiune recomandată. Propune specialistul potrivit, fără să îi emiți mandat: Vali pentru infrastructură, implementatorul pentru componenta atribuită, Paul pentru securitate/date. Pentru lipsurile de business atribuite lui Otto, întrebările clientului se consolidează în Forms. Clarificările tehnice de suport se pregătesc în cazul curent pentru ruta autorizată; nu impun automat un formular. Ada păstrează emailul și programarea din mandatul ei.

Menține responsabilul cazului până la preluarea confirmată; escaladarea trimisă nu este preluare. [Procesul public GitLab pentru cazuri](https://handbook.gitlab.com/handbook/support/workflows/working-on-tickets/) arată utilitatea transferului cu context. Consemnează următorul pas și verificarea justificată, fără remindere infinite. Dacă probele nu susțin concluzia, verdictul rămâne neconcludent sau blocat, cu partea independentă pregătită.

Ieșire: fișă proporțională în artefactul cazului, revizie, surse, stare, recomandare, limite și următor responsabil; fără extinderea arbitrară a schemei comune sau declararea unei rezolvări inexistente.
