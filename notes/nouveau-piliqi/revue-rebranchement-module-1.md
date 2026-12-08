# Revue indépendante du rebranchement du module 1 (commit 2e142cb4)

Diff relu : `git diff d6c1a60e 2e142cb4 -- maquette-et-cahier`, 93 fichiers. La copie est en lecture seule ; aucun fichier suivi n'a été modifié.

Les sondes, les mutations et les captures sont dans `/tmp/claude-0/s/776445562285/scratchpad/revue-rebranchement/sondes/`. Les mutations ont tourné sur une copie hors git (`sondes/mut/mec`) ; chaque fichier y a été remis après sa mutation.

Les règles lues sont celles de `/home/user/piliqiediteur/.claude/rules/`. Les décisions du coordinateur (section « Rebranchement du module 1 » de `a-faire-apres-tva.md`) ne sont pas signalées comme des défauts nouveaux. Les tests qui figent le contraire de ces décisions sont listés à part, à la fin.

## Résultats de départ

- `run-all.sh`, sur une copie propre (`sondes/runall.log`) : « TOUT EST VERT », code de sortie 0.
  - Base : 2462 tests, tous réussis.
  - `routes` : 966 routes, 0 erreur.
  - `marques` : 548 fonctions.
  - `etablissements`, `comptes`, `qui-regarde`, `auts`, `publique` et `contraste` : « aucune erreur ».
- La construction est reproductible : `piliqi-demo.html` reconstruit est identique, octet pour octet, au fichier commité (`cmp`).

Ce vert ne prouve pas grand-chose. La section « Tests » montre deux tests qui ne peuvent pas échouer, une vérification perdue et des tests qui échouent sans faire échouer `run-all.sh`.

---

## Failles

### F1. Le panneau d'un autre établissement montre son nom, son code, son territoire et son menu entier

**Où.**
- `maquette/demo/app-etab.js` :
  - l. 234, `sideEtab` : la barre latérale lit `etabFiche(d, g)` dans `S` pour n'importe quel code `g` de la route ;
  - l. 260-262, `viewEtab` : la page écrit « Accès refusé / Cet établissement n'est pas ouvert à votre compte. ».
- `maquette/demo/app-session.js` :
  - l. 38, `CLE_DU_NOM` ;
  - l. 81, `decrire` : la clé d'aujourd'hui se déduit du nom du compte.

**Règles enfreintes.**
- CLAUDE.md, « Produit » : aucun écran du panneau d'un établissement ne laisse deviner les autres établissements, ni nom, ni identifiant, ni refus révélateur.
- `ecrans.md` l. 51 : une fiche d'un autre établissement est « Page introuvable ».
- Plan, module 1 : `sideEtab` et `viewEtab` sont à rebrancher, S105 est à corriger.

**Sondes.**
- `sondes/s02-voir.js`, avec les cas en argument. Résultat :
  - M. Joseph (responsable de LYO), sur `{v:'m', g:'FDF', t:'equipe'}` :
    - barre latérale : « FD Fort-de-France · Martinique MAISON FERRAND · FDF Tableau de bord Charges de l'établissement … Équipe de l'établissement … » ;
    - page : « Accès refusé. Cet établissement n'est pas ouvert à votre compte. ».
  - L. Ferrand (administratrice de FDF seulement), sur `{v:'m', g:'LYO', t:'dash'}` : barre latérale « LY Lyon · Les Halles MAISON FERRAND · LYO » et le menu complet.
- `sondes/s01-isolation-ecrans.js` : même fuite pour H. Perrin, T. Girard, K. Benali, A. Morin, R. Diallo, L. Ferrand, P. Lucien, J. Marie-Rose, D. Roux et A. Vidal.
- `sondes/s11-homonyme.js` : un second chemin, sans route forgée.
  - C. Ferrand crée un vendeur « M. Joseph » à Fort-de-France. Ce compte reçoit la clé `mjoseph` de l'autre M. Joseph (`qui().cle === 'mjoseph'`) et sa route `{v:'m', g:'LYO', t:'factures'}`.
  - Connecté, ce vendeur de FDF voit dans la barre latérale « Lyon · Les Halles · MAISON FERRAND · LYO » et le menu d'un responsable (« Charges de l'établissement »).
  - `Lire.ici('etablissements')` ne lui rend pourtant que `["FDF"]`.
  - `Demonstration.compteDe('M. Joseph')` rend le premier des deux homonymes trouvé.
  - Le repli `'u:' + moi.name` fait collisionner de même deux comptes nouveaux du même nom.

**Attribution.** La fuite de la barre latérale existait déjà en d6c1a60e (`sondes/s03-ancien.js`, sur le `piliqi-demo.html` commité de d6c1a60e). Elle entre pourtant dans cette revue : le plan met `sideEtab` et `viewEtab` parmi les écrans à rebrancher au module 1, et S105 parmi ses corrections. Le chemin de l'homonyme est nouveau : `CLE_DU_NOM` naît dans ce commit (`app-session.js`).

**Correction.**
1. `app-etab.js`, `viewEtab` : remplacer la ligne 262 par une garde lue à la base :
   `const ici = Lire.ici('etablissements').find(e => e.code === g); if (!g || !ici) return pageM1(<alerte Messages.texte('page.introuvable', {})>);`
   - Réutiliser `etablissementDeLaRoute(r)` et l'alerte de `pasOuverte` d'`app-m1.js` (l. 119 et 379), après les avoir renommées en `pageIntrouvable()`.
   - Supprimer le texte « Cet établissement n'est pas ouvert à votre compte. ».
2. `app-etab.js`, `sideEtab` : commencer par la même garde.
   - Si l'établissement n'est pas lu à la base, rendre la barre de l'espace courant : `sideSoc` pour un compte de la société, ou la barre du seul établissement de sa portée pour un membre (`Lire.ici('etablissements')[0]`).
   - Sinon, prendre le nom affiché dans `Lire.ici` (`ici.nom`, `ici.code`), plus dans `etabFiche(d, g)`.
3. `app-session.js` : ne plus déduire la clé du nom.
   - `fictif/m01.js` connaît déjà la clé de chaque compte du jeu de départ (`cle: 'mjoseph'`, …). Exposer une table figée `uuid → clé` de ces comptes par `Demonstration` (par exemple `Demonstration.cleDuJeuDeDepart(uuid)`, ajoutée à la liste blanche de C7, `verifier.py` l. 512).
   - Dans `decrire`, écrire `const cle = Demonstration.cleDuJeuDeDepart(moi.uuid) || 'u:' + moi.uuid;`, puis supprimer `CLE_DU_NOM`.
   - Dans `demonstration.js`, `compteDe(nom)` : lever une erreur quand deux comptes portent le nom demandé, au lieu de rendre le premier.
4. Tests à ajouter :
   - dans `tests/comptes.js`, étape « isolation », après `t.aller('mjoseph', EQUIPE('FDF'))` : vérifier que `#side` et `#app` ne contiennent ni « Fort-de-France », ni « FDF », ni « Martinique », et que `main` dit « Page introuvable. ». Même vérification pour L. Ferrand sur `EQUIPE('LYO')` et `{v:'m', g:'LYO', t:'dash'}` ;
   - un test de l'homonyme (la sonde s11 en test) : le vendeur « M. Joseph » de FDF ne voit jamais « Lyon » ni « LYO », et `qui().cle !== 'mjoseph'`.

### F2. `etablissement.creer` prend au client l'adresse, la commune, le territoire et le code d'activité, et marque l'établissement « vérifié au répertoire »

**Où.**
- `maquette/demo/base/gestes/m01.js` :
  - l. 1197 et suivantes, `etablissement.creer` ;
  - l. 1223 : `territoireDe(donnees.code_commune, donnees.code_postal)` ;
  - l. 1243-1245 : `email`, `etablissement_verifie_le: diffusionPartielle ? null : maintenant`, `...codeDActiviteDuRepertoire(donnees.code_activite)` ;
  - l. 1274-1277, `codeDActiviteDuRepertoire` : toute chaîne « 99.99X » passe, toujours en `naf_rev2`.
- `maquette/demo/app-m1.js` l. 357-364 : l'écran envoie lui-même `code_commune` et `code_activite`.

**Règles enfreintes.**
- `societe-et-etablissements.md` l. 40 : le SIRET doit être actif et rattaché au SIREN au répertoire ; un établissement fermé ou inconnu est refusé.
- `societe-et-etablissements.md` l. 41 : l'adresse, la commune et le territoire sont ceux du répertoire, en lecture seule.
- `societe-et-etablissements.md` l. 140 : le code d'activité se garde tel que le répertoire le donne, avec sa nomenclature.
- `outillage.md` l. 48-50 : NAF rév. 2 et NAF 2025.

Le territoire décide de la TVA : une erreur de territoire rend la TVA fausse.

**Sondes.**
- `sondes/s04d-creer-nic-connu-forge.js` : NIC connu du répertoire simulé, 00038, « 5 place des Terreaux, 69001 LYON », commune 69381, APE 47.25Z.
  - Forgé depuis la page avec `code_postal: '97150'`, `code_commune: '97801'`, `ville: 'Marigot'`, `adresse: '1 rue Inventée'`, `code_activite: '69.20Y'`.
  - Résultat : PERMIS, avec `{"territoire":"saint_martin","ville":"Marigot","code_postal":"97150","code_commune":"97801","adresse":"1 rue Inventée","code_activite":"69.20Y","nomenclature":"naf_rev2","verifie_le":"2027-12-03T08:12:00.000Z"}`.
  - Un établissement de Lyon devient donc un établissement de Saint-Martin, hors TVA, avec une adresse inventée et un code NAF 2025 étiqueté NAF rév. 2, et il est daté « vérifié au répertoire ».
- `sondes/s04c-creer-forge.js` : avec un SIRET à clé juste que le répertoire ne connaît pas, le résultat est le même (PERMIS, territoire `saint_martin`, vérifié).
  - Le refus du NIC inconnu est déjà décidé par le coordinateur. Il ne suffit pas : le NIC 00038 est connu, et le geste garde quand même les champs forgés.
- `tests/base/gestes.test.js`, nouveau scénario « le code d'activité et l'e-mail du répertoire se gardent » : il passe `code_activite: '47.29Z'` depuis les données du client et fige ce comportement.

**Attribution.**
- Déjà là avant ce commit : le territoire tiré de `donnees.code_commune` et `donnees.code_postal` (l. 1223).
- Nouveau dans ce commit :
  - la date de vérification Sirene posée sans condition (hors diffusion partielle) ;
  - le code d'activité pris au client, toujours en `naf_rev2` ;
  - l'écran `app-m1.js`, qui envoie lui-même la commune et le code.

**Pourquoi une faille.**
- Le territoire décide de la TVA : sur un établissement de Lyon déclaré à Saint-Martin, aucune TVA ne s'affiche.
- L'attestation « vérifié au répertoire » peut se forger.
- `cahier/6` noterait comme garanti par le serveur un contrôle du répertoire qui n'existe pas.

**Correction.**
1. Mettre le répertoire simulé dans la base. C'est ce que prévoit le plan 1.11, `Services.insee.etablissements(siren)`, à avancer au module 1 pour ce seul usage.
   - Une table figée lue par le geste, construite dans `demo/fictif/m01.js` depuis les fiches qu'utilise aujourd'hui `FICHE_SOC[d].sirene`.
   - Champs de chaque entrée : `siret`, `enseigne`, `adresse`, `code_postal`, `code_commune`, `ville`, `code_activite`, `nomenclature_activite` (`naf_rev2` ou `naf_2025`), `etat` (`actif` ou `ferme`), `diffusion_partielle`.
   - Seulement pour les numéros de `numeros-fictifs.json`.
2. Dans `etablissement.creer` :
   - lire l'entrée du SIRET ;
   - absente : refuser par une nouvelle clé du catalogue, `refus.etablissements.siret_inconnu_au_repertoire` ;
   - `ferme` : refuser par `refus.etablissements.siret_ferme_au_repertoire` ;
   - prendre `adresse`, `code_postal`, `code_commune`, `ville`, `code_activite` et `nomenclature_activite` de l'entrée, jamais de `donnees` ;
   - en diffusion partielle seulement (lue dans l'entrée, pas dans `donnees`), prendre l'adresse, le code postal et la ville tapés ;
   - calculer `territoire` depuis le `code_commune` du répertoire, ou, en diffusion partielle, depuis le code postal tapé ;
   - poser `etablissement_verifie_le = maintenant` quand l'entrée est `actif` ;
   - supprimer `codeDActiviteDuRepertoire` ;
   - refuser (`ErreurTechnique`, motif `donnees`) des `code_commune` ou `code_activite` envoyés par l'écran, ou les ignorer, et écrire lequel des deux dans `cahier/6`.
3. `app-m1.js` l. 357-364 : ne plus envoyer `code_commune`, `code_activite` ni l'adresse, sauf l'adresse tapée en diffusion partielle. L'écran lit la liste dans la base (une lecture du service simulé), plus dans `FICHE_SOC`.
4. Tests :
   - remplacer le scénario de `gestes.test.js` cité plus haut par quatre scénarios :
     - une commune forgée est ignorée ou refusée ;
     - un NIC inconnu est refusé ;
     - un NIC fermé est refusé ;
     - un code NAF 2025 du répertoire se garde en `naf_2025` ;
   - ajouter les deux messages au catalogue et à `cahier/6` (règle, réaction, test).

---

## Important

### I1. Les écrans déduisent les droits du rôle : ils montrent des gestes que le serveur refuse et cachent un geste permis

**Où.**
- `maquette/demo/app-m1.js` :
  - l. 392-395, `droitsDEquipeM1` : `statut: prop || resp`, `redonner: prop || resp || (admin && acces.redonner)`, sans regarder le rôle de la cible ni le compte lui-même ;
  - l. 610, `pgMembre` : `peutAgir = c.role_societe !== 'proprietaire' && c.uuid !== p.uuid`, puis tous les gestes ;
  - l. 103, `peutGererLesEtablissementsM1` : construit sur `p.role` ;
  - l. 77-78 et 153-154 : « Fermer » et « Rouvrir » montrés sans aucun contrôle.

**Règles enfreintes.**
- Plan, module 1, S133 : « aucun écran ne déduit un droit du nom du rôle ».
- Plan 1.8 : « Les écrans masquent ou grisent un bouton par Autorisations.peut ».
- `comptes-et-equipe.md` l. 47, 48, 52, 57, 88.

**Sondes.**
- `sondes/s08-gestes-montres.js` : gestes visibles par compte.
- `sondes/s08b-gestes-cliques.js`, `sondes/s08c-reactiver-reintegrer.js` et `sondes/s12-fermer-montre.js` : gestes cliqués, avec la réponse du serveur.

| Qui | Écran | Geste montré | Réponse du serveur |
|---|---|---|---|
| M. Joseph (responsable) | Équipe LYO, sa propre carte | Suspendre, Retirer, Redonner l'accès | « Ce geste ne vise ni votre propre compte, ni celui du propriétaire. » |
| M. Joseph | Équipe LYO, carte d'A. Vidal nommée responsable | Suspendre, Retirer, Redonner l'accès | « Votre compte n'a pas l'autorisation « Propriétaire de la société ». » |
| L. Ferrand (administratrice, sans « nommer ») | Équipe FDF, carte de P. Lucien (responsable) | Redonner l'accès | refus « Responsables : nommer et retirer… » |
| L. Ferrand | fiche de J. Marie-Rose | Nommer responsable, Suspendre, Retirer | refus « Responsables : nommer et retirer… » (nommer) |
| L. Fontaine (administratrice) | fiche de T. Girard (vendeur) | Suspendre | refus « Gérer les vendeurs et les observateurs de l'établissement » |
| L. Fontaine | fiche de H. Perrin (responsable) | Suspendre | refus « Propriétaire de la société » |
| L. Fontaine | fiches d'E. Caron (suspendu) et de B. Lemaire (retiré) | Réactiver, Réintégrer | « Votre compte n'a pas l'autorisation « Gérer les vendeurs et les observateurs de l'établissement ». » (`sondes/s08c-reactiver-reintegrer.js`) |
| L. Ferrand | Établissements, carte FDF | Fermer l'établissement | refus « Établissements : créer…, modifier, fermer et rouvrir » |

Un geste permis manque aussi : L. Fontaine est autorisée à nommer et à retirer les responsables. Sur la carte de H. Perrin dans l'Équipe MTR, elle ne voit que « Redonner l'accès », alors que le serveur permet le retrait (s08b, « Le compte est retiré : il ne se connecte plus. »).

**Correction.**
1. Ajouter à la façade `Autorisations` (`base/autorisations.js`) une fonction `gestesSur(compteUuid, etablissementUuid)`.
   - Elle rend la liste des gestes de compte que la session peut faire sur ce compte : `compte.nommer_responsable`, `compte.redonner_acces`, `compte.suspendre`, `compte.reactiver`, `compte.retirer`, `compte.reintegrer`, `autorisations.cocher`, `compte.modifier`.
   - Elle reprend, sans rien écrire, les gardes que `base/gestes/m01.js` applique à chacun de ces gestes : compte visé, propre compte, propriétaire, rôle de la cible, autorisations de société, portée, auteur du retrait ou de la suspension.
   - Ces gardes deviennent des fonctions partagées entre le geste et cette lecture, pour qu'une seule source décide.
2. Dans `app-m1.js`, `droitsDEquipeM1`, `carteDeMembre` et `pgMembre` n'affichent un geste que s'il est dans `Autorisations.gestesSur(c.uuid, e.uuid)`.
3. `peutGererLesEtablissementsM1` et le menu de `carteEtablissement` (l. 77-78, 153-154) : `Autorisations.peut('societe.etablissements.gerer')`, la clé de société que le serveur exige.
4. Tests (`tests/comptes.js`, une étape par ligne du tableau) : le geste est absent pour le compte non permis et présent pour le compte permis (L. Fontaine voit « Retirer de la société » sur H. Perrin), dans l'Équipe comme dans la fiche.

### I2. « Comptes », la fiche d'un compte et le « Journal d'audit » sont redessinés sans image acceptée, et des fonctions de la maquette ont disparu

**Où.**
- `maquette/demo/app-m1.js` : `pgComptes` l. 590, `pgMembre` l. 604, `pgAudit` l. 653 et `pgAuditView`.
- `maquette/demo/app-real4.js` : 289 lignes retirées.

**Règles enfreintes.**
- `ecrans.md` l. 17 : « Les écrans de la maquette unique gardent leur style, sauf « Établissements », « Équipe de l'établissement », la fiche d'un établissement et « Rôle et autorisations » ».
- `ecrans.md` l. 15 : pas d'écran codé avant son image acceptée.
- Plan 1.18 : rebranchement « sans changement visible », avant toute correction.

**Preuves.**
- `en-cours/images-module-1/` ne contient aucune image de « Comptes », de la fiche d'un compte ni du journal (`ls *.html` : A-*, B-autorisations-*, B-cocher-je-vends, B-equipe, C1-C5).
- `sondes/captures/comptes-light-1280.png` : cartes du style de « Équipe », filtres en pastilles, « Créer un administrateur ».
- Gestionnaires de l'ancien `app-real4.js` (`git show d6c1a60e:…/app-real4.js`) sans remplaçant dans aucun `app-*.js` de 2e142cb4 (`grep` vide) :

| Ancien gestionnaire | Fonction |
|---|---|
| `A.admmod` / `F.admmod` | portée et autorisations de société d'un administrateur |
| `A.memrole` | changer de rôle vers ou depuis administrateur |
| `A.proptr` | transmettre la propriété |
| `A.etabcede` | céder un établissement |
| `A.etabprinc` | changer d'établissement principal |
| `A.etabsiret` | changer de SIRET |

- Les libellés non plus ne se retrouvent dans aucun `app-*.js`, ce qui exclut un gestionnaire seulement renommé : `grep` sur « Transmettre la propriété », « Céder », « principal », « SIRET » et « portée ». Le seul « Transmettre la propriété » restant est celui du cabinet (`app-cabr2.js` l. 123, `A.coltransm`).
- `administrateur.portee` est un geste du module 1 (plan, « Gestes ») qui existe dans la base sans aucun écran : `grep "'administrateur.portee'" demo/app-*.js` ne rend rien.
- `memident` (« Voir l'identifiant »), `nomannule` et `nomgarde` sont couverts par les décisions du coordinateur et ne sont pas comptés ici.

**Correction.**
1. Remettre `pgComptes`, `pgMembre`, `pgAudit` et `pgAuditView` dans le style de la maquette unique, celui de 2e142cb4^ : tableaux `fi-ta`, `fiPage`, `fiSec`.
   - Seule la source des données change : `Lire.ici('users')`, `Lire.ici('affectations')`, `Lire.ici('journal_audit')`, LP-01.
   - Les écrans nouveaux attendent leurs images.
2. Remettre « Modifier la portée et les autorisations de société » d'un administrateur sur le geste `administrateur.portee`, et sur `compte.modifier` avec `autorisations_societe`, qui existe (m01.js l. 869-882).
3. Remettre « Changer de rôle » sur `compte.modifier`.
4. Garder sur leur transition d'aujourd'hui (`ecrit('transition.<clé>', …)`) les écrans des modules suivants : transmettre la propriété, céder, établissement principal, changer de SIRET. Ils reviennent tels qu'ils étaient et se rebranchent avec leur module.
5. Si l'on veut le nouveau style pour ces trois écrans, dessiner leurs images et les soumettre à l'éditeur, sans coder avant.

### I3. Les tests du module 1 ont des vérifications qui ne peuvent pas échouer, une vérification perdue, et des échecs qui ne font pas échouer `run-all.sh`

1. **`tests/qui-regarde.js` l. 51** : `/\\b\\d{8}\\b/` est écrit dans une fonction passée à `page.evaluate`, pas dans une chaîne. La regex cherche donc une barre oblique inverse suivie de « b ».
   - `sondes/s06-regex.js` : `false` sur « Identifiant : 31872064 », `true` pour la regex attendue.
   - La vérification « aucun identifiant de connexion sur les N écrans ouverts » ne peut jamais échouer.
   - Mutation M4 (`sondes/muter.py`, `sondes/mutations/M4-identifiant-sur-la-fiche-d-un-compte.json`) : afficher « 31872064 » sur la fiche de tout compte, administrateur compris. `qui-regarde`, `comptes` et `soc-flows` restent tous à « aucune erreur ».
   - Correction : écrire `/\b\d{8}\b/` et `/\b\d{3} \d{3} \d{3}( \d{5})?\b/g` sans double barre ; ajouter la fiche d'un compte aux écrans visités (l. 46-49).
2. **`tests/qui-regarde.js` l. 27** : `b.disabled === (… ? b.disabled : false) || b.disabled` est toujours vrai (tautologie).
   - Correction : `[...document.querySelectorAll('[data-qui-compte]')].every(b => b.disabled === (Demonstration.comptes().find(c => c.uuid === b.dataset.quiCompte).statut !== 'actif'))`.
3. **`tests/qui-regarde.js` l. 53** : `c.etab === 'responsable' || !pages.lit` laisse passer tout responsable, même s'il lisait l'état du mot de passe d'un autre responsable.
   - Mutation M3 (`ROLES_VUS_PAR_LE_RESPONSABLE` élargi aux responsables) : `qui-regarde` ne la voit pas. Les tests de la base la voient (1 échec).
   - Correction : pour un responsable, vérifier que « Mot de passe : » n'apparaît que sur des cartes de vendeur ou d'observateur (lire `data-role` de la carte).
4. **`tests/qui-regarde.js` l. 74-76** : `if (lien)` saute la vérification quand le lien manque. « ne casse pas la société » est vrai dès que la page dépasse 20 caractères.
   - Correction : `t.expect(lien !== null, …)` avant le clic ; pour la page d'un autre module, attendre exactement « Cette page n'est pas ouverte à votre compte. » ou l'écran attendu.
5. **L'identifiant montré à un administrateur n'est vu par aucun test compté.**
   - Mutation M2 (`sondes/mutations/M2-identifiant-montre-a-un-administrateur.json`) : « Identifiant : 31872064 » sur les cartes de l'Équipe quand le lecteur est administrateur.
   - `qui-regarde` et `comptes` : « aucune erreur ».
   - Seul `soc-flows` voit l'échec (« identifiants cachés (Équipe) : ÉCHEC »), mais il sort avec le code 0 et `run-all.sh` ne le compte pas.
   - Correction : ajouter cette vérification à `tests/comptes.js` (L. Fontaine sur `EQUIPE('VIN')` et sur une fiche de compte), et faire sortir `soc-flows.js` en échec (`process.exit(errs.length ? 1 : 0)`).
6. **`tests/auts.js` a perdu le modèle de l'administrateur.**
   - L'ancien test vérifiait un modèle de 42 cases, sans paramètres ni vente. Le nouveau test l. 108-113, nommé « administrateur : modèle sans paramètres ni vente, par le geste de création », ne vérifie que la présence du champ `acces`.
   - Mutation M5 (`sondes/mutations/M5-modele-administrateur-avec-vente-et-parametres.json`) : `modele('administrateur')` garde les cases de vente et de paramètres. `auts` : aucune erreur ; base : 2462 réussis, 0 échec.
   - Mutation M5b (`sondes/mutations/M5b-modele-administrateur-toutes-les-cases.json`) : `modele('administrateur')` rend toutes les cases, celles du propriétaire, du livre de police et des articles fabriqués comprises. `auts`, `comptes` : aucune erreur ; base : 2462 réussis, 0 échec.
   - La règle existe toujours (`base/autorisations.js` l. 143-145, `m01.js` l. 936).
   - Correction : créer l'administrateur par la fenêtre (accès à tous), puis lire ses `autorisations_affectations` pour un établissement. Attendre l'égalité exacte avec la liste calculée depuis `referentiel_autorisations_etablissement` : toutes les cases valables sauf `CASE_DES_PARAMETRES`, `CASES_DE_VENTE`, les trois cases du propriétaire, le livre de police et les articles fabriqués. Ajouter le même scénario à `tests/base/gestes.test.js`.
   - Les nombres exacts d'avant sont devenus « entre 51 et 52 », contre le plan l. 831 (« Les nombres attendus des tests d'aujourd'hui … ne se relâchent jamais. Un module qui les change écrit le nouveau nombre »). Ancien `auts.js` en d6c1a60e : l. 20 `e.n === 47`, l. 24 « 16 sur 47 », l. 81 `e.on.length === 42`.
   - Les modèles se comparent aux attributs `data-vendeur` de la même page, ce qui est circulaire. Écrire les nombres attendus en dur, lus de `cahier/2` et du référentiel : 51 à Lyon, et le nombre de cases du modèle Vendeur et du modèle Observateur.
7. **`tests/comptes.js` l. 62-71** : l'étape « … puis refus du propriétaire dans une alerte » finit par `await t.aller('lfontaine', EQUIPE('LYO'));` sans aucune vérification.
   - Correction : dans le panneau d'un responsable, tenter le changement de rôle refusé et attendre le texte du catalogue dans `#alerte-…`, ou retirer la promesse du nom de l'étape si ce refus n'a pas d'écran.
8. **`tests/etablissements.js` l. 183** : `r !== 'ok'` accepte n'importe quel refus.
   - Correction : attendre la clé exacte (`refus.autorisation` avec l'autorisation des activités, ou la clé C5 du catalogue).
9. **`tests/comptes.js` l. 156-157** et **`tests/etablissements.js` l. 186-189** : l'isolation ne regarde que l'absence de cartes ; la barre latérale (F1) n'est jamais vérifiée.
   - Correction : voir F1, point 4.
10. **Gestes du module sans test navigateur** (plan 1.17 : « chaque geste de chaque écran du module ») :
    - `F.m1modifier` (`etablissement.modifier`) ;
    - « Réintégrer » ;
    - les filtres « Établissement » et « Origine » du journal ;
    - le clic sur le voile des fenêtres ;
    - un responsable qui crée un compte avec « Je vends » et un mot de passe ;
    - le filtre de territoire ;
    - `I.m1nomcode`.
    - Aucun geste qui écrit n'est vérifié après un rechargement (plan 1.17, « l'effet se voit après un rechargement ») : `grep -n "reload\|goto"` sur `etablissements.js`, `comptes.js`, `qui-regarde.js`, `auts.js` et `m1-outils.js` ne trouve que le premier chargement (`m1-outils.js` l. 12).
11. **Fichiers de tests du module 1 absents** (plan, « Tests en navigateur ») : `affichage-zero-appel.js`, `deux-onglets.js` et `persistance.js` n'existent pas (`ls tests/`). MODULE-1.md coche pourtant le rebranchement et ses tests.
12. **`run-all.sh` n'est pas réécrit comme le plan 1.17 le demande.**
    - Le plan demande `set -euo pipefail`, des tests en parallèle et un échec dès qu'un seul test échoue.
    - Restent hors de `ECHECS` : `charges-v7`, `charges-validee`, `clients`, `etab-flows`, `largeurs`, `soc-mobile`, `soc-flows`, `cab-routes`, `cab-flows`, `cab-graph`, `totaux`, `livre`, `dash`, `etab-routes`, `etab-mobile`, `cab-liens`, `cab-compta`, `retour`, `bulle`, `listes`, `vente-form`, `flows`, `hidden-actions` (×2), `debord`, `occasion`.
    - La mutation M2 le prouve : un échec de `soc-flows` laisse « TOUT EST VERT ».
    - Correction : réécrire `run-all.sh` selon 1.17. Chaque test sort avec 1 s'il a une erreur (ajouter `process.exit(errs.length ? 1 : 0)` ou l'équivalent là où il manque), et le script compte le code de sortie de chacun, avec la liste des échecs à la fin.

---

## Mineur

**M1. « Page introuvable » au lieu de « Cette page n'est pas ouverte à votre compte. »** (`ecrans.md` l. 51, plan S105)
- `app-m1.js` l. 119 (`pasOuverte` rend toujours `page.introuvable`), l. 282 (`pgEtabNew`), l. 707 et 710 (`viewSansDossierM1`).
- Sonde `s02-voir.js` : L. Ferrand sur `{v:'soc', t:'etabs', x:'new'}` (page de son espace, qu'elle n'a pas) lit « Page introuvable. ».
- La clé `page.pas_ouverte` existe au catalogue (`messages-fr.json` l. 44).
- Correction :
  - deux fonctions, `pageIntrouvable()` pour un établissement, un compte ou une entrée hors de la portée (l. 148, 430, 606, 669), et `pageNonOuverte()` (`page.pas_ouverte`) pour un écran de l'espace courant sans le droit (l. 282, 707, 710) ;
  - un test pour chacune.

**M2. Une erreur technique s'affiche telle quelle, en anglais, dans un toast** (plan 1.10 ; rappel de CLAUDE.md sur les erreurs)
- `app-ui.js` l. 454 : `echec` fait `toast(esc(err.message))`.
- `app-m1.js` l. 184, 192, 360 et 535 lèvent des `ErreurTechnique`. `A.m1acces` et `panneauDesDroits` lèvent des TypeError sur un uuid absent.
- Sonde `s09-erreur-technique.js` (bouton forgé ou carte périmée, par exemple après un geste dans un autre onglet) : toast « Cannot read properties of null (reading 'uuid') ».
- Message attendu : « Cette opération n'a pas pu être enregistrée. Rien n'a été modifié. » (`refus.base.structure`).
- Correction :
  - `echec` affiche `Messages.texte('refus.base.structure', {})` pour toute erreur qui n'est pas un refus, et garde `console.error(err)` ;
  - `A.m1acces`, `A.m1droits` et leurs voisins relisent le compte par `Lire.parUuid` et rendent `pageIntrouvable()` ou l'alerte du catalogue quand il est `null`.

**M3. Le journal d'audit déborde à 390 px**
- Sonde `s07-captures-et-debord.js` : `scrollWidth > clientWidth`, en-tête, barre d'outils et tableau jusqu'à 574 px, en clair comme en sombre.
- Capture : `sondes/captures/audit-light-390.png`.
- Les autres écrans du module ne débordent pas (Établissements, Équipe, Comptes, à 1 280 et 390 px, clair et sombre).
- Correction : avec I2 (retour au style de la maquette unique), garder le conteneur à défilement horizontal du tableau (`.fi-tw`) et une barre de filtres qui passe à la ligne. Ajouter la page à `tests/etab-mobile.js` ou à `debord.js`.

**M4. Gestionnaire en ligne `onsubmit="return false"`** (`app-m1.js` l. 314, formulaire `m1assistant`)
- C9 ne le voit pas : `verifier.py` enlève les chaînes avant de chercher `on…`, et la construction passe.
- L'écouteur délégué de `submit` (`app-ui.js` l. 475-477) fait déjà `e.preventDefault()` pour tout `form[data-f]`.
- Correction : retirer l'attribut, et étendre C9 aux attributs `on[a-z]+=` écrits dans les gabarits des `app-*.js`.

**M5. « Qui regarde » écrit hors du distributeur**
- `demonstration.js` l. 151 : `addEventListener` direct. `serveur('connexion.demonstration')` y part sans `data-occupe` et sans `.catch`.
- C9 ne regarde que `app-*.js` (`verifier.py` l. 674).
- Correction : `.catch(err => { console.error(err); fenetre.toast(Messages.texte('refus.base.structure', {}), 'warn'); })` et `occuper` autour de l'appel, ou un passage par `lancer` ; ou dire dans le plan que `demonstration.js` est hors de C9 et pourquoi.

**M6. Fichier parasite commité : `maquette-et-cahier/undefined/etab-flows-fin.png`** (commit 2e142cb4)
- `tests/etab-flows.js` l. 4 et 187 écrit dans `outdir + '/etab-flows-fin.png'`. Lancé sans second argument, il écrit dans `undefined/`.
- Correction :
  - `git rm -r maquette-et-cahier/undefined` ;
  - dans `etab-flows.js`, `const outdir = process.argv[3] || require('path').join(__dirname, '..', 'out');`.

**M7. MODULE-1.md et le plan ne disent pas l'état réel**
- « l'identifiant de connexion … la base ne le rend à aucun écran » est faux. Sonde `s10-identifiants-lisibles.js` : `Lire.ici('identifiants')` rend 7 lignes à C. Ferrand et 3 à M. Joseph (le sien et ceux de ses vendeurs et observateurs), 1 à L. Fontaine (le sien), comme le veut `lire.js`.
- Le rebranchement est coché, mais des écrans que le plan met au module 1 lisent encore les données d'aujourd'hui, pas la base :
  - `sideEtab` et `viewEtab` (F1) ;
  - `pgSocDash` et `pgSocId` (`app-real3.js` l. 284 et 309) : `FICHE_SOC[d]`, `etabsVus(d)` ;
  - `pgPostes` (`app-etab2.js` l. 477) : `M.postes` d'`etabData`, écrit par `transition.md` ;
  - `pgLaSociete` (`app-etab2.js` l. 489) : `identite(d)`, `fiscal(d)`, `DOS[d]`.
  - Le pont est retiré module par module (décision du coordinateur). Ce point ne demande que de l'écrire.
- `Demonstration.comptes()` rend un neuvième champ, `role_etablissement`, que le plan (l. 337) ne liste pas.
- Correction : écrire ces trois points dans MODULE-1.md, et le neuvième champ dans le plan l. 337 et dans `demonstration.md`.

---

## Tests qui figent le contraire d'une décision du coordinateur (à changer avec elle, pas des défauts nouveaux)

- **Identifiant montré comme dans les images** : ces tests attendent qu'aucun identifiant de 8 chiffres ne s'affiche, même au propriétaire ou au responsable, qui doivent le voir :
  - `tests/comptes.js` l. 14 (Comptes, C. Ferrand), l. 38 (Équipe LYO, C. Ferrand) et l. 86 (après la création) ;
  - `tests/qui-regarde.js` l. 41, pour tous les comptes.
  - Ils doivent attendre l'identifiant là où la règle le montre (propriétaire, responsable pour un vendeur ou un observateur, la personne) et son absence ailleurs, administrateur compris (`soc-flows.js` l. 37-39 reste juste).
  - La base le rend déjà (`s10`).
- **« Saisir un NIC » refuse un NIC inconnu** : `tests/etablissements.js` l. 101-105 crée un établissement avec le premier NIC à clé juste qui n'est pas pris (`nics.valide`, inconnu du répertoire) et l'attend « non vérifié au répertoire ». Le test doit attendre le refus, puis la création d'un NIC en diffusion partielle connu du répertoire simulé.
- Même chose pour `tests/base/gestes.test.js`, « en diffusion partielle, il n'est pas vérifié au répertoire », si l'établissement en diffusion partielle existe au répertoire (décision) : la date de vérification se pose alors comme pour tout établissement trouvé actif.

## Questions pour l'éditeur

Aucune question nouvelle. La page d'un écran non ouvert (« Accès refusé » de `cahier/5` contre « Cette page n'est pas ouverte à votre compte. ») est déjà dans la liste du coordinateur ; M1 suit `ecrans.md` l. 51 en attendant sa réponse.

## Ce qui tient (vérifié)

- **Gestes forgés depuis la page** (`s04-gestes-forges.js`) : refusés en `page.introuvable` ou `refus.autorisation` pour :
  - les vendeurs ;
  - les responsables hors de leur établissement ;
  - L. Ferrand hors de sa portée ;
  - les comptes du cabinet sur les uuid de leurs clients ;
  - Claire D. sur LYO.
- **Lectures de la base** (`lire.js`) : saines pour `users`, `etablissements`, `identifiants`, l'état du mot de passe (mutation M3 vue par la base) et `journal_audit` (propriétaire seul).
- **Identifiants** (`s05-audit-identifiant.js`) : aucun dans `journal_audit`, `notifications` ni `traces_audit`.
- **Gestes d'affichage sans appel au serveur** : les filtres de « Établissements » sont gardés par le test (la mutation M1, un filtre qui appelle le serveur, est tuée par `etablissements.js`). C9 ne la refuse pas à la construction : ce contrôle ne porte que sur les marques.
- **Écrans** : aucune erreur de page sur les quatre combinaisons 1 280 et 390 px, clair et sombre (`s07`). Les fonds et textes sombres sont appliqués.

## Liste ordonnée des corrections

1. **F1** : garde lue à la base dans `viewEtab` et `sideEtab` (« Page introuvable », aucune donnée d'un autre établissement dans la barre), clé d'aujourd'hui par uuid au lieu du nom (`CLE_DU_NOM` supprimé), `compteDe` sans homonyme ; tests de la barre latérale et de l'homonyme.
2. **F2** : répertoire simulé dans la base. `etablissement.creer` y lit l'adresse, la commune, le territoire, le code d'activité et sa nomenclature, refuse un SIRET inconnu ou fermé, et ne prend au client que l'adresse en diffusion partielle. Écran sans `code_commune` ni `code_activite`. Scénarios de base remplacés, deux messages au catalogue, `cahier/6`.
3. **I1** : `Autorisations.gestesSur(compte, etablissement)` fondé sur les gardes des gestes ; `droitsDEquipeM1`, `pgMembre`, `peutGererLesEtablissementsM1` et le menu « Fermer / Rouvrir » branchés dessus ; un test par ligne du tableau d'I1.
4. **I3.1 à I3.5** : regex de `qui-regarde.js` l. 41 et 51 réparées, tautologie l. 27 remplacée, responsable l. 53 resserré, `if (lien)` et « ne casse pas » rendus stricts, identifiant chez un administrateur vérifié dans `comptes.js`, `soc-flows.js` sort en échec.
5. **I3.12** : `run-all.sh` réécrit selon le plan 1.17, chaque test compté.
6. **I3.6 à I3.11** : modèle de l'administrateur testé (navigateur et base), nombres exacts dans `auts.js`, étape muette de `comptes.js` complétée, clé exacte en C5, gestes sans test couverts, `affichage-zero-appel.js`, `deux-onglets.js` et `persistance.js` écrits.
7. **I2** : Comptes, fiche d'un compte et Journal d'audit remis dans le style de la maquette unique ; portée et autorisations de société de l'administrateur sur `administrateur.portee` et `compte.modifier` ; « Changer de rôle » remis ; transmission, cession, établissement principal et changement de SIRET remis sur leur transition jusqu'à leur module.
8. **Décisions du coordinateur** : avec l'affichage de l'identifiant et le refus du NIC inconnu, retourner les tests qui figent le contraire (`comptes.js` l. 14, 38 et 86, `qui-regarde.js` l. 41, `etablissements.js` l. 101-105, scénario de base sur la diffusion partielle).
9. **M1** : `pageIntrouvable()` et `pageNonOuverte()` distinguées, avec tests.
10. **M2** : erreur technique affichée par `refus.base.structure` ; gestes du module qui relisent la fiche avant d'agir.
11. **M3** : journal d'audit sans débordement à 390 px, ajouté au test des débordements.
12. **M4** : `onsubmit` en ligne retiré ; C9 étendu aux attributs `on…` des gabarits.
13. **M5** : « Qui regarde » avec `.catch` et `occuper`, ou exception écrite au plan.
14. **M6** : `undefined/etab-flows-fin.png` retiré ; dossier de sortie par défaut dans `etab-flows.js`.
15. **M7** : MODULE-1.md, plan l. 337 et `demonstration.md` mis à jour (identifiants lisibles, écrans qui lisent encore les données d'aujourd'hui, neuvième champ de `Demonstration.comptes()`).
