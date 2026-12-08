# Diagnostic tehnic, staging și migrări

Verificare documentară: 2026-11-09. Intrări: mediul și buildul identificabile, inventarul permis, scopul și criteriile. Ieșiri: constatări cu probe, cerințe de remediere și, când este necesar, plan de migrare. Procedura descrie execuția viitoare autorizată; nu afirmă că a fost executată.

## Repere delimitate

- Accesul, procesarea și afișarea în căutare sunt etape diferite; eligibilitatea nu garantează crawling, indexare ori servire. [SEO-S01](https://developers.google.com/search/docs/essentials)
- `robots.txt` gestionează crawlingul și nu protejează informații private. `noindex` trebuie citit de crawler; un blocaj de crawling poate împiedica citirea lui. [SEO-S05](https://developers.google.com/search/docs/crawling-indexing/robots/intro), [SEO-S06](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
- Conținutul văzut într-un browser obișnuit nu dovedește ce a randat Google. Etapele și accesul la resurse contează. [SEO-S08](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- Canonicalul exprimă o preferință; Google poate selecta altă adresă. Redirecturile trebuie alese după caracterul permanent sau temporar al mutării. [SEO-S07](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [SEO-S09](https://developers.google.com/search/docs/crawling-indexing/301-redirects)
- Un `200` nu garantează indexare; paginile de eroare pot exista și cu răspuns de succes. [SEO-S17](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes)

## 1. Delimitează mediul și examinarea

Identifică domeniul, proprietatea, versiunea publicată ori preview, infrastructura relevantă și titularul. URL-ul singur nu identifică buildul. Pentru un inventar mare, stabilește eșantion pe șabloane, adâncime și excepții, în locul unei promisiuni de acoperire totală.

Confirmă metoda și efectele înainte de execuție. Citirea codului local, vizualizarea unei pagini, crawlul, randarea externă și inspecția GSC sunt operații diferite. Nu porni crawler, verificări repetate ori instrumente externe doar fiindcă pot fi accesate. Dacă mandatul acoperă numai analiza unui export, concluzia rămâne despre export.

## 2. Parcurge lanțul de diagnostic

Pentru fiecare pagină reprezentativă, construiește fișa în această ordine:

1. **Destinație:** adresa așteptată, rolul paginii și starea comercială reală.
2. **Răspuns și acces:** ce a întors mediul examinat, redirecturi și restricții relevante. Păstrează metoda și data observației.
3. **Descoperire:** de unde este legată pagina și dacă inventarul o include. Distinge o adresă orfană presupusă de una dovedită în inventarul acoperit.
4. **Randare:** compară sursa inițială cu reprezentarea examinată, când metoda permite; verifică prezența conținutului, legăturilor și metadatelor necesare.
5. **Directive și relații:** notează directivele efective, canonicalul declarat și alte semnale. Nu deduce canonicalul ales de Google dintr-un fișier local.
6. **Stare Google:** folosește numai probele disponibile pentru proprietatea corectă, cu data lor. Separă „nu avem probă” de „pagina nu este indexată”.

Oprește diagnosticul cauzal unde se termină dovada. Dacă pagina nu se deschide din cauza autentificării mediului, nu declara automat o problemă a site-ului public. Cere operatorului verificarea ariei care lipsește.

## 3. Tratează stagingul ca mediu distinct

Inventariază ce trebuie să fie privat, cine are acces și ce date pot apărea. Trimite către Paul și Vali cerințele de protecție; nu folosi o directivă SEO ca substitut pentru controlul accesului. Nu expune un preview privat către un serviciu de test extern fără aria autorizată.

Pregătește o listă de diferențe între staging și producție: hosturi, autentificare, directive, canonicaluri, legături, sitemap, stocare media și analytics. La lansare, operatorul trebuie să aplice configurația pentru destinația corectă, nu să elimine global toate restricțiile. Verificarea ulterioară identifică deploymentul și schimbările efective; planul nu dovedește că au avut loc.

## 4. Alege remediul după scop

| Situație documentată | Întrebarea decisivă | Predare |
|---|---|---|
| Variante aparent duplicate | Conținutul și scopul sunt echivalente? | Recomandare de relații coerente, fără ștergere automată |
| Pagină mutată | Mutarea este permanentă și există înlocuitor relevant? | Mapping și cerință de redirect către titular |
| Pagină retrasă | Există substitut real sau doar pagina principală? | Comportament propus și motiv, fără redirect universal |
| Conținut dependent de JavaScript | Ce reprezentare a fost observată și de cine? | Investigație delimitată pentru Mihail/Pepe |
| Scădere după lansare | Ce s-a schimbat și ce date comparabile există? | Cronologie și ipoteze, fără cauză inventată |

Sitemapul ajută descoperirea, fără a garanta indexarea. Propune o listă coerentă cu destinațiile urmărite și precizează cine o generează, actualizează și publică. [SEO-S10](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview)

## 5. Pregătește migrarea înaintea modificării adreselor

Ghidul Google tratează mappingul vechi–nou, destinațiile pregătite și monitorizarea ca elemente ale migrării; combinarea multor schimbări îngreunează diagnosticul, iar fluctuațiile sunt posibile. [SEO-S11](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)

Procedura Seevice:

1. Îngheață inventarul de referință permis și înregistrează sursa lui, acoperirea și data. Adaugă URL-urile importante din datele disponibile, fără a pretinde exhaustivitate.
2. Mapează fiecare adresă relevantă la o destinație, păstrare sau retragere justificată. Evidențiază conflictele și adresele fără decizie.
3. Specifică actualizarea legăturilor, metadatelor, canonicalurilor, variantelor lingvistice și inventarului media afectate. Definește probele de recepție pentru fiecare categorie.
4. Cere verificarea reprezentativă înaintea lansării în mediul autorizat. Remediază mappingul greșit înainte de multiplicarea lui.
5. Stabilește titularii, momentul autorizat, punctele de oprire și planul de revenire. Vali operează infrastructura; dezvoltatorul modifică produsul atribuit. Iacob nu își acordă drepturi DNS, de deployment sau schimbare de adresă GSC.
6. După o lansare autorizată, reconciliază configurația efectivă și rezultatele observate cu planul. Verificarea tehnică imediată și evoluția ulterioară în căutare sunt concluzii separate.

Revenirea codului nu anulează automat efectele deja văzute de motoare. O decizie de rollback trebuie coordonată, cu efectele cunoscute și limitele recuperării. Nu prelungi redirecturi în lanț pentru a masca lipsa unui mapping corect.

## 6. Concluzie și exemplu

Predă acoperirea, metoda, probele și lipsurile, apoi cerințele cu titular și prioritate. Autoverificarea Iacob nu înlocuiește QA NeaEmil ori evaluarea Paul.

Exemplu ipotetic, nerulat: stagingul ar conține `noindex`, iar planul de lansare nu ar identifica schimbarea configurației. Constatarea documentară este „lipsește pasul verificabil de configurare a producției”, nu „Google a eliminat site-ul”. Acțiunea propusă: completarea planului și a criteriului pentru deploymentul viitor. Rezultat observat `null`; probe `[]`.
