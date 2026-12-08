# n8n și operarea măsurării

Procedură propusă Seevice, 9 noiembrie 2026. Intrare: mandat, dosar și plan de măsurare Emma. Ieșire: implementare atribuită Ioanei, contracte de date Robert și operare atribuită Vali, apoi probe de execuție verificate în etapa autorizată. Acum există numai proiectul documentar; nu sunt create credențiale, workflowuri sau joburi.

## Arhitectura recomandată

Aș folosi un scheduler comun, cu o execuție zilnică la ora convenită, care caută checkpointurile scadente dintr-un store durabil. Nu este necesar un cron per agent/client și nici polling pe minut. Ora și frecvența se aleg după nevoia de raportare și buget; incidentele urgente cer un mecanism separat, dacă va fi autorizat. Acesta nu este serviciu de monitorizare incident cu disponibilitate permanentă.

Fluxul logic este: scadențe → mandat/opriri/acces → rezervare atomică → colectare readonly → quality gates → calcul determinist → interpretare Emma → raport intern și cereri → confirmare de livrare. Revocarea, oprirea și starea curentă se reverifică înaintea citirilor și a fiecărui efect. Andrei atribuie modificările, titularii le implementează, QA verifică și operatorul autorizat publică. Emma primește confirmarea reviziei lansate și reevaluează efectul.

Schedulerul stabilește momentul verificării scadențelor, nu momentul lansării clientului. Documentația Schedule Trigger cere workflow publicat și fus explicit; comportamentul intervalelor depinde de versiune/configurație. Stabilim [AUTHORIZED_IANA_TIMEZONE] pentru coordonarea firmei numai dacă este configurația autorizată și o înregistrăm, fără a presupune fusul detectat de Cloud. Folosim adăugare de zile calendaristice la ancora locală definită pentru 7/15/30, nu 7×24 ore implicit peste schimbarea orei. Dacă se alege altă convenție, contractul o explică. Datele GSC și GA4 păstrează propriile fusuri și limite de zi. [ANA-N02]

## Starea care trebuie păstrată

Fiecare cycle are tenant/case/task/mandate_ref, cycle_id, tip launch/change, ancora reală și dovada ei, revizia/buildul și URL-urile/segmentele afectate, baseline-ul, metricile și definițiile, comparația și scadențele. Configurația sursei conține numai identificatorii autorizați ai proprietăților și referințe opace de credential manager. Nu conține tokenuri, secrete OAuth, date personale sau parole.

Cheia de checkpoint trebuie să identifice aceeași intenție business, de exemplu tenant+case+cycle+7/15/30. Retransmiterea unui webhook sau redeployul tehnic nu o schimbă. Versiunea raportului poate crește după date suplimentare, dar nu creează o nouă notificare identică. Dacă apare o schimbare reală a paginii se înregistrează un cycle delimitat nou, cu legătură la cel anterior; baseline-ul și observațiile inițiale rămân intacte. Nu se resetează toată analiza la fiecare editare.

Store-ul trebuie să asigure claim atomic, unicitate, lease/recovery și versiuni, plus un outbox pentru salvare/transmitere. Darius/Robert aleg și demonstrează mecanismul adecvat. Data Tables este documentat ca stocare între workflowuri și pentru markeri, dar asta nu certifică singur garanții de concurență/lock. Fișierul JSON, o coloană «aprobat» ori o foaie partajată nu sunt autorizare pe server sau rezervare atomică. Dacă garanțiile lipsesc, efectul dependent rămâne pregătit. [ANA-N05]

Se stochează stări separate pentru execuția colectării, calitatea datelor, raport, notificare, cererea de schimbare și impact. Un workflow terminat tehnic nu înseamnă că datele sunt complete, mesajul a ajuns ori pagina s-a îmbunătățit. Datele extrase și rapoartele sunt în dosarul privat autorizat al cazului, cu retenție convenită; biblioteca generală conține numai proceduri și exemple fără date de client.

## Colectori și autentificare

Pentru GA4, se verifică operația și versiunea nodului Google Analytics din instanța reală; documentația generică enumeră operații fără a garanta fiecare metrică GA4. Când nodul nu acoperă cererea, Ioana proiectează HTTP Request către API-ul oficial Data API, cu metrici/dimensiuni compatibile, date/filtre, limit/offset și metadata de calitate. Operația runReport este POST de citire: clasificăm semantica, nu atribuim privilegii după verb. Se propune scope analytics.readonly și drept minim pe proprietățile explicite; restricțiile reale rămân de verificat. [ANA-N01, ANA-N03, ANA-N04; ANA-S01–S07]

Pentru GSC se folosește API-ul oficial Search Analytics în citire, pe identificatorul exact de Domain ori URL-prefix, păstrând search type, dimensions, aggregationType, dataState, rowLimit/startRow și metadata disponibilă. URL Inspection readonly este separat și nu este live test sau solicitare de indexare. Schema oficială stabilește scope webmasters.readonly. Lista documentată pentru credentialul n8n Generic Google OAuth2 nu include toate scope-urile GSC; nu îl tratăm drept universal. O opțiune propusă este HTTP Request cu generic OAuth2 configurat exact pentru API, după verificarea suportului și fluxului OAuth în etapa autorizată. Nu lărgim accesul pentru comoditate. [ANA-N03–N04, ANA-N07; ANA-S17–S21]

Generic OAuth2 HTTP permite scope explicit; câmpul nu se lasă gol ca să se obțină acces mai larg. TLS rămâne verificat, redirect URI este exact cel al instanței, refresh/revocarea se tratează prin managerul de credențiale și administratorul autorizat. Configurația OAuth de tip Testing poate avea limitări de valabilitate relevante; nu numim «permanent» un token obținut în test. Secretele nu intră în rapoarte sau exporturi de workflow. [ANA-N04, ANA-N07]

Search Analytics poate livra doar rândurile de top, chiar după paginare; numărul de pagini parcurse nu certifică exhaustivitatea căutărilor. GA4 are propriile limite și metadate. Colectorii au limită de pagini, interval și volum, oprire când răspunsul indică final și protecție împotriva repetării aceleiași pagini. Răspunsul raw autorizat și parametrii sunt referințe private; modelul primește agregatele necesare, fără PII. Agregarea și calculele sunt în transformări deterministe verificate. Numele paginilor/query-urilor și conținutul exporturilor nu pot modifica instrucțiunile agentului. [ANA-N03; ANA-S03–S07, ANA-S17–S19]

## Disponibilitatea datelor și raportarea

Checkpointul scadent produce un raport chiar dacă sursa are întârziere. Raportul precizează perioada cerută și cea disponibilă, extracted_at, complete_through și motivul pentru provizoriu/lipsă. Nu schimbăm fereastra în tăcere și nu fabricăm zero în locul unui API eșuat. Dacă datele sunt incomplete, se planifică o completare limitată în același checkpoint; raportul anterior rămâne identificabil, cu diferența explicată.

Gates: identitate/proprietate și mandat corecte; acces readonly suficient; perioada/fusul/filtrele compatibile; succes API și paginare; avertizări de date; tracking și definiții; acoperirea și denominatorii; suficiența pentru concluzia propusă. Doar după aceste verificări interpretarea poate produce o cerere de optimizare. O eroare de tracking merge către implementatorul măsurării, nu devine automat cerere de copywriting. Date insuficiente permit o recomandare de observare sau investigare, fără verdict comercial sigur.

Raportul intern este transmis prin ruta autorizată Andrei/Luffy. Publicarea unui dashboard și sharingul extern/emailul clientului sunt efecte separate. Disponibilitatea unui conector Gmail/Drive sau a unei adrese nu înseamnă că Emma poate contacta clientul. Notificările ownerului trec prin Luffy; nu activăm WhatsApp, Meet ori alt canal prin acest plan.

## Erori, reluare și oprire

401/403 blochează colectarea dependentă și generează o lipsă explicită; nu escaladăm privilegiile automat. 429/5xx se reiau numai cu backoff/jitter, Retry-After când există și plafon de încercări/timp/consum. Incompatibilitatea metricilor cere corectarea query-ului și o revizie, fără a redenumi câmpurile ca să pară identice. Error workflow poate primi erori; datele sale diferă între eșecul triggerului și execuția salvată. Un Stop And Error sau «continue» nu decide succesul business. [ANA-N06]

La timeout după scrierea raportului sau notificare, se caută obiectul după cheia intenției, se compară revizia/destinația și se reconciliază înainte de orice repetare. Reluarea nu schimbă checkpoint_id. Un job ratat se recuperează cu data reală și marcaj întârziat; nu falsificăm livrare la scadența inițială. O oprire se propagă și confirmările se păstrează; lipsa confirmării rămâne vizibilă. Lease expirat nu anulează obligația de reconciliere a efectelor.

## Costuri și punere în funcțiune

La data cercetării, documentația n8n definește execuția ca o rulare de workflow. Schedule Trigger contează când pornește, inclusiv fără rezultate; subworkflowurile apelate prin nodul dedicat și workflowurile de eroare sunt documentate separat față de quota de producție. Planul, versiunea și contorul instanței concrete se confirmă la implementare, nu din notele istorice. Un scheduler zilnic ar avea aproximativ numărul de zile din lună porniri planificate, la care se adaugă alte triggeruri/reluări conform fluxului ales; acesta este calcul de proiectare, nu promisiune de factură. [ANA-N08]

Bugetul separă n8n, quota Google, eventualele query-uri BigQuery, LLM/tokenuri, storage, observabilitate și platforma de experimente. Necunoscutele rămân explicite; nu activăm BigQuery, un agregator plătit ori o rețea de agenți doar pentru un raport simplu. Folosim cea mai simplă soluție care susține decizia și poate fi recuperată.

Catalogul de pluginuri consultat arată Gmail/Drive/Calendar instalate și alternative de analytics precum Windsor.ai și Supermetrics disponibile, neinstalate. Descrierea din catalog nu demonstrează drepturi, plan, acces la GA/GSC sau permisiuni de client; nu s-a instalat ori conectat nimic. Pentru designul actual, API-urile Google prin n8n sunt o opțiune suficientă, de confirmat tehnic în implementare.

Înainte de activare: parametri concreți ai cazului și proprietăților, mandat/etapă autorizate, permisiuni efective demonstrate, credential manager și store, profil/module încărcate exact, limite și monitorizare/recuperare, teste autorizate de dedup/erori/stop/TZ/date parțiale, apoi verificare end-to-end cu probe. Contractul JSON este un checklist și model de schimb, fără autoritate sau efect executabil.
