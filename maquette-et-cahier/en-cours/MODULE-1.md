# En cours : module 1 de la base dans le navigateur (socle)

Plan : `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, sections 1.3 et 2.0, et « Module 1 · Socle ». Une session qui reprend lit ce fichier, puis la ligne « Où j'en suis », puis la section du plan de l'étape en cours.

**Où j'en suis** : 1a, 1b et 1c faites et commitées. 1c : `maquette/demo/base/empreinte.js`, `numeros.js`, `referentiels.js`, `session.js`, `lire.js`, `lectures-permises.js` (LP-01, LP-16), `autorisations.js`, `messages.js`, `gestes.js`, `gestes/m01.js`, `serveur.js`, `persistance.js`, `onglets.js` et `demo/messages-fr.json` ; `tests/base/charger.js` charge toute la page, `plateau.js` (monde complété, sessions des types de compte), `faux-navigateur.js` (faux IndexedDB, BroadcastChannel, document), `attendus/` (matrice des gestes, isolation) et dix fichiers de tests de 1c (gestes, isolation, jetons, lectures permises, session, serveur, persistance et deux onglets, empreinte, référentiels, catalogue) : 1917 tests verts par `node --test 'tests/base/*.test.js'` (739 de 1b, 1178 de 1c). `cahier/2` inchangé en 1c. Page de la maquette identique à celle de la tête (`cmp`) ; `run-all.sh` : journal identique (hors les lignes de `time`). Prochaine étape : 1d.

**1d sans les écrans : faite, non commitée** (08/12/2026) : voir la section 1d ci-dessous ; 2006 tests Node verts (`node --test 'tests/base/*.test.js'`), `run-all.sh` réécrit. Reste pour 1d : le rebranchement des écrans du module (1.18) et ses tests en navigateur.

## Étapes

### 1a · Nettoyage de `cahier/2`, générateur, schéma

- [x] `maquette/outils/generer_schema.py` écrit, lancé sur `cahier/2` tel quel pour relever tout ce qui l'arrête.
- [x] Nettoyage de `cahier/2` pour les 19 tables du module (liste « Nettoyage » du module 1, étape 2 de 2.0) et en-tête du fichier, RG-BD-06, RG-BD-07, écarts, index, « Tables connues », « Contrôles par table ».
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
- [ ] Rebranchement des écrans du module (1.18) et tests en navigateur.

### Fin du module

- [ ] Revue indépendante et ses corrections.
- [ ] `cahier/6` (naissance du fichier), `cahier/3`, `cahier/5`.
