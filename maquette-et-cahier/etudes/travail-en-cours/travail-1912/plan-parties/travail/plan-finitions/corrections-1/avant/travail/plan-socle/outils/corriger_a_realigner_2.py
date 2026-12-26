"""Complète travail/plan-socle/a-realigner.md après la vérification 1 (défaut B3) : état réel de la fusion en tête,
incohérences du découpage réglées, et pour chaque partie d'essai ce que la critique et le socle corrigé lui demandent
encore. Copie d'avant dans retires/plan-socle/ (copier_avant.py). Usage : python3 -I corriger_a_realigner_2.py"""
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
F = f'{P}/travail/plan-socle/a-realigner.md'
t = open(F, encoding='utf-8').read()


def rep(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)


rep("""`donnees/colonnes-demandees.tsv` (11 colonnes). La fusion écrite est passée à 0 conflit et 0 défaut de forme. Le
découpage, réappliqué, passe sa porte à 0 problème (330 tables, dont 12 posées par la fusion).""",
    """`donnees/colonnes-demandees.tsv` (11 colonnes). Une première fusion écrite est passée à 0 conflit et 0 défaut de
forme ; le découpage, réappliqué, passe sa porte à 0 problème.

**État réel de la fusion, après la vérification 1 du socle** (`travail/plan-socle/fusion-a-blanc-2.txt`) : la fusion à
blanc dit **3 conflits**, et `--ecrire` n'écrit donc rien. Le registre a été corrigé à la main pour le socle
(`travail/plan-socle/outils/corriger_registre_2.py`, copie d'avant dans `retires/plan-socle/donnees/`) :
- `garde_auteur_de_l_etablissement` : etablissement/factures garde l'ancienne signature, sans la relecture du statut du
  compte ni le refus d'une ligne sans établissement ; conflit jusqu'à ce que factures recopie celle du registre ;
- `etats_preuve_facture_a_suivre_idx` et `preparations_modele_repete_a_revoir_idx` : index que le tableau de bord
  demande sur deux tables de factures qui n'ont pas encore leur fiche ; conflits jusqu'à ce que factures les écrive.
Les trois se règlent par le réalignement de factures, la fusion à blanc puis avec `--ecrire` venant juste après lui,
avant toute autre partie (CONSIGNES.md, « Ordre de lancement », point 3).""")

a = t[t.index('## Incohérences du découpage relevées'):t.index('## societe/charges')]
rep(a, """## Incohérences du découpage relevées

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
- Décisions annoncées W30 : la porte (C23) demande désormais un point « Décision annoncée » pour chacun des trois
  effets dont la partie parle : « Paiement par lien » au forfait, place des documents (ce que déposent le cabinet lié
  et l'expert-comptable déclaré), cabinet gratuit (`donnees/decisions-annoncees.tsv`).
- Trou des chemins (`paths` qui recoupent ou manquent), écrit trois fois (factures, point 11 ; tableau de bord,
  point 11 ; charges, trou 11) : un seul point, à `commun/organisation` quand il s'écrira ; chaque partie retire le sien.
- Citations : la porte refuse désormais un fichier inconnu ou un fichier du cahier sans `cahier/2/` (C11), y compris
  dans les commentaires SQL.
- Écarts nouveaux de la porte depuis le socle corrigé : `travail/plan-socle/porte-essais-2.ecarts.txt` (factures 100,
  tableau de bord 67, charges 73 ; avant : 96, 65, 70).

""")

rep("""- Les gestes du cabinet passent par `verrouiller_lien_du_cabinet(p_lien, p_compte, p_case, p_etablissement,
  p_geste)`, geste « lire », « saisir » ou « valider ». Il n'y a plus de fonction propre aux charges.
""", """- Les gestes du cabinet passent par `verrouiller_lien_du_cabinet(p_lien, p_compte, p_case, p_etablissement,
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
- W30 (critique B10) : point « Décision annoncée » pour la place des documents (ce que déposent le cabinet lié et
  l'expert-comptable déclaré compte dans la place de la société cliente, sans jamais s'y refuser) et pour le cabinet
  gratuit ; la porte les demande (C23).
- Restes de la critique : la limite de l'avoir fournisseur (bloquant B1 du bilan de charges, critique C) ; l'écriture
  de l'expert-comptable sans déclaration (N1 du bilan : la garde de L50 la refuse, « expert-comptable hors de sa
  déclaration ») ; la citation faible `isolation-cabinets.md:33` (B11), à remplacer par la ligne qui permet la
  lecture.
""")

rep("""- `EnregistrerJeton` s'appelle avec la signature de commun (une seule table `actions_traitees`).

## etablissement/tableau-de-bord""", """- `EnregistrerJeton` s'appelle avec la signature de commun (une seule table `actions_traitees`).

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

## etablissement/tableau-de-bord""")

rep("""- `TableDeTotaux`, `RegistreDesTotaux` et `EtatDesTotaux` sont fixés au registre : toute autre partie les prend tels
  quels. Un changement passe par une « Demande de changement » (C08).""",
    """- `TableDeTotaux`, `RegistreDesTotaux` et `EtatDesTotaux` sont fixés au registre : toute autre partie les prend tels
  quels. Un changement passe par une « Demande de changement » (C08).

### Ce que la vérification 1 du socle ajoute

- « 81 lectures, dont 80 avec leur plan » (critique B7) : la lecture sans plan prend sa ligne EXPLAIN, ou le compte se
  corrige.
- Relectures W29 et W30 restées dans `tableau-de-bord.corrections-3.md:53` (critique B9) : elles passent dans la partie
  (W29 : le propriétaire vend d'office ; W30 : points « Décision annoncée » pour « Paiement par lien », la place des
  documents et le cabinet gratuit, que la porte demande désormais, C23).
- `isolation-espace-de-la-societe.md:60` à remplacer par `isolation-et-lectures.md:38` (critique B11).
- Point 13 (`fins_exercice`) : à récrire en demande à societe/parametres-fiscaux (critique B6).
- Les trois points non bloquants de son bilan (critique C).""")

open(F, 'w', encoding='utf-8').write(t)
print(len(t))
