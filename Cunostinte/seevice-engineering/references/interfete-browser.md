# Interacțiuni web care păstrează contextul

Petrică aplică acest modul când proiectează formulare, navigare, filtre, dialoguri sau interfețe mobile; Mihail și Pepe îl folosesc în componenta atribuită. Intrarea este parcursul și designul aprobate, conținutul real, dispozitivele relevante și ce stare poate fi partajată. Modulul completează preferințele existente: fără Inter implicit și fără etichete decorative repetitive; labelurile funcționale rămân.

Pentru un formular, notează comportamentul browserului, nu doar aspectul: eticheta și aria activă, `name`, tipul și `inputmode` potrivite, completarea automată, lipirea textului, păstrarea valorilor și focalizarea după eroare. Nu bloca paste pentru a simula securitatea și nu dezactiva global autocomplete. Nu promite salvarea datelor la navigare dacă nu există mecanism real. Avertizarea pentru date nesalvate se aplică schimbărilor relevante și se verifică în browserele cerute; nu impune un dialog la orice ieșire.

Pentru listări, decide ce filtre, taburi sau paginare merită păstrate în URL pentru revenire, refresh și distribuire. Nu pune date sensibile, tokenuri ori stări private în URL și nu sincroniza mecanic orice stare locală. Precizează comportamentul Back/Forward și al poziției de derulare. Un link real pentru navigare trebuie să păstreze deschiderea în tab nou; un buton exprimă acțiunea, fără a reimplementa inutil comportamentul nativ cu evenimente duplicate.

La dialoguri și elemente fixe, verifică focusul la deschidere/închidere, revenirea la controlul inițial, închiderea adecvată și posibilitatea de a ajunge la câmpul invalid. Tastatura mobilă, notchul și zonele sigure nu trebuie să acopere acțiunea necesară. Nu rezolva overflowul doar ascunzând conținutul și nu dezactiva zoomul. Mișcarea și tranzițiile trebuie să permită interacțiunea și reducerea animației potrivit cerințelor existente.

Predarea conține un tabel scurt cu control, stare, rezultat observabil și implementator. Cazurile sintetice pot include text lung, câmp invalid și revenire după navigare, etichetate ca propuneri până la execuție. O sugestie Vercel este euristică, nu criteriu legal și nu defect confirmat; fără Title Case englezesc impus textelor românești ori refactor pentru gustul autorului ghidului. NeaEmil verifică independent buildul în mandat, iar Petrică verifică fidelitatea designului.

Sursă: Vercel Web Interface Guidelines, `command.md`, commit `434b7f91364665f2f733b310ec54809bf8f37937`, MIT. Procedură proprie, adaptată și limitată; nu preia obligația skillului însoțitor de a descărca ghidul la fiecare utilizare.
