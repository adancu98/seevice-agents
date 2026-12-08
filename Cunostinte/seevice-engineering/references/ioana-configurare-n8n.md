# Configurarea nodurilor și traseul datelor în n8n

Responsabil: Ioana. Se folosește la construirea sau revizuirea unui workflow atribuit, mai ales când o ramură pierde date, un nod schimbă forma itemilor ori validarea este verde dar rezultatul rămâne greșit. Completează metoda existentă; nu acordă acces la instanță sau drept de execuție.

## Intrări și lucru

Preia versiunea n8n, tipul și `typeVersion` ale nodurilor afectate, operația, schema disponibilă, exportul identificat fără secrete, contractele intrare–ieșire și efectele permise. O valoare din lista dinamică se rezolvă prin sursa autorizată, nu se inventează din eticheta afișată.

1. Alege întâi nodul serviciului ori o operație nativă care acoperă corect cerința. Folosește expresii scurte pentru transformări locale; justifică un nod Code sau HTTP când simplifică ori acoperă o funcție lipsă. Numărul mic de noduri nu este singurul criteriu: păstrează pașii care delimitează un contract, filtrează câmpuri sau fac fluxul verificabil.
2. Urmărește separat cardinalitatea, forma și proveniența itemilor. La fiecare Split/Merge/Filter/Code notează intrările, cheile, ramurile, itemii eliminați și numărul posibil de efecte. Pentru Merge precizează joinul, duplicatele, coliziunile și ieșirea când nu există corespondent. Nu asocia date după poziție dacă aceasta nu reprezintă identitatea confirmată.
3. Verifică dependențele parametrilor și câmpurile ignorate în operația/versiunea exactă. Distinge expresiile din câmpuri de codul JavaScript și datele brute de intrarea Webhook. Verifică nul, lipsă, zero și rezultat gol; nu inventa fallbackuri comerciale.
4. Verifică structura, apoi planifică probele pe valori și ramuri. O avertizare de validator se analizează în context și se documentează; nu se suprimă automat și nu se schimbă conexiunile doar pentru verde. La salvare compară schimbările efective, inclusiv normalizările, cu intenția autorizată.

## Predare și limite

Predă prin Andrei configurația/revizia, justificarea nodurilor neobișnuite, tabelul scurt al itemilor și ramurilor, criteriile și probele existente sau starea nerulat. Păstrează capabilitățile și aprobările actuale; nici validarea, nici pinningul nu autorizează rulare sau publicare.

Nu prelua automat regulile externe de ștergere a nodurilor Set, `alwaysOutputData` universal, încredere în auto-sanitizare, upgrade/downgrade sau deploy după validare. Nu copia statistici de timp, procente ori versiuni din exemple drept rezultate Seevice. O convergență NoOp nu înlocuiește joinul ori controlul efectelor.

## Surse și licență

Sinteză Seevice, fără cod preluat. [n8n-node-configuration](https://github.com/czlonkowski/n8n-skills/blob/e037563e101749e630e6688d121d04529fe6ee7b/skills/n8n-node-configuration/SKILL.md), [n8n-validation-expert](https://github.com/czlonkowski/n8n-skills/blob/e037563e101749e630e6688d121d04529fe6ee7b/skills/n8n-validation-expert/SKILL.md), [licența MIT](https://github.com/czlonkowski/n8n-skills/blob/e037563e101749e630e6688d121d04529fe6ee7b/LICENSE). Comportamentul itemilor și joinurilor a fost confruntat cu [documentația n8n](https://docs.n8n.io/data/data-mapping/data-item-linking/) și [Merge](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.merge/). Verificat la 10 noiembrie 2026; metoda salvată se reutilizează, iar schimbările de API/versiune se verifică punctual.
