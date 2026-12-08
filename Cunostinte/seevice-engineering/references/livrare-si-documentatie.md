# Predare, documentație și versiunea observată

Folosește metoda la o schimbare de interfață ori la predarea în operare/suport. Vali deține numai operațiile atribuite; Tudor urmărește cazul și obligațiile, fără drept de deploy. Metoda completează procedurile existente, fără pipeline, conexiune sau aprobare nouă.

## Intrare și livrabil

Intrările sunt mandatul, cazul/revizia, delta funcțională, commitul și buildul cu amprente, configurația și mediul, probele aplicabile, documentația existentă și operatorul desemnat. Ieșirea este o fișă scurtă: schimbare → document afectat → stare/probă → responsabil → verificare rămasă. Nu construi documente suplimentare dacă sursa existentă servește deja cititorul.

## Procedură proporțională

1. Identifică numai suprafața schimbată: comandă, câmp, endpoint, ecran, permisiune, configurare sau procedură. Compară descrierea cu sursa și versiunea efectivă. Documentația de referință explică interfața/opțiunile; ghidul practic explică o sarcină; tutorialul instruiește un începător; explicația justifică o decizie. Selectează numai formele necesare. O schimbare minoră nu impune toate cele patru.
2. Pentru fiecare document relevant consemnează actualizat, verificat și încă actual, lipsă ori blocat, cu locul și proba. Nu modifica politica ori criteriul ca să corespundă unei implementări greșite; predă contradicția responsabilului prin Andrei/Luffy. Vali și Tudor redactează numai documentele atribuite, iar lacunele din alte arii sunt predări, nu editări autonome.
3. Separă sursa pregătită, artefactul testat, configurația publicată și versiunea observată de consumatorul interfeței. Când integrarea permite, verifică identificatorul buildului, revizia protocolului/catalogului și capabilitatea efectiv primită printr-un apel relevant, fără a inventa endpointuri. Un proces pornit ori o pagină veche nu dovedește adoptarea. La neconcordanță păstrează diagnosticul și propune refresh/restart operatorului competent; citirea nu repetă sarcina încheiată.
4. Runbookul atribuit păstrează ținta, custodele, precondițiile, verificările înainte/după, oprirea, revenirea permisă, escaladarea și obligațiile rămase. Referințele protejate la secrete nu devin valori copiate în documente. Inspectează dacă un push/merge/tag ar declanșa publicare ori cost; pregătirea documentației nu le autorizează.
5. După publicarea autorizată, operatorul verifică versiunea servită și funcția critică afectată, în mediul și cu efectele permise. Semnalele și condițiile de oprire/revenire sunt definite înaintea operației. Tudor urmărește probele și predarea; nu execută rollback din tichet. Rezultatul fără probe suficiente rămâne limitat, iar QA, securitatea și acceptarea rămân distincte.

Exemplu ipotetic: sursele includ un raport QA nou, dar chatul consumator afișează predarea veche. Se raportează diferența de versiune și verificarea read-only necesară după reîncărcare; nu se recreează cazul sau emailurile.

Surse metodologice gstack, commit `0ead11c8e20a82e249f36c3abf89599dfe602324`, MIT, Copyright (c) 2026 Garry Tan: [document-release](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/document-release/SKILL.md.tmpl), [document-generate](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/document-generate/SKILL.md.tmpl), [readiness-gate](https://github.com/garrytan/gstack/blob/0ead11c8e20a82e249f36c3abf89599dfe602324/land-and-deploy/sections/readiness-gate.md.tmpl). Procedură proprie Seevice; fără importarea comenzilor, actualizărilor sau automatismelor de publicare.
