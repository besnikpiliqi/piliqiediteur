import sys
B = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/'
def patch(nom, paires):
    t = open(B + nom, encoding='utf-8').read()
    for a, b in paires:
        k = t.count(a)
        if k != 1:
            sys.exit(f'{nom} : {k} occurrence(s) : {a[:80]!r}')
        t = t.replace(a, b)
    open(B + nom, 'w', encoding='utf-8').write(t)
    print(nom, len(t))

patch('factures.donnees.md', [
    ("d'où le droit `UPDATE` d'une colonne de `users` ;",
     "d'où le droit `UPDATE` d'une colonne de `users` et sa politique UPDATE ;"),
])
patch('factures.donnees-3.md', [
    ("la garde de l'auteur verrouille le compte `FOR KEY SHARE`, d'où le droit `UPDATE` d'une colonne de `users` pour `piliqi_app` (essayé)",
     "la garde de l'auteur verrouille le compte `FOR KEY SHARE`, d'où, pour `piliqi_app`, le droit `UPDATE` d'une colonne de `users` et une politique UPDATE sur les comptes de la société : sans elle, le verrou ne voit aucun compte et tout auteur est refusé (essayé)"),
    ("(section 9, point 24) | établissement actif ; société pour la garde |",
     "(section 9, point 24) ; politique de lecture par société, affectations sans établissement (administrateur de tous) comprises, essayée | établissement actif ; société pour la garde |"),
])
patch('factures.donnees-2.md', [
    ("- Déclencheurs : `annulations_bordereau_detaxe_garde` (verrouille les tickets par `verrouiller_tickets_du_bordereau`, contrôle la date), auteur, ajout seul, sans vidage.",
     "- Déclencheurs : `annulations_bordereau_detaxe_garde` (verrouille les tickets par `verrouiller_tickets_du_bordereau`, puis prend `created_at = clock_timestamp()` : un visa validé pendant l'attente du verrou reste daté d'avant l'annulation, que « Visa d'un bordereau annulé » ne signale donc pas, course essayée ; contrôle la date), auteur, ajout seul, sans vidage."),
])
patch('factures.donnees-4.md', [
    ("auteur sans droit : rien et « Modèle répété à revoir » ;",
     "auteur sans droit, dont le membre passé à un autre établissement que la garde de l'auteur refuserait : rien et « Modèle répété à revoir » ;"),
    ("affectation écrite par `now()` d'une transaction commencée avant l'écriture : signalée à tort (d'où `clock_timestamp()` après le verrou, section 9, point 24), par `clock_timestamp()` : rien de signalé ;",
     "affectation écrite par `now()` d'une transaction commencée avant l'écriture : signalée à tort (d'où `clock_timestamp()` après le verrou, section 9, point 24), par `clock_timestamp()` : rien de signalé ; annulation d'un bordereau commencée avant son visa, qui attend le verrou des tickets : datée après le visa, rien de signalé ;"),
    ("compte d'une autre société refusé par la garde et, garde ôtée, par la clé `(societe_id, cree_par)`.",
     "compte d'une autre société refusé par la garde et, garde ôtée, par la clé `(societe_id, cree_par)` ; B qui écrit dans A refusé par la garde, puis, garde ôtée, par la sécurité des lignes ; expert-comptable déclaré refusé par la garde, puis, garde ôtée, par `factures_garde_emission` ; sans politique UPDATE sur `users`, tout auteur refusé."),
    ("98 refus attendus, chacun par la contrainte, le déclencheur ou la politique que nomme sa fiche ; 141 vérifications réussies,",
     "101 refus attendus, chacun par la contrainte, le déclencheur ou la politique que nomme sa fiche (motifs comparés à ceux du tour 3 : aucun refus d'avant n'est pris par la garde de l'auteur, chacun gardé, au besoin garde ôtée dans une transaction annulée) ; 144 vérifications réussies,"),
    ("- garde de l'auteur et requête datée (tour 4) : cas et concurrence de « Tests », « Auteur » et « Concurrence », tous passés ; `UPDATE OF cree_par` ajouté à `factures_auteur` ; droit `UPDATE` d'une colonne de `users` pour le verrou `FOR KEY SHARE` ; la course avec `now()` a donné la section 9, point 24 ;",
     "- garde de l'auteur et requête datée (tour 4) : cas et concurrence de « Tests », « Auteur » et « Concurrence », tous passés ; `UPDATE OF cree_par` ajouté à `factures_auteur` ; pour le verrou `FOR KEY SHARE`, droit `UPDATE` d'une colonne de `users` et politique UPDATE (squelettes `users` et `affectations` sous sécurité des lignes forcée) ; la course avec `now()` a donné la section 9, point 24, et `clock_timestamp()` dans `annulations_bordereau_detaxe_garde` ;"),
])
