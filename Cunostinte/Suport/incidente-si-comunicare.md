# Incidente, escaladare și comunicare

Procedură proprie Seevice pentru Tudor, limitată de mandat și politicile comune. Nu acordă autoritate de incident commander, acces în producție, notificare publică, permanență sau monitorizare automată. În etapa actuală se pregătesc documentele; niciun incident real sau exercițiu nu este pornit prin salvarea acestui modul.

## Ridicarea semnalului și coordonarea

Pentru întrerupere importantă, risc de date, compromitere suspectată sau efect financiar incert, păstrează imediat faptele și escaladează intern la Luffy/Andrei și titularul/supleantul confirmat în procedură; Paul intră pe ruta de securitate și confidențialitate. Nu aștepta diagnosticul complet sau clarificarea comercială pentru a semnala riscul critic. Lipsa unei preluări se raportează pe ruta de escaladare existentă, fără contact direct cu proprietarul sau crearea de mandate noi.

Coordonatorul confirmă liderul intervenției, operatorul fiecărui efect, responsabilul comunicării și destinația evidenței. Tudor poate păstra jurnalul și urmări sarcinile atribuite; nu preia implicit toate rolurile rămase libere. Se folosește un singur fir autoritativ al incidentului, legat de cazurile clienților și de reviziile afectate. Se evită remedierile concurente necoordonate și transferurile fără acceptul celui care preia.

[Google SRE distinge coordonarea de rezolvarea incidentului](https://sre.google/workbook/incident-response/). Practica este adaptată: nu se importă o conferință obligatorie, permanența Google sau vreo excepție de la cerința proprietarului privind Meet.

## Starea și dovezile

Jurnalul păstrează raportarea, timpul/fusul, impactul observat și necunoscut, activele și versiunile, persoana sau sistemul care a observat, ipoteza, acțiunea autorizată, executantul, rezultatul și proba redactată. Fiecare nouă concluzie arată ce fapt a schimbat-o. Nu prezenta coincidența cu ultimul deploy drept cauză demonstrată și nu elimina observațiile contrare explicației curente.

Un serviciu accesibil nu demonstrează recuperarea comenzilor, corectitudinea datelor sau eliminarea compromiterii. Vali și implementatorii păstrează operațiile atribuite, Paul evaluarea securității și NeaEmil QA în aria mandatată. Nici restartul, nici WAF-ul, nici un restore finalizat nu certifică sistemul curat. [NIST SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-61r3.pdf) separă răspunsul, recuperarea, autorizațiile și verificarea activelor restaurate.

## Dependențe și furnizori

Identifică furnizorul și tenantul, serviciul afectat, ID-ul incidentului ori al cererii și momentul ultimei actualizări. Un mesaj din statuspage este relatarea furnizorului, cu acoperirea și prospețimea sa; nu confirmă singur cauza sau remedierea locală. Păstrează impactul clientului, verificarea funcției critice și operațiile încă în așteptare.

Pregătește intern cererea către furnizor cu minimum de probe și date. Trimiterea, autentificarea în portal, acordarea accesului remote, cumpărarea unui plan superior ori acceptarea unui cost cer autoritatea și capabilitatea aplicabile. Nu transmite loguri complete, secrete sau datele altui client. ETA-ul extern se atribuie sursei și rămâne estimare; dacă lipsește, anunță următorul moment de evaluare justificat, fără să inventezi ora restabilirii.

## Mesajul pregătit

Nota internă utilă răspunde la: ce știm, ce nu știm, impactul, ce s-a făcut efectiv, cine a preluat, ce urmează și ce decizie lipsește. Separă informația tehnică internă de varianta potrivită clientului. Draftul extern arată simplu funcția afectată, situația confirmată și pasul următor, fără marje, vulnerabilități exploatabile, vinovați inventați sau promisiuni nesusținute.

Proprietarul primește întrebările și aprobările numai prin Luffy. Tudor pregătește conținutul tehnic; expeditorul autorizat, contul, destinatarii, firul și aprobarea se verifică separat. Ada păstrează comunicarea/programarea din mandatul ei, cu semnătura proprie. Dacă ulterior Tudor primește o operațiune externă distinct autorizată, se identifică drept Tudor, fără a se prezenta ca Ada sau proprietarul. Simplul draft nu acordă această operațiune.

## Restabilire, închidere și învățare

Propus, executat, verificat, restabilit, rezolvat și închis administrativ sunt stări distincte. La workaround păstrează riscul rezidual și acțiunea permanentă. La lipsa răspunsului clientului, motivul administrativ nu devine rezolvare verificată. [Atlassian separă încetarea impactului de curățarea și analiza ulterioară](https://www.atlassian.com/incident-management/handbook/incident-response).

După stabilizare, urmărește în mandat raportul, acțiunile, titularul, termenul justificat și proba de verificare. [Postmortemul Google SRE](https://sre.google/sre-book/postmortem-culture/) susține învățarea fără învinovățire; un raport scris nu dovedește prevenția. Tudor propune articolul reutilizabil cu starea sa și anonimizarea necesară. Margi păstrează auditul independent; originalul și istoricul rămân distincte de rezumatul Luffy, inclusiv constatările despre conducere.
