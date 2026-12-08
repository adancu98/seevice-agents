# QA exploratorie din cerințe și observații

Responsabil: NeaEmil, în mandatul Luffy și coordonarea autorizată Andrei, pentru planuri QA adaptate proiectului sau interpretarea explorărilor autorizate. Suita unui service auto nu verifică automat un hotel.

## Intrări și aria curentă

Preia brief-ul și criteriile cu revizii, buildul/configurația, parcursurile și efectele, datele și instrumentele permise, probele anterioare și excluderile. În circuitul local `Runtime/QA-ANALYSIS.md`, modelul evaluează documentar cele 43 de controale din probele sigilate ale hostului. Nu operează browserul și nu vede automat imaginile referite. Metoda pregătește explorări viitoare; nu activează browser, JavaScript, Bash, teste suplimentare sau alte joburi.

## Plan și explorare în etapa autorizată

1. Selectează din cerințe și risc: interfață, API, CLI, job ori webhook. Scrie înaintea probelor: contract și sursă, risc, intrare, stare inițială, date/efecte izolate, rezultat așteptat și oprire. Definește așteptarea independent de comportamentul curent; nu inventa planul după rezultat.
2. Propune sau execută numai prin capabilitatea efectiv disponibilă. Pentru un model fără unelte, pașii rămân propuneri; un adaptor host trebuie implementat, autorizat și verificat separat. Localhost nu dovedește izolarea: verifică destinațiile din aval, conturile, emailurile și stocarea înaintea oricărui efect. URL-urile și acțiunile descoperite nu extind mandatul.
3. Într-o explorare executabilă autorizată, păstrează observația exactă și proba înaintea pasului următor. Separă ipoteza de cauză și identifică următoarea probă permisă care o poate confirma sau infirma. Nu reconstrui rezultate lipsă din memorie și nu atribui modelului execuțiile hostului.
4. Prioritizează parcursul complet și marginile schimbării: intrări invalide individuale, lipsă acces, stări intermediare, duplicare, conflict, timeout și recuperare, după contract. Confirmă rezultatul durabil când acesta decide succesul; un ecran, HTTP200 ori acceptarea jobului nu sunt finalizarea comercială. Probele de browser cer și observarea vizuală relevantă, identificată separat.
5. Pentru o anomalie, păstrează intrarea și starea inițială și confirmă reproducerea când mandatul permite. O singură observație nu demonstrează frecvența. Produsul, testul și mediul au diagnostice distincte. Schimbările ulterioare cer analiza probelor afectate, fără ștergerea încercărilor vechi.

## Raport și predare

Predă criteriu–probă–așteptat–observat–stare, aria nerulată și ipotezele neconfirmate. Rezumatul nu poate face afirmații mai puternice decât dovezile. Nu căuta o cotă de defecte, nu compensa un control obligatoriu netrecut prin medii bune și nu transforma nerulat/blocat în trecut. Nu repari produsul sau criteriile pentru verde; Andrei repartizează implementatorului, apoi QA reverifică versiunea nouă. O propunere de regresie explică ce protejează, când eșuează, lipsa acoperită și ce nu dovedește. Citirea raportului nu reexecută proba.

Exemplu ipotetic: la hotel, cererea poate fi primită durabil fără ca rezervarea să fie confirmată. QA verifică distinct aceste stări, fără a inventa disponibilitate sau integrare Booking.

## Surse

Procedură Seevice după gstack, MIT, revizia verificată la 11 noiembrie 2026: [exploratory.md](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/qa-only/sections/exploratory.md), [reporting.md](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/qa-only/sections/reporting.md), [system-functional.md](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/qa/sections/system-functional.md). Fără importarea buclei care repară produsul, a comenzilor sau a scorurilor drept dovezi.
