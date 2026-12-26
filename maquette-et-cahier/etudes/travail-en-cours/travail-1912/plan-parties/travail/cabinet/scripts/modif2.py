P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/cabinet/scripts/construire.py'
s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1:
        raise SystemExit(f'motif trouvé {s.count(a)} fois : {a[:80]}')
    s = s.replace(a, b)
rep("""le menu « Juridique » et l'onglet « Juridique » ; « Comptes » et « Comptabilité » ; « Mise en place » et « Nouveau dossier »).",""",
    """le menu « Juridique » et l'onglet « Juridique » ; « Nouveau dossier » et la page « Mise en place » ; « Fiche » et « Fiche du dossier » ; « Mission » et « Lettre de mission »). Les étapes de la mise en place qui ouvrent des données à elles sont des parties : « Vérifier l’identité » (cabinet/identification-du-client), « Préparer le bilan d’ouverture » (cabinet/bilan-d-ouverture), « Inviter le client » (cabinet/inviter-le-client) ; l'étape « Lettre de mission » ouvre cabinet/mission ; « Mandats et accès » se coche sur la page « Mise en place » ; l'étape « Banque » n'a pas de bouton.",""")
rep("""    "Invitations : l'envoi (« Inviter le client », étape de la mise en place) et ses règles (cabinets.md:44, :47-54, :96) vont à cabinet/nouveau-dossier ; la liste des invitations envoyées, leur expiration et leur retrait (cabinets.md:43, :45-46) restent à cabinet/dossiers.",""",
    """    "Invitations : l'envoi (« Inviter le client », étape de la mise en place, ou « Inviter sur PILIQI » du dossier d'un client non lié), ses tables (invitations_cabinet, invitations_cabinet_etablissements) et ses règles (cabinets.md:44, :47-54, :96) vont à cabinet/inviter-le-client ; la liste des invitations envoyées, leur expiration et leur retrait (cabinets.md:43, :45-46) restent à cabinet/dossiers, qui les lit.",""")
rep("""remise du FEC à cabinet/ecritures, pages de l'onglet « Comptabilité » à cabinet/comptes ;""",
    """remise du FEC à cabinet/ecritures, pages de l'onglet « Comptabilité » (Tenue dans PILIQI) à societe/ecritures ;""")
rep("""    "Les identifiants societe/charges, societe/tva, societe/tenue-de-l-exercice,""",
    """    "Banque : l'onglet reste au cabinet (relevés importés, règles du dossier, rapprochement, L57) ; son état « Tenue dans PILIQI » (R16.4-banque-tenue-dans-piliqi) montre la banque de la société sous le partage « banque en lecture seule » et reste ici comme état de l'onglet.",
    "Les identifiants societe/charges, societe/tva, societe/ecritures,""")
open(P, 'w', encoding='utf-8').write(s)
print('ok')
