import sys
F = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/factures.donnees.md'
t = open(F, encoding='utf-8').read()
def rep(a, b):
    global t
    k = t.count(a)
    if k != 1:
        sys.exit(f'{k} occurrence(s) : {a[:80]!r}')
    t = t.replace(a, b)

rep("`garde_auteur_de_l_etablissement(colonne)` (refuse un auteur `expert_comptable`, et un propriétaire sans « Je vends moi-même ici » quand le geste vend)",
    "`garde_auteur_de_l_etablissement(colonne)` (n'accepte pour auteur qu'un compte qui écrit dans cet établissement, `comptes-et-equipe.md:72` : membre affecté à cet établissement, administrateur qui l'a dans sa portée, membre du cabinet affecté à cet établissement de son cabinet, `cabinets.md:25`, ou propriétaire ; jamais un compte de l'expert-comptable déclaré ; vérification positive, après un verrou `FOR KEY SHARE` du compte contre le `FOR UPDATE` d'un changement de rôle, verrou qui demande à `piliqi_app` le droit `UPDATE` d'une colonne de `users` ; la case « Je vends moi-même ici » se garde dans `factures_garde_emission`, seul geste qui vend)")

rep("""  - pour une table en ajout seul : `SELECT 1 WHERE has_table_privilege('piliqi_app', 't', 'UPDATE') OR has_table_privilege('piliqi_app', 't', 'DELETE');`
""", """  - pour une table en ajout seul : `SELECT 1 WHERE has_table_privilege('piliqi_app', 't', 'UPDATE') OR has_table_privilege('piliqi_app', 't', 'DELETE');`
  - « Clé de sa portée » (cahier/2) : `SELECT 't' WHERE NOT EXISTS (SELECT 1 FROM pg_constraint c WHERE c.conrelid = 't'::regclass AND c.contype = 'f' AND c.confrelid = 'etablissements'::regclass AND c.convalidated);`
  - pour une table qui nomme un auteur `a` (`factures.cree_par`, `note_par` des preuves, bordereaux et visas, `annulee_par` des annulations), « Compte cité : un membre l'est de cet établissement », datée (`comptes-et-equipe.md:77` : ce qu'un administrateur devenu membre a écrit avant reste juste) : `SELECT t.id FROM t JOIN affectations af ON af.societe_id = t.societe_id AND af.user_id = t.a AND af.role IS NOT NULL WHERE af.etablissement_id <> t.etablissement_id AND t.created_at >= af.created_at;` La portée d'un administrateur, le membre du cabinet et le propriétaire ne se contrôlent qu'à l'écriture, par la garde : leurs affectations passées ne se gardent pas (écart : `factures.donnees-4.md`).
""")

rep("""chaque contrainte et chaque déclencheur refusent leur cas, avec le cas permis juste à la limite ;""",
    """chaque contrainte et chaque déclencheur refusent leur cas, avec le cas permis juste à la limite ; pour une table qui nomme un auteur, la garde de l'auteur : vendeur de A2 cité dans A refusé, vendeur de A, administrateur de tous ou de A, propriétaire acceptés dans A, administrateur de A seul refusé dans A2, administrateur devenu membre refusé hors de son établissement, et concurrence (groupe `concurrence`) avec son changement de rôle (`factures.donnees-4.md`, « Tests ») ;""")

rep("| lu sur la fiche du client, celle du client comptoir comprise | action seule |",
    "| lu sur la fiche du client, celle du client comptoir comprise ; `particulier` pour une vente sans fiche nominative (`client_id` vide, `donnees-personnelles.md:46`), écrit par l'action et tenu par `factures_sans_fiche_nominative` | action seule |")

rep("un propriétaire sans « Je vends moi-même ici » dans cet établissement (case de son affectation, `affectations`, partie etablissement/equipe-de-l-etablissement, colonne à nommer par elle ; l'essai la pose sur le squelette `etablissements.proprietaire_vend`)",
    "un propriétaire sans « Je vends moi-même ici » dans cet établissement (`etablissements.proprietaire_vend`, partie societe/etablissements, comme cahier/2 `etablissements.md:42` ; le propriétaire n'a pas d'affectation)")

rep("  - `factures_auteur` (BEFORE INSERT, `garde_auteur_de_l_etablissement('cree_par')`) ;",
    "  - `factures_auteur` (BEFORE INSERT OR UPDATE OF cree_par, `garde_auteur_de_l_etablissement('cree_par')` : l'auteur d'un brouillon ne se change pas pour un compte d'un autre établissement, essayé) ;")

rep("""- `app:verifier-isolation` (essayées) : requêtes communes, et :
  - `SELECT f.id FROM factures f JOIN users u ON u.id = f.cree_par WHERE u.societe_id <> f.societe_id OR u.role_societe = 'expert_comptable';`""",
    """- `app:verifier-isolation` (essayées) : requêtes communes, la requête datée de l'auteur sur `cree_par` comprise, et :
  - `SELECT f.id FROM factures f JOIN users u ON u.id = f.cree_par WHERE u.societe_id <> f.societe_id OR u.role_societe = 'expert_comptable';`""")

rep("propriétaire sans « Je vends moi-même ici » ; expert-comptable déclaré qui vend ;",
    "propriétaire sans « Je vends moi-même ici » ; expert-comptable déclaré qui vend ; auteur d'un brouillon changé pour un vendeur d'un autre établissement ; propriétaire qui facture là où il a coché la case (accepté) ; membre du cabinet affecté à l'établissement de son cabinet (accepté), sans affectation (refusé) ;")

open(F, 'w', encoding='utf-8').write(t)
print(len(t))
