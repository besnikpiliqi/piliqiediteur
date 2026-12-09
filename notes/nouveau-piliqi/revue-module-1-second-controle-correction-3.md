# Second contrôle de la correction 3 du module 1

Copie : `/tmp/claude-0/s/776445562285/scratchpad/controle-correction-3/copie`, détachée au commit `8a9dfbb7`.
La correction elle-même est le commit `f0c5c40d` : 30 fichiers, 2092 lignes ajoutées, 617 retirées, comme son rapport le dit.
Depuis, `demo/base` n'a changé que de 6 lignes (`schema.js`, `sql.js`).

Aucun commit. Aucune commande git qui écrit, hors `git checkout -- <fichier>` après chaque mutation.
Ni `CLAUDE.md` ni `.claude/rules/` n'ont changé.
Après chaque mutation, `git status --short` était vide.

Sondes et sorties : `/tmp/claude-0/s/776445562285/scratchpad/controle-correction-3/sondes/`.
Chaque sonde porte le nom `nX-….js`, avec sa sortie dans `nX-….out`.
Une sonde se lance par `node <sonde> <copie>/maquette-et-cahier/maquette`.

Mutations essayées sur la copie, chacune défaite ensuite par `git checkout -- <fichier>`, puis vérifiée par `git status` :
- M1 : une garde écrit par `serveur(...)`. Fichier : `m01.js`.
- M2 et M2' : une garde écrit plus tard, par le moteur pris sous un nom calculé. Fichier : `m01.js`.
- M3 : une garde lève une `ErreurTechnique`. Fichier : `m01.js`.
- mut2 du second contrôle. Fichier : `m01.js`.
- `D7-type`. Fichier : `m01.js`.
- `D7-ecran`. Fichier : `app-m1.js`.

La page construite (`piliqi-demo.html`) a été remise de même après chaque mutation.

## 1. Bilan des huit points

| Point | État |
| --- | --- |
| 1. F2 et D1, répertoire et adresse | Fermé pour la création et la modification. Reste ouvert, en mineur : la réouverture accepte en silence un champ `repertoire` forgé (défaut 3). Panne du répertoire : refus sûr, mais message générique (doute). |
| 2. Ordre des contrôles | Fermé pour l'autorisation, la forme du SIRET, le SIREN, le SIRET pris ou réservé, le nom, la forme du code et le mot de passe (zéro lecture). Reste ouvert, en mineur : un code déjà pris et un e-mail mal formé ne se refusent qu'après la lecture du répertoire, et leur message dépend du répertoire (défaut 1). |
| 3. D2, D3, D5 : ce que les écrans lisent | Fermé. |
| 4. D6, gardes en lecture seule | Fermé pour une écriture par la transaction reçue, par un objet partagé (lignes gelées) et par `serveur` (tué par les tests en navigateur). Reste ouvert, en mineur : une écriture différée qui contourne C7 survit à tous les tests (défaut 4). Une erreur technique dans une garde n'est ni un refus silencieux, ni un geste caché : l'écran dit « Écran indisponible ». |
| 5. D7 | Le comportement est juste : montré ⇔ accepté pour toutes les sessions, aucun écart. Le mutant `D7-type` est bien équivalent. Le mutant `D7-ecran` ne l'est pas : un état atteint par le serveur public, puis un clic du menu, le distingue, et aucun test ne le tue (défaut 5, mineur). |
| 6. D4, diffusion partielle simulée | Reste ouvert, en mineur : les catégories juridiques 2xxx gardent leur enseigne, contre la source INSEE (défaut 6). |
| 7. D8, messages du compte d'avant | Fermé pour « Qui regarde », le parcours guidé et « Réinitialiser » depuis un autre compte. Reste ouvert, en mineur, sur deux chemins (défaut 2). |
| 8. Isolation | Fermé pour chaque geste de la correction : création, réouverture, modification, liste du répertoire, gardes. Aucun refus ni aucun compteur ne distingue un établissement ou une société hors de la portée d'un uuid absent (`i1-oracle`, `n1`, `n2`, `n7`, `n13`). |

Aucune faille trouvée. Six défauts mineurs, chacun prouvé ci-dessous.

## 2. Défauts

### Défaut 1 (mineur) : un code déjà pris et un e-mail mal formé passent la lecture du répertoire

Fichier : `maquette/demo/base/gestes/m01.js`.
- l. 1378, `controlerLaCreation` : contrôle la forme du code (`codeDEtablissement`), jamais son unicité ; il ne regarde pas l'e-mail.
- l. 1465 : l'e-mail est contrôlé dans l'action seulement, après la lecture.
- L'unicité du code est celle de la base (`etablissements_societe_id_code_unique`), à l'écriture.

Le test `tests/base/gestes.test.js` l. 1194 fige ce comportement : « code déjà pris » y lit le répertoire une fois.

Preuve : sonde `n1-ordre-creation.js`, sortie `n1-ordre-creation.out`.
```
[P@societe] code déjà pris (A1), SIRET inconnu : "refus.etablissements.siret_inconnu_au_repertoire" | lectures +1 | journal +0
[P@societe] code déjà pris (A1), SIRET A3 actif : "refus.etablissements.etablissements_societe_id_code_unique" | lectures +1 | journal +0
[P@societe] email invalide, SIRET inconnu : "refus.etablissements.siret_inconnu_au_repertoire" | lectures +1 | journal +0
[P@societe] email invalide, SIRET A3 : "refus.etablissements.email_invalide" | lectures +1 | journal +0
[P@societe] email invalide, SIRET fermé : "refus.etablissements.siret_ferme_au_repertoire" | lectures +1 | journal +0
```
Une demande refusée pour un motif propre à PILIQI lit donc le répertoire. Son message dépend en plus de la réponse du répertoire.
Il n'y a pas de fuite hors de la société : le code n'est unique que dans la société.

Les autres contrôles passent bien avant la lecture, avec `lectures +0`. Ils sont listés en § 3.

Correction proposée :
- dans `controlerLaCreation`, refuser le code déjà pris dans la société (même message que l'unicité, lu par `tx.lire` sur la société de l'auteur) ;
- y refuser aussi l'e-mail mal formé (`valeurDuChamp('email', …)`), avant la lecture ;
- retourner l'attente de `gestes.test.js` l. 1194 : zéro lecture ;
- ajouter « e-mail invalide » aux refus sans lecture.

### Défaut 2 (mineur) : D8, deux chemins gardent un message du compte d'avant

Fichiers :
- `maquette/demo/app-ui.js` l. 212 à 215 (`messagesDuCompteQuiRegarde`, qui ne compare que `qui().cle`) ;
- `app-ui.js` l. 420 (`A.resetok`) ;
- `app-cab2.js` l. 195 et 204, et `app-fin3.js` l. 547 et 556 (`setTimeout(() => finishEdi(d), 1500)`, puis `toast('Accusé de réception de la DGFiP reçu')`).

Preuve : sonde Playwright `n6-messages-d8.js`, sortie `n6-messages-d8.out`.
```
1. Réinitialiser alors que C. Ferrand regarde : #toasts = ["Message de C. Ferrand d’avant la remise : FDF","La démonstration est remise à zéro : elle repart des données d’exemple."]
2. préparation : Paul R. sur la TVA de novembre du dossier 0427, bouton « Télétransmettre » montré : true
2. juste après le passage à C. Ferrand : #toasts = []
2. 1,8 s plus tard, C. Ferrand regarde toujours : #toasts = ["Accusé de réception de la DGFiP reçu"]
```

Pour aller vite, la sonde met directement `S.tva['0427']['2027-11']` à l'état `okc` (accord du client reçu). Elle saute ainsi l'envoi au client et son accord, qui ne font pas partie du chemin à prouver. Le reste passe par des clics ordinaires : « Télétransmettre », puis le changement de compte.

Premier chemin : « Réinitialiser » vide la base et ouvre une session neuve.
- Quand C. Ferrand regarde déjà, la clé ne change pas, et le message d'avant la remise reste à côté de la confirmation.
- `tests/qui-regarde.js` l. 175 à 184 ne lance « Réinitialiser » que depuis un autre compte.

Second chemin : un message différé du compte d'avant.
- Paul R. clique « Télétransmettre », puis « Qui regarde » passe à C. Ferrand.
- 1,5 s après, l'accusé de réception de Paul R. s'affiche chez C. Ferrand.
- La consigne demande ce cas (« une notification arrivée pendant le changement »).
- `app-init.js` l. 26 ouvre un chemin de la même famille, que je n'ai pas sondé : au rechargement, il appelle `finishEdi` après 800 ms, quel que soit le compte connecté.

Correction proposée :
- retenir l'identité de la session (`Session.courante()`, compte et instant de connexion), pas la seule clé de la personne, pour que « Réinitialiser » vide aussi `#toasts` ;
- faire porter à un message différé le compte qui l'a déclenché, et ne pas l'afficher quand ce compte ne regarde plus ;
- ajouter les deux cas à `tests/qui-regarde.js`.

### Défaut 3 (mineur) : `etablissement.rouvrir` accepte en silence un champ forgé

Fichier : `maquette/demo/base/gestes/m01.js` l. 1793 (`controlerLaReouverture`) et l. 1801 à 1826. Aucun contrôle des champs inconnus.
`etablissement.fermer` ne contrôle pas les siens non plus : la réouverture fait comme son voisin.
Le rapport de la correction ne dit pas que la réouverture refuse une entrée forgée : son D5 ne vise que la création, comme la phrase du plan qui la nomme.
Mais la règle qu'il propose (§ 7) vaut pour tout geste : « aucune entrée du répertoire ne se reçoit de l'écran ». La réouverture ne la tient pas.

Preuve : sonde `n2-reouverture.js`, sortie `n2-reouverture.out`.
```
[P@societe] champ repertoire forgé, répertoire actif : PERMIS | lectures +1 | journal +1 | traces +0 | A1 {"statut":"actif","territoire":"metropole",…}
[P@societe] champ inconnu « statut » : PERMIS | lectures +1 | journal +1 | traces +0 | A1 {"statut":"actif","territoire":"metropole",…}
[P@societe] champ repertoire forgé (actif) alors que le répertoire dit fermé : "refus.etablissements.siret_ferme_au_repertoire" | …
```
Le champ forgé est ignoré : rien de ce qu'il contient n'est écrit, et le répertoire décide quand même. Le défaut n'a donc aucun effet sur les données.
La règle n'est donc pas tenue : la réouverture reçoit l'entrée forgée, puis l'ignore.

Correction proposée :
- dans `controlerLaReouverture`, refuser tout champ autre que `etablissement` et `mot_de_passe` (`ErreurTechnique`, motif `saisie`), avant la lecture ;
- ajouter le cas D5 de la réouverture à `gestes.test.js`, sans lecture du répertoire.

### Défaut 4 (mineur) : D6, une écriture différée d'une garde échappe à tous les tests

Fichiers :
- `maquette/tests/base/gestes-des-ecrans.test.js` l. 420. Le test de l'empreinte est synchrone : il compare l'empreinte aussitôt après chaque appel, sans attendre.
- `maquette/outils/verifier.py` l. 560 à 562. C7 n'interdit aux fichiers des gestes que le mot `moteur`, en texte.

Les mutations essayées :
- M1 : la garde de `etablissement.fermer` appelle `serveur('etablissement.modifier', …)`.
  - Les 2833 tests de la base passent.
  - `tests/etablissements.js` le tue (« filtre « Fermés » : zéro appel au serveur », 6 échecs).
- M2' : la même garde fait `if (etablissement.statut === 'actif') { Promise.resolve().then(() => __base['mo' + 'teur']().transaction((t) => { t.modifier('etablissements', etablissement.id, { telephone: '0400000000' }); })); }`.
  - La construction passe : C7 ne voit pas le nom calculé.
  - Les 2833 tests de la base passent.
  - `tests/etablissements.js`, `tests/gestes-montres.js` et `tests/comptes.js` passent (code 0).
  - Le mutant survit.
- M2, la même écriture sans le filtre `actif`, est tué par hasard : l'écriture sur un établissement fermé lève un refus de déclencheur hors du test.

Effet de M2', preuve par la sonde `m2p-effet.js`, sortie `m2p-effet.out`. Afficher la liste des établissements change le téléphone de LYO, FDF, MAR et SPM, sans aucun appel au serveur :
```
avant : … LYO:04 65 71 00 09 FDF:05 36 49 00 10 MAR:05 36 49 00 11 …
après l’affichage de la liste : … LYO:0400000000 FDF:0400000000 MAR:0400000000 GUS:05 36 49 00 12 SPM:0400000000 …
appels au serveur pendant l’affichage (hors connexion) : ["connexion.demonstration"]
```
Il faut un contournement voulu de C7 (`__base['mo' + 'teur']`) : c'est une faiblesse de la défense en profondeur, pas une faille.

Correction proposée :
- dans le test de l'empreinte, rendre le test asynchrone et attendre la file des tâches (`await new Promise(setImmediate)`) avant la comparaison finale ;
- dans les tests en navigateur, faire contrôler par `sansAppel` aussi une version du moteur, qui avance à chaque écriture validée : un geste d'affichage n'écrit rien, même en différé ;
- étendre C7 des gestes à `__base[` (accès calculé).

### Défaut 5 (mineur) : `D7-ecran` n'est pas un mutant équivalent

La correction affirme (son rapport, § 2 D7 et § 10) : « Aucun état atteignable ne les distingue ».
Un état les distingue pourtant. Il s'atteint par le serveur public, pas encore par un geste d'un écran.
- `espace.ouvrir` est un vrai geste du catalogue (`m01.js` l. 303) : aucun écran ne l'appelle encore, mais un module suivant le branchera.
- Le propriétaire ouvre le panneau de LYO par `serveur('espace.ouvrir', …)`, appelé une fois.
- Un clic ordinaire sur « Comptes » du menu latéral affiche ensuite la page Comptes. `app-real.js` l. 274 à 291 et `app-m1.js` l. 770 ne regardent pas l'espace de la session.
- Le code (`app-m1.js` l. 679) ne montre pas « Créer un administrateur » : `gestesDeLaSociete()` est vide dans cet espace.
- Le mutant (`p.role === 'prop'`) le montre, et le serveur le refuse.

Preuve : sonde `n10b-d7-ecran-par-un-clic.js`, lancée sur la copie, puis sous le mutant de `correction-3/mutations/mutants.py`. Sorties `n10b-d7-ecran-par-un-clic.out` et `n10b-d7-ecran-par-un-clic-mutant.out`.
La page Comptes s'atteint par `t.aller`. Ensuite : un seul appel au serveur, puis le clic sur le lien « Comptes » du menu. La sonde ne touche ni `S.route` ni `render()`.
```
code   : après le clic : {"espace":"etablissement","role":"prop","route":"{\"v\":\"soc\",\"t\":\"roles\"}","titre":"Comptes","gestes":[]}
         bouton « Créer un administrateur » : false
mutant : après le clic : (le même état)
         bouton « Créer un administrateur » : true
```
Dans cet espace, le serveur refuse le geste : `administrateur.creer` rend `page.pas_ouverte` (`n10-d7-ecran-mutant.out`).
`tests/gestes-montres.js` l. 72 ne compare bouton et garde que dans l'espace de la société.

Correction proposée :
- dans `tests/gestes-montres.js`, ajouter le propriétaire dans le panneau d'un établissement : le bouton suit `gestesDeLaSociete()`, vide ;
- ou faire suivre l'espace de la session par le routage `v: 'soc'` (voir les doutes).

`D7-type` est bien équivalent. Sous ce mutant, la matrice `n8-d7-equivalence.js` donne des sorties identiques, octet pour octet (`n8-d7-type-mutant.out`).
Une session du cabinet forgée dans l'espace « societe » ne tient pas (`n12-d7-type-session-forgee.out`) :
```
session forgée espace societe : "public" ; administrateur.creer : page.introuvable ; gestesDeLaSociete []
```
`espacesDuCompte` (`session.js` l. 124) ne donne jamais l'espace « societe » à un compte d'un cabinet, et le type de la société est figé.

### Défaut 6 (mineur) : D4, l'enseigne d'une unité de catégorie 2xxx n'est pas masquée

Fichier : `maquette/demo/base/services-simules.js` l. 35 et l. 71. Seule la catégorie `1000` masque l'enseigne.

Source : INSEE, https://www.insee.fr/fr/information/7456564, lue et téléchargée (`telechargements/insee-7456564.html`).
- « pour les entreprises individuelles (catégorie juridique 1000), le droit d’opposition permet la non-diffusion des nom, prénoms, pseudonyme, enseigne et nom commercial »
- « pour les personnes morales (… catégories juridiques commençant par 3 à 9), le droit d’opposition concerne uniquement l’adresse exacte dans la commune »
- « pour les unités non dotées de la personnalité morale (catégorie juridique commençant par 2), le droit d’opposition s’applique de la même façon que pour les entreprises individuelles. »

Le rapport de la correction cite les deux premières phrases, pas la troisième.

Preuve : sonde `n9-d4-categories.js`, sortie `n9-d4-categories.out`.
```
catégorie 1000 en diffusion partielle avec une enseigne : refusée (… ne diffuse pas enseigne, adresse, complement_adresse, code_postal)
catégorie 2110 en diffusion partielle avec une enseigne : chargée, enseigne lue par PILIQI = "ENSEIGNE DIFFUSÉE"
catégorie 2900 en diffusion partielle avec une enseigne : chargée, enseigne lue par PILIQI = "ENSEIGNE DIFFUSÉE"
```
Aucune donnée fictive n'est en 2xxx, et l'écran ne lit l'enseigne que hors diffusion partielle (`app-m1.js` l. 312). L'effet est donc nul aujourd'hui.

Correction proposée :
- masquer l'enseigne pour `categorie_juridique` égale à `1000` ou commençant par `2` ;
- en tester une de chaque dans `services.test.js` ;
- reprendre la phrase de la l. 36 proposée par la correction : « pour un entrepreneur individuel ou une unité sans personnalité morale ».

## 3. Ce qui est fermé, avec ses preuves

Point 1 : création et modification. Sondes `f2-creer`, `f2-modifier`, `n1`, `n3`.
- SIRET d'un autre SIREN : `siret_hors_du_siren`. Fermé : `siret_ferme_au_repertoire`. Inconnu : `siret_inconnu_au_repertoire`. Rien n'est créé.
- Champs du répertoire forgés à la création (`repertoire`, territoire, commune, code d'activité, date de vérification, diffusion partielle) : `refus.base.structure`, zéro lecture.
- Modification d'un établissement en diffusion partielle :
  - commune, ville, commune et code postal ensemble : `commune_du_repertoire` ;
  - territoire, `diffusion_partielle`, `code_activite`, `etablissement_verifie_le` : `refus.base.structure`.
- Hors diffusion partielle, la voie, le code postal et la commune : `adresse_du_repertoire`.
- Code postal hors du territoire de la commune, à la création comme à la modification :
  - Corse ou Saint-Martin pour la commune de Lyon : `commune_et_code_postal` ;
  - Monaco : `territoire_hors_de_piliqi`.
- Réouverture (`n2`) :
  - répertoire fermé : `siret_ferme_au_repertoire` ;
  - inconnu : `siret_inconnu_au_repertoire` ;
  - entrée d'un autre SIRET : `refus.base.structure`.
  - Rien n'est écrit, `etablissement_verifie_le` reste nul.

Point 2 : refus sans lecture du répertoire, `lectures +0` (`n1`, `n2`).
- Création : vendeur, administrateur d'une sélection, expert-comptable, membre du cabinet, propriétaire du cabinet avec un SIRET de A, sans session, propriétaire dans le panneau d'un établissement, forme du SIRET, nom vide, code invalide, mot de passe faux, administrateur qui coche « Je vends moi-même ici », activités mal formées.
- Réouverture : mot de passe faux, établissement ouvert, uuid absent, administrateur d'une sélection, expert-comptable, autre société, cabinet, membre du cabinet, vendeur, sans session.
- Aucun refus n'écrit au journal ni dans `traces_audit`.
- Le répertoire est synchrone : aucun temps de réponse ne dépend de lui.

Point 3 (`f2-facade`, sur la page de travail et la page publique, et `n7`) :
- `avant` n'est pas exposé ; la définition d'un geste n'a que `nom` et `espaces`.
- La liste du répertoire n'est rendue qu'au propriétaire et à l'administrateur de tous les établissements, dans l'espace de la société ou du cabinet, et pour leur seul SIREN.
- Tous les autres comptes, sans session, avec un argument ou avec une session forgée (société B dans la session de pA) : liste vide, compteur inchangé.

Point 4 (`n4`, `n5`, mut2 avec `i1-garde-ecrit`) :
- Les lignes, leurs tableaux, la session et `outils.lire` reçus par une garde sont gelés : une écriture lève `TypeError`, la base ne change pas.
- mut2 (écriture par la transaction reçue) : « appels au serveur : 0 ; comptes changés dans la base : 0 », écran « Écran indisponible ».
- M3 (erreur technique dans une garde) : `passe` la relance, et la liste affiche « Écran indisponible ».
- Le test de l'empreinte appelle bien les 8 fonctions d'`Autorisations`, sur les 19 tables en service. `TABLES_DU_MODULE_1` est aujourd'hui égale, ordre compris, à `tables-en-service.json`.

Point 5 : `n8-d7-equivalence.out`, 26 cas (13 sessions, société active puis suspendue), « écarts : 0 ».
- Seuls le propriétaire de A et celui de B, dans l'espace de la société, voient le bouton et sont acceptés.
- Dans une société suspendue aussi : la règle l. 20 garde l'équipe gérable.

Point 8 :
- `i1-oracle` est relancée : aucune différence entre une cible hors de la portée et un uuid absent, pour chaque compte.
- `n2` : la réouverture d'un établissement de A par B, par le cabinet ou par l'expert-comptable rend `page.introuvable`, comme un uuid absent, sans lecture.
- `n1` : le cabinet qui tape un SIRET de A obtient `siret_hors_du_siren`, contrôle de son propre SIREN, sans lecture.
- `n13-modifier-isolation.out` : `etablissement.modifier` sur A3 (diffusion partielle, créé par P), puis sur un uuid absent.
  - Comptes essayés : administrateur d'une sélection, responsable et vendeur de A1, expert-comptable, propriétaire de B (société et panneau), propriétaire et membre du cabinet, sans session.
  - Réponse : `page.introuvable` dans les deux cas, code postal inchangé, `lectures +0`.
  - P et l'administrateur de tous les établissements : permis.

## 4. Doutes sans preuve d'un défaut

1. La panne du répertoire, à la réouverture. La sonde `n2` simule la panne en mémoire, sans toucher la copie.
   - Le geste est refusé et rien n'est écrit : le comportement est sûr.
   - Le message est générique : « Cette opération n’a pas pu être enregistrée. Rien n’a été modifié. » (`refus.base.structure`). Il ne dit pas que le répertoire ne répond pas.
   - Le simulateur n'a aucun mode « en panne », et aucune règle ne dit le message attendu. À trancher par l'éditeur.
2. Le territoire relu à la réouverture n'est pas comparé (`n2`, « autre territoire (Saint-Martin) : PERMIS », territoire gardé `metropole`). La règle l. 121 demande une alerte. Le cahier des tests la renvoie au lot L11 et au tableau de bord (`test_reverification_qui_change_de_territoire_alerte`), et la correction le note en point ouvert.
3. Un établissement en diffusion partielle se crée sans voie ni code postal (`n3` : `PERMIS {"adresse":null,"cp":null,"commune":"69381"}`). Une facture doit porter l'adresse du vendeur. Référence citée de mémoire, à vérifier sur Légifrance : CGI, annexe II, art. 242 nonies A, I, 1°. Ensuite, le code postal ne peut plus être vidé (`code_postal_invalide`), mais la voie si. À trancher : faut-il exiger la voie et le code postal à la création ?
4. API Entreprise (https://entreprise.api.gouv.fr/catalogue/insee/etablissements_diffusibles) écrit : « Si la personne morale est en diffusion partielle, l’enseigne n’est pas renvoyée ». C'est le contraire de l'INSEE pour une personne morale. La simulation suit l'INSEE (FERRAND VILLEURBANNE, catégorie 5710, garde son enseigne). À vérifier sur l'API Sirene réelle.
5. La route `v: 'soc'` ne regarde pas l'espace de la session (`app-real.js` l. 274, `app-m1.js` l. 770). Dans le panneau de LYO ouvert par la console, le propriétaire voit la page Comptes de la société et le menu de la société (`n11-comptes-dans-le-panneau.out`). Aucun autre établissement n'y est nommé, mais « Tous les établissements » s'y lit. Ce point n'est pas atteignable par un geste des écrans, est antérieur à la correction et n'est pas couvert par `isolation-des-panneaux.js`.
6. Le repli du rendu (`app-ui.js` l. 100 et 101) montre le texte brut d'une erreur technique (« garde en panne (mutation M3) »). Il ne sert qu'aux erreurs du code, mais montre un texte technique à l'écran.
7. `TABLES_DU_MODULE_1` est une liste écrite en dur (`charger.js` l. 19). Quand un module suivant ajoutera une table, le test de l'empreinte ne la couvrira pas, sauf à lire `tables-en-service.json`.
8. Un SIRET réservé par une autre société (après une clôture d'inscription, module 2) n'est refusé que par l'unicité de la base, après la lecture du répertoire. Le message n'est pas au catalogue : ce sera `refus.base.structure`. Hors du module 1.

## 5. Le rapport de la correction 3, vérifié

Vrai :
- 30 fichiers, 2092 lignes ajoutées et 617 retirées (`git diff --stat f0c5c40d^ f0c5c40d`).
- 28 mutants, 26 tués, 2 survivants (`mutations/*.jsonl` : 15, 9 et 5 lignes ; D8 compté deux fois ; `D1-geste` relancé).
- D1, création en diffusion partielle, réouverture, D2, D3, D5 : mes sondes donnent les mêmes résultats (§ 3).
- Les sondes du second contrôle qu'il dit relancées : mêmes sorties chez moi pour `f2-creer`, `f2-modifier`, `f2-facade` (les deux pages), `i1-admin`, `i1-oracle`, `f1-toast2` et `i1-garde-ecrit` sous mut2.
- Le nombre de tests Node : 2829 à son état. Il y en a 2833 à `8a9dfbb7`, à cause des commits suivants (`verifier.test.js`, +295 lignes).
- Son § 10 reconnaît le territoire non comparé à la réouverture (mon doute 2).

Inexact ou incomplet :
- `D7-ecran` « équivalent », « aucun état atteignable ne les distingue » : inexact. Un état atteint par le serveur public (`espace.ouvrir`), puis par un clic du menu, les distingue (défaut 5).
- `D7-type` équivalent : vrai.
- D4 « fait » : incomplet. La phrase de l'INSEE sur la catégorie 2 n'est pas citée et pas appliquée (défaut 6).
- D8 « fait, pour tout changement de compte » : deux chemins restent (défaut 2).
- L'ordre des contrôles : « `controlerLaCreation` (…, nom, code, mot de passe) » ne vaut que pour la forme du code. Son unicité et l'e-mail viennent après la lecture (défaut 1).
- La règle qu'il propose (§ 7, « aucune entrée du répertoire ne se reçoit de l'écran ») n'est tenue que par la création. La réouverture reçoit l'entrée forgée et l'ignore (défaut 3). Son rapport ne prétend pas le contraire.

Juste, mais daté : « C0 à C16 passent » valait à son état. Les commits suivants ont ajouté C17 et C18 ; à `8a9dfbb7`, la construction passe C0 à C18.

## 6. run-all.sh

`bash maquette/run-all.sh`, lancé une fois depuis `maquette-et-cahier/` de la copie, sur le code non muté, à `8a9dfbb7`.
Sortie complète : `/tmp/claude-0/s/776445562285/scratchpad/controle-correction-3/run-all.out`.

- Reconstruction (C0 à C18) et reconstruction publique : réussies.
- Base (`node --test`) : 2833 tests, 2833 verts.
- Tests en navigateur : 37 lancés, tous « aucune erreur ». Il y en a 37 ici contre 36 au passage de la correction, car `fenetres-fixes` est arrivé ensuite.
- Fin : « TOUT EST VERT : reconstruction, base et 37 tests en navigateur », code de sortie 0.
- Après le passage, `git status --short` est vide : `out/` est ignoré, et les deux pages reconstruites sont identiques à celles du commit.

Ces tests sont verts alors que les défauts 1 à 6 restent : aucun ne les vise.
