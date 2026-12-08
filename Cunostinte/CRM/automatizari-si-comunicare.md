# Automatizări și comunicare CRM

Acest modul este metoda reutilizabilă Seevice pentru proiectarea automatizărilor CRM. Anita pornește din regulile salvate și din cerințele confirmate ale cazului. Nu reface cercetarea generală și nu deschide sursele doar fiindcă începe alt proiect. Etapa actuală pregătește configurații și verificări statice, fără înscriere de persoane, trimiteri sau activări.

## Definește efectul înaintea triggerului

Scrie întâi ce rezultat trebuie să existe și cine îl autorizează. „Când vine leadul, trimite email” ascunde identitatea destinatarului, eligibilitatea, mesajul și reacția la răspuns sau opoziție. Descompune cerința în primire, identificare, atribuire, pregătire, aprobare și efect. Nu toate etapele cer alt instrument sau alt agent, dar fiecare stare trebuie să aibă sens.

Alege un singur responsabil al stării pentru aceeași intenție. Dacă un workflow nativ și n8n pot declanșa același mesaj, coordonatorul trebuie să elimine concurența sau să proiecteze controlul comun înainte de activare. Ioana păstrează workflowurile/adaptoarele atribuite; Anita păstrează logica funcțională CRM atribuită. Mandatul nu creează rute directe noi între specialiști.

Fișa unei automatizări poate folosi următorul șablon, completat înainte de predare:

```text
Scop și titular: [nevoie, rezultat observabil și owner]
Trigger: [evenimentul și sursa lui]
Eligibilitate: [condiții, excluderi, preferințe și dovezi]
Reînscriere: [când este permisă și ce nu se repetă]
Acțiuni: [ordine, actor, țintă, revizie și efect]
Așteptare: [program/fus și ce se reverifică la ieșire]
Oprire: [răspuns, opoziție, anulare, lipsă de drepturi]
Rezultat și recuperare: [probe, reconciliere și operator]
```

## Proiectează rutarea și fallbackul

Pentru atribuire stabilește persoanele ori cozile eligibile, criteriile și cazul fără destinatar disponibil. O coadă fără responsabil este doar o altă formă de cerere pierdută. Indică cine observă excepția, cum este prezentată și ce termen a fost convenit. Atribuirea, preluarea și contactarea sunt stări separate.

Capacitatea, indisponibilitatea și schimbarea ownerului pot modifica traseul. Nu impune un SLA generic găsit într-un exemplu de furnizor. Nota HubSpot salvată arată că eligibilitatea poate depinde de utilizatori și seats; ea nu confirmă eligibilitatea într-un cont al clientului. [CRM-P05](../../PUBLIC_EXPORT.md#surse-excluse).

## Păstrează scoringul explicabil

Definește separat potrivirea cu profilul de client, engagementul observat și încrederea în date. Un scor se folosește pentru un scop concret: prioritate de verificare, rutare sau segmentare, nu ca adevăr despre persoană. Fiecare regulă are sursă, explicație, titular și revizie. Ponderile ori pragurile propuse sunt ipoteze până când sunt acceptate și evaluate; nu se copiază automat punctajele dintr-un exemplu.

Schimbarea regulii poate modifica populația și automatizările dependente. Arată impactul așteptat, excluderile și calea de intervenție umană. Un open sau click nu demonstrează lectură ori intenție certă. Scorul nu înlocuiește dreptul de contactare și nu justifică inferențe sensibile sau decizii importante neautorizate. [CRM-P04, P20](../../PUBLIC_EXPORT.md#surse-excluse).

## Verifică eligibilitatea și la momentul efectului

O persoană eligibilă la intrarea într-un workflow poate răspunde, se poate dezabona sau poate deveni neeligibilă în timpul unei întârzieri. De aceea, starea din momentul înscrierii nu este suficientă pentru o trimitere viitoare. Planul trebuie să prevadă verificarea condițiilor relevante înainte de efect, inclusiv opririle și revocările.

Nu schimba tipul de abonare sau canalul pentru a ocoli opoziția. Contactul existent, cererea de ofertă și marketing-contact status nu sunt permisiuni universale. Păstrează scopul, sursa, momentul și textul/revizia preferinței, plus retragerea. Biblioteca oferă această regulă de lucru; încadrarea unui mesaj concret și condițiile juridice aparțin titularilor competenți, cu Paul prin coordonator. [CRM-P12–P14](../../PUBLIC_EXPORT.md#surse-excluse), [CRM-L01–L02](../../PUBLIC_EXPORT.md#surse-excluse).

## Oprește fără să pretinzi anularea trecutului

Definește cum se întrerup acțiunile viitoare și cum se confirmă propagarea opririi. Un record dezînscris poate redeveni eligibil dacă regulile permit; suppressionul și reînscrierea se proiectează împreună. Un email deja trimis ori un efect ERP nu se consideră anulat prin dezactivarea workflowului. Reconcilierea și compensarea au operator și autoritate separate. [CRM-P06–P07](../../PUBLIC_EXPORT.md#surse-excluse).

La efect incert păstrează intenția și verifică destinația înainte de retry. Nu retrimite către o listă întreagă pentru că un singur răspuns a expirat. Nu trata duplicatul webhookului drept o nouă intenție. Un rezultat întârziat nu reactivează o lucrare oprită. Dacă prevenirea sigură a duplicatelor sau evidența autoritativă lipsesc, partea dependentă rămâne pregătită.

## Distinge simularea de trimiterea reală

Planul de verificare numește platforma, configurația, versiunea efectivă, datele, criteriul și efectele permise. „Test” poate însemna criteriu evaluat, traseu simulat, email de previzualizare sau execuție end-to-end. Nota HubSpot salvată diferențiază aceste funcții și arată că previzualizarea poate trimite emailuri reale pe traseul simulat. Un record înscris anterior poate utiliza altă revizie. [CRM-P08](../../PUBLIC_EXPORT.md#surse-excluse).

Nu raporta un preview drept livrare către client și nu rula o probă cu efect extern doar fiindcă datele sunt sintetice. NeaEmil păstrează verificarea independentă, iar în etapa actuală scenariile rămân nerulate. O diferență între comportamentul observat ulterior și nota salvată declanșează o investigație țintită, nu recitirea întregii biblioteci.

## Păstrează circuitul Seevice

Ada păstrează emailurile și programările Seevice în mandatul ei, cu semnătura Ada/Echipa Seevice, confirmarea clientului și detaliile telefonice. Meet cere instrucțiunea proprietarului pentru întâlnirea respectivă. Ramona păstrează oferta și contractarea, iar proprietarul emite facturile. Construirea unui workflow pentru produsul unui client nu autorizează activarea sau comunicarea lui.

Pregătește mesajele și cererile de aprobare prin coordonator; proprietarul discută numai cu Luffy. Autentificarea și livrabilitatea canalului, evaluate cu operatorii atribuiți, nu înlocuiesc permisiunea de comunicare și nu garantează inbox. [CRM-L03](../../PUBLIC_EXPORT.md#surse-excluse). Nu sunt activate monitorizări, actualizări automate sau învățare continuă prin acest modul.
