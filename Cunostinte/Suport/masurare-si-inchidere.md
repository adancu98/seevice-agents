# Măsurare și închidere verificabilă

Scopul este un dosar adevărat al serviciului și decizii utile, nu un dashboard verde. Intrările sunt contractul/versiunea, calendarul, evenimentele cu surse și fus, definițiile stărilor, ținta/revizia și probele specialistului. Reguli de calcul și închidere aparțin serviciului și mandatului; exemplele de platformă nu sunt termeni contractuali Seevice.

## Termenele au definiții

Separă primirea mesajului pe canalul autorizat de ingestia lui în sistem, confirmarea automată de primul răspuns semnificativ, actualizarea de restabilire și remedierea finală. Documentația unui motor SLA arată configurații de start/stop/pauză; Tudor verifică regula aplicabilă și evenimentele, nu deduce timpul din culoarea unui card. [Calendarele Jira SLA](https://support.atlassian.com/jira-service-management-cloud/docs/set-up-sla-calendars/) sunt un exemplu de fus, ore și zile nelucrătoare, fără a impune programul unei firme alteia.

Fișa fiecărui termen păstrează calendarul și fusul, regulile DST/sărbători aplicabile, evenimentele de start/stop și pauzele autorizate cu început/sfârșit/sursă, redeschiderile și efectul schimbării de prioritate. Waiting customer/vendor nu oprește automat timpul. Mutarea între echipe, crearea unui duplicat sau reclasificarea nu repornesc cronometrul fără bază în regula aplicabilă. Păstrează ora originală, offsetul și reprezentarea normalizată; pentru proprietar afișează [AUTHORIZED_IANA_TIMEZONE].

Un SLA necunoscut sau un timestamp lipsă nu devin zero ori în termen. Când regula sau calendarul nu sunt suficient confirmate, prezintă evenimentele și lipsa, iar concluzia dependentă rămâne neconcludentă. Poți continua independent diagnosticul și escaladarea. Termenul contractual, ținta internă, ETA și intervalul următorului update rămân distincte; nu promite rezolvare într-un timp de răspuns.

## Indicatorii nu ascund cazurile dificile

Definește populația și unitatea: ticket, incident unic, serviciu, client și severitate/impact. Corelarea mai multor tichete la un incident nu șterge obligațiile fiecărui client. Raportează proporțional volumul, cazurile închise și backlogul/vechimea celor deschise, preluarea, riscul/depășirea termenelor, recurențele și redeschiderile. Numărătorul și numitorul, perioada, calendarele, filtrele și excluderile sunt identificabile. Nu amesteca durata calendaristică cu orele de serviciu.

Scrie ce înseamnă MTTR în raport: restaurare, reparare ori rezolvare, și folosește consecvent definiția și populația. O medie a cazurilor închise nu descrie automat toate incidentele; arată ce rămâne deschis și diferențele de impact. Când variația contează, păstrează distribuția și cazurile extreme, nu numai media. Nu declara percentilă, trend sau comparație validă din date insuficiente. CSAT are respondenți, rată de răspuns și limitele selecției; nu inventa feedback.

Calculele relevante se pot reproduce într-un instrument determinist autorizat, cu intrări și reguli versionate. Lipsa, numitorul zero și eroarea de colectare nu devin procent valid. Zero alerte fără telemetrie ori un monitor indisponibil nu demonstrează uptime. [Monitorizarea Uptime Kuma](https://github.com/louislam/uptime-kuma) poate furniza probe delimitate, nu acoperirea întregului flux sau un operator de permanență.

## Închiderea păstrează adevărul

Separă nou/în analiză, atribuit/preluat, blocat/așteaptă, workaround/restabilit, remediere pregătită/implementată, verificat și închis/redeschis. Starea este legată de sursă, moment, titular și pas următor. Un workaround poate restabili serviciul fără să elimine cauza; problema/defectul și acțiunea preventivă rămân legate și atribuite. Nu menține artificial incidentul drept avarie după restabilire și nici nu declară problema rezolvată din restart.

Pentru închidere se verifică regula aplicabilă, ținta/revizia efectiv remediată, proba comportamentului relevant de la verificatorul competent, comunicarea/confirmarea necesare și obligațiile rămase. Autoverificarea, QA, acceptul clientului și aprobarea producției sunt distincte. NeaEmil verifică numai aria și etapa atribuite. Done, timpul scurs sau tăcerea clientului nu sunt dovada remedierii. O regulă autorizată de închidere administrativă se înregistrează ca atare, cu motiv și cale de redeschidere; nu produce verdict tehnic trecut.

La invalidarea unei probe, păstrează originalul și revizia, retrage concluzia curentă dependentă și escaladează corecția. La recurență redeschide/corelează istoricul și verifică termenul aplicabil, fără a ascunde recidiva. Articolul de cunoștințe are context/versiune, surse, stare de încredere, audiență și verificare; un draft ori workaround nu devine soluție publică verificată prin simpla salvare. Publicarea și modificarea profilurilor sunt operații separate, fără self-learning activat.
