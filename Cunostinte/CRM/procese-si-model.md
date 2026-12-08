# Procese și model CRM

Acest modul este o procedură proprie Seevice pentru proiectarea unui CRM utilizabil. Se folosește împreună cu mandatul și datele cazului, fără reluarea cercetării generale. Baza profesională și notele despre produse provin din cercetarea salvată la 9 noiembrie 2026; ele nu reprezintă configurări sau rezultate executate.

## Începe cu problema și utilizatorul

Anita extrage din fișa Otto rezultatul observabil: ce cerere se pierde, ce informație se introduce repetat, cine nu știe următorul pas și ce raport conduce la o decizie. Nu transformă „vrem CRM” într-o listă de module. Notează procesul actual, oamenii implicați, volumele disponibile, sistemele și dificultatea concretă. Lipsurile de business se consolidează prin Andrei/Luffy; întrebările către client rămân în circuitul Forms al lui Otto.

Separă trei categorii de informații: regula reutilizabilă din bibliotecă, faptul confirmat al clientului și presupunerea de proiectare. De exemplu, biblioteca explică de ce o atribuire nu dovedește preluarea; dosarul clientului trebuie să spună cine preia și în ce interval convenit. Nu căuta un termen generic pe internet și nu inventa unul pentru client. O schimbare de industrie nu cere refacerea întregului research, ci clarificarea diferențelor procesului.

## Desenează traseul înaintea ecranelor

Pentru fiecare pas răspunde: ce intră, cine răspunde, ce trebuie cunoscut, care este dovada progresului și ce se întâmplă la excepție. O cerere poate reveni la clarificare, poate fi nepotrivită sau poate aștepta clientul; aceste situații nu trebuie ascunse într-o etapă „în lucru” fără responsabil.

Exemplul următor este un șablon de discuție, nerulat, fără criterii impuse unui client:

| Etapă propusă | Dovadă necesară de stabilit | Următorul pas |
|---|---|---|
| Cerere primită | Sursa și solicitarea identificabile | Atribuire sau coadă de intervenție |
| În clarificare | Întrebările și responsabilul | Răspuns, revenire sau închidere motivată |
| Oportunitate calificată | Criterii acceptate de titular | Pregătirea soluției și estimării |
| Ofertă în analiză | Oferta exactă și starea comunicării | Decizia și motivul ei |
| Decizie înregistrată | Sursa deciziei, momentul și titularul | Contractare, reciclare sau închidere |

Nu echivala etapa finală cu semnătura contractului, factura ori încasarea. Acestea au surse și responsabilități distincte. Nu trece automat persoana în „calificat” doar fiindcă un email apare deschis.

## Alege obiectele și câmpurile necesare

Stabilește ce reprezintă o persoană, o companie, o cerere și o oportunitate în cazul respectiv. O persoană poate discuta mai multe proiecte sau poate avea legături cu mai multe companii. Prin urmare, întrebările unui proiect nu trebuie suprascrise într-un singur câmp general al contactului. Definește asocierea și istoricul necesar, înainte de a adăuga obiecte personalizate.

Pentru fiecare câmp păstrează sensul, tipul, valorile permise, sursa, responsabilul și consumatorii. Câmpurile obligatorii se justifică printr-o decizie sau verificare. Dacă un utilizator nu poate obține o valoare în etapa respectivă, mută cerința la momentul potrivit sau păstrează explicit lipsa; nu îl împinge să introducă date fictive. Petrică ajută la interfețe clare, fără Inter implicit și fără etichete decorative repetitive.

Folosește acest fragment în fișa funcțională, completat din caz înainte de predare:

```text
Obiect și semnificație: [ce reprezintă în afacere]
Cheie și asocieri: [identitate, legături și cardinalitate]
Câmp: [sens, tip, valori și regulă pentru lipsă]
Sursă autoritativă și owner: [sistem/titular confirmat]
Intrare/ieșire de etapă: [condiție și probă]
Consumatori și efecte: [raport, workflow, integrare]
Criteriu de acceptare: [comportament observabil]
```

## Compară soluțiile pe nevoia cazului

Recomandarea începe cu sistemul existent: poate acoperi nevoia printr-o configurare mai bună? Apoi evaluează integrarea sau extensia care închide o lacună demonstrată. Pentru o comparație folosește aceleași cerințe, nu numărul brut de funcții. Darius păstrează arhitectura; Anita furnizează recomandarea și implicațiile CRM prin coordonator.

Note de produs salvate, cu acoperire limitată la sursele citite:

| Platformă | Distincție utilă pentru proiectare |
|---|---|
| HubSpot | Obiectele, asocierile, lifecycle-ul și pipelineul descriu lucruri diferite; funcțiile depind de ofertă. |
| Salesforce | Conversia leadului și alegerea înregistrărilor existente influențează modelul și duplicatele. |
| Dynamics 365 Sales | Calificarea și crearea oportunității pot urma opțiunile configurate în organizație. |
| Zoho CRM | Blueprint exprimă stări, tranziții, responsabili și condiții; tranzițiile pot avea acțiuni. |
| Pipedrive | Leadul și dealul au scopuri diferite; conversia nu demonstrează o vânzare. |

Aceste repere susțin întrebările și designul; nu declară un cont licențiat sau o funcție activă. Se pot reutiliza pentru o primă recomandare. Dacă decizia depinde de un plan, o funcție absentă din bibliotecă ori o diferență observată în mediul țintă, se verifică numai acel punct sau se declară lipsa. Nu se reiau CV-urile și toate documentațiile.

## Delimitează responsabilitățile și predă decizia

Andrei delimitează câmpurile și operațiile comune. Robert păstrează datele și transformările atribuite, Ioana workflowurile/adaptoarele, Mateo ERP-ul. Ada păstrează comunicările și programările Seevice, Ramona oferta și contractarea; Anita nu dobândește aceste drepturi printr-un buton CRM. Proprietarul comunică numai cu Luffy.

Predarea conține alegerea principală, motivul, reutilizarea, lacunele, costul susținut sau necunoscutele și condiția care ar schimba alegerea. Include harta procesului și obiectelor, titularii și criteriile, fără variante artificiale. Documentul este pregătit când un alt specialist poate înțelege ce construiește și cum va fi acceptat, fără a ghici reguli esențiale.

Repere: [CRM-P01–P03, P23, P25–P27](../../PUBLIC_EXPORT.md#surse-excluse); competențele de proces, colaborare și adopție [CRM-C05–C07](../../PUBLIC_EXPORT.md#surse-excluse). Pașii și șabloanele de mai sus sunt sinteza proprie Seevice.
