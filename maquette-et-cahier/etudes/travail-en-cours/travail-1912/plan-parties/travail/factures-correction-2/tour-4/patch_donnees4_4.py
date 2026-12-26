import sys
F = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/factures.donnees-4.md'
t = open(F, encoding='utf-8').read()
def rep(a, b):
    global t
    k = t.count(a)
    if k != 1:
        sys.exit(f'{k} occurrence(s) : {a[:80]!r}')
    t = t.replace(a, b)

# 1. tests de la garde de l'auteur et de la requête datée (groupe base et concurrence)
rep("- Isolation : deux sociétés, deux établissements d'une société :",
    "- Auteur (`garde_auteur_de_l_etablissement`, `comptes-et-equipe.md:72`, `:77`), sur chacune des six tables qui nomment un auteur : vendeur de A2 cité dans A refusé ; vendeur de A, administrateur de tous les établissements, administrateur de A acceptés dans A ; administrateur de A seul refusé dans A2 ; propriétaire : facture là où il a coché « Je vends moi-même ici », preuve sans la case (noter une preuve ne vend pas) ; membre du cabinet affecté à l'établissement de son cabinet accepté, sans affectation refusé ; auteur d'un brouillon changé pour un vendeur de A2 refusé ; compte d'une autre société refusé par la garde et, garde ôtée, par la clé `(societe_id, cree_par)`. Administrateur devenu vendeur de A : ce qu'il a écrit avant dans A2 n'est pas signalé par la requête datée (la requête de cahier/2 sans date le signalerait), puis il est refusé dans A2 et accepté dans A. Requête datée : un défaut glissé exprès, déclencheurs ôtés, est trouvé sur chacune des six tables, une annulation d'un vendeur de son établissement ne l'est pas ; « Clé de sa portée » trouve une table sans clé validée vers `etablissements` ; « Visa d'un bordereau annulé » trouve un visa glissé après l'annulation.\n- Isolation : deux sociétés, deux établissements d'une société :")
rep("- Concurrence (groupe `concurrence`) : même jeton deux fois, une facture ;",
    "- Concurrence (groupe `concurrence`) : écriture d'un administrateur pendant son passage à membre d'un autre établissement : elle attend le verrou du compte, puis est refusée ; passage commencé pendant son écriture : il attend la fin de l'écriture, qui n'est pas signalée la nuit ; affectation écrite par `now()` d'une transaction commencée avant l'écriture : signalée à tort (d'où `clock_timestamp()` après le verrou, section 9, point 24), par `clock_timestamp()` : rien de signalé ; même jeton deux fois, une facture ;")

# 2. essai du SQL : chemins et nombres du tour 4
rep("script `plan-parties/travail/factures-correction-2/tour-3/essai-factures.sql`, sortie `plan-parties/travail/factures-correction-2/tour-3/essai-factures.sortie.txt`, lanceur `tour-3/lancer.sh` (code de sortie 0).",
    "script `plan-parties/travail/factures-correction-2/tour-4/essai-factures.sql`, sortie `plan-parties/travail/factures-correction-2/tour-4/essai-factures.sortie.txt`, lanceur `tour-4/lancer.sh` (code de sortie 0).")
rep("Les tables des autres parties y sont des squelettes (colonnes que lisent les clés et les gardes).",
    "Les tables des autres parties y sont des squelettes (colonnes que lisent les clés et les gardes), `affectations` comprise, comme cahier/2.")
rep("85 refus attendus, chacun par la contrainte, le déclencheur ou la politique que nomme sa fiche ; 117 vérifications réussies, dont les requêtes d'`app:verifier-isolation` (zéro ligne sur une base propre, chaque défaut glissé exprès trouvé)",
    "98 refus attendus, chacun par la contrainte, le déclencheur ou la politique que nomme sa fiche ; 141 vérifications réussies, dont les requêtes d'`app:verifier-isolation` (zéro ligne sur une base propre ; défauts glissés exprès par le superutilisateur, déclencheurs et clés ôtés dans une transaction annulée, trouvés par la requête datée de l'auteur sur les six tables, par « Visa d'un bordereau annulé », par la requête d'auteur expert-comptable et par « Clé de sa portée »)")
rep("- `factures_periode_de_l_operation` en `<`",
    "- garde de l'auteur et requête datée (tour 4) : cas et concurrence de « Tests », « Auteur » et « Concurrence », tous passés ; `UPDATE OF cree_par` ajouté à `factures_auteur` ; droit `UPDATE` d'une colonne de `users` pour le verrou `FOR KEY SHARE` ; la course avec `now()` a donné la section 9, point 24 ;\n- `factures_periode_de_l_operation` en `<`")

# 3. écarts avec cahier/2
rep("""au-delà de `visa_au_plus_tard_le`.

## Code existant repris""",
    """au-delà de `visa_au_plus_tard_le`.
- Requêtes de la nuit sur l'auteur : « Compte cité : un membre l'est de cet établissement » (`factures`, `preuves_operation`, `annulations_preuve_operation`, `bordereaux_detaxe`, `annulations_bordereau_detaxe`, `visas_detaxe`) devient la requête datée commune (`t.created_at >= af.created_at`, `factures.donnees.md`) : sans date, elle signalerait ce qu'un administrateur devenu membre a écrit avant dans un autre établissement (`comptes-et-equipe.md:77` ; essayé : 1 ligne sans date, 0 avec) ; le refus se fait à l'écriture, dans `garde_auteur_de_l_etablissement` (`:72`). « Ventes et encaissements » (`factures`) n'est pas reprise : elle juge des documents passés sur les rôles d'aujourd'hui et signalerait à tort l'administrateur devenu membre (`:77`), l'administrateur dont la portée a changé (`:37`), le propriétaire qui vend (`:32`, que cahier/2, `0-controle-verifier-isolation.md`, laisse « à revoir ») et l'ancien propriétaire (`:107`) ; la garde de l'auteur la remplace à l'écriture (portée, membre du cabinet, propriétaire, après le verrou du compte), avec `factures_garde_emission` pour la vente du propriétaire, et la requête datée la nuit. « Clé de sa portée » (les treize tables) et « Visa d'un bordereau annulé par l'établissement » sont reprises telles quelles (requêtes communes ; fiche d'`annulations_bordereau_detaxe`), essayées.

## Code existant repris""")
open(F, 'w', encoding='utf-8').write(t)
print(len(t))
