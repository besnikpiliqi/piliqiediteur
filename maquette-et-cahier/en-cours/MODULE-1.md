# En cours : module 1 de la base dans le navigateur (socle)

Plan : `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, sections 1.3 et 2.0, et « Module 1 · Socle ». Une session qui reprend lit ce fichier, puis la ligne « Où j'en suis », puis la section du plan de l'étape en cours.

**Où j'en suis** : 1a, 1b et 1c faites et commitées. 1c : `maquette/demo/base/empreinte.js`, `numeros.js`, `referentiels.js`, `session.js`, `lire.js`, `lectures-permises.js` (LP-01, LP-16), `autorisations.js`, `messages.js`, `gestes.js`, `gestes/m01.js`, `serveur.js`, `persistance.js`, `onglets.js` et `demo/messages-fr.json` ; `tests/base/charger.js` charge toute la page, `plateau.js` (monde complété, sessions des types de compte), `faux-navigateur.js` (faux IndexedDB, BroadcastChannel, document), `attendus/` (matrice des gestes, isolation) et dix fichiers de tests de 1c (gestes, isolation, jetons, lectures permises, session, serveur, persistance et deux onglets, empreinte, référentiels, catalogue) : 1917 tests verts par `node --test 'tests/base/*.test.js'` (739 de 1b, 1178 de 1c). `cahier/2` inchangé en 1c. Page de la maquette identique à celle de la tête (`cmp`) ; `run-all.sh` : journal identique (hors les lignes de `time`). Prochaine étape : 1d.

**1d sans les écrans : faite, non commitée** (08/12/2026) : voir la section 1d ci-dessous ; 2006 tests Node verts (`node --test 'tests/base/*.test.js'`), `run-all.sh` réécrit. Reste pour 1d : le rebranchement des écrans du module (1.18) et ses tests en navigateur.

**Corrections des revues : faites, non commitées** (08/12/2026) : voir la section « Corrections des revues » ; 2389 tests Node verts.

## Étapes

### 1a · Nettoyage de `cahier/2`, générateur, schéma

- [x] `maquette/outils/generer_schema.py` écrit, lancé sur `cahier/2` tel quel pour relever tout ce qui l'arrête.
- [x] Nettoyage de `cahier/2` pour les 19 tables du module (liste « Nettoyage » du module 1, étape 2 de 2.0) et en-tête du fichier (`0-index.md`), RG-BD-06, RG-BD-07, écarts, index, « Tables connues » (`0-controle-verifier-isolation.md`) et « Contrôle de la nuit » de chaque fichier de table.
- [x] Lignes de `cahier/2` hors des 19 tables qui arrêtaient le générateur, corrigées.
- [x] `maquette/demo/base/schema.js` généré.
- [x] Contrôle C1 branché dans `maquette/demo/build.py`, sans rien changer d'autre à la page (page reconstruite identique, octet pour octet, à la page d'avant).
- [x] C1 vérifié en échec : un caractère changé dans `cahier/2` arrête la construction avec le message du plan.
- [x] `python3 maquette/demo/build.py` passe ; `bash maquette/run-all.sh` donne les mêmes comptes qu'avant.

### 1b · Moteur

- [x] `base/sql.js` (`SqlPredicat.compiler`), `base/moteur.js`, `base/declencheurs.js` et `base/declencheurs/p01.js` (onze déclencheurs nommés : les dix du plan et `etablissements_activites_gardees_par_les_autorisations`, ajouté en 1a pour qu'une activité décochée ne laisse aucune autorisation sans objet), `p02.js` (option de `journal_audit_effacement_apres_expiration_delete`, phrase ajoutée à `cahier/2`), `p03.js` à `p16.js` vides.
- [x] `generer_schema.py` appelle Node pour compiler chaque prédicat (contraintes et unicités partielles) par `SqlPredicat.compiler`, à la place de la liste blanche de mots de 1a, dans la génération et dans C1.
- [x] Fichiers de cas `tests/base/cas/<table>.js` des 19 tables (132 règles, 243 cas refusés, 237 permis) et tests Node de 1.17 du moteur : `sql.test.js`, `moteur.test.js`, `declencheurs.test.js`, `regles.test.js` (739 tests, tous verts, par `node --test 'tests/base/*.test.js'` : Node 22 refuse la forme `node --test tests/base/`). Les autres tests de 1.17 (isolation, gestes, jetons, lectures permises, données fictives, persistance hors du rejeu déjà couvert par `moteur.test.js`) et la réécriture de `run-all.sh` vont avec 1c et 1d.

### 1c · Session et serveur

- [x] `base/session.js`, `base/lire.js`, `base/autorisations.js`, `base/serveur.js`, `base/persistance.js`, `base/onglets.js` (avec `empreinte.js`, `numeros.js`, `referentiels.js`, `messages.js`, `gestes.js`, `gestes/m01.js` et `demo/messages-fr.json`).
- [x] Lectures permises LP-01 et LP-16, et leurs tests.
- [x] Tests Node de 1.17 de 1c : isolation de chaque lecture et de chaque écriture (même réponse qu'une donnée absente), gestes et autorisations (permis et refusés, avec la bonne phrase), jetons, lectures permises, session, serveur, persistance (rechargement, remises à zéro, quota, deux onglets), empreinte, référentiels, catalogue ; aucun ne dépend du hasard ni de l'heure réelle. Restent pour 1d : `donnees-fictives.test.js` (avec `fictif/m01.js`) et la réécriture de `run-all.sh`.

### 1d · Vérifications et écrans

- [x] 1d sans les écrans (08/12/2026) : `outils/verifier.py` (C0 à C15, appelé par `build.py`, qui n'écrit la page qu'une fois les vérifications passées) et `outils/introspection.js` ; `build.py` à six scripts (SEED, PUBLIQUE, base, `fictif/`, `demonstration.js`, `app-*.js`) et son option `--publique` (retire les menus « Proposé · cahier des charges » et les encadrés « Écran proposé ») ; `demo/demonstration.js` (démarrage : `Session.brancherStockage`, `Persistance.ouvrir`, `Onglets.brancher`, bandeau, `__piliqi` en mode test seulement) ; `base/horloge.js`, `base/gestes/transitions.js` (38 gestes `transition.<clé>`, chacun avec le module qui le remplace), `base/tables-en-service.json`, `fichiers-de-la-page.json` ; `fictif/m01.js` et `numeros-fictifs.json` (9 sociétés, 15 établissements, 26 comptes, journal d'audit chaîné par HMAC de clé `piliqi-demonstration`) ; `tests/base/donnees-fictives.test.js`, `tests/marques.js`, `tests/publique.js` ; `run-all.sh` réécrit (reconstruction et vérifications, `node --test 'tests/base/*.test.js'`, tests en navigateur, code de sortie).
- [x] Marquage des 563 fonctions des registres `A`, `F`, `I` et `CH` (`app-ui.js` : `affichage`, `ecrit`, `marqueDe`, `reprendreLaMarque`) : 262 `affichage`, 301 `ecrit`, toutes par `transition.<clé>` tant que leur écran n'est pas rebranché (le vrai geste et sa préparation des données remplacent la transition quand le module de la clé rebranche l'écran, plan 1.18). Le classement vient d'une analyse statique de ce que chaque gestionnaire écrit dans `S` et dans les objets de données ; les `affichage` ont été contrôlés en navigateur (aucun ne change de donnée dans les 25 parcours de tests) ; un `ecrit` peut encore n'être qu'un affichage, à corriger au rebranchement.
- [x] Corrections de la maquette : SIREN valides des sociétés de la maquette, dont Maison Ferrand (`007 788 995`), les SIRET recalculés partout (`demo/`, `seed.json`) ; thème sombre du système (tableau, badges) ; classes `bell`, `fi-desc`, `aut-diff` définies ; contraste de 4,5 : 1 au moins pour le « P » du logo et l'initiale de l'avatar (teinte 700), l'entrée active du menu en clair et le chiffre de la pastille de la cloche en sombre (mesuré avec Playwright, voir le compte rendu).
- [x] Suspension et retrait d'un compte : ils ferment aussitôt toutes ses sessions, qui ne reviennent pas à la réactivation ou à la réintégration (règle de `comptes-et-equipe.md`, décision de Claude du 08/12/2026, prise après la question de 1c). Un seul mécanisme pour la suspension, le retrait et l'accès redonné : `users.numero_des_sessions` (`integer`, non nulle, défaut 0, ajoutée à `cahier/2`, schéma régénéré), que `compte.suspendre`, `compte.retirer` et `compte.redonner_acces` augmentent de un dans la même écriture que le statut ou l'accès (avec `remember_token` effacé) ; chaque session le porte depuis sa connexion (`base/session.js`, à la place de `acces_redonne_le`) et ne tient que tant qu'il est le même ; `compte.reactiver` et `compte.reintegrer` ne le changent pas. En base, le déclencheur nommé `users_sessions_fermees_sans_retour` (`cahier/2`, `p01.js`, cas dans `tests/base/cas/users.js`) refuse toute baisse du numéro, et toute suspension, tout retrait ou tout accès redonné qui ne l'augmente pas : douze déclencheurs nommés au module 1. Un administrateur autorisé à nommer et retirer les responsables réintègre aussi un responsable d'un établissement de sa portée, sauf celui que le propriétaire a retiré (`comptes-et-equipe.md`, règle tranchée le 08/12/2026). Tests : `tests/base/fermeture-des-sessions.test.js` (42 : deux onglets, autres comptes, auteurs permis et refusés, fermetures répétées à la même heure), cas ajoutés à `session.test.js`, `gestes.test.js` et `cas/users.js`.
- [ ] Rebranchement des écrans du module (1.18) et tests en navigateur : écrits le 08/12/2026 (commit `2e142cb4`) ; la revue du rebranchement (rapport du coordinateur) y a trouvé deux failles (F1, F2), des gestes montrés selon le rôle (I1), des écrans sans image acceptée (I2) et des tests qui ne pouvaient pas échouer (I3). Première correction faite, non commitée (08/12/2026) :
  - fait : le harnais (I3.1 à I3.5 et I3.12 : `run-all.sh` réécrit selon le plan 1.17, chaque test en navigateur compté et sorti en échec au moindre écart, `qui-regarde.js` réparé) ; F1 (panneau et barre latérale d'un établissement hors de la portée, clé d'une personne par uuid, `tests/isolation-des-panneaux.js`) ; F2 (`etablissement.creer` lit le répertoire Sirene simulé, `base/services-simules.js`) ; I1 (gestes proposés par les gardes des gestes, `Autorisations.gestesSur`, `gestesSurLEtablissement`, `gestesDeLaSociete`, `casesModifiables`, `tests/base/gestes-des-ecrans.test.js`, `tests/gestes-montres.js`) ; l'identifiant de connexion montré à qui le lit, sur la carte et la fiche d'un compte, et cherché par « Nom ou identifiant », avec le geste `compte.afficher_identifiant` d'un administrateur (journal d'audit sans la valeur, propriétaire prévenu quand le mot de passe est encore l'identifiant) ; M2, première partie (une erreur technique d'un geste s'affiche par `refus.base.structure`, le détail à la console) ;
  - Deuxième correction faite, non commitée (09/12/2026) : I2 (« Comptes », la fiche d'un compte et le « Journal d'audit » redessinés dans le style fi de la maquette ; la portée et les autorisations de société d'un administrateur sur `administrateur.portee` et `autorisations.cocher`, « Changer de rôle » sur `compte.modifier`, chacun montré seulement quand le serveur l'accepte : `tests/administrateur.js`, un test par geste, présent pour le compte permis, absent pour les autres, et `gestes-des-ecrans.test.js`) ; M1 (`pageIntrouvable` et `pageNonOuverte`, `tests/pages-de-refus.js`) ; M2 (toute fiche se relit par `Lire.parUuid`, absente elle donne « Page introuvable. » ou le refus du catalogue ; `refus.base.structure` et `console.error` pour une erreur du code) ; I3.6 à I3.11 (nombres exacts de `auts.js`, étape muette de `comptes.js`, clé exacte du refus de `etablissements.js`, isolation par la barre latérale, `affichage-zero-appel.js`, `deux-onglets.js`, `persistance.js`, les gestes du module éprouvés après un rechargement) ; C5 (L. Ferrand : `societe.etablissements.gerer`) ; M3 (le journal d'audit ne déborde plus à 390 px : `tests/m1-mobile.js`, 77 écrans par personne, 5 personnes, 1280 et 390 px, clair et sombre) ; M4 (plus d'attribut `onsubmit` en ligne ; C9 de `verifier.py` refuse tout attribut `on…=` d'un gabarit) ; M5 (« Qui regarde » passe par `occuper` avec son `.catch`) ; M6 (`etab-flows.js`, `dec-visible.js` et les outils de capture n'écrivent plus dans `undefined/` ; les outils de capture sont dans `maquette/outils/captures/`) ; M7 (`role_etablissement`, neuvième champ de `Demonstration.comptes()`, au plan, 1.6) ; les fenêtres au clavier (une seule fonction pour toute fenêtre de `#modal`, `tests/fenetres-clavier.js`) ; l'adresse d'un NIC tapé lue dans la liste du répertoire, sans requête ; le NIC inconnu dit à l'écran et refusé par le serveur ; « Décocher et retirer ces autorisations » ; une seule fonction de pliage `Recherche.sansCasseNiAccents` ; les générateurs `outils/ecrans.js` et `outils/comptes.js` réécrits sur la base de la démonstration (`outils/parcours.js`), `ECRANS.md`, `COMPTES.md` et `modeles/comptes/*.md` refaits, sans image.
  - État réel des écrans du module, à ne pas lire autrement :
    - ce qui est branché sur la base (lu par la session, désigné par uuid, gestes du serveur) : Établissements (liste, fiche, activités, création en étapes, fermer, rouvrir), « Équipe de l'établissement », « Rôle et autorisations », « Comptes » et la fiche d'un compte, « Journal d'audit » et sa fiche, créer un compte, créer un administrateur ;
    - ce qui lit encore les données d'aujourd'hui, sans la base, et attend son module : `pgSocDash` (tableau de bord de la société), `pgSocId` (« Identité »), `pgPostes` (postes reconnus) et `pgLaSociete` (page « La société » d'un établissement) ; ils s'ouvrent depuis le menu de la société et leurs noms et chiffres viennent encore des données de l'ancienne maquette ;
    - les gestes sans geste serveur avant leur module : transmettre la propriété, changer de SIRET, indiquer l'établissement principal, céder un établissement (`transition.mem` et `transition.etabst`, gardés en mémoire de la page : ils ne survivent ni au rechargement ni à un autre onglet ; `cahier/6`, « Démonstration seule ») ;
    - l'identifiant de connexion (8 chiffres) ne s'affiche qu'à qui la règle le fait lire (le compte lui-même ; le propriétaire ; le responsable pour un vendeur ou un observateur de son établissement ; un administrateur seulement par « Afficher l'identifiant », qui l'inscrit au journal d'audit) : `tests/comptes.js`, « identifiant : sur chaque écran de chaque personne… », sur les neuf personnes, en n'acceptant que les huit chiffres de la règle.
  - Points arrêtés, à décider :
    - la ligne « Fermé le JJ/MM/AAAA » d'un établissement fermé : la date n'existe que dans `periodes_activite.fin`, qui ne se lit que dans l'espace de l'établissement (LP-01 ne donne que `periode_ouverte`), et la maquette n'a pas de calendrier par territoire ; l'afficher demande un champ `ferme_le` à LP-01 (`isolation-et-lectures.md`) et le calendrier du territoire, donc une décision de l'éditeur sur la lecture permise ; aucun changement de schéma n'est nécessaire ;
    - `administrateur.portee` et le passage membre ↔ administrateur n'ont pas de garde propre au registre : la maquette garde la porte au propriétaire d'une entreprise par `Autorisations.gestesDeLaSociete().includes('administrateur.creer')` ; deux gardes propres au registre (une pour la portée, une pour le changement de rôle) sont à écrire au module 2 ;
    - les écrans du module qui lisent encore les données d'aujourd'hui (ci-dessus), les écarts avec les images (l'icône de la carte du propriétaire, l'ordre des cartes, les icônes de quatre activités, l'étiquette « proposé » d'« Avec votre cabinet »), l'identifiant de la personne dans son profil (le module 1 n'a pas d'écran de profil), `Services.courriel` (plan 1.11, module 1) : `base/services-simules.js` n'a que le répertoire Sirene ;
    - le dossier `maquette-et-cahier/undefined/` (suivi, il contient `etab-flows-fin.png`) : à retirer par `git rm -r`, ce que cette correction n'a pas fait ;
    - un second contrôle de cette correction.
  - Écrans, dessinés comme les images acceptées (`images-module-1/`) et lus dans la base du compte choisi dans « Qui regarde », chaque ligne désignée par son uuid : Établissements (liste, filtres, recherche, menu « ⋯ »), création en étapes (Sirene ou « Saisir un NIC » en diffusion partielle, nom et code, activités), fiche et activités (avec la fenêtre de retrait d'activité), fermer et rouvrir, « Équipe de l'établissement » (cartes, filtres, panneau « Rôle et autorisations », créer un compte, nommer, redonner l'accès, suspendre, réactiver, retirer, réintégrer), « Comptes » et fiche d'un compte, création d'un administrateur, « Journal d'audit » et son entrée, et la fenêtre « Qui regarde » (`Demonstration.comptes()`, sans identifiant ni état du mot de passe). Une société sans dossier d'aujourd'hui (la boulangerie de L. Marchand) n'ouvre que ces écrans (tableau de bord, Comptes, Établissements, Journal d'audit). Les sociétés sans écran de société propre (J. Morel, S. Renaud, EI A. K., la boulangerie de L. Marchand, sans dossier) ouvrent Comptes, Établissements et Journal d'audit par la base (groupe « La société » de `sideSocProp`, menu et accueil dédiés pour la société sans dossier) ; le reste de leurs écrans est celui d'avant.
  - Lectures : `Lire.ici` (`etablissements`, `users`, `affectations`, `autorisations_affectations`, `referentiel_autorisations_etablissement`, `journal_audit`), `Lire.parUuid`, LP-01 (`LP.adminEtablissementsEtMembres`), `Autorisations`. Gestes : `connexion.demonstration`, `compte.creer` (jeton), `compte.modifier`, `compte.redonner_acces`, `compte.nommer_responsable`, `compte.suspendre`, `compte.reactiver`, `compte.retirer`, `compte.reintegrer`, `autorisations.cocher`, `administrateur.creer` (jeton), `etablissement.creer`, `etablissement.activites`, `etablissement.proprietaire_vend`, `etablissement.fermer`, `etablissement.rouvrir`. Chaque geste d'affichage (info-bulle, menu « ⋯ », filtre, recherche, étape de l'assistant, case, choix d'un rôle dans le panneau) laisse le compteur des appels à zéro.
  - Supprimés : `membres()` pour les écrans du module, `nouvelIdentifiant()`, `droitsEtab()` pour ses écrans, `PER`, `CROLE`, `scope()`, `isSoc`, l'ancienne grille d'autorisations (`app-auts.js` réduit à ses libellés et modèles que lit encore `MEMBRES0`) et tous les écrans et gestes d'avant (Équipe, Comptes, Établissements, Journal d'audit).
  - Données fictives : cas C5 (L. Ferrand), répertoire Sirene (Cave Ferrand …00038, Cayenne …00053), `etablissement.creer` garde l'e-mail, la date de vérification Sirene et le code d'activité du répertoire.
  - Tests : `tests/etablissements.js` (69 vérifications, dont « Saisir un NIC » et ses deux refus), `tests/comptes.js` (63), `tests/qui-regarde.js` (191), `tests/auts.js` réécrit (27), comptés dans `run-all.sh` ; `tests/base/gestes.test.js` : trois cas de plus (2462 tests de la base, tous verts) ; la suite en navigateur d'avant reste verte (`etab-flows.js` 66 puis 71 vérifications, `contraste.js` 30 mesures et 3 échecs puis 48 mesures sans échec, base 2459 dont un test en échec puis 2462) ; `run-all.sh` finit par « TOUT EST VERT ».
  - Écarts restants avec les images : l'identifiant de connexion (« # 46091825 ») n'était pas affiché (depuis la première correction, il l'est à qui le lit) ; la ligne « Fermé le … » d'un établissement fermé (la base ne garde pas de date de fermeture) ; l'ordre des cartes est celui du code ; les icônes de quatre activités ; « Avec votre cabinet » garde son étiquette « proposé » ; `compte.annuler_nomination` et `compte.garder_nomination` n'ont pas d'écran (ils vont avec le « À faire » du tableau de bord) ; `CLES_DE_S_MIGREES` et `MODULES_AUX_ECRANS_REBRANCHES` de `verifier.py` restent vides tant que des écrans d'autres modules utilisent encore `transition.<clé>`.

### Corrections des revues (08/12/2026)

Revues du socle : `revue-module-1/rapport.md` (I1 à I5, m1 à m5) et `revue-module-1/isolation.md` (F1 à F9), corrigées d'après les décisions du coordinateur, écrites dans les règles du dépôt principal (commits 41059560 et 68d61bcf). Le `.claude/rules` de cette branche est plus ancien que celui du dépôt principal : il n'est pas modifié ici, les règles du dépôt principal font foi. Faites, non commitées : 2389 tests Node verts (2006 au départ).

- [x] F1 et m2, rejeu d'un jeton (`paiements-et-avoirs.md`, « Demandes répétées ») : chaque geste à jeton déclare `cible(tx, donnees, session, outils)`, qui cherche sa cible dans la portée et contrôle l'autorisation, et `rejouer(tx, trace, donnees, session, outils)`, qui ne lit que par la politique de lecture ; le serveur appelle `cible` avant l'action et avant le rejeu, pour que le contrôle ne s'écrive qu'une fois (`base/gestes.js`, `base/serveur.js`, `base/gestes/m01.js` : `compte.creer`, `administrateur.creer`). Un rejeu par un compte qui a perdu la portée ou le droit, ou qui a été suspendu puis réactivé, reçoit exactement la réponse d'une demande neuve, sans rien écrire, un appel compté, console vide (`jetons.test.js`, `serveur.test.js`, et la sonde du rejeu de `isolation.test.js` : la réponse d'une cible absente). `rejouer` lit aussi l'identifiant et le rôle du compte créé par `outils.lire` : un vendeur que le propriétaire a nommé responsable depuis est introuvable au rejeu du responsable qui l'avait créé, qui ne lit plus son identifiant (premier mot de passe), trouvé en relançant les sondes ; un compte devenu administrateur, que l'auteur ne lit plus, l'est aussi (`jetons.test.js`). Ce choix (introuvable, alors que les contrôles de la demande neuve passent) est la règle (`paiements-et-avoirs.md`, « Demandes répétées »). Plan 1.9 (étape 6), `cahier/2` (`actions_traitees`, `actions_traitees_de_la_societe`).
- [x] F2, LP-16 : `LP.destinatairesNotifications` répond `Introuvable` pour un établissement hors de la portée, comme pour un établissement absent ; `prevenir` prévient toujours le propriétaire (`base/lectures-permises.js`). L'attente de `lectures-permises.test.js` (ancienne ligne 144) est renforcée : la règle d'isolation l'exige.
- [x] F3, code d'établissement : seuls le propriétaire et un administrateur autorisé ayant accès à tous les établissements choisissent ou changent le code ; le refus est le même, que le code voulu soit pris, libre ou invalide ; un administrateur d'une sélection garde les autres champs (`base/gestes/m01.js`, `etablissement.modifier` ; `cahier/2` ; `gestes.test.js`).
- [x] F4 et m5, C7 : un `app-*.js` ne nomme ni `moteur`, `SCHEMA.tables`, `tx.`, `__base`, ni `Demonstration.comptes`, `__piliqi`, `FICTIF`, `Persistance`, `Moteur`, `DECLENCHEURS`, `GESTES.declarer`, `sessionStorage`, `indexedDB`, `Session.brancherStockage`, `globalThis[`, `window[` ; `demonstration.js` est contrôlé sur `moteur` aussi, hors de `comptes()` et de `__piliqi.lire` (`outils/verifier.py` ; `tests/base/verifier.test.js` : un faux `app-essai.js` donne un échec par appel).
- [x] F5, désignation par uuid (`isolation-et-lectures.md`) : `affectations` et `journal_audit` reçoivent une colonne `uuid` unique ; les colonnes secrètes portent le rôle « secret », que `generer_schema.py` écrit dans `schema.js` (`secret: true`) ; `Lire`, les LP, `Autorisations`, `Session` publique, `Demonstration.comptes()` et le serveur ne rendent que des uuid, jamais `id`, une colonne `*_id` ni une colonne secrète, et les gestes reçoivent des uuid (`base/lire.js`, `serveur.js`, `gestes.js`, `gestes/m01.js`, `lectures-permises.js`, `autorisations.js`, `session.js`, `demonstration.js`). Les uuid se tirent du secret du jeu de données gardé dans `meta`, que les tests fixent (`moteur.js` tirage, `empreinte.js` `tirage` et `uuidDuTirage`, `persistance.js`, `fictif/fictif.js`, `fictif/m01.js`). Tests : `verifierLaReponse` de `gestes.test.js` parcourt chaque réponse de la matrice et les lectures de chaque type de compte ; `isolation.test.js` (projection, clés forgées), `serveur.test.js` (un résultat qui porterait un id), `donnees-fictives.test.js`. Règle de PILIQI (route par uuid, `getRouteKeyName`, `$hidden`) : plan 1.6 et 1.15, `cahier/2`.
- [x] F6, identifiant de connexion : tiré par `tx.tirer()` du secret du jeu de données, jamais calculé depuis la demande (`base/gestes.js`, `tirerIdentifiant` ; `jetons.test.js`). Plan 1.15 : PILIQI le tire par `random_int(10000000, 99999999)`, avec un générateur injecté dans les tests.
- [x] F7 : la page publique (`build.py --publique`, `PUBLIQUE` vrai) n'a ni `window.__piliqi` ni mode test de l'horloge, même avec `?test=1` (`demo/demonstration.js` ; `tests/publique.js`).
- [x] F8, noms polymorphes : une seule liste, `NomsPolymorphes` de `cahier/2`, que `generer_schema.py` écrit dans `schema.js` (`nomsPolymorphes`) et que lisent le serveur, `gestes.js`, `fictif/m01.js` et les tests (`serveur.test.js`, `donnees-fictives.test.js`, `lectures-permises.test.js` : une notification écrite par un geste nomme « utilisateur », et son destinataire la lit et la marque lue).
- [x] F9 et I5, tests manquants : monde des tests complété (administrateur de deux établissements `adminDeuxA`, second établissement du cabinet `C2`, session `MC@C2` refusée ; `plateau.js`, `attendus/isolation.json`, `attendus/gestes.json`) pour M03, M04 et M28 ; M11 (`gestes.test.js` : un responsable ne coche pour un vendeur que les cases qu'il a) ; M12 (`isolation.test.js` : cases de société d'un administrateur d'une sélection, `__base.droits.peut` et `Autorisations.peut`) ; M17 (`persistance.test.js` : trou dans le journal IndexedDB, `faux-navigateur.js` `effacerDirectement`) ; les huit gestes absents ajoutés aux `SONDES` de `isolation.test.js`.
- [x] I1, société suspendue, résiliée ou révoquée (`societe-et-etablissements.md`) : fermer un établissement reste permis ; le créer, le rouvrir ou le modifier (paramètres, activités) est refusé ; l'équipe reste gérable (`base/gestes/m01.js` ; `gestes.test.js`, cas permis et refusés pour chaque statut).
- [x] I2, adresse du répertoire Sirene : `etablissements.code_commune` et `etablissements.diffusion_partielle` dans `cahier/2` (schéma régénéré) ; l'adresse, le complément, le code postal, la commune et la ville ne se modifient que pour un établissement en diffusion partielle (`refus.etablissements.adresse_du_repertoire`) ; à la création, `code_commune` se garde et une commune et un code postal de territoires différents sont refusés (`refus.etablissements.commune_et_code_postal`) (`base/gestes/m01.js`, `messages-fr.json`). L'exemple de la matrice et la suite de déterminisme de `serveur.test.js` changent `ville` en `email`, et les scénarios d'adresse de `gestes.test.js` sont réécrits : la règle l'exige.
- [x] I3, messages des règles : un SIRET encore réservé à l'historique d'un établissement de la même société est refusé avant l'écriture, par un message qui le dit sans jamais parler d'une autre société (`refus.etablissements.siret_reserve`, `gestes/m01.js` `verifierLeSiretLibreDansLaSociete`). `outils/verifier.py` tient, en attendant `cahier/6`, `REGLES_AU_MESSAGE_GENERIQUE` (137 règles, chacune avec sa raison ou le précontrôle et la clé de son message) ; C6 échoue pour une règle d'une table en service sans message ni raison, pour une règle listée qui a son message ou n'existe pas, et pour un précontrôle dont la clé manque au catalogue ou au code (`tests/base/verifier.test.js`, dans les deux sens).
- [x] I4, écouteurs : tout écouteur d'événement des `app-*.js` se branche par `ecouter(cible, evenement, gestionnaire marqué)` (`app-ui.js`), avec la marque nouvelle `aiguillage`, qui n'écrit rien dans `S` et appelle un gestionnaire marqué de registre ; les deux écouteurs de `app-vente.js` appellent `A.pvglisse` et `A.pvscan` (marqués `ecrit('transition.md')`) ; `app-ui.js`, `app-refonte.js`, `app-listes.js`, `app-init.js`, `app-fin4.js`, `app-livre.js` rebranchés. C9 contrôle les écouteurs, refuse `addEventListener` hors de `ecouter` et les propriétés `on…`, et contrôle maintenant une définition de registre placée après un commentaire, que l'ancienne expression sautait. Décomptes mesurés : 565 fonctions dans les registres de la page, 262 `affichage` et 303 `ecrit` (`tests/marques.js` ; 563 avant `A.pvglisse` et `A.pvscan`) ; C9 en contrôle les 603 définitions, une fonction qu'une enveloppe redéfinit comptant à chacune (601 de premier niveau : 322 `ecrit`, 278 `affichage`, un alias ; 2 définies dans une fonction, `affichage`), et 23 écouteurs (10 `affichage`, 10 `aiguillage`, 1 `ecrit`, 2 par un nom marqué). Tests : `tests/base/verifier.test.js`, `tests/marques.js` (`ecouter` refuse un gestionnaire non marqué), `tests/vente-form.js` (glisser-déposer).
- [x] m1, La Poste : le SIRET de son siège, 35600000000048, se contrôle par la clé de Luhn ; les autres établissements de La Poste gardent l'exception de la somme des chiffres (`base/numeros.js` ; `empreinte.test.js`).
- [x] m3 : contraintes `societes_statut_connu`, `etablissements_statut_connu`, `etablissements_motif_fermeture_connu` et `users_statut_connu` dans `cahier/2` (schéma régénéré), avec leurs cas dans `tests/base/cas/`.
- [x] m4, plan : `etablissement.suspendre` quitte le module 1 (la suspension est décidée par l'éditeur ; elle va avec ses gestes, au module 2) ; `compte.garder_nomination` s'ajoute à la liste des gestes.
- [x] Points connus : plan 1.4 (ordre d'écriture de PostgreSQL : le NOT NULL après les déclencheurs) ; déclencheur `affectations_etablissement_jamais_change` (`cahier/2`, `p01.js`, cas dans `cas/affectations.js` ; treize déclencheurs nommés au module 1) ; `onglets.js` : `rattraper()` garde son erreur dans l'état (`Onglets.erreur()`), sans rejet non traité (`persistance.test.js`) ; `cahier/2` dit pourquoi chaque clé simple vers `users` reste simple (`journal_audit.auteur_id`, `actions_traitees.user_id`, `actions_traitees_de_la_societe.user_id`, `periodes_activite.ouverte_par` et `fermee_par`) ; les 22 contrôles de nuit des tables du module 1 de `cahier/2` (« Comptes cités » compris) se rejouent sur le moteur après chaque geste permis de `gestes.test.js` (`tests/base/controles-du-cahier.js`, `controles.test.js`).
- [x] Mutations, sur une copie jetable (`git worktree add --detach`, retirée ensuite), chacune avec la suite de ses tests : 45 mutants, 43 tués, deux survivants expliqués.
  - Rejeu (F1) : le serveur qui n'appelle plus `cible` au rejeu, l'identifiant du compte créé lu sans la portée, le compte et l'identifiant lus sans la portée ensemble : tués (`jetons.test.js`). La sonde du rejeu de `isolation.test.js` (perte de la portée) ne tombe que si toutes les défenses partent ensemble (`cible`, et le compte, l'identifiant, l'établissement et le rôle lus sans la portée) : chacune suffit seule. Survivent seuls, par défense en profondeur, `compteDuRejeu` et `roleDuRejeu` lus sans la portée : l'identifiant, lu dans la portée, rend le compte introuvable avant eux.
  - LP-16 sans la portée (F2), code changé sans l'accès à tous (F3), lectures et réponses avec `id` ou sans le contrôle de sortie (F5), identifiant tiré sans le secret (F6), page publique en mode test (F7), noms polymorphes remplacés par le nom de la table dans les traces, les données fictives et les notifications des gestes (F8) : tués.
  - Société suspendue : contrôle retiré de la modification ou des activités, ou ajouté à la fermeture (I1) ; adresse modifiable hors de la diffusion partielle, commune et code postal non comparés, code de commune perdu (I2) ; précontrôle du SIRET réservé retiré, règle retirée de `REGLES_AU_MESSAGE_GENERIQUE`, C6 sans contrôle des règles muettes ou de l'existence des règles listées (I3) : tués.
  - Écouteurs (I4) : glisser-déposer cassé, `ecouter` sans contrôle de la marque, C9 qui accepte un aiguillage qui écrit dans `S`, une propriété `on…`, un `addEventListener`, une définition après un commentaire ou un gestionnaire non marqué ; C7 qui permet `FICTIF` aux écrans ou `moteur` dans `demonstration.js` (F4 et m5) : tués.
  - Monde des tests (F9 et I5) : affectations du panneau sans filtre d'établissement (M03), membre du cabinet qui voit tous les établissements du cabinet (M04), cases du propriétaire données au responsable (M11), autorisation de société hors de la portée (M12, M28), trou du journal IndexedDB (M17), `compte.garder_nomination` sans portée : tués.
  - Points connus : rattrapage des onglets sans `catch`, siège de La Poste sans la clé de Luhn (m1), déclencheur de l'affectation figée retiré, période d'activité fermée au nom d'un compte d'une autre société (contrôles de nuit de `cahier/2`) : tués.

À trancher plus tard :
- La réservation d'un SIRET par un établissement d'une autre société du même SIREN se tranche au module 2, avec LP-61 ; au module 1, seule la réservation par un établissement de la même société a son message.
- `actions_traitees_de_la_societe.user_id` reste une clé simple pour admettre, au module 14, les jetons des gestes sur les charges au nom d'un compte du cabinet lié ; le contrôle de nuit « Compte cité » de cette table (`u.societe_id <> t.societe_id`, `cahier/2-base-de-donnees/0-controle-verifier-isolation.md`, ligne 1434) signalerait ce compte : le module 14 tranche entre les deux (`cahier/2-base-de-donnees/actions_traitees_de_la_societe.md` le note).
- Tranché par le coordinateur (08/12/2026) : le rejeu d'une demande dont le résultat est sorti de la vue de son auteur, alors que les contrôles de la demande neuve passent, répond comme une donnée absente, sans rien en rendre (`paiements-et-avoirs.md`, « Demandes répétées », dépôt principal, commit 2a0e1e9e) ; la maquette le fait déjà.
- `etablissement.suspendre` est placé au module 2, avec les gestes de l'éditeur (accepté par le coordinateur).

### Second contrôle (08/12/2026)

Les points laissés ouverts par le second contrôle de l'isolation (`second-controle/rapport.md`). Pour le rejeu, cette section remplace ce que disent plus haut F1 (`rejouer(tx, trace, …)`, devenu `rejouer(trace, donnees, session, outils)`) et les mutations (`compteDuRejeu`, supprimée : le serveur relit lui-même la ligne de la trace).

- [x] F1-a, rejeu d'une création de compte : il rend l'identifiant à qui pourrait encore le voir par cette création, sans rien écrire. Le propriétaire et le responsable (pour un vendeur ou un observateur de son établissement) le relisent par `outils.lire`. L'administrateur qui l'a créé, qui ne lit que son propre identifiant, le relit par `outils.ecritsParLaDemande('identifiants')`, les lignes qui gardent le jeton et l'empreinte de sa demande, tant que le compte reste dans sa portée. Sinon, `Introuvable` (`base/serveur.js`, `base/gestes/m01.js` `identifiantDuRejeu`). Tests (`jetons.test.js`) :
  - « rejeu sans changement, pour chaque type d'auteur » : P@societe, P@A1, AT@societe, AT@A2, AS@societe, AS@A1 et R@A1 reçoivent deux fois le résultat enregistré, identifiant compris, sans rien écrire et sans second compte ;
  - « l'administrateur relit au rejeu l'identifiant que sa demande a créé, et lui seul » : un autre administrateur qui lit le compte reçoit `refus.jeton.autre_demande` ;
  - « perte de la portée » et « perte du droit » commencent par ce rejeu sans changement.
- [x] F1-b, contrôles de l'auteur dans `cible` : dans `compte.creer`, `cible` fait aussi `verifierLesCasesDeLAuteur` (case inconnue, cases d'un responsable par le propriétaire seul, `au_dela_des_siennes`) ; `action` ne garde que `verifierLesCasesDUnMembre` (cases valables dans l'établissement et pour le rôle). `administrateur.creer` contrôlait déjà dans `cible` tout ce qui porte sur l'auteur (le propriétaire seul, la portée saisie) ; ses autres contrôles portent sur les données. La règle est écrite au plan 1.9 (« Ce que contrôle la cible, ce que reçoit le rejeu ») et dans l'en-tête de `base/gestes.js`. Test : le scénario « responsable privé d'une case qu'il a donnée » (sonde s02) du test générique de `jetons.test.js`.
- [x] F1-c, le cadre du serveur au rejeu (`base/serveur.js`, `base/gestes.js`) :
  - `rejouer(trace, donnees, session, outils)` ne reçoit plus la transaction, et le catalogue refuse un `rejouer` de plus de quatre paramètres ;
  - le serveur relit la ligne de la trace par `outils.lire` avant `rejouer` (`Introuvable` sinon), puis la ligne que `rejouer` rend (`publier`) ;
  - `rejouer` reçoit `outils.resultat` et `outils.ecritsParLaDemande` ;
  - aucun fichier des gestes (`base/gestes.js`, `base/gestes/*.js`) ne nomme le moteur, même par `__base.moteur()` (C7, `outils/verifier.py`) : la cible et l'action lisent par `tx`, le rejeu par ses outils, et le moteur ne s'ouvre par aucun autre chemin.

  Tests (`jetons.test.js`, et `verifier.test.js` pour C7) :
  - le test générique : pour chaque geste à jeton du catalogue, un scénario par changement de son auteur, et un test qui échoue quand un geste à jeton n'en a pas. Pour `compte.creer` : responsable retiré, suspendu, devenu vendeur ou privé d'une case ; administrateur d'une sélection retiré, suspendu ou sorti de l'établissement ; administrateur de tous les établissements privé du droit de nommer. Pour `administrateur.creer` : le propriétaire qui répète depuis le panneau d'un établissement, avec un test qui montre qu'il ne se retire, ne se suspend ni ne perd sa portée ;
  - le geste d'essai de s10, dont la cible ne contrôle rien, reçoit `page.introuvable` ;
  - le rejeu ne reçoit jamais la ligne d'une trace que l'auteur ne lit plus, même quand il rend une autre ligne, lisible ;
  - une autre ligne, invisible, rendue par le rejeu est introuvable ;
  - la cible se contrôle au rejeu même quand le résultat reste lisible ;
  - ce que reçoit le rejeu (quatre paramètres, outils gelés), et `ecritsParLaDemande` sur une table sans jeton de création ;
  - `ecritsParLaDemande` ne rend ni la ligne d'une autre demande faite avec le même jeton dans une autre portée, ni celle de la même demande faite avec le même jeton dans une autre société (même jeton, même empreinte) ;
  - C7 : un fichier des gestes qui nomme `moteur`, même par `__base.moteur()` ou par une déstructuration de `__base`, échoue à sa ligne ; `tx.lire` et `__base.droits` passent.

  Les lectures de R2 et de R5 sont retirées : le compte et l'établissement de la demande viennent de `outils.resultat` et de `outils.cible`. R4, le rôle d'aujourd'hui que le rejeu lit dans la portée, est tué par la règle C7 des fichiers des gestes.
- [x] F4, la base fermée (`build.py`, `base/gestes.js`, `outils/verifier.py`) :
  - la page construite enferme toute la base dans une seule fermeture et ne rend globaux que les noms publics : ErreurTechnique, RefusBase, RefusMetier, RefusAutorisation, Introuvable, GESTES, serveur, Lire, LP, Autorisations, Session, Messages, Demonstration et une façade de l'Horloge (`maintenant`, `jourUtc`, `avancer`) ;
  - seul `window.__piliqi` en sort, en mode test de la page de travail ;
  - le catalogue `GESTES` se scelle une fois les fichiers chargés (`GESTES.sceller()`, motif `gestes_scelles`), et le catalogue comme chaque définition sont gelés ;
  - C7 refuse les contournements de la sonde s08 : alias et déstructuration de `Demonstration` et de `GESTES`, code fait d'un texte (`Function(`, `eval(`, `constructor`, `setTimeout` ou `setInterval` d'un texte), accès calculé (`self[`, `Reflect.`, `defaultView`) et la fenêtre prise comme une valeur (`window`, `globalThis`, `self`, `top`, `parent`, `frames`, `opener`).

  Tests :
  - `verifier.test.js` : un échec par contournement de s08 et par nom interdit atteint par un membre de la fenêtre (`window.Demonstration.comptes()`, `self.GESTES.declarer`), et un écran propre qui passe (`window.innerWidth`, `Demonstration.etat()`, `GESTES.definition`, `setTimeout` d'une fonction) ;
  - `serveur.test.js` : un geste déclaré après le chargement lève (`gestes_scelles`), et ni le catalogue ni une définition ne se changent ;
  - `tests/publique.js`, dans les deux pages, avec et sans `?test=1` :
    - aucun nom interne n'est global ;
    - le catalogue est scellé ;
    - la console ne remplace ni la cible d'un geste ni le catalogue, et `compte.creer` refuse encore à un membre (`refus.autorisation`) ;
    - l'Horloge n'ouvre que sa façade.
- [x] N1, `est_etablissement_principal` : la colonne est déclarée « vue de la société » dans `cahier/2` (`vue_de_la_societe: true` dans `schema.js`). `Lire` et LP-01 ne la rendent qu'au propriétaire et à l'administrateur de tous les établissements ; tout autre compte lit la même valeur vide (`base/lire.js`). Revue des autres colonnes du module 1 : aucun refus ne dépend de `est_etablissement_principal`. Elles restent lisibles parce que :
  - le propriétaire choisit `code`, qui n'est tiré d'aucune suite ;
  - le SIRET et son NIC sont publics au répertoire Sirene et s'impriment sur chaque document ;
  - l'adresse du siège est une mention légale ;
  - une affectation d'un administrateur de tous les établissements (établissement vide) dit « tous », jamais combien.

  Test : « LP-01 et Lire : est_etablissement_principal ne sort qu'au propriétaire et à l'administrateur de tous les établissements » (`lectures-permises.test.js`).
- [x] N2, rien après la validation ne change un succès en refus (`base/serveur.js`, plan 1.9, étapes 6 à 9) :
  - la confirmation se calcule et toute la réponse se vérifie (`__base.sortie.verifier`) dans `executer`, avant la validation ;
  - la plume écrit la session avant la validation et remet la session d'avant si la validation échoue ;
  - `annoncer` est enfermée dans un try/catch.

  Tests (`serveur.test.js`, « Rien après la validation ») :
  - les trois scénarios de s03 : une confirmation qui porterait un id ou qui lève, un stockage de session qui refuse d'écrire, une annonce qui lève ;
  - une validation qui échoue après l'écriture de la session, sur une porte d'essai puis sur la page publique ;
  - IndexedDB plein (`refus.base.quota`) : rien n'est écrit et la session d'avant revient.
- [x] N3, références dans une colonne json :
  - `cahier/2` déclare chacune (« Références json » : chemin, liste ou valeur, table visée), et `generer_schema.py` les écrit dans `schema.js` (`references`). Une référence vers une table absente, ou vers une table sans uuid, arrête la génération ;
  - `Lire` projette une référence comme une colonne : l'uuid pour qui voit la ligne visée, vide sinon. Une liste ne garde que les lignes visibles, sans dire combien manquent, et « tous » reste ;
  - LP-16 rend `{ destinataire: 'proprietaire' }`, jamais l'uuid du compte (`base/lectures-permises.js`, `cahier/2`, table `notifications`).

  Tests :
  - `isolation.test.js` : `avant_la_nomination.nomme_par` ; une liste d'uuid ; aucune valeur json, écrite par un geste ou par les données fictives, ne porte un uuid sous une clé non déclarée ; le générateur, dont une référence vers une table absente ou sans uuid arrête la génération ;
  - `lectures-permises.test.js` : les tests LP-16.
- [x] N4, `Demonstration.comptes()` ne rend que ce que « Qui regarde » affiche : uuid, nom, rôle, statut, société, raison sociale, type de société et codes des établissements, jamais l'identifiant ni l'état du mot de passe (`demo/demonstration.js`). Test : `tests/publique.js`, dans les deux pages.
- [x] Documents :
  - `cahier/2` : références json, vue de la société, destinataire de LP-16 ;
  - `PLAN-BASE-DANS-LE-NAVIGATEUR.md` :
    - 1.2 : `GESTES` et son scellement, une seule fermeture ;
    - 1.6 : projection des références json et de la vue de la société, champs de `Demonstration.comptes()`, gestes qui ne lisent le moteur que par `tx` et par leurs outils ;
    - 1.7 : LP-01 et LP-16 ;
    - 1.9 : signature de `rejouer`, ce que contrôle la cible et ce que reçoit le rejeu (les trois filtres de `ecritsParLaDemande` compris), étapes 6 à 9, et la règle « Après la validation, aucune étape ne change un succès en refus » ;
    - 1.16 : C7, fichiers des gestes compris ;
    - lectures permises du module 1 ;
  - cette section.
- [x] Preuves :
  - sondes du second contrôle, relancées sur ce travail :
    - telles quelles, 0 écart : s01, s02, s04, s05, s06, s07, s09, s11 et s13 ;
    - s00, s14b et s14c, qui ne comptent pas d'écarts : sorties conformes ;
    - s08 : C7 voit ses quatorze essais interdits, et `Lire.ici` passe ;
    - copies adaptées, hors du dépôt, 0 écart : s03, s10 et s14 (geste d'essai déclaré avant le scellement, `rejouer(trace, …)`), s12 (attend `principal` vide, la règle N1) ;
  - mutations, en trois passes, chacune sur une copie jetable (`git worktree add --detach`, retirée ensuite) : 55 mutants, 53 tués, 2 survivants équivalents.
    - Première passe : 49 mutants, 41 tués, 8 survivants.
    - Seconde passe, après les tests écrits pour quatre de ces survivants :
      - F1c-1 (la ligne de la trace relue sans la portée), tuée par « le rejeu ne reçoit jamais la ligne d'une trace que l'auteur ne lit plus… » ;
      - F1c-6 et F1c-7 (`ecritsParLaDemande` sans l'empreinte ou sans la portée du jeton), tuées par le test des lignes écrites par la demande ;
      - C7 (`Demonstration.comptes` atteint par `window.`), tuée par `verifier.test.js` ;
      - trois mutants nouveaux, tués : une référence json vers une table absente, ou vers une table sans uuid, qui passe le générateur ; `GESTES.declarer` atteint par `self.` ;
      - F4-4 et F4-5, relancées sous la suite Node, aussi tuées, par le test du scellement de `serveur.test.js`.
    - Troisième passe, après la règle C7 des fichiers des gestes :
      - F1a-2 (l'identifiant relu par l'administrateur sans `ecritsParLaDemande`) et R4 (le rôle lu sans la portée), tuées par `verifier.test.js` (« la maquette elle-même passe ») ; R4 l'est aussi par `build.py`, qui refuse la page. R3, déjà tuée, l'est aussi ;
      - trois mutants nouveaux de la règle, tués : la règle retirée, `__base.moteur` permis, `base/gestes/*.js` non contrôlés.

    Survivants équivalents :
    - R5, l'établissement rendu tiré de la demande : la lecture est retirée, et l'établissement vient de `outils.cible`, que la cible a trouvé par cet uuid de la demande, dans la portée. Le mutant rend la même valeur ;
    - N3-5, la garde de l'enveloppe de LP-16 : le corps ne rend que le propriétaire et `__base.lp` est gelé. La garde dira l'erreur du code le jour où un module ajoutera un destinataire ;
  - les deux pages reconstruites ; `tests/publique.js` : 43 vérifications, aucun échec ;
  - tests Node : 2389 au départ, 2420 après, tous verts ;
  - tests changés, chacun avec la règle qui impose le changement :
    - `charger.js` et `plateau.js` : `avantLeScellement`, pour qu'un test déclare ses gestes d'essai avant le scellement (F4) ;
    - `serveur.test.js` :
      - `AVEC_JETON` : `rejouer(trace)` (F1-c) ;
      - `pageDEssai` (F4) ;
      - « chaque refus d'une action passe par le catalogue… » et « avant refuse : rien d'écrit… » déclarent leurs gestes d'essai par `pageDEssai`, avant le scellement (F4), sans changer leurs assertions ;
    - `jetons.test.js` :
      - « rejeu après la perte de la portée… » et « rejeu après la perte du droit… » commencent par un rejeu sans changement (F1-a) ;
      - ces deux tests et « rejeu pendant la suspension de l'auteur… » passent le geste à `rejeuCommeNeuve`, devenu commun au test générique ;
      - « un geste à jeton déclare cible et rejouer… » déclare ses gestes avant le scellement et refuse aussi un `rejouer` qui prend la transaction (F4, F1-c) ;
      - « un jeton d'établissement ne se déclare que dans le panneau d'un établissement » déclare avant le scellement, avec la même assertion (F4) ;
      - `pageAvecUnGesteDEtablissement` : déclaration avant le scellement, `rejouer(trace)` (F4, F1-c) ;
    - `isolation.test.js` : « lectures : ${type} » attend, par `projectionAttendue`, la colonne « vue de la société » vide pour qui ne voit pas toute la société et les références json projetées (N1, N3) ;
    - `lectures-permises.test.js` : « LP-16 : le propriétaire actif, son seul uuid… » (devenu « … nommé par le mot proprietaire, jamais par son uuid… ») et « LP-16 : un cabinet prévient son propriétaire » attendent `{ destinataire: 'proprietaire' }` (N3) ;
    - `verifier.test.js` :
      - « C7 : chaque nom interdit d'un faux app-essai.js… » compte aussi les contournements de s08 et les noms atteints par la fenêtre, avec un écran propre plus riche (F4) ;
      - `maquetteAPart` crée les sous-dossiers, pour le faux fichier des gestes (F1-c) ;
    - `tests/publique.js` : le champ `horloge` du résultat devient `horlogeDesTests`, avec la même assertion, pour laisser `horloge` à la façade (F4).

### Troisième contrôle (08/12/2026)

Contrôle indépendant court, sur `c14d34cf` (rapport : `notes/nouveau-piliqi/revue-module-1-troisieme-controle.md`, sondes dans `notes/nouveau-piliqi/troisieme-controle/sondes/`).

- Fermés : F1-a, F1-b, N1, N3, N4 ; aucune fuite nouvelle due aux corrections ; le rejeu, après une perte ou sans changement, tient (34 cas, 0 écart).
- Fermés en partie, avec des faiblesses mineures, préventives, sans lecture d'une autre société ni d'un autre établissement :
  - F1-c : un contrôle de l'auteur peut encore rester dans l'action (E1) ; les champs annexes du résultat rejoué ne se relisent pas (E2) ; un rejeu peut écrire (E3) ;
  - F4 : C7 laisse passer `this` pris comme fenêtre, l'`eval` indirect et `import(…)`, par lesquels un écran lit la base IndexedDB de l'origine ;
  - N2 : pendant l'écriture dans IndexedDB, les écrans lisent déjà la nouvelle session ; la remise de la session peut échouer et laisser ouverte une session refusée.
- Hors des huit points, antérieur : LP-01 donne à un administrateur l'état du mot de passe des membres, que `comptes-et-equipe.md` réserve au propriétaire et au responsable pour un vendeur ou un observateur de son établissement.
- `__appelsServeur` est global et modifiable, `serveur.remettreLeCompteur` public : un écran peut fausser le compteur « zéro requête » des tests en navigateur.

Décision du coordinateur : tout se corrige maintenant (agent Opus, effort xhigh), chaque cas des sondes `t02`, `t05`, `t08`, `t08b`, `t09` porté dans les tests de la maquette ; puis un second contrôle étroit, sur le correctif seul.

- [x] Corrections (08/12/2026), non commitées :
  - LP-01 : `users.mot_de_passe_est_l_identifiant` devient une colonne « vue de l'équipe », nouvelle convention de `cahier/2`, suivie par le générateur et le schéma.
    - `Lire` la rend au compte lui-même, au propriétaire, et au responsable d'un établissement pour un vendeur ou un observateur de cet établissement ; tout autre lecteur lit `null`.
    - LP-01 ne la rend qu'au propriétaire.
  - E3 : le moteur a `tx.enLectureSeule(fn)`, qui agit comme READ ONLY.
    - Toute écriture, tout verrou, tout numéro et tout tirage y lève avant d'agir, sans avancer aucun compteur, et met la transaction en échec.
    - Le serveur y fait, dans cet ordre, la session, l'autorisation, la cible et la lecture de la trace, puis le rejeu et sa réponse.
    - La cible ne rend que des données : ni fonction, ni transaction, ni lecteur, ni accesseur.
  - E2 : chaque geste à jeton déclare `reponse`, la forme de son résultat, et lui seul.
    - Chaque champ vaut `'valeur'` ou `{ reference: '<table désignée par un uuid>' }`. `type`, `id`, `uuid`, `session` et tout `*_id` ne se déclarent pas.
    - Le serveur tient cette forme à la demande neuve comme au rejeu. Un champ non déclaré, ou une valeur qui n'est pas des données, est une erreur du code qui annule tout.
    - Chaque référence se relit dans la portée de la session ; sinon, `page.introuvable`.
    - `compte.creer` et `administrateur.creer` déclarent leur forme.
  - E1, au serveur : l'action d'un geste à jeton reçoit une transaction et des lectures qui lèvent quand elles rendent un droit de son auteur (affectations, cases, autorisations de société).
  - E1, contrôle C9 :
    - dans cette action, directement ou par une fonction du même fichier, C9 refuse `RefusAutorisation`, la lecture des droits ou du rôle de l'auteur, ainsi que la session et les autorisations des écrans ;
    - il exige que la définition d'un geste s'écrive en objet littéral.
  - E1, scénarios : `REJEUX_DE_CHAQUE_GESTE_A_JETON` a un scénario par droit qu'exige la cible, lu dans son texte. Un test de couverture le vérifie, et un scénario nouveau couvre l'administrateur d'une sélection privé du droit de nommer.
  - N2 : la session écrite attend la validation de sa transaction.
    - Jusque-là, `Session.courante()`, `Lire` et le serveur lisent la session d'avant. Une fois la transaction validée, la nouvelle se lit.
    - Si la transaction est annulée, la session d'avant revient. Si le stockage refuse de la remettre, la session s'efface.
    - Si le stockage refuse aussi de l'effacer, une marque en mémoire fait lire « aucune session » jusqu'à la prochaine écriture réussie.
    - `effacer()` pose cette marque au lieu de taire l'erreur.
  - Compteur : il est gardé dans `base/serveur.js`, et `serveur.appels()` en rend une copie gelée.
    - Les écrans n'ont qu'une façade gelée (`SERVEUR_DES_ECRANS`, dans `build.py`), sans remise à zéro.
    - Seul `__piliqi.compteur.remettre` remet le compteur à zéro, en mode test de la page de travail. `__appelsServeur` n'existe plus.
    - Un rattrapage des onglets qui échoue rejette désormais sa promesse. `Onglets.rattraper`, son seul appelant, garde l'erreur.
  - F4/C7 : C7 refuse aux écrans `eval`, même pris comme une valeur, `import(`, `this` et les noms du compteur.
    - Chaque `app-*.js` commence par `'use strict'` : la directive est ajoutée à 28 fichiers.
    - Trois `fn.apply(this, …)` de `app-cabr2.js`, `app-compta.js` et `app-refonte.js` deviennent des appels aux paramètres du reste.
  - Plan : 1.4, 1.6, 1.9 (forme de la réponse, lecture seule, R1 et C9, compteur), 1.16 et 1.17.
- [x] Tests ajoutés :
  - `jetons.test.js`, 14 tests : E3 ×4, E2 ×5, E1 ×4, et le scénario nouveau. Les cas des sondes t02 E1, E2 et E3 y sont portés.
  - `session.test.js`, 3 tests, qui portent t05 a et c.
  - `moteur.test.js`, 2 tests.
  - `serveur.test.js`, 1 test (le compteur gelé).
  - `verifier.test.js`, 4 tests.
    - C7 porte les 34 contournements de t08, chacun dans un faux `app-essai.js`.
    - Un test vérifie l'en-tête `'use strict'`.
    - Un test porte t08b : script des écrans en mode strict, et sonde par `vm`.
    - Un test C9 utilise un faux fichier des gestes, qui doit échouer dix fois.
  - `lectures-permises.test.js`, 2 tests, et `isolation.test.js`, 1 test : LP-01, qui porte t09.
  - `tests/publique.js` : 9 vérifications du compteur sur les deux pages.
- [x] Tests existants changés, chacun avec la règle qui l'impose :
  - `jetons.test.js` :
    - chaque scénario de `REJEUX_DE_CHAQUE_GESTE_A_JETON` dit le droit qu'il retire (E1) ;
    - `gesteSurUnCompte`, `pageAvecUnGesteDEtablissement`, « le rejeu ne reçoit jamais la ligne d'une trace… » et « la cible se contrôle au rejeu… » déclarent `reponse` (E2) ;
    - « ecritsParLaDemande ne rend que les lignes… » : son geste d'essai appelle `creer.cible` dans sa cible et non plus dans son action, avec les mêmes assertions (E1 : aucun contrôle de l'auteur dans l'action).
  - `serveur.test.js` :
    - `AVEC_JETON`, « avant : son résultat s'ajoute aux données… » (devenu, à la correction du second contrôle, « avant : son résultat va à l'action dans outils.service… ») et « les outils de l'action… » déclarent `reponse` (E2) ;
    - « les branchements… » attend que `rattraper()` rejette, et non plus qu'il rende `null` en écrivant « rattrapage impossible » à la console (compteur ; voir le point suivant).
  - `persistance.test.js` :
    - « deux onglets : un rattrapage qui échoue garde son erreur… » provoque l'échec par le faux IndexedDB (`lecture: 'leve'`, ajouté à `faux-navigateur.js`), et non plus en remplaçant `__appelsServeur`, qui n'existe plus. Il attend le message de l'erreur réelle.
    - Le compteur était le seul chemin vers cet échec : `serveur.rattraper` taisait celui de la porte, contre le contrat d'`Onglets.rattraper`.
  - `isolation.test.js`, « lectures : ${type} » : la projection attendue connaît la vue de l'équipe (LP-01, `comptes-et-equipe.md`).
  - Les en-têtes de `session.test.js`, `verifier.test.js` et `tests/publique.js` changent aussi, sans changer leurs assertions.
- [x] Preuves :
  - mutations : 50 mutants, 50 tués, soit 8 pour LP-01 et 42 pour les autres points.
    - E3-M7 survivait d'abord : il était équivalent, car la clause qu'il retirait de `donneesSeules` était redondante.
    - La clause est retirée, et la mutation de la forme réduite (un accesseur lu comme une donnée) est tuée.
  - sondes à 0 écart : t01, t04, t06, t07, t09 ; t02, t05 et t10 après une adaptation de leurs gestes d'essai ou de leur lecture, sans changer aucune attente.
  - t06b : plus aucune propriété de la fenêtre hors des écrans (`__appelsServeur` avant).
  - t08 : C7 voit ses 25 essais interdits (5 passaient avant), et `Lire` passe.
  - t08b : un écran qui tente `this` dans une fonction lit `undefined`. C'était déjà le cas avant ce correctif, `app-core.js` ouvrant le script des écrans par `'use strict'` ; la règle par fichier en fait une garantie.
  - tests Node : 2420 au départ, 2447 après, tous verts. `tests/publique.js` : 43 vérifications au départ (second contrôle), 52 après.
  - `run-all.sh` : « TOUT EST VERT ».

### Contrôle du correctif (08/12/2026)

Contrôle indépendant étroit de `53bc2739` (rapport : `notes/nouveau-piliqi/revue-module-1-controle-du-correctif.md`) : aucune faille, aucune régression ; E3, E2 pour les références, N2 a et c, LP-01, le compteur et C7 fermés ; E1 fermé pour les formes directes ; 21 mutants de l'agent sur 21 tués, 9 sur 13 des siens.

Décisions du coordinateur :
- se corrigent maintenant, dans le code du correctif : les clés symbole refusées dans la réponse d'un geste ; une valeur au format uuid refusée dans un champ `'valeur'` ; un geste à jeton ne change jamais la session ; les tests qui manquent (O4, la réponse du rejeu hors de la lecture seule ; O2, l'effacement pendant une écriture en attente ; O1, la seconde écriture en attente) ;
- se reprennent au module où ils comptent (`notes/nouveau-piliqi/a-faire-module-1-et-suivants.md`) : les contournements de R1 et de C9, R1 qui refuse une ligne de l'auteur lue parmi d'autres, le texte exécuté par le DOM que C7 ne voit pas, la session relue après un rechargement quand le stockage refuse tout.

- [x] Corrections (08/12/2026), non commitées :
  - Clés symbole :
    - `publier` (`serveur.js`) refuse un résultat qui porte une clé symbole au premier niveau, à la demande neuve comme au rejeu, avec ou sans jeton : le reste de l'objet la recopiait, et la forme ne la lisait pas ;
    - `__base.sortie.verifier` (`lire.js`) refuse une clé symbole propre, énumérable ou non, à toute profondeur, dans un objet comme dans une liste : elle vaut pour tout résultat, toute confirmation, tout refus, `Lire` et les lectures permises ;
    - dans un champ `'valeur'`, `donneesSeules` les refusait déjà.
  - Uuid dans un champ `'valeur'` : `porteUnUuid` (`serveur.js`) refuse un uuid dans un texte ou dans une clé, à toute profondeur, en minuscules comme en majuscules, même au milieu d'un texte (« une ligne se désigne par { reference } »).
    - L'identifiant de connexion n'a jamais ce format : 8 chiffres, contrôle `identifiants_forme` de la base (`^[1-9][0-9]{7}$`). Le rôle non plus : une liste fermée.
    - Le nom saisi, si : `texteObligatoire` l'accepte. Un nom au format uuid, ou qui en contient un, rendait donc `refus.base.structure` à `compte.creer` et `administrateur.creer` : régression tranchée par le coordinateur (le nom sort par `{ colonne }`, voir plus bas).
  - Un geste à jeton ne change jamais la session : `GESTES.declarer` refuse `session: true` avec un jeton.
  - En-têtes de `gestes.js` et `serveur.js`, commentaire de `__base.sortie` ; plan, 1.9 (forme de la réponse, réponse vérifiée, gestes à jeton).
- [x] Tests ajoutés, 7 :
  - `jetons.test.js`, 4 :
    - O4 : la confirmation du rejeu écrit par la transaction que la cible a laissée ; refusée, motif `lecture_seule`, rien d'écrit (porte c01, cas 7) ;
    - c02 c : une clé symbole au rejeu et à la demande neuve, dans un champ `'valeur'`, énumérable ou non ;
    - c02 b, variante uuid : l'uuid de vendA2 au rejeu ; à la demande neuve, sept formes (visible ou non, majuscules, dans un texte, en profondeur, en clé) ; des valeurs sans uuid passent ;
    - `session: true` avec un jeton, d'établissement ou de société.
  - `serveur.test.js`, 1 : une clé symbole d'un geste sans jeton (premier niveau, plus bas, liste, non énumérable, confirmation), et `__base.sortie.verifier` appelée directement.
  - `session.test.js`, 2 :
    - O2 : un autre onglet ferme la session d'avant pendant l'écriture de la nouvelle ; elle ne se lit plus, le stockage garde la nouvelle, qui se lit une fois validée ;
    - O1 : une porte d'essai prépare deux fois ; la seconde écriture est refusée et la session d'avant revient.
- [x] Test existant changé : `serveur.test.js`, « les outils de l'action… ». Le jeton reçu, un uuid, se relève dans une variable du test et non plus dans un champ `'valeur'` de la réponse ; les assertions sont les mêmes (règle : un champ `'valeur'` ne porte jamais un uuid).
- [x] Preuves :
  - mutations : 14 mutants, 14 tués.
    - O1, O2 et O4 du contrôle, chacun par son nouveau test.
    - 11 des miens, dont l'annulation de chaque point : les deux couches des clés symbole, le contrôle des uuid, le refus de `session: true`.
  - sondes : c01 à 0 écart ; t01 à 0 écart ; c02 b (variante uuid) et c refusés, 1 écart restant, la variante « nom » de b, risque de revue déjà noté.
  - tests Node : 2447 avant, 2454 après, tous verts. `run-all.sh` : « TOUT EST VERT ».
- Un nom de compte saisi au format uuid : tranché par le coordinateur, sans règle nouvelle ni refus de saisie (le nom sort par `{ colonne }`, lu par `Lire` sur la ligne du compte ; au rejeu, il se lit tel qu'il est alors, comme la visibilité de la ligne).

Régression relevée par le coordinateur après `81432ab8` : `nom` est déclaré `'valeur'` dans la forme de `compte.creer` et de `administrateur.creer` ; un nom tapé qui contient un uuid donne donc une erreur technique (`refus.base.structure`) au lieu de créer le compte. Décision : le contrôle des uuid des champs `'valeur'` reste ; une colonne de la ligne du résultat se déclare `{ colonne }`, lue par le serveur sur cette seule ligne, relue dans la portée par `Lire` (projection comprise) ; la confirmation se construit sur la réponse mise en forme, jamais sur le résultat brut.

- [x] Corrections (08/12/2026), non commitées :
  - Nouvelle sorte de champ de la forme, `{ colonne: '<colonne>' }` : une colonne de la ligne même du résultat, que le serveur lit lui-même ; ni l'action ni le rejeu ne la rendent, sinon c'est une erreur du code.
    - Le geste déclare alors la table de cette ligne, `resultat`, et alors seulement (`gestes.js`, `tableDuResultat`, `formeDeLaReponse`) : une table désignée par un uuid, qui a une politique de lecture.
    - La colonne est une valeur de cette ligne que `Lire` montre (`lire.js`, `__base.lectures.valeurDeLaLigne`) : le catalogue refuse id, uuid, `*_id`, une colonne de type uuid, une référence vers une autre ligne (`cree_par`), un json qui déclare des références, une colonne secrète, inexistante ou d'une autre table, une table sans politique.
    - `serveur.js` : `lecturesDeLaReponse` (la portée, et la projection de `Lire` sur la transaction et la session validée) ; `ligneCommeLire` relit la seule ligne `{ type, uuid }` du résultat, projetée, `Introuvable` quand l'auteur ne la voit pas, dès la demande neuve ; un résultat d'une autre table que `resultat` est une erreur du code ; `champsDeLaForme` suit l'ordre de la forme ; `valeurRendue` garde les contrôles des champs `'valeur'` (uuid compris) et `{ reference }`.
    - Au rejeu, la colonne se lit sur la ligne telle qu'elle est alors : un nom changé entre la demande neuve et le rejeu sort changé (lu, non testé).
  - La confirmation d'un geste à jeton reçoit la seule réponse mise en forme, `confirmation(reponse)`, exactement ce qui sort ; celle d'un geste sans jeton, qui n'a pas de forme, garde `confirmation(resultat, donnees)`. L'ordre ne change pas : résultat, forme, confirmation, `__base.sortie.verifier`, validation.
  - `compte.creer` et `administrateur.creer` : `nom: { colonne: 'name' }` et `resultat: 'users'` ; l'action et le rejeu ne rendent plus `nom` ; les confirmations lisent `reponse.nom`. Le catalogue n'a pas d'autre geste à jeton.
  - En-têtes de `gestes.js` et `serveur.js`, commentaire des deux gestes ; plan, 1.9 : bloc de déclaration, les trois sortes, la convention (un texte libre tapé ne sort jamais dans un champ `'valeur'`), la confirmation, l'étape 6.
- [x] Tests ajoutés, 5, dans `jetons.test.js` :
  - un nom qui porte un uuid (exact, en majuscules, au milieu d'un texte, celui d'un compte invisible de l'auteur ou d'une autre société) crée le compte, par `compte.creer` (P@societe, R@A1) et par `administrateur.creer` ; réponse rejouée identique à la neuve, nom compris et dans le même ordre ; la confirmation et son texte portent le nom ;
  - rejeu d'un compte au nom qui porte un uuid, que l'auteur ne voit plus (nommé responsable, devenu administrateur) : `page.introuvable`, sans le nom, l'uuid ni l'identifiant ;
  - `mot_de_passe_est_l_identifiant`, « vue de l'équipe », lue par `{ colonne }` : sa valeur pour P@societe, P@A1, R@A1 et le compte lui-même, `null` pour AT et AS, à la demande neuve comme au rejeu ; la confirmation ne reçoit qu'un argument, gelé, égal à la réponse (ni `id`, ni données) ;
  - seule la ligne du résultat se lit : invisible, `page.introuvable` dès la demande neuve, sans rien d'elle ; un champ `{ colonne }` rendu par l'action ou le rejeu, ou un résultat d'une autre table, est refusé sans rien écrire, jeton libre ;
  - les refus de déclaration de `{ colonne }` et de `resultat` (27 cas), la forme gardée copiée et gelée.
- [x] Test existant changé : « E2 : chaque geste à jeton du catalogue déclare la forme de sa réponse » attend `nom: { colonne: 'name' }` et `resultat: 'users'` (règle : la décision du coordinateur, un texte libre tapé ne sort jamais dans un champ `'valeur'`). Aucun test existant n'attendait le refus d'un nom au format uuid.
- [x] Preuves :
  - mutations : 24 mutants, 24 tués, dont la colonne lue brute dans la transaction et par le lecteur de la portée sans projection, lue sur une autre ligne, la confirmation sur le résultat brut ou avec les données, le contrôle des uuid des `'valeur'` retiré, le rejeu ou l'action qui rend lui-même `nom`, chaque refus de déclaration ;
  - sondes : `nom-au-format-uuid` crée le compte (ok partout) ; t01, t04, c01 et c07 à 0 écart ; c02 à 1 écart, la variante « nom » de b, un geste d'essai qui sort le nom d'une autre ligne par un champ `'valeur'`, ce que la convention interdit et que le serveur ne peut pas reconnaître ;
  - tests Node : 2454 avant, 2459 après, tous verts. `run-all.sh` : « TOUT EST VERT ».

### Correction du second contrôle : répertoire Sirene, gardes, gestes montrés (08/12/2026)

Consigne du coordinateur : `correction-3/consigne.md` (D1 à D8, création en diffusion partielle, ordre des contrôles, réouverture). Rapport : `correction-3/rapport.md`. Non commité.

- [x] D1 : en diffusion partielle, `etablissement.modifier` n'accepte de l'adresse que la voie, le complément et le code postal ; la commune et la ville rendent `refus.etablissements.commune_du_repertoire` (nouveau message), dans le geste comme dans le déclencheur `etablissements_adresse_du_repertoire` (`p01.js`) ; le code postal reste dans le territoire de la commune du répertoire (`refus.etablissements.commune_et_code_postal`, texte réécrit). `refus.etablissements.territoire_change` disparaît du catalogue : aucun geste ne peut plus l'atteindre.
- [x] Création en diffusion partielle : la voie, le complément et le code postal se tapent (le code postal dans le territoire de la commune du répertoire, facultatif) ; « Saisir un NIC » a les trois champs ; la fiche d'un établissement en diffusion partielle a leur formulaire, montré par la garde `etablissement.modifier.adresse` (registre `__base.gardes`), et à personne d'autre.
- [x] Ordre des contrôles : `avant(donnees, session, enLectureSeule)` ; `controlerLaCreation` et `controlerLaReouverture` passent dans une transaction en lecture seule jetée, avant la lecture du répertoire, puis de nouveau dans l'action ; l'entrée lue va dans `outils.service`, jamais dans les données. `Services.insee.lectures()` compte les lectures.
- [x] Réouverture : `etablissement.rouvrir` relit le SIRET au répertoire (fermé ou inconnu : refusé) et écrit `etablissement_verifie_le` ; `etablissements_ferme_en_lecture_seule` le permet à la réouverture. Messages `siret_ferme_au_repertoire` et `siret_inconnu_au_repertoire` réécrits pour la création et la réouverture.
- [x] D2 : façade `GESTES_DES_ECRANS` (nom et espaces seulement), exportée sous le nom `GESTES` par `build.py`. D3 : `Services.insee.etablissements()` des écrans sans argument, pour la société de la session, au seul compte qui crée un établissement. D4 : catégorie juridique dans chaque entrée du répertoire simulé ; l'enseigne cachée seulement pour un entrepreneur individuel (1000). D5 : `repertoire` reçu de l'écran rend `refus.base.structure`. D6 : `__base.lecteurSansEcriture` pour les gardes appelées par `Autorisations`. D7 : `administrateur.creer` au registre des gardes de la société ; « Créer un administrateur » montré par `gestesDeLaSociete()`. D8 : tout changement de compte vide `#toasts` (« Qui regarde », une étape du parcours guidé, « Réinitialiser », une connexion suivie d'un rendu) : `messagesDuCompteQuiRegarde` (`app-ui.js`), appelée d'abord par `render()` (`app-real.js`), `toast()` et `fiNotify()`, efface les messages quand le compte qui regarde n'est plus celui des messages.
- [x] Tests existants changés, la règle le voulant (aucun affaibli) : le scénario « déménagement dans le même territoire, en diffusion partielle » est retourné (règle l. 41 : la commune ne change qu'avec le SIRET) ; « avant : son résultat s'ajoute aux données… » devient « avant : son résultat va à l'action dans outils.service, jamais dans les données ; l'empreinte du jeton reste celle de la demande » (D5) ; `etablissements.js` attend désormais le champ du code postal dans « Saisir un NIC » (règle l. 41) ; `gestes-montres.js` compare « Créer un établissement » au seul `etablissement.creer` de `gestesDeLaSociete()`, qui propose aussi `administrateur.creer` ; « ville vide » et « code de commune invalide », en diffusion partielle, attendent `commune_du_repertoire` ; `creerA3EnDiffusionPartielle` tape le code postal à la création. Deux scénarios retirés, le contrat ayant changé (D5) : « SIRET inconnu au répertoire Sirene, avec une entrée forgée par l'écran » et « une entrée forgée par l'écran est remplacée par celle du répertoire » attendaient que le serveur ignore le champ `repertoire`, désormais refusé en saisie forgée ; le test D5 reprend leurs cas et en ajoute quatre.
- [x] Preuves : 28 mutants sur une copie hors de git, 26 tués ; deux survivants équivalents (`D7-ecran`, bouton d'après le rôle `prop`, l'état de la tête, et `D7-type`, garde sans le type de la société : aucun état atteignable ne les distingue de la garde). Sondes du second contrôle relancées telles quelles : chaque défaut fermé (`i1-garde-ecrit.js` sous mut2 : 0 compte changé ; `f1-fenetres.js` : plus aucun toast d'un autre compte, seuls les 4 faux positifs « PAR »). Tests Node : 2785 avant, 2829 après, tous verts. Détail : `correction-3/rapport.md`.

### Fin du module

- [ ] Revue indépendante et ses corrections.
- [ ] `cahier/6` (naissance du fichier), `cahier/3`, `cahier/5`.
  - [x] `cahier/6-correspondance-base-maquette.md` écrit (08/12/2026) :
    - 140 lignes, une par règle des 19 tables en service : partie 1, 107 (`societes` 10, `regimes_tva_societe` 11, `etablissements` 21, `users` 14, `identifiants` 10, `sirets_etablissements` 7, `periodes_activite` 7, `affectations` 11, `autorisations_affectations` 5, `autorisations_societe` 5, `referentiel_autorisations_etablissement` 2, `referentiel_autorisations_societe` 1, `sequences_documents` 3) ; partie 2, 24 (`journal_audit` 11, `tetes_journal_audit` 7, `traces_audit` 6) ; partie 6, 4 (`actions_traitees`) ; partie 12, 5 (`actions_traitees_de_la_societe` 4, `notifications` 1).
    - Natures : 3 « métier », 12 « structure · précontrôle », 125 « structure » par raison (désignation 23, référence lue 31, valeur du code 15, préparée par le geste 7, figée 3, jamais supprimée 20, hors du module 23, référentiel 3) : la transcription exacte de l'ancienne `REGLES_AU_MESSAGE_GENERIQUE` (137 entrées), prouvée égale avant son retrait.
    - Sections : « Comportement du serveur de la maquette » (8 lignes), « Ce que la maquette ne prouve pas » (8 points et les 11 tests du groupe `concurrence` nommés), « Ce que les règles disent que la base refuse » (30 phrases citées mot pour mot, 24 tenues, 6 écarts), « Démonstration seule », « Écarts à corriger ».
    - Écarts à corriger, chacun avec sa correction proposée, à trancher à la revue : 45 clés de refus de la maquette sans règle de la base (une contrainte, un déclencheur ou une garde proposés pour 17, la longueur de l'adresse tenue par le type de sa colonne, 27 contrôles du geste, de la connexion ou d'autorisation) ; 14 règles dont la réaction n'a pas de test du geste ; 6 phrases des règles sans règle de la base ; 7 classements à préciser.
    - C6 lit désormais la nature et le message de chaque règle dans `cahier/6` (`REGLES_AU_MESSAGE_GENERIQUE` retirée de `verifier.py`) ; C11 compare `cahier/6` à `SCHEMA` dans les deux sens et vérifie les règles de la section des phrases ; le sens « phrase des règles → ligne » attend des règles à jour sur la branche (note de `verifier.py`). `introspection.js` donne la partie de chaque table.
    - Tests : le test de C6 réécrit sur des copies changées de `cahier/6` (la maquette telle quelle et 10 écarts), deux tests de C11 (la maquette telle quelle, sa note et 12 écarts ; un faux `cahier/6` qui échoue dans les deux sens) ; mutations : 5 mutants (les trois sens de C11, deux contrôles de C6), 5 tués. Tests Node : 2454 avant, 2456 après, tous verts ; `run-all.sh` : « TOUT EST VERT ».
  - [x] Écarts corrigés (08/12/2026, décisions du coordinateur ; non commité) :
    - `cahier/2` : 17 règles nouvelles, chacune avec ses cas (`tests/base/cas/`), sa ligne de `cahier/6` et son test de PILIQI : 7 contrôles de `etablissements` (`nom_non_vide`, `code_forme`, `siret_forme`, `code_postal_forme`, `code_commune_forme`, `ville_non_vide`, `mentions_non_vides`), `users_nom_non_vide`, 5 déclencheurs de `etablissements` (`siret_du_siren`, `delais_relance_forme`, `ferme_en_lecture_seule`, `cede_ne_se_rouvre_pas`, `adresse_du_repertoire`), `users_administrateur_avec_une_portee` et `affectations_portee_de_l_administrateur` (différés à la fin de la transaction, nouveaux dans le moteur), `affectations_dans_un_etablissement_ouvert`, `autorisations_societe_parametres_avec_tous` ; le délai de paiement va de 0 à 60 jours (`etablissements_delai_paiement_jours_de_0_a_60`) ; `journal_audit_auteur_de_la_societe_ou_de_son_cabinet` garde la clé simple `journal_audit.auteur_id`.
    - Clés vers `users` : les 4 clés simples des tables en service deviennent composées (`periodes_activite.ouverte_par` et `fermee_par`, `actions_traitees.user_id`, `actions_traitees_de_la_societe.user_id`) ; `periodes_activite` et `actions_traitees` portent `societe_id` ; chacune a ses tests, sa ligne de `cahier/6` et son contrôle de `app:verifier-isolation`. `generer_schema.py` refuse désormais toute clé simple entre tables d'une société ou d'un établissement, hors l'ancre et les 14 clés simples vers `users` que `cahier/2` déclare avec leur raison et leur déclencheur nommé (plan, 1.3) ; `cahier/2` corrige celles des tables des modules suivants. `tests/base/cles-de-la-societe.test.js` (31 tests), généré depuis `SCHEMA`, éprouve chaque clé en service contre la base.
    - `cahier/6` : 158 lignes (partie 1, 124 ; partie 2, 25 ; partie 6, 4 ; partie 12, 5) ; natures : métier 3, précontrôle 31, désignation 22, référence lue 30, valeur du code 15, préparée par le geste 6, figée 3, jamais supprimée 20, hors du module 25, référentiel 3. Sections nouvelles « Contrôles hors de la base » (29 clés) et « Tenues par le type de leur colonne » (`adresse_invalide`) ; une ligne de « Ce que la maquette ne prouve pas » pour le contrôle général des clés de PILIQI ; reportés au module 2 : `refus.societe.pas_active`, `sirets_etablissements_siret_reserve`.
    - `verifier.py` : C6 classe chaque clé `refus.*` et `page.*` du catalogue exactement une fois ; C11 vérifie les deux sections nouvelles, que chaque test cité existe sous son nom exact (le gabarit « scénario : ${nom} » et les gabarits sans lettre ne valent plus motif) et que la ligne de chaque clé éprouvée cite son test.
    - `gestes.test.js` : 14 scénarios pour les réactions qui n'avaient pas de test du geste (rôle, nomination, portée de l'administrateur, ce que les gestes écrivent) et 3 tests de saisie forgée (motif de fermeture, case, autorisation de société).
    - Plan : 1.3, 1.4, 1.5, 1.9, 1.16, 1.17, 1.19, module 1, et les listes des déclencheurs nommés des modules 10, 11, 13, 15, 16 et 17.
    - Preuves : mutations des 17 règles, du délai, de la garde du journal et du différé (20, toutes tuées), du générateur (A, 8 tuées), du test des clés (B, 6 détectées), des gestes (12 tuées) et de C6 et C11 (13 tuées). Tests Node : 2461 avant, 2700 après, tous verts ; `run-all.sh` : « TOUT EST VERT ». Rapport : `rapport-ecarts.md` du coordinateur.

Questions de l'agent de la correction du second contrôle, tranchées par le coordinateur (08/12/2026) : la règle C7 qui interdit `moteur` aux fichiers des gestes est gardée ; une liste d'uuid d'une valeur json omet les uuid invisibles, sans en dire le nombre ; les contrôles de l'auteur, dans `cible`, passent avant ceux des données ; `Session` reste public, C7 interdisant aux écrans de le nommer ; les noms `top`, `parent`, `frames` et `opener` restent interdits aux écrans ; la garde de l'enveloppe de LP-16 est gardée, en défense en profondeur. Un dernier contrôle indépendant, court, suit.
