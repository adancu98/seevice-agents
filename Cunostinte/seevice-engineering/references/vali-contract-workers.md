# Contractul de rulare pentru Cloudflare Workers

Responsabil: Vali pentru configurația și operarea atribuite; codul funcțional rămâne la implementator. Se folosește numai când arhitectura aleasă include Workers, pentru pregătirea unui deployment sau investigarea unei incompatibilități între cod, bindinguri și mediu.

## Intrări și lucru

Preia commitul și digestul, configurația mediului, versiunea Wrangler și tipurile instalate/generate, data și flagurile de compatibilitate, bindingurile fără valori secrete și contractul joburilor. Identifică exact contul și mediul; o configurație locală nu dovedește resursele din destinație.

1. Compară bindingurile folosite de cod cu declarațiile mediului, numele și tipurile generate. Verifică exporturile și handlerii, inclusiv clasele și migrările Durable Objects atunci când există. Nu ascunde nepotrivirea prin `any` sau conversii de tip forțate. Data de compatibilitate și `nodejs_compat` se aleg după funcțiile necesare; schimbarea lor este o modificare evaluabilă, nu o actualizare automată.
2. Pentru traseele afectate, verifică durata promisiunilor: rezultat așteptat/returnat, muncă asociată explicit contextului ori predare durabilă. `waitUntil` nu este coadă persistentă și nu dovedește finalizarea unui efect de business. Când cerința cere reluare durabilă, proiectarea aparține Darius și titularilor componentei; nu introduci singur un nou orchestrator.
3. Verifică payloaduri limitate ori streaming, anularea/erorile și starea per cerere. Datele unui utilizator nu trebuie păstrate în variabile mutable comune. La fiecare frontieră distinge JSON, structured clone, mesaje și parametri SQL; un tip serializabil într-un API poate fi invalid în altul.
4. Propune bindinguri potrivite în locul unui token administrativ dacă operația este suportată și arhitectura o permite. Aceasta nu înseamnă operație gratuită, autorizare universală sau eliminarea verificărilor tenantului. Verifică dependențele regionale și poolingul cu Robert/implementatorul prin coordonator.
5. Pregătește verificarea în runtime-ul țintă, nu numai într-un emulator Node. Diferențele dintre configurarea testului și a deploymentului rămân vizibile. Logurile/trace-urile, samplingul, retenția și costul au scop și mandat; nu se activează automat din recomandarea unui skill.

## Predare și limite

Predă prin Andrei o matrice cod–binding–mediu, diferențele de compatibilitate, riscurile de lifetime/serializare, planul de probe și recuperare. Verificările statice, testul efectiv și publicarea au stări distincte. Nu schimba aplicația ori producția doar pentru a satisface un exemplu.

Nu importa promisiunile „zero-cost”, limitele numerice fixe, Hyperdrive obligatoriu, o versiune universală Zod sau telemetry obligatorie. Refolosește metoda; verifică punctual numai comportamentul/limita materială a versiunii țintă.

## Surse și licență

Adaptare procedurală fără cod copiat după [workers-best-practices](https://github.com/cloudflare/skills/blob/6eb6c781aa9b6438e0c7307bd102788a75fe1a6d/skills/workers-best-practices/SKILL.md), cu [runtime-patterns](https://github.com/cloudflare/skills/blob/6eb6c781aa9b6438e0c7307bd102788a75fe1a6d/skills/workers-best-practices/references/runtime-patterns.md) și [platform-apis](https://github.com/cloudflare/skills/blob/6eb6c781aa9b6438e0c7307bd102788a75fe1a6d/skills/workers-best-practices/references/platform-apis.md). Autor original Cloudflare; [Apache-2.0](https://github.com/cloudflare/skills/blob/6eb6c781aa9b6438e0c7307bd102788a75fe1a6d/LICENSE). Verificat la 10 noiembrie 2026.
