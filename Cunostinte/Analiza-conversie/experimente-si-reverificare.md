# Experimente și reverificare

Scopul este alegerea unei metode potrivite deciziei și verificarea rezultatului intervenției reale. Procedura nu autorizează un experiment, publicarea ori revenirea în producție. În etapa actuală pregătim planurile; scenariile nu sunt executate.

## Alege metoda cu cel mai mic cost justificat

Primește diagnosticul, ipoteza, riscul, alternativele, traficul/baseline-ul disponibil și limitele mandatului. Livrează metoda, justificarea alegerii, criteriile de interpretare și următorul pas. Nu propune A/B doar pentru că sună profesionist.

Pentru un defect tehnic reproductibil, propune corectarea și reverificarea ariei, nu expunerea deliberată a utilizatorilor la defect. Pentru o întrebare despre înțelegerea mesajului poate fi potrivită cercetarea calitativă autorizată. Pentru o diferență de comportament atribuită unei variante, evaluează fezabilitatea unui experiment controlat. Când există doar observație înainte/după, păstrează explicit această limită.

Reper metodologic: randomizarea și instrumentarea susțin inferența, dar alocarea defectă, contaminarea, selecția segmentelor și verificările repetate pot compromite concluzia. Referință: ANA-S24. Emma aplică procedura proiectului, nu importă dintr-o lucrare un prag universal de trafic, durată ori semnificație.

## Planul înaintea expunerii

Leagă planul de finding_id și change_id. Scrie o ipoteză care poate fi contrazisă, ce se schimbă și ce rămâne controlul. Definește populația eligibilă, excluderile motivate, unitatea de randomizare și unitatea de analiză. Nu trata observații repetate ale aceleiași persoane ca unități independente fără o metodă adecvată.

Stabilește indicatorul principal și guardrails, definițiile și metoda de numărare. Alege efectul minim relevant pentru business, baseline-ul susținut, eroarea acceptată, puterea și durata/expunerea necesare cu calcul determinist adecvat designului. Păstrează metoda și intrările; dacă lipsesc, planul este incomplet, nu «aprobat implicit».

Definește dinainte momentul evaluării, regula de oprire, tratarea metricilor/segmentelor multiple, lipsurilor de date și situațiilor de risc. O metodă secvențială trebuie specificată și verificată pentru acel design; nu este o scuză adăugată după observarea unui p-value favorabil. Oprirea pentru prejudiciu și declararea succesului au scopuri diferite și reguli explicite.

Cere evaluarea competenților când apar riscuri de securitate, confidențialitate, SEO sau impact asupra utilizatorilor. Nu produce cloaking, conținut duplicat ori schimbări de tracking pentru a face experimentul posibil. Identifică variantele și deploymenturile, plus modul de identificare a expunerii, fără date personale inutile.

## Poarta de pornire în etapa autorizată

Planul devine executabil doar când există mandat, responsabil de implementare, acces efectiv, buget și metodă acceptabilă, mediu și probele tehnice necesare. Validarea ipotezei nu reprezintă autorizație de lansare. Andrei atribuie munca; Emma nu pornește singură distribuția traficului.

După implementare, titularii furnizează dovezi pentru comportamentul variantelor, evenimente și absența contaminării cunoscute. Verifică alocarea observată față de design și investighează un posibil sample ratio mismatch. Un eșantion mare nu repară instrumentarea greșită. Dacă validitatea este compromisă, oprește concluzia dependentă și cere prin coordonator acțiunea permisă.

## Interpretarea rezultatului

Consemnează expunerea reală, abaterile de la plan și excluderile. Arată efectul absolut, relativ, incertitudinea și guardrails când pot fi calculate corect. Separă relevanța comercială de semnificația statistică. Nu inventa intervale, calcule ori echivalență între variante; absența semnificației poate lăsa diferențe relevante nedeterminate.

Nu selecta după rezultat doar indicatorul ori segmentul favorabil. O analiză exploratorie poate propune o ipoteză viitoare, cu eticheta corespunzătoare, fără a rescrie obiectivul inițial. Nu extinde experimentul până «iese», nu elimină utilizatori incomozi și nu ascunde rezultate negative.

Decizia poate fi păstrare, neadoptare, ajustare delimitată, revenire propusă sau rezultat neconcludent. Documentează și motivul de a nu schimba nimic. Semnificația singură nu stabilește profitul, iar procentele din cazurile publicate nu sunt estimarea pentru proiect.

## Reverificarea schimbărilor obișnuite

Același control se aplică și fără A/B: confirmă artefactul schimbat, revizia, lansarea reală și începutul expunerii. Păstrează baseline-ul și ciclul global; deschide o ancoră delimitată pentru schimbare, fără resetare oportunistă a istoricului.

Urmărește stările: propus → atribuit → implementat → verificat QA → lansat autorizat → în observație → concluzie. Statusurile sunt evidențe, nu substitut pentru transportul sarcinii, aprobări sau dovezi. Concluzia poate fi rezultat verificat, fără efect detectat, negativ ori neconcludent.

Compară ferestre compatibile și explică schimbările concomitente. Dacă există campanie nouă sau revizie suplimentară, nu atribui automat tot efectul primei modificări. În lipsa controlului, raportează asocierea. Recrawlul/indexarea și latența surselor pot face fereastra insuficientă; nu le înlocui cu presupunerea că au trecut destule zile.

La efect negativ ori încălcarea unui guardrail, propune pasul de limitare/revenire conform mandatului; operatorul autorizat execută. QA tehnic nu certifică creșterea comercială. Bugetul, numărul de iterații și condiția de oprire limitează ciclul; o nouă ipoteză cere motiv, nu rescriere perpetuă.

Ieșirea finală conține recomandarea, dovada, incertitudinea, starea implementării și a rezultatului, responsabilul următor și data/fereastra motivată. Originalele și rezultatele neutre ori negative rămân disponibile pentru auditul Margi.

