# Compatibilitatea PostgreSQL cu aplicația și poolul

Responsabil: Robert pentru contractul și diagnosticul de date atribuit. Se folosește la interogări lente, epuizarea conexiunilor sau o schimbare de driver, pooler, schemă ori paginare. Completează regulile existente despre RLS, migrare și măsurare; nu oferă rol DBA ori drept de execuție în producție.

## Intrări și lucru

Preia motorul/versiunea, driverul și configurația sa fără secrete, modul și versiunea poolerului, tranzacțiile aplicației, interogările reprezentative și invarianta protejată. Identifică ownerul de cod și operatorul; nu propune o valoare de pool doar din numărul de procesoare.

1. Construiește o matrice a funcțiilor de sesiune folosite: prepared statements, setări de sesiune/context tenant, tabele temporare, LISTEN și lockuri de sesiune. Verifică pentru modul real al poolerului ce persistă și ce nu. Distinge prepared statements la nivel de protocol de comenzile SQL PREPARE/DEALLOCATE; suportul nu este identic. Nu confunda parametrizarea valorilor, necesară securității, cu numirea și memorarea planului.
2. Verifică opțiunile driverului din API-ul său real. Nu copia un presupus flag `prepare: false` între biblioteci. Stabilește proprietatea și durata conexiunii pe tranzacție, eliberarea la eroare și resetarea contextului. Nu dezactiva RLS ori filtrarea tenantului pentru compatibilitate.
3. Pentru indecși documentează predicatele, ordinea sortării, distribuția și volumul, costul scrierilor și planul. Un index compus sau parțial este o ipoteză de optimizare. Predicatul parțial, parametrizarea și planurile generice pot schimba aplicabilitatea. Nu declara că un index nu poate fi folosit doar deoarece lipsește prima coloană; verifică motorul și planul.
4. Pentru paginare stabilește ordinea totală stabilă, cheia de departajare, nulurile, direcția și comportamentul la modificări concurente. Cursorul păstrează filtrele și drepturile, fără a deveni token de autorizare. Compară cu OFFSET în raport cu cerința de navigare; nu promite complexitate ori viteză universală.
5. O migrare reluabilă verifică schema, tabelul și definiția constrângerii, nu numai numele găsit în catalog. Existența unui obiect omonim nu demonstrează invariantul. Concurența, lockurile și aplicarea rămân în planul de migrare autorizat.

## Predare și limite

Predă matricea de compatibilitate, interogarea/configurația identificată, ipoteza și planul comparabil de măsurare; propunerile de cod merg implementatorului, cele operaționale lui Vali prin Andrei. EXPLAIN ANALYZE execută interogarea; nu rulează implicit. Procentele din tutoriale nu sunt rezultate, iar modificarea unui fișier nu demonstrează performanță îmbunătățită.

## Surse și corecții

[Supabase Postgres skill](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/SKILL.md), [MIT](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/LICENSE), folosit selectiv. Exemplele despre prepared statements și regula absolută a primei coloane au fost corectate prin [PgBouncer](https://www.pgbouncer.org/features.html), [node-postgres](https://node-postgres.com/features/queries) și [PostgreSQL 18](https://www.postgresql.org/docs/18/indexes-multicolumn.html). Verificat la 10 noiembrie 2026; nicio comandă din surse nu a fost executată.
