# Recuperarea proiectului Seevice

Pachetul cloud conține profilurile curente, regulile comune, registrele, cercetările locale și șabloanele comerciale pentru verificare. Fișierele manifest-sha256.json din arhivă permit verificarea conținutului extras. Acesta este un snapshot documentar, fără secrete și fără configurarea conturilor sau a execuției cloud.

Pe un calculator sau executor nou, se recuperează mai întâi arhiva privată și se verifică amprenta descărcării față de Page-ul Seevice. Se extrage într-un dosar separat, se verifică amprentele fișierelor și se citesc AGENTS.md și regulile comune. Originalele existente nu se suprascriu înainte de comparare și backup.

Fișierele TOML de la rădăcina pachetului sunt sursele profilurilor. Numărul și numele se verifică față de registrul inclus în același snapshot; inventarul curent are 29 de agenți. Pentru încărcarea în proiectul local se copiază în .codex/agents păstrând aceleași nume de fișier și se verifică parsarea și identitatea copiilor. Disponibilitatea în aplicație se verifică după reîncărcarea configurației; existența fișierului nu demonstrează că profilul a fost încărcat într-o conversație deja pornită.

Pentru execuție în cloud, executorul trebuie configurat să încarce profilurile și politica exacte; TOML-ul nu se importă automat în n8n. Conexiunile se refac prin sistemele de credențiale și conturile autorizate. Snapshotul nu conține parole, chei API, tokenuri OAuth sau exportul credențialelor n8n.

Restaurarea serviciilor, a registrelor operaționale și a datelor viitoare ale clienților cere backupurile dedicate ale acelor servicii și o procedură verificată. Verificarea CRC și a amprentelor acestei arhive nu reprezintă un test de restaurare a sistemului operațional complet.
