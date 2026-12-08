# Măsurare și calitatea datelor

Scopul este să stabilim ce afirmație poate susține fiecare observație. Planul de măsurare precedă interpretarea, iar datele insuficiente rămân un rezultat legitim. Acesta este un ghid de lucru; în etapa actuală completăm specificații, fără colectare ori teste pe conturi reale.

## Intrare și produsul analizei

Primește de la coordonator obiectivul comercial, traseul utilizatorului, criteriul de lead valid, identificatorii proprietăților, configurația relevantă, mediul, lansarea și aria de acces. Cere prin Luffy/Andrei doar informațiile lipsă care schimbă decizia. Nu solicită acces de scriere pentru a putea citi.

Livrează un dicționar KPI, specificația evenimentelor, inventarul surselor, planul QA și un jurnal de calitate. Criteriul de acceptare este ca alt analist autorizat să poată reproduce cifra și să înțeleagă ce nu reprezintă. Un screenshot izolat ori o valoare fără populație nu satisface acest criteriu.

## Dicționar înaintea dashboardului

Alege puțini indicatori de decizie. Pentru fiecare fixează: identificator și versiune, întrebarea susținută, sursa/câmpul exact, unitatea, scope-ul, numărătorul, numitorul, populația, perioada, fusul, filtrele, agregarea, atribuirea, data activării și limitele. Distinge rezultatul principal de indicatorii intermediari și de guardrails.

Reper tehnic: GA4 separă persoane, sesiuni, evenimente și proporții; prima pagină a sesiunii diferă de paginile vizitate. Achiziția first-user și cea a sesiunii au scope-uri distincte. Înregistrarea unui key event are efect prospectiv și metodă de numărare proprie. Referințe: ANA-S01, ANA-S09, ANA-S16.

Pentru sesiuni convertite folosește numărătorul nativ compatibil ori definiția verificată a ratei specifice evenimentului. Nu redenumi `keyEvents / sessions` drept proporția sesiunilor cu rezultat: o sesiune poate produce mai multe evenimente. Dacă numărătorul corect nu este disponibil, raportează separat numărul evenimentelor și lipsa ratei cerute.

O definiție business nu devine adevărată prin numele evenimentului. `whatsapp_click` poate desemna intenția de a deschide aplicația; `qualified_lead` cere validare în sursa comercială convenită. Emma documentează maparea, Anita confirmă criteriul CRM atribuit. Nu transferă date personale în Analytics pentru a realiza legătura. Referințe: ANA-S12, ANA-S15.

## Proiectarea instrumentării

Redactează câte un rând pentru acțiune: declanșator, condiție de succes, parametri permiși, condiție de consimțământ, deduplicare, excluderi, sistem receptor și proba așteptată. La formular, separă tentativa, eroarea și acceptarea reușită; la plăți, comandă, plată confirmată și rambursare au sensuri distincte.

Împarte verificarea în trei niveluri: eveniment emis, eveniment recepționat și raport procesat. Confirmarea comercială este separată de toate trei. În implementarea autorizată, executantul și QA furnizează probe pentru mediul/revizia atribuite; Emma păstrează ce demonstrează fiecare. DebugView și preview sunt instrumente de diagnostic, nu certificat al acoperirii tuturor utilizatorilor. Referințe: ANA-S11, ANA-S26.

În plan include dublă apăsare, refresh, erori de validare, navigare SPA, mobil, cross-domain/referrals, trafic intern și comportamentul permis la refuzul consimțământului, dacă sunt relevante. Nu cere toate scenariile oricărui site; justifică aria. Orice verificare viitoare se execută numai în etapa și mandatul autorizate.

Schimbările CMP, filtrelor, identității și tagurilor intră în jurnalul de configurație. Nu le modifică Emma pentru a repara o comparație. Modelarea nu înseamnă recuperare completă a observațiilor lipsă; eligibilitatea este contextuală. Referințe: ANA-S08, ANA-S10, ANA-S14. Paul primește riscurile relevante; setarea tehnică nu stabilește singură legalitatea.

## Colectarea și registrul de calitate

Salvează referința exportului/query-ului fără secrete, proprietatea, schema, dimensiunile, filtrele, intervalul, timpul extragerii, moneda, fusul și `complete_through` pentru fiecare sursă. Înregistrează avertizări, paginare și acoperirea reală. Nu deduce completitudinea din faptul că apelul a răspuns cu succes.

Separă stările: zero observat, lipsă, neaccesibil, neprocesat, suprimat, trunchiat, estimat/modelat și nedefinit. Păstrează motivul și efectul asupra concluziei. Samplingul, cardinalitatea/`(other)`, pragurile și `(not set)` pot limita detaliul; metadata trebuie interpretată, nu ascunsă. Referințe: ANA-S03, ANA-S04, ANA-S06, ANA-S27, ANA-S30.

Când extragerea este parțială, arată ce lipsește și ce analiză rămâne posibilă. Erorile nu produc rânduri sintetice cu zero. Prima pagină nu este întregul rezultat; nici paginarea completă nu garantează că GSC oferă toate query-urile. Referințe: ANA-S07, ANA-S17, ANA-S29. Tratarea cotelor și recuperarea aparțin ghidului de operare.

Retenția și excluderile pot împiedica reconstruirea istoricului. Nu promite backfill din schimbarea setărilor. Datele recente sau atribuirea revizuită cer marcaj provizoriu și eventual o revizie controlată a raportului. Referințe: ANA-S02, ANA-S13.

## Compararea surselor și calculele

GSC oferă agregate de căutare, inclusiv detalii limitate de confidențialitate. Clickurile nu sunt sesiuni GA4. Datele zilnice GSC folosesc America/Los_Angeles; GA4 folosește fusul proprietății. O etichetă identică de dată nu aliniază automat expunerea. Referințe: ANA-S17, ANA-S19, ANA-S25.

Înainte de join, definește o cheie și o mapare URL versionată: host, protocol, path, case, slash final, redirect/canonical și sensul fiecărui parametru. Păstrează în aria autorizată originea și nemapatele. Nu șterge parametri de produs/limbă/filtrare doar pentru a crește rata de potrivire.

Agregă separat la granularitatea comună justificată, verifică unicitatea cheii, cardinalitatea și totalurile înainte/după. Un join page-query cu page-day poate multiplica sesiunile. Nu deduce identitatea persoanei ori interogarea individuală din aceste agregate. Pentru transformări atribuite, Robert primește contractul și criteriile.

Calculează determinist; raportează numărătorul și numitorul lângă rată. Nu media rate neponderate, nu însuma persoane distincte și nu trata poziția medie drept rang fix. CTR folosește impresiile compatibile; fără numitor, rata este nedefinită. Referință: ANA-S18. Diferența în puncte procentuale și variația relativă au etichete separate; baseline zero nu permite formula obișnuită de creștere.

## Poarta de predare

Închide cu una dintre decizii: date adecvate întrebării, adecvate numai descrierii, neconcludente sau acces/blocaj precis. Explică de ce, ce analiză este afectată și cel mai mic pas care poate rezolva lipsa. Păstrează probele minimizate în dosarul clientului, iar biblioteca generală fără exporturi de client.

