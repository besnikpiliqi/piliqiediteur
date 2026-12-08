# Second contrôle de la correction du rebranchement du module 1

## Cadre

- Commit contrôlé : `d2959e37`, branche `claude/sauvegarde-maquette-cahier`.
- Copie : `/tmp/claude-0/s/776445562285/scratchpad/second-controle/copie`.
  - Trois mutations y ont été faites, une à la fois, puis défaites par `git checkout -- .`.
  - `git status` est vide à la fin.
  - Aucun commit, aucune commande git qui écrit.
  - Aucune modification de `CLAUDE.md` ni de `.claude/rules/`.
- Sondes : `/tmp/claude-0/s/776445562285/scratchpad/second-controle/sondes/r2/`.
  - Chaque sonde a sa sortie à côté d'elle (`.out`).
  - Les fichiers du dossier `sondes/` hors de `r2/` viennent d'un contrôle plus ancien (`bd288edf`). Ils n'ont pas été touchés.
- Lancer une sonde : `node <sonde> <copie>/maquette-et-cahier/maquette`, depuis ce dossier `maquette`.
- Le rapport de la correction (`correction-rebranchement/rapport.md`) n'a été lu qu'après mon examen. Sa vérification est à la fin.

## Résumé

| Point | État | Défauts |
|---|---|---|
| F1. Panneau, barre latérale, clé d'une personne | Fermé pour le panneau, la barre et les fenêtres | D8 (mineur) : un toast d'un autre compte reste affiché |
| F2. `etablissement.creer` et répertoire Sirene | Ouvert | D1 (important), D2 (important), D3, D4 et D5 (mineurs) |
| I1. Gestes montrés d'après les gardes | Ouvert | D6 (important), D7 (mineur) |
| Identifiant de connexion | Fermé | aucun (un doute) |

- Aucune faille d'isolation dans la base ni dans les lectures. D8 est un reste d'affichage de quelques secondes après un changement de « Qui regarde ».
- `run-all.sh` : voir la dernière section.

## F1. Panneau et barre latérale d'un établissement hors de la portée ; clé d'une personne

**État : fermé pour `#app`, `#modal` et `#pop` ; un toast hérité reste (D8, mineur).**

Ce que j'ai vérifié :

1. **Autres écrans et routes.**
   - Sonde `f1-menus.js`.
     - Pour chaque compte actif d'une entreprise qui ne lit pas tous les établissements de sa société, elle ouvre chaque entrée de sa barre latérale, puis chaque lien `go` de la page, sur un niveau.
     - Elle cherche dans `#app`, `#modal` et `#pop` le nom, le SIRET (brut ou espacé), l'uuid et le code de chaque établissement de sa société hors de sa portée.
     - 1252 routes essayées. Seule alerte : « PAR » dans « CRÉÉE PAR », un faux positif.
   - Sonde `f1-fenetres2.js` : la même chose, avec aussi chaque fenêtre ou menu d'affichage de la page (gestes marqués `affichage`). Résultat : aucune fuite.
   - Une première version (`f1-fenetres.js`) cherchait aussi dans `#toasts`. Elle a trouvé « Ticket TK-FDF-… » chez D. Roux à Lyon et « Ticket TK-VIN-… » chez K. Benali à Paris. Ce sont des toasts restés du compte précédent (D8).
   - Sonde `f1-umenu.js` : pour les 29 comptes actifs, `etabsVus(d)` et le menu `umenu` ne contiennent aucun établissement que `Lire.ici` ne rend pas.
     - Sortie : `--- 0 écart(s) sur 29 comptes`.
   - Restent dans le code des lectures de `ETABS` (graine statique) dans des modules pas encore rebranchés, par exemple `app-fin3.js` l. 137 (liste de tous les établissements dans « Valider la charge »). Aucune n'est atteinte par un compte limité dans ma sonde. Elles sont à revoir au rebranchement de leur module.
2. **Héritage par homonyme.**
   - La clé vient de l'uuid : `cleDuCompte` rend `Demonstration.cleDuJeuDeDepart(uuid)`, sinon `'u:' + uuid`.
   - Le nom ne sert plus à rien.
   - Fermé. L'étape 2 du test le prouve, et la mutation `F1-cle-du-nom` de la correction est tuée.
3. **Le test `isolation-des-panneaux.js`.**
   - Il vérifie ce qu'il dit. `#app` contient bien la barre latérale (`#side`), l'en-tête et la page.
   - Mutation faite (`mut3`) : la barre hors de la portée écrit le nom de l'établissement de la route (`app-etab.js`, `sideEtab`).
     - Le test échoue (code 1, 942 fuites listées).
     - Exemples : « J. Morel sur HTL (dash) : son code » et « mjoseph sur FDF (equipe) : la barre latérale ne nomme pas l'établissement ».
   - Limites, qu'il dit lui-même :
     - le code n'est cherché que s'il n'est pas celui d'un établissement que le compte lit (deux sociétés peuvent avoir le même code) ;
     - un compte d'un cabinet n'est vérifié que sur l'espace (`sp === 'cab'`), pas sur le dossier montré (module 13).

### D8. Mineur : un toast du compte précédent reste affiché après « Qui regarde »

- **Où.** `maquette/demo/app-ui.js` l. 376-379 : `A.as` (« Qui regarde ») ferme `#pop` et `#modal`, pas `#toasts`. Les toasts vivent 4,1 s (`toast`, l. 207-210) ou 4,7 s (`fiNotify`, `app-real.js` l. 117-120).
- **Ce qui sort.** Le toast du PDF d'une vente nomme le document : `fiNotify('Le PDF est enregistré.', 'success', 'Ticket ' + x.num)` (`app-zip.js` l. 386). Le numéro porte le code de l'établissement.
- **Preuve.** Sonde `f1-toast2.js` (sortie `f1-toast2.out`), changement de compte par l'écran (`[data-a="who"]` puis `[data-qui-compte]`) :
  ```
  D. Roux lit : ["LYO"] ; compte parcouru juste avant : J. Marie-Rose, qui lit ["FDF"]
  toast de J. Marie-Rose : {"par":"fiNotify","texte":"Le PDF est enregistré. | success | Ticket TK-FDF-2027-008962",...}
  après le clic « Qui regarde » → D. Roux : {"qui":"D. Roux","lit":["LYO"],"toasts":["Déconnexion : …","Le PDF est enregistré. Ticket TK-FDF-2027-008962","Vous voyez maintenant PILIQI comme D. Roux. · Vendeur · LYO"]}
  4,7 s plus tard : []
  ```
  - D. Roux ne lit que LYO. Il voit le code FDF et le numéro d'un ticket de FDF pendant quelques secondes.
- **Portée.** C'est le même visiteur qui vient de voir ce toast. En production, changer de compte recharge la page. Mais la maquette isole par la session, et `qui-regarde.js` ne regarde pas `#toasts`. Gravité : mineur.
- **Correction proposée.**
  - Dans `A.as` (ou `Pont.regarder`), vider `#toasts` avant la connexion du nouveau compte.
  - Ajouter à `qui-regarde.js` : après le changement de compte, `#toasts` ne contient que la confirmation « Vous voyez maintenant PILIQI comme … ».

## F2. `etablissement.creer` et le répertoire Sirene simulé

**État : `creer` est fermé ; le point reste ouvert par `modifier` et par la façade.**

Ce qui est fermé (sonde `f2-creer.js`, au niveau de la base) :
- SIRET d'un autre SIREN (`00112233200016`) : `refus.etablissements.siret_hors_du_siren`.
- SIRET fermé : `siret_ferme_au_repertoire`.
- SIRET inconnu : `siret_inconnu_au_repertoire`.
- `territoire`, `code_commune`, `code_activite`, `etablissement_verifie_le` ou `diffusion_partielle` forgés : `refus.base.structure`.
- `repertoire` forgé (Saint-Martin) : remplacé par l'entrée vraie. La ligne créée a la commune 69381, le territoire `metropole` et le code 47.25Z.
- Code postal `null` : accepté à la création et lu partout avec `|| ''` (`app-m1.js` l. 161 et 288, `app-real3.js` l. 68).

### D1. Important : en diffusion partielle, `etablissement.modifier` laisse le client donner la commune, la ville et le code postal

- **Où.**
  - `maquette/demo/base/gestes/m01.js` :
    - l. 1465 : `CHAMPS_DE_L_ADRESSE` contient `code_postal`, `code_commune` et `ville` ;
    - l. 1579 : seul un établissement hors diffusion partielle refuse ces champs.
  - `maquette/demo/base/declencheurs/p01.js` l. 212-226 et `cahier/2-base-de-donnees.md` l. 508 : `etablissements_adresse_du_repertoire` laisse passer tout changement en diffusion partielle.
  - `tests/base/gestes.test.js` l. 830-840 : le test « déménagement dans le même territoire, en diffusion partielle » attend `permis` pour Lyon → Marseille sans changer de SIRET.
- **Règles enfreintes.**
  - Plan 1.11, l. 587 : en diffusion partielle, « la commune et le code d'activité restent diffusés, et seule la ligne d'adresse se tape ».
  - `societe-et-etablissements.md` l. 41 : l'adresse, la commune et le territoire sont ceux du répertoire, hors la seule adresse d'un établissement en diffusion partielle.
  - `societe-et-etablissements.md` l. 89 : un déménagement est un changement de SIRET, contrôlé au répertoire.
- **Preuve.** Sonde `f2-modifier.js`, propriétaire de A :
  ```
  ligne créée : {"adresse":"3 place Bellecour","code_postal":null,"code_commune":"69381","ville":"Lyon","territoire":"metropole","verifie":"2027-12-03T08:12:00.000Z"}
  commune et ville seules (69266, Villeurbanne) : {...,"champs_changes":["code_commune","ville"]}
  commune, ville et code postal de Marseille : {...,"champs_changes":["code_commune","code_postal","ville"]}
  ville seule inventée : {...,"champs_changes":["ville"]}
  code de commune vidé : {...,"champs_changes":["code_commune"]}
  ligne finale : {"code_postal":"13001","code_commune":null,"ville":"Nulle-Part-Sur-Mer","territoire":"metropole"}
  le répertoire dit : {"code_commune":"69381","ville":"Lyon"}
  ```
  - `etablissement_verifie_le` reste celui de la création : l'établissement se dit vérifié avec une commune que le répertoire ne connaît pas.
  - L'écran (`F.m1modifier`) n'envoie pas ces champs. Mais tout client peut les envoyer, et c'est le serveur qui doit refuser.
- **Correction proposée (non écrite).**
  - En diffusion partielle, n'accepter que `adresse` et `complement_adresse` dans `etablissement.modifier`.
  - `code_commune` et `ville` ne changent qu'avec le SIRET (déménagement contrôlé au répertoire), dans le geste comme dans le déclencheur de `cahier/2` et de `p01.js`.
  - Le code postal, que le répertoire masque, est à trancher (voir les questions).
  - Retourner le test des l. 830-840 en refus, et ajouter la commune seule, la ville seule et la commune vidée.
  - Mettre à jour `cahier/6`.

### D2. Important : la façade des écrans se contourne par `GESTES.definition('etablissement.creer').avant`

- **Où.**
  - `maquette/demo/base/gestes.js` l. 217 et 229 : `definition(nom)` rend la définition entière, `avant` compris.
  - `GESTES` est dans `NOMS_PUBLICS` (`build.py` l. 46).
  - `base/gestes/m01.js` l. 1369 : `avant: async (donnees) => ({ repertoire: Services.insee.etablissement(...) })`.
- **Règle enfreinte.** Plan l. 94 : « l'entrée d'un SIRET ne se lit que par le serveur ». C'est aussi ce que disent `build.py` (l. 13-16) et `services-simules.js` (l. 15).
- **Preuve.** Sonde `f2-facade.js` : page de travail, J. Marie-Rose (vendeuse, Maison Ferrand) connectée.
  ```
  "avantExpose": true,
  "avant(00778899500087)": {"repertoire": {..., "enseigne":"FERRAND CROIX-ROUSSE", ..., "etat":"ferme", ...}}
  "avant(00778899500095)": {"repertoire": {..., "code_commune":"69266","ville":"Villeurbanne", ..., "diffusion_partielle":true}}
  "avant(00112233200016)": {"repertoire": {"enseigne":"ATELIER MOREL","adresse":"ZA des Grands Champs, lot 12", ...}}
  ```
  - L'écran lit l'entrée complète de n'importe quel SIRET : un fermé, un en diffusion partielle, un d'une autre société.
  - Pour l'entrée en diffusion partielle, `avant` rend bien `null` pour l'enseigne, l'adresse, le complément et le code postal : le trou ne donne pas ce que le répertoire masque.
  - Les données sont celles du répertoire public, pas celles d'une société de PILIQI : ce n'est pas une faille d'isolation.
  - `definition` rend aussi `cible`, `action` et `rejouer`. Je n'ai trouvé aucun moyen d'écrire par elles sans le moteur, qui reste fermé.
- **Correction proposée.**
  - Exposer aux écrans une façade de `GESTES` réduite au nom, aux espaces et à l'existence d'un geste. `ecrit()` (`app-ui.js` l. 330) et `gestesPermis` n'ont besoin que de ça.
  - Ou bien ne pas mettre `avant` dans la définition rendue.
  - Ajouter à `tests/publique.js` ou à `services.test.js` : `GESTES.definition('etablissement.creer').avant` est absent.

### D3. Mineur : `Services.insee.etablissements(siren)` lit n'importe quel SIREN

- **Où.** `maquette/demo/base/services-simules.js` l. 90.
- **Preuve.** Sonde `f2-facade.js`, même session :
  ```
  "societeDeLaSession": ["007788995"],
  "listesDAutresSiren": [{"siren":"001122332","liste":[{"siret":"00112233200016","enseigne":"ATELIER MOREL",...}]}, {"siren":"002233443",...}, {"siren":"003344553",...}]
  ```
- **Portée.**
  - C'est conforme au plan (l. 81 et 94), qui ne parle que de « la liste des établissements actifs d'un SIREN ».
  - La consigne demandait un SIREN de la société de la session : ce n'est pas le cas.
  - Les données sont publiques. Gravité : mineur.
- **Correction proposée.** La façade lit le SIREN de la société de la session (`Lire.ici('societes')`) et ne prend pas d'argument. Le plan l. 94 le dit.

### D4. Mineur : la diffusion partielle simulée masque l'enseigne d'une personne morale

- **Où.** `services-simules.js` l. 24, `CACHES_EN_DIFFUSION_PARTIELLE` : l'enseigne est toujours masquée. Une entrée partielle qui la donne arrête la page.
- **Source.** insee.fr, « Demander la modification de son statut de diffusion » (https://www.insee.fr/fr/information/7456564), lu par cette session :
  - pour une entreprise individuelle (catégorie 1000), sont masqués le nom, les prénoms, le pseudonyme, l'enseigne, le nom commercial et « l'adresse exacte dans la commune » ;
  - pour une personne morale, seuls « l'adresse exacte dans la commune » et la géolocalisation sont masqués ; l'enseigne reste diffusée ;
  - la commune n'est pas masquée.
- **Preuve.** L'entrée partielle simulée `00778899500095` est un établissement de Maison Ferrand, une SAS (`fictif/m01.js` l. 77, `insee: '5710'`). Son enseigne est `null`, contre la source.
- **Correction proposée.** Masquer l'enseigne seulement pour une unité de catégorie 1000, et accepter une entrée partielle de personne morale qui la donne. Le rapport de la correction attribue à toute entreprise ce que la source dit des seules entreprises individuelles.

### D5. Mineur : un `repertoire` envoyé par l'écran est accepté sans refus

- **Où.** `base/gestes/m01.js` l. 1357 : `repertoire` est dans `CHAMPS_DE_LA_CREATION`.
- **Preuve.** Sonde `f2-creer.js` : `repertoire forgé (Saint-Martin) sur A3 : PERMIS {"commune":"69381","territoire":"metropole",...}`.
- **Effet.** Aucun : l'entrée vraie remplace la fausse. Mais le plan 1.11 dit : « tout champ que donne le répertoire, envoyé par un écran, est une saisie forgée (`refus.base.structure`) ».
- **Correction proposée.** Le serveur rejette `repertoire` dans les `donnees` reçues avant de fusionner `avant`. Par exemple, `avant` rend une clé que le contrôle des champs ne laisse jamais passer depuis l'écran.

## I1. Gestes montrés d'après les gardes

**État : ouvert (D6, D7). Le reste est fermé.**

Ce qui est fermé :
- **Même garde, avant toute écriture.**
  - Chaque geste du registre appelle sa garde dans `cible` ou en tête d'`action`, avant `tx.inserer` ou `tx.modifier`.
  - Je l'ai vérifié pour `compte.creer` (l. 385), `etablissement.modifier` (l. 1578), `compte.afficher_identifiant` (l. 773) et `autorisations.cocher` (`gardeDesCases`, l. 996).
  - Les autres gardes partagées sont appelées dans leur geste comme dans le registre : `gardeDuRole`, `gardeDuStatut`, `gardeDeLAcces`, `gardeDeLaNomination`, `gardeDesActivites`, `verifierQuIlSeFerme`, `verifierQuIlSeRouvre`, `verifierLeLieuDeLaVente`.
- **`passe()`** (l. 1782) n'avale que `RefusMetier`, `RefusAutorisation` et `Introuvable`. Une `ErreurTechnique` remonte.
- **La façade ne révèle rien hors de la portée.**
  - Sonde `i1-oracle.js` : L. Ferrand, M. Joseph, L. Fontaine et C. Ferrand.
  - Pour chaque compte et chaque établissement hors de la portée (34 à 42 par session), la réponse est la même que pour un uuid qui n'existe pas.
  - Fonctions essayées : `gestesSur`, `casesModifiables`, `gestesSurLEtablissement`, `dans`, `peut` et `raison`.
  - Exemple : `"gestesSurLEtablissement(hors)":{"absent":"[]","[]":42}`.

### D6. Important : les gardes appelées par les écrans reçoivent le moteur brut, et une garde qui écrit n'est vue par aucun test

- **Où.**
  - `maquette/demo/base/autorisations.js` l. 235 : `const lecteur = __base.moteur();`, passé à chaque garde.
  - Ce moteur a `transaction`, `charger`, `appliquer` et `fixerCompteurs` (`base/moteur.js` l. 1110-1121).
  - Le commentaire l. 226 dit « Une garde n'écrit jamais ». Rien ne le tient du côté des écrans.
  - Aucune garde d'aujourd'hui n'écrit : j'ai relu celles du registre. Le défaut est qu'une garde qui écrirait ne serait arrêtée ni par l'écran ni par un test. Le serveur, lui, appelle `cible` dans `tx.enLectureSeule` (`serveur.js` l. 328).
- **Preuve.** Mutation `mut2`, faite puis défaite. Première ligne de `gardeDeLIdentifiant` (`m01.js` l. 752) :
  ```js
  if (typeof tx.transaction === 'function') { tx.transaction((t) => { t.modifier('users', cible.id, { updated_at: t.maintenant() }); }); }
  ```
  - Elle survit :
    - `node --test 'tests/base/*.test.js'` : `# pass 2785`, `# fail 0` ;
    - `gestes-montres`, `comptes`, `auts`, `isolation-des-panneaux` et `qui-regarde` : code 0, « aucune erreur ».
  - Sonde `i1-garde-ecrit.js` sous la mutation : L. Fontaine affiche la fiche de H. Perrin.
    ```
    fiche affichée : H. Perrin ; appels au serveur : 0 ; comptes changés dans la base : 1
    ```
  - Un affichage écrit donc dans la base, sans serveur, sans jeton et sans journal. Le compteur d'appels reste à zéro (`CLAUDE.md`, point 8).
  - Une première forme de la mutation, qui changeait le nom du compte, était tuée, mais seulement parce que des tests cherchent les comptes par leur nom.
- **Correction proposée.**
  - `auteurDeLaSession` passe aux gardes un lecteur en lecture seule : par exemple un moteur réduit à `lignes`, `lire` et `un`, ou l'appel des gardes dans `moteur.transaction(tx => tx.enLectureSeule(...))` suivi d'un abandon.
  - Ajouter un test : après chaque `Autorisations.gestesSur`, `casesModifiables`, `gestesSurLEtablissement` et `gestesDeLaSociete`, l'empreinte de la base est inchangée.

### D7. Mineur : « Créer un administrateur » est montré d'après le rôle

- **Où.** `maquette/demo/app-m1.js` l. 653 : `${prop ? boutonM1('Créer un administrateur', …) : ''}`, avec `prop = p.role === 'prop'` (l. 644).
- **Règle enfreinte.** Plan, module 1 : « aucun écran ne déduit un droit du nom du rôle ». La garde d'`administrateur.creer` refuse aussi dans un cabinet (`refus.administrateurs.pas_dans_un_cabinet`, l. 1140), ce que le rôle ne dit pas.
- **Preuve.** Sonde `i1-admin.js` (sortie `i1-admin.out`), page Comptes (`{v:'soc', t:'roles'}`) :
  ```
  C. Ferrand (entreprise, proprietaire) : {"role":"prop","gestesDeLaSociete":["etablissement.creer"],"administrateurCreerDansLesGardes":false,"bouton":true,...}
  L. Fontaine (entreprise, administrateur) : {"role":"admin","gestesDeLaSociete":["etablissement.creer"],"administrateurCreerDansLesGardes":false,"bouton":false,...}
  Claire D. (cabinet, proprietaire) : {...,"bouton":false,"titre":"Bonjour Claire"}
  ```
  - Le bouton est montré à C. Ferrand alors que `administrateur.creer` n'est pas parmi les gestes que les gardes permettent : il n'est pas dans le registre.
- **Effet aujourd'hui.** Aucun écart visible : la route forcée d'un propriétaire de cabinet tombe sur une autre page, sans le bouton.
- **Autres décisions par le rôle, purement informatives, sans geste :**
  - « Votre vente » (l. 172) et la carte du propriétaire de l'équipe (l. 481). Leur interrupteur, lui, suit la garde ;
  - la ligne « Mot de passe » de la fiche (l. 666) ;
  - le lien « Journal d'audit » (l. 732).
- **Correction proposée.** Ajouter `administrateur.creer` au registre `__base.gardes.societe` (garde `exigerLeProprietaire` plus `verifierLaSocieteEntreprise`) et montrer le bouton par `Autorisations.gestesDeLaSociete()`.

## Identifiant de connexion

**État : fermé.**

1. **La garde.** Sonde `id-fuites.js` : chaque administrateur demande l'identifiant de chaque compte de toutes les sociétés.
   ```
   L. Fontaine : 7 identifiants rendus ; hors règle : [] ; refus {"page.introuvable":23,"refus.comptes.identifiant_deja_lu":1} ; proposés : 7
   L. Ferrand : 2 identifiants rendus ; hors règle : [] ; refus {"page.introuvable":28,"refus.comptes.identifiant_deja_lu":1} ; proposés : 2
   ```
   - Ne sont rendus que des membres de sa société et de sa portée. Un autre administrateur, le propriétaire, un compte hors de la portée ou d'une autre société reçoivent tous la même réponse (introuvable).
   - « proposés » est égal à « rendus » : la garde du registre et le geste concordent.
2. **Pas de fuite par un autre chemin.**
   - DOM : l'identifiant n'est que dans le toast. Après le rendu, `#app`, `#modal` et `#pop` ne le contiennent pas (`id-stockage.out` : `"dansLaPageHorsToasts": false`).
   - Tables (`id-journal.js`) : après la création d'un administrateur, un accès redonné absent et un identifiant affiché, aucun identifiant n'est dans `journal_audit`, `notifications`, `users`, `affectations`, `actions_traitees`, `actions_traitees_de_la_societe` ni `tetes_journal_audit` (`"trouves":{}`).
   - Console : aucun nombre de huit chiffres.
   - `Demonstration.comptes()` ne le donne pas (`demonstration.js` l. 98-108).
3. **Journal et prévenance.** Sonde `id-prevenir.js` :
   - chaque demande ajoute une entrée au journal (de 1 à 6) ;
   - S. Haddad est prévenu pour A. Morin quand son mot de passe est encore l'identifiant, avec `{nom, auteur}` seulement ;
   - il n'est pas prévenu pour T. Girard, ni pour A. Morin après le choix de son mot de passe ;
   - il est de nouveau prévenu après un accès redonné en son absence ;
   - B. Lemaire, retiré, reste permis, comme le veut la règle.

## Doutes (sans preuve d'un défaut)

1. **Le code postal en diffusion partielle.**
   - La source de l'INSEE lue ici ne dit pas s'il est masqué : elle parle de « l'adresse exacte dans la commune ».
   - Le rapport de la correction cite l'API Entreprise (« [ND] » pour le code postal). Mes recherches ne l'ont pas retrouvé.
   - S'il est masqué, faut-il le taper (comme le fait `creerA3EnDiffusionPartielle`) ou le laisser `null` ?
2. **Identifiants du jeu de départ hors de la base.**
   - Ils sont écrits en clair dans le code de la page : `fictif/m01.js` l. 117-141 (`ident`) et `app-real4.js` l. 203 (`MEMBRES0`, dans `S.mem`).
   - Après quelques écrans, ils sont aussi dans `localStorage['piliqi-demo-state']`. Sortie de `id-fuites2.js` : `piliqi-demo-state : …{"id":"m41c","per":"hperrin","n":"H. Perrin","ident":"<IDENT>",…`.
   - Aucun écran du module 1 ne les montre. Mais tout écran peut les lire sans `Lire.ici('identifiants')`.
   - Ce sont des données fictives, et le code de la page est public : je n'en fais pas un défaut.
3. **Les routes `{v:'m'}` d'un compte d'un cabinet** montrent des écrans du module 13. Le rapport de la correction le dit déjà. Non vérifié ici.

## Questions à l'éditeur

1. D1 : en diffusion partielle, le code postal se tape-t-il avec la ligne d'adresse, ou reste-t-il vide comme le répertoire ?

## Vérification du rapport de la correction

Confirmé par mes sondes ou mes essais :
- tests de la base : 2785 réussis sur 2785 ;
- refus d'un SIRET inconnu, fermé ou hors du SIREN, et des champs du répertoire forgés à la création ;
- le test des panneaux échoue sous une fuite de la barre ;
- le geste « Afficher l'identifiant », son journal sans valeur, la prévenance exacte du propriétaire ;
- aucune fuite de l'identifiant par le DOM, les tables ou la console.

Inexact :
- « Les écrans n'ont [...] que `Services.insee.etablissements(siren)` », et le plan (l. 94 : « l'entrée d'un SIRET ne se lit que par le serveur ») : faux (D2).
- « En diffusion partielle, seule la ligne d'adresse vient de la saisie » : vrai pour `creer` seulement. Le rapport garde tels quels « les scénarios de modification en diffusion partielle », qui laissent changer la commune et la ville (D1).
- « chaque geste du module appelle d'abord sa garde, fonction en lecture seule » : la lecture seule n'est tenue que du côté du serveur (D6).
- « Sont masqués : le nom, les prénoms, le pseudonyme, l'enseigne, le nom commercial » : la source le dit des entreprises individuelles seulement (D4).
- « chaque geste montré vient de ces fonctions » : sauf « Créer un administrateur » (D7).

Journaux de mutations de la correction (`scratchpad/correction-rebranchement/mutations-*.log`), relus :
- F2 : 18 mutations, 18 tuées (`mutations-f2.log`, `mutations-f2-bis.log`). Conforme au rapport.
- I1 : 14 mutations, 13 tuées au premier passage ; la survivante `I1-ecran-creer-par-le-role` est tuée au second (`mutations-i1-bis.log`). Conforme.
- Identifiant, M2 et étape 0 : 27 mutations distinctes, 26 tuées ; `REVUE-M2-equipe-comptes` et `REVUE-M3-…`, survivantes dans `mutations-id-b.log`, sont tuées dans `mutations-id-c.log`. Conforme.
- La survivante `ID-ouvert-a-tout-role` (garde sans « administrateur ») : le geste n'existe que dans l'espace de la société, où seuls le propriétaire et l'administrateur voient d'autres comptes. Je la tiens pour équivalente aujourd'hui, comme le rapport.
- Aucune de ces mutations ne touche ce que je trouve : la modification en diffusion partielle (D1), `GESTES.definition(…).avant` (D2), une garde qui écrit par le moteur brut (D6), « Créer un administrateur » montré par le rôle (D7). Ce sont les trous que mes mutations et sondes montrent.

Non vérifié :
- la citation de l'API Entreprise sur le code postal (doute 1).

## `run-all.sh`

Lancé une fois depuis `maquette-et-cahier/` sur la copie à `d2959e37` (sortie : `sondes/r2/run-all.out`).
- Reconstruction des deux pages : faite.
- Base de la maquette (`node --test`) : 2785 tests, 2785 réussis, 0 échec (29,7 s).
- Tests en navigateur : 36, tous sortis avec le code 0, aucun « ÉCHEC » (par exemple `routes` 966 routes et 0 erreur, `flows` 36/36, `publique` 56 OK, `contraste` 48 OK).
- Dernière ligne : « TOUT EST VERT : reconstruction, base et 36 tests en navigateur », code de sortie 0.
- Après le passage, `git status --short` est vide dans la copie : la reconstruction redonne les mêmes pages.
- Vert ne contredit pas D1, D2 et D6 : D1 est attendu permis par un test (`gestes.test.js` l. 830-840), aucun test ne regarde D2, et D6 survit à tous les tests (mutation `mut2`).
