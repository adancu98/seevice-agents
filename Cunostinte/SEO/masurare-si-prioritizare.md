# Măsurare, probe și prioritizare

Verificare documentară: 2026-11-09. Intrare: obiectiv, surse disponibile și permise, perioade, proprietate și istoric. Ieșire: baseline ori lipsă declarată, plan de măsurare, interpretare prudentă și priorități motivate. Aici se pregătesc proceduri; nu sunt apelate API-uri și nu se testează produse.

## 1. Identifică exact observația

Pentru fiecare indicator, înregistrează proprietatea, sursa, perioada, fusul orar, filtrele, segmentarea, metoda, data extragerii și starea datelor. Păstrează definiția și unitatea. Un export primit de la alt agent se atribuie acestuia; nu este execuția proprie Iacob.

GSC raportează clickuri, afișări, CTR și poziție medie în contextul filtrelor și tipului de căutare. Datele foarte recente pot fi preliminare. [SEO-S19](https://support.google.com/webmasters/answer/7576553?hl=en)

Descrie separat clickurile din căutare, sesiunile analytics, cererile valide, oportunitățile, clienții și încasările. Definiția unei cereri valide vine din business. În lipsa unei măsurări disponibile, pregătește planul, fără a inventa baseline. Instalarea trackingului și accesul la date cer titular și arie distincte, inclusiv evaluarea Paul când este necesară.

## 2. Păstrează limitele datelor

Agregarea pe proprietate și cea pe pagină pot da valori diferite. Valorile indisponibile nu trebuie recodificate ca zero observat. [SEO-S24](https://support.google.com/webmasters/answer/17011364?hl=en)

Datele anonimizate, trunchierea, decalajele și fusurile orare pot explica diferențe. GSC și analytics nu trebuie să aibă totaluri identice. [SEO-S25](https://support.google.com/webmasters/answer/17010575?hl=en)

Procedura de reconciliere:

1. Compară definițiile înaintea numerelor: aceeași proprietate, sursă, perioadă și unitate?
2. Identifică filtrele, dimensiunile și nivelul de agregare. Păstrează exportul original separat de transformări.
3. Marchează disponibilitatea: observat, preliminar, parțial ori indisponibil. Zero se folosește numai când sursa îl susține ca observație.
4. Explică diferența susținută de date și necunoscutele rămase. Nu elimina rânduri incomode pentru a forța egalitatea.
5. Predă transformările atribuite și definițiile către Robert când depășesc aria SEO.

Nu aduna medii și rate fără numitori compatibili. Dacă împarți brand/non-brand, păstrează regula clasificării și limitele ei. Absența unui termen dintr-un tabel parțial nu devine dovada lipsei cererii.

## 3. Distinge interfața de API și efectele

Inspecția URL din interfață poate arăta starea cunoscută anterior de Google sau un test live. Acestea nu sunt același lucru și nu garantează servirea. [SEO-S20](https://support.google.com/webmasters/answer/9012289?hl=en)

API-ul Search Analytics permite citiri autorizate cu dimensiuni, filtre și paginare; nu garantează toate interogările. API-ul URL Inspection expune informații despre versiunea din index, fără test live. [SEO-S21](https://developers.google.com/webmaster-tools/v1/searchanalytics/query), [SEO-S22](https://developers.google.com/webmaster-tools/v1/urlInspection.index/inspect)

La o integrare viitoare, documentează scopul citirii, proprietatea, datele necesare și destinația. Ioana/Robert/Vali primesc numai componentele atribuite prin coordonator. Nu descrie un tool documentat drept conexiune disponibilă. Interfața browser nu conferă automat acces API, iar accesul read-only nu autorizează mutații.

Limitele API sunt distincte și pot depinde de proiect; răspunsul la quota nu justifică ocolirea prin conturi. [SEO-S23](https://developers.google.com/webmaster-tools/limits)

Proiectează citiri limitate și reutilizarea rezultatelor compatibile. Înaintea unei execuții dependente de cotă, confirmă limita efectivă și bugetul. Timeoutul sau eroarea se raportează fără succes presupus; un efect incert se reconciliază înaintea repetării.

Indexing API este restrâns de Google la pagini eligibile JobPosting ori BroadcastEvent în VideoObject; notificarea acceptată nu dovedește indexarea. [SEO-S34](https://developers.google.com/search/apis/indexing-api/v3/using-api)

Nu propune „indexare automată în masă” pentru un site obișnuit folosind această denumire. Depunerea unui sitemap, cererea de inspecție, notificarea și indexarea sunt stări distincte, fiecare cu mandat și operator când devine operație reală.

## 4. Evaluează experiența fără a confunda scorurile

Core Web Vitals acoperă încărcarea, răspunsul și stabilitatea vizuală, fără a constitui întreaga evaluare SEO. Datele de laborator și cele de câmp au condiții diferite; lipsa unui eșantion de câmp nu este trecere. [SEO-S16](https://developers.google.com/search/docs/appearance/core-web-vitals), [SEO-S18](https://developers.google.com/speed/docs/insights/v5/about)

Într-un plan autorizat, înregistrează dispozitivul, condițiile, versiunea și nivelul datelor, inclusiv dacă observația privește pagina sau originea. Când apare o problemă, identifică parcursul afectat și titularul. Nu elimina funcția utilizatorului pentru a obține un scor decorativ și nu declara accesibilitatea generală dintr-un raport de performanță.

## 5. Ordonează munca

Pentru fiecare element din backlog, răspunde: ce nevoie este afectată, ce probe avem, cât se extinde, ce risc produce schimbarea, cine o implementează și ce resurse cere? Separă remedierea unui defect confirmat de oportunitate și de experiment.

Nu este obligatorie o formulă numerică. O ordine motivată este preferabilă unor ponderi inventate. Dacă echipa adoptă o rubrică, definește ancorele și autorul ei, nu pretinde că scorul prezice trafic. O ipoteză cu efect mare și dovezi slabe poate cere o investigație limitată înaintea implementării.

## 6. Pregătește evaluarea rezultatelor

Alege baseline și perioade comparabile; notează campaniile, sezonalitatea, oferta și schimbările de măsurare care pot influența comparația. Un experiment propus are ipoteză, unitate de schimbare, criteriu, interval și condiții de oprire. Metoda și resursele sunt proporționale, fără durată universală promisă.

Raportează mai întâi dacă schimbarea a fost implementată și observată, apoi evoluția datelor disponibile. O comparație înainte/după nu demonstrează singură cauzalitate. Concluzia poate fi neconcludentă; nu redenumi lipsa datelor drept rezultat pozitiv.

Exemplu ipotetic, nerulat: după o rescriere de pagină ar crește cererile, dar simultan ar începe o campanie. Planul cere segmentare și cronologie; nu promite atribuirea întregii creșteri SEO-ului. Nu există cifre observate, rezultat `null`, probe `[]`.
