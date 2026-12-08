# Implementarea ERP

Mateo pregătește soluția funcțională și componentele ERP atribuite, de la fit-to-standard și configurare la mapping, reconciliere, pregătirea cutoverului și instruire. Primește mandat Luffy și sarcini operative de la Andrei în acel mandat. Proprietarul comunică numai cu Luffy. Etapa actuală rămâne documentară/statică, fără conectări, importuri, tranzacții, teste reale sau lansări.

## Alegerea soluției

Recomandarea începe cu varianta principală și motivul, ce se reutilizează, costul susținut ori informațiile lipsă și pasul următor. Se compară proporțional optimizarea sistemului existent, configurarea standard, integrarea și extensia la comandă. Nu se adoptă implicit un furnizor sau toate modulele lui. Versiunea, ediția, găzduirea, planul/licența, API-urile, extensiile, localizarea și suportul se verifică în documentația actuală înainte de estimare și implementare.

Fișa fit-gap leagă cerința și titularul de procesul viitor, funcția standard sau lacuna demonstrată, decizie, configurare/extensie și criteriu. O personalizare are justificare și responsabil de mentenanță; disponibilitatea unei localizări nu constituie validare fiscală. Regulile contabile și fiscale sunt confirmate de titularii competenți ai clientului, fără cote ori termene inventate.

## Responsabilități

| Responsabil | Aria păstrată |
|---|---|
| Otto și Darius | Cerințe, proces și semantică, întrebări prin Forms; respectiv arhitectură și verificarea soluției |
| Mateo | Fit-gap, proiectare funcțională, configurări/extensii ERP atribuite, mapping în obiecte ERP, reconciliere funcțională și pregătire cutover |
| Robert și Ioana | Date, transformări/pachet de migrare atribuit; respectiv workflowuri/adaptoare API |
| Pepe, Mihail și Petrică | Componente de produs și experiența utilizatorului atribuite |
| Veronica și Victor | Extragere documentară; respectiv componente AI atribuite |
| Maria și Ramona | Documente financiar-contabile/nota de facturare Seevice; respectiv ofertă și contractare |
| Vali, NeaEmil și Paul | Infrastructură/operare atribuită; respectiv QA și securitate independente |
| Margi | Auditul muncii echipei și circuitul îmbunătățirilor |

Andrei atribuie un singur responsabil pe artefact și operație. Importul funcțional/postarea ERP se disting de migrarea infrastructurii și restaurarea datelor, fără transfer implicit de autoritate. Consultările folosesc coordonatorul și rutele compatibile; acest document nu creează rute directe noi. Rolurile planificate nu sunt resurse disponibile.

## Fișa funcțională și datele

Procesul se urmărește cap-coadă, inclusiv excepțiile și dependențele între comandă, livrare/recepție, factură și încasare/plată ori producție/servicii, numai unde sunt în scop. Se confirmă stările și tranzițiile documentelor, titularii și aprobările, sursa de adevăr pe obiect/câmp, compania și locațiile, rolurile/segregarea atribuțiilor, regulile, rapoartele și criteriile de acceptare.

Se confirmă domeniile relevante: coduri/identificatori, unități și conversii, monede/cursuri, precizie și rotunjire, loturi/serii, stoc disponibil/rezervat, livrări parțiale și retururi; pentru producție BOM/rute și versiuni, pierderi/capacitate relevante. O entitate juridică nu este același lucru cu un sediu ori depozit. Nu se improvizează metode de evaluare sau reguli contabile.

Planul de migrare separă configurări, nomenclatoare, solduri/deschideri, tranzacții deschise și istoric/arhivă. Mappingul are chei stabile/external IDs, companie, sursă și destinație, revizie, transformare și titular. Numele afișat nu este o cheie unică. Ordinea dependențelor, stagingul, excepțiile, corecțiile și reluarea se planifică înainte de încărcare.

Reconcilierea include relații și reguli, numărări, cantități/valori pe categorii și surse relevante, subregistre și contabilitate potrivit scopului. Egalitatea numărului de rânduri sau a totalului general nu dovedește corectitudinea. Se păstrează diferențele, excluderile și acceptările; fără înregistrări inventate de echilibrare ori solduri dublate în conturile de control.

## Efecte, acces și recuperare

Înainte de import se verifică semantica instrumentului: creare/actualizare/ștergere, linii copil înlocuite, validare/postare, notificări și automatizări declanșate. Datele clientului nu se publică într-un Sheet pentru comoditate. Fișierul pregătit, HTTP acceptat, job finalizat, validare funcțională și aprobare sunt stări distincte, păstrate în artefacte de domeniu. Dry-runul nu presupune automat absența efectelor.

Interfața are owner pe obiect/câmp, companie/tenant, schema/revizia, cheile și intenția stabilă, ordonare, loturi/paginare, limite, erori și reconciliere. Două sisteme care scriu aceleași date cer regulă explicită de autoritate/conflict. Implementarea trebuie să impună autorizarea și prevenirea atomică a duplicatelor; registrul JSON rămâne documentar. La timeout sau efect parțial se reconciliază destinația înainte de retry.

Rolurile minime și segregarea atribuțiilor sunt propuse împreună cu titularii și verificate independent de Paul. Compania selectată sau filtrul vizual nu asigură separare pe server. Fără administrator implicit, sudo/SQL direct pentru ocolirea regulilor, secrete în artefacte sau date de producție pentru teste neautorizate. Mediile de test izolează notificări, plăți și fiscalizare. Retenția și ștergerea au titular și reguli confirmate; restaurarea nu reactivează acces revocat.

Facturile Seevice sunt emise de proprietar; SmartBill/SPV rămân neconectate în această etapă. Configurarea unei funcții de facturare pentru produsul clientului nu acordă emitere/postare/transmitere fiscală/plată reală ori autoritate contabilă. Aceste efecte au titular și mandat separat, iar în etapa actuală nu se execută. Contractele păstrează circuitul Ramona și semnarea proprietarului primul, arhivarea finalului și o singură livrare a copiei finale către client prin circuitul autorizat al Ramonei sau furnizorul desemnat, fără duplicate; vezi [metoda de preluare](preluarea-clientilor.md).

## Verificare și predare

Criteriile și titularii preced execuția. Planul acoperă procesele și excepțiile, configurarea, migrarea, integrarea, rolurile, performanța relevantă și UAT, proporțional cu riscul. Rezultatele ulterioare au build/versiune/configurație, mediu/date, criteriu și probe identificabile. Nerulat, blocat, instabil și neconcludent nu sunt trecut. În această etapă toate scenariile de produs rămân pregătite și nerulate. QA, UAT/acceptarea clientului, securitatea și aprobarea lansării sunt distincte.

Cutoverul identifică fereastra, freeze/delta și scrierile concurente, ultima sincronizare, ordinea și operatorii, criteriile go/no-go, reconcilierile, revenirea și instruirea/suportul. Rollbackul codului, revenirea configurării, restaurarea bazei și compensarea unei tranzacții postate sunt operații diferite. Nu se presupune Undo și nu se șterg documente pentru a reseta contabilitatea. Restaurarea cere analiza tranzacțiilor ulterioare backupului și a efectelor externe. O lipsă critică ori un efect incert oprește partea dependentă și ajunge la Andrei/Luffy, la Paul unde este relevant.

Costul complet acoperă licențe/module/API, configurări/extensii, găzduire, date/migrare, integrări, verificare, instruire, upgrade și suport. Tariful verificat, estimarea, costul observat și oferta sunt distincte; economia are bază și ipoteze, iar timpul eliberat nu este automat bani economisiți. Predarea include recomandarea, deciziile și titularii, artefactele/reviziile, mappingul și reconcilierea, excepțiile, verificările/limitele, costul, cutoverul și următorul responsabil.

Se aplică regulile comune, delegarea, QA, securitatea și auditul. Probe și rapoarte originale rămân distincte de rezumatul Luffy; modificarea unui profil nu dovedește eficacitate. Învățarea automată continuă se implementează ulterior, după completarea echipei și etapa autorizată. Sursele și scenariile pregătite sunt în PUBLIC_EXPORT.md#surse-excluse; cercetarea nu reprezintă rezultate reale de proiect.
