# Rebranchement du module 1 : rapport final

Dossier de travail : `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/` (branche `claude/sauvegarde-maquette-cahier`, rien de commité ni de poussé). Captures : `/tmp/claude-0/s/776445562285/scratchpad/rebranchement-module-1/img/`.

## Résultat
- `bash maquette/run-all.sh` : « TOUT EST VERT » (code 0). `python3 -B maquette/demo/build.py` (C0 à C15) et `--publique` passent. Tests de la base : 2462 réussis, 0 échec (2459 avant, 3 cas de plus pour `etablissement.creer`).
- Aucun `__pycache__` laissé dans `maquette/outils/`.

## Couche identité et session
- `demo/app-session.js` (nouveau) : `AUTEURS` (nom, initiales et espace des auteurs que les données encore dans S citent par la clé d'aujourd'hui), `qui()` (compte connecté lu dans la base par `Lire`), `personne()`, `perimetre()`, `estSociete()`, `estProprietaire()`, `lesPersonnesDeLaSociete()`, `lesEtablissementsDeLaBase(d)`, `relier(S)` (`S.per` devient un accesseur en lecture seule), `Pont` (`compteDe`, `regarder`).
- Supprimés : `PER`, `CROLE` (devenu `DROITS_HERITES`), `scope()` (devenu `perimetre()`), `isSoc` (devenu `estSociete()`), `A.who` et le `<select>` « Qui regarde » (remplacés par la fenêtre de `demo/demonstration.js`, lue par `Demonstration.comptes()`), `membres()` / `droitsEtab()` pour les écrans du module, `nouvelIdentifiant()`.
- Distributeur réel (`app-ui.js`, `lancer`/`distribuer`) : un gestionnaire marqué d'un geste du catalogue prépare `{ donnees, jeton?, alerte?, apres?, confirmer? }`, le serveur traite, le refus s'affiche en alerte claire (dans la zone `alerte` de la fenêtre, sinon en alerte générale), la confirmation vient du catalogue, l'écran se réaffiche ; `body[data-occupe]` pendant un geste en vol. `A.as`, `A.tourgo`, `A.resetok` sont des gestes `connexion.demonstration`.
- Comptes du cabinet (Claire D., Paul R., Inès B., Sarah V., Marc L.) ajoutés comme comptes de la base (`fictif/m01.js`) pour que « Voir comme » ouvre leur espace : écart au plan (module 13), à confirmer.
- `outils/verifier.py` : C7 permet `Demonstration.compteDe` et `Demonstration.reinitialiser` (lignes 474 et 512) ; `outils/introspection.js` et `tests/base/messages.test.js` : C6 lit aussi `demonstration.js` et les `app-*.js`. Rien d'autre dans `verifier.py` (C11 n'est pas touché).
- Catalogue (`messages-fr.json`) : deux clés ajoutées, `demonstration.qui_regarde.titre` et `demonstration.qui_regarde.maintenant`.

## Écrans rebranchés (tous lus dans la base du compte choisi dans « Qui regarde », lignes désignées par uuid)
- Établissements : liste (4 chiffres, filtres statut et territoire, recherche, menu « ⋯ », cartes), création en quatre étapes (Sirene ou « Saisir un NIC », nom et code proposés, activités, « Je vends moi-même ici »), fiche (Répertoire Sirene en lecture seule, nom, code, e-mail, téléphone, activités, « Votre vente »), retrait d'activité (fenêtre qui dit les autorisations d'articles retirées), fermer, rouvrir.
- « Équipe de l'établissement » : carte du propriétaire avec « Je vends moi-même ici », cartes de l'équipe (17 sur 51, 8 sur 51, « Tous les droits ici »), filtres, recherche, panneau « Rôle et autorisations » (cases lues au référentiel, modèles, cases du propriétaire figées pour un responsable), créer un compte (jeton, identifiant remis une fois), nommer responsable, redonner l'accès, suspendre, réactiver, retirer, réintégrer.
- Comptes, fiche d'un compte, création d'un administrateur (jeton), Journal d'audit et son entrée.
- Fenêtre « Qui regarde » : `Demonstration.comptes()`, jamais d'identifiant ni d'état du mot de passe.
- Une société sans dossier d'aujourd'hui (la boulangerie de L. Marchand) : tableau de bord, Comptes, Établissements, Journal d'audit lus dans la base, `pasOuverte` pour le reste (`app-m1.js`, `societeSansDossierM1`).

## Lectures et gestes
- « Saisir un NIC » (tuile de l'étape 1, `app-m1.js`) : la tuile ouvre les champs NIC, code postal, adresse (facultative) et ville, à côté de « Nom et code » ; `etablissement.creer` reçoit alors `diffusion_partielle: true` sans code de commune ni code d'activité, le territoire de l'étape 2 et du récapitulatif se lit au code postal, la ville reste telle qu'elle a été tapée et l'établissement n'est pas vérifié au répertoire. Appuyé par la règle de `societe-et-etablissements.md` (« la saisie du NIC reste possible » ; établissement en diffusion partielle : NIC saisi à la main, adresse tapée). Refus testés : SIRET invalide (« Ce SIRET n'est pas valide. »), SIRET déjà pris (« Un établissement de la société a déjà ce SIRET. ») ; « SIRET hors du SIREN » n'est pas atteignable par cet écran (le SIRET s'écrit toujours du SIREN de la société), la règle reste testée dans `tests/base/gestes.test.js`. Les messages de validation de l'assistant (« Saisissez le NIC à cinq chiffres… », « Choisissez l'établissement… ») sont des textes d'écran, pas des clés du catalogue, comme les autres de l'assistant (les ajouter au catalogue ferait échouer C6, clés jamais utilisées par un geste).
- Lectures : `Lire.ici` / `Lire.parUuid` sur `etablissements`, `users`, `affectations`, `autorisations_affectations`, `referentiel_autorisations_etablissement`, `journal_audit` ; `LP.adminEtablissementsEtMembres` ; `Autorisations`. Aucune lecture contournée (C7 passe).
- Gestes : `connexion.demonstration`, `compte.creer` (jeton), `compte.modifier`, `compte.redonner_acces`, `compte.nommer_responsable`, `compte.suspendre`, `compte.reactiver`, `compte.retirer`, `compte.reintegrer`, `autorisations.cocher`, `administrateur.creer` (jeton), `etablissement.creer`, `.activites`, `.proprietaire_vend`, `.fermer`, `.rouvrir`. Le distributeur (`app-ui.js`) affiche un refus dans la zone d'alerte de la fenêtre (`alerte`), sinon en alerte générale.
- `etablissement.creer` (`base/gestes/m01.js`) garde maintenant l'e-mail, la date de vérification Sirene et le code d'activité du répertoire (`codeDActiviteDuRepertoire`), avec trois cas dans `tests/base/gestes.test.js`.

## Catalogue, données fictives
- Catalogue : C1 (décocher « Je vends moi-même ici » caisse ouverte) n'a aucune règle dans la base (`gestes/m01.js` : pas de table de caisse ouverte avant le module des caisses) et C3 (activité gardée par ses documents) a son déclencheur `etablissements_activite_gardee_par_ses_documents`, classé `hors_module` dans `verifier.py` (ligne 94) : aucun document n'existe au module 1. Le texte de chacun, ajouté sans geste qui le lève, ferait échouer C6 (clé définie et jamais utilisée) : ils s'écrivent avec le module qui les met en service. Les écrans C1 et C3 des images ne sont donc pas atteignables par un geste ; le retrait d'activité, lui, est confirmé par sa fenêtre.
- `fictif/m01.js` : cas C5 (L. Ferrand), 5 comptes du cabinet comme comptes de la base ; `numeros-fictifs.json` : Cave Ferrand …00038 et Cayenne …00053 ; `demo/demonstration.js` : sélecteur, arrivée sur C. Ferrand.

## Tests ajoutés
- `tests/etablissements.js` : 69 vérifications (création, « Saisir un NIC » avec ses deux refus, activités, retrait, fermer/rouvrir, refus C2 à C5, isolation de M. Joseph, zéro appel de chaque geste d'affichage).
- `tests/comptes.js` : 63 (Comptes, fiche, Équipe, panneau, rôle, création, nommer, accès, statuts, « Je vends moi-même ici », administrateur, audit, isolation).
- `tests/qui-regarde.js` : 191 (chaque compte actif ouvre son espace avec son menu ; sur l'accueil, Comptes et Équipe de sa portée, jamais d'identifiant, et l'état du mot de passe n'est lu que par le propriétaire et les responsables, d'après le plan ; `comptes()` a neuf champs ; une étape ouvre chaque entrée du menu de la société sans dossier, une fiche d'établissement et une fiche de compte).
- `tests/m1-outils.js` : outils communs. Les quatre tests sont comptés dans `ECHECS` de `run-all.sh`.

## Compteurs, avant et après
| Test | Avant | Après |
|---|---|---|
| Tests de la base (`tests/base`) | 2459 (dont 1 en échec) | 2462, 0 échec |
| `tests/etablissements.js` | n'existait pas | 69 |
| `tests/comptes.js` | n'existait pas | 63 |
| `tests/qui-regarde.js` | n'existait pas | 191 |
| `tests/auts.js` | tiroir de 47 cases | 27 |
| `tests/etab-flows.js` | 66 | 71 |
| `tests/contraste.js` | 30 mesures, 3 échecs | 48 mesures, 0 échec |
| Décompte de C9 (`verifier.test.js`) | 23 / 10 / 10 | 27 / 10 / 14 / 1 / 2 (écouter, affichage, aiguillage, écrit, nom) |

## Tests existants modifiés (raison)
- Les 39 fichiers migrés (`bulle.js`, `cab-*.js`, `charges-*.js`, `chk.js`, `clients.js`, `dash.js`, `dbg.js`, `dec-visible.js`, `discover.js`, `etab-mobile.js`, `etab-routes.js`, `flows.js`, `hidden-actions.js`, `largeurs.js`, `listes.js`, `m-new.js`, `newcli.js`, `occasion.js`, `retour.js`, `routes.js`, `shots*.js`, `soc-mobile.js`, `totaux.js`, `tourcount.js`, …) : ils fixaient la personne par `S.per = …` ou la lisaient dans `PER`, et la personne vient maintenant de la base (plan 1.18) ; chacun passe par `await Pont.regarder(cle)` pour changer de personne et par `qui()` / `personne()` pour la lire. Aucune vérification n'est retirée.
- `tests/base/donnees-fictives.test.js` : 26 comptes passent à 31 (les cinq comptes du cabinet ajoutés à `fictif/m01.js`).
- `tests/marques.js` : attend la marque `connexion.demonstration` à la place de l'ancien `A.who`.
- `tests/cab-flows.js` : le `<select>` « Qui regarde » n'existe plus, la personne se change par `Pont.regarder`.
- `tests/publique.js` : le rôle d'un compte se lit dans `role_etablissement` et la vue est asynchrone (`Pont.regarder`).
- `tests/vente-form.js` : `scope()` devient `perimetre()`.
- `tests/base/messages.test.js` et `outils/introspection.js` : C6 lit aussi `demonstration.js` et les `app-*.js`, où s'écrivent les gestes d'écran.
- `demo/app-etab.js` : appelle `pgEquipe(r)` (la signature n'a plus de second argument) ; `demo/app-real3.js` : `etabFiche` accepte une société sans fiche (`{ etabs: {}, principal: null }`) ; `demo/app-fin2.js` : `sideSocProp` gagne le groupe « La société » (Comptes, Établissements, Journal d'audit).
- `tests/soc-flows.js` : sections 1 et 2 (assistant et fermer/rouvrir) et 3 à 5 (création d'un compte, mot de passe choisi, identifiants cachés) réécrites pour les nouveaux écrans ; les gestes d'avant (`memcree`, `nomgarde`, `memident`) n'existent plus (plan 1.18). Retirés avec leur raison : « nomination gardée » (aucun écran dans les images) et « audit de l'affichage d'un identifiant » (la base n'expose aucun identifiant).
- `tests/livre.js` : `creerEtab` passe par `serveur('etablissement.creer', …)` au lieu d'injecter `S.etabx` (supprimé).
- `tests/auts.js` : réécrit (27 vérifications) pour le panneau « Rôle et autorisations » (51 ou 52 cases lues à la base, modèles, cases du propriétaire, refus forcé « jamais_au_vendeur ») ; l'ancien tiroir de 47 cases n'existe plus.
- `tests/etab-flows.js` : l'étape « équipe » clique `m1comptenew` et `m1nommer` (anciens `eqcree`, `eqnom` supprimés).
- `tests/contraste.js` : `.tableau th` s'ajoute à `.fi-ta th` et la route du journal d'audit à la liste (la table de l'audit est la seule du module 1 ; sans cela l'en-tête n'était plus mesuré).
- `tests/base/verifier.test.js` : le décompte de C9 passe de 23/10/10 à 27/10/14 (quatre écouteurs `ecouter(… aiguillage …)` de plus dans `app-m1.js`).
- `debord.js` : `S.per = …` devient `await Pont.regarder(…)`.
- `demo/app-cabr2.js` : retour de `CAT_AUDIT`, `ORIGINES_AUDIT`, `valeursLisibles`, que le journal d'audit du cabinet (module 13) lit encore.

## Écarts restants avec les images
- L'identifiant de connexion (« # 46091825 », champ « Nom ou identifiant ») : la base ne le rend à aucun écran ; non affiché.
- « Fermé le 24/10/2027 » sur une carte fermée : aucune colonne de date de fermeture ; non affichée.
- Ordre des cartes (principal puis code), icônes de quatre activités, case cochée en rond dans les tuiles d'activités, étiquette « proposé » du menu « Avec votre cabinet ».
- Contraste : `tests/contraste.js` mesure maintenant 48 valeurs (en plus du bandeau, les pastilles et les textes du module 1 sur Établissements et Équipe, clair et sombre) : toutes au moins 4,5 : 1. `.bell` et `.fi-desc` sont définies (`app6.css`) ; `.aut-diff` et 87 règles `.aut-*` de l'ancien tiroir sont supprimées (`app4.css`, `app6.css`).
- Le nom proposé est celui de l'enseigne (« Cave Ferrand »), pas « Cave Ferrand · Terreaux », et la commune « Lyon », pas « Lyon 1er » (le répertoire fictif ne les distingue pas).
- Le panneau « Rôle et autorisations » reprend les groupes des images (Dans tout établissement, Revente d'articles, Vente, Réservées au propriétaire), les comptes par domaine et par groupe, l'écart avec le modèle et « Revenir au modèle » (sans appel au serveur) ; les libellés des cases sont ceux de la base (« Voir (les siennes) »), plus longs que ceux des images, et les domaines Clients, Devis, etc. n'ont pas les regroupements d'icônes des images (Produits et stock, Réglages).
- `compte.annuler_nomination` et `compte.garder_nomination` : aucun écran (images sans cette fenêtre ; ils vont avec le « À faire » du tableau de bord).
- `CLES_DE_S_MIGREES` et `MODULES_AUX_ECRANS_REBRANCHES` (`verifier.py`) restent vides : de nombreux écrans d'autres modules écrivent encore par `transition.<clé>`, que C9 refuserait.

## Questions
1. L'identifiant de connexion doit-il apparaître dans l'équipe (images) alors que la base ne l'expose pas ? Recommandation : une lecture permise au seul propriétaire, ou retirer l'identifiant des images.
2. Les comptes du cabinet sont des comptes de la base avant le module 13 : à confirmer.
3. Date de fermeture d'un établissement : ajouter une colonne `ferme_le` (cahier/2) ou lire le journal d'audit.
4. Où vit l'écran de `compte.annuler_nomination` / `compte.garder_nomination` ?
5. `membres()`, `MEMBRES0`, `droitsEtab()` restent un pont pour les écrans hors module 1.

6. « Saisir un NIC » contre la bulle « i » du répertoire (« un établissement fermé ou inconnu au répertoire est refusé », `societe-et-etablissements.md` ligne 40) : le geste `etablissement.creer` de la maquette ne lit pas le répertoire (il contrôle la clé de Luhn, le SIREN et l'unicité), donc il accepte un NIC tapé que le répertoire fictif ne connaît pas. Les règles disent aussi que la saisie du NIC reste possible pour la diffusion partielle. Je n'ai pas changé le geste. Recommandation : en production, `etablissement.creer` interroge le répertoire pour un NIC tapé et refuse un NIC inconnu ou fermé (il existe au répertoire même en diffusion partielle, seule son adresse est cachée) ; la bulle garde son texte (l'image la montre) et c'est le geste qui s'y conforme. À trancher avec le cahier 2 avant le lot.
7. Un code postal commençant par 98 s'affiche « Métropole » au récapitulatif d'un NIC saisi, alors que la base le refuse (`refus.etablissements.territoire_hors_de_piliqi`) : le refus arrive en alerte du catalogue à la création.

## Points à signaler
- `tests/base/verifier.test.js` (décompte de C9) : il change avec les écouteurs de `app-m1.js` et peut entrer en conflit avec l'autre agent qui travaille sur C11 de `verifier.py` ; la ligne à fusionner est `assert.deepEqual(decompte, { ecouter: 27, affichage: 10, aiguillage: 14, ecrit: 1, nom: 2 })`. `outils/verifier.py` n'est touché que par les deux lignes de C7 (474 et 512).
- Les sociétés de la maquette sans écran de société propre (J. Morel, S. Renaud, Dr A. K. et la boulangerie sans dossier) ouvrent Comptes, Établissements et Journal d'audit par la base (menu « La société » ajouté à `sideSocProp`) ; le reste de leurs écrans est celui d'avant.

## Fichiers modifiés (`git status --short`, sous `maquette-et-cahier/`)
```
 M en-cours/MODULE-1.md
 M maquette/debord.js
 M maquette/demo/app-auts.js
 M maquette/demo/app-cab.js
 M maquette/demo/app-cab2.js
 M maquette/demo/app-cabcli.js
 M maquette/demo/app-cabr.js
 M maquette/demo/app-cabr2.js
 M maquette/demo/app-compta.js
 M maquette/demo/app-core.js
 M maquette/demo/app-dash.js
 M maquette/demo/app-etab.js
 M maquette/demo/app-etab2.js
 M maquette/demo/app-fin.js
 M maquette/demo/app-fin2.js
 M maquette/demo/app-fin3.js
 M maquette/demo/app-fin4.js
 M maquette/demo/app-init.js
 M maquette/demo/app-livre.js
 M maquette/demo/app-occasion.js
 M maquette/demo/app-real.js
 M maquette/demo/app-real2.js
 M maquette/demo/app-real3.js
 M maquette/demo/app-real4.js
 M maquette/demo/app-soc.js
 M maquette/demo/app-ui.js
 M maquette/demo/app-vente.js
 M maquette/demo/app-zip.js
 M maquette/demo/app4.css
 M maquette/demo/app6.css
 M maquette/demo/base/gestes/m01.js
 M maquette/demo/build.py
 M maquette/demo/demonstration.js
 M maquette/demo/fictif/m01.js
 M maquette/demo/fictif/numeros-fictifs.json
 M maquette/demo/messages-fr.json
 M maquette/outils/introspection.js
 M maquette/outils/verifier.py
 M maquette/piliqi-demo-publique.html
 M maquette/piliqi-demo.html
 M maquette/run-all.sh
 M maquette/tests/auts.js
 M maquette/tests/base/donnees-fictives.test.js
 M maquette/tests/base/gestes.test.js
 M maquette/tests/base/messages.test.js
 M maquette/tests/base/verifier.test.js
 M maquette/tests/bulle.js
 M maquette/tests/cab-compta.js
 M maquette/tests/cab-flows.js
 M maquette/tests/cab-graph.js
 M maquette/tests/cab-liens.js
 M maquette/tests/cab-routes.js
 M maquette/tests/cab-shots.js
 M maquette/tests/charges-v7.js
 M maquette/tests/charges-validee.js
 M maquette/tests/chk.js
 M maquette/tests/clients.js
 M maquette/tests/contraste.js
 M maquette/tests/dash.js
 M maquette/tests/dbg.js
 M maquette/tests/dec-visible.js
 M maquette/tests/discover.js
 M maquette/tests/etab-flows.js
 M maquette/tests/etab-mobile.js
 M maquette/tests/etab-routes.js
 M maquette/tests/flows.js
 M maquette/tests/hidden-actions.js
 M maquette/tests/largeurs.js
 M maquette/tests/listes.js
 M maquette/tests/livre.js
 M maquette/tests/m-new.js
 M maquette/tests/marques.js
 M maquette/tests/newcli.js
 M maquette/tests/occasion.js
 M maquette/tests/publique.js
 M maquette/tests/retour.js
 M maquette/tests/routes.js
 M maquette/tests/shots-style.js
 M maquette/tests/shots-v.js
 M maquette/tests/shots.js
 M maquette/tests/soc-flows.js
 M maquette/tests/soc-mobile.js
 M maquette/tests/totaux.js
 M maquette/tests/tourcount.js
 M maquette/tests/vente-form.js
?? maquette/demo/app-m1.css
?? maquette/demo/app-m1.js
?? maquette/demo/app-session.js
?? maquette/tests/comptes.js
?? maquette/tests/etablissements.js
?? maquette/tests/m1-outils.js
?? maquette/tests/qui-regarde.js
```
