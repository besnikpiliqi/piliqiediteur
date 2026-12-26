import sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
def rep(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:90])
    t = t.replace(a, b)
# N1 : factures, C21
rep("  - C14 : colonnes de « Tables écrites » ;\n  - C22 : « Je vends moi-même ici »",
    "  - C14 : colonnes de « Tables écrites » ;\n"
    "  - C21 (3) : section 9, les 24 points sans règle citée fichier.md:N, les 24 sans « Recommandation : », 21 sans\n"
    "    « Option (a), appliquée en attendant » (tous sauf 12, 14 et 22) ;\n"
    "  - C22 : « Je vends moi-même ici »")
# N2 : tableau de bord, l. 371 et l. 378
rep("- « 81 lectures, dont 80 avec leur plan » (critique B7) : la lecture sans plan prend sa ligne EXPLAIN, ou le compte se\n  corrige.\n",
    "- « 81 lectures, dont 80 avec leur plan » (critique B7) : 79 sur 81 ont leur plan ; deux lectures sont sans plan, B21,\n"
    "  qui ne montre que ses lignes, et F07, « non essayé » (`travail/tableau-de-bord-verif-2/verification.md:102`) ;\n"
    "  chacune prend sa ligne EXPLAIN, ou le compte se corrige. L'essai de `tour2/` : 81 blocs, aucun `Seq Scan`, B21 et\n"
    "  F07 sans plan ; G05 et G05c y lisent `totaux_produits_jour_cle_unique`, et `tableau-de-bord.donnees-2.md:63` leur\n"
    "  donne `totaux_produits_jour_produit_idx` : le réalignement recopie les lignes EXPLAIN de cet essai.\n")
rep("- Les trois points non bloquants de son bilan (critique C).\n",
    "- Les trois points non bloquants de son bilan (critique C) :\n"
    "  - (a) `travail/tableau-de-bord-verif-2/verification.md:96` : B02 et B07 lisent `totaux_ventes_jour_vendeur_idx`, G02\n"
    "    `totaux_ventes_taux_jour_nature_idx`, deux index de la fiche `factures` ; `tableau-de-bord.donnees-2.md:63` les range\n"
    "    sous « unicités des tables de totaux » et `tableau-de-bord.donnees.md:58` et `:59` ne donnent que la clé unique : ces\n"
    "    trois lectures se rangent sous les index de la fiche `factures`, nommés ;\n"
    "  - (b) `travail/tableau-de-bord-verif-2/verification.md:102` : les deux lectures sans plan, B21 et F07 (ci-dessus) ;\n"
    "  - (c) `travail/tableau-de-bord-verif-2/verification.md:129` : la clé de `reprises_totaux_societe` vise\n"
    "    `dossiers_cabinet (societe_id, id)` dans `tableau-de-bord.tables-proposees.json` et dans l'essai\n"
    "    (`tour2/faire_essai.py`, `tour2/essai.sql` : squelette `dossiers_cabinet`, unicité\n"
    "    `dossiers_cabinet_societe_id_id_unique`) ; ni le commun ni `donnees/` ne nomment une table `dossiers` ; rien à\n"
    "    reprendre au réalignement.\n")
# N5 : effet W30 « place des documents »
rep("place des documents (ce que déposent le cabinet lié\n  et l'expert-comptable déclaré), cabinet gratuit (`donnees/decisions-annoncees.tsv`).",
    "place des documents (ce que dépose le cabinet lié,\n"
    "  décision de l'éditeur ; ce que dépose l'expert-comptable déclaré, décision de Claude, option recommandée), cabinet\n"
    "  gratuit (`donnees/decisions-annoncees.tsv`).")
rep("- W30 (critique B10) : point « Décision annoncée » pour la place des documents (ce que déposent le cabinet lié et\n"
    "  l'expert-comptable déclaré compte dans la place de la société cliente, sans jamais s'y refuser) et pour le cabinet\n",
    "- W30 (critique B10) : point « Décision annoncée » pour la place des documents (ce que dépose le cabinet lié compte\n"
    "  dans la place de la société cliente, sans jamais s'y refuser, décision de l'éditeur ; de même pour l'expert-comptable\n"
    "  déclaré, décision de Claude, option recommandée) et pour le cabinet\n")
# N7 : fusion en une passe
rep("- `python3 -I outils/fusionner_propositions.py --ecrire`, trois fois : la deuxième passe ajoute encore des sources à\n"
    "  `noms-partages.tsv`, la troisième dit « 0 fichier(s) écrit(s) : registres déjà à jour » ;",
    "- `python3 -I outils/fusionner_propositions.py --ecrire` : une passe écrit les registres, sources comprises ; la\n"
    "  suivante dit « 0 fichier(s) écrit(s) : registres déjà à jour » (`travail/plan-finitions/finitions-socle.md`, N7) ;")
open(p, 'w', encoding='utf-8').write(t)
print('ok')
