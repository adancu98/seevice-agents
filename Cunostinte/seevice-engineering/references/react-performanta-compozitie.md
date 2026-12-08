# React performant și componente explicite

Aplică acest modul numai când proiectul atribuit folosește React sau Next.js și schimbarea privește cereri, randare, bundle ori componente reutilizabile. Mihail și Pepe păstrează modulele repartizate; Darius păstrează arhitectura. Skillul nu justifică migrarea unui site simplu la React, schimbarea versiunii ori introducerea unei biblioteci doar pentru a urma exemplul.

Înregistrează versiunea, ruta și buildul, comportamentul cerut, datele permise și simptomul observat. Caută întâi dependențele dintre operații: cererile independente pot porni concomitent, dar o cerere care necesită identitatea, dreptul sau rezultatul celeilalte așteaptă condiția sa. Limitează concurența după cote și resurse. Un `Promise.all` nu anulează automat operațiile deja pornite și nu transformă efectele externe în tranzacție; tratează explicit eșecul parțial. Evită să instalezi o bibliotecă de paralelizare pentru un caz rezolvabil clar cu instrumentele proiectului.

Pentru încărcarea inițială, identifică ce cod trebuie livrat clientului, ce poate rămâne pe server și ce componentă grea este folosită doar la o acțiune. Aplică importuri selective ori încărcare la cerere când bundlerul și experiența o justifică. Păstrează starea de încărcare, accesibilitatea și tratarea erorii; mutarea unei întârzieri la primul click nu demonstrează îmbunătățirea. Optimizările fonturilor, imaginilor și scripturilor respectă designul și regulile de confidențialitate existente.

În SSR/RSC, nu păstra utilizatorul sau datele cererii într-o variabilă mutabilă comună modulului. Distinge deduplicarea unei cereri de cache-ul între cereri; cel din urmă cere chei complete, izolare pe tenant/drepturi, invalidare, retenție și semantica deploymentului. Nu introduce cache de utilizatori prin copierea unui exemplu. Autorizează acțiunile server la fiecare operație; pagina protejată sau middleware-ul nu sunt dovada autorizării acțiunii directe.

Când o componentă acumulează moduri booleene care permit combinații invalide, descrie variantele și invariabilele, apoi preferă compoziția ori variante explicite suficient de simple. Un boolean firesc precum `disabled` nu este defect automat. Nu introduce un provider/context pentru fiecare componentă și nu transforma React 19 într-o cerință pentru un proiect mai vechi. Păstrează contractul public și verifică stările modificate.

Predă diferența implementată și proba relevantă înainte/după, în aceleași condiții când compari. Cifrele din exemplele Vercel sunt afirmații ale sursei, nu rezultate Seevice. Fără măsurare, formulează beneficiul așteptat ca ipoteză. Testele și efectele reale urmează etapa și mandatul existente.

Surse fixate: Vercel `react-best-practices` și `composition-patterns`, commit `1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62`; căi și amprente în manifestul cercetării. Procedură proprie Seevice; nu importă automat întregul ghid sau comenzile sale.
