# Correction 3 du module 1 : répertoire Sirene, gardes, gestes montrés

Copie de travail : `/tmp/claude-0/s/776445562285/scratchpad/maquette`, branche `claude/sauvegarde-maquette-cahier`, tête `c3aaca6b`. Rien n'est commité. Aucune commande git n'a écrit. `CLAUDE.md`, `.claude/rules/`, `cahier/2`, `cahier/5`, `cahier/7` et `cahier/8` n'ont pas changé.

Les preuves par mutation ont tourné sur une copie hors de git (`correction-3/copie`), effacée à la fin. Chaque mutant change le code d'avant la correction (ou casse la correction), lance les tests nommés, puis remet le fichier.

## 1. Bilan

| Point | État | Tests qui le prouvent | Mutants |
| --- | --- | --- | --- |
| D1 | fait | `regles.test.js` (déclencheur), `gestes.test.js` (geste), `tests/etablissements.js` (fiche) | 3 tués |
| Création en diffusion partielle | fait | `gestes.test.js`, `tests/etablissements.js` | 4 tués |
| Ordre des contrôles | fait | `gestes.test.js` (tests 345 à 348) | 2 tués |
| Réouverture | fait | `gestes.test.js`, `regles.test.js` | 2 tués |
| D2 | fait | `gestes-des-ecrans.test.js`, `tests/publique.js` | 1 tué |
| D3 | fait | `services.test.js`, `tests/publique.js` | 3 tués |
| D4 | fait | `services.test.js` | 2 tués |
| D5 | fait | `gestes.test.js` | 1 tué |
| D6 | fait | `gestes-des-ecrans.test.js` | 3 tués (mut2 compris) |
| D7 | fait | `gestes-des-ecrans.test.js`, `tests/gestes-montres.js` | 1 tué ; 2 survivants équivalents, dont l'état d'avant de l'écran (§ 2) |
| D8 | fait, pour tout changement de compte | `tests/qui-regarde.js` | 4 tués |

Mutants : 28 lancés, 26 tués, 2 survivants équivalents (`D7-ecran`, `D7-type`, § 2). `D1-geste` a été relancé sur le code final : tué de même. Script : `correction-3/mutations/mutants.py` ; sorties : `mutations/noeud.jsonl`, `mutations/navigateur.jsonl`, `mutations/sorties/`.

Tests Node : 2785 à la tête `c3aaca6b`, 2829 après, tous verts. (Le compte de la tête vient d'un export sans `.claude/rules` : un test, C10, y échouait pour cette seule raison ; il ne dit rien de la tête elle-même.) `run-all.sh` sur l'état final : « TOUT EST VERT : reconstruction, base et 36 tests en navigateur », code 0.

## 2. Point par point

### D1. Adresse d'un établissement en diffusion partielle

Ce qui est fait :
- `etablissement.modifier` (`m01.js`) n'accepte de l'adresse que la voie, le complément et le code postal.
- La commune ou la ville saisie rend `refus.etablissements.commune_du_repertoire` (nouveau message). Même la même valeur : la commune ne se saisit plus.
- Le code postal reste dans le territoire de la commune du répertoire : `refus.etablissements.commune_et_code_postal` (texte réécrit).
- Le déclencheur `etablissements_adresse_du_repertoire` (`p01.js`) refuse tout changement de `code_commune` ou de `ville` sans changement de SIRET, même en diffusion partielle (motif `commune_du_repertoire`).
- `refus.etablissements.territoire_change` sort du catalogue : plus aucun geste ne l'atteint.
- Le test de `gestes.test.js` l. 830-840 (« déménagement dans le même territoire, en diffusion partielle ») est retourné : il attend `commune_du_repertoire`, la ligne inchangée.

Tests :
- `regles.test.js` : « changer la colonne code_commune d'un établissement en diffusion partielle sans changer de SIRET », idem `ville`, « changer la ville en sortant de la diffusion partielle », « effacer la commune d'un établissement en diffusion partielle » (refusés) ; « changer la commune et la ville … avec le SIRET », « écrire la même commune et la même ville » (permis).
- `gestes.test.js` : scénarios « paramètres : … en diffusion partielle » (commune, ville, ville vide, même ville, code de commune invalide, déménagement dans le même territoire, dans un autre, en Corse ; voie, complément et code postal par P et par AT ; refus pour AS hors de sa sélection, R d'un autre établissement, P d'une autre société, l'expert-comptable).
- `tests/etablissements.js` : étape « fiche en diffusion partielle … la commune jamais » (le formulaire n'a que les trois champs ; 97200 refusé dans `#alerte-adresse` ; ville ou commune forgée refusée).

Mutants tués :
- `D1-geste` (le geste accepte la commune et la ville) : 11 scénarios de `gestes.test.js` échouent (238 à 244, 274, 276, 280, 281) et le test des clés du catalogue (352).
- `D1-declencheur` (le déclencheur d'avant la correction) : `regles.test.js` 308 et 309.
- `D1-code-postal` (le geste ne contrôle plus le territoire du code postal) : `gestes.test.js` 275 et 277.

### Création en diffusion partielle

Ce qui est fait :
- La voie, le complément et le code postal se tapent (`m01.js`, champs de la création). La commune et la ville viennent du répertoire.
- Le code postal tapé est comparé au territoire de la commune du répertoire. Hors du territoire : `commune_et_code_postal`.
- Hors diffusion partielle, un code postal tapé est refusé (`adresse_du_repertoire`), même celui du répertoire.
- « Saisir un NIC » a les trois champs (`app-m1.js`, `champ-adr`, `champ-cpl`, `champ-cp`). Ni ville ni commune.
- La fiche d'un établissement en diffusion partielle montre un formulaire des trois champs (`#f-m1adresse`) au seul compte que la garde `etablissement.modifier.adresse` laisse passer. Aux autres, la liste en lecture seule (« Lecture seule »).

Tests :
- `gestes.test.js` : « en diffusion partielle, son adresse se tape » (avec 69002), « un code postal d'une autre commune du même territoire » (permis), « d'un autre territoire » (97150), « de Corse pour une commune de métropole » (20000), « invalide » (6900), Saint-Martin avec 97150 (permis) et 97100 (refusé) ; « hors diffusion partielle, un code postal tapé est refusé » (deux scénarios).
- `tests/etablissements.js` : « Saisir un NIC » a `champ-cpl` et `champ-cp` ; 97200 et 20000 refusés, rien d'écrit ; « Bâtiment B » et 69100 gardés ; la fiche (formulaire pré-rempli, modification par un appel, refus affichés) ; étape « personne d'autre » : N. Essai (administrateur sans case) voit la fiche sans formulaire et le serveur le refuse ; L. Ferrand et M. Joseph ne voient pas la fiche ; après la fermeture, ni garde ni formulaire.
- `tests/gestes-montres.js` : « Enregistrer l'adresse » ⇔ `etablissement.modifier.adresse`.

Mutants tués :
- `creation-code-postal` (le territoire du code postal tapé n'est plus contrôlé) : `gestes.test.js` 174 et 177.
- `creation-adresse-tapee` (la création ignore les trois champs tapés) : `gestes.test.js` 191 et 192.
- `fiche-adresse` (le formulaire montré à tout compte) : `tests/etablissements.js` (« N. Essai : l'adresse tapée en lecture seule, sans formulaire », « fermé : ni garde ni formulaire »). `gestes-montres.js` passe : les données fictives n'ont aucun établissement en diffusion partielle dans une société ; `etablissements.js` en crée un.
- `creation-ecran-code-postal` (l'écran n'envoie pas le code postal tapé) : `tests/etablissements.js` (alertes 97200 et 20000, « rien n'est écrit »).

### Ordre des contrôles

Ce qui est fait :
- `avant(donnees, session, enLectureSeule)` (`serveur.js`). `enLectureSeule` fait les contrôles dans une transaction en lecture seule, jetée. Un refus y rend son message ; une écriture y rend `refus.base.structure`.
- `etablissement.creer` passe `controlerLaCreation` (autorisation, forme du SIRET, SIREN, SIRET pris ou réservé, société active, nom, code, mot de passe) avant de lire le répertoire. Les mêmes contrôles repassent dans l'action.
- L'entrée lue va à l'action dans `outils.service`, jamais dans les données.
- `Services.insee.lectures()` compte les lectures du répertoire.

Tests (`gestes.test.js`) :
- « ordre des contrôles : etablissement.creer refusé par l'autorisation, la forme du SIRET, son SIREN, le SIRET pris ou réservé, la société, le nom, la forme du code ou le mot de passe ne lit pas le répertoire Sirene ; accepté, refusé par le répertoire ou par une règle de la base à l'écriture, il le lit une fois ».
- « ordre des contrôles : etablissement.rouvrir refusé par l'autorisation, le mot de passe, l'établissement ou la société ne lit pas le répertoire Sirene ; accepté ou refusé par le répertoire, il le lit une fois ».
- `serveur.test.js` : « avant : enLectureSeule fait les contrôles … dans une transaction en lecture seule, jetée … ».

Mutants tués :
- `ordre-creer` (lecture avant les contrôles) : `gestes.test.js` 345 et 346.
- `ordre-rouvrir` (lecture sans autorisation ni mot de passe) : `gestes.test.js` 348.

### Réouverture

Ce qui est fait :
- `etablissement.rouvrir` relit le SIRET au répertoire, après les mêmes contrôles (autorisation, mot de passe, établissement, société).
- Fermé au répertoire : `siret_ferme_au_repertoire`. Inconnu : `siret_inconnu_au_repertoire`. Les deux messages parlent maintenant de la création et de la réouverture.
- Accepté : `etablissement_verifie_le` prend l'instant de la lecture.
- `etablissements_ferme_en_lecture_seule` (`p01.js`) laisse la réouverture écrire `etablissement_verifie_le`, jamais un établissement qui reste fermé.

Tests :
- `gestes.test.js` : « réouverture : SIRET fermé au répertoire Sirene », « … inconnu … », « … fermé …, par l'administrateur de tous les établissements », « l'établissement est revérifié au répertoire Sirene », « un établissement d'une autre société » (`page.introuvable`).
- `regles.test.js` : « poser l'instant de la vérification au répertoire d'un établissement qui reste fermé » (refusé) ; « rouvrir un établissement en posant l'instant de sa vérification » (permis).
- `tests/etablissements.js` : FDF rouvert, `etablissement_verifie_le` à l'instant de l'horloge.

Mutants tués :
- `rouvrir-sans-repertoire` : `gestes.test.js` 297 et 298.
- `rouvrir-sans-verification` : `gestes.test.js` 300.

### D2. Façade GESTES des écrans

Ce qui est fait : `GESTES_DES_ECRANS` (`gestes.js`) ne donne d'un geste que `nom` et `espaces`, gelés. `build.py` l'exporte aux écrans sous le nom `GESTES`.

Tests :
- `gestes-des-ecrans.test.js` : « la façade du catalogue ne donne d'un geste que son nom et ses espaces, jamais avant … (D2) ».
- `tests/publique.js`, sur la page publique et sur `?test=1` : la définition de `etablissement.creer` a pour clés `espaces,nom`, sans `avant`, gelée, la même à chaque lecture ; idem pour chaque nom de `GESTES.noms()`.

Mutant tué : `D2-facade` (la façade rend la définition complète) : `gestes-des-ecrans.test.js` 5 et `tests/publique.js` (2 échecs).

### D3. Liste du répertoire pour les écrans

Ce qui est fait : `Services.insee.etablissements()` des écrans (`services-simules.js`) ne prend aucun argument. Elle rend la liste du SIREN de la société de la session. Elle ne rend rien sans session, avec un argument, ni à un compte qui ne peut pas créer d'établissement (`gestesDeLaSociete()` sans `etablissement.creer`).

Tests :
- `services.test.js` : « les écrans n'en lisent que la liste des établissements actifs du SIREN de la société de leur session, sans argument, au seul compte qui peut créer un établissement ».
- `tests/publique.js` : propriétaire de MAISON FERRAND, au moins 2 entrées ; avec un SIREN passé (le sien ou un autre), 0 ; membre, 0 ; résultat gelé.

Mutants tués :
- `D3-argument` (la façade suit le SIREN passé) : `services.test.js` 13, `tests/publique.js`.
- `D3-membre` (la liste à tout compte) : `services.test.js` 13, `tests/publique.js`.
- `creation-ecran-siren` (l'écran passe le SIREN) : `tests/etablissements.js` (la liste des tuiles est vide : « deux établissements du répertoire Sirene disponibles » échoue).

### D4. Enseigne en diffusion partielle

Ce qui est fait :
- Chaque entrée du répertoire simulé porte la catégorie juridique de son unité légale (`numeros-fictifs.json`, `services-simules.js`). Tous les SIRET d'un SIREN ont la même ; sinon le chargement s'arrête.
- En diffusion partielle, l'enseigne n'est cachée que pour un entrepreneur individuel (catégorie 1000). Une personne morale garde la sienne (FERRAND VILLEURBANNE, catégorie 5710).
- La voie, le complément et le code postal sont toujours cachés ; la commune jamais.

Sources (consultées le 08/12/2026) :
- INSEE, « Diffusion des données Sirene » : https://www.insee.fr/fr/information/7456564. Pour un entrepreneur individuel, « le droit d'opposition permet la non-diffusion des nom, prénoms, pseudonyme, enseigne et nom commercial », « ainsi que l'adresse exacte dans la commune ». Pour une personne morale, « le droit d'opposition concerne uniquement l'adresse exacte dans la commune ». La géolocalisation est cachée dans les deux cas ; la commune reste diffusée.
- INSEE : https://www.insee.fr/fr/information/7076590 : sont cachés « tout élément d'adresse et de localisation, exceptée la commune ».
- API Entreprise, « Adresse des établissements diffusibles » : https://entreprise.api.gouv.fr/catalogue/insee/adresse_etablissements_diffusibles : le code postal d'un établissement en diffusion partielle vaut « [ND] ».
- www.sirene.fr était injoignable.

Conclusion : le code postal est caché. La règle l. 41 (« sa voie, son complément et son code postal se tapent ») s'applique telle quelle. Écart : la règle l. 36 dit « nom et adresse cachés au public ». D'après la même page de l'INSEE, pour un entrepreneur individuel sont cachés « nom, prénoms, pseudonyme, enseigne et nom commercial » et l'adresse exacte ; pour une personne morale, l'adresse exacte seulement : son nom et son enseigne restent diffusés (phrase proposée au § 7).

Tests (`services.test.js`) : « en diffusion partielle, une entrée qui donne la voie, le complément ou le code postal, ou l'enseigne d'un entrepreneur individuel, ou qui ne donne pas la commune, arrête le chargement ; l'enseigne d'une personne morale reste diffusée » ; « dans les données fictives, l'établissement en diffusion partielle d'une personne morale garde son enseigne » ; les deux tests de la catégorie juridique.

Mutants tués :
- `D4-EI` (l'enseigne d'un entrepreneur individuel n'est plus cachée) : `services.test.js` 7.
- `D4-PM` (l'enseigne de toute entreprise cachée, l'état d'avant) : `services.test.js` 1 à 12 (le chargement s'arrête).

### D5. Entrée du répertoire envoyée par l'écran

Ce qui est fait : `repertoire` n'est plus un champ de la création. Reçu de l'écran, il rend `refus.base.structure`, le détail (« champ inconnu : repertoire ») à la console, rien d'écrit, le répertoire jamais lu.

Test (`gestes.test.js`) : « saisie forgée : une entrée du répertoire Sirene envoyée par l'écran rend refus.base.structure, rien d'écrit, le détail à la console, le répertoire jamais lu (D5) ». Six cas : A3, SIRET inconnu, fermé, en diffusion partielle, `null`, `undefined`.

Mutant tué : `D5` (`repertoire` accepté comme champ) : `gestes.test.js` 346.

### D6. Gardes en lecture seule

Ce qui est fait : `__base.lecteurSansEcriture(moteur)` rend un lecteur gelé : `lire`, `un`, `lignes`. Toute écriture (`inserer`, `modifier`, `supprimer`, `transaction`…) lève une `ErreurTechnique` (motif `lecture_seule`) avant d'agir. `Autorisations` (`autorisations.js`) le passe à toutes les gardes. `__base.gardes.passe()` relance une `ErreurTechnique`.

Tests (`gestes-des-ecrans.test.js`) :
- « aucune fonction de Autorisations ne change la base, pour aucune session des données fictives ni aucune cible (D6) » : l'empreinte de toute la base est prise avant et après chaque appel de `peut`, `raison`, `dans`, `deLaSociete`, `gestesSur`, `casesModifiables`, `gestesSurLEtablissement`, `gestesDeLaSociete`.
- « le lecteur des gardes lit la base et lève une ErreurTechnique (motif lecture_seule) à toute écriture, avant d'agir (D6) ».

Mutants tués :
- `D6-mut2` (mut2 du second contrôle : une écriture dans `gardeDeLIdentifiant`, le lecteur en place) : `gestes-des-ecrans.test.js` 1 et 3. L'écriture lève l'`ErreurTechnique` ; rien n'est écrit.
- `D6-mut2-sans-lecteur` (mut2, les gardes reçoivent le moteur : l'état d'avant) : tests 6 (l'empreinte change) et 7.
- `D6-sans-lecteur` (le moteur, sans mut2) : test 7.

Sonde `i1-garde-ecrit.js` sous mut2, sur la copie : avec le lecteur, « appels au serveur : 0 ; comptes changés dans la base : 0 » (la page rend « Écran indisponible ») ; sans le lecteur (l'état d'avant), « comptes changés dans la base : 1 », comme au second contrôle.

### D7. « Créer un administrateur »

Ce qui est fait : `administrateur.creer` entre au registre des gardes de la société (`m01.js`, `gardeDeLaCreationDUnAdministrateur`, la même que la cible du geste). La page Comptes montre le bouton par `Autorisations.gestesDeLaSociete()` (`app-m1.js`).

Tests :
- `gestes-des-ecrans.test.js` (« proposé ⇔ accepté », sur un établissement ou dans la société) : `administrateur.creer` proposé ⇔ accepté par le serveur, pour chaque session des données fictives.
- `tests/gestes-montres.js` : `[data-a="m1adminnew"]` ⇔ `gestesDeLaSociete().includes('administrateur.creer')`.

Mutants :
- `D7-registre` (retiré du registre) : tué par `gestes-des-ecrans.test.js` 2 et 3. `gestes-montres.js` passe : bouton et garde y disparaissent ensemble, ce qu'il doit accepter.
- `D7-ecran` (bouton montré par `prop`, c'est-à-dire `p.role === 'prop'`) : survit. Ce mutant est l'état de la tête (`app-m1.js` de `c3aaca6b` : `${prop ? boutonM1('Créer un administrateur'…`). La moitié « écran » de D7 n'a donc aucun test qui échoue avant la correction. Raison : avant comme après, le bouton se montre aux mêmes comptes. `p.role` vient de la base (`users.role_societe`, `ROLES_HERITES` de `app-session.js`). La page Comptes ne s'ouvre que dans `viewSoc` (`app-real.js`, route `roles`) et `ecranDuModule1` (`r.v === 'soc'`). Un compte d'un cabinet va toujours à `viewCab` (`panelOf` rend `cab` pour `p.sp === 'cab'`), qui ne mène jamais à `pgComptes` (sonde `claire.js` : « Bonjour Claire »). Dans l'espace de la société, le rôle `prop` et la garde coïncident pour tout compte. La correction aligne l'écran sur la garde, sans changer qui voit le bouton.
- `D7-type` (la garde ne vérifie plus le type de la société) : survit. Équivalent : `gestesPermis` écarte le geste hors de l'espace `societe` avant d'appeler la garde, et le serveur rend `page.pas_ouverte` au cabinet (`gestes.test.js`, clé défensive `refus.administrateurs.pas_dans_un_cabinet`).

### D8. Les messages du compte d'avant

Ce qui est fait :
- Première version : `demonstration.js` vidait `#toasts` au seul changement par « Qui regarde ». Le parcours guidé (« Y aller », geste `connexion.demonstration`) et « Réinitialiser » changent aussi de compte, sans le vider. La sonde `f1-fenetres.js` gardait aussi ses toasts.
- Version finale, en un seul point : `messagesDuCompteQuiRegarde()` (`app-ui.js`) retient le compte des messages (`qui().cle`). Quand le compte qui regarde change, elle vide `#toasts`. `render()` (`app-real.js`, la définition retenue), `toast()` et `fiNotify()` l'appellent d'abord. Elle ne change que l'affichage, sans appel au serveur.
- Le vidage propre à « Qui regarde » est retiré de `demonstration.js` : le rendu qui suit le changement s'en charge.
- Au chargement, aucun message ne se perd : ni `demonstration.js`, ni `app-init.js`, ni `onglets.js`, ni `persistance.js` n'appellent `toast()` ou `fiNotify()` avant la connexion d'arrivée (le bandeau d'état est un autre élément que `#toasts`).

Tests (`tests/qui-regarde.js`) :
- Pour chacun des 29 comptes, par « Qui regarde » : un toast et un avertissement du compte d'avant sont injectés ; après le changement, `#toasts` n'a qu'un élément, « Vous voyez maintenant PILIQI comme … · rôle ».
- Pas nouveau « le parcours guidé, « Réinitialiser » et une connexion suivie d'un rendu … (D8) » : une connexion puis un rendu (le chemin de la sonde) laisse `#toasts` vide ; une étape « Y aller » vers J. Morel ne laisse que « Vous êtes maintenant J. Morel. … » ; « Réinitialiser » ne laisse que « La démonstration est remise à zéro … ».

Mutants tués (tous par `tests/qui-regarde.js`) :
- `D8` (aucun vidage : l'état de la tête) : échec pour chaque compte.
- `D8-selecteur-seul` (la première version) : échec des trois chemins du pas nouveau.
- `D8-render` (`render()` sans l'appel) : échec de « connexion puis rendu ».
- `D8-toast` (`toast()` sans l'appel) : échec du parcours guidé et de « Réinitialiser ».

## 3. Sondes du second contrôle relancées

Sur la page corrigée (`piliqi-demo.html`, et `piliqi-demo-publique.html` pour `f2-facade`). Sorties : `correction-3/sondes-r2/`.

| Sonde | Avant (second contrôle) | Après |
| --- | --- | --- |
| `f2-modifier.js` (D1) | commune, ville et code postal changés en diffusion partielle | chaque changement de commune ou de ville rend `commune_du_repertoire` ; la ligne reste 69381, Lyon, comme le répertoire |
| `f2-facade.js` (D2, D3), page de travail et page publique | `avant` exposé ; liste d'un autre SIREN lue | `avantExpose` faux ; clés `nom`, `espaces` ; `sirenEtranger` vide |
| `f2-creer.js` (D5, ordre) | `repertoire` forgé : PERMIS | hors du SIREN : `siret_hors_du_siren` ; fermé, inconnu : leur refus ; `repertoire` et chaque champ forgé : `refus.base.structure` |
| `i1-oracle.js` (I1) | aucune différence | aucune différence, pour les 4 comptes |
| `i1-garde-ecrit.js` (D6, sous mut2, sur la copie) | 1 compte changé, 0 appel | 0 compte changé, 0 appel ; sans le lecteur : 1 compte changé |
| `i1-admin.js` (D7) | bouton d'après le rôle | C. Ferrand : garde et bouton ; L. Fontaine et Claire D. : ni l'un ni l'autre |
| `f1-toast2.js` (D8), relancée sur la version finale | toast de J. Marie-Rose chez D. Roux | seule la confirmation « Vous voyez maintenant PILIQI comme D. Roux. · Vendeur · LYO » |
| `f1-menus.js`, `f1-fenetres2.js`, `f1-ou.js`, `f1-ticket.js`, `f1-toast.js`, `f1-umenu.js` | fermé (« PAR » de « CRÉÉE PAR » : faux positif) | les mêmes sorties : fermé |
| `f1-fenetres.js` (D8) | 12 alertes : toasts TK-FDF chez D. Roux, TK-VIN chez K. Benali, et 4 faux positifs « PAR » | relancée telle quelle sur la version finale : les 4 faux positifs « PAR » seuls, plus aucun toast. (Sur la première version, elle en trouvait 17 : la sonde change de compte par `serveur('connexion.demonstration')` puis `render()`, sans « Qui regarde ».) Variante `correction-3/sondes/f1-fenetres-selecteur.js`, chaque compte choisi par « Qui regarde » (24 sur 24) : de même |
| `id-fuites.js`, `id-fuites2.js`, `id-journal.js`, `id-prevenir.js`, `id-stockage.js`, `id-stockage2.js` | fermé | les mêmes sorties : fermé |

## 4. Tests existants changés ou retirés

Aucun n'est affaibli. Chacun suit une règle ou un point de la consigne.
- `gestes.test.js`, « paramètres : déménagement dans le même territoire, en diffusion partielle » : retourné, comme la consigne le demande (règle l. 41 : la commune ne change qu'avec le SIRET).
- `gestes.test.js`, « paramètres : ville vide, en diffusion partielle » et « code de commune invalide, en diffusion partielle » : ils attendent `commune_du_repertoire` au lieu de `ville_obligatoire` et `commune_invalide` (la commune ne se saisit plus). Les attentes `territoire_change` deviennent `commune_du_repertoire`.
- `gestes.test.js`, deux scénarios retirés : « SIRET inconnu au répertoire Sirene, avec une entrée forgée par l'écran » et « une entrée forgée par l'écran est remplacée par celle du répertoire ». Ils attendaient que le serveur ignore le champ `repertoire`. D5 le refuse désormais en saisie forgée. Le test D5 reprend leurs cas (inconnu, A3) et en ajoute quatre ; il vérifie aussi que le répertoire n'est pas lu.
- `gestes.test.js`, `creerA3EnDiffusionPartielle` : A3 est créé avec le code postal 69001 tapé, au lieu de le taper ensuite dans ses paramètres.
- `serveur.test.js`, « avant : son résultat s'ajoute aux données … » devient « avant : son résultat va à l'action dans outils.service, jamais dans les données ; l'empreinte du jeton reste celle de la demande » (D5). `jetons.test.js` : `outils` a la clé `service`.
- `services.test.js` : « les écrans n'en lisent que la liste des établissements actifs d'un SIREN » devient le test D3 ; le test de chargement en diffusion partielle couvre maintenant l'enseigne selon la catégorie juridique (D4).
- `tests/etablissements.js` : « Saisir un NIC » attend les champs du complément et du code postal.
- `tests/gestes-montres.js` : « Créer un établissement » se compare au seul `etablissement.creer` de `gestesDeLaSociete()`, qui propose aussi `administrateur.creer`.

## 5. Textes pour `cahier/2` (table `etablissements`)

Ligne 423, `etablissement_verifie_le` :
- Ancien : « instant de la lecture du SIRET, actif, au répertoire Sirene, posé à la création ».
- Nouveau : « instant de la dernière lecture du SIRET, actif, au répertoire Sirene, posé à la création et à chaque réouverture ».

Ligne 429, `diffusion_partielle` :
- Ancien : « établissement en diffusion partielle au répertoire Sirene, tel que le répertoire le donne : le répertoire n'en diffuse ni l'enseigne, ni la voie, ni le complément, ni le code postal, seulement la commune et le code d'activité ; sa voie et son complément se tapent à la création, sa commune et sa ville venant du répertoire, et son adresse, son complément, son code postal, sa commune et sa ville se modifient ensuite, dans son territoire ».
- Nouveau : « établissement en diffusion partielle au répertoire Sirene, tel que le répertoire le donne : le répertoire n'en diffuse ni la voie, ni le complément, ni le code postal, ni, pour un entrepreneur individuel (catégorie juridique 1000), l'enseigne, seulement la commune et le code d'activité ; sa voie, son complément et son code postal se tapent à la création et se modifient ensuite, le code postal dans le territoire de la commune du répertoire ; sa commune et sa ville viennent du répertoire et ne changent qu'avec son SIRET ».

Ligne 506, `etablissements_ferme_en_lecture_seule` :
- Ancien : « … hors sa réouverture, qui ne change que statut (vers actif), motif_fermeture et updated_at ; … ».
- Nouveau : « … hors sa réouverture, qui ne change que statut (vers actif), motif_fermeture, etablissement_verifie_le (la réouverture relit l'établissement au répertoire Sirene) et updated_at ; … » (la suite inchangée).

Ligne 508, `etablissements_adresse_du_repertoire` :
- Ancien : « refuse tout changement de l'adresse, du complément, du code postal, de la commune (code_commune) et de la ville, sauf pour un établissement en diffusion partielle (diffusion_partielle avant l'écriture) et dans l'écriture qui change son SIRET (déménagement, contrôlé au répertoire Sirene). »
- Nouveau : « refuse tout changement de l'adresse, du complément, du code postal, de la commune (code_commune) et de la ville, sauf dans l'écriture qui change son SIRET (déménagement, contrôlé au répertoire Sirene) ; pour un établissement en diffusion partielle (diffusion_partielle avant l'écriture), dont le répertoire ne diffuse que la commune, l'adresse, le complément et le code postal se changent aussi sans changer de SIRET, jamais la commune ni la ville. »

Ligne 512, la note :
- Ancien : « L'adresse, le complément, le code postal, la commune, la ville, le code d'activité et sa nomenclature, et la diffusion partielle sont ceux que le répertoire Sirene donne au SIRET saisi, lus par le serveur avant l'écriture et montrés en lecture seule à la création comme sur la fiche (décision du 8 décembre 2026) : aucun ne se reçoit de l'écran, et aucun geste ne les change, hors l'adresse d'un établissement en diffusion partielle (diffusion_partielle), que le répertoire ne diffuse pas : sa voie et son complément se tapent à la création, sa commune et sa ville venant du répertoire, et son adresse se modifie ensuite, sa commune restant dans son territoire. Un SIRET inconnu ou fermé au répertoire ne se crée pas ; etablissement_verifie_le garde l'instant de la lecture. À la création, … »
- Nouveau : « L'adresse, le complément, le code postal, la commune, la ville, le code d'activité et sa nomenclature, et la diffusion partielle sont ceux que le répertoire Sirene donne au SIRET saisi, lus par le serveur avant l'écriture, une fois passés les contrôles de PILIQI (autorisation, forme du SIRET, SIREN de la société, SIRET pris ou réservé, société, nom, code, mot de passe), et montrés en lecture seule à la création comme sur la fiche (décision du 8 décembre 2026) : aucun ne se reçoit de l'écran, pas même une entrée du répertoire, refusée comme une saisie forgée, et aucun geste ne les change, hors la voie, le complément et le code postal d'un établissement en diffusion partielle (diffusion_partielle), que le répertoire ne diffuse pas : ils se tapent à la création et se modifient ensuite, le code postal dans le territoire de la commune du répertoire ; sa commune et sa ville viennent du répertoire et ne changent qu'avec son SIRET. Un SIRET inconnu ou fermé au répertoire ne se crée pas et ne se rouvre pas : la réouverture relit le répertoire, après les mêmes contrôles (autorisation, mot de passe, établissement, société) ; etablissement_verifie_le garde l'instant de la dernière lecture. À la création, … » (la suite inchangée).

## 6. Textes pour `cahier/7`

### Entrées à changer (`module-01-socle.md`)

`tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_territoire_figee` (l. 1352) :
- Résultat attendu, dernière puce : « Le geste refuse avant la base avec `refus.etablissements.commune_du_repertoire` (« La commune et la ville de l'établissement sont celles du répertoire Sirene : elles ne changent qu'avec son SIRET. Un déménagement dans une autre commune passe par un changement de SIRET. ») ou, pour un code postal d'un autre territoire, `refus.etablissements.commune_et_code_postal` (« Le code postal n'est pas dans le même territoire que la commune de l'établissement au répertoire Sirene. ») : `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_demenagement_dans_un_autre_territoire`. » (`territoire_change` n'existe plus.)

`tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_ferme_en_lecture_seule` (l. 1506) :
- Cas refusés, ajouter : « poser l'instant de la vérification au répertoire d'un établissement qui reste fermé ».
- Cas permis, ajouter : « rouvrir un établissement en posant l'instant de sa vérification au répertoire Sirene ».

`tests/Feature/Tenancy/ReglesDeLaBase/EtablissementTest` · `test_etablissements_adresse_du_repertoire` (l. 1566) :
- Cas refusés, ajouter : « changer la colonne code_commune d'un établissement en diffusion partielle sans changer de SIRET » ; idem `ville` ; « changer la ville en sortant de la diffusion partielle (l'ancienne ligne y était) » ; « effacer la commune d'un établissement en diffusion partielle ».
- Cas permis : « changer l'adresse d'un établissement en diffusion partielle » écrit la voie, le complément et le code postal (plus la ville) ; « changer l'adresse en sortant de la diffusion partielle » écrit la voie et le code postal ; ajouter « changer la commune et la ville d'un établissement en diffusion partielle avec le SIRET (déménagement) » et « écrire la même commune et la même ville d'un établissement en diffusion partielle ».
- Résultat attendu, dernière puce : ajouter `refus.etablissements.commune_du_repertoire` (son texte ci-dessus) pour la commune ou la ville d'un établissement en diffusion partielle, et `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_diffusion_partielle_voie_complement_et_code_postal`.

`tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_champs_du_repertoire_refuses_de_l_ecran` (l. 7823) :
- Geste : retirer la demande avec le champ `repertoire` (elle passe à `test_entree_du_repertoire_envoyee_par_l_ecran_refusee`) ; retirer `code_postal = 97150` de la liste des champs forgés : le code postal se tape en diffusion partielle, et hors diffusion partielle il est refusé par `test_adresse_du_repertoire_hors_diffusion_partielle`.
- Résultat attendu : retirer la puce « Le champ `repertoire` n'est jamais lu : le serveur le remplace … » ; ajouter « aucune requête à l'API Sirene (`Http::assertNothingSent()`) : la saisie forgée se refuse avant toute lecture ».

`tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_adresse_du_repertoire_hors_diffusion_partielle` (l. 7853) :
- Geste : ajouter un code postal tapé (« 69001 », celui du répertoire, puis « 69002 »).
- Résultat attendu : le code postal tapé, même celui du répertoire, rend le même refus.

`tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_inconnu_au_repertoire` (l. 7887) :
- Geste : retirer la seconde demande (champ `repertoire` forgé), reprise par `test_entree_du_repertoire_envoyee_par_l_ecran_refusee`.
- Résultat attendu : nouveau texte « Ce SIRET est inconnu au répertoire Sirene de l'INSEE : l'établissement ne peut être ni créé ni rouvert dans PILIQI. À la création, vérifiez le NIC saisi. » ; « Les deux fois » devient « Une fois ».

`tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_siret_ferme_au_repertoire` (l. 7912) :
- Résultat attendu : nouveau texte « Cet établissement est fermé au répertoire Sirene de l'INSEE : il ne peut être ni créé ni rouvert dans PILIQI. »

`tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_commune_et_code_postal_du_meme_territoire` (l. 8234) :
- Résultat attendu : nouveau texte « Le code postal n'est pas dans le même territoire que la commune de l'établissement au répertoire Sirene. »
- Données et geste, ajouter : l'entrée en diffusion partielle (…00095, commune 69266) créée avec le code postal tapé 97200, puis 20000 (refusés), puis 69100 et 13001 (permis, territoire `metropole`) ; une entrée en diffusion partielle de Saint-Martin (97801) avec 97150 (permis) et 97100 (refusé).

`tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_diffusion_partielle_seules_la_voie_et_le_complement_se_tapent` (l. 8304) :
- Nom proposé : `test_diffusion_partielle_seuls_la_voie_le_complement_et_le_code_postal_se_tapent`.
- Geste : tape aussi le code postal 69100.
- Résultat attendu : « Voie, complément et code postal tapés : gardés » (au lieu de « code postal vide (non diffusé) ») ; sans eux : l'adresse et le code postal vides ; la ville ou la commune ajoutée à la demande : saisie forgée (`refus.base.structure`).

`tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_adresse_du_repertoire_hors_diffusion_partielle` (l. 8562) : inchangé ; ajouter au renvoi l'entrée nouvelle `test_diffusion_partielle_voie_complement_et_code_postal` pour le cas en diffusion partielle.

`tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_demenagement_dans_un_autre_territoire` (l. 8597) :
- Geste : inchangé.
- Résultat attendu, à réécrire :
  - « 97150 et 97801, par P comme par R : `refus.etablissements.commune_du_repertoire` (texte ci-dessus) ; A1 inchangé, territoire `metropole`. »
  - « 97801 seule : `refus.etablissements.commune_du_repertoire` ; A1 inchangé. »
  - « 69002, 69382 et « Lyon », même territoire : `refus.etablissements.commune_du_repertoire` ; A1 inchangé (la commune ne change qu'avec le SIRET). »
  - Ajouter : « le code postal 97150 seul (commune 69381 gardée) : `refus.etablissements.commune_et_code_postal` (texte ci-dessus) ; le code postal 20000 seul : le même refus ; le code postal 69002 seul : gardé, une entrée `etablissement_modifie` au journal d'audit avec l'ancien et le nouveau code postal. »

`tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_proprietaire_rouvre_apres_le_controle_au_repertoire` (l. 9050) :
- Données : ajouter un établissement A8 fermé temporairement au SIRET fermé au répertoire, et A9 au SIRET inconnu.
- Résultat attendu, la puce « Entrée fermée au répertoire » devient : « A8 : `refus.etablissements.siret_ferme_au_repertoire` (« Cet établissement est fermé au répertoire Sirene de l'INSEE : il ne peut être ni créé ni rouvert dans PILIQI. ») ; A9 : `refus.etablissements.siret_inconnu_au_repertoire` (« Ce SIRET est inconnu au répertoire Sirene de l'INSEE : l'établissement ne peut être ni créé ni rouvert dans PILIQI. À la création, vérifiez le NIC saisi. ») ; chacun reste fermé, rien n'est écrit, une seule requête à l'API Sirene. » La phrase « Entrée : la maquette ne relit pas encore le répertoire à la réouverture … » disparaît.
- Ajouter la même variante pour AT (administrateur de tous les établissements) sur A8.

`tests/Feature/Authorization/GestesProposesTest` · `test_chaque_geste_propose_est_accepte` (l. 7690) :
- Données, les gestes proposés : « sur un établissement (…, nom, code, voie, complément et code postal d'un établissement en diffusion partielle) ; dans la société (créer un établissement, créer un administrateur) ».

`tests/Feature/Authorization/GestesProposesTest` · `test_chaque_geste_refuse_est_cache` (l. 7728) :
- Résultat attendu, ajouter : « « Créer un administrateur » n'est proposé qu'au propriétaire d'une société de type « Entreprise » ; L. Fontaine (administrateur) ne l'a pas, et sa route le refuse. »

### Entrées à ajouter

#### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_controles_de_piliqi_avant_la_lecture_du_repertoire`
- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** : `societe-et-etablissements.md` · À la création, PILIQI propose la liste des ; `societe-et-etablissements.md` · Le SIRET, à clé de contrôle valide, actif.
- **Données de départ** : `JeuDIsolation` du module 1 ; le répertoire Sirene répondu par `Http::fake` (« Données du module 1 ») ; `Http::preventStrayRequests()`.
- **Geste** : `POST /societe/{societe}/etablissements`, un cas par ligne : AS (sans l'accès à tous) ; AS sans « Établissements : créer… » ; SIRET de 13 chiffres ; clé fausse ; SIRET d'un autre SIREN ; SIRET déjà pris ; SIRET réservé ; société suspendue ; nom vide ; code d'une lettre ; « Je vends moi-même ici » sans mot de passe, avec un faux ; AT qui coche « Je vends moi-même ici » ; nom vide avec un SIRET inconnu, puis fermé.
- **Résultat attendu** : chaque cas, son refus (autorisation, `siret_invalide`, `siret_hors_du_siren`, `etablissements_siret_par_societe`, `siret_reserve`, `societe.pas_active`, `nom_obligatoire`, `code_invalide`, `mot_de_passe.incorrect`, autorisation `proprietaire`) ; aucune requête à l'API Sirene (`Http::assertNothingSent()`) ; base inchangée. Une création acceptée, une refusée par le répertoire (fermé, inconnu) ou par une règle de la base : une seule requête (`Http::assertSentCount(1)`).
- **Variantes d'isolation** : autre société : P de A tape le NIC d'un établissement de B : le SIRET se compose avec le SIREN de A ; une requête part, pour ce SIRET composé, qui est inconnu (`siret_inconnu_au_repertoire`) ; aucune requête pour un SIRET de B, rien de B n'est lu ni dit. Compte d'un cabinet (L46) : `page.introuvable` avant toute requête.

#### `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_controles_de_piliqi_avant_la_lecture_du_repertoire`
- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** : `societe-et-etablissements.md` · La société ferme elle-même un établissement et le ; `societe-et-etablissements.md` · Chaque nouvel établissement, changement de SIRET ou réouverture.
- **Données de départ** : `JeuDIsolation` du module 1 ; A2 fermé temporairement ; A8 fermé au SIRET fermé au répertoire ; `Http::fake`, `Http::preventStrayRequests()`.
- **Geste** : `POST /societe/{societe}/etablissements/{etablissement}/reouverture`, un cas par ligne : AS sur A2 hors de sa portée ; AS sur A1 sans « Établissements : créer… » ; P avec un faux mot de passe ; P sans mot de passe ; P sur A1 ouvert ; P sur un établissement cédé ; société suspendue ; uuid inconnu ; P de B sur A2 ; P avec un faux mot de passe sur A8.
- **Résultat attendu** : chaque cas, son refus (`page.introuvable`, autorisation, `mot_de_passe.incorrect`, `pas_ferme`, `ne_se_rouvre_pas`, `societe.pas_active`) ; aucune requête à l'API Sirene ; base inchangée. Acceptée, ou refusée par le répertoire : une seule requête.
- **Variantes d'isolation** : autre société (P de B, `page.introuvable`, rien lu) ; autre établissement (AS, `page.introuvable`) ; compte d'un cabinet (L46) et expert-comptable déclaré (L50) : `page.introuvable`, aucune requête.

#### `tests/Feature/Tenancy/CreerUnEtablissementTest` · `test_entree_du_repertoire_envoyee_par_l_ecran_refusee`
- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** : `societe-et-etablissements.md` · À la création, PILIQI propose la liste des ; `cahier/2` · `etablissements.etablissements_adresse_du_repertoire`.
- **Données de départ** : `JeuDIsolation` du module 1 ; `Http::fake` (CAVE FERRAND …00038, l'entrée en diffusion partielle …00095, une entrée fermée, un SIRET inconnu).
- **Geste** : P appelle `POST /societe/{societe}/etablissements` avec un champ `repertoire` forgé (« 1 rue Inventée », 97150, commune 97801, Marigot, 69.20Y en NAF 2025, actif), pour chacun des quatre SIRET ; puis `repertoire` à `null`.
- **Résultat attendu** : chaque fois, saisie forgée : `ErreurTechnique` journalisée avec « champ inconnu : repertoire », alerte `refus.base.structure` (« Cette opération n'a pas pu être enregistrée. Rien n'a été modifié. »), HTTP 422 ; aucune requête à l'API Sirene ; base inchangée.
- **Variantes d'isolation** : sans objet : la saisie forgée ne lit que la société de la session.

#### `tests/Feature/Tenancy/RepertoireSireneTest` · `test_la_liste_du_repertoire_seulement_a_qui_cree_un_etablissement_de_sa_societe`
- **Lot** : L11.
- **Groupe** : aucun.
- **Règles protégées** : `societe-et-etablissements.md` · À la création, PILIQI propose la liste des ; `isolation-et-lectures.md` (lectures hors de la société).
- **Données de départ** : `JeuDIsolation` du module 1 ; `Http::fake` pour les SIREN de A et de B.
- **Geste** : la page « Créer un établissement » (`GET /societe/{societe}/etablissements/creer`), qui lit la liste du répertoire, ouverte par P, AT, AS, R, V, O de A et P de B ; puis la même page avec un paramètre `siren` (celui de B) ajouté à la demande.
- **Résultat attendu** : P et AT de A : une seule requête à l'API, pour le SIREN de A ; la liste n'a que ses établissements actifs. AS, R, V, O : la page n'est pas ouverte (`page.pas_ouverte`), aucune requête. Avec le paramètre `siren`, la liste est vide et aucune requête ne part, pour aucun SIREN (comme la maquette : un argument ne rend rien). Sans session : renvoi à la connexion, aucune requête.
- **Variantes d'isolation** : autre société : P de B ne reçoit que la liste de B ; rien de A n'est lu. Compte d'un cabinet (L46) et expert-comptable déclaré (L50) : aucune requête pour la société du client.

#### `tests/Feature/Tenancy/ModifierUnEtablissementTest` · `test_diffusion_partielle_voie_complement_et_code_postal`
- **Lot** : L11 ; L46 ajoute la variante du cabinet ; L50 celle de l'expert-comptable déclaré.
- **Groupe** : aucun.
- **Règles protégées** : `societe-et-etablissements.md` · Un établissement en diffusion partielle (nom et adresse ; `societe-et-etablissements.md` · À la création, PILIQI propose la liste des ; `cahier/2` · `etablissements.etablissements_adresse_du_repertoire`.
- **Données de départ** : `JeuDIsolation` du module 1 ; A3 créé en diffusion partielle (…00095, commune 69266, Villeurbanne), code postal 69100.
- **Geste** : par `PATCH /societe/{societe}/etablissements/{etablissement}` : P envoie la voie « 10 rue des Capucins », un complément vide et le code postal 69120 ; AT, la voie « 4 rue Neuve » ; puis la ville « Lyon », la commune 69381, la commune 69266 (la même), une ville vide.
- **Résultat attendu** : voie, complément et code postal gardés ; une entrée `etablissement_modifie` au journal d'audit par geste ; commune, ville, même inchangées, ou vides : `refus.etablissements.commune_du_repertoire` (texte ci-dessus), A3 inchangé ; la fiche montre le formulaire des trois champs à P et AT, la commune en lecture seule.
- **Variantes d'isolation** : autre établissement : AS (sélection sans A3) et R de A1 : `page.introuvable`, rien ne dit que A3 existe. Autre société : P de B : `page.introuvable`. Compte sans la case : un administrateur de tous les établissements sans « Établissements : créer… » voit la fiche sans formulaire ; sa demande rend `refus.autorisation`. Établissement fermé : ni formulaire ni écriture. Cabinet (L46), expert-comptable déclaré (L50) : `page.introuvable`.

#### `tests/Feature/Authorization/GestesProposesTest` · `test_afficher_un_ecran_n_ecrit_rien`
- **Lot** : L11 ; chaque lot ajoute ses écrans.
- **Groupe** : aucun.
- **Règles protégées** : `ecrans.md` · Un écran de l'espace courant que le compte ; CLAUDE.md, point 8 (un geste qui ne change que l'affichage n'appelle jamais le serveur).
- **Données de départ** : `JeuDesEcransDuModule1` ; chaque compte dans chacun de ses espaces.
- **Geste** : ouvrir chaque page du module 1 (Comptes, fiche d'un compte, Établissements, fiche d'un établissement, création, journal d'audit) pour chaque compte, chaque compte et chaque établissement de sa société, et un d'une autre société.
- **Résultat attendu** : l'empreinte de toute la base (nombre de lignes et contenu de chaque table) est la même avant et après ; la policy n'écrit jamais : une écriture dans une policy lève une exception, journalisée, et la page rend une erreur technique, jamais une écriture silencieuse.
- **Variantes d'isolation** : chaque compte de chaque société, sur ses lignes et sur celles d'une autre société.

## 7. Phrases de règles proposées

`societe-et-etablissements.md` :
- l. 36, remplacer « (nom et adresse cachés au public) » par « (adresse exacte cachée au public, la commune restant diffusée ; pour un entrepreneur individuel, aussi ses nom, prénoms, pseudonyme, enseigne et nom commercial) ».
- l. 41, après « … le code postal dans le territoire de la commune du répertoire. » : « Elles se modifient ensuite sur sa fiche ; sa commune et sa ville ne changent qu'avec son SIRET. »
- l. 22, après « après le contrôle de son établissement au répertoire Sirene » : « relu à chaque réouverture, après les contrôles de PILIQI (autorisation, mot de passe) ; un établissement fermé ou inconnu au répertoire ne se rouvre pas ».
- Nouvelle ligne sous « Création des autres établissements » : « La liste des établissements du répertoire ne se lit que pour le SIREN de la société du compte, et seulement par un compte qui peut y créer un établissement ; aucune entrée du répertoire ne se reçoit de l'écran. »

`ecrans.md` :
- « Afficher un écran ou proposer un geste n'écrit jamais : les gardes lisent la base sans pouvoir y écrire, et une écriture y est une erreur technique. »

`demonstration.md` :
- l. 25 ou 31 : « Tout changement de compte (« Qui regarde », une étape du parcours guidé, « Réinitialiser ») efface les messages du compte d'avant ; seule la confirmation du changement reste. »

## 8. Fichiers changés

30 fichiers (`git diff --stat` : 2092 lignes ajoutées, 617 retirées), sous `maquette-et-cahier/` :
- Base : `maquette/demo/base/gestes/m01.js`, `base/declencheurs/p01.js`, `base/serveur.js`, `base/gestes.js`, `base/autorisations.js`, `base/services-simules.js`.
- Écrans et page : `maquette/demo/app-m1.js`, `app-ui.js` et `app-real.js` (D8), `demonstration.js`, `messages-fr.json`, `fictif/numeros-fictifs.json`, `build.py` ; les deux pages construites `piliqi-demo.html` et `piliqi-demo-publique.html`.
- Tests Node : `tests/base/gestes.test.js`, `gestes-des-ecrans.test.js`, `services.test.js`, `serveur.test.js`, `jetons.test.js`, `cas/etablissements.js`, `plateau.js`, `charger.js`.
- Tests en navigateur : `tests/etablissements.js`, `publique.js`, `qui-regarde.js`, `gestes-montres.js`.
- Cahier : `cahier/6-correspondance-base-maquette.md`, `PLAN-BASE-DANS-LE-NAVIGATEUR.md` (1.2, 1.8, 1.9, 1.11, module 1), `en-cours/MODULE-1.md`.

`cahier/6` : lignes 112, 121, 126, 128, 290, 293, 294 ; ligne « Gestes proposés » (D6, D7) ; deux lignes nouvelles (« Service extérieur lu après les contrôles de PILIQI », « Ce que les écrans lisent des gestes et du répertoire ») ; phrase D8 dans « Démonstration seule » (tout changement de compte) ; les deux tests de PILIQI proposés au § 6 qui n'étaient cités nulle part le sont : `test_diffusion_partielle_voie_complement_et_code_postal` (ligne `etablissements_adresse_du_repertoire`) et `test_afficher_un_ecran_n_ecrit_rien` (ligne « Gestes proposés »). Les six clés de PILIQI nouvelles qu'il cite n'ont pas encore leur entrée dans `cahier/7` : C16 les note (note, pas échec), en attendant le report du § 6.

## 9. Contrôles

- `python3 -B maquette/demo/build.py` et `--publique` : C0 à C16 passent.
- `node --test 'tests/base/*.test.js'` (depuis `maquette/`) : 2829 tests, 2829 verts.
- Tests en navigateur relancés pendant le travail (`etablissements.js`, `publique.js` 64 OK, `qui-regarde.js` 29 comptes et le pas D8 des autres chemins, `gestes-montres.js`, `auts.js`, `comptes.js`, `isolation-des-panneaux.js`, `marques.js`, `soc-flows.js`) : « aucune erreur ».
- `bash maquette/run-all.sh`, sur l'état final : « TOUT EST VERT : reconstruction, base et 36 tests en navigateur », code 0 (sortie : `correction-3/run-all.out`).

## 10. Points ouverts

- Règle l. 121 : « Une revérification qui lit un autre territoire pour le même établissement alerte le propriétaire et l'éditeur. » La réouverture relit le répertoire mais ne compare pas le territoire relu, et n'alerte pas. Hors de la consigne ; à faire avec les alertes.
- Règle l. 123 : « Une revérification négative après la validation alerte … sans rien bloquer. » La consigne fait refuser la réouverture d'un SIRET fermé ou inconnu. J'ai suivi la consigne et la l. 22 (« le rouvre … après le contrôle de son établissement au répertoire Sirene »). La l. 123 vise une revérification périodique, pas la réouverture. À confirmer par l'éditeur.
- `D7-ecran` et `D7-type` : mutants équivalents (§ 2, D7). Aucun état atteignable ne les distingue.
- Règle l. 36 : écart sur l'enseigne (§ 2, D4), phrase proposée au § 7.
