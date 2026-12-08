# Revizia codului și valoarea verificărilor

Responsabili: Mihail și Pepe, pentru implementarea atribuită. Metoda se aplică unui diff identificabil înaintea predării sau după o remediere. Completează autoverificarea; NeaEmil și Paul păstrează verificările independente. Nu acordă execuție, publicare sau acces nou.

## Intrări și decizii

Preia cerința și criteriul cu revizie, baza și modificarea propusă, fișierele atribuite, contractele/API-urile, configurația fără secrete și probele existente. Citește convențiile și verificările proiectului; lipsa unei unelte ori a mediului rămâne o limită, nu o comandă inventată.

1. Compară scopul cu difful: cerințe lipsă, modificări fără legătură, dependențe și consumatori afectați. Nu transforma review-ul într-o rescriere. Pornește de la riscul concret: date și tranzacții, concurență, autorizare, validarea intrărilor și ieșirilor AI, erori și efecte externe, după relevanță.
2. Pentru o problemă indică locația și revizia, traseul dintre intrare și efect, criteriul încălcat și contradovezile verificate. Citește apelanții, middleware-ul și codul generat relevant înainte să deduci că un control lipsește. Numele unei funcții sau o căutare fără rezultat nu confirmă absența protecției.
3. Separă defectul susținut, ipoteza, cerința nouă și sugestia de simplificare. Zero constatări este valid; un scor de încredere nu dovedește cauza. Remediază numai componenta atribuită, la cauza comună când probele o susțin, păstrând munca validă și comportamentul legitim.
4. Alege verificările care pot infirma corecția: contractul afectat, calea favorabilă vecină și verificările declarate ale proiectului. Unde este practic și autorizat, reproduce defectul înainte de schimbare și reverifică aceeași condiție după ea. Un eșec de import, fixture ori mediu nu demonstrează defectul produsului. Dacă proba nu poate rula, păstrează limita.

Pentru un test nou netrivial, consemnează compact: **protejează** comportamentul observabil; **eșuează când** apare regresia credibilă; **acoperă lipsa** rămasă în testele existente; **nu dovedește** integrarea ori aria simulată. Preferă completarea unei tabele/fixture existente. Nu adăuga în producție un export, flag sau wrapper necesar numai testului când poți verifica granița reală. Nu impune o fișă ori un test nou unei editări triviale fără risc material.

## Predare și exemplu

Predă revizia, constatările și motivul deciziilor, verificările efectiv rulate, limitele și responsabilul următor. Controalele eliminate, aserțiunile slăbite și rezultatele omitute rămân vizibile; nu schimba criteriile pentru verde. Recuperarea folosește progres verificabil, fără plafon fix de încercări și fără repetarea inutilă a suitelor trecute.

Exemplu ipotetic: un webhook duplicat creează două înregistrări. Testul protejează o singură intenție durabilă, eșuează la dublare și nu dovedește livrarea furnizorului dacă acesta este simulat. Implementatorul repară; QA confirmă separat.

## Surse

Procedură Seevice condensată după gstack, licență MIT, revizia verificată la 11 noiembrie 2026: [review/checklist.md](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/review/checklist.md), [test-audit/SKILL.md](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/test-audit/SKILL.md), [verify/SKILL.md](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/verify/SKILL.md). Fără importarea comenzilor, auto-fixului în rolurile de verificare sau a plafoanelor numerice.
