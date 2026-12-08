# Rapport · reprise du code existant (cahier/8, C17, cahier/5)

8 décembre 2026. Copie de travail : `copie/` (branche locale `travail-plan-reprise`). Rien n'est commité.

## 1. Totaux

2109 fichiers dans la liste de référence (`git ls-files`, hors `maquette-et-cahier/`, `.claude/`, `notes/`, `CLAUDE.md`).

- garder : 586
- adapter : 1298
- remplacer : 14
- retirer : 211

Par lot (lot principal ; dernière colonne : lignes qui citent le lot, fichiers reçus d'un autre lot compris) :

| Lot | Fichiers | Garder | Adapter | Remplacer | Retirer | Lignes qui citent le lot |
| --- | --- | --- | --- | --- | --- | --- |
| L01 | 1268 | 98 | 965 | 0 | 205 | 1491 |
| L02 | 4 | 2 | 2 | 0 | 0 | 16 |
| L03 | 20 | 11 | 9 | 0 | 0 | 46 |
| L04 | 20 | 8 | 12 | 0 | 0 | 66 |
| L05 | 11 | 4 | 7 | 0 | 0 | 23 |
| L06 | 44 | 30 | 14 | 0 | 0 | 86 |
| L07 | 27 | 18 | 9 | 0 | 0 | 47 |
| L08 | 56 | 45 | 11 | 0 | 0 | 85 |
| L09 | 78 | 63 | 15 | 0 | 0 | 131 |
| L10 | 4 | 1 | 3 | 0 | 0 | 11 |
| L11 | 12 | 1 | 11 | 0 | 0 | 59 |
| L12 | 21 | 10 | 11 | 0 | 0 | 50 |
| L13 | 11 | 4 | 7 | 0 | 0 | 39 |
| L14 | 11 | 0 | 11 | 0 | 0 | 26 |
| L15 | 5 | 1 | 4 | 0 | 0 | 8 |
| L16 | 15 | 12 | 3 | 0 | 0 | 29 |
| L17 | 38 | 16 | 22 | 0 | 0 | 100 |
| L18 | 15 | 6 | 9 | 0 | 0 | 23 |
| L19 | 22 | 6 | 16 | 0 | 0 | 36 |
| L20 | 24 | 15 | 9 | 0 | 0 | 67 |
| L21 | 70 | 38 | 32 | 0 | 0 | 176 |
| L22 | 21 | 11 | 10 | 0 | 0 | 41 |
| L23 | 19 | 9 | 10 | 0 | 0 | 35 |
| L24 | 14 | 2 | 12 | 0 | 0 | 37 |
| L25 | 13 | 3 | 10 | 0 | 0 | 48 |
| L26 | 4 | 3 | 1 | 0 | 0 | 11 |
| L27 | 5 | 2 | 3 | 0 | 0 | 29 |
| L28 | 11 | 5 | 6 | 0 | 0 | 29 |
| L29 | 39 | 21 | 16 | 0 | 2 | 87 |
| L34 | 28 | 20 | 8 | 0 | 0 | 64 |
| L35 | 18 | 17 | 1 | 0 | 0 | 28 |
| L36 | 2 | 0 | 2 | 0 | 0 | 7 |
| L38 | 9 | 1 | 2 | 6 | 0 | 11 |
| L39 | 4 | 3 | 1 | 0 | 0 | 13 |
| L41 | 6 | 3 | 3 | 0 | 0 | 9 |
| L46 | 26 | 23 | 3 | 0 | 0 | 29 |
| L47 | 8 | 0 | 6 | 2 | 0 | 9 |
| L48 | 39 | 25 | 9 | 5 | 0 | 59 |
| L49 | 5 | 0 | 5 | 0 | 0 | 14 |
| L50 | 27 | 17 | 5 | 1 | 4 | 73 |
| L51 | 3 | 0 | 3 | 0 | 0 | 5 |
| L53 | 0 | 0 | 0 | 0 | 0 | 2 |
| L70 | 0 | 0 | 0 | 0 | 0 | 2 |
| L80 | 1 | 1 | 0 | 0 | 0 | 1 |
| L86 | 2 | 2 | 0 | 0 | 0 | 10 |
| — | 29 | 29 | 0 | 0 | 0 | 29 |

Les lots absents n'ont aucun code existant. « — » : le semis, arrêté (protocole, point 6).

## 2. Fichiers retirés, un par un

### L01 · ancien site de démonstration (`demonstration.md` : la maquette le remplace ; le premier lot du code supprime ce site) (140)

- `.env.demonstration.example`
- `app/Console/Commands/ConstruireLesModelesDeLaDemonstration.php`
- `app/Console/Commands/EpinglerLaCleDuJournalDAudit.php`
- `app/Console/Commands/GenererCleDesMessagesDeLaDemonstration.php`
- `app/Console/Commands/LireLEtatDeLaDemonstration.php`
- `app/Console/Commands/MarquerLesFinsDesDemonstrations.php`
- `app/Console/Commands/MesurerLesCopiesDeLaDemonstration.php`
- `app/Console/Commands/MigrerLesCopiesDeLaDemonstration.php`
- `app/Console/Commands/NettoyerLaDemonstration.php`
- `app/Console/Commands/PasserLesTachesDUneCopie.php`
- `app/Console/Commands/PasserLesTachesDesCopies.php`
- `app/Console/Commands/PurgerLesArchivesDeLaDemonstration.php`
- `app/Console/Commands/PurgerLesMessagesRecusDeLaDemonstration.php`
- `app/Console/Commands/PurgerLesTravauxEchouesDeLaDemonstration.php`
- `app/Console/Commands/RefaireLesCopiesDeLaDemonstration.php`
- `app/Console/Commands/RelancerLesMessagesDeLaDemonstration.php`
- `app/Console/Commands/RenvoyerLesDemandesDeLaDemonstration.php`
- `app/Console/Commands/ReprendreLesCopiesDeLaDemonstration.php`
- `app/Console/Commands/SemerLesEtatsDeLaDemonstration.php`
- `app/Console/Commands/SupprimerLesCopiesEchues.php`
- `app/Console/Commands/ToutEffacerLaDemonstration.php`
- `app/Domain/Demonstration/Actions/ChangerDeCompteAction.php`
- `app/Domain/Demonstration/Actions/DemanderUneDemonstrationAction.php`
- `app/Domain/Demonstration/Actions/LienTire.php`
- `app/Domain/Demonstration/Actions/OuvrirLaDemonstrationAction.php`
- `app/Domain/Demonstration/Actions/RecommencerLaDemonstrationAction.php`
- `app/Domain/Demonstration/Actions/RenouvelerLeLienDeLaDemonstrationAction.php`
- `app/Domain/Demonstration/Actions/TerminerLaDemonstrationAction.php`
- `app/Domain/Demonstration/Archives/ArchiverUneCopie.php`
- `app/Domain/Demonstration/Archives/FinDesCopies.php`
- `app/Domain/Demonstration/Bases/BasesDeLaDemonstration.php`
- `app/Domain/Demonstration/Bases/BrancherUneBase.php`
- `app/Domain/Demonstration/Bases/EmpreinteDuSchema.php`
- `app/Domain/Demonstration/Bases/IdentifiantSql.php`
- `app/Domain/Demonstration/Bases/ReglagesDeLaBase.php`
- `app/Domain/Demonstration/Bases/RolesDeLaDemonstration.php`
- `app/Domain/Demonstration/Construction/ConstruireUnModele.php`
- `app/Domain/Demonstration/Construction/CopiesDeLaDemonstration.php`
- `app/Domain/Demonstration/Construction/DemandeDeCopie.php`
- `app/Domain/Demonstration/Construction/DossiersDeLaDemonstration.php`
- `app/Domain/Demonstration/Construction/MigrationDesCopies.php`
- `app/Domain/Demonstration/Construction/NettoyageDeLaDemonstration.php`
- `app/Domain/Demonstration/Construction/SemisDuModeleParLeSemeur.php`
- `app/Domain/Demonstration/ConstructionDUnModele.php`
- `app/Domain/Demonstration/Contracts/SemisDUnModele.php`
- `app/Domain/Demonstration/Contracts/SiteDeDemonstration.php`
- `app/Domain/Demonstration/Courriels/SocieteDuCourriel.php`
- `app/Domain/Demonstration/Courriels/TransportDeLaDemonstration.php`
- `app/Domain/Demonstration/Enums/CauseDeLaFin.php`
- `app/Domain/Demonstration/Enums/EtatDUnModele.php`
- `app/Domain/Demonstration/Enums/EtatDUneCopie.php`
- `app/Domain/Demonstration/Enums/EtatDeLaDemonstration.php`
- `app/Domain/Demonstration/Enums/QuoiDuMessage.php`
- `app/Domain/Demonstration/Etat/EtatDuSite.php`
- `app/Domain/Demonstration/Etat/LectureDeLEtat.php`
- `app/Domain/Demonstration/Exceptions/ArchiveImpossible.php`
- `app/Domain/Demonstration/Exceptions/ChangementDeCompteRefuse.php`
- `app/Domain/Demonstration/Exceptions/ConstructionEnEchec.php`
- `app/Domain/Demonstration/Exceptions/CopieEnLectureSeule.php`
- `app/Domain/Demonstration/Exceptions/CopieImpossible.php`
- `app/Domain/Demonstration/Exceptions/MessageRefuse.php`
- `app/Domain/Demonstration/Exceptions/MessagesNonSignables.php`
- `app/Domain/Demonstration/Exceptions/NomDeBaseHorsDuMotif.php`
- `app/Domain/Demonstration/Exceptions/SiteDeDemonstrationInjoignable.php`
- `app/Domain/Demonstration/Exceptions/SiteMalConfigureException.php`
- `app/Domain/Demonstration/Integrations/SiteDeDemonstrationFactice.php`
- `app/Domain/Demonstration/Integrations/SiteDeDemonstrationParHttps.php`
- `app/Domain/Demonstration/Jobs/ArchiverPuisSupprimerUneCopie.php`
- `app/Domain/Demonstration/Jobs/CreerUneCopie.php`
- `app/Domain/Demonstration/Jobs/EnvoyerLeLienDeLaDemonstration.php`
- `app/Domain/Demonstration/Jobs/EnvoyerLesMessagesALaDemonstration.php`
- `app/Domain/Demonstration/Jobs/PreparerUneCopie.php`
- `app/Domain/Demonstration/Jobs/RattraperLesTachesDUneCopie.php`
- `app/Domain/Demonstration/Jobs/RefaireUneCopie.php`
- `app/Domain/Demonstration/Jobs/RenouvelerLeLienDUneCopie.php`
- `app/Domain/Demonstration/Listeners/AjouterLeCompteAuBandeau.php`
- `app/Domain/Demonstration/Listeners/MasquerLeLienDansLeJournal.php`
- `app/Domain/Demonstration/Mail/LienDeLaDemonstrationMail.php`
- `app/Domain/Demonstration/MarqueDeLaBase.php`
- `app/Domain/Demonstration/Messages/MessagesSignes.php`
- `app/Domain/Demonstration/Messages/ReceptionDesMessages.php`
- `app/Domain/Demonstration/Messages/ReponseDuSiteDeDemonstration.php`
- `app/Domain/Demonstration/Messages/TraitementDesMessages.php`
- `app/Domain/Demonstration/Models/CompteDuBandeau.php`
- `app/Domain/Demonstration/Models/CourrielDeLaDemonstration.php`
- `app/Domain/Demonstration/Models/Demonstration.php`
- `app/Domain/Demonstration/Models/MessageVersLaDemonstration.php`
- `app/Domain/Demonstration/Registre/Models/Archive.php`
- `app/Domain/Demonstration/Registre/Models/Copie.php`
- `app/Domain/Demonstration/Registre/Models/Lien.php`
- `app/Domain/Demonstration/Registre/Models/Modele.php`
- `app/Domain/Demonstration/Registre/Models/Temoin.php`
- `app/Domain/Demonstration/Services/BoiteDEnvoi.php`
- `app/Domain/Demonstration/Services/CarteDeLaDemonstration.php`
- `app/Domain/Demonstration/Services/ConditionsDeLaDemonstration.php`
- `app/Domain/Demonstration/Services/EtatsDeLaDemonstration.php`
- `app/Domain/Demonstration/SiteDePiliqi.php`
- `app/Domain/Demonstration/Taches/PlaceDesCopies.php`
- `app/Domain/Demonstration/Taches/TachesDesCopies.php`
- `app/Domain/Demonstration/Taches/TachesDesSites.php`
- `app/Domain/Demonstration/Taches/TravauxDesCopies.php`
- `app/Domain/Demonstration/VersionServie.php`
- `app/Domain/Demonstration/Visites/BandeauDeLaDemonstration.php`
- `app/Domain/Demonstration/Visites/OuvertureDUneCopie.php`
- `app/Domain/Demonstration/Visites/RoleAuBandeau.php`
- `app/Domain/Demonstration/Visites/SessionsSansTrace.php`
- `app/Domain/Demonstration/Visites/SocieteDeLaCopie.php`
- `app/Domain/Demonstration/Visites/TemoinsDesVisites.php`
- `app/Domain/Demonstration/Visites/Visite.php`
- `app/Filament/MaDemonstration.php`
- `app/Http/Controllers/Demonstration/ChoisirQuiVousEtesController.php`
- `app/Http/Controllers/Demonstration/CourrielsDeLaDemonstrationController.php`
- `app/Http/Controllers/Demonstration/EntrerDansLaDemonstrationController.php`
- `app/Http/Controllers/Demonstration/EtatDuSiteController.php`
- `app/Http/Controllers/Demonstration/MessagesDuSiteReelController.php`
- `app/Http/Controllers/Demonstration/Redirection.php`
- `app/Http/Controllers/OuvrirMaDemonstrationController.php`
- `app/Http/Middleware/OuvrirLaCopie.php`
- `app/Http/Responses/ReponseDansUneCopieEnLectureSeule.php`
- `app/Providers/SiteDeDemonstrationServiceProvider.php`
- `config/demonstration.php`
- `public/css/app/bandeau-de-la-demonstration.css`
- `public/css/app/demonstration.css`
- `public/css/app/pied-du-site.css`
- `public/js/demonstration/entrer-dans-la-demonstration.js`
- `public/js/demonstration/envoyer-le-billet.js`
- `resources/caisse-securisee/cles-demonstration/.gitkeep`
- `resources/views/demonstration/attente.blade.php`
- `resources/views/demonstration/bandeau.blade.php`
- `resources/views/demonstration/billet.blade.php`
- `resources/views/demonstration/choisir.blade.php`
- `resources/views/demonstration/courriel.blade.php`
- `resources/views/demonstration/courriels.blade.php`
- `resources/views/demonstration/entrer.blade.php`
- `resources/views/demonstration/invitation-du-cabinet.blade.php`
- `resources/views/demonstration/quittee.blade.php`
- `resources/views/filament/ma-demonstration.blade.php`
- `resources/views/mail/lien-de-la-demonstration.blade.php`
- `resources/views/pied-de-page-du-site.blade.php`
- `routes/demonstration.php`

### L01 · table de l'ancien site de démonstration (`demonstration.md` ; `cahier/2`, partie 18 « Tables supprimées ») (13)

- `database/migrations-demonstration/2026_11_16_300001_create_comptes_du_bandeau_table.php`
- `database/migrations-demonstration/2026_11_16_300002_create_courriels_de_la_demonstration_table.php`
- `database/migrations-registre/2026_11_16_200001_create_modeles_table.php`
- `database/migrations-registre/2026_11_16_200002_create_copies_table.php`
- `database/migrations-registre/2026_11_16_200003_create_liens_table.php`
- `database/migrations-registre/2026_11_16_200004_create_temoins_table.php`
- `database/migrations-registre/2026_11_16_200005_create_messages_recus_table.php`
- `database/migrations-registre/2026_11_16_200006_create_archives_table.php`
- `database/migrations-registre/2026_11_16_200007_create_files_et_cache_du_registre_tables.php`
- `database/migrations-registre/2026_11_16_200008_accorder_les_droits_du_registre.php`
- `database/migrations/0000_00_00_000001_create_site_de_la_base_table.php`
- `database/migrations/2026_11_16_100001_create_demonstrations_table.php`
- `database/migrations/2026_11_16_100002_create_messages_vers_la_demonstration_table.php`

### L01 · test de l'ancien site de démonstration (`demonstration.md` : la maquette le remplace ; le premier lot supprime « son code, ses commandes et ses tâches, son réglage PILIQI_SITE, ses tables, ses tests ») (52)

- `tests/Browser/Demonstration/BalayageDesCopiesTest.php`
- `tests/Browser/Demonstration/ContrasteDesPagesDeLaCopieTest.php`
- `tests/Browser/Demonstration/DansLaCopieTest.php`
- `tests/Browser/Parcours/MaDemonstrationTest.php`
- `tests/Browser/TestCaseDuNavigateurDeLaDemonstration.php`
- `tests/DemonstrationTestCase.php`
- `tests/Feature/Demonstration/AdresseConfirmeeTest.php`
- `tests/Feature/Demonstration/ArchiveAvantSuppressionTest.php`
- `tests/Feature/Demonstration/BandeauEtCourrielsHorsDuSiteReelTest.php`
- `tests/Feature/Demonstration/BandeauVousEtesTest.php`
- `tests/Feature/Demonstration/BasesModelesTest.php`
- `tests/Feature/Demonstration/BasesSepareesDuSiteReelTest.php`
- `tests/Feature/Demonstration/BasesSepareesTest.php`
- `tests/Feature/Demonstration/BilletEtPolitiqueDeContenuTest.php`
- `tests/Feature/Demonstration/CachesEtVerrousParCopieTest.php`
- `tests/Feature/Demonstration/CartesOuvertesDansLaDemonstrationTest.php`
- `tests/Feature/Demonstration/ClesDeLaDemonstrationTest.php`
- `tests/Feature/Demonstration/ConstructionDesModelesTest.php`
- `tests/Feature/Demonstration/CopieDesFichiersDuModeleTest.php`
- `tests/Feature/Demonstration/CopieParModeleTest.php`
- `tests/Feature/Demonstration/CopiesConcurrenceTest.php`
- `tests/Feature/Demonstration/CopiesDUnMemeModeleTest.php`
- `tests/Feature/Demonstration/CourrielsQuiSeraientPartisTest.php`
- `tests/Feature/Demonstration/DemandesDeLaSocieteTest.php`
- `tests/Feature/Demonstration/DemonstrationDuSiteReel.php`
- `tests/Feature/Demonstration/EntreeParLeLienTest.php`
- `tests/Feature/Demonstration/EnvoiDuLienTest.php`
- `tests/Feature/Demonstration/EtatPublieTest.php`
- `tests/Feature/Demonstration/FilesDesCopiesTest.php`
- `tests/Feature/Demonstration/JournalDAuditDeLaDemonstrationTest.php`
- `tests/Feature/Demonstration/LectureDeLEtatTest.php`
- `tests/Feature/Demonstration/LienDeLaDemonstrationTest.php`
- `tests/Feature/Demonstration/MarquageDesFichiersDeLaCopieTest.php`
- `tests/Feature/Demonstration/MessagesSignesTest.php`
- `tests/Feature/Demonstration/MisesAJourDesCopiesTest.php`
- `tests/Feature/Demonstration/PlaceDesCopiesTest.php`
- `tests/Feature/Demonstration/PortesFermeesTest.php`
- `tests/Feature/Demonstration/QuiDemandeTest.php`
- `tests/Feature/Demonstration/RenouvellementTest.php`
- `tests/Feature/Demonstration/RenvoiDesDemandesTest.php`
- `tests/Feature/Demonstration/RepertoireSireneDeLaDemonstrationTest.php`
- `tests/Feature/Demonstration/RolesPostgresDeLaDemonstrationTest.php`
- `tests/Feature/Demonstration/SemisSurLeSiteDeDemonstrationTest.php`
- `tests/Feature/Demonstration/TachesDesSitesDeLaDemonstrationTest.php`
- `tests/Feature/Demonstration/TachesDesSitesTest.php`
- `tests/Feature/Demonstration/TrenteJoursTest.php`
- `tests/Feature/Demonstration/UnSeulTypeTest.php`
- `tests/Feature/Demonstration/UneSeuleCopieConcurrenceTest.php`
- `tests/Feature/Demonstration/UneSeuleCopieTest.php`
- `tests/Feature/Demonstration/VerificateurDuSiteReelTest.php`
- `tests/Fixtures/GereSesPropresBases.php`
- `tests/Unit/IdentifiantSqlTest.php`

### L29 · règle `cabinets.md` : ni le cabinet ni l'expert-comptable déclaré ne voient les graphiques ni les chiffres clés de leur client (2)

- `app/Filament/Cabinet/Resources/ClientDuCabinetResource/Pages/GraphiquesDuClient.php`
- `resources/views/filament/cabinet/resources/graphiques-du-client.blade.php`

### L50 · règle `cabinets.md`, « Le cabinet hors des établissements de son client » : l'expert-comptable déclaré n'ouvre plus un établissement ; L50 le mène à l'espace de la société (4)

- `app/Filament/App/Pages/AucunMagasin.php`
- `app/Filament/App/Pages/TableauDeBordDeLaSociete.php`
- `resources/views/filament/app/pages/aucun-magasin.blade.php`
- `resources/views/filament/app/pages/tableau-de-bord-de-la-societe.blade.php`

## 3. Ce qui a été écrit

- `maquette-et-cahier/cahier/8-reprise-du-code-existant/` : `0-index.md` (méthode, sorts, totaux par partie et par lot, liste des parties) et 15 parties, une ligne par fichier : sort, lot, ce qui change. Une migration cite sa table dans `cahier/2-base-de-donnees/<table>.md`, sous son nom nouveau. Chaque fichier de `tests/` renvoie à son fichier de `cahier/7-tests-de-piliqi/tests-existants/` (chemin miroir), sans décrire ses méthodes.
- Les lots dans `cahier/8` suivent la CI de chaque lot. Tout renommage « magasin » → « établissement », le contexte actif (`TenantContext` → `ContexteActif`), le retrait de l'ancien site de démonstration et la perte de chaque renvoi à un fichier retiré se font dans L01. Une ligne touchée par plusieurs lots dit ce que fait chacun (« L01 : … · L21 : … »). Hors de L01, seul `cabinets.md` retire du code : `GraphiquesDuClient` et sa vue en L29 ; `TableauDeBordDeLaSociete` perd ses graphiques et ses chiffres clés en L29, puis se retire avec sa vue en L50 ; `AucunMagasin` et sa vue se retirent en L50, le lot qui mène l'expert-comptable déclaré à l'espace de la société ; pour la même raison, `ChargesDeLaSociete` est remplacé en L50 (et non plus en L34) par 080 « Charges » de l'espace de la société, après avoir suivi `PageDesCharges` en L34. Un test qui renvoie à l'un d'eux reporte ses assertions sur 075 de l'espace de la société (déjà là depuis L36) ou les change en refus, dans le même lot : aucune ne se perd.
- C17 dans `maquette/outils/verifier.py` : `liste_de_reference()` (git ls-files à la racine, hors `maquette-et-cahier/`, `.claude/`, `notes/`, `CLAUDE.md`), `controler_la_reprise()` (contrôle pur) et `c17_reprise_du_code_existant()`, appelé par `verifier()` après C16. Chaque message nomme le fichier, et la partie et la ligne pour un doublon ou un fichier inconnu. Git absent ou dossier hors d'un dépôt : `RuntimeError`, rendue en échec. `chemins()` gagne `depot` (racine résolue).
- Test de C17 dans `maquette/tests/base/verifier.test.js`, sur un petit dépôt fictif : la copie complète passe ; un oubli, un oubli cité seulement par `0-index.md`, un doublon, un fichier inconnu, un fichier disparu, `cahier/8` absent et la lecture hors d'un dépôt git échouent avec leur message exact ; le vrai dépôt passe.
- « C0 à C16 » / « C1 à C16 » → « C0 à C17 » : `build.py`, `run-all.sh` (commentaire et nom de l'étape), `PLAN-BASE-DANS-LE-NAVIGATEUR.md` (1.17 et fin du module 1) ; docstrings de `verifier.py`. Ligne C17 ajoutée au tableau des contrôles de `PLAN-BASE` (1.16).
- `cahier/5` : voir partie 4.
- Autres documents : `README.md` (méthode et arborescence : `cahier/7` et `cahier/8`), `cahier/3` (« De A à Z » part du fichier existant pour une table qui existe), `ETUDE-EQUIPE-CABINET.md` (seule phrase « projet vide » trouvée hors de `cahier/5`). `cahier/4`, `REPRODUIRE.md` : rien ne supposait un projet vide.
- Fusion avec l'agent qui écrit C18 : nous touchons tous deux la boucle et les docstrings de `verifier()`, l'en-tête de `verifier.test.js`, `build.py`, `run-all.sh` et les lignes « C0 à C1x » de `PLAN-BASE`. Le second à fusionner écrit « C0 à C18 » partout et garde C17 et C18 dans la boucle.
- Non touchés : `cahier/2`, `cahier/6`, `cahier/7`, `releves/`, `CONTRADICTIONS.md`, le reste du code de la maquette, `CLAUDE.md`, `.claude/rules/`.

## 4. Ce qui change dans cahier/5

- En-tête : PILIQI se construit à partir de son code existant (décision du 08/12/2026) ; le plan s'appuie aussi sur `cahier/8`.
- 1.2 « Partir de zéro » devient « Partir du code existant » : garder, adapter, ajouter ; seul l'ancien site de démonstration se retire ; `cahier/8` et C17 ; « Ce que le lot écrit » est l'état atteint ; chaque test existant se reprend avec toutes ses assertions (`cahier/7/tests-existants/`) ; la règle l'emporte sur le code ; L01 fait la reprise préalable ; le code d'un lot plus loin reste en place, renommé, ses tests verts.
- 1.3 « Semis » : réécrit d'après le point 6 du protocole (aucun lot ne crée ni ne met à jour le semis ; « Semis complet » à la main ; code tel quel ; `app:verifier-isolation` existe et reste). La tension avec la reprise est une « Entrée » de L01, non tranchée.
- 1.4 : chaque étape part du fichier existant ; l'étape 1 lit les lignes du lot dans `cahier/8` et les fichiers de `cahier/7/tests-existants/` ; l'étape 12 adapte d'abord les tests existants.
- 2.1 « Le projet vide » devient « Le dépôt existant » : le dépôt garde son code ; L01 retire l'ancien site de démonstration, comme `demonstration.md` le demande, dans un commit à part.
- 2.4 : l'arborescence est celle du code existant (`Services/ContexteActif.php`, `Isolation/ReglesDIsolation.php`, `Enums/Territoire.php` dans `Tenancy`, `app/Integrations/`, `resources/css/`) ; domaines existants gardés, domaines à ajouter.
- 2.9 : « Semis complet » reste, à la main ; « Bases modèles de la démonstration » se retire en L01. 2.10 : `qualite.php` existe.
- 3.2 : partie 17, les tables techniques existent ; partie 18, L01 retire les migrations existantes des tables supprimées.
- L01 devient « Reprise du code existant et outillage » : Entrée (semis) ; trois commits (« Retrait de l'ancien site de démonstration », « Renommage magasin → établissement », « Outillage du socle ») ; ce qui manque (`CasDeReference`, `pint.json`) ; tests nouveaux (tests existants verts renommés, plus rien de l'ancien site, plus le mot « magasin » hors semis) ; vérification de l'isolation renommée.
- L13, « Calculs » (décision du coordinateur) : la phrase « par une colonne normalisée indexée, jamais par une fonction appliquée à chaque ligne » était fausse ; elle devient : la colonne et le terme passent par la fonction SQL existante `sans_casse_ni_accents` (migration `2026_10_02_100001`, `RechercheSansAccents` et son test, gardés en L06). `cahier/8` renvoie pour les deux migrations sans table à `cahier/2-base-de-donnees/0-reglages-et-fonctions-de-la-base.md` (sur la branche distante, commit `872b672d`, absent de ma copie).
- Chaque lot (L01 à L88, CT1 à CT5) a sa partie « Code existant », tirée de `cahier/8` par script : ce qu'il garde, reçoit de L01, adapte (par nature : règles nouvelles, écrans refaits, tables changées, centimes, fabriques, renvois, renommages), remplace, retire ; ses tests existants (renvoi à `cahier/7/tests-existants/`, sans détail) ; ce qu'il ajoute (tables nouvelles de 3.2, écrans de 4.3 qu'aucune ligne de `cahier/8` ne cite, le reste du lot). Un lot sans code existant le dit. Une campagne relance les tests existants.
- Partie 4 : l'introduction cite 4.6 ; 4.4, chaque règle compte aussi les lots où `cahier/8` l'applique (`cabinets.md` gagne L04, L11 et L29 ; `demonstration.md` gagne L08) ; 4.5, une puce « Code existant » ; 4.6 nouvelle : totaux et tableau par lot.
- Ordre des lots : inchangé. La reprise préalable tient dans L01, déjà premier. Les autres changements suivent le lot de leur domaine, et un retrait hors de L01 (L29, L50) emporte ses renvois dans le même lot. Seuls changements de lot dans `cahier/8` pour garder la CI verte : `GraphiquesDuClient` et sa vue sont retirés en L29 (avec `PerimetreDesGraphiques`) ; `TableauDeBordDeLaSociete` et `AucunMagasin` se retirent en L50, et `ChargesDeLaSociete` s'y remplace, pas plus tôt, car `AFaireDesChargesTest` (L34), `EcransDuCreditDeTvaTest` (L35), `PanneauCabinetTest` et `AccesDeLExpertComptableTest` les testent jusque-là, et 075 qui reçoit leurs assertions n'existe qu'à partir de L36 ; les tests de navigateur et la matrice qui désignent ces pages par leur libellé (« Tableau de bord de la société », « Charges de la société ») suivent de même ; enfin `ChargesDuClient`, `FicheDuClient` et sa vue sont remplacés en L48 avec `ClientDuCabinetResource`, puis refaits en L49 et L53.

## 5. Contradictions, non tranchées

1. **Semis et reprise (bloque L01).** Le point 6 du protocole garde le code du semis « tel quel ». Or L01 renomme « magasin » et retire l'ancien site de démonstration, et le semis nomme ces classes : `DatabaseSeeder` (`SiteDePiliqi`, `ConstructionDUnModele`), `Semis/ComptesDuBandeauDuModele`, `Semis/DemonstrationsDesSocietes`, `Semis/HorlogeDuSemis`, `Semis/MotsDePasseDuSemis`, `Semis/SemisComplet`, et `tests/Feature/SemisCompletTest.php` (aussi `voitLesGraphiquesDuClient`, retiré en L29). Larastan analyse `database/` (`phpstan.neon`) : L01 ne peut pas passer Larastan sans toucher au semis. Écrit en « Entrée » de L01.
2. **`CLAUDE.md` contredit la décision du 08/12/2026.** Il dit : « Le plan de construction (`cahier/5-plan-de-construction.md`) construit PILIQI de A à Z comme s'il n'existait pas : le code repart d'un projet vide, l'ancien code ne reste que dans l'historique de git. » Je n'y ai pas touché (consigne). Phrase proposée en partie 6.
3. **Territoires.** `territoires-et-ventes-hors-de-france.md` (décision du 08/12/2026) fait entrer Guyane, Mayotte, Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon. `cahier/5` L02 ne liste que cinq territoires (sans Guyane ni Mayotte, que le code a déjà), et L11 porte encore « refus des collectivités d'outre-mer ». `cahier/8` suit la règle (`Territoire` adapté en L02). Je n'ai pas réécrit L02 ni L11 (hors de la consigne).
4. **C17 et les lots à venir.** C17 lit `git ls-files` au moment de la construction. Dès que L01 renomme ou retire des fichiers dans le même arbre, C17 échoue (fichier cité disparu, fichier nouveau absent). Proposition : figer la liste au commit de la décision (`fe9cbd9e`) dans un fichier de `cahier/8`, ou faire tenir `cahier/8` à jour par chaque lot, ou arrêter C17 au début de L01.
5. **Équipe du cabinet.** `ETUDE-EQUIPE-CABINET.md` (pas encore acceptée) veut qu'aucune classe ne porte plus « collaborateur ». `cahier/8` garde `CollaborateurResource`, `CreerCollaborateurAction` et leurs pages (écran 210 « Collaborateurs »), adaptés au rôle `membre_cabinet`. Si l'étude est acceptée, leurs lignes changent de nom.
6. **`cahier/3` garde le semis.** « Le socle » (`migrate:fresh --seed` remplit toutes les tables) et « De A à Z », étapes 11 et 12, contredisent le point 6 du protocole. Ce n'est pas une phrase de projet vide : je n'y ai pas touché.
7. **Tests adaptés à une règle nouvelle.** L'éditeur veut chaque test repris avec ses assertions. Quelques tests vérifient un comportement que les règles ont changé : un accès maintenant interdit (`AccesDeLExpertComptableTest`, `MagasinsOuvertsAuCabinetTest`, `QuiVoitLesGraphiquesTest`, `TableauDeBordDuCabinetTest`, `ExpertComptableDeclareTest` du navigateur), ou une vente du propriétaire maintenant permise là où il coche « Je vends moi-même ici » (`ProprietaireSansVenteTest`). D'autres reportent en L50 leurs assertions sur 075 ou 080 de l'espace de la société, ou les changent en refus : `AFaireDesChargesTest`, `EcransDuCreditDeTvaTest`, `PagesDesChargesTest`, `DroitsSurLesChargesTest`, `GestesSurLesChargesTest`, `PanneauCabinetTest`, et les tests de navigateur `ChargesTest`, `CreditDeTvaTest`, `GraphiquesDuTableauDeBordTest`, `EcartDesPrixDAchatTest`. `cahier/8` les adapte à la règle nouvelle : c'est « ce qui diffère s'adapte », jamais un affaiblissement. À confirmer par le fichier de chacun dans `cahier/7/tests-existants/`.
8. **Plan 1.16 sans ligne C16.** Le tableau des contrôles de `PLAN-BASE` s'arrête à C15 ; j'ai ajouté C17, pas C16.
9. **Mentions laissées.** `en-cours/MODULE-1.md` dit « C0 à C15 » (historique du module 1). `cahier/7` (« Le contrôle C16 ») et `releves/` : non touchés, pour l'autre agent.

## 6. Phrases de règles proposées

- `CLAUDE.md`, « Le nouveau PILIQI », à la place de la phrase sur le projet vide : « Le plan de construction (`cahier/5-plan-de-construction.md`) construit PILIQI de A à Z à partir de son code existant (décision du 08/12/2026) : ce qui suit la maquette se garde, avec ses tests ; ce qui diffère s'adapte ; ce qui manque s'ajoute ; seul l'ancien site de démonstration se retire. `cahier/8-reprise-du-code-existant/` dit ce que devient chaque fichier et dans quel lot ; le contrôle C17 vérifie que chaque fichier y figure une fois. »
- `CLAUDE.md`, même partie : « Chaque test existant se reprend avec toutes ses assertions ; un test d'une règle qui a changé s'adapte à la règle nouvelle, jamais en s'affaiblissant (`cahier/7-tests-de-piliqi/tests-existants/`). »
- `CLAUDE.md`, même partie : « Le premier lot du code fait la reprise préalable : retrait de l'ancien site de démonstration, renommage « magasin » → « établissement » de tout le dépôt, contexte actif sous son nom (`ContexteActif`) ; chaque autre changement se fait dans le lot qui le demande, et la CI de chaque lot reste verte. »
- Semis, à trancher par l'éditeur (deux formes possibles, sans choix de ma part) : « Le semis suit les renommages et les retraits de la reprise du code existant, sans rien créer ni mettre à jour d'autre » ; ou « Le semis se retire de l'analyse de Larastan tant qu'il est arrêté ».
- `outillage.md`, « Tests » : « Un test qui lit le dépôt vérifie qu'aucun fichier n'écrit plus l'ancien mot « magasin » (hors ce que l'éditeur exclut) et qu'il ne reste rien de l'ancien site de démonstration. »

## 7. Vérifications

Toutes lancées sur l'arbre final (après la dernière modification de `cahier/5`, `cahier/8` et des scripts).

- `python3 -B maquette/demo/build.py` (depuis `maquette-et-cahier/`) : réussi, C0 à C17 passent ; `piliqi-demo.html`, 3 261 492 octets.
- `python3 -B maquette/demo/build.py --publique` : réussi ; `piliqi-demo-publique.html`, 3 261 491 octets.
- `node --test 'tests/base/*.test.js'` (depuis `maquette/`) : 2786 tests, 2786 réussis, 0 échec (le test de C17 compris).
- `bash maquette/run-all.sh` : « TOUT EST VERT : reconstruction, base et 36 tests en navigateur », code 0 (publique 56 OK, contraste 48 OK). Une première course, lancée avant les dernières retouches de texte, était aussi verte ; la seconde couvre l'état final.
- Les renvois de `cahier/8` et de `cahier/5` à `cahier/2-base-de-donnees/0-reglages-et-fonctions-de-la-base.md` visent un fichier absent de ma copie (commit distant `872b672d`) : aucun contrôle ne l'a refusé.

