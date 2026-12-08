# Execuție și recuperare cu verificarea progresului

Instrucțiunea actuală a proprietarului din11 noiembrie2026 elimină plafonul fix de două încercări pentru toți agenții. În mandatul existent, aceștia diagnostichează erorile, remediază cauza în propria arie și reverifică până la rezultat sau la identificarea unei condiții reale care îi împiedică. Nu se cere aprobare pentru fiecare reluare internă. Metoda comună este `Organizare/recuperare-si-progres.md`.

## Limite și telemetrie

`MAX_ATTEMPTS=None`, `DEFAULT_DAILY_LIMIT=None`. Nu sunt înlocuite cu numere foarte mari și nu se resetează istoricul. `attempts_last_24h` măsoară porniri locale, nu soldul ori cota rămasă a abonamentului. Disponibilitatea reală este impusă de Codex și servicii. Nu se cumpără credite și nu se activează facturare API.

Rămân un singur worker, lock, lease și heartbeat, anularea și timeouturile tehnice. Traseele și etapele aprobate sunt finite și configurate pentru mandatul concret: [WORKFLOW_LIMITS]. O singură rezervare atomică se păstrează pe intenție și versiune. Recuperarea nu creează cazuri noi și nu repornește un rezultat valid finalizat.

## Diagnostic, corecție, reverificare

Schema7 adaugă tichete de remediere și dovezi de verificare în SQLite. Prima pornire folosește mandatul normal. Orice reluare are un tichet tranzacțional legat de cazul, jobul, încercarea nereușită, sursele și revizia executorului. Tichetul se consumă la claim și se închide la finalizare, eșec ori expirare; anularea revocă tichetele active.

Pentru un răspuns AI încheiat, fără instrumente sau efecte externe și cu procesul curățat confirmat, erorile cunoscute de JSON, schemă, contract sau decizie de rutare primesc instrucțiuni țintite de corectare din validatorul hostului. Nu există un apel AI suplimentar pentru a planifica reluarea. Engine păstrează eșecul, pregătește tichetul și repune aceeași sarcină în coadă. Aceiași validatori verifică rezultatul nou, fără relaxarea criteriilor.

Amprenta defectului folosește familia, câmpul normalizat și constrângerea statică recunoscută. Indicii listelor, valori variabile, lungimi, hashuri de răspuns și formulări ale modelului nu creează progres. În aceeași etapă de remediere, reapariția aceluiași defect sau un ciclu A → B → A se oprește cu `no_progress`. Mai multe defecte distincte pot fi remediate succesiv, inclusiv după încercarea2; nu există plafon numeric total.

## Remedieri verificate și condiții operative

O modificare de prompt, sursă sau hash nu golește istoricul erorilor. Pentru continuare după lipsa progresului, coordonatorul înregistrează diagnosticul, schimbările concrete și amprenta dovezii unei verificări efectiv trecute prin `record_verified_remediation`. Dovada permite o nouă etapă de remediere, cu toate încercările anterioare păstrate. Aceleași schimbări și aceeași dovadă nu rearmează bucla.

Erorile de furnizor, disponibilitate sau autentificare nu se repară prin repetarea oarbă a inferenței. După o schimbare reală observată și verificată a condiției cunoscute, coordonatorul poate folosi `record_verified_operational_resolution`, cu referințe fără secrete la starea anterioară/actuală și dovada verificării. Un simplu timeout scurs sau un mesaj că „s-a rezolvat” nu este dovadă. Categoriile necunoscute, anularea, lease-ul pierdut, curățarea procesului neconfirmată, conflictele reale de sursă/autoritate și efectele externe incerte nu pot fi deblocate printr-o dovadă generică.

API-urile de înregistrare sunt ale coordonatorului de încredere, fără unealtă MCP de autoaprobare. Hashul dovezii nu execută un test: operatorul este responsabil să execute și să păstreze verificarea reală. Joburile actuale fără unelte își pot corecta ieșirile; nu primesc acces să rescrie executorul, credențialele sau infrastructura. Specialistul/operatorul cu mandat și capabilitate reală face asemenea intervenții fără aprobări per reluare internă.

## Aprobări, notificări și istoric

Emailurile pleacă numai cu aprobarea proprietarului pentru destinatarul și versiunea exactă. Politica nu autorizează Calendar, contractare, semnare, facturare, plăți, campanii, publicări ori alte roluri. O scriere externă incertă se reconciliază înaintea repetării; idempotenta și aprobările ei nu sunt înlocuite de tichetul intern.

Orice program de preluare sau notificare este [AUTHORIZED_SCHEDULE], în [AUTHORIZED_IANA_TIMEZONE], numai prin mandat separat. Luffy consolidează blocajele care cer intervenție, cu diagnostic și următorul pas.

Istoricul privat al implementării și al probelor nu este inclus. Regulile de recuperare nu reactivează cazuri finalizate și nu activează integrări. Probele izolate, execuțiile reale, migrarea și adoptarea de executor rămân dovezi distincte.
