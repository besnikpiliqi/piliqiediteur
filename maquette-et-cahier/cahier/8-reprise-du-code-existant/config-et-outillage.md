# Code existant : configuration, routes, amorçage et outillage

58 fichiers : 36 à garder, 19 à adapter, 0 à remplacer, 3 à retirer. Méthode, sorts et totaux : `0-index.md`.

| Fichier | Sort | Lot | Ce qui change |
| --- | --- | --- | --- |
| `.editorconfig` | garder | L01 | rien |
| `.env.demonstration.example` | retirer | L01 | retiré : réglages de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») |
| `.env.example` | adapter | L01 | retire les réglages de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») (`PILIQI_SITE`, registre, copies) ; PostgreSQL 18 ; « magasin » → « établissement » ; perd ses renvois aux fichiers retirés (`SiteDePiliqi`); retire `PILIQI_SEMIS_MOT_DE_PASSE` et les phrases sur le semis, supprimé |
| `.gitattributes` | garder | L01 | rien |
| `.github/dependabot.yml` | garder | L01 | arrêté (`open-pull-requests-limit: 0`) |
| `.github/workflows/audit-quotidien.yml` | garder | L01 | rien : l'audit des dépendances chaque jour à 05:17 UTC (2.9) |
| `.github/workflows/tests.yml` | adapter | L01 | retire la tâche « Bases modèles de la démonstration » (ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites »)) ; garde les tâches de 2.9 ; retire la tâche « Semis complet » (semis supprimé (décision de l'éditeur du 08/12/2026, `CLAUDE.md` point 6)) |
| `.gitignore` | adapter | L01 | retire les dossiers de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») |
| `AGENTS.md` | garder | L01 | rien |
| `README.md` | adapter | L01 | réécrit comme 2.1 et L01 : installation du poste Windows (XAMPP, PHP 8.5, PostgreSQL 18 en UTF8 et `C.UTF-8`), commandes permises sur le poste ; retire l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») ; perd ses renvois aux fichiers retirés (`BasesModelesTest`, `CreerUneCopie`, `DemonstrationTestCase`, `OuvrirLaCopie`, `TachesDesSites`, `TestCaseDuNavigateurDeLaDemonstration`); retire ses parties sur le semis supprimé (`migrate:fresh --seed`, le groupe de tests `semis`, la liste des comptes semés, les nombres de lignes semées) |
| `artisan` | garder | L01 | rien |
| `boost.json` | garder | L01 | rien |
| `bootstrap/app.php` | adapter | L01 | retire les tâches et les routes de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») (copies, registre, messages) ; garde le planificateur à l'heure de Paris, sans tâche quotidienne entre 2 h et 3 h (L02) ; « magasin » → « établissement » ; perd ses renvois aux fichiers retirés (`ConstruireLesModelesDeLaDemonstration`, `CopieEnLectureSeule`, `LireLEtatDeLaDemonstration`, `MarquerLesFinsDesDemonstrations`, `MesurerLesCopiesDeLaDemonstration`, `NettoyerLaDemonstration` et 13 autres); perd aussi son renvoi à `SemisEnCours` (le `skip` des tâches planifiées pendant le semis, « Semis supprimé ») |
| `bootstrap/cache/.gitignore` | garder | L01 | rien |
| `bootstrap/providers.php` | adapter | L01 | retire `SiteDeDemonstrationServiceProvider` ; `SiteDePiliqiServiceProvider` devient `ConfigurationDuServeurServiceProvider` ; perd ses renvois aux fichiers retirés (`SiteDeDemonstrationServiceProvider`) |
| `composer.json` | adapter | L01 | versions de 2.2 ; « magasin » → « établissement » dans les scripts; retire l'autochargement `Database\Seeders\` du dossier `database/seeders/` supprimé |
| `composer.lock` | garder | L01 | rien |
| `config/app.php` | garder | L01 | rien |
| `config/auth.php` | garder | L07 | rien |
| `config/cabinets.php` | garder | L46 | rien |
| `config/cache.php` | adapter | L01 | retire le cache des copies de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») ; perd ses renvois aux fichiers retirés (`OuvertureDUneCopie`) |
| `config/caisse_securisee.php` | adapter | L01 | L01 : retire la clé de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») ; perd ses renvois aux fichiers retirés (`SiteDePiliqi`) · L20 : rien d'autre : il suit déjà la maquette et les règles |
| `config/conservation.php` | garder | L80 | rien : durées de conservation de « Caisse et clôtures » |
| `config/database.php` | adapter | L01 | retire les connexions du registre et du rôle `demo_admin` de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») ; garde la session en UTC (2.3) ; perd ses renvois aux fichiers retirés (`SiteDePiliqi`) |
| `config/demonstration.php` | retirer | L01 | retiré : réglages de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») |
| `config/dompdf.php` | garder | L21 | rien |
| `config/editeur.php` | remplacer | L84 | la liste des opérateurs sort de la configuration : ils deviennent des comptes à part de l'éditeur (« Administration de l'éditeur ») ; seule l'adresse e-mail des alertes de l'éditeur (`email`) y reste |
| `config/filesystems.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les disques · L08 : rien d'autre : il suit déjà la maquette et les règles |
| `config/journal_audit.php` | adapter | L01 | L01 : retire les clés épinglées « démonstration » de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») · L05 : rien d'autre : il suit déjà la maquette et les règles |
| `config/livewire.php` | garder | L06 | rien |
| `config/logging.php` | garder | L01 | rien |
| `config/mail.php` | adapter | L01 | L01 : retire le transport « demonstration » de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») ; perd ses renvois aux fichiers retirés (`TransportDeLaDemonstration`) · L08 : rien d'autre : il suit déjà la maquette et les règles |
| `config/piliqi.php` | adapter | L01 | retire `site` (`PILIQI_SITE`) de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») ; perd ses renvois aux fichiers retirés (`SiteDePiliqi`); retire `semis_mot_de_passe` (`PILIQI_SEMIS_MOT_DE_PASSE`) du semis supprimé |
| `config/queue.php` | adapter | L01 | retire les files des copies et du registre de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») ; perd ses renvois aux fichiers retirés (`TravauxDesCopies`) |
| `config/services.php` | adapter | L01 | L01 : retire les pilotes de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») · L09 : rien d'autre : il suit déjà la maquette et les règles |
| `config/session.php` | adapter | L01 | L01 : retire le témoin `piliqi-demo-session` de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») · L07 : rien d'autre : il suit déjà la maquette et les règles |
| `infection.json5` | garder | L01 | rien |
| `package-lock.json` | garder | L01 | rien |
| `package.json` | garder | L01 | rien |
| `phpstan.neon` | garder | L01 | rien |
| `phpunit.xml` | adapter | L01 | retire la suite et le groupe de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») ; groupes de 2.8; retire aussi le groupe `semis` et sa phrase (semis supprimé) |
| `psalm-temoin.xml` | garder | L01 | rien |
| `psalm.xml` | garder | L01 | rien |
| `routes/demonstration.php` | retirer | L01 | retiré : routes de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») |
| `routes/web.php` | adapter | L06 | L01 : retire les routes de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») ; perd ses renvois aux fichiers retirés (`OuvrirMaDemonstrationController`) · L06 : garde les routes hors panneaux de 2.5, chacune avec sa limite de débit |
| `storage/app/.gitignore` | garder | L01 | rien |
| `storage/app/private/.gitignore` | garder | L01 | rien |
| `storage/app/public/.gitignore` | garder | L01 | rien |
| `storage/framework/.gitignore` | garder | L01 | rien |
| `storage/framework/cache/.gitignore` | garder | L01 | rien |
| `storage/framework/cache/data/.gitignore` | garder | L01 | rien |
| `storage/framework/sessions/.gitignore` | garder | L01 | rien |
| `storage/framework/testing/.gitignore` | garder | L01 | rien |
| `storage/framework/views/.gitignore` | garder | L01 | rien |
| `storage/logs/.gitignore` | garder | L01 | rien |
| `storage/qualite/.gitignore` | garder | L01 | rien |
| `tools/psalm/composer.json` | garder | L01 | rien : Psalm et son extension Laravel installés à part (2.2) |
| `tools/psalm/composer.lock` | garder | L01 | rien |
