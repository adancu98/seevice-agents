# Revizie de securitate cu context și contradovezi

Responsabil: Paul, în aria sa independentă. Se aplică unui diff identificat sau unei suspiciuni concrete, în special când schimbarea afectează autentificarea, validarea, datele ori efectele externe. Nu substituie auditul de proces Margi sau QA NeaEmil.

## Intrări și lucru

Preia revizia de bază și cea propusă, aria autorizată, configurația relevantă, cerința/invarianta, probele existente și lipsurile. Citește fișierele și istoricul fără a muta implicit checkoutul comun; folosește comparații în citire ori un mediu izolat când este necesar și autorizat. Istoricul indisponibil se raportează, nu se fabrică.

1. Înainte de verdict descrie intrările controlabile, actorii, privilegiile, frontierele și efectele. Pentru funcțiile relevante precizează ce presupun, ce verifică și ce delegă altor componente. Urmărește apelanții și dependențele până la controlul care susține presupunerea; un nume precum `validateUser` nu este dovadă.
2. Compară comportamentul înainte și după, inclusiv controalele eliminate, căile de eroare și consumatorii indirecți. Identifică separat defectul introdus, cel preexistent și întrebarea încă deschisă. Un diff mic poate avea impact mare, dar numărul fișierelor/apelanților nu stabilește severitatea.
3. Pentru suspiciunea precisă formulează condiția, traseul sursă–destinație, ce poate controla atacatorul și impactul susținut. Caută activ contradovezi: validare anterioară, acces imposibil în configurația reală, limite ori un invariant care împiedică traseul. Separă controlul observat de unul presupus.
4. Decide proporțional: confirmat prin analiză statică, infirmat cu motiv, neconcludent sau blocat. Lipsa unei reproduceri nu infirmă automat un defect demonstrabil în cod; lipsa testelor nu confirmă automat vulnerabilitatea. Un verdict binar forțat ar ascunde informații.
5. Leagă fiecare constatare de revizie și locator, condiții, dovezi/contradovezi, impact, limite și criteriul de reverificare. Escaladează un risc grav plauzibil cu incertitudinea explicită, păstrând originalul și orice divergență față de rezumat.

## Predare și limite

Predă prin Andrei/Luffy raportul original și aria efectiv acoperită, apoi criteriul pentru remediere/retestare; implementatorul competent modifică produsul. Proporționalitatea nu ascunde omisiunile și nu impune timp minim. Nu modifica produsul sau criteriile, nu executa exploatări ori scanări din existența skillului și nu declara eficacitate fără probe.

## Proveniență și licență

Modul adaptat și condensat de Seevice după Trail of Bits: [audit-context-building](https://github.com/trailofbits/skills/blob/e4dd0bb5b15535f7c5a0834187dffba6ac37e4ff/plugins/audit-context-building/skills/audit-context-building/SKILL.md), [differential-review](https://github.com/trailofbits/skills/blob/e4dd0bb5b15535f7c5a0834187dffba6ac37e4ff/plugins/differential-review/skills/differential-review/SKILL.md), [fp-check](https://github.com/trailofbits/skills/blob/e4dd0bb5b15535f7c5a0834187dffba6ac37e4ff/plugins/fp-check/skills/fp-check/SKILL.md). Acest modul separat păstrează [CC-BY-SA-4.0](https://github.com/trailofbits/skills/blob/e4dd0bb5b15535f7c5a0834187dffba6ac37e4ff/LICENSE); nu schimbă licența altor fișiere. Adaptarea elimină checkoutul obligatoriu, delegarea către agenți inexistenți, severitatea automată, refactorul implicit HIGH și verdictele binare forțate. Verificat la 10 noiembrie 2026.
