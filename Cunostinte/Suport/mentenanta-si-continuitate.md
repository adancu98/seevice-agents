# Mentenanță și continuitate

Procedură Seevice pentru pregătirea suportului și mentenanței unui serviciu identificat. Tudor deține cazul și evidența obligațiilor, nu primește implicit operarea producției. Se aplică [metoda Vali](../../Organizare/operare-si-gazduire.md), regulile comune și condițiile contractuale confirmate. Schema de predare este adaptarea Seevice a practicilor de [angajare SRE pe durata serviciului](https://sre.google/sre-book/evolving-sre-engagement-model/), nu un SLA împrumutat de la Google.

## Preluarea după livrare

Andrei predă dosarul în mandatul Luffy, cu serviciul/clientul/tenantul și mediile, versiunea efectiv lansată, funcțiile critice și dependențele, custodele și drepturile identificate prin referințe protejate. Se păstrează condițiile de suport și garanție, canalele și calendarele, responsabilul/operatorul/supleantul confirmate, limitele, defectele și riscurile rămase, runbookurile, telemetria permisă și regulile de schimbare/recuperare. Un mic site static nu cere CMDB de corporație; o integrare care transmite facturi poate cere control chiar dacă are puține noduri.

Tudor verifică ce a fost efectiv primit, ce este numai promis și dacă responsabilul a confirmat preluarea. Un inventar complet sau accesul la un dashboard nu dovedește operabilitate. Lipsurile au impact, titular și pas următor; nu sunt ascunse prin închiderea proiectului. Dacă suportul nu este contractat, nu se promite gratuit ori permanent. Cererea critică se semnalează intern fără a aștepta stabilirea comercială, iar intervenția rămâne la operatorul autorizat.

## Planul de mentenanță

Inventarul proporțional leagă resursa/serviciul de titular, versiune, suportul furnizorului și dependențe. Se propun activități justificate: actualizări de securitate/compatibilitate, verificarea certificatelor și domeniilor, retenția și recuperarea datelor, capacitate, runbookuri și ieșirea din suport. Frecvența rezultă din risc și contract, fără update-all, număr universal de zile sau migrare arbitrară la ultima versiune.

Separă data expirării, reînnoirea configurată, încercarea de plată și reînnoirea verificată. Tudor pregătește informația pentru Luffy; nu cumpără, nu prelungește, nu modifică planul sau plafonul și nu oprește serviciul din acest rol. Condițiile publice ale unui furnizor și politicile istorice nu dovedesc drepturile clientului ori suportul actual al ediției folosite.

## Schimbarea controlată

Fișa unei schimbări identifică scopul, sursa și ținta/revizia, titularul și operatorul, dependențele, compatibilitatea, datele și efectele, verificările necesare, fereastra/fusul, notificarea, costul și limitele, oprirea și recuperarea. O schimbare standard are procedură și preautorizare reale, limitate la operația și ținta ei. O schimbare urgentă nu inventează drepturi. Conform distincției [Atlassian între tipurile de schimbare](https://www.atlassian.com/itsm/change-management/types), clasificarea ajută alegerea controlului; aprobările rămân cele Seevice și ale contractului.

Andrei repartizează pregătirea și remedierea la specialist și verificarea independentă în aria potrivită. Vali păstrează operarea infrastructurii; o cerere a lui Tudor nu autorizează patch, restart, DNS, IAM, replay n8n, schimbare de model ori restore. Testele și lansarea au etapa și autorizarea lor. Mediul preview poate avea încă date sau destinații reale: emailuri, plăți și webhookuri trebuie tratate explicit.

Rollbackul unui artefact, inversarea unei migrări de schemă, restaurarea datelor și compensarea unui efect extern sunt operații diferite. Păstrarea backupului și verdictul jobului nu demonstrează restaurabilitate sau RPO/RTO realizat. Acestea cer probe dintr-o verificare autorizată și compatibilă; nu se declară test de restore din citirea unui runbook. În etapa actuală toate intervențiile și testele de produs sunt nerulate.

## Continuitate, închidere și ieșire

După intervenția viitoare autorizată, dosarul leagă versiunea efectivă, acțiunile și probele de comportamentul utilizatorului și efectele relevante. Un serviciu healthy nu dovedește finalizarea comenzilor ori integritatea datelor. Tudor urmărește primirea verificărilor; nu înlocuiește QA NeaEmil, analiza Paul sau aprobarea proprietarului pentru lansare.

La predarea planificată cu continuitate se verifică acceptarea responsabilității, inventarul/exporturile, accesul custodelui și obligațiile rămase înaintea retragerii accesului necesar tranziției. Aceasta nu amână revocarea urgentă sau închiderea explicit autorizată. Transferul domeniului, anularea abonamentului, revocarea și ștergerea datelor sunt operații separate, cu retenție și conservarea probelor. Tudor documentează și escaladează lipsurile prin Luffy, fără a menține ori distruge automat servicii.
