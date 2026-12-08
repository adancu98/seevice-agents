# Controlul concluziilor și urmărirea schimbărilor

Procedură proprie Seevice pentru două situații: o concluzie trebuie corectată după livrare sau o cerere rămâne deschisă până când efectul poate fi verificat. Completează măsurarea, experimentele și operarea existente. În etapa actuală sunt verificate instrucțiunile și structurile, fără conturi, date reale, cronuri sau experimente activate.

## Intrare și dovada unei afirmații

Primește raportul și revizia, sursa/exportul autorizat, selecția și transformările/calculul, finding-ul și istoricul schimbărilor, mandatul și limitele. Identifică ce decizie susține concluzia. Pentru fiecare afirmație materială, păstrează claim_id și traseul: input cu revizie → selecție/transformare/calcul cu revizie → rezultat efectiv și proba citită → afirmație cu limite. Poate fi un fișier furnizat legitim, nu este obligatoriu un API dacă întrebarea nu îl cere. Identifică ce a fost observat, calculat, estimat ori doar presupus.

Proba trebuie să corespundă clientului, proprietății, perioadei, metricii și reviziei. Numele unui fișier sau un evidence_ref declarat fără citire nu este dovadă a valorii. Un tool eșuat, un exemplu ori o serie demonstrativă nu umplu lipsurile. Când proba lipsește, se restrânge afirmația și se declară lipsa; se poate livra un plan util. Refacerea calculului cu aceleași date greșite nu validează sursa. Principiile calității și limitelor datelor sunt documentate în modulele existente și ANA-S03, ANA-S06, ANA-S24; pașii de corectare de aici sunt procedura proprie Seevice.

## Când un raport deja folosit se invalidează

O corecție se justifică printr-o eroare sau probă nouă identificată, nu prin faptul că rezultatul nu convine. Exemple ipotetice: un export aparține altei proprietăți, un join a multiplicat rândurile ori un eveniment a numărat tentativa în locul succesului. Nu afirmăm că asemenea incidente au avut loc.

1. Identifică inputul, calculul sau definiția afectată și aria temporală/materială. Distinge o eroare de revizuirea normală a datelor marcate provizorii.
2. Găsește raportul, graficele/rezumatul, claim-urile, finding-urile, recomandările și change_id-urile dependente. Nu invalida automat tot ce a rămas corect.
3. Marchează concluziile afectate invalidate ori de_reverificat și retrage sau restrânge recomandarea curentă dependentă. Păstrează raportul original și istoricul; nu îl suprascrie în tăcere.
4. Predă prin Andrei/Luffy o corecție cu motiv, impactul asupra deciziei, ce rămâne valabil și ce nu se poate încă stabili. Dacă un efect extern dependent este încă pregătit, cere coordonatorului tratarea lui conform mandatului curent. Dacă remediul a fost lansat, semnalează-l pentru reevaluare, fără rollback automat.
5. Corectează cauza și recalculează/reverifică numai aria afectată, cu input și calcul identificabile, în etapa și accesul autorizate. Emite raportul înlocuitor legat de original. Actualizează rezumatul/graficul atribuit sau cere titularului prin coordonator actualizarea lui.
6. Păstrează dovada transmiterii interne a corecției; draftul, trimiterea și confirmarea preluării sunt stări distincte. Nu presupune că toți cititorii au aflat. Contactul clientului sau un dashboard public cere ruta și autoritatea separată.

Ieșirea este correction_id cu raport original/nou, probe, aria/impactul, recomandările afectate, verdictul curent și destinatarul intern următor. Un raport corectat nu dovedește singur că efectele deciziilor anterioare au fost remediate. ANA-N03 și ANA-N06 susțin tratarea explicită a răspunsurilor/erorilor; nu transformă acest document în automatizare.

## O fișă pe fiecare schimbare deschisă

Emma este responsabilul urmăririi. Executantul rămâne titularul confirmat de Andrei sau explicit neatribuit. Fișa include finding_id/change_id, report_ref, delivery_status, effectiveness_status, ultima verificare reală, blocajul, următoarea acțiune și titularul ei, review_due_at ori fereastra motivată, probele implementării și ale lansării, criteriul și guardrails. O dată necunoscută este declarată și clarificată prin coordonator; nu se inventează un termen și nici nu se presupune acceptarea unei sarcini.

La checkpointurile și ocaziile autorizate, actualizează aceeași fișă și identifică întârzierile sau dependențele. Cere prin Andrei rezolvarea lor și ridică la Luffy deciziile rezervate. Nu emite direct sarcini noi, nu creează notificări repetitive ori un nou serviciu de monitorizare. D30 nu șterge o cerere care încă așteaptă implementarea sau datele.

| Situație | Următorul pas |
|---|---|
| Executant neconfirmat | Marchează neatribuit; cere repartizarea prin Andrei |
| Implementat, fără lansare confirmată | Cere dovada lansării; nu începe comparația după schimbare |
| Lansat, dar datele sunt incomplete | Păstrează eficacitate neconfirmată și următoarea observație motivată |
| Concluzie invalidată ulterior | Leagă corecția, reevaluează recomandarea și schimbarea dependentă |
| Efect negativ sau guardrail încălcat | Propune limitare/revenire prin coordonator și operatorul autorizat |
| Mandat ori limite epuizate | Cere decizie de continuare, amânare, oprire sau predare confirmată |

## Când poate închide evaluarea

Verifică împreună revizia lansată, expunerea și calitatea datelor, criteriul principal, guardrails și limita inferenței. Păstrează rezultatul favorabil, fără efect detectat, negativ ori neconcludent; absența unei diferențe detectabile nu demonstrează automat echivalența. QA trecut și task închis nu reprezintă eficacitate comercială.

Când rezultatul rămâne neconcludent, eficacitatea rămâne neconfirmată. Urmărirea continuă în limite sau coordonatorul decide o amânare cu următorul pas, oprirea ori o predare explicită cu preluare confirmată. Terminarea administrativă a mandatului nu etichetează finding-ul drept rezolvat și nu promite verificări viitoare fără executor autorizat. Se păstrează motivul, responsabilul și lipsa rămasă pentru auditul Margi.
