# Réalignement des trois parties d'essai sur le registre (tâche 3)

Le registre est réglé : `donnees/noms-partages.tsv` (86 noms à la tâche 3, 87 depuis que le socle y a ajouté `garde_auteur_avec_expert_comptable`, chacun avec une partie propriétaire, un lot et une seule
signature), `donnees/tables-proposees.tsv` (30 tables), `donnees/index-demandes.tsv` (32 demandes),
`donnees/colonnes-demandees.tsv` (11 colonnes). Une première fusion écrite est passée à 0 conflit et 0 défaut de
forme ; le découpage, réappliqué, passe sa porte à 0 problème.

**État réel de la fusion, après la vérification 1 du socle** (`travail/plan-socle/fusion-a-blanc-2.txt`) : la fusion à
blanc dit **3 conflits**, et `--ecrire` n'écrit donc rien. Le registre a été corrigé à la main pour le socle
(`travail/plan-socle/outils/corriger_registre_2.py`, copie d'avant dans `retires/plan-socle/donnees/`) :
- `garde_auteur_de_l_etablissement` : etablissement/factures garde l'ancienne signature, sans la relecture du statut du
  compte ni le refus d'une ligne sans établissement ; conflit jusqu'à ce que factures recopie celle du registre ;
- `etats_preuve_facture_a_suivre_idx` et `preparations_modele_repete_a_revoir_idx` : index que le tableau de bord
  demande sur deux tables de factures qui n'ont pas encore leur fiche ; conflits jusqu'à ce que factures les écrive.
Les trois se règlent par le réalignement de factures, la fusion à blanc puis avec `--ecrire` venant juste après lui,
avant toute autre partie (CONSIGNES.md, « Ordre de lancement », point 3).

Ce fichier dit ce que chaque partie d'essai doit encore changer pour suivre le registre. Il compte en trois blocs :
1. ce que la tâche 3 a déjà changé dans les fichiers de la partie (registre seulement) ;
2. les écarts que la porte d'assemblage relève ;
3. ce que la porte ne voit pas.

Les écarts que les changements de la tâche 3 ont eux-mêmes fait naître sont marqués « (né du registre) ».

Commandes de la tâche 3 et chiffres d'alors (racine `plan-parties`), dans cet ordre ; l'état d'après le socle corrigé est dit plus haut et dans « Pour les trois parties », et les sections « Écarts de la porte » de chaque partie gardent les comptes de la tâche 3 :
- `python3 -I travail/plan-socle/regler_registre.py .` : règle à la main les noms, les tables et les deux cellules
  (B3, B5) ;
- `python3 -I outils/fusionner_propositions.py --ecrire` : une passe écrit les registres, sources comprises ; la
  suivante dit « 0 fichier(s) écrit(s) : registres déjà à jour » (`travail/plan-finitions/finitions-socle.md`, N7) ;
- `python3 -I outils/appliquer_decoupage.py` : porte du découpage à 0 ;
- `python3 -I travail/plan-socle/completer_registre.py .` : donne la clé exacte de `totaux_ventes_taux_jour` dans sa
  signature (B5) et le compte auxiliaire des lignes de `GenererLesEcritures` (A2), du même texte dans le registre et
  dans chaque `.noms.tsv` qui porte ces noms. La fusion à blanc qui suit dit les mêmes 36 actions, 0 défaut de forme
  et les mêmes 2 conflits qu'avant ;
- `python3 -I outils/assembler.py --commit-suppose 3ca2e9b3 commun/tables-de-la-base societe/charges
  etablissement/factures etablissement/tableau-de-bord` : fichiers assemblés dans `parties/`, commun compris.
  La porte dit 234 problèmes, dont 1 pour commun (C04), 70 pour charges, 97 pour factures et 66 pour le tableau de
  bord. Aucun C08 : plus aucun nom n'a deux signatures.
- Lancée après le découpage, la fusion à blanc dit 2 conflits. Ce sont deux index que le tableau de bord demande sur
  des tables de factures qui n'ont pas encore leur fiche. Tant qu'etablissement/factures n'a pas écrit ces deux fiches,
  la fusion refuse `--ecrire` (voir « etablissement/factures »).
- Le même enchaînement, joué d'abord sur une copie de la racine (`travail/plan-socle/racine-registre-2`), donne les
  mêmes registres, le même découpage et les mêmes fichiers des parties (seules les portes diffèrent, la copie n'étant
  pas assemblée).

## Choix du registre que la critique ne tranchait pas (décisions de Claude, à relire)

| Point | Choix | Raison |
|---|---|---|
| `RembourserLaDetaxe` et `remboursements_detaxe` | propriétaire etablissement/avoirs, lot L24 (avant : etablissement/paiements, sans lot) | `paiements-et-avoirs.md:66` est rangée à etablissement/avoirs dans `regles-par-partie.tsv` ; la détaxe est au § 15 du relevé, en L24 |
| `fins_exercice` | propriétaire societe/parametres-fiscaux, niveau Société (avant : etablissement/tableau-de-bord la proposait à etablissement/clotures-de-caisse) | critique B6 |
| `totaux_ventes_taux_jour` | signature du registre : clé exacte de la fiche de factures, `totaux_ventes_taux_jour_cle_unique NULLS NOT DISTINCT (etablissement_id, jour, territoire, taux_tva, nature, pays, type_oss, trimestre_corrige)` | critique B5 |
| `GenererLesEcritures` | lignes : compte, compte auxiliaire sur chaque ligne d'un compte de tiers, débit et crédit en centimes | `comptabilite.md` : `411` du client, un compte auxiliaire par client |
| `attestations_assurance_etablissements` | niveau Établissement (deux niveaux proposés) | une ligne par établissement couvert |
| `CompterFacture` | societe/fonctions-et-options, L21 | factures comptées : § 21 du relevé, en L21 ; la table naît avec son premier écrivain (L91) |
| `CompterPiece` | etablissement/factures-d-achat, L17 | premier écrivain de `totaux_pieces_jour` ; or cahier/5 range en L91 les tables du cabinet en L48 et L53 : à confirmer |
| `compte_dans_la_place`, `retirer_de_la_place` | societe/abonnement, L90 | `place-des-documents.md` n'a aucun lot au relevé : premier lot de la partie dans l'ordre de cahier/5 |
| `ReglerLesTypesHabituelsAction` | societe/identite, L34 | lot des charges, où le geste se montre |
| `AnonymiserLesFiches`, `FichesAAnonymiser` | etablissement/clients, L80 | anonymisation au relevé en L80 |
| `QuestionsDesPieces` | cabinet/ventes-et-achats, L49 (le tableau de bord disait L52) | `isolation-cabinets.md`, § 8, en L49 au relevé |
| `InscrireEvenement` | L20 | lot du journal des événements |
| `lien_actif_du_cabinet_pour_les_charges` | retiré du registre, fondu dans `verrouiller_lien_du_cabinet` (societe/cabinet-comptable, L48) | point « verrouiller_lien_du_cabinet » de la section 9 de commun/tables-de-la-base, critique B8 |
| `ecritures_de_la_societe`, `lignes_ecriture_de_la_societe` | demandées à societe/ecritures, niveau Société, par societe/charges et etablissement/factures | critique A2 : un seul livre-journal et un seul FEC par SIREN, dans les tables de la société ; `ecritures` et `lignes_ecriture` sont au niveau Cabinet, à cabinet/ecritures. Leurs noms définitifs se fixent à la fiche de societe/ecritures |
| `etats_preuve_facture` | proposée par etablissement/factures, son propriétaire, l'entrée reprise de la demande du tableau de bord | critique B3 |
| `factures_client_ouvertes_idx` | à etablissement/factures, écrit dans sa fiche `factures` | critique B3 |
| `attestations_assurance` | version de référence : celle d'etablissement/factures | elle seule a l'unicité de l'uuid, `analysee_le`, `ajoutee_par` et `ajoutee_par_nom` |

Les colonnes et la raison de chaque table qui passe de « proposée » à « demandée » sont gardées dans
`travail/plan-socle/demandes-de-tables.json`. La source de chaque ligne demandée de `tables-proposees.tsv` y renvoie.

## Incohérences du découpage relevées

Réglées par le socle (`travail/plan-socle/outils/corriger_decoupage_2.py`, porte du découpage à 0) :
- lots ajoutés à leur partie propriétaire : L21 à societe/fonctions-et-options (`CompterFacture`), L24 à
  etablissement/avoirs (`RembourserLaDetaxe`), L80 à etablissement/clients (`AnonymiserLesFiches`, `FichesAAnonymiser`),
  L34 à societe/identite (`ReglerLesTypesHabituelsAction`) ; commun/tables-de-la-base reste sans lot, ses noms portant
  le lot de socle qui les crée (L03, L04, L50 : CONSIGNES.md, « Ordre de lancement », point 2) ;
- `actions_traitees_de_la_societe` retirée du découpage (`tables_retirees`, avec sa raison) : une seule table
  `actions_traitees` ;
- commun/tables-de-la-base partagé en deux : `commun/tables-de-la-base` et `commun/securite-de-la-base`, que chaque
  partie suit (« À lire aussi »).

Restent, à revoir au découpage (elles n'empêchent rien) :
- `baremes_kilometriques` et `types_de_charge_piliqi`, de niveau « Site », à societe/charges ;
- `reprises_totaux_societe`, de niveau Société, à etablissement/tableau-de-bord (peut-être à societe/tableau-de-bord) ;
- `fins_exercice` et `changements_fin_exercice` (editeur/a-traiter, L26) disent toutes deux le changement légal de la
  date de fin d'exercice : la fiche de societe/parametres-fiscaux dit quelle table l'enregistre (critique B6).

## Pour les trois parties

- Conventions de la base : celles de `commun/tables-de-la-base` et `commun/securite-de-la-base`, citées, jamais
  réécrites (C24) ; les sections « Règles communes » se retirent.
- Noms des politiques : ceux du commun, `<t>_lecture`, `<t>_ajout`, `<t>_modification`, `<t>_suppression`, et
  `<t>_fn_<sujet>_<commande>` pour une fonction du rôle des migrations ; les portées « P-L » et « P-E » de charges, et
  les noms propres de factures, disparaissent.
- Colonnes d'auteur : seul le compte qui crée la ligne s'écrit `auteur_id`, ou `auteur_cabinet_id` avec `cabinet_id`
  et `lien_id` (`tables-de-la-base.donnees.md`, « Colonnes d'auteur ») ; un second auteur prend
  `<geste>_par_id`, `<geste>_par_cabinet_id` et `<geste>_par_lien_id`, avec son déclencheur `<t>_20_<geste>_par`.
- Gardes de l'auteur : tables d'un établissement, `garde_auteur_de_l_etablissement` (L04), qui relit le statut du
  compte sous verrou ; tables Société et établissement, la même sous `WHEN (NEW.etablissement_id IS NOT NULL)`, ou
  `garde_auteur_avec_expert_comptable` (L50) quand l'expert-comptable déclaré y écrit. Signatures recopiées du
  registre.
- Décisions annoncées W30 : la porte (C23) demande un point « Décision annoncée » pour chacun des trois effets dont
  la partie parle (`donnees/decisions-annoncees.tsv`) : « Paiement par lien » au forfait ; cabinet gratuit ; place des
  documents : ce que dépose le cabinet lié compte (décision de l'éditeur), de même pour l'expert-comptable déclaré, et
  ce qui ne compte jamais ne compte pas non plus quand l'un d'eux le dépose (décision de Claude, option recommandée).
- Trou des chemins (`paths` qui recoupent ou manquent), écrit trois fois (factures, point 11 ; tableau de bord,
  point 11 ; charges, trou 11) : un seul point, à `commun/organisation` quand il s'écrira ; chaque partie retire le sien.
- Citations : la porte refuse un fichier inconnu ou un fichier du cahier sans `cahier/2/` (C11), y compris dans les
  commentaires SQL, et un identifiant entre accents graves : la seule forme est fichier.md:N, tel quel
  (`CONSIGNES.md`, « Citations », décision de Claude). Factures en a 159, le tableau de bord 178 et charges 196 : le
  réalignement retire les accents graves autour de chaque identifiant d'une règle ou de `cahier/2`
  (`travail/plan-finitions/n3/essais-nouvel-outil.txt`).
- Écarts nouveaux de la porte depuis le socle corrigé : `travail/plan-socle/porte-essais-2.ecarts.txt` (factures 100,
  tableau de bord 67, charges 73 ; avant : 96, 65, 70) ; avec le C11 des accents graves : 101, 68 et 74.

## societe/charges

### Déjà changé par la tâche 3

- `charges.noms.tsv` :
  - en-tête remis à « # nom… » ;
  - signatures du registre recopiées pour `GardeDesFonctions`, `TvaDeLaPeriode`, `GenererLesEcritures`,
    `retirer_de_la_place`, `EnregistrerJeton`, `InscrireAuJournal`, `sans_casse_ni_accents` et `forme_compacte` ;
  - lots donnés : `retirer_de_la_place` L90, `ReglerLesTypesHabituelsAction` L34, `GenererLesEcritures` L37,
    `CreerUneImmobilisationAction` L104, `EnregistrerJeton` L08, `InscrireAuJournal` L05, `AvertirParLaCloche` L08, et
    L03 pour les deux fonctions communes ;
  - `completer_registre.py` : le compte auxiliaire entre dans les lignes de `GenererLesEcritures`.
- `charges.tables-proposees.json` : ne garde que les colonnes demandées et ses trois tables (`baremes_kilometriques`,
  `types_de_charge_piliqi`, `tva_collectee_des_cadeaux`). `factures_recues`, `ecritures_de_la_societe`,
  `prorata_deduction` et `immobilisations_de_la_societe` passent en demandes.

### Écarts de la porte (70)

- C07 (2) : « Noms partagés » de `charges.md`, ligne 68, nomme encore `lien_actif_du_cabinet_pour_les_charges`. Il
  faut le remplacer par `verrouiller_lien_du_cabinet` (pris à societe/cabinet-comptable). Il faut aussi ajouter à
  `charges.noms.tsv` `verrouiller_lien_du_cabinet` et `compte_dans_la_place`, avec la signature du registre.
- C16 (9) : les étapes numérotées et les tests de concurrence doivent appeler `GardeDesFonctions` et
  `verrouiller_lien_du_cabinet`, et ne plus nommer `lien_actif_du_cabinet_pour_les_charges`. Il faut aussi des étapes
  qui appellent `GenererLesEcritures`, `CreerUneImmobilisationAction` et `EnvoyerDesFichiersEnControleAction`.
- C15 (10) et C17 (1), dans « Tables écrites » de `charges.donnees-4.md` :
  - chaque table porte son action appelée : `InscrireAuJournal` pour `journal_audit`, `EnregistrerJeton` pour
    `actions_traitees` (et non plus `actions_traitees_de_la_societe`, retirée du découpage), `compte_dans_la_place` pour `place_documents`,
    `AvertirParLaCloche` pour `notifications` ;
  - « Écritures générées de la société » devient `ecritures_de_la_societe` et `lignes_ecriture_de_la_societe`, par
    `GenererLesEcritures` ;
  - `immobilisations` (niveau Cabinet) devient `immobilisations_de_la_societe`, demandée à societe/immobilisations ;
  - `pieces_jointes_fournisseurs` s'écrit par une action de societe/fournisseurs ;
  - `societes` (types de charge habituels) s'écrit par `ReglerLesTypesHabituelsAction` de societe/identite ;
  - « TVA collectée des cadeaux d'une charge déjà validée » est désormais `tva_collectee_des_cadeaux`, table de
    cette partie : elle sort des tables d'autres parties et prend sa fiche (C06) ;
  - `factures_recues` n'a aucune action au registre : la partie en demande une à societe/facture-electronique
    (« Importer en charge » marque la facture reçue importée), ou retire la ligne si elle n'y écrit rien.
- C18 (12) : section 8, ajouter « Lot de la partie : L34 » et « ### Noms pris et leur lot », une ligne par nom pris,
  avec le lot du registre. Pour les noms d'un lot plus tardif que L34, écrire « arrive avec Lxx ; d'ici là … » :
  `TvaDeLaPeriode` (L35), `GenererLesEcritures` (L37), `verrouiller_lien_du_cabinet` (L48) et
  `CreerUneImmobilisationAction` (L104).
- C06 (3) (né du registre) : fiches « ### baremes_kilometriques », « ### types_de_charge_piliqi » et
  « ### tva_collectee_des_cadeaux » à écrire. Ces tables sont désormais au découpage, à cette partie.
- C20 (2) : prendre `SourceDeLAFaire` et `CompteursDesListes` (etablissement/tableau-de-bord) dans « Noms partagés ».
- Écarts de forme, hors du registre, qui suivent les consignes D :
  - C04 : taille de 36 163 caractères ;
  - C10 : commit des règles ;
  - C11 : 79 citations de forme refusée ;
  - C14 : titre et colonnes de « Tables écrites » ;
  - C19 : colonnes de rôles hors de la liste fermée ;
  - C21 : 21 points de la section 9 sans règle, sans « Recommandation : » ni option (a) ;
  - C24 : « Règles communes » réécrites ;
  - C26 : 16 colonnes lues sans accents graves ;
  - C27 : tests du serveur dans une annexe d'écrans ;
  - C28 : 49 index sans leur ligne EXPLAIN.

### Ce que la porte ne voit pas

- La page « Charges » lit encore de `TvaDeLaPeriode` la seule TVA collectée et déductible des achats
  (`charges.donnees-3.md:52`, `charges.donnees-4.md:142`). Elle calcule elle-même la TVA des charges et la TVA à payer.
  La signature du registre donne aussi la TVA déductible des charges validées et, à part, celle des charges à valider,
  les régularisations, la TVA à payer réelle et estimée, la CA3, l'écart et le report. La page lit tout cela de
  `TvaDeLaPeriode` et n'additionne rien elle-même.
- `EnregistrerJeton` s'appelle avec la signature de commun : `$verrou` et `$operation` en fermetures, et une seule
  table `actions_traitees`. Les points D1 et D3 de `charges.donnees-3.md` (lignes 149 et 151) et `charges.md`,
  ligne 119 (trou 5), sont à récrire : les tables sont désormais demandées.
- Les gestes du cabinet passent par `verrouiller_lien_du_cabinet(p_lien, p_compte, p_case, p_etablissement,
  p_geste)`, geste « lire », « saisir » ou « valider ». Il n'y a plus de fonction propre aux charges.

### Ce que la vérification 1 du socle ajoute

- Auteur (critique A4) : la ligne d'une charge, d'une pièce ou d'un fichier déposé ne garde que son créateur en
  `auteur_id`, ou `auteur_cabinet_id` avec `cabinet_id` et `lien_id` : `deposee_par_id`, `deposee_par_cabinet_id`,
  `deposee_cabinet_id` et `deposee_lien_id` (`charges.donnees.md:97`) deviennent ces colonnes ; les autres gestes
  (saisie, validation, refus) gardent la forme `<geste>_par_id`, `<geste>_par_cabinet_id`, `<geste>_par_lien_id` ;
  `remplacee_par_id`, qui vise un fichier, ne se renomme pas.
- Garde : `charges` (Société et établissement, écrite par l'expert-comptable déclaré : comptes-et-equipe.md:58) prend
  la garde de L04 sous `WHEN (NEW.etablissement_id IS NOT NULL)` jusqu'à L50, puis `garde_auteur_avec_expert_comptable`,
  avec `lien_id` en second argument ; les tests de concurrence C7 (suspension du compte) et C9 (fin de la déclaration)
  de l'essai du socle ont leur pareil dans la partie.
- Politiques : noms du commun au lieu des portées « P-L » et « P-E » (`charges.donnees-2.md:3`, `:45`, `:78`).
- `actions_traitees_de_la_societe` : retirée du découpage ; `charges.donnees-4.md` la nomme encore (C15) : la ligne
  devient `actions_traitees`, par `EnregistrerJeton`.
- W30 (critique B10) : point « Décision annoncée » pour la place des documents (ce que dépose le cabinet lié compte
  dans la place de la société cliente, sans jamais s'y refuser, décision de l'éditeur ; de même pour l'expert-comptable
  déclaré, et ce qui ne compte jamais ne compte pas non plus quand l'un d'eux le dépose, décision de Claude, option
  recommandée) et pour le cabinet gratuit ; la porte les demande (C23).
- Restes de la critique : la limite de l'avoir fournisseur (bloquant B1 du bilan de charges, critique C) ; l'écriture
  de l'expert-comptable sans déclaration (N1 du bilan : la garde de L50 la refuse, « expert-comptable hors de sa
  déclaration ») ; la citation faible `isolation-cabinets.md:33` (B11), à remplacer par la ligne qui permet la
  lecture. Page ajoutée par le lot W26 : voir « societe/charges : page ajoutée par le lot W26 », à la fin du fichier.

## etablissement/factures

### Déjà changé par la tâche 3

- `factures.noms.tsv` :
  - `GenererEcriture` devient `GenererLesEcritures` (societe/ecritures, L37, signature du registre) ;
  - `RembourserLaDetaxe` passe à etablissement/avoirs, L24 ;
  - signatures du registre recopiées pour `GardeDesFonctions`, `TableDeTotaux`, `TvaDeLaPeriode`, `EnregistrerJeton`,
    `InscrireAuJournal` et les fonctions de commun (`garde_ajout_seul`, `garde_auteur_de_l_etablissement`,
    `jour_de_l_etablissement`, `sans_casse_ni_accents`, `fuseau_du_territoire`) ;
  - lots donnés : `EmettreAvoirAction` et `ImputerAvoirSurSesFacturesAction` L23, `InscrireEvenement` L20,
    `SortirDuStock` L17, `EnregistrerJeton` L08, `InscrireAuJournal` L05 ;
  - `completer_registre.py` : la signature fixée de `totaux_ventes_taux_jour` dit sa clé exacte (B5), celle de la
    fiche de la partie ; le compte auxiliaire entre dans les lignes de `GenererLesEcritures`.
- `factures.tables-proposees.json` :
  - ne garde que ses colonnes demandées et ses tables ;
  - `etats_preuve_facture` y entre, proposée par la partie (B3) ;
  - `remboursements_detaxe`, `chantiers`, `hebergements`, `sejours`, `attestations_assurance` et
    `attestations_assurance_etablissements` passent en demandes.
- `factures.donnees.md`, fiche `factures` : l'index `factures_client_ouvertes_idx (etablissement_id, client_id) WHERE
  restant_du > 0 OR statut = 'brouillon'` est ajouté, à la demande du tableau de bord (B3). L'annexe passe ainsi à
  35 341 caractères au compte de la porte (C04, au-dessus de la cible de 34 500).
- Le registre fixe `factures_chercher_par_nom` (L21) avec la signature de la partie.

### Écarts de la porte (97)

- C07 (5) :
  - « Noms partagés » de `factures.md` : ligne 101, `GenererEcriture` (cabinet/ecritures) devient `GenererLesEcritures`
    (societe/ecritures) ; ligne 86, `RembourserLaDetaxe` est pris à etablissement/avoirs (né du registre) ;
  - à ajouter à `factures.noms.tsv`, avec la signature du registre : `CompterFacture`, `CompterPiece`,
    `RegistreAEncaisser`, `RegistreDesTotaux`, `compte_dans_la_place` et `verrouiller_lien_du_cabinet`.
- C15 (2) et C16 (16), dans « Tables écrites » (`factures.donnees-3.md`) et les étapes :
  - `remboursements_detaxe` est à etablissement/avoirs (né du registre) ;
  - chaque action d'une table d'une autre partie doit être appelée par une étape numérotée : `InscrireEvenement`,
    `EnregistrerPaiementAction`, `EncaisserEnPlusieursModesAction`, `ContrePasserPaiementAction`, `EmettreAvoirAction`,
    `ImputerAvoirSurSesFacturesAction`, `RembourserLaDetaxe`, `EnvoyerDocumentAction`, `Relancer`, `CreerLien`,
    `RetirerLien`, `Redeposer`, `RelancerLaTransmissionAction` ;
  - `GardeDesFonctions` doit avoir une étape et un test de concurrence, `verrouiller_lien_du_cabinet` une étape.
- C17 (2) : `ecritures` et `lignes_ecriture` (niveau Cabinet) deviennent `ecritures_de_la_societe` et
  `lignes_ecriture_de_la_societe`, par `GenererLesEcritures` (`factures.donnees-3.md:99`).
- C18 (18) : section 8, ajouter « Lot de la partie : L21 » et « ### Noms pris et leur lot ». Les 17 noms d'un lot plus
  tardif que L21 portent « arrive avec Lxx ; d'ici là … » (L22, L23, L24, L27, L35, L37, L39, L48, L82).
- C06 (7) (né du registre) : fiches à écrire pour `etats_preuve_facture`, `modeles_repetes`, `lignes_modele_repete`,
  `preparations_modele_repete`, `pieces_preuve_operation`, `pieces_bordereau_detaxe` et `regularisations_detaxe`.
- C25 (2) (né du registre) : `etats_preuve_facture_a_suivre_idx` et `preparations_modele_repete_a_revoir_idx`
  entrent dans ces fiches.
  Ce sont aussi les deux conflits de la fusion lancée après le découpage.
- C20 (2) : prendre `SourceDeLAFaire` et `CompteursDesListes` dans « Noms partagés ».
- Écarts de forme, hors du registre, qui suivent les consignes D :
  - C04 : principal de 36 299 caractères, annexes `donnees` et `donnees-2` au-dessus de la cible ;
  - C09 : sous-titres de la section 4 ;
  - C10 : commit des règles ;
  - C11 : citations ;
  - C12 : `isolation-et-lectures.md:20` vide ;
  - C13 : 8 règles changées depuis 3ca2e9b3 ;
  - C14 : colonnes de « Tables écrites » ;
  - C21 (3) : section 9, les 24 points sans règle citée fichier.md:N, les 24 sans « Recommandation : », 21 sans
    « Option (a), appliquée en attendant » (tous sauf 12, 14 et 22) ;
  - C22 : « Je vends moi-même ici » et « Je facture moi-même ici », retirés des règles ;
  - C23 : décision W30 ;
  - C24 : règles communes réécrites, `timestamptz` sans précision ;
  - C26 : 21 colonnes lues sans accents graves ;
  - C28 : 46 index sans EXPLAIN.

### Ce que la porte ne voit pas

- L'étape 8 de l'émission (`factures.md:39`) appelle `GenererLesEcritures`, avec la signature du registre (document
  par établissement, sorte et uuid ; journal ; date au calendrier de l'établissement ; lignes en centimes). Elle
  n'écrit jamais `ecritures` ni `lignes_ecriture`.
- `jour_de_l_etablissement` prend désormais `(p_etablissement, p_instant)` ; `factures.donnees.md:18` l'écrit encore
  avec le seul établissement.
- `garde_auteur_de_l_etablissement` reçoit sa colonne en argument du déclencheur, sans paramètre SQL. Elle accepte le
  propriétaire d'office : la condition « Je vends moi-même ici » de `factures_garde_emission` tombe (C22).
- `CompterPiece` : le point 20 de la section 9 se ferme. La signature du registre est celle de
  `totaux_pieces_jour` (pièce du jour, fichier ou non), jamais la place des documents.
- Les points de la section 9 qui disent une table « proposée » par cette partie pour une autre (point 5,
  `remboursements_detaxe`) ou par une autre pour celle-ci (point 2, `etats_preuve_facture`) se récrivent :
  - la première est demandée à etablissement/avoirs ;
  - la seconde est proposée ici et attend sa fiche.
- `RembourserLaDetaxe` est d'etablissement/avoirs : le geste X4 (`factures.ecrans.md:85`) et la ligne
  `factures.donnees-3.md:152` nomment cette partie.
- `EnregistrerJeton` s'appelle avec la signature de commun (une seule table `actions_traitees`).

### Ce que la vérification 1 du socle ajoute

- Vente du propriétaire (critique A5, A6, W29 ; comptes-et-equipe.md:103) : prendre
  `verrouiller_proprietaire_de_la_societe` (commun/tables-de-la-base, L04, signature du registre) dans « Noms partagés »
  et `factures.noms.tsv` ; une étape 0 de l'émission d'une facture, et de l'encaissement s'il est à cette partie,
  avant le jeton (ou la raison écrite pour laquelle le jeton passe avant), quand le compte est celui du propriétaire ;
  le test de concurrence « émission contre transmission de la propriété » (l'ouverture de caisse est à une autre
  partie).
- `garde_auteur_de_l_etablissement` : recopier la signature du registre dans `factures.noms.tsv` (relecture du statut
  du compte sous verrou, ligne sans établissement refusée) ; c'est un des trois conflits de la fusion, et C08 de sa
  porte. Le test de la garde suit l'essai T20 (compte suspendu ou retiré refusé).
- Fiches d'`etats_preuve_facture` et de `preparations_modele_repete`, avec les index que le tableau de bord demande :
  elles règlent les deux autres conflits de la fusion.
- Politiques : noms du commun ; une seconde colonne d'auteur prend la forme `<geste>_par_id`.
- Citation `etablissements.md:42` (`factures.donnees.md:110`) : fichier inconnu (C11), à citer par son chemin
  `cahier/2/etablissements.md:42`.
- W30 : points « Décision annoncée » pour la place des documents et le cabinet gratuit, en plus de « Paiement par
  lien » (C23).
- Restes de la critique : le point 19 de la section 9 sans recommandation ; `production-comptable-du-cabinet.md:29` ;
  deux preuves d'index (critique C).

## etablissement/tableau-de-bord

### Déjà changé par la tâche 3

- `tableau-de-bord.noms.tsv` :
  - `EtatDesTotaux` prend la forme « (portee, table) : … » ;
  - signatures du registre recopiées pour `TvaDeLaPeriode`, `PreferencesDuTableauDeBord`, `StockASurveiller`,
    `CaissesOuvertes` (le propriétaire compris, qui vend d'office), `LignesDesAchatsValides` et `GardeDesFonctions` ;
  - `AnonymiserLesFiches` et `FichesAAnonymiser` prennent L80 et leur signature ;
  - `QuestionsDesPieces` prend L49 ;
  - `completer_registre.py` : la signature de `totaux_ventes_taux_jour` dit sa clé exacte (B5), mot pour mot celle
    du registre.
- Le registre fixe `TableDeTotaux` et `RegistreDesTotaux` (L91), avec la signature de cette partie.
- `tableau-de-bord.tables-proposees.json` :
  - ne garde que ses colonnes demandées et ses deux tables (`reprises_totaux`, `reprises_totaux_societe`) ;
  - la clé de `reprises_totaux_societe` vise `dossiers_cabinet` ;
  - `etats_preuve_facture`, `preparations_modele_repete`, `fins_exercice`, `attestations_assurance`,
    `attestations_assurance_etablissements`, `periodes_taxe_sejour`, `reversements_taxe_sejour`, `contrats_location`,
    `depots_garantie`, `contrats_depot` et `oppositions_retenue` passent en demandes.
- `tableau-de-bord.donnees.md`, ligne 59 : la clé de `totaux_ventes_taux_jour` est celle de la fiche de factures,
  `(etablissement_id, jour, territoire, taux_tva, nature, pays, type_oss, trimestre_corrige)`,
  `totaux_ventes_taux_jour_cle_unique`, NULLS NOT DISTINCT (B5).

### Écarts de la porte (66)

- C18 (21) : section 8, ajouter « Lot de la partie : L29 » et « ### Noms pris et leur lot », une ligne par nom pris
  (lots du registre). Écrire « arrive avec Lxx ; d'ici là … » pour :
  - `TvaDeLaPeriode` (L35) ;
  - `QuestionsDesPieces` (L49 ; `tableau-de-bord.md:141` dit encore L52) ;
  - `AnonymiserLesFiches` et `FichesAAnonymiser` (L80).
- C06 (2) (né du registre) : fiches « ### reprises_totaux » et « ### reprises_totaux_societe » à écrire. Ces tables
  sont désormais au découpage, à cette partie.
- C15 (2) : `preferences_tableau_de_bord` s'écrit par `PreferencesDuTableauDeBord` (societe/tableau-de-bord). La ligne
  `clients` nomme `AnonymiserLesFiches` (etablissement/clients).
- C16 (2) : `GardeDesFonctions` doit avoir une étape numérotée et un test de concurrence.
- Écarts de forme, hors du registre, qui suivent les consignes D :
  - C04 : 35 823 caractères ;
  - C10 : commit des règles ;
  - C11 : citations ;
  - C13 : 4 règles changées ;
  - C14 : titre et colonnes de « Tables écrites » ;
  - C19 : rôles P+, P−, AT, AS et C hors de la liste fermée ;
  - C21 : section 9 ;
  - C22 : « Je vends moi-même ici » et « Je facture moi-même ici » ;
  - C23 : décision W30 ;
  - C26 : 22 colonnes lues sans accents graves.

### Ce que la porte ne voit pas

- Le graphique « par taux » lit `totaux_ventes_taux_jour`, dont la clé exacte donne plusieurs lignes par taux (pays,
  type OSS, trimestre corrigé). Il groupe par `taux_tva` (et territoire), jamais une ligne pour un taux.
- `CaissesOuvertes` et l'entrée de l'« À faire » des caisses comptent le propriétaire, qui vend d'office. Les rôles
  « P+ » et « P− » disparaissent (C19, C22).
- `TvaDeLaPeriode` rend désormais, pour une portée, la TVA à payer réelle et estimée, la CA3, l'écart et le report.
  Ces trois derniers ne viennent que quand la portée compte tous les établissements de la société situés dans un
  territoire de la TVA. Le point 6 de la section 9 et `tableau-de-bord.donnees.md:66` et `:101` se récrivent sur cette
  signature, sans filtre propre à la partie.
- Les tables demandées (`fins_exercice` à societe/parametres-fiscaux, `etats_preuve_facture` et
  `preparations_modele_repete` à etablissement/factures, les autres à leur partie) ne se décrivent plus ici. Seuls les
  index demandés restent dans `tableau-de-bord.donnees-2.md`.
- `TableDeTotaux`, `RegistreDesTotaux` et `EtatDesTotaux` sont fixés au registre : toute autre partie les prend tels
  quels. Un changement passe par une « Demande de changement » (C08).

### Ce que la vérification 1 du socle ajoute

- « 81 lectures, dont 80 avec leur plan » (critique B7) : 79 sur 81 ont leur plan ; deux lectures sont sans plan, B21,
  qui ne montre que ses lignes, et F07, « non essayé » (`travail/tableau-de-bord-verif-2/verification.md:102`) ;
  chacune prend sa ligne EXPLAIN, ou le compte se corrige. L'essai de `tour2/` : 81 blocs, aucun `Seq Scan`, B21 et
  F07 sans plan ; G05 et G05c y lisent `totaux_produits_jour_cle_unique`, et `tableau-de-bord.donnees-2.md:63` leur
  donne `totaux_produits_jour_produit_idx` : le réalignement recopie les lignes EXPLAIN de cet essai.
- Relectures W29 et W30 restées dans `tableau-de-bord.corrections-3.md:53` (critique B9) : elles passent dans la partie
  (W29 : le propriétaire vend d'office ; W30 : points « Décision annoncée » pour « Paiement par lien », la place des
  documents et le cabinet gratuit, que la porte demande désormais, C23).
- `isolation-espace-de-la-societe.md:60` à remplacer par `isolation-et-lectures.md:38` (critique B11).
- Point 13 (`fins_exercice`) : à récrire en demande à societe/parametres-fiscaux (critique B6).
- Les trois points non bloquants de son bilan (critique C) :
  - (a) `travail/tableau-de-bord-verif-2/verification.md:96` : B02 et B07 lisent `totaux_ventes_jour_vendeur_idx`, G02
    `totaux_ventes_taux_jour_nature_idx`, deux index de la fiche `factures` ; `tableau-de-bord.donnees-2.md:63` les range
    sous « unicités des tables de totaux » et `tableau-de-bord.donnees.md:58` et `:59` ne donnent que la clé unique : ces
    trois lectures se rangent sous les index de la fiche `factures`, nommés ;
  - (b) `travail/tableau-de-bord-verif-2/verification.md:102` : les deux lectures sans plan, B21 et F07 (ci-dessus) ;
  - (c) `travail/tableau-de-bord-verif-2/verification.md:129` : la clé de `reprises_totaux_societe` vise
    `dossiers_cabinet (societe_id, id)` dans `tableau-de-bord.tables-proposees.json` et dans l'essai
    (`tour2/faire_essai.py`, `tour2/essai.sql` : squelette `dossiers_cabinet`, unicité
    `dossiers_cabinet_societe_id_id_unique`) ; ni le commun ni `donnees/` ne nomment une table `dossiers` ; rien à
    reprendre au réalignement.

## societe/charges : page ajoutée par le lot W26

- Une page de plus : `en-cours/images-module-17/N17.12-charge-validee-collaboratrice.html` (« Charges · charge
  validée »), rangée dans societe/charges par la clé « ecrans_hors_releve » de `decoupage/autres.json` (code N17.12,
  avec les autres pages N17.12 des charges). C'est la page « Charges » de l'onglet « Charges » du dossier 0633, vue
  par la collaboratrice comptable après « Valider » sur la charge Fret Express (charges-et-tva.md:20). La ligne
  « Validée par le cabinet » n'y porte plus que « Corriger » (charges-et-tva.md:46), et les totaux de l'année, la case
  de novembre, la TVA du mois et celle du trimestre comptent la charge parmi les validées.
- `donnees/parties/societe/charges.ecrans.json` est refait (`travail/plan-finitions/corrections-1.md`, point 5) : la
  page y est, avec ses gestes. Au réalignement, porter la page dans la section 3 (écran N17.12, état « charge validée »
  vu par le collaborateur comptable) et ses tests en navigateur.
- Ses gestes viennent de `donnees/boutons-hors-releve.tsv` (`outils/boutons_hors_releve.py`), car
  `historique/parties/boutons-par-ecran.tsv` est antérieur à W26 : « Corriger » sur la ligne validée ; « Valider »,
  « Modifier », « Renvoyer au client » et « Supprimer » sur la charge encore à valider ; « Voir la pièce » ;
  « Télécharger », « Ajouter une charge », « Types de charge », « Ajouter un type » et les mois (Janv. à Déc.).
- Rangement et raisons : `travail/plan-finitions/pages-w26.md`.

## societe/charges : hors de la partie

- `outils/assembler.py` et `CONSIGNES.md:41` : admettre `<partie>.donnees-<n>.md`, c'est-à-dire la recopie, le contrôle de taille et de nom, et l'exclusion de la recherche des parties (patch F01). Ignorer aussi `*.corrections.md` quand l'outil est lancé sans argument.
- `donnees/parties.json` et `donnees/tables-ordre.txt` : tables `vehicules_personnels`, `kilometres_hors_piliqi`, `trajets` pour `societe/charges` (lot L100), avec leurs `paths` et leurs rangs (après `societes`, `users`, `charges`). La clé de `fichiers_en_controle_societe` vers les véhicules s'ajoute en L100.
- `societe/cabinet-comptable` :
  - `verrouiller_lien_du_cabinet` et `lien_actif_du_cabinet_pour_les_charges` ;
  - leurs politiques sur `liens_cabinet`, `etablissements_cabinet`, `autorisations_cabinet`, `dossiers_cabinet`, `equipes_dossier` et `comptes_expert_comptable` ;
  - le verrou en écriture de la ligne du lien à chaque fin, retrait ou changement de rôle (D3).
- `societe/abonnement` : les fonctions de la place et leurs noms (D16).
- `societe/identite` : l'action « types habituels » et la contrainte des codes de `societes.types_de_charge_habituels` (D15).
- Partie des référentiels du site, à fixer au découpage : la table du barème kilométrique (D14).
- `donnees/parties.json`, `paths` de `societe/charges` : `app/Domain/Charges/**/Trajet*` et `app/Domain/Charges/**/KilometresHorsPiliqi*`, avec les trois migrations nouvelles.
- Éditeur : la note de frais et le trajet de « Toute la société » (D17).
- Éditeur : la ligne de `isolation-cabinets.md` qui nomme les écritures du cabinet et de l'expert-comptable déclaré dans les charges (D13).
