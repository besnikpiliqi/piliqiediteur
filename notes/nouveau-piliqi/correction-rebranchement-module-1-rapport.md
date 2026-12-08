# Correction du rebranchement du module 1 (première correction)

Branche `claude/sauvegarde-maquette-cahier`, tête 4722d921, copie `scratchpad/maquette`. Aucun commit, aucune commande git qui écrit.

## Résumé

- Fait, chaque correction prouvée par des mutations sur des copies hors de git :
  - étape 0, le harnais (I3.1 à I3.5, I3.12) ;
  - F1 (5 mutations tuées) ;
  - F2 (18 tuées) ;
  - I1 (15 tuées) ;
  - l'identifiant de connexion, selon les décisions du coordinateur (geste `compte.afficher_identifiant`, écrans, recherche) ;
  - M2, première partie ;
  - les documents : `cahier/6`, `cahier/2` (F2 seulement), le plan (1.2, 1.8, 1.11, 1.17, module 1) et `MODULE-1.md` (1.18 décoché, restes listés).
- Pour l'identifiant, M2 et l'étape 0 : 27 mutations, 26 tuées, une survivante équivalente expliquée.
- Résultats finaux :
  - construction et `--publique` : C0 à C16 passés ;
  - tests de la base : 2785 sur 2785 ;
  - `run-all.sh` : « TOUT EST VERT », code 0, 36 tests en navigateur comptés.
- Non corrigés, comme demandé : I2, I3.6 à I3.11, M1, M2 seconde partie, M3 à M7, les écarts avec les images.
- Règles : deux phrases proposées pour `comptes-et-equipe.md` (section « Phrases de règle proposées »). Trois questions au coordinateur (section « Questions »).

## Départ

- `bash maquette/run-all.sh` sur la tête non modifiée : « TOUT EST VERT », code 0, 7 min 15 s (`runall-depart.log`). Ce vert ne prouvait rien : 27 tests en navigateur n'étaient pas comptés.

## Journal des étapes (tenu au fil du travail)


### Étape 0. Harnais (I3.1 à I3.5, I3.12)

Constat sur la tête (vérifié avant de corriger) :
- `run-all.sh` ne comptait que la construction, les tests de la base et une partie des tests en navigateur. Vingt-sept tests n'avaient aucun code de sortie, ou n'étaient pas lus. Exemple : `soc-flows` écrivait « ÉCHEC » et sortait avec le code 0.
- `qui-regarde.js` avait des vérifications qui ne pouvaient pas échouer :
  - l. 27 : une tautologie ;
  - l. 51 : la regex `\\b\\d{8}\\b`, doublement échappée dans une fonction passée à `page.evaluate`, cherchait une barre oblique inverse suivie de « b » ;
  - l. 53 : laissait passer tout responsable ;
  - l. 73-76 : `if (lien)` sautait la vérification si le lien manquait, et le contrôle « ne casse pas » se contentait de plus de 20 caractères.

Correction :
- `run-all.sh` réécrit selon le plan 1.17 :
  - `set -euo pipefail` et une étape par commande, chacune avec son journal `out/<nom>.log` ;
  - la liste explicite des 36 tests en navigateur (`TESTS_EN_NAVIGATEUR`), lancés quatre à la fois, chacun avec son `.code` ;
  - un test que la construction n'a pas pu servir compte comme échec ;
  - à la fin, la liste des échecs et le code 1, ou « TOUT EST VERT » et le code 0.
- Chaque test en navigateur sort maintenant avec 1 en cas d'erreur. Ajouté (`process.exit(errs.length ? 1 : 0)` ou l'équivalent) dans : `charges-v7`, `charges-validee`, `etab-flows`, `cab-flows`, `cab-graph`, `totaux`, `livre`, `dash`, `etab-routes`, `occasion`, `vente-form`, `cab-compta`, `soc-mobile`, `etab-mobile`, `soc-flows`, `cab-routes`, `cab-liens`, `retour`, `hidden-actions`, `bulle`, `listes`, `flows`, `auts` et `debord.js`. `bulle` et `listes` écrivent aussi le nombre de cas faux. `debord.js` échoue sur tout débordement et sur toute erreur de page.
- `qui-regarde.js` :
  - l. 27 : chaque bouton `[data-qui-compte]` est désactivé si et seulement si son compte n'est pas actif (`Demonstration.comptes()`) ;
  - la regex à 8 chiffres est réparée ;
  - l'état du mot de passe se vérifie carte par carte (`data-role`), hors la carte du lecteur, et le texte hors des cartes à part. Règle vérifiée : le propriétaire voit toutes les cartes, un responsable seulement celles de ses vendeurs et observateurs, les autres aucune ;
  - les visites couvrent l'accueil, « Comptes », la fiche de chaque compte et l'équipe de chaque établissement ;
  - l'étape de L. Marchand exige le lien (`t.expect(lien !== null)`). Sa fiche doit porter le titre de sa carte. La page d'un autre module doit montrer exactement `Messages.texte('page.introuvable')`.
- Premier passage de `run-all.sh` après la réécriture (`runall-etape0.log`, 2 min 32 s, code 1) : un seul échec, `qui-regarde`. La visite nouvelle de l'équipe montrait à L. Robin sa propre carte, que la base lui montre à bon droit (la vue de l'équipe va au compte lui-même). La carte du lecteur est donc exclue de la vérification. Le test n'est pas affaibli : seules les cartes des autres comptes y sont soumises.

### F1. Panneau et barre latérale d'un établissement hors de la portée ; clé tirée du nom

Constat sur la tête (sonde de la revue rejouée par le nouveau test avant correction) :
- M. Joseph (LYO) sur `{v:'m', g:'FDF', t:'equipe'}` : la barre latérale disait « Fort-de-France · Martinique · FDF » avec le menu, et la page « Accès refusé. Cet établissement n'est pas ouvert à votre compte. ».
- Le vendeur homonyme « M. Joseph » créé à FDF recevait la clé `mjoseph` (`CLE_DU_NOM`), donc la route et la barre de Lyon.

Correction :
- `demo/app-etab.js` :
  - `etablissementLuIci(d, g)` rend l'établissement de la route seulement si `Lire.ici('etablissements')` le rend (la portée de la session) et s'il a ses écrans d'aujourd'hui ; sinon null ;
  - `viewEtab` commence par cette garde et, si elle échoue, rend `pasOuverte()`, l'alerte du catalogue « Page introuvable. ». Le texte « Accès refusé… » est supprimé ;
  - `sideEtab` commence par la même garde. Hors de la portée, la barre est celle de l'espace du compte : `sideSoc` pour le propriétaire et les administrateurs, ou la barre du seul établissement d'un membre. Elle ne dit rien de l'établissement demandé. Dans la portée, le nom et le code de l'en-tête viennent de `Lire.ici` (`ici.nom`, `ici.code`), et `data-r` est écrit avec `ici.code`, jamais avec le code de la route.
- La clé d'une personne :
  - `demo/fictif/fictif.js` : `outils.designerLeCompte(cle, uuid)` (clé en minuscules, uuid valide, sans doublon, uuid présent dans `users` à la fin) et `FICTIF.comptesDuJeuDeDepart(secret)`, une table figée clé → uuid par secret ;
  - `demo/fictif/m01.js` : chaque compte du jeu de départ est désigné ;
  - `demo/demonstration.js` : `cleDuJeuDeDepart(uuid)` et `compteDuJeuDeDepart(cle)`. `compteDe(nom)` lève une `ErreurTechnique` (motif `demonstration`) quand plusieurs comptes portent le nom. L'arrivée connecte `compteDuJeuDeDepart('cferrand')` ;
  - `demo/app-session.js` : `CLE_DU_NOM` est supprimé, et `cleDuCompte(compte)` rend la clé du jeu de départ ou `'u:' + uuid`. `personne(cle)` lit le nom par `Lire.parUuid('users', uuid)` (dans la portée) : un auteur hors de la portée n'est pas nommé (« Un compte ») ;
  - `Pont.compteDe` et `A.resetok` (`app-ui.js`) désignent par la clé ;
  - `outils/verifier.py` : la liste blanche de C7 admet `cleDuJeuDeDepart` et `compteDuJeuDeDepart` ;
  - `tests/m1-outils.js` : `uuidDuCompte` lève si le nom ne désigne pas exactement un compte.

Test ajouté : `maquette/tests/isolation-des-panneaux.js`, inscrit dans `run-all.sh`.
1. Les comptes actifs d'une entreprise : chacun essaie le tableau de bord, l'équipe et les factures de chaque établissement que sa portée ne lit pas, dans toutes les sociétés (1 194 essais). Attendu :
   - l'alerte vaut exactement `Messages.texte('page.introuvable')` ;
   - la page entière (textes et attributs, barre latérale comprise) ne contient ni le nom de l'établissement, ni son code (mot du texte, ou `"g":"CODE"` dans le HTML), ni son SIRET (brut ou espacé), ni son uuid.
   Les comptes d'un cabinet restent sur la même route dans l'espace du cabinet (`body.dataset.sp === 'cab'`, module 13) et n'ouvrent jamais le panneau d'un établissement.
2. Les cas de la revue :
   - M. Joseph sur l'équipe de FDF ;
   - L. Ferrand sur l'équipe et le tableau de bord de LYO ;
   - et, en contrôle positif, la barre de son propre établissement qui le nomme.
3. L'homonyme, un vendeur « M. Joseph » créé à FDF :
   - sa clé est `u:<uuid>` ;
   - il ne lit que FDF et ne voit rien de Lyon ;
   - `Demonstration.compteDe('M. Joseph')` lève ;
   - « Voir comme » `mjoseph` connecte toujours le responsable de Lyon.
4. La clé `cferrand` tient après un rechargement et après « Réinitialiser », qui fait disparaître l'homonyme.
5. Sans IndexedDB, la base s'ouvre en mémoire, la clé est `cferrand` et la page n'a aucune erreur.

Preuves par mutation (`muter.py`, `mutations-f1.json`, une copie `cp -r` hors de git par mutation, reconstruite puis testée). Les cinq mutations sont tuées (code 1) :
- `F1-vue-sans-garde` (garde de `viewEtab` retirée) : « J. Morel sur HTL (dash) : pas d'alerte « Page introuvable. », son nom, son code… » ;
- `F1-garde-sans-portee` (l'établissement lu dans `ETABS` au lieu de `Lire.ici`, comme avant) : « H. Perrin sur PAR … son nom, son code » et « mjoseph sur FDF (equipe) : la barre latérale ne nomme pas l'établissement » ;
- `F1-barre-sans-garde` (barre écrite avec la fiche de la route) : « J. Morel sur HTL (dash) : son code … » ;
- `F1-cle-du-nom` (clé tirée du nom, comme `CLE_DU_NOM`) : « l'homonyme a pour clé « u: » et son uuid (mjoseph) » ;
- `F1-homonyme-sans-refus` (`compteDe` rend le premier) : « Demonstration.compteDe(« M. Joseph ») lève : deux comptes portent ce nom (rendu) ».

Constat sans correction, hors du périmètre : les routes `{v:'m'}` d'un compte d'un cabinet affichent les écrans du cabinet. Exemples :
- la liste de ses clients ;
- « Dossier 0633 SAS Lebrun Mobile » pour Claire D. sur `{v:'m', g:'LYN', t:'equipe'}`.
Ces écrans sont ceux du module 13. Le test vérifie seulement qu'aucun compte d'un cabinet n'ouvre le panneau d'un établissement.

Ce que ce test ne vérifie pas : que le dossier montré à un compte du cabinet sur `g=X` est bien celui d'un client lié à son cabinet. Le second contrôle ou le module 13 le vérifiera.

### F2. `etablissement.creer` lit le répertoire Sirene simulé ; le client ne donne plus ni territoire, ni commune, ni code d'activité

**Ce qui est fait**

1. Répertoire simulé (plan, 1.11), avancé au module 1 : `maquette/demo/base/services-simules.js`, chargé juste après `base/messages.js` (`fichiers-de-la-page.json`). Son entrée est la clé `repertoire` de chaque SIRET de `demo/fictif/numeros-fictifs.json`, avec :
   - enseigne ;
   - adresse et complément ;
   - code postal, code officiel de commune et ville ;
   - code d'activité et nomenclature (`naf_rev2`, `naf_2025`) ;
   - état (`actif`, `ferme`) ;
   - diffusion partielle.

   Chaque entrée se contrôle au chargement. Une entrée mal formée arrête la page (`ErreurTechnique`, motif `services`). C'est le cas :
   - d'un champ en trop ou en moins ;
   - d'un code d'activité sans sa nomenclature, ou d'une nomenclature hors de la liste ;
   - d'un état inconnu ;
   - d'une entrée en diffusion partielle qui donne l'enseigne, la voie, le complément ou le code postal ;
   - d'un SIRET en deux entrées.

   Le serveur lit `Services.insee.etablissement(siret)`. Les écrans n'ont, par la façade `SERVICES_DES_ECRANS` (`build.py`, `NOMS_PUBLICS` et `FACADES`), que `Services.insee.etablissements(siren)` : la liste des établissements actifs d'un SIREN.
2. Nouveaux SIRET fictifs :
   - les tuiles libres de l'image acceptée : Cave Ferrand …00038, Cayenne …00053 ;
   - les anciens `FICHE_SOC.sirene` (…00022 Lebrun, …00045 et …00060 Mobile Express, …00026 Troc) ;
   - un établissement fermé au répertoire, …00087 ;
   - un établissement en diffusion partielle, …00095 : commune 69266 Villeurbanne, code 47.11G de la NAF 2025, sans voie ni code postal.

   Chaque établissement de `fictif/m01.js` lit désormais son adresse, son code postal, sa commune, sa ville et son code d'activité au répertoire. Il lève si l'entrée manque, n'est pas active ou est en diffusion partielle. `CODES_DE_COMMUNE` et les adresses écrites en dur sont supprimés.
3. `etablissement.creer` (`base/gestes/m01.js`) :
   - `avant` pose toujours `repertoire`, l'entrée du SIRET saisi ou `null`. Le serveur fusionne `{...donnees, ...ajout}`, si bien qu'une entrée envoyée par l'écran est toujours remplacée.
   - Les champs reçus se limitent à nom, code, siret, adresse, complement_adresse, email, activites, proprietaire_vend et mot_de_passe. Tout autre champ est une saisie forgée (`ErreurTechnique` motif `saisie`), refusée en `refus.base.structure`, le détail à la console : `code_commune`, `code_postal`, `ville`, `territoire`, `pays`, `diffusion_partielle`, `code_activite`, `nomenclature_activite`, `etablissement_verifie_le`, `etat`, `enseigne`.
   - Ordre des contrôles :
     1. SIRET invalide ;
     2. hors du SIREN ;
     3. déjà dans la société ou réservé ;
     4. `refus.etablissements.siret_inconnu_au_repertoire` (nouveau) ;
     5. `refus.etablissements.siret_ferme_au_repertoire` (nouveau) ;
     6. hors diffusion partielle, une voie ou un complément tapés : `refus.etablissements.adresse_du_repertoire`.
   - Le répertoire donne l'adresse, le code postal, la commune, la ville, le code d'activité, la nomenclature et la diffusion partielle. En diffusion partielle, seule la ligne d'adresse (voie et complément) vient de la saisie.
   - Le territoire se lit à la commune du répertoire, à défaut à son code postal.
   - `etablissement_verifie_le` est l'instant de la création, que seule une entrée active atteint.
   - `codeDActiviteDuRepertoire` est supprimé.
4. Écran (`demo/app-m1.js`) :
   - Les tuiles sont les entrées actives, diffusées et libres du SIREN (deux dans la démonstration).
   - « Saisir un NIC » ne demande plus que le NIC et la voie. La voie n'est à taper qu'en diffusion partielle, ce que dit la bulle. Un NIC qui est celui d'une tuile renvoie à la tuile, sans appel au serveur.
   - L'écran n'envoie plus ni adresse du répertoire, ni code postal, ni ville, ni commune, ni code d'activité, ni diffusion partielle : seulement la voie tapée d'un NIC saisi.
   - Le territoire montré avant la création se lit comme le serveur le relira. Pour un code hors de PILIQI (98…, Monaco, Nouvelle-Calédonie, Polynésie, Wallis-et-Futuna) ou illisible, il est `null` et s'écrit « Hors des territoires de PILIQI », jamais « Métropole ». Celui d'un NIC saisi s'écrit « Lu au répertoire Sirene à la création ».
   - La nomenclature s'écrit d'après la colonne, « NAF rév. 2 » ou « NAF 2025 », sur la carte, la fiche et l'assistant.
   - `villeEnMinuscules`, `villeDeLEntree`, `territoireDeLaCommuneM1`, la branche `tuile-sirene--prise` et `FICHE_SOC.sirene` (`app-real3.js`) sont supprimés.
5. Aucun geste d'affichage n'appelle le serveur pour lire un NIC tapé (`CLAUDE.md`, point 8). Le serveur le lit au répertoire à la création, et l'écran montre son refus dans l'alerte de l'étape.

**Faits de l'INSEE, avec leurs sources**

- Diffusion partielle, statut P. Sont masqués :
  - le nom, les prénoms, le pseudonyme, l'enseigne, le nom commercial ;
  - l'adresse exacte dans la commune et la géolocalisation.

  « Les autres informations [...] restent diffusées », dont la commune et le code APE. Sources :
  - insee.fr, « Diffusion partielle des données » : https://www.insee.fr/fr/information/7456564 ;
  - insee.fr, https://www.insee.fr/fr/information/7076590 : les éléments de localisation autres que la commune restent masqués ; l'APE reste diffusé.
- API Entreprise, catalogue « Adresse établissement en open data » (entreprise.api.gouv.fr) : la voie, le code postal, le complément, le cedex et les lignes d'adresse sont « [ND] » ; « la commune reste diffusible ».
- www.sirene.fr est bloqué depuis cette session.
- D'où l'entrée en diffusion partielle du répertoire simulé : sans enseigne, voie, complément ni code postal (`null`) ; avec la commune, la ville et le code d'activité.
- Codes NAF 2025 employés, vérifiés sur insee.fr :
  - 47.25Y « Commerce de détail de boissons » : https://www.insee.fr/fr/metadonnees/naf2025/sousClasse/47.25Y ;
  - 47.11G « Commerce de détail non spécialisé à prédominance alimentaire en magasin de moins de 120 m² » : https://www.insee.fr/fr/metadonnees/naf2025/sousClasse/47.11G ;
  - 47.71Y « Commerce de détail d'habillement » : https://www.insee.fr/fr/metadonnees/naf2025/sousClasse/47.71Y.

**Tests ajoutés ou retournés**

`tests/base/gestes.test.js`. Le monde des tests a son répertoire, `plateau.js` (`REPERTOIRE`, `REPERTOIRE_DU_MONDE`, injecté au chargement par `chargerLaPage({ repertoire })`). Les scénarios de création se réécrivent sur les entrées du répertoire, sous les mêmes noms quand le sens tient :
- ville vide, 100 et 101 caractères ;
- codes postaux 4 chiffres, 00100 et 01000 ;
- commune invalide ;
- commune et code postal de territoires différents ;
- Corse ;
- Monaco, Nouvelle-Calédonie, Polynésie ;
- Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon ;
- Guadeloupe, Martinique, La Réunion, Guyane, Mayotte.

Scénarios nouveaux :
- « établissement : la commune du répertoire se garde » ;
- « … le code d'activité du répertoire et l'e-mail tapé se gardent, l'établissement est vérifié » ;
- « … un code d'activité de la NAF 2025 se garde en naf_2025 » ;
- « … SIRET inconnu au répertoire Sirene » ;
- « … SIRET inconnu au répertoire Sirene, avec une entrée forgée par l'écran » ;
- « … SIRET fermé au répertoire Sirene » ;
- « … une entrée forgée par l'écran est remplacée par celle du répertoire » ;
- « … hors diffusion partielle, une adresse tapée est refusée » ;
- « … hors diffusion partielle, un complément d'adresse tapé est refusé » ;
- « … en diffusion partielle, son adresse se tape » ;
- « … en diffusion partielle, une adresse de 256 caractères » ;
- « … en diffusion partielle, le territoire est celui de la commune du répertoire ».

Retourné : « établissement : en diffusion partielle, il n'est pas vérifié au répertoire » devient « … il est vérifié au répertoire ».

Saisie forgée, nouveau test : « saisie forgée : à la création d'un établissement, un champ que donne le répertoire Sirene rend refus.base.structure, rien d'écrit, le détail à la console ». Il porte sur onze champs, en diffusion et en diffusion partielle.

`creerA3EnDiffusionPartielle` crée A3 sur l'entrée partielle, puis lui donne le code postal 69001 par `etablissement.modifier`. Les scénarios de modification en diffusion partielle restent inchangés.

`tests/base/services.test.js` (nouveau, 9 tests) :
- le chargement ;
- la nomenclature ;
- la forme et le type des champs ;
- l'état ;
- la diffusion partielle ;
- un SIRET en double ;
- `etablissement` et `etablissements` ;
- la façade des écrans.

Tests en navigateur :
- `tests/etablissements.js` :
  - les tuiles sont exactement 00038, 00053 et la saisie ;
  - la carte du territoire montre la commune, son code et « 47.29Z · NAF rév. 2 ».
- « Saisir un NIC » est réécrit :
  - ni code postal, ni ville, ni commune à saisir ;
  - un NIC d'une tuile renvoie à la tuile ;
  - la ligne « commune lue au répertoire Sirene à la création » ;
  - le récapitulatif sans « Métropole » ;
  - NIC invalide, déjà pris, inconnu, fermé ;
  - NIC en diffusion partielle créé avec la voie tapée, la commune 69266, la ville Villeurbanne, le code postal `null`, 47.11G et `naf_2025`, vérifié à l'instant ;
  - la fiche montre « NAF 2025 ».

  Les lignes 69, 76 et 82 à 105 d'avant sont ainsi retournées.
- Nouvelle étape : « le territoire montré avant la création se lit comme le serveur le relira, jamais la métropole par défaut ». Elle porte sur quinze entrées : 98735/98714, 98000, 98800, 98611, 00100, vide, 2C001, Saint-Martin, Corse, métropole, Guyane, Saint-Pierre-et-Miquelon, NIC saisi.
- `tests/publique.js` : la façade `Services` n'ouvre que `insee.etablissements`, gelée.
- `tests/livre.js` : la création de BAG et ROS n'envoie plus que nom, code, SIRET et activités.

**Documents**

`cahier/6` :
- lignes réécrites : `etablissements_code_postal_forme`, `_code_commune_forme`, `_ville_non_vide`, `_territoire_connu`, `_adresse_du_repertoire` ;
- `etablissements_code_activite_et_nomenclature` passe de « hors du module » à « valeur du code » (comptes : valeur du code 16, hors du module 24) ;
- deux lignes nouvelles dans « Contrôles hors de la base » (31 clés) ;
- C6 échouait sans elles (`node-f2b.log`).

`cahier/2` :
- descriptions de `etablissement_verifie_le` et de `diffusion_partielle` ;
- la note sur l'adresse du répertoire ;
- `schema.js` régénéré : seule sa `version` change.

**Résultats**

- `python3 -B demo/build.py` et `--publique` : écrits.
- `outils/verifier.py` : code 0.
- `node --test 'tests/base/*.test.js'` : 2722 tests, 2722 réussis.
- En navigateur, `etablissements.js`, `livre.js` (201 vérifications) et `publique.js` (56 OK) : code 0.
- Mutations (`mutations-f2.json`, 18) : en cours sur un instantané figé (`instantane-f2`).
- Mutation F2-verifie-sans-etat (`mutations-f2-bis.log`) : tuée. Les 18 mutations de F2 sont tuées.

### I1. Gestes montrés selon le rôle, et non selon le serveur

Constat sur la tête (rejoué par les nouveaux tests avant correction) :
- Les écrans du module 1 décidaient des gestes montrés par le nom du rôle (`qui().role`, `m.role`, statut du compte), pas par ce que le serveur accepte. Les sept lignes du tableau de la revue se reproduisent :
  - M. Joseph, responsable, voyait « Suspendre », « Retirer de la société » et « Redonner l'accès » sur sa propre carte, et sur A. Vidal une fois nommée responsable ;
  - L. Ferrand (administratrice sans « nommer ») voyait « Redonner l'accès » sur P. Lucien, et « Nommer responsable », « Suspendre » et « Retirer » sur J. Marie-Rose ;
  - L. Fontaine voyait « Suspendre » sur T. Girard, « Réactiver » sur E. Caron et « Réintégrer » sur B. Lemaire, suspendus et retirés par le propriétaire ;
  - L. Ferrand voyait « Fermer l'établissement » sur Fort-de-France ;
  - le serveur refuse chacun de ces gestes.
- Le geste permis manquait : L. Fontaine, qui nomme et retire les responsables, ne voyait pas « Retirer de la société » sur H. Perrin.
- Bogue trouvé au passage : une case cochée par le propriétaire et figée (désactivée) dans « Rôle et autorisations » d'un responsable ne partait pas avec le formulaire. Enregistrer la grille la décochait donc.

Correction :
- `demo/base/gestes/m01.js` : chaque geste du module appelle d'abord sa garde, fonction en lecture seule qui lève le refus du geste. Les gardes sont rangées dans un registre `__base.gardes` (défini une fois, avant « Notifications ») :
  - compte : `compte.nommer_responsable`, `compte.redonner_acces`, `compte.suspendre`, `compte.reactiver`, `compte.retirer`, `compte.reintegrer` (construits depuis `TRANSITIONS`), `compte.modifier` (vendeur ↔ observateur), `autorisations.cocher` (au moins une case modifiable) ;
  - établissement : `compte.creer.vendeur`, `compte.creer.observateur`, `compte.creer.responsable`, `etablissement.fermer`, `etablissement.rouvrir`, `etablissement.proprietaire_vend`, `etablissement.activites`, `etablissement.modifier` (nom, e-mail, téléphone), `etablissement.modifier.code` ;
  - société : `etablissement.creer`.
  - `passe()` n'avale que RefusMetier, RefusAutorisation et Introuvable ; une ErreurTechnique remonte.
  - `casesModifiables` rend, case par case, les cases qu'`autorisations.cocher` accepterait (limite du responsable, case du livre de police pour l'administrateur de tous les établissements, cases du rôle du membre).
- `demo/base/autorisations.js` : `gestesSur(compte, etablissement)`, `casesModifiables(compte, etablissement)`, `gestesSurLEtablissement(etablissement)` et `gestesDeLaSociete()`. Chacune lit sa cible dans la portée de la session (`lire.parUuid`) et rend `[]` hors de la portée. Elle ne garde que les gestes dont l'espace est celui de la session (`GESTES.definition(geste).espaces`) et dont la garde passe.
- `demo/app-m1.js` : chaque geste montré vient de ces fonctions.
  - Équipe : menu « ⋯ » et « Rôle et autorisations » de chaque carte ; « Créer un compte » et ses rôles ; « Je vends moi-même ici » désactivé quand le geste n'est pas proposé.
  - « Rôle et autorisations » : tuiles de rôle, cases (les autres figées) et bouton. Les cases figées et cochées partent dans `autorisations_gardees`.
  - Fiche d'un compte : menu « ⋯ ».
  - Établissements : menu de chaque carte, « Créer un établissement » et la page de création.
  - Fiche d'un établissement : nom, e-mail et téléphone en lecture seule hors `etablissement.modifier` ; code hors `etablissement.modifier.code` ; tuiles des activités et leur bouton hors `etablissement.activites` ; menu « Fermer » ou « Rouvrir ».
- Changements visibles à signaler :
  - l'ordre des refus d'`autorisations.cocher` devient « autorité, puis saisie » (la garde passe avant la lecture des cases demandées) ;
  - « Je vends moi-même ici » se montre désactivé, plutôt que caché, quand le geste n'est pas proposé ;
  - e-mail et téléphone de la fiche d'un établissement en lecture seule pour qui ne peut pas les modifier.

Tests ajoutés :
- `tests/base/gestes-des-ecrans.test.js` (nouveau, 4 tests) : l'égalité « proposé ⇔ accepté par le serveur », prouvée par essai sur une base neuve à chaque geste.
  - Comptes : 54 sessions des données fictives (52 valides), 342 paires (session, compte) ; pour `autorisations.cocher`, chaque case modifiable est essayée seule, et chaque case non proposée est refusée.
  - Établissements : 182 paires (session, établissement), plus `etablissement.creer` pour chaque session.
  - Variante : L. Ferrand reçoit « Établissements : créer… » et « Responsables : nommer… » (13 sessions) ; Fort-de-France propose `compte.creer.responsable`, `etablissement.fermer` et `etablissement.modifier`, Lyon rien.
  - Sans session : tout est `[]`.
- `tests/gestes-montres.js` (nouveau test en navigateur, ajouté à `run-all.sh`) :
  - pour C. Ferrand, L. Ferrand, M. Joseph, S. Haddad, L. Fontaine et H. Perrin, chaque carte d'équipe, chaque fiche de compte, chaque carte et chaque fiche d'établissement montrent exactement les gestes proposés ;
  - une étape par ligne du tableau de la revue : le geste caché, et le serveur qui le refuse ;
  - la case gardée : S. Haddad coche « Documents : télécharger » à R. Diallo, H. Perrin enregistre une autre case, la case reste ;
  - L. Fontaine : « Créer un compte » ne propose que « Responsable » ;
  - L. Fontaine retire H. Perrin par l'écran ; le serveur l'accepte ; « Réintégrer » apparaît ;
  - L. Ferrand autorisée à gérer les établissements : nom modifiable, code en lecture seule, activités verrouillées, « Fermer » ; le serveur refuse le code ;
  - L. Fontaine privée de « Établissements : créer… » : ni « Créer un établissement », ni la page de création ; le serveur refuse.

Test retourné :
- `tests/auts.js` l. 101 : il attendait que le propriétaire puisse cocher pour un vendeur toutes les cases de la grille, dont `charges.ajouter` et `tableau_de_bord.graphiques`, que la base refuse à un vendeur. Il attend maintenant ces deux cases figées. L'ancien test figeait un écran qui montrait des cases que le serveur refuse.

Mutations (`mutations-i1.json`, `mutations-i1-bis.json`, sur l'instantané figé `instantane-i1`) :
- Premier passage (`mutations-i1.log`) : 13 tuées sur 14. Survivante : `I1-ecran-creer-par-le-role` (« Créer un établissement » montré au propriétaire et à l'administrateur de tous les établissements). Aucune personne des données fictives ne distinguait le rôle de la garde.
- Étape ajoutée à `gestes-montres.js` : S. Haddad retire « Établissements : créer… » à L. Fontaine.
- Second passage (`mutations-i1-bis.log`) : `I1-ecran-creer-par-le-role` et `I1-ecran-page-de-creation-par-le-role` tuées.
- Les 15 mutations, toutes tuées :

| Mutation | Ce qu'elle casse | Résultat |
| --- | --- | --- |
| I1-ecran-suspendre-par-le-statut | menu d'un compte d'après son statut | tuée |
| I1-ecran-fermer-sans-garde | « Fermer » sur toute carte ouverte | tuée |
| I1-ecran-creer-par-le-role | « Créer un établissement » d'après le rôle | tuée (second passage) |
| I1-ecran-page-de-creation-par-le-role | page de création d'après le rôle | tuée |
| I1-ecran-code-comme-le-nom | code modifiable comme le nom | tuée |
| I1-ecran-cases-par-le-role | cases modifiables d'après le rôle | tuée (`auts.js`) |
| I1-ecran-cases-gardees-non-envoyees | cases figées non envoyées | tuée |
| I1-ecran-responsable-par-le-role | « Créer un compte » responsable d'après le rôle | tuée |
| I1-garde-statut-sans-decision | garde du statut sans l'auteur | tuée |
| I1-garde-fermer-sans-statut | garde de la fermeture sans le statut | tuée |
| I1-garde-cases-sans-limite | garde des cases sans la limite du responsable | tuée |
| I1-garde-vente-sans-lieu | garde de « Je vends » sans le lieu | tuée |
| I1-garde-code-comme-le-nom | garde du code comme celle du nom | tuée |
| I1-facade-sans-espace | façade sans le filtre de l'espace | tuée |
| I1-facade-hors-de-la-portee | façade qui lit hors de la portée | tuée |


### Identifiant de connexion (décisions du coordinateur ; revue I3.5)

Constat sur la tête :
- La base rendait déjà les identifiants par `Lire.ici('identifiants')`, d'après la règle (le sien ; le propriétaire, ceux des comptes qu'il voit ; le responsable, ceux des vendeurs et observateurs de son établissement ; jamais un autre à un administrateur). Aucun écran ne les lisait : « Comptes », l'équipe et la fiche d'un compte n'en montraient aucun, contre les images.
- Les tests figeaient cette absence : `comptes.js` l. 14, 38 et 86 (« aucun identifiant de connexion à l'écran »), `qui-regarde.js` l. 41, `soc-flows.js` l. 37-39.
- Le geste d'un administrateur pour voir un identifiant (`memident`, « Afficher l'identifiant », inscrit au journal, propriétaire prévenu quand le mot de passe est encore l'identifiant) avait disparu avec 2e142cb4. Son test « audit de l'affichage » (`soc-flows.js`, étape 5) aussi.
- Mutations de la revue : M2 (« Identifiant : 31872064 » sur les cartes d'équipe d'un administrateur) et M4 (un identifiant sur la fiche de tout compte). `qui-regarde` et `comptes` ne voyaient ni l'une ni l'autre.

Ce qui est fait :
- Base (`demo/base/gestes/m01.js`) : le geste `compte.afficher_identifiant`, de l'espace de la société, sans jeton.
  - Sa garde, `gardeDeLIdentifiant`, refuse d'abord `refus.comptes.identifiant_deja_lu` à qui lit déjà l'identifiant (le sien, celui que lit le propriétaire). Elle répond ensuite introuvable, hors d'un administrateur qui le demande pour un compte de membre de sa portée qui a un identifiant.
  - L'action inscrit `identifiant_affiche` (catégorie `acces`) au journal d'audit, sans l'identifiant : ni `anciennes` ni `nouvelles`.
  - Quand `mot_de_passe_est_l_identifiant` vaut vrai, elle prévient le propriétaire (`O.prevenir`, LP-16 ; `EVENEMENTS_DES_NOTIFICATIONS` reçoit `identifiant_affiche`), avec le nom du compte et celui de l'auteur, jamais l'identifiant.
  - Seule la confirmation le donne.
  - La garde s'inscrit au registre `__base.gardes.compte` : le geste n'est proposé que là où le serveur l'accepte (I1).
- Catalogue (`demo/messages-fr.json`) :
  - `confirmation.compte.afficher_identifiant` : « Identifiant de :nom : :identifiant. Votre demande est inscrite au journal d'audit. » ;
  - `notification.identifiant_affiche` : « :auteur a affiché l'identifiant de :nom, dont le mot de passe est encore l'identifiant. » ;
  - `refus.comptes.identifiant_deja_lu` : « Cet identifiant se lit déjà sur la fiche du compte. »
- Écrans (`demo/app-m1.js`). L'identifiant vient seulement de `Lire.ici('identifiants')` (`identifiantsLusM1`). Il est montré :
  - sur la carte de « Comptes » ;
  - sur la carte d'équipe ;
  - sur la carte du propriétaire de l'équipe ;
  - sur la ligne « Identifiant de connexion » de la fiche (« — » sinon).

  La recherche (« Nom ou identifiant », « Nom, rôle ou identifiant ») ne contient que les identifiants lus. Un identifiant que la personne ne lit pas n'entre ni dans le texte, ni dans un attribut, ni dans `data-s`.

  « Afficher l'identifiant » est dans le menu « ⋯ » de la fiche d'un compte seulement, quand `Autorisations.gestesSur` le propose.
  - C'est la place de l'ancien `memident`, une action de la fiche seule, que la décision du coordinateur reprend sans nouvelle image.
  - L'image acceptée de l'équipe (`B-equipe.html`) n'a pas cette entrée.
  - La carte d'équipe filtre donc ce geste (`GESTES_DE_LA_FICHE_SEULE_M1`). Il ouvre une fenêtre sans appel : « Votre demande s'inscrit au journal d'audit. Si le mot de passe de ce compte est encore son identifiant, le propriétaire en est prévenu. » Ensuite, un appel, la confirmation dans un toast, puis la fenêtre se ferme. La page ne garde pas l'identifiant.

  Le journal d'audit lit « Identifiant affiché » (`ACTIONS_D_AUDIT`). L'icône `h-hashtag` est ajoutée.
- Façade : `Autorisations.gestesSur` documente le nouveau geste (`base/autorisations.js`).

Tests ajoutés :
- `tests/base/gestes.test.js`, 14 scénarios « identifiant : … » :
  - l'administrateur le demande, le mot de passe encore l'identifiant : la confirmation le donne, le journal le tait (champs de l'entrée vérifiés, aucun 10000003 dans `journal_audit`, `traces_audit` ni `notifications`), le propriétaire est prévenu (`{nom, auteur}`) ;
  - mot de passe choisi : inscrit au journal, propriétaire non prévenu ;
  - deux demandes, deux entrées ;
  - compte retiré : permis ;
  - le sien : `identifiant_deja_lu` ;
  - un responsable : permis ;
  - un autre administrateur, le propriétaire, un compte hors de sa sélection, un compte d'une autre société, l'id interne : introuvable ;
  - le propriétaire pour un administrateur : `deja_lu` ;
  - l'expert-comptable pour le sien : `deja_lu` ;
  - un responsable depuis son établissement : `page.pas_ouverte`.
- `tests/base/attendus/gestes.json` : la ligne du geste (P `deja_lu`, AT et AS permis, PV, EC, public et MC@C2 introuvable, défaut `pas_ouverte`). `tests/base/isolation.test.js` : sonde du geste. `tests/base/gestes-des-ecrans.test.js` : le geste dans `GESTES_D_UN_COMPTE` (9 acceptés, 333 refusés).
- `tests/qui-regarde.js` :
  - la fenêtre « Qui regarde » est vérifiée sur son code (`#pop`), pas seulement sur son texte ;
  - pour chaque compte actif et chaque écran ouvert (accueil, « Comptes », chaque fiche, chaque équipe de sa portée), les identifiants montrés sont exactement ceux que la règle lui donne, calculés d'après les tables brutes (`__piliqi.lire`), jamais d'après ce que lisent les écrans. Tout nombre de huit chiffres du code de la page doit être un identifiant lisible. Chaque carte et chaque fiche lisibles doivent montrer le leur. Dans l'espace de la société, le propriétaire voit l'identifiant de chaque compte ;
  - nouvelle étape : C. Ferrand crée R. Second, responsable à Lyon, son mot de passe encore l'identifiant. Le propriétaire lit l'état de ce mot de passe ; M. Joseph, responsable à Lyon, voit la carte sans cet état. Les données de départ n'avaient aucun cas qui le prouve (voir la survivante REVUE-M3 ci-dessous).
- `tests/comptes.js` :
  - L. Fontaine : sur « Comptes », sa seule carte montre un identifiant, le sien ; sur l'équipe de chaque établissement de sa portée (PAR, MTR, VIN, 7 cartes), aucune carte n'en montre, et aucun nombre de huit chiffres n'est dans la page ; l'identifiant d'A. Morin tapé dans la recherche ne trouve rien ;
  - « Afficher l'identifiant » d'A. Morin : la fiche a un tiret et aucun nombre de huit chiffres ; la fenêtre s'ouvre sans appel, par le menu « ⋯ » ; un appel ; le toast donne l'identifiant ; la page ne le garde pas ; une entrée au journal, sans la valeur ; S. Haddad prévenu et lisant « Identifiant affiché » sans la valeur ;
  - T. Girard (mot de passe choisi) : une entrée, aucune notification ; S. Haddad le lit sur la fiche, sans bouton.
- `tests/gestes-montres.js` : l'entrée « Afficher l'identifiant » de la fiche compte comme `compte.afficher_identifiant` ; elle n'est pas attendue sur une carte d'équipe, et une carte qui porte `[data-a="m1identifiant"]` est un écart. C'est une exigence (le geste de la fiche seule), pas un relâchement : la mutation `ID-carte-sans-filtre` le prouve.
- `tests/qui-regarde.js` l. 21 : les uuid sont ôtés avant de chercher un nombre de huit chiffres dans `Demonstration.comptes()`. La cause est la même que dans `soc-flows`. Ce test ne pouvait pas échouer aujourd'hui (secret fixe du mode test), mais il l'aurait pu après un changement des données.
- `tests/soc-flows.js` :
  - l'étape 4 attend la carte de L. Fontaine seule avec son identifiant, et aucun autre nombre de huit chiffres (texte et attributs) sur « Comptes » et sur l'équipe ;
  - l'étape 5 « audit de l'affichage » est remise : identifiant caché sur la fiche, geste, confirmation ; au journal, une seule entrée, sans valeur d'avant ni d'après, et sans l'identifiant montré ; propriétaire prévenu ;
  - première forme de cette vérification : aucun nombre de huit chiffres dans l'entrée. Elle échouait une fois sur quelques passages (`runall-final-1.log`, `nav-soc-flows-uuid-4.log`). Hors du mode test, le secret du jeu de données est tiré à l'ouverture, et l'empreinte (64 caractères hexadécimaux) et les uuid d'une ligne ont des chiffres au hasard. La vérification cherche maintenant l'identifiant montré par le toast : six passages de suite, code 0 (`nav-soc-flows-audit-1.log` à `-6.log`). La mutation `ID-valeur-au-journal-soc-flows` (`mutations-id-d.log`) est tuée.

Tests retournés, la décision du coordinateur l'exige (l'identifiant se montre à qui le lit) :
- `comptes.js` l. 14 : les 7 cartes montrent l'identifiant brut ; la recherche par celui de D. Roux trouve sa carte seule, sans appel ;
- `comptes.js` l. 38 : les 3 cartes de Lyon montrent le leur, la carte du propriétaire celui de C. Ferrand, « Nom ou identifiant », la recherche par celui d'A. Vidal ;
- `comptes.js` l. 86 : la carte de N. Essai montre l'identifiant de la confirmation, égal au brut ;
- `qui-regarde.js` l. 41 : remplacé par la vérification exacte ci-dessus ;
- `soc-flows.js` l. 37-39 : comme dit à l'étape 4.

### M2 (première partie). Une erreur technique d'un geste ne s'affiche plus telle quelle

- `demo/app-ui.js`, `lancer` : l'échec d'un geste écrit le détail à la console (« PILIQI (démonstration) : erreur d'un geste ») et montre le texte de `refus.base.structure` du catalogue, jamais `err.message`.
- Test (`comptes.js`) : un bouton `m1acces` resté sur un compte absent. Le toast porte le texte de `refus.base.structure`, sans mot technique (`TypeError`, `undefined`, `null`, `Cannot`). L'erreur de la console est retirée de `t.erreurs` et vérifiée.
- Seconde partie non faite (hors de la tâche) : les gestionnaires qui relisent le compte et disent son absence par un refus du catalogue (`A.m1nommer`, `A.m1acces`, `A.m1identifiant`… lisent encore `c.uuid` d'un compte `null`).

### Preuves par mutation de l'identifiant, de M2 et de l'étape 0

Faites sur l'instantané figé `instantane-id` (copie `cp -r` hors de git, reconstruite à chaque mutation). Listes : `mutations-id-a.json` à `mutations-id-e.json` ; journaux `.log` du même nom. Les noms des tests Node en échec viennent de `noms-des-echecs-id.log`.

| Mutation | Ce qu'elle casse | Test | Résultat |
| --- | --- | --- | --- |
| ID-sans-journal | pas d'entrée au journal | `gestes.test.js` | tuée (3 scénarios « identifiant ») |
| ID-valeur-au-journal | l'identifiant dans `nouvelles` | `gestes.test.js` | tuée |
| ID-proprietaire-toujours-prevenu | prévenu même mot de passe choisi | `gestes.test.js` | tuée |
| ID-proprietaire-jamais-prevenu | jamais prévenu | `gestes.test.js` | tuée |
| ID-sans-refus-deja-lu | `deja_lu` jamais levé (`> 1`) | `gestes.test.js` | tuée (6, dont la matrice) |
| ID-ouvert-a-tout-role | garde sans « administrateur » | `gestes.test.js` | survivante, équivalente (ci-dessous) |
| ID-garde-absente-du-registre | geste hors du registre | `gestes-des-ecrans.test.js` | tuée |
| ID-garde-du-registre-sans-refus | garde du registre qui passe toujours | `gestes-des-ecrans.test.js` | tuée |
| ID-menu-absent | entrée « Afficher l'identifiant » retirée | `gestes-montres.js` | tuée (avant et après la restriction à la fiche) |
| ID-carte-sans-filtre | « Afficher l'identifiant » aussi sur la carte d'équipe | `gestes-montres.js` | tuée |
| ID-menu-par-le-role | entrée montrée d'après `qui().role` | `gestes-montres.js` | tuée (avant et après la restriction à la fiche) |
| ID-recherche-comptes-sans-identifiant | recherche de « Comptes » sans l'identifiant | `comptes.js` | tuée |
| ID-recherche-equipe-sans-identifiant | recherche de l'équipe sans l'identifiant | `comptes.js` | tuée |
| ID-lu-par-l-administrateur | la lecture rend tous les identifiants à un administrateur | `qui-regarde.js` | tuée |
| ID-equipe-sans-identifiant | carte d'équipe sans l'identifiant | `qui-regarde.js` | tuée |
| ID-fiche-sans-identifiant | fiche sans l'identifiant | `qui-regarde.js` | tuée |
| M2-message-technique | `toast(esc(err.message))` d'avant | `comptes.js` | tuée |
| REVUE-M2 (équipe, 31872064 chez un administrateur) | — | `qui-regarde.js`, `soc-flows.js`, `comptes.js` | tuée par les trois (`comptes.js` au second passage, après l'ajout de l'équipe) |
| REVUE-M4 (31872064 sur toute fiche) | — | `qui-regarde.js`, `comptes.js` | tuée par les deux |
| REVUE-M3 (état du mot de passe d'un responsable lu par un responsable) | — | `qui-regarde.js` | tuée au second passage, après l'étape R. Second |
| S0-grisage (l. 27 d'avant) | un compte suspendu n'est plus grisé | `qui-regarde.js` | tuée |
| S0-comptes-sans-lien-vers-la-fiche (l. 74-76 d'avant) | les cartes de « Comptes » sans lien | `qui-regarde.js` | tuée |
| S0-autre-module-sans-alerte (l. 74-76 d'avant) | la page d'un autre module sans l'alerte | `qui-regarde.js` | tuée |

Notes :
- `ID-sans-refus-deja-lu`, sous sa première forme (le bloc retiré), n'a pas pu se construire. C6 refuse un message du catalogue que plus aucun code n'utilise. La forme `> 1` garde la clé et est tuée.
- Survivante équivalente, `ID-ouvert-a-tout-role`. Dans l'espace de la société, `Lire` ne montre d'autres comptes qu'au propriétaire (tous) et à l'administrateur (les membres de sa portée), et le propriétaire lit tous les identifiants. Tout autre compte ne voit que lui-même et lit le sien. Une demande d'un compte qui n'est pas administrateur tombe donc toujours sur `deja_lu` ou sur introuvable avant ce test. Il est gardé en défense en profondeur : si une lecture d'un module suivant (13, 14) ouvre des comptes de membre à un autre rôle dans cet espace, il empêche ce rôle de lire l'identifiant par ce geste.
- Survivantes du premier passage, toutes deux corrigées :
  - REVUE-M2 contre `comptes.js` : il ne vérifiait l'administratrice que sur « Comptes ». Ajouté : l'équipe de chaque établissement de sa portée, et aucun nombre de huit chiffres sur la fiche ;
  - REVUE-M3 contre `qui-regarde.js` : la vérification carte par carte de l'étape 0 ne pouvait rien voir, faute d'un second responsable au mot de passe encore l'identifiant dans les données de départ. L'étape R. Second le crée.
- `run-all.sh` (I3.12) :
  - avant, une sortie en échec n'était pas comptée : la mutation M2 de la revue fait échouer `soc-flows`, qui sortait avec 0, et `run-all.sh` disait « TOUT EST VERT » ;
  - aujourd'hui, `soc-flows` sort avec 1 sous cette mutation, et `run-all.sh` finit avec le code 1 sur un seul test en échec ;
  - preuve directe, `runall-final-1.log` : `soc-flows` seul en échec, `run-all.sh` imprime « ÉCHEC : 1 en échec » et sort avec 1. C'est exactement le cas où l'ancien script disait « TOUT EST VERT ». Aussi `runall-etape0.log`, avec `qui-regarde` seul en échec, code 1.
- Autres corrections de l'étape 0 prouvées par les mutations de la revue :
  - la regex de la l. 51 par REVUE-M2 et REVUE-M4 ;
  - la l. 53 par REVUE-M3 ;
  - la sortie en échec de `soc-flows.js` par REVUE-M2.

### Documents

- `cahier/6-correspondance-base-maquette.md` :
  - F2 : lignes de `etablissements_code_postal_forme`, `_code_commune_forme`, `_ville_non_vide`, `_territoire_connu` et `_adresse_du_repertoire` réécrites ; `_code_activite_et_nomenclature` passe à « valeur du code » ; `refus.etablissements.siret_inconnu_au_repertoire` et `refus.etablissements.siret_ferme_au_repertoire` dans « Contrôles hors de la base » ;
  - identifiant : la ligne `refus.comptes.identifiant_deja_lu` (« Contrôles hors de la base », avec ses trois scénarios et la matrice ; PILIQI : `tests/Feature/Authorization/AfficherLIdentifiantTest` · `test_identifiant_deja_lu`) ;
  - « Comportement du serveur », deux lignes :
    - l'identifiant ne sort qu'à qui le lit. Tests : la matrice, les scénarios, `qui-regarde`, `comptes`. PILIQI : `AfficherLIdentifiantTest` · `test_un_administrateur_le_demande_inscrit_au_journal_sans_la_valeur`, `test_le_proprietaire_est_prevenu_quand_le_mot_de_passe_est_encore_l_identifiant`, `test_hors_de_la_portee_introuvable` ;
    - les gestes proposés (I1). Tests : les 4 de `gestes-des-ecrans.test.js`. PILIQI : `tests/Feature/Authorization/GestesProposesTest` · `test_chaque_geste_propose_est_accepte`, `test_chaque_geste_refuse_est_cache` ;
  - compte : valeur du code 16, hors du module 24, 32 clés dans « Contrôles hors de la base ».
- `cahier/2-base-de-donnees.md` :
  - F2 seulement : les descriptions de `etablissement_verifie_le` et de `diffusion_partielle`, et la note sur l'adresse du répertoire ;
  - rien pour l'identifiant : `journal_audit.action` est un `varchar(60)` libre, et `notifications` garde son type ;
  - `schema.js` régénéré (sa version seule change).
- Plan (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`) :
  - 1.2 : le tableau (`base/services-simules.js` ; `Autorisations` et ses huit fonctions publiques) ; l'ordre de `build.py` (`base/services-simules.js`) ; `NOMS_PUBLICS` avec `Services`, façade gelée réduite à `insee.etablissements(siren)` ;
  - 1.8 : le registre `__base.gardes` (`compte`, `etablissement`, `societe`, `casesModifiables`, `passe`), la garde partagée par l'écran et le geste, `gestesSur`, `casesModifiables`, `gestesSurLEtablissement`, `gestesDeLaSociete`, et leurs deux tests, à la place de « les écrans masquent ou grisent un bouton par `Autorisations.peut` » ;
  - 1.11 : `base/services-simules.js` ; la ligne INSEE avec `Services.insee.etablissement(siret)` et `etablissements(siren)` au module 1 ; « Le répertoire Sirene au module 1 » ;
  - 1.17 : `run-all.sh` tel qu'il est réécrit (reconstruction, base, `TESTS_EN_NAVIGATEUR`, `out/<test>.code`, code 1 au moindre échec) ; `gestes-des-ecrans.test.js` et `services.test.js` au tableau des tests Node ;
  - module 1 : « Architecture livrée » (le répertoire Sirene) ; le geste `compte.afficher_identifiant` dans la liste des gestes ; un point précis sur l'identifiant dans les tests Node ; `comptes.js`, `qui-regarde.js`, `gestes-montres.js` et `isolation-des-panneaux.js` dans les tests en navigateur.
- `en-cours/MODULE-1.md` :
  - « Rebranchement des écrans du module (1.18) » est décoché ;
  - ce que fait cette correction et ce qui reste, point par point : I2 ; I3.6 à I3.11 ; M1 ; M2 seconde partie ; M3 à M7 ; les écarts avec les images ; le profil ; `Services.courriel` ; un second contrôle ;
  - la note « l'identifiant n'est pas affiché » est corrigée.
- Commentaire de `demo/base/autorisations.js` (`gestesSur`) : le nouveau geste.
- `cahier/7-tests-de-piliqi/` : rien d'écrit.
  - Le fichier du module 1, `module-01-socle.md`, n'existe pas encore. `0-lire-ce-cahier.md` le prévoit « à la fin de la conception du module 1 ».
  - Aucune clé de `cahier/6` du module 1 n'y est encore. `registre.md` renvoie déjà la règle « Il ne se montre qu'à la personne… » à `module-01-socle.md`.
  - Les six clés nouvelles de `cahier/6` y entreront avec ce fichier : les quatre de `AfficherLIdentifiantTest` et les deux de `GestesProposesTest`. Les lignes de F2 ne citent aucune clé nouvelle.
- Les trois chemins par lesquels la règle montre l'identifiant à un administrateur sont tenus :
  - la création d'un compte (sa confirmation) ;
  - l'accès redonné, la personne absente (`confirmation.compte.redonner_acces.absent` le donne) ;
  - la demande de le voir (`compte.afficher_identifiant`).

### Phrases de règle proposées (non écrites : à reporter par le coordinateur)

`comptes-et-equipe.md`, à la suite de « Il ne se montre qu'à la personne, au propriétaire, … » (« Identifiant de connexion ») :

> - Un administrateur ne demande à voir que l'identifiant d'un compte de membre d'un établissement de sa portée, jamais celui d'un autre administrateur, du propriétaire ni d'un expert-comptable de la société ; sa demande s'inscrit au journal d'audit, sans l'identifiant, et, tant que le mot de passe de ce compte est encore son identifiant, le propriétaire en est prévenu.
> - La recherche d'un compte par son identifiant ne le trouve que pour qui lit cet identifiant.

Pourquoi : la règle dit qu'un administrateur voit l'identifiant « par sa demande de le voir », mais elle ne dit ni quels comptes il peut viser, ni que le propriétaire est prévenu. La maquette d'avant (`memident`) et la décision du coordinateur le prévoient. La recherche « Nom ou identifiant » est une décision du coordinateur que les règles n'écrivent pas.

### Questions au coordinateur

1. « Afficher l'identifiant » est proposé à l'administrateur pour un compte de membre retiré de la société (statut `retire`), dans un établissement de sa portée (scénario « compte retiré : permis »). C'est conforme à la règle telle qu'elle est écrite ; est-ce voulu ?
2. La garde garde le test « l'auteur est administrateur », équivalent aujourd'hui (survivante `ID-ouvert-a-tout-role`), en défense en profondeur. Le garder, ou le retirer comme code sans effet (`CLAUDE.md`, « Développement ») ?
3. M2, seconde partie (les gestionnaires `A.m1…` qui lisent un compte `null`) : à faire avec M1 et M3 à M7, ou maintenant ?

### Résultats des commandes (copie de travail finale)

- `python3 -B demo/build.py` : C0 à C16 passés, page écrite ; `python3 -B demo/build.py --publique` : écrite (`build-final-a.log`, `build-final-publique.log`, et la reconstruction de `run-all.sh`).
- `node --test 'tests/base/*.test.js'` : 2785 tests, 2785 réussis, 0 échec (`node-final.log`). Au départ : 2704.
- `bash maquette/run-all.sh` : « TOUT EST VERT : reconstruction, base et 36 tests en navigateur », code 0, 167 s (`runall-final.log`, dernier passage, après la restriction à la fiche). Le passage d'avant (`runall-final-1.log`, code 1) avait `soc-flows` en échec, par la vérification au hasard décrite plus haut ; corrigée, puis tout relancé.
- Mutations de cette dernière partie : 27 mutations, 26 tuées, et une survivante équivalente expliquée (`ID-ouvert-a-tout-role`). Listes : `mutations-id-a` à `-e`.
  - `ID-sans-refus-deja-lu` n'a pas pu se construire sous sa première forme ; refaite, elle est tuée.
  - REVUE-M2 contre `comptes.js` et REVUE-M3 ont survécu au premier passage ; elles sont tuées après le renforcement des tests.
- Nettoyage :
  - `instantane-f2`, `instantane-i1`, `instantane-id` et les copies de `mutations/` sont supprimés (il ne reste que `mutations/sorties`, vide) ;
  - aucun `__pycache__` dans la copie de travail ni dans `correction-rebranchement/` ;
  - les `__pycache__` qui restent dans le scratchpad (`m1work`, `corr-tva`, `bd`, `tri`, la racine) datent d'avant cette tâche (07/12 22 h 51 à 08/12 12 h 08) et n'ont pas été touchés ;
  - `maquette/out/` est ignoré par git.
- Aucun commit, aucune commande git qui écrit.

### Fichiers changés (copie `scratchpad/maquette`, branche `claude/sauvegarde-maquette-cahier`)

Code de la maquette (`maquette-et-cahier/maquette/`) :
- `demo/app-etab.js` : F1 (garde de `viewEtab` et `sideEtab`).
- `demo/app-session.js` : F1 (clé d'une personne).
- `demo/demonstration.js` : F1 (clé du jeu de départ, `compteDe` sans homonyme).
- `demo/fictif/fictif.js` : F1 (désignation des comptes).
- `demo/fictif/m01.js` : F1 et F2.
- `demo/fictif/numeros-fictifs.json` : F2 (entrées du répertoire).
- `demo/base/services-simules.js` (nouveau) : F2.
- `demo/build.py` et `demo/fichiers-de-la-page.json` : F2 (façade `Services`, ordre).
- `demo/base/schema.js` : F2, régénéré.
- `demo/base/gestes/m01.js` : F2, I1 et identifiant.
- `demo/base/autorisations.js` : I1, et le commentaire de l'identifiant.
- `demo/base/lectures-permises.js` : identifiant (`EVENEMENTS_DES_NOTIFICATIONS`).
- `demo/messages-fr.json` : F2 et identifiant.
- `demo/app-m1.js` : F2, I1 et identifiant.
- `demo/app-real3.js` : F2 (`FICHE_SOC.sirene` retiré).
- `demo/app-ui.js` : F1 (`Pont.compteDe`, `A.resetok`) et M2.
- `outils/verifier.py` : F1 (liste blanche de C7).
- `run-all.sh` et `debord.js` : étape 0.
- Pages reconstruites : `piliqi-demo.html`, `piliqi-demo-publique.html`.

Tests (`maquette-et-cahier/maquette/tests/`) :
- nouveaux : `base/gestes-des-ecrans.test.js`, `base/services.test.js`, `gestes-montres.js`, `isolation-des-panneaux.js` ;
- changés : `auts.js`, `base/attendus/gestes.json`, `base/charger.js`, `base/gestes.test.js`, `base/isolation.test.js`, `base/plateau.js`, `comptes.js`, `etablissements.js`, `livre.js`, `m1-outils.js`, `publique.js`, `qui-regarde.js`, `soc-flows.js` ;
- code de sortie ajouté (étape 0) : `bulle.js`, `cab-compta.js`, `cab-flows.js`, `cab-graph.js`, `cab-liens.js`, `cab-routes.js`, `charges-v7.js`, `charges-validee.js`, `dash.js`, `etab-flows.js`, `etab-mobile.js`, `etab-routes.js`, `flows.js`, `hidden-actions.js`, `listes.js`, `occasion.js`, `retour.js`, `soc-mobile.js`, `totaux.js`, `vente-form.js`.

Documents :
- `maquette-et-cahier/cahier/2-base-de-donnees.md` ;
- `maquette-et-cahier/cahier/6-correspondance-base-maquette.md` ;
- `maquette-et-cahier/PLAN-BASE-DANS-LE-NAVIGATEUR.md` ;
- `maquette-et-cahier/en-cours/MODULE-1.md`.

Règles (`.claude/rules/`) : aucune modification ; phrases proposées plus haut.

Outils de cette correction (scratchpad, hors du dépôt) :
- `muter.py` (nouveau : `COPIE_DES_MUTATIONS`) ;
- `outils/*.py`, dont `noms-des-echecs.py` ;
- les listes `mutations-*.json` et leurs journaux.
