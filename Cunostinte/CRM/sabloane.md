# Șabloane de lucru CRM

Modelele de mai jos sunt goale și reutilizabile. Câmpurile dintre paranteze se completează din dovezile cazului autorizat. Nu sunt cereri de execuție, rezultate reale sau aprobări și nu extind schema comună a sarcinii; sunt artefacte de domeniu referențiate din ea. Nu se transmit pentru execuție cu lipsuri materiale ascunse.

## Decizie și delimitare

```text
Caz / sarcină / mandat / revizie: [referințe verificate]
Rezultat util și utilizator: [ce trebuie să poată face]
Problema și baza actuală: [fapte, sursă, volum/perioadă]
Recomandarea principală: [reutilizare / configurare / integrare / extensie]
De ce este suficientă: [cerințe acoperite]
Alternativa relevantă și condiția schimbării: [dacă există]
Proces / titular / artefact atribuit: [identitate și responsabilitate]
Sistem / ediție / plan / mediu: [confirmate sau necunoscute]
Cost și ipoteze: [sursă și formulă; fără sumă inventată]
Bibliotecă folosită: [module și revizii]
Lacuna punctuală care schimbă decizia: [sau nu există]
Criteriu și următorul responsabil: [observabil / rută]
```

## Etapă comercială și routing

| Element | De completat |
|---|---|
| Obiect și etapă | [contact/company/lead/deal; semantica confirmată] |
| Intrare și ieșire | [condiții observabile și dovadă] |
| Owner / fallback | [rol/persoană/coadă eligibilă și lipsă owner] |
| Următor pas / termen | [acțiune și termen convenit] |
| Revenire / descalificare | [motiv, istoric și titular] |
| Efecte declanșate | [ciornă / notificare / mesaj / ERP; autorizare separată] |

## Mapping și reconciliere

```text
Obiect / câmp sursă / tip: [identificatori și proveniență]
Tenant / obiect / câmp destinație: [ținta exactă]
Cheie și autoritate pe scriere: [stabile; nu doar nume/email]
Transformare / valori goale / excepții: [regulă și titular]
Asocieri și ordinea încărcării: [cardinalitate și dependențe]
Manifest / excluderi / duplicate: [fără unire automată]
Reconciliere pe categorii și relații: [criteriu și sursă]
Preferințe / suppression / ownership: [ce trebuie păstrat]
Efectele instrumentului de import/sync: [ce poate declanșa]
Stare și probe: [pregătit/nerulat, ori rezultat real identificabil ulterior]
Operatorul și recuperarea: [atribuite separat]
```

## Automatizare și oprire

```text
Regulă / titular / revizie: [scop și criterii]
Trigger / obiecte / intrări autorizate: [surse și tenant]
Înscriere / reînscriere / excluderi: [inclusiv răspuns și schimbarea contextului]
Segment dinamic sau snapshot: [semnificație și moment]
Owner și fallback: [eligibilitate / responsabilul excepției]
Întârziere / program / fus: [confirmate]
Condiții reverificate înainte de efect: [mandat, destinatar, preferințe etc.]
Intenție stabilă / deduplicare / reconciliere: [mecanisme reale necesare]
Efecte și autoritatea lor: [pregătirea nu este activare sau trimitere]
Stop / suppression / confirmarea propagării: [operator și probe]
Versiune efectivă / rezultate întârziate: [nu reactivează oprirea]
Revenire / compensare: [ce poate și ce nu poate anula]
```

## Indicator și concluzie

```text
Întrebarea de business / titular: [decizia urmărită]
Indicator / formulă / unitate: [definiție]
Sursă / revizie / perioadă / fus / monedă: [identificabile]
Populație / cohortă / numitor / excluderi: [fără selecție ascunsă]
Model și fereastră de atribuire, dacă există: [limite]
Duplicate / asocieri multiple / tracking și boți: [tratament]
Rezultat observat și dovada: [nu se inventează]
Interpretare și incertitudini: [nu confunda atribuirea cu efectul cauzal]
Ce rămâne necunoscut: [impact asupra concluziei]
```

## Verificare și predare

Păstrează cerința/criteriul, artefactul și revizia, platforma/planul/mediul, datele și efectele autorizate, executantul, rezultatul așteptat și cel observat, probele și limitările. Starea inițială este **nerulat**. O simulare nu devine execuție; QA, UAT, securitatea și aprobarea lansării rămân distincte. Se predau modulele schimbate, diferența de revizie, autoverificările, excepțiile și operatorul următor, prin Andrei/Luffy.

Aceste șabloane sunt sinteza proprie Seevice a regulilor comune, a [metodei CRM](../../Organizare/implementarea-crm.md) și a modulelor din [bibliotecă](index.md). Pentru detalii se folosește modulul relevant; nu se reia automat cercetarea externă.
