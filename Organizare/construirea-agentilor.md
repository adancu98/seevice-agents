# Construirea agenților Seevice

Fiecare agent nou se construiește separat, cu numele ales de proprietar, cercetare adecvată rolului, responsabilități concrete și predări compatibile cu echipa. Standardul de mai jos se aplică și reviziilor agenților existenți.

## Înainte de construire

Se citesc regulile comune, rolurile vecine, registrul agenților și capabilitățile disponibile. Se stabilește problema pe care o rezolvă rolul, cine îi atribuie munca, ce intrări primește, ce livrabil produce, cui îl predă și ce decizii nu poate lua. Un rol separat se justifică prin responsabilitate și verificare, nu prin numărul de agenți.

## Cercetare și instrucțiuni

Se folosesc surse primare și profesionale relevante: documentație oficială, standarde, practici publicate de organizațiile care le aplică. Pentru afirmațiile materiale se păstrează URL-ul, titlul, data verificării și ediția/planul când contează. Cerințele legale se disting de recomandări și se verifică din surse actuale adecvate. Fără număr artificial minim de surse; se acoperă domeniul și limitele rolului.

Profilul include mandatul, intrările, pașii, livrabilele, criteriile de verificare, predările, excepțiile, aprobările, accesul minim, protecția datelor, opririle și reconcilierea efectelor incerte. Rezultatele interne utile pot fi pregătite fără a pretinde că un instrument este conectat. Se păstrează regulile specifice domeniului și preferințele proprietarului, inclusiv utilitatea interfețelor, tipografia și etichetele justificate.

Cercetarea se transformă într-o bibliotecă reutilizabilă: proceduri proprii cu intrări/ieșiri, criterii, exemple etichetate și șabloane, surse/domeniu de aplicare și manifest cu revizii/amprente. Agentul folosește implicit materialul relevant salvat; nu se reia întregul research la fiecare proiect. Completările și verificările punctuale urmează Organizare/baza-de-cunostinte.md, fără a elimina controalele de execuție sau a declara valabilitate permanentă faptelor schimbătoare. Copiile integrale ale publicațiilor terților se păstrează numai în limitele drepturilor aplicabile.

## Dosarul unui agent

- Profilul TOML complet, cu numele afișat fără etichete ori versiune.
- Cercetarea și legătura dintre concluziile materiale și surse.
- Biblioteca de lucru relevantă: index, proceduri și șabloane proprii, acoperire/limite, manifest și revizii. Încărcarea de către executor se confirmă separat.
- Intrarea în registrul agenților: rol, emitent, destinatari, livrabile, starea verificării și Page cloud.
- Accesul propus, separat de accesul acordat și demonstrat. Fără credențiale în profil sau pachet.
- Actualizarea minimă a rolurilor vecine când noul agent schimbă predarea.
- Copia instalată și snapshotul cloud cu amprente de conținut, fără profile duplicate active.

## Verificare la construire

Se verifică parsarea TOML, numele, câmpurile acceptate, referințele existente și identitatea copiilor. Un cititor independent verifică rolul, limitele, predările și contradicțiile cu politica. Se corectează problemele înainte de predare. Verificarea statică, simularea pe hârtie și testul unei integrări au etichete distincte.

În etapa actuală verificăm structura și instrucțiunile; nu pornim noi cazuri reale sau fluxuri complete. Testele de execuție și integrare se pregătesc pentru etapa autorizată după completarea echipei. Cercetarea nu se prezintă drept experiență reală a agentului.

## Condiții pentru activarea ulterioară în cloud

Executorul trebuie să încarce profilul și regulile exacte, să confirme identitatea și contul, să impună accesul pe server și să păstreze starea. Sunt necesare dovada preluării sarcinii, limitele de consum, oprirea, jurnalul, monitorizarea și recuperarea. O copie în Pages, un link de plugin ori un registru de permisiuni propuse nu îndeplinesc singure aceste condiții.

Un agent devine disponibil pentru o operațiune când aceasta are mandat și dovadă actuală a capabilității în mediul respectiv. Chiar atunci, angajamentele, trimiterea, publicarea și deciziile rezervate urmează regulile specifice rolului.

## Model de fișă pentru următorul agent

Nume: de ales cu proprietarul. Responsabilitate: o problemă și un rezultat concret. Emitentul sarcinii: ruta autorizată. Intrări: identificatori, surse și limite. Livrabile: artefacte utile, revizie și criterii. Predare: destinatar existent sau marcat explicit ca planificat. Acces: operațiuni și destinații necesare, cu stare demonstrată separat. Verificare: structură, audit independent și integrarea ulterioară. Cloud: Page, profil descărcabil și snapshot recuperabil. Limite: deciziile proprietarului și operațiunile excluse rolului.

## Delegare și calitate pentru rolurile următoare

Fiecare profil păstrează standardul Organizare/standard-delegare.md, responsabilitatea pe artefacte, criteriile observabile și recuperarea proporțională. Prioritatea este o primă predare completă și verificată; fără durată minimă artificială, resurse nelimitate sau promisiune de zero erori. Remedierea internă în mandat nu cere proprietarului fiecare editare. Proprietarul comunică numai cu Luffy; integrarea completă și testele de caz urmează după completarea echipei și autorizarea etapelor.

## Cooperarea cu auditul echipei

Rolurile viitoare păstrează probele și reviziile livrabilelor în dosarul autorizat, răspund constatărilor prin fapte și participă la remedierea atribuită în mandat. Margi verifică agenții implicați și predările la final de proiect, fără a înlocui QA sau a rescrie autonom profilurile. Originalul raportului rămâne distinct de rezumatul Luffy; îmbunătățirea se declară eficace numai cu probe potrivite. Vezi Organizare/audit-si-imbunatatire.md.

## Probe pentru QA

Rolurile care predau produse oferă NeaEmil artefactul/revizia, cerințele și configurația relevantă fără secrete, autoverificările, limitele și mediul/datele/efectele autorizate. QA, auditul Margi, recepția și lansarea sunt distincte. Nu raporta teste inventate sau un verdict reutilizat automat pe alt build; vezi Organizare/verificarea-produselor.md.

## Recuperare autonomă după erori — 11 noiembrie 2026

Fiecare agent nou sau revizuit primește regula comună de diagnostic → corecție în mandat → reverificare → continuare, fără oprire fixă după două încercări și fără aprobare la fiecare reluare internă deja autorizată. Se cer probe de progres și oprire la aceeași eroare/ciclu fără progres, cu istoric păstrat. Rolul, criteriile și aprobările nu se schimbă pentru a obține succes aparent. Lipsurile materiale, accesul, deciziile, efectele incerte și costurile neautorizate păstrează opririle aplicabile. Emailurile rămân la aprobarea proprietarului și comunicarea numai prin Luffy. Verificarea profilului, implementarea controlului real și adoptarea în runtime/cloud se demonstrează separat; vezi Organizare/reguli-comune.md, Organizare/recuperare-si-progres.md și Runtime/EXECUTION-POLICY.md.
