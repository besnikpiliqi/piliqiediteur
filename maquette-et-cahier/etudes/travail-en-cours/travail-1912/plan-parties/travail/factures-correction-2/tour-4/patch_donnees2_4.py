import sys
F = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/factures.donnees-2.md'
t = open(F, encoding='utf-8').read()
def rep(a, b):
    global t
    k = t.count(a)
    if k != 1:
        sys.exit(f'{k} occurrence(s) : {a[:80]!r}')
    t = t.replace(a, b)
AUT = " ; requête datée commune de l'auteur par `{}` (« Compte cité : un membre l'est de cet établissement », essayée)."
rep("`SELECT p.id FROM preuves_operation p JOIN users u ON u.id = p.note_par WHERE u.societe_id <> p.societe_id OR u.role_societe = 'expert_comptable';`.",
    "`SELECT p.id FROM preuves_operation p JOIN users u ON u.id = p.note_par WHERE u.societe_id <> p.societe_id OR u.role_societe = 'expert_comptable';`" + AUT.format('note_par'))
rep("- Tests : sans émetteur, datée de demain, type hors liste, modifiée (essayés) ; sur un brouillon ; dans un autre établissement ;",
    "- Tests : sans émetteur, datée de demain, type hors liste, modifiée (essayés) ; sur un brouillon ; dans un autre établissement ; notée par un vendeur d'un autre établissement (refusée) ou par le propriétaire sans « Je vends moi-même ici » (permise : noter une preuve ne vend pas), essayés ;")
rep("`SELECT a.id FROM annulations_preuve_operation a JOIN users u ON u.id = a.annulee_par WHERE u.societe_id <> a.societe_id OR u.role_societe = 'expert_comptable';`.",
    "`SELECT a.id FROM annulations_preuve_operation a JOIN users u ON u.id = a.annulee_par WHERE u.societe_id <> a.societe_id OR u.role_societe = 'expert_comptable';`" + AUT.format('annulee_par'))
rep("- Tests : deuxième annulation, sans motif (essayés), d'une preuve d'un autre établissement ;",
    "- Tests : deuxième annulation, sans motif (essayés), d'une preuve d'un autre établissement ; par un vendeur d'un autre établissement (essayé) ;")
rep("`SELECT b.id FROM bordereaux_detaxe b JOIN users u ON u.id = b.note_par WHERE u.societe_id <> b.societe_id OR u.role_societe = 'expert_comptable';`.",
    "`SELECT b.id FROM bordereaux_detaxe b JOIN users u ON u.id = b.note_par WHERE u.societe_id <> b.societe_id OR u.role_societe = 'expert_comptable';`" + AUT.format('note_par'))
rep("délai faux, auteur expert-comptable, modification et suppression (essayés) ;",
    "délai faux, auteur expert-comptable ou vendeur d'un autre établissement, modification et suppression (essayés) ;")
rep("""WHERE b.etablissement_id <> a.etablissement_id;` ; même requête d'auteur par `annulee_par`.""",
    """WHERE b.etablissement_id <> a.etablissement_id;` ; même requête d'auteur par `annulee_par`, et requête datée commune de l'auteur ; « Visa d'un bordereau annulé par l'établissement » (cahier/2) : `SELECT v.id FROM visas_detaxe v JOIN annulations_bordereau_detaxe t ON t.etablissement_id = v.etablissement_id AND t.bordereau_detaxe_id = v.bordereau_detaxe_id WHERE v.created_at > t.created_at;` (essayée : un visa glissé après l'annulation est trouvé).""")
rep("- Tests : deuxième annulation ; date avant le premier ticket ou future ;",
    "- Tests : deuxième annulation ; date avant le premier ticket ou future ; par un vendeur d'un autre établissement (essayé) ;")
rep("""WHERE b.etablissement_id <> v.etablissement_id;` ; même requête d'auteur par `note_par`.""",
    """WHERE b.etablissement_id <> v.etablissement_id;` ; même requête d'auteur par `note_par`, et requête datée commune de l'auteur.""")
rep("- Tests : visa futur, deuxième visa, visa d'un bordereau annulé (essayés), hors délai ;",
    "- Tests : visa futur, deuxième visa, visa d'un bordereau annulé, visa noté par un vendeur d'un autre établissement (essayés), hors délai ;")
open(F, 'w', encoding='utf-8').write(t)
print(len(t))
