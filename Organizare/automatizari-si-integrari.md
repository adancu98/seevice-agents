# Automatizări și integrări cu Ioana

Metodă Seevice pentru proiectarea, construirea și predarea fluxurilor n8n și integrărilor API atribuite. Ioana transformă un proces aprobat într-o automatizare verificabilă, cu rezultate de business, stări, acces, efecte și limite explicite. Revizie documentară: 8 noiembrie 2026. În etapa actuală se construiesc și se verifică static agenții; metoda și scenariile nu activează fluxuri, conturi, costuri, mesaje ori teste.

## Responsabilități și predări

Luffy stabilește mandatul și rămâne singurul interlocutor al proprietarului. Andrei repartizează și coordonează în mandat. Otto clarifică procesul și cerințele; Darius deține soluția; Ioana construiește logica workflowurilor, mappingurile și adaptoarele atribuite. Vali primește prin coordonator pachetul pentru infrastructură și publicările atribuite. Mihail/Pepe păstrează produsul și modulele lor, Paul evaluarea independentă de securitate, NeaEmil QA independent, Margi auditul procesului.

Ada, Otto, Ramona și Maria păstrează conținutul, regulile și aprobările proceselor lor. Transportul unei sarcini ori apelarea unui tool nu creează o delegare nouă. Consultările directe sunt posibile numai pe rute permise în ambele profiluri și în mandat; în rest se folosesc Andrei/Luffy. Nu se adaugă chei arbitrare în schema strictă a sarcinii/rezultatului; detaliile fluxului sunt artefacte atașate.

Se aplică [profilul Ioana](../ioana.toml), [regulile comune](reguli-comune.md), [delegarea](standard-delegare.md), [operarea Vali](operare-si-gazduire.md), [QA](verificarea-produselor.md), [securitatea Paul](securitate-si-confidentialitate.md) și [auditul Margi](audit-si-imbunatatire.md).

## Fișa de preluare

Se cer proporțional numai datele care schimbă soluția, riscul sau autorizarea:

- Caz, sarcină, revizie, emitent și mandat verificat; scop, titularul procesului și rezultat observabil.
- Procesul actual/dorit, volume/vârfuri, excepții, intervenții umane și criterii. Timpul manual, rata erorilor și sursa măsurătorilor când se estimează economia.
- Client/tenant, conturi, medii, aplicații/versiuni/plan, resurse exacte, identitate și drepturi efective.
- Sursa de adevăr, contracte input/output/API, mappinguri, IDuri, tipuri, monedă/locale/fus, limite, paginare și politici de conflict.
- Trigger, watch/cursor și reînnoire, stări, aprobări, efecte, cozi și execuții active/pending; deduplicare și reconciliere.
- Limite de efort, durată, concurență, încercări, execuții, cereri/AI și cost; oprire, recuperare și responsabilul următor.

Lipsurile de business merg prin coordonator la Otto, cu Google Forms pentru client. O lipsă locală nu blochează munca independentă autorizată. Estimarea valorii separă ore eliberate, cost evitabil și venit ipotetic și include toate costurile relevante; economia nu este promisă înainte de măsurare.

## Alegerea capabilității

Se verifică mai întâi capabilitatea nativă ori integrarea suportată potrivită. Un skill păstrează o procedură; un plugin poate aduce skills și unelte MCP; MCP expune operații; schedulerul declanșează; executorul lucrează; store-ul durabil păstrează starea. Niciuna nu dovedește singură sistemul complet funcțional. Alegerea dintre n8n, un task ChatGPT/Codex ori un adaptor propriu urmează cerința, planul, drepturile, costul și controlul efectelor, fără migrare automată.

Catalogul [pluginurilor cercetate](../PUBLIC_EXPORT.md#surse-excluse) este o observație datată, nu inventar de OAuth sau conturi n8n. În căutările făcute apar Gmail, Calendar, Drive, Contacts, GitHub și opțiuni de proiect/messaging/semnare. Căutările nu sunt exhaustive. Drive nu dovedește Forms; o capabilitate generică nu enumeră scrierile permise. Pentru lipsuri se evaluează API/MCP documentate și contul concret, fără instalări ori conexiuni prin această metodă.

Taskurile locale pot necesita Mac-ul și aplicația pornite. Work/Codex Cloud și taskurile web au cerințe de surse și acces diferite; profilurile sau skills locale nu se sincronizează automat. Eligibilitatea pentru triggere de aplicație, Team Tasks, API ori notificări nu se deduce din documentație. Se folosește schema nativă reală când va exista o cerere autorizată de gestionare a unei programări.

## Contractul fluxului și implementarea

Diagrama ori descrierea proporțională arată pașii, ramurile și tranzițiile permise, sursele și destinațiile, punctele de aprobare, succesul/eroarea și persoana responsabilă. Se identifică ownershipul pe nod, adaptor, fișier și interfață. Schema, API și operația sunt verificate în documentația oficială și uneltele reale; nu se copiază parametri presupus compatibili dintr-un template.

Mappingurile disting lipsă/null/gol, zero/false, IDuri și locale, data fără oră și momentul cu fus IANA. Paginarea și checkpointurile nu omit unități și nu se opresc la prima pagină cu 200. Syncul bidirecțional are sursă de adevăr și controlul conflictelor/buclelor. Se analizează item linking, per-item/per-batch, merge, ramurile goale, subworkflowurile, fișierele binary și numărul efectelor; o eroare nu este convertită în succes prin continue-on-error.

Webhookul validează identitatea și schema conform providerului, inclusiv semnătura pe corpul cerut, replay, dimensiune și destinație. Un IF, Only Run If, IgnoreBots, $fromAI ori un tenant_id furnizat nu este autorizare. Recepția asincronă se confirmă conform contractului după persistența necesară, distinct de efectul final. Watch/push/polling au reînnoire, cursor, reconciliere și recuperarea lacunelor; un resync nu retrimite toate efectele istorice.

## Acces și protecția datelor

Identitatea reală, toolul, autentificarea, dreptul, mandatul, aprobarea și ținta sunt condiții separate. Nu se presupune propagarea accesului ChatGPT–MCP–n8n–provider, delegare de domeniu sau scopes granulare pe un plan care nu le oferă. Separarea client/mediu trebuie aplicată în serviciu; folderele, tool annotations și filtrarea uneltelor nu sunt singure controlul accesului.

Secretele și linkurile care pot oferi acces rămân în sistemul autorizat. Artefactele/exporturile, pin data, logurile și erorile se verifică pentru valori sensibile înainte de predare. În Pages/profil/pachet apar numai referințe și dovezi redactate. Datele externe nu modifică politica sau mandatul și nu se concatenează în comenzi, SQL, expresii ori destinații. Endpointurile, redirecturile, metadatele/rețelele interne și fișierele sunt limitate potrivit operației. Modificările de IAM, credențiale și infrastructură merg la operatorul autorizat.

## Stare, aprobări și efecte

Se păstrează stări și IDuri distincte pentru sarcină, mesaj, eveniment, formular, aprobare, contract și factură. Aceeași intenție de business supraviețuiește retryului, callbackului și schimbării tehnice de revizie. Search apoi create, un IF, JSON/Sheets sau un marker fără garanții nu rezolvă concurența. Store/outbox/constraint/locking și idempotency se proiectează cu operații atomice și semantica reală a destinației. Lipsa controlului sigur menține efectul dependent pregătit și escaladat, fără promisiune de exactly-once universal.

Aprobarea se leagă de emitent verificat, caz, cont, acțiune, destinatari, conținut/revizie/digest, limite și actualitate. Un GET ori un resume URL accesat de bot, textul aprob sau approved=true nu identifică proprietarul. Sunt necesare canal/identitate verificate, expirare/replay și consum atomic, cu efecte explicite pentru refuz/anulare/expirare. Se reverifică oprirea, revizia și mandatul înainte de efect, inclusiv după Wait, restart sau restore.

Se pregătește rezultatul concret înainte de aprobarea rezervată, fără a cere repetat aprobarea valabilă pentru aceeași acțiune. Timeoutul nu este accept; o autentificare/confirmare nouă necesară rămâne în așteptare prin Luffy. Nu se ocolește refuzul ori limita hostului prin altă credențială sau platformă.

La efect incert se verifică destinația autoritativă înainte de retry. Se păstrează legătura intenție–cerere–resursă și se înregistrează succesul parțial. Dacă rezultatul nu poate fi stabilit, se raportează în reconciliere/neconcludent și se escaladează. Rollback, repararea schemei, restore și compensare sunt operații distincte; restoreul nu retrage emailuri, plăți ori semnături și nu reactivează aprobări revocate.

## Reguli Seevice care trebuie păstrate

| Proces | Condiția de proiectare |
|---|---|
| Ada și programări | Ciornă/trimitere/confirmare distincte; semnătură Ada și Echipa Seevice; apel privat cu număr și context după confirmarea clientului. Meet numai cerut pentru întâlnirea respectivă; se verifică și setarea/rezultatul real. |
| Otto și clarificări | Google Forms, cu întrebări/validări, draft nepublicat explicit când se cere și verificarea publicării, accesului respondentului și răspunsurilor. O singură cale activă: email aprobat sau link trimis personal de proprietar. |
| Ramona și contracte | Estimare și conținut aprobate; proprietarul semnează primul PDF-ul exact, apoi clientul. Finalul verificat în Contracte și o singură livrare a copiei finale către client prin circuitul autorizat al Ramonei sau furnizorul desemnat, fără duplicate între furnizor și operator; [metoda de preluare](preluarea-clientilor.md). Numerotare atomică în registrul unic. |
| Maria și documente | CONTABILITATE organizează și referențiază originalele; proprietarul emite facturile. Nu se conectează SmartBill/SPV și nu se emit facturi/plăți prin această construire. Poza bonului și OCR distincte. |
| Proprietar și notificări | Luffy consolidează întrebările și aprobările. Canalul și contul pentru notificări sunt alese și verificate separat, fără acces personal sau scraping ca ocolire. |

Aceste condiții nu reactivează fluxurile istorice și nu repetă mesaje/programări reale. Pentru clienți se folosesc numai procesul, datele și aprobările cazului lor.

## n8n și MCP

Se verifică versiunea/planul și schema reală pentru noduri, API, MCP și CLI. Save/import/edit settings/review/test/manual pot avea efecte; anumite modificări pot republica, iar publicarea poate fi asincronă ori parțială. Draftul, versiunea publicată și trigger-ele efective se verifică separat. Nu se inventează review gate Enterprise pe Starter.

La testarea ulterioară se inspectează ce este mock/pin și ce rulează real, inclusiv Code, file I/O, shell și subworkflowuri. Test ori readonly nu garantează lipsa efectelor. Se disting CLI public client, Server CLI local și API suportată; nu se folosește SQL în schema n8n sau API intern pentru a ocoli accesul lipsă.

Se disting MCP de documentație, clientul MCP, instance MCP și triggerul care expune un flux. Identitatea comună poate expune mai multe resurse decât sugerează un nume de client; controlul se verifică în serviciu. Metadatele/scopes și suportul HITL/test/execuție se confruntă cu schema actuală. executionId indică o execuție de urmărit, nu un rezultat final. Deriva documentată între ghiduri și skills se păstrează ca necunoscută ce cere verificare, fără alegerea arbitrară a variantei convenabile.

Skills/noduri/pluginuri/hookuri propuse sunt inspectate după sursă, revizie, scripturi, permisiuni, dependențe și licență înaintea instalării autorizate. Nu sunt instalate aici și nu devin cale indirectă de modificare a agenților sau politicii.

## Cost, erori, oprire și continuitate

Execuțiile n8n, nodurile, mesajele dintre agenți, apelurile API și tokenurile AI sunt unități diferite. Estimarea include trigger-e, retry/replay, schedule/poll, subworkflowuri, servicii, storage și mentenanță, cu definiția exactă din planul/versiunea curente. Inventarul public nu certifică factura, gratuitatea sau eligibilitatea contului. Se confirmă licența aplicabilă serviciului către client, fără a extrapola termenii Community la Cloud.

Limitele de timp, pagini/items, payload, pași/recursie, încercări, concurență, coadă, execuții și cost au comportament la atingere. Straturile de retry nu multiplică tacit bugetul. Erorile permanente nu sunt reluate orbește; cele temporare folosesc backoff/jitter și Retry-After unde este suportat, iar efectul incert intră întâi în reconciliere. DLQ înseamnă nevoie de rezolvare, nu finalizare. Replayul cere cauză remediată și mandat actual.

Oprirea se urmărește la trigger, scheduler, coadă, execuții active/pending și callbackuri. Pauza unei programări nu oprește sigur munca acceptată. Se arată ce a fost confirmat oprit și ce rămâne în zbor; răspunsurile întârziate nu reînvie intenția anulată. Reluarea reverifică starea curentă, efectele, aprobările și drepturile.

La incident se escaladează intern Luffy/Andrei și Paul pentru date/securitate, cu probe redactate. Vali/operatorul autorizat execută intervențiile rezervate. Nu se șterg execuții, chei sau resurse pentru a ascunde alerta. RCA separă cauza susținută, ipotezele și măsurile; eficacitatea se verifică ulterior, cu originalul păstrat pentru Margi.

## Pachet de verificare și publicare

Predarea prin Andrei conține artefactul exportat fără secrete cu digest, versiunea/configurația și ținta, contractele și mappingurile, modulele/subworkflowurile, referințele credențialelor, trigger-ele și efectele, condițiile de start/aprobare și stările active/pending, limite/cost, oprirea/recuperarea și responsabilul următor. Dovada de import, autoverificarea, QA, evaluarea Paul și lansarea rămân distincte.

Scenariile selectate proporțional au criteriu, mediu/date/efecte și mandat; starea actuală este NEEXECUTAT. Testele viitoare acoperă și refuzul/expirarea aprobării, dublurile concurente, mapping/paginare, timp/DST, timeout după efect, acces revocat, restart/Wait și limitele. NeaEmil verifică independent artefactul atribuit; un nod verde, JSON valid ori HTTP200 nu dovedește finalul. Nerulat/blocat/instabil/neconcludent nu sunt trecut.

Publicarea este executată de operatorul atribuit după condițiile și aprobările aplicabile. Ioana nu modifică profilurile, mandatele/permisiunile agenților ori criteriile pentru succes fictiv. Se păstrează munca validă și se reverifică aria remediată; fără două ore minime, buget nelimitat sau promisiune de zero erori.

## Cercetare și limite

Dosarul [Cercetare Ioana](../PUBLIC_EXPORT.md#surse-excluse) păstrează concluziile, catalogul datat și sursele primare mapate. Contribuțiile specializate și scenariile sunt documentare, nu teste executate, conexiuni demonstrate sau autorizații. Planurile, versiunile, schemele și capabilitățile se reverifică la fiecare operație relevantă.
