# Vérification 1 du socle avant les parties

Vérificateur indépendant et adverse, sans rien corriger (tour 1). Règles lues au commit `84734c3d` (HEAD de
`.claude/rules`). Tous les essais tournent sur des copies dans `/tmp/claude-0/s/776445562285/scratchpad/verif-plan-socle-1/`
(`racine/` : copie de CONSIGNES.md, decoupage, donnees, outils, sortie, parties) ; aucun original n'a été lancé en
écriture, aucun fichier de `plan-parties` n'est changé hors de celui-ci.

**Verdict : pas OK.** Cinq défauts bloquants (B1 à B5), onze non bloquants (N1 à N11).

## 1. Ce qui est prouvé bon

- **Essai SQL du socle** relancé (`essai-socle.sql`, PostgreSQL 18 jetable dans `/dev/shm`, port 55271, sous
  `postgres` par `runuser`) : initdb, démarrage, psql, arrêt et effacement à 0 ; 162 vérifications « OK », 0 « ÉCHEC »,
  **0 ERROR** au journal du serveur, aucun nom tronqué, fin « ESSAI DU SOCLE : TOUT EST PASSÉ », rien laissé dans
  `/dev/shm`. Le fichier essayé est identique à l'original.
- **Section 2 de commun/tables-de-la-base** : 182 lignes de règle attendues au découpage, 182 placées, 0 manquante,
  0 en trop, chacune recopiée mot pour mot au commit `84734c3d`, dans l'ordre ; seule l'introduction
  (`tables-de-la-base.md:10`) n'est pas placée, ce qui est normal. `.regles.json` : 182 identifiants.
- **Conventions du commun** comparées aux règles : trois rôles et script d'installation (`tables-de-la-base.md:156`
  à `:161`), réglages `piliqi.*` lus par `NULLIF(current_setting(…, true), '')`, modèles de politiques par niveau
  (`:33` à `:39`, `:50` à `:54`, `:121` à `:133`), clés composées `ON DELETE RESTRICT` (protocole 2), noms des
  colonnes d'auteur (`:50`, `:53`), `$fillable` (`:214`), déclencheurs, verrou du propriétaire
  (`comptes-et-equipe.md:103`) : conformes, hors B4, B5, N3, N5, N6, N7 et N8 ci-dessous. Le script d'installation de
  `tables-de-la-base.donnees.md` n'a pas été lancé tel qu'il est écrit : l'essai a le sien (section 0).
- **Porte du découpage** relancée sur la copie : 151 parties, 47 fichiers communs, 4 451 lignes de règles,
  3 580 écrans, 330 tables, **0 problème** ; identique à `donnees/porte-decoupage.txt`.
- **Registre des noms** (`donnees/noms-partages.tsv`) : 86 lignes de 7 colonnes, en-tête exact, 86 noms uniques,
  aucun sans lot, aucune signature « nom à confirmer », états 45 « fixé » et 41 « demandé ». Chaque nom des quatre
  `.noms.tsv` écrits (commun 18, factures 48, tableau de bord 27, charges 14) a la même sorte, la même partie, le même
  lot et la **même signature, octet pour octet**, que le registre (0 écart).
  - A2 réglé : `GenererLesEcritures` à societe/ecritures seule, L37 ; `ecritures_de_la_societe` et
    `lignes_ecriture_de_la_societe` demandées à societe/ecritures.
  - A3 réglé : `TvaDeLaPeriode` un seul contrat à societe/tva, L35, avec tout ce que demande la critique
    (collectée, déductible des achats, des charges validées et à part des charges à valider, régularisations, à payer
    réelle et estimée, CA3, écart, report), recopié tel quel dans les trois `.noms.tsv`.
  - B1 : `EnregistrerJeton` (L08) et `InscrireAuJournal` (L05) une signature chacun ; `TableDeTotaux`,
    `RegistreDesTotaux` (L91), `GardeDesFonctions`, `factures_chercher_par_nom` (L21) ont un lot.
  - B3 : `factures_client_ouvertes_idx` dans la fiche `factures` (registre « conforme ») ; `etats_preuve_facture`
    proposée par etablissement/factures, sa propriétaire.
  - B4 : `attestations_assurance` (Société) et `attestations_assurance_etablissements` (Établissement), une ligne
    chacune, à societe/identite ; `preparations_modele_repete` une seule ligne, Établissement, à etablissement/factures.
  - B5 : clé de `totaux_ventes_taux_jour` identique au registre, à la fiche de factures (`factures.donnees-2.md:188`)
    et au tableau de bord (`tableau-de-bord.donnees.md:59`).
  - B8 : `verrouiller_lien_du_cabinet (p_lien uuid, p_compte bigint, p_case text, p_etablissement uuid,
    p_geste text) RETURNS TABLE (…)`, L48, à societe/cabinet-comptable.
  - `donnees/tables-proposees.tsv` : 30 tables, une ligne chacune, un niveau et une partie ; `index-demandes.tsv` :
    32 demandes.
- **Parties d'essai** : comparées à leurs copies de `retires/plan-socle/`, seuls ont changé les `.noms.tsv`, les
  `.tables-proposees.json`, la ligne de l'index demandé dans `factures.donnees.md` et la ligne de la clé dans
  `tableau-de-bord.donnees.md` : rien hors du registre.
- **Outils** (détail en section 3) : 40 altérations de la porte rejouées par moi sur une copie de `racine-essai`,
  avec mes propres copies des outils : **40 trouvées sur 40**, chacune par son contrôle (C01 à C28) ; 15 altérations de
  ma main sur commun et charges (12 trouvées ; les 3 manquées sont dites en section 3) ; 11 altérations de la fusion
  (10 trouvées, 1 manquée : B2) ; `--ecrire` avec conflit n'écrit rien (0 fichier changé,
  empreintes SHA-256 avant et après) ; filtre sans argument qui écarte `.corrections.md` et `.corrections-N.md` ;
  `--citations-en-blocs` qui réécrit et liste ce qu'il ne peut pas réécrire ; porte affichée en entier et écrite par
  partie (`donnees/porte-<espace>-<nom>.txt`).

## 2. Défauts bloquants

### B1. Le SQL des annexes du commun ne passe pas tel qu'il est écrit
- **Fichiers** : `sortie/commun/tables-de-la-base.donnees-2.md:201`, bloc « Gardes nées avec les comptes » (L04),
  après `CREATE POLICY affectations_fn_auteur_lecture …` ; cause : `travail/plan-socle/outils/extraire_sql.py`,
  `'gardes-l04': bloc(d, e, sauf=('documents_essai',))`, qui retire la ligne `CREATE TRIGGER documents_essai_20_auteur …`
  et garde sa suite.
- **Preuve** : la ligne orpheline `  FOR EACH ROW EXECUTE FUNCTION public.garde_auteur_de_l_etablissement('auteur_id');`.
  J'ai lancé, sur une seconde grappe jetable (port 55272), l'installation et les squelettes de l'essai puis les
  3 blocs ```sql de `donnees-2` et les 17 de `donnees-3`, tels qu'ils sont écrits
  (`verif-plan-socle-1/faire_essai_annexes.py`, `essai-annexes.sql`, `essai-annexes.sortie.txt`) :
  **1 ERROR**, `syntax error at or near "FOR"`, ligne 919 ; tous les autres blocs passent. L'essai officiel ne l'a pas
  vu parce qu'il lance `essai-socle.sql`, et non les blocs que les parties recopieront ; l'annexe dit pourtant ses blocs
  « tirés … sans retouche ». C'est aussi du code incomplet (protocole 1).
- **Correction** : dans `extraire_sql.py`, retirer l'instruction entière (jusqu'à son `;`), ou la rendre sous sa forme
  générale `CREATE TRIGGER <t>_20_auteur BEFORE INSERT OR UPDATE OF auteur_id ON <t> FOR EACH ROW EXECUTE FUNCTION
  public.garde_auteur_de_l_etablissement('auteur_id');` en commentaire ; ré-extraire ; ajouter à l'essai une étape qui
  lance les blocs des annexes tels qu'écrits, à 0 ERROR.

### B2. La fusion écrase sans rien dire la signature fixée au registre quand le propriétaire en fixe une autre
- **Fichier** : `outils/fusionner_propositions.py`, lignes 169 à 177 et 226.
- **Preuve** : `CONSIGNES.md:190` dit : « Quand la signature fixée au registre et celle que fixe la partie
  propriétaire diffèrent, la fusion le dit en conflit et n'écrit rien. » Sur une copie, j'ai changé dans
  `commun/tables-de-la-base.noms.tsv` la signature de `retirer_le_contexte` (`()` → `(p_tout boolean)`), nom que
  seule cette partie nomme : fusion à blanc, **aucun conflit nouveau** (les 2 de départ seulement), et l'action
  « nom fixé par sa partie : retirer_le_contexte · L03 · (p_tout boolean) … ». Relancée avec `--ecrire-dans`, elle
  écrit un `noms-partages.tsv` dont la ligne 21 porte `retirer_le_contexte … (p_tout boolean) RETURNS void …`, sans
  conflit pour ce nom. Le code met `('registre', r)` dans `fixe` (ligne 171), puis l'exclut de `autres` (ligne 174) ;
  la ligne 226 récrit ensuite le registre. Seuls les 2 conflits restants empêchent aujourd'hui `--ecrire` d'enregistrer
  l'écrasement. Le texte violé est `CONSIGNES.md:190`.
- **Correction** : quand le registre est « fixé » et qu'une entrée « fixé » du propriétaire a une autre signature
  normalisée, ajouter le conflit « signature fixée au registre ≠ signature du propriétaire », mettre
  le nom dans `noms_en_conflit`, ne rien récrire ; ajouter ce cas aux essais d'altération de la fusion.

### B3. `a-realigner.md` n'est pas complet
- **Fichier** : `travail/plan-socle/a-realigner.md`. Comparé point par point à la critique (A1 à A8, B1 à B12, B bis
  et C) ; ce qui manque, pour les trois parties d'essai :
- **factures (A5, A6, W29)** : aucune ligne ne lui fait prendre `verrouiller_proprietaire_de_la_societe`
  (commun, L04), absent aussi de `factures.noms.tsv`. `comptes-et-equipe.md:103` veut que chaque vente, encaissement
  ou ouverture de caisse du compte du propriétaire relise d'abord, avant toute autre écriture, sous ce verrou, « chaque
  paire avec son test du groupe `concurrence` ». La porte ne peut pas le voir : C16 ne contrôle que les gardes que la
  partie nomme déjà. Correction : pour les gestes que factures possède (émission d'une facture, et l'encaissement s'il
  est à elle ; l'ouverture de caisse est à une autre partie), le nom pris (L04, signature du registre), une étape 0
  avant le jeton (ou la raison écrite pour laquelle le jeton passe avant), et le test de concurrence « émission contre
  transmission de la propriété ».
- **charges (A4)** : rien ne lui dit que l'auteur qui crée la ligne s'écrit `auteur_id` et `auteur_cabinet_id`
  (`tables-de-la-base.md:50`, forme du commun) au lieu de `deposee_par_id`, `deposee_par_cabinet_id` et de leurs
  `X_cabinet_id`, `X_lien_id` ; les seconds auteurs gardent la forme `<geste>_par_id`, `<geste>_par_cabinet_id`
  (`tables-de-la-base.donnees.md:198`) ; `remplacee_par_id`, qui vise un fichier, ne se renomme pas. Rien ne lui dit
  non plus de prendre les noms de politiques du commun (`<t>_lecture`, `_ajout`, `_modification`,
  `<t>_fn_<sujet>_<commande>`) au lieu de ses portées « P-L » et « P-E » ; même chose pour factures. La seule ligne
  « C24 : « Règles communes » réécrites » ne le dit pas.
- **charges (B10, W30)** : l'effet de W30 sur « Place des documents » (dépôts du cabinet lié) n'y est pas, et la porte
  ne le verra pas (N9).
- **Restes de la critique absents du fichier** (à ajouter, ou à renvoyer expressément à la critique dans son en-tête) :
  - charges : la limite de l'avoir fournisseur (bloquant B1 de son bilan, critique C) ; l'expert-comptable qui écrit
    sans déclaration (N1 du bilan) ; la citation faible `isolation-cabinets.md:33` (B11) ;
  - factures : point 19 sans recommandation, `production-comptable-du-cabinet.md:29`, deux preuves d'index (critique C) ;
  - tableau de bord : « 81 lectures, dont 80 avec leur plan » (B7) ; les relectures W29 et W30 restées dans
    `tableau-de-bord.corrections-3.md:53` (B9) ; `isolation-espace-de-la-societe.md:60` à remplacer par
    `isolation-et-lectures.md:38` (B11) ; le point 13 (`fins_exercice`) à récrire en demande à
    societe/parametres-fiscaux (B6) ; les 3 points non bloquants de son bilan (critique C) ;
  - les trois : le trou des chemins, écrit trois fois, à ranger en un seul point d'un fichier commun (B11).
- **Ouverture du fichier** : « La fusion écrite est passée à 0 conflit » est contredit plus bas (2 conflits depuis le
  découpage, `--ecrire` refusé) ; dire l'état réel en tête.

### B4. Point 4 du commun : l'option appliquée affaiblit deux contrôles contre la règle, alors que la forme conforme est prouvée
- **Fichiers** : `sortie/commun/tables-de-la-base.donnees-2.md`, point ouvert 4 ; `tables-de-la-base.donnees.md`,
  « Extensions » et script d'installation ; `tables-de-la-base.donnees-3.md`, V05 et V11.
- **Preuve** : `tables-de-la-base.md:152` veut « que `PUBLIC` n'a le droit d'exécuter aucune fonction, droits par
  défaut compris », et `:168` que chaque fonction naisse sans droit pour `PUBLIC`. L'option appliquée « V05 et V11
  exceptent les fonctions d'une extension (118 dans l'essai) » laisse 118 fonctions exécutables par `PUBLIC` et retire
  ce cas des contrôles de la nuit. La recommandation du même point (le script d'installation crée `pg_trgm` et
  `btree_gin` et retire `EXECUTE` à `PUBLIC` sur leurs fonctions) passe l'essai T04 et ne demande aucune décision :
  la règle la veut déjà. L'option (a) diffère de la recommandation, contre `organisation-du-travail.md:65` (l'option a
  est la recommandation de Claude) ; les 148 parties et les contrôles V05 et V11 copieraient cette exception.
- **Correction** : appliquer la recommandation tout de suite : script d'installation de `tables-de-la-base.donnees.md`
  avec `CREATE EXTENSION` et le `REVOKE EXECUTE … FROM PUBLIC` sur les fonctions des deux extensions, la première
  migration gardant `CREATE EXTENSION IF NOT EXISTS` (`tables-de-la-base.md:191`) ; V05 et V11 sans exception ; le
  point 4 devient un fait, sans question.

### B5. La garde d'auteur commune refuse l'expert-comptable déclaré, et le commun ne dit pas où elle s'applique
- **Fichiers** : `sortie/commun/tables-de-la-base.donnees-2.md:161` (« déclencheur `<t>_20_auteur` de chaque table qui
  a un auteur d'un établissement ») et le corps de `garde_auteur_de_l_etablissement` ; `tables-de-la-base.donnees.md:238`
  (forme du déclencheur, sans limite de niveau).
- **Preuve** : l'expert-comptable déclaré voit, ajoute, saisit et valide les charges (`comptes-et-equipe.md:58`) ; son
  compte est un compte de la société cliente, donc la colonne `auteur_id` d'une ligne qu'il écrit
  (`tables-de-la-base.md:50` ; `charges.donnees.md:18` le range déjà dans l'auteur « compte de la société »). Les
  charges ont aussi des auteurs d'un établissement (notes de frais), donc le déclencheur selon la phrase du commun.
  `cabinets.md:61` ne refuse l'expert-comptable que dans une table d'un établissement. Essai (grappe jetable, port
  55273, `essai-garde-auteur.sql`, `essai-garde-auteur.sortie.txt`) avec la fonction telle qu'écrite au commun et le
  déclencheur de sa forme : l'expert-comptable est refusé (« compte non autorisé dans cet établissement ») sur une
  ligne « Toute la société » (`etablissement_id` nul) comme sur une ligne d'un établissement, lien rempli. Une partie
  qui suit le commun casse donc la validation des charges, ou bien n'y met pas la garde et ne contrôle plus l'auteur
  d'un établissement.
- **Correction** : le commun dit à quels niveaux va `<t>_20_auteur` (Établissement, et la ligne d'un établissement d'une
  table « Société et établissement ») et ce que fait une table que le cabinet ou l'expert-comptable écrit : soit la garde
  accepte l'expert-comptable quand la ligne porte le `lien_id` de sa déclaration (`comptes_expert_comptable`), après
  `verrouiller_lien_du_cabinet`, soit ces tables ont une garde à part ; avec le test (expert-comptable accepté sur une
  charge, refusé dans une table d'un établissement).

## 3. Outils : essais faits par moi

| Essai (copie) | Attendu | Obtenu |
|---|---|---|
| Fusion à blanc, sans altération | état connu | code 1 ; 4 parties, 36 actions, 0 défaut de forme, 35 avis, 2 conflits (index demandés `preparations_modele_repete_a_revoir_idx`, `etats_preuve_facture_a_suivre_idx`, fiches absentes chez factures) |
| Propriétaire qui change une signature fixée au registre | conflit | **aucun conflit** (B2) |
| Preneur qui change la signature d'`EnregistrerJeton` | conflit | conflit |
| Deux preneurs, deux signatures, aucune fixée (nom ôté du registre) | conflit | conflit (« sans signature fixée par commun/demandes-repetees ») |
| Table nouvelle proposée par une partie non propriétaire | refus | 2 conflits, dont « proposée par une partie qui n'en est pas propriétaire » |
| Niveau d'une table changé (`modeles_repetes`) | conflit | conflit |
| En-tête du `.noms.tsv` faux ; nom sans lot ; « nom à confirmer » | défaut de forme | les trois trouvés |
| Deux lots pour `GenererLesEcritures` | conflit | conflit |
| Index demandé absent de la fiche de `factures` | conflit | conflit |
| `--ecrire` avec conflits | rien écrit | code 1, 0 fichier changé |
| Porte : 40 altérations de `essai_mutations.py`, rejouées avec mes copies | 40 | 40 |
| Porte : plage, `:N` seul, ligne vide, terme retiré, W30 sans point, lot absent, lot ≠ registre, commit absent, P+ et rôle hors liste, annexe non nommée, lot vide au `.noms.tsv` (commun) | trouvé | 11 sur 11 (C11, C12, C22, C23, C18, C10, C19, C05, C07) |
| Porte : « Règles communes » dans le commun | C24 | rien, voulu : le commun est exempté ; dans charges, C24 trouvé |
| Porte : preneur qui change la signature d'`EnregistrerJeton` (nom « demandé ») | C08 | rien : C08 ne vise que les noms « fixé » ; seule la fusion le voit (41 noms sur 86 sont « demandé ») ; avec `sans_casse_ni_accents` (« fixé »), C08 trouvé |
| Porte : `users.md:20`, `regles-inventees.md:3`, `cahier/2/inventee.md:3` | refus | **rien** (N1) |
| `cahier/2/users.md:9999` | C12 | C12 |
| Sans argument, avec `charges.corrections.md` et `charges.corrections-3.md` | ignorés | ignorés |
| `--citations-en-blocs` (charges, commun) | réécrit, liste le reste | réécrit (« section 2, « Index » » …), avis C11 pour 112 et 9 citations vers des communs non écrits |
| Taille | 34 500 visés (36 000 − 1 500), 40 000 au plus | conforme à D16 ; commun : 39 920 (C04, N4) |

## 4. Les 17 consignes de la critique (section D ; la tâche en annonce 16)

| D | Consigne | Dans CONSIGNES.md | Contrôle | Essai |
|---|---|---|---|---|
| 1 | Ordre de lancement | lignes 33 à 38 | C23, fusion | W30 pas encore dans les règles (attendu après le socle) ; fusion à 2 conflits |
| 2 | Format des `.noms.tsv` | lignes 186 à 190 | C07, C08, fusion | trouvé |
| 3 | Contrôle de la fusion | lignes 188 à 190, 199, 218 | fusion | deux signatures sans signature fixée et table d'un non-propriétaire : trouvés ; propriétaire contre registre : **raté** (B2) |
| 4 | Propriétaire d'une écriture | section 4, « Tables écrites » | C14, C15, C17 | trouvé (rejeu des 40) |
| 5 | Registre des tables proposées | ligne 199, ligne 201 | fusion | trouvé |
| 6 | Registre des index demandés | ligne 206 | fusion, C25 | trouvé |
| 7 | Colonnes lues | ligne 113 | C26 | trouvé (rejeu) |
| 8 | Commit des règles | « Commit des règles » | C10, C13 | trouvé |
| 9 | Citations | « Citations » | C11, C12, `--citations-en-blocs` | fichier inconnu ou cahier sans préfixe non vu (N1) ; plages en bloc de code non vues (N2) |
| 10 | Section 8 | ligne 148 | C18 (ordre de `cahier/5` § 3.1) | trouvé |
| 11 | Étapes et gardes | section 4, étapes | C16 | trouvé pour les gardes nommées ; une garde que la partie ne nomme pas reste invisible (B3) |
| 12 | Liste fermée des rôles | lignes 156 à 179 | C19 | trouvé ; liste tirée des règles (`equipe-du-cabinet.md:25`) |
| 13 | Section 9 | lignes 138 à 155 | C21, C23 | trouvé |
| 14 | Plan des annexes | « Taille et annexes » | C05, C27 | trouvé |
| 15 | Essais SQL et EXPLAIN | lignes 213, 214 | C28 | trouvé ; les squelettes se relisent (ligne 255) |
| 16 | Outils | lignes 54, 69, 219 | porte entière, filtre, marge | trouvé |
| 17 | Contrats communs | ligne 195 | C20 | trouvé ; tiré de `donnees/contrats-communs.tsv`, `commun/a-faire` n'étant pas écrit |

CONSIGNES.md porte les 17 consignes, sans contradiction avec les règles ; une seule boucle dans son ordre de
lancement (N11). Sa ligne 190 est juste, c'est l'outil qui ne la suit pas (B2).

## 5. Défauts non bloquants

- **N1. Citations vers un fichier inconnu non vues** (`outils/assembler.py`, `RE_FICHIER` ligne 279) : `users.md:20`
  (fichier du cahier sans `cahier/2/`), `regles-inventees.md:3` et `cahier/2/inventee.md:3` passent sans rien dire.
  Correction : toute forme `<nom>.md:N` qui n'est ni une règle, ni un fichier de `cahier/2`, ni un fichier du plan est un
  C11 (« fichier inconnu, ou fichier du cahier sans `cahier/2/` »).
- **N2. Plages dans les blocs de code du commun** : `tables-de-la-base.donnees-2.md:56` (« tables-de-la-base.md:178-180 »)
  et `tables-de-la-base.donnees-3.md:109` (« tables-de-la-base.md:169-172 »), contre la forme unique ; `citations()`
  saute les blocs de code. Correction : deux identifiants ; la porte lit aussi les commentaires SQL.
- **N3. `garde_auteur_de_l_etablissement` ne lit pas le statut du compte** (`tables-de-la-base.donnees-2.md`, bloc
  L04) : son commentaire promet la protection contre « un retrait ou une suspension », mais elle ne relit que
  `role_societe` et l'affectation, jamais `users.statut` (`actif`, `suspendu`, `retire` : `cahier/2/users.md:24`,
  `:62`). Essai (`essai-garde-auteur.sql`) : un compte `suspendu` et un compte `retire`, affectés, écrivent tous
  deux. `verrouiller_lien_du_cabinet` (`tables-de-la-base.donnees-3.md`) ne lit pas non plus le statut du compte du
  cabinet ou de l'expert-comptable (seul `societes.statut` du cabinet). Correction : `AND u.statut = 'actif'` dans les
  deux relectures sous verrou, et leurs tests de concurrence (suspension contre écriture).
- **N4. Taille du commun** : 39 920 caractères assemblés, à 80 de la limite de 40 000 ; ses règles seules en font
  37 006. W30 lot 1 récrit `tables-de-la-base.md` et la fera dépasser. Correction : partager dans le découpage
  (`commun/tables-de-la-base` et `commun/securite-de-la-base`, point 1) avant le commit de W30.
- **N5. Points ouverts du commun hors de la section 9** : la section 9 en porte 3 ; les points 4 à 16
  (`tables-de-la-base.donnees-2.md`, « Points ouverts détaillés ») ne sont pas où CONSIGNES.md les veut, et C21 ne les
  contrôle pas. Avec 80 caractères de marge, ils ne tiennent pas dans le fichier principal : le partage de N4 vient
  d'abord. Correction : après le partage, une ligne par point en section 9 (sorte, règle, renvoi), ou une consigne qui
  admet cette annexe.
- **N6. Point 3 (`<t>_fn_recherche_lecture … USING (true)`)** : vrai conflit entre `tables-de-la-base.md:106` et
  `:141`, bien soumis à l'éditeur ; mais le contrôle qui refuse `USING (true)` sous tout autre nom est remis « à la
  première fonction de recherche ». Les politiques permissives s'additionnent : toute fonction du rôle des migrations lit
  alors toutes les lignes de la table. Correction : écrire ce contrôle maintenant parmi V01 à V14, et une consigne qui
  oblige la fiche d'une telle table à dire que chaque autre fonction y filtre par le contexte.
- **N7. Formes de clés absentes de « Clés étrangères »** (`tables-de-la-base.donnees.md`) : table d'un dossier
  (`tables-de-la-base.md:47`), ligne du cabinet visée par le client (`:52`) ; la forme « Table d'un cabinet écrite aussi
  par la société cliente » ne donne pas ses clés `(client_societe_id, auteur_client_id) → users (societe_id, id)` et
  `(societe_id, auteur_id) → users (societe_id, id)`. Le texte de la règle est en section 2. Correction : les écrire.
- **N8. Niveau « Société et établissement » rangé à `BelongsToSociete`** (`tables-de-la-base.donnees.md:249`) : dans
  le panneau d'un établissement, la première barrière de Laravel ne filtre pas par l'établissement, seule la sécurité
  des lignes le fait ; le protocole 2 veut `BelongsToEtablissement` pour les données d'un établissement. Correction : le
  soumettre en section 9 (portée qui filtre `etablissement_id IS NULL OR = établissement actif`).
- **N9. `donnees/decisions-annoncees.tsv`** : W30 n'y a qu'un effet (« Paiement par lien ») ; le cabinet gratuit et
  la place des dépôts du cabinet (critique B10, charges) n'ont aucun déclencheur, et C23 ne les verra pas. Correction :
  ajouter les effets et leurs déclencheurs.
- **N10. Écarts connus du découpage, déjà dits par `a-realigner.md`** : lots du registre absents des lots de leur
  propriétaire (`CompterFacture` L21, `RembourserLaDetaxe` L24, `AnonymiserLesFiches` et `FichesAAnonymiser` L80,
  `ReglerLesTypesHabituelsAction` L34 ; commun sans lot) ; `actions_traitees_de_la_societe` encore au découpage ; deux
  conflits de fusion restants. Correction : lots et table au découpage ; les deux conflits se règlent quand factures
  écrit les fiches d'`etats_preuve_facture` et de `preparations_modele_repete`, au réalignement (voir N11).
- **N11. Boucle dans l'ordre de lancement** (`CONSIGNES.md:37`) : la fusion doit passer et ses conflits se régler
  avant le réalignement des parties déjà écrites, mais les deux conflits restants ne se règlent que par ce réalignement
  (fiches de factures). Correction : dire que le réalignement de la partie propriétaire peut régler un conflit, la
  fusion écrite venant juste après.

## 6. Fichiers de cette vérification

`/tmp/claude-0/s/776445562285/scratchpad/verif-plan-socle-1/` : `racine/` (copie), `lancer-essai.sh`, `essai-socle.sql`
et sa sortie, `faire_essai_annexes.py`, `essai-annexes.sql`, `essai-annexes.sortie.txt`, `verif_regles.py`,
`essai-garde-auteur.sql` et sa sortie, `mut_fusion.py`, `mut-fusion/` (dont `registre-ecrit/`), `mut_assembler.py`, `mut_assembler2.py`, `mut-assembler/`, `rejeu/` (rejeu des 40
altérations, `rejeu/mutations.txt`).
