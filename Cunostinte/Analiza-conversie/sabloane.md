# Șabloane

Acestea sunt formulare de lucru originale Seevice. Câmpurile se completează din mandat și dovezi; un identificator exemplificativ nu reprezintă resursă reală. În etapa actuală orice scenariu pregătit are `status: not_run`, `actual_result: null`, `execution_evidence: []`. Copierea șablonului nu creează programări, acces ori rezultate.

## 1. Dosarul analizei și mandatul

- Identitate: case_id, task_id, analysis_id, brief_version, mandate_ref și revizia profilului/modulelor folosite.
- Arie: client/tenant autorizat, proprietate/stream GA4, proprietate și tip GSC, domenii, medii, URL-uri și surse comerciale.
- Decizie: obiectiv, rezultat principal, definiția leadului valid și cine o confirmă.
- Istoric: lansare/revizie reală, baseline disponibil, schimbări concomitente și necunoscute.
- Limite: drepturi verificate, operațiuni permise, buget, consum, timp, iterații, retenție și destinatari interni.
- Predare: criterii, responsabilități, lipsuri blocante și ce lucru independent poate continua.

Poarta de începere: cazul și proprietatea trebuie să corespundă mandatului. O lipsă critică nu se completează dintr-un alt client sau din contul conectat implicit.

## 2. Dicționarul unei metrici

| Câmp | De completat |
|---|---|
| metric_id / version | Identificator stabil și revizie |
| Întrebare | Ce decizie susține |
| Sens business | Expunere, progres, intenție, rezultat valid ori guardrail |
| Sursă / câmp exact | Proprietate, raport/API, nume și schema folosită |
| Unitate / scope | Persoană, sesiune, eveniment, lead, monedă etc. |
| Numărător / numitor | Definiții și populații compatibile |
| Numărare | Deduplicare, identitate, activare, counting method |
| Context | Segment, filtre, atribuire, perioadă și fus |
| Disponibilitate | complete_through, limitări, modelare și retenție |
| Validare | Referință comercială sau tehnică, responsabil |
| Regula lipsurilor | Când este zero, indisponibil sau nedefinit |

Exemplu ipotetic: „intenții WhatsApp” numără evenimente de click acceptate de specificație; nu este rată de lead valid. Numele evenimentului este propus, fără garanția existenței în proprietate.

## 3. Planul și jurnalul QA al măsurării

Pentru fiecare verificare:

- qa_item_id; cerință și risc acoperite; proprietate/mediu/build/container atribuite.
- Acțiune/scenariu, precondiții și comportament permis de consimțământ.
- Eveniment și parametri așteptați; criteriu de succes; semnalul comercial separat.
- Proba necesară pe nivel: emitere, recepție, raport procesat; responsabilul executării.
- Rezultat real, când va exista: trecut/eșuat/blocat/instabil/neconcludent, actual_result și referințe verificabile.
- Defect, impact asupra indicatorilor, aria de reverificare și starea închiderii.

Rânduri de evaluat proporțional: formular acceptat versus respins; apăsări repetate; refresh/back; navigare SPA; cross-domain; intern/test; mobil; refuzul consimțământului; verificarea URL/parametri fără date personale.

Acceptare: proba corespunde exact ariei și criteriului. „Se vede în DebugView” nu închide automat recepția în raport sau confirmarea leadului. Nerulat nu devine trecut; executantul și NeaEmil păstrează independența atribuită.

## 4. Raportul D7 / D15 / D30

**Identitate și acoperire.** report_id, revision, cycle_id, milestone, anchor_ref, lansare și revizie, data scadenței, fereastra planificată, fereastra efectivă, fusul programării. Pentru fiecare sursă: property, extracted_at, complete_through, fus, query/export_ref, schema, filtre și calitate.

**Decizia executivă pentru Luffy.** Ce știm; ce nu putem concluziona; „Eu aș face…”; motivul principal; următorul pas și responsabil. Starea raportului și calitatea datelor sunt explicite, fără calificativ general „totul bine” când există limite materiale.

**Indicatorii.** Pentru fiecare metric_id/versiune: populație și segment, valoare absolută, numărător/numitor, baseline compatibil, diferență absolută și relativă, puncte procentuale unde este rată, incertitudine calculabilă și limite. Datele lipsă au motiv.

**Diagnostic.** Etapa afectată, faptele, calculele, inferența, ipoteza, alternativa materială și factorii concurenți. Pagina informativă nu este judecată automat după aceeași conversie ca pagina comercială.

**Acțiuni.** Finding-uri noi și actualizate, prioritate argumentată, change_request_ref, responsabil atribuit când este confirmat, status implementare/QA/lansare distinct de rezultat. Nu dubla aceeași cerere deschisă.

**Urmărire.** Ce se verifică până la următorul reper, cu ce criteriu, ce lipsă trebuie rezolvată și în ce limită. Anexa reproductibilă conține query/configurație, proveniență și probe minimizate.

D7 pune accent pe acoperire și calitate; D15 pe segmente și ipoteze; D30 pe intervenții efective și rezultate disponibile. Raportul „date insuficiente” se livrează cu motive, nu înlocuit de un grafic inventat.

## 5. Cererea de modificare

```yaml
finding_id: null
change_request_id: null
case_id: null
mandate_ref: null
evidence_refs: []
page_revision_segment: null
observed_fact_and_window: null
data_quality_limits: null
hypothesis: null
recommended_change_and_scope: null
alternative_and_reason_not_selected: null
proposed_owner: null
assigned_owner_when_confirmed: null
primary_criterion_and_guardrails: null
dependencies: []
effort_cost_status: unknown
measurement_or_experiment_plan_ref: null
rollback_condition_and_authorized_operator: null
review_window: null
status: proposed_template
```

Proprietarul propus este recomandare pentru Andrei, nu sarcină deja acceptată. Schimbarea trebuie să fie suficient de precisă încât executantul să nu ghicească pagina, textul, configurația ori limita mandatului.

## 6. Planul experimentului

Completează: experiment_id; finding/change_ref; întrebare și ipoteză; control/tratament și revizii; eligibilitate/excluderi; unitatea de alocare/analiză; expunere; indicator principal; guardrails; baseline; MDE; metodă de calcul și intrări; incertitudine/eroare și putere justificate; durată/oprire; metrici multiple și segmente exploratorii; controlul alocării/SRM; contaminare și lipsuri; riscuri, cost și titulari; probe tehnice și condițiile de lansare.

Poarta este explicită: plan complet, metodă adecvată, responsabil și lansare autorizate. Când traficul nu susține designul, documentează o alternativă proporțională; nu inventa eșantionul și nu declară testul pornit.

## 7. Registrul schimbării și rezultatul reverificării

Leagă change_id de finding și de baseline. Păstrează autorul/artefactul, revizia implementată, proba QA atribuită, deployment_ref, lansarea reală, începutul expunerii și schimbările ulterioare.

Raportul de reverificare are fereastra/complete_through, populațiile compatibile, metoda, calitatea, efectul și incertitudinea, guardrails, calificarea comercială disponibilă și confounderii. Separă rezultatul tehnic de cel business. Concluzii admise: rezultat verificat în limita metodei, fără efect detectat, efect negativ sau neconcludent. „Nu mai apar erori” nu demonstrează automat mai multe vânzări.

Închide cu recomandarea, operatorul următor, condiția de revenire și motivul prelungirii observației, dacă este necesară. Păstrează originalul și reviziile, inclusiv rezultate nefavorabile.

## 8. Cost necunoscut și valoare economică

Când nu există date, scrie „necunoscut”, nu zero. Enumeră lipsurile care schimbă decizia: implementare, timp al echipei, abonament, API, rulări, stocare, suport, venit, marjă, rambursări și ciclul de vânzare. Pentru fiecare: sursa necesară, titularul intern, moneda, perioada, limita și ipoteza permisă.

Un scenariu estimativ arată formula, intervalul și ipotezele; nu este cost suportat sau economie realizată. ROI solicită beneficii incrementale și costuri comparabile, cu atribuire justificată. Fără acestea, livrează analiza de fezabilitate/necunoscute și recomandarea proporțională.

## 9. Exemplu de calcul, fără date de client

Exemplu ipotetic: 20 rezultate valide din 1.000 unități eligibile înseamnă 2%; 30 din 1.000 înseamnă 3%. Diferența este 10 rezultate, un punct procentual și +50% relativ. Aritmetica singură nu demonstrează că intervenția a cauzat schimbarea ori că există volum suficient pentru inferență.

Nu este raport executat: `status: not_run`, `actual_result: null`, `execution_evidence: []`. Într-o analiză reală, numărătorul, numitorul și unitatea ar trebui validate înaintea calculului.


## 10. Controlul afirmațiilor și corectarea raportului

Pentru fiecare afirmație materială: claim_id; fapt/calcul/inferență/ipoteză; sursa autorizată și revizia; selecția și transformarea/calculul cu revizie; rezultatul efectiv și proba citită; limite; report_ref. Un link neinspectat, un exemplu ori un tool eșuat nu produc rezultat observat.

Dacă apare o eroare după predare: correction_id; raportul original/revizia; inputul sau calculul invalid; dependențele afectate (claims/findings/change_id); validity_status invalidated/de_reverificat; recomandarea retrasă ori restrânsă; corecția și calculul/proba; impactul asupra deciziei; ce rămâne valabil; destinatarii interni prin coordonator; dovada livrării corecției; raportul înlocuitor legat de original. Păstrează istoricul. Dacă s-a publicat deja un remediu dependent, cere reevaluarea lui prin coordonator, fără anulare ori contactare neautorizată.

## 11. Urmărirea fiecărei schimbări deschise

| Câmp | Semnificație |
|---|---|
| finding_id / change_id / report_ref | Legături stabile, fără dublare la D7/D15/D30 |
| tracking_owner | Emma urmărește, fără a prelua dreptul de implementare |
| confirmed_delivery_owner_or_unassigned | Executant confirmat sau explicit neatribuit |
| delivery_status / effectiveness_status | Stări distincte, cu probele corespunzătoare |
| implementation_verification_ref / release_ref | Ce s-a aplicat și ce revizie a fost lansată |
| last_checked_at / blocked_reason | Ultima verificare reală și motivul blocajului |
| next_action / next_action_owner | Pasul necesar și titularul lui |
| review_due_at_or_window | Data/fereastra justificată, nu o scadență inventată |
| criterion / guardrails / evidence_refs | Condițiile și datele care permit verdictul |
| closure_decision_ref / handover_ack_ref | Decizia și, când este cazul, preluarea confirmată |

D30 nu transformă restanța în rezultat. Neatribuit, nelansat ori fără date rămân vizibile. «Neconcludent» nu este eficacitate demonstrată și «fără efect detectat» nu este automat echivalență. La încheierea limitelor, coordonatorul decide continuarea, amânarea cu următoarea verificare, oprirea sau predarea explicită. Starea finding-ului și eficacitatea rămân distincte de terminarea sarcinii administrative.
