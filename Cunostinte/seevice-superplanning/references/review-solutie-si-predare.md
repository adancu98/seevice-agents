# Revizia soluției și a predării

Aplică metoda la o soluție cu impact tehnic material, la o integrare nouă ori la predarea unui plan către implementare. Darius deține recomandarea tehnică, Andrei unitățile și responsabilitățile; folosesc mandatul, cerințele, reviziile și deciziile existente. O analiză proporțională completează artefactul valabil, fără o nouă planificare integrală.

## Decizii înainte de detaliere

Pentru o graniță nouă de modul, serviciu sau responsabilitate care poate schimba decizia, Darius compară două structuri realmente diferite. Arată unde trăiește starea autoritativă, cine poate modifica datele, ce ascunde fiecare componentă și ce contract trece granița. Două biblioteci pentru aceeași structură nu sunt automat două soluții arhitecturale. Nu impune comparația pentru fiecare bug sau pentru o decizie deja stabilită fără informație nouă.

Recomandarea precizează motivul, costul de implementare și operare cunoscut ori necunoscut, compromisurile și condiția care ar schimba alegerea. Pentru integrarea materială descrie un eșec plauzibil: ce s-a executat, ce rămâne incert, ce vede utilizatorul, cine reconciliază și ce probă ar verifica recuperarea. Un test propus rămâne nerulat până există dovada execuției.

În faza tehnică locală actuală, estimarea rămâne în ore, iar costurile externe rămân `not_quoted`. Indică sursele și aprobările necesare fără sume sau câmpuri noi în contractul de ieșire. Metoda nu autorizează prețuri și nu relaxează schema fazei curente.

## Revizie și artefact

Caută în aria citită efectiv responsabilități împărțite ambiguu, interfețe care expun detalii interne, straturi care doar retransmit și două căi concurente pentru aceeași operațiune. Listele de faze ori stări sincronizate manual pot fi o oportunitate de consolidare; existența lor nu demonstrează un defect. Leagă fiecare observație de un fișier, simbol, contract sau paragraf și explică mecanismul și impactul. Fără probă suficientă, notează ipoteza ori riscul, fără refactorizare automată.

Andrei verifică în unitățile existente legătura cerință–comportament–artefact–probă așteptată. Fiecare artefact și efect are un responsabil, intrări identificabile și un destinatar confirmat. La graniță arată ce primește următorul rol, condiția de preluare și decizia încă deschisă; nu transfera executantului o regulă de business de ghicit.

## Exemplu de integrare

Pentru o cerere de programare la service, serverul poate înregistra cererea, iar răspunsul către browser să se piardă. Soluția propusă păstrează identificatorul aceleiași intenții, verifică înregistrarea și afișează starea reală; o retransmitere oarbă poate dubla cererea. Darius descrie contractul și dovada necesară, Andrei atribuie implementarea și verificarea rolurilor competente. Acesta este un scenariu de proiectare, nu un test trecut sau un defect constatat.

## Limite și surse

Predarea nu acordă acces, nu activează agenți și nu schimbă schema SQLite, fluxurile sau producția. QA și aprobările rămân distincte; proprietarul primește deciziile prin Luffy.

- [gstack: alternative structurale și revizie tehnică](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/plan-eng-review/sections/review-sections.md.tmpl)
- [gstack: trecerea de la plan la revizia tehnică](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/autoplan/sections/eng-phase.md.tmpl)
