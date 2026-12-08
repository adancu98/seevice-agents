# QA în browser cu stare și probe identificabile

NeaEmil folosește modulul pentru o verificare web delimitată; Mihail și Pepe îl pot consulta pentru autoverificare, fără a o numi independentă. Intrările sunt buildul, URL-ul și mediul autorizate, criteriile, conturile/datele sintetice, efectele permise și directorul privat pentru probe. În etapa de construire a agenților se pregătește planul; nu se pornește browserul sau aplicația prin citirea modulului.

Înaintea execuției autorizate, construiește o listă proporțională din cerințe, controalele implementate și afirmațiile pe care vrei să le confirmi. Pentru fiecare control ori stare materială notează acțiunea normală a utilizatorului, rezultatul așteptat, dovada funcțională și observația vizuală necesară. Un criteriu subiectiv se explică printr-un comportament observabil, fără inventarea unui standard. Păstrează lista sincronizată dacă apare o stare relevantă nouă.

Alege instrumentul disponibil și potrivit proiectului; nu schimba sandboxul și nu instala global un CLI doar fiindcă un skill recomandă asta. Scripturile, hookurile și pornirea serverului se inspectează înaintea execuției. Confirmă procesul și portul corect fără a închide servicii străine. Folosește context izolat și protejează cookieurile, starea autentificată și trace-urile conform regulilor QA existente.

Observă pagina înaintea acțiunilor. Când folosești referințe de elemente obținute dintr-un snapshot, reîmprospătează-l după navigare, dialog, schimbare substanțială de DOM ori referință expirată. Nu inventa identificatori. Într-o suită Playwright, preferă localizatori după rol/nume și aserțiuni care așteaptă starea cerută. `networkidle`, un timeout fix sau lipsa erorilor în consolă nu dovedesc că fluxul este gata. Alege condiția funcțională relevantă.

Exercită controalele prin intrări de utilizator și verifică rezultatul vizibil, separat de inspecția internă. Injectarea unui rezultat cu JavaScript sau modificarea stării prin `evaluate` nu demonstrează că utilizatorul poate finaliza acțiunea. Pentru aria vizuală inspectează și starea după interacțiune, conținutul dens relevant, focusul și posibilul clipping. Captura completă ajută orientarea, dar nu înlocuiește verificarea regiunii și viewportului cerute.

Închide numai procesele proprii când ai terminat și păstrează istoricul încercărilor. Predă matricea criteriu–stare–probă, defectele cu pași și aria nerulată. Nu modifica produsul sau baselineul pentru a obține verde; implementatorul remediază și QA reverifică revizia. Acest modul nu transformă emularea în test pe telefon fizic.

Surse: OpenAI `playwright`, commit `49f948faa9258a0c61caceaf225e179651397431` (Apache 2.0), plus documentația oficială Playwright. Ideile de inventar și verificare vizuală din `playwright-interactive` sunt adaptate fără cerința sa de dezactivare a sandboxului. Procedură proprie Seevice, fără scripturi executabile importate.
