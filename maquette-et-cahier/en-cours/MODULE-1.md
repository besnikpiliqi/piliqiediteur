# En cours : module 1 de la base dans le navigateur (socle)

Plan : `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, sections 1.3 et 2.0, et « Module 1 · Socle ». Une session qui reprend lit ce fichier, puis la ligne « Où j'en suis », puis la section du plan de l'étape en cours.

**Où j'en suis** : 1a faite, rien de commité (le coordinateur commite). `cahier/2` nettoyé pour les 19 tables ; `maquette/outils/generer_schema.py` écrit (212 tables lues, 196 hors partie 18, 189 générées) ; `maquette/demo/base/schema.js` généré ; C1 branché en tête de `maquette/demo/build.py`, la page reconstruite identique octet pour octet à celle d'avant ; `run-all.sh` aux mêmes comptes qu'avant. Prochaine étape : 1b, en commençant par `base/sql.js`.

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

- [ ] `base/sql.js` (`SqlPredicat.compiler`), `base/moteur.js`, `base/declencheurs.js` et `base/declencheurs/p01.js` (onze déclencheurs nommés : les dix du plan et `etablissements_activites_gardees_par_les_autorisations`, ajouté en 1a pour qu'une activité décochée ne laisse aucune autorisation sans objet), `p02.js` à `p16.js` vides.
- [ ] `generer_schema.py` appelle Node pour compiler chaque prédicat (contraintes et unicités partielles) par `SqlPredicat.compiler`, à la place de la liste blanche de mots de 1a, dans la génération et dans C1.
- [ ] Fichiers de cas `tests/base/cas/<table>.js` des 19 tables et tests Node de 1.17.

### 1c · Session et serveur

- [ ] `base/session.js`, `base/lire.js`, `base/autorisations.js`, `base/serveur.js`, `base/persistance.js`, `base/onglets.js`.
- [ ] Lectures permises LP-01 et LP-16, et leurs tests.

### 1d · Vérifications et écrans

- [ ] `verifier.py` (C1 à C15), marquage `affichage` ou `ecrit` des fonctions, `fictif/m01.js`.
- [ ] Rebranchement des écrans du module (1.18) et tests en navigateur.

### Fin du module

- [ ] Revue indépendante et ses corrections.
- [ ] `cahier/6` (naissance du fichier), `cahier/3`, `cahier/5`.
