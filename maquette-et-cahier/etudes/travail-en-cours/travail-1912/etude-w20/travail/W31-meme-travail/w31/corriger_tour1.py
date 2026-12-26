# Corrections du tour 1 (verification-tour1.md) sur modifs.py et appliquer.py.
# Chaque remplacement doit trouver son texte « avant » exactement le nombre de fois attendu.
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))

def patch(nom, rempl):
    p = os.path.join(ICI, nom)
    t = open(p, encoding='utf-8').read()
    for code, av, ap, n in rempl:
        k = t.count(av)
        if k != n:
            sys.exit(f'{nom} [{code}] trouvé {k} fois au lieu de {n} : {av[:120]}')
        t = t.replace(av, ap)
    open(p, 'w', encoding='utf-8').write(t)
    print(nom, len(rempl), 'remplacements faits')

M = []
def r(code, av, ap, n=1):
    M.append((code, av, ap, n))

# N9 : Q1 retirée, ses lignes deviennent « sans marque (consigne de l'éditeur) »
r('N9', ", 'Q1', ", ", '', ", 18)
r('N9', " ; 'Q1'/'Q2' = question posée", "")
r('N9', "même page avec ou sans comptable (règle de l'éditeur à confirmer)", "même page avec ou sans comptable (consigne de l'éditeur)")
r('N9', "seule la télétransmission reste au cabinet (règle de l'éditeur à confirmer)", "seule la télétransmission reste au cabinet (consigne de l'éditeur)")

# B7 : la double authentification garde le texte de l'éditeur tant que Q2 est ouverte
r('B7', """m('cabinets.md', 15, "La double authentification reste offerte dans les deux cas : obligatoire pour tout compte d'un cabinet, proposée au compte de l'expert-comptable déclaré, exigée de l'un comme de l'autre pour clôturer un exercice et produire le FEC (voir « Connexion et sécurité des comptes ») (décision de Claude, option recommandée).", "Les deux font le même travail, sur les mêmes tables de la société et les mêmes écrans. La double authentification est obligatoire pour l'un et l'autre (voir « Connexion et sécurité des comptes ») (décision de Claude, option recommandée).", 'Q2', "mêmes tables et mêmes écrans ; double authentification alignée (question Q2)")""",
  """m('cabinets.md', 15, "La double authentification reste offerte", "Les deux font le même travail, sur les mêmes tables de la société et les mêmes écrans. La double authentification reste offerte", '', "mêmes tables et mêmes écrans ; double authentification inchangée tant que l'éditeur n'a pas répondu à Q2")""")
r('B7', """m('connexion-et-securite.md', 33, "pour tout compte d'un cabinet, proposée aux autres comptes d'une société", "pour tout compte d'un cabinet et de l'expert-comptable déclaré, proposée aux autres comptes d'une société", 'Q2', "même protection pour le même accès (règle de l'éditeur à confirmer)")\n""", "")
r('B7', """m('connexion-et-securite.md', 34, "tout autre compte d'un cabinet la met en service de même", "tout autre compte d'un cabinet, et l'expert-comptable déclaré, la met en service de même", 'Q2', "même protection")\n""", "")

# B8 : la liste fermée des différences de cabinets.md l. 16
r('B8', ", l'attestation et la plaquette que signe un expert-comptable inscrit et vérifié, et les outils internes du cabinet (équipe et rôles du dossier, temps passé, honoraires et lettre de mission, vigilance, méthodes, révision et visas, échéancier de ses dossiers, accueil), que la société ne voit jamais",
  " et les outils internes du cabinet (équipe et rôles du dossier, temps passé, honoraires, vigilance, méthodes, révision et visas, avec l'attestation et la plaquette qu'il signe, échéancier de ses dossiers, accueil), que la société ne voit pas, hors ce qu'il lui remet et la lettre de mission qu'elle signe")

# B6 : rien ne reste après l'effacement de la société
r('B6', "jusqu'à leur terme, même après l'effacement de la société, et l'expert-comptable déclaré", "jusqu'à leur terme, et l'expert-comptable déclaré")
r('B6', """" et la confirmation de son « Effacer maintenant » lui rappelle cette garde ; l'effacement d'une société laisse, jusqu'à leur terme, les échanges d'un lien terminé avec un cabinet, que ce cabinet lit encore (voir « Échanges entre le comptable et la société ») (échanges gardés : décision de Claude)", 'décision de Claude', "plus de copie ; l'ancien cabinet garde sa lecture")""",
  """" et la confirmation de son « Effacer maintenant » lui rappelle cette garde", 'décision de Claude', "plus de copie de fin de lien à attendre")""")

# B2, B3, B4, B5, N10 : la ligne « Tables communes » de tables-de-la-base-suite.md
r('B2', "travaux d'inventaire, immobilisations, contrôles), les CA3", "travaux d'inventaire, immobilisations), les CA3")
r('B5', "les échéances et les estimations de l'impôt sur les sociétés sont de niveau Société ;", "les échéances, les estimations de l'impôt sur les sociétés et les formalités sont de niveau Société ;")
r('N10', "et un dépôt sa demande par (societe_id, demande_id).", "et un dépôt sa demande par (societe_id, lien_id, demande_id) → demandes_documents (societe_id, lien_id, id).")
r('B4', "PILIQI dit aussi à la base ses liens terminés, pour ces seules tables ;", "PILIQI dit aussi à la base ses liens terminés, pour les seules tables des échanges (fils, messages, demandes de documents, questions, dépôts qui y répondent, pièces jointes, lectures des fils) ;")
r('B4', "à un cabinet sur les lignes de ses liens terminés, quel qu'en soit l'auteur", "à un cabinet sur les lignes de ces tables de ses liens terminés, quel qu'en soit l'auteur")
r('B3', "propositions_ecriture, pieces_dossier, parametres_fiscaux_dossier", "propositions_ecriture, parametres_fiscaux_dossier")
# B4 : tables-de-la-base.md l. 125
r('B4', """m(F, 'fin', None, "- Tables communes""", """m('tables-de-la-base.md', 125, "et leurs sociétés clientes ;", "et leurs sociétés clientes et, pour les seules tables des échanges, ses liens terminés (décision de Claude) ;", 'décision de Claude', "l'ancien cabinet ne lit que les échanges de son lien")
m(F, 'fin', None, "- Tables communes""")

# N10 : la clé d'un dépôt vers sa demande, partout la même
r('N10', """"Un dépôt qui répond à une demande de documents vise sa demande par (societe_id, demande_id), l'un et l'autre lignes de la société\"""",
  """"Un dépôt qui répond à une demande de documents vise sa demande par (societe_id, lien_id, demande_id), vers l'unicité (societe_id, lien_id, id) des demandes, l'un et l'autre lignes de la société\"""")
r('N10', "le cabinet les lisant par ses liens actifs ; un dépôt vise sa demande par (societe_id, demande_id) (décision de Claude, option recommandée) ;", "le cabinet les lisant par ses liens actifs ; un dépôt vise sa demande par (societe_id, lien_id, demande_id) (décision de Claude, option recommandée) ;")
r('N10', """"un dépôt vise sa demande par (cabinet_id, lien_id, demande_id)", "un dépôt vise sa demande par (societe_id, demande_id)\"""", """"un dépôt vise sa demande par (cabinet_id, lien_id, demande_id)", "un dépôt vise sa demande par (societe_id, lien_id, demande_id)\"""")

# N11 : les fils ouverts se ferment aussi
r('N11', "et seules se ferment les demandes et les questions ouvertes d'un comptable parti", "et seuls se ferment les fils, les demandes et les questions ouverts d'un comptable parti")

# N5 : marques à la fin de la proposition qu'elles couvrent
r('N5', """"- le dossier : rattachement d'une déclaration sans aucune copie (ci-dessous, « Tests du même travail ») ; rattachement quand\"""", """"- le dossier : rattachement d'une déclaration sans aucune copie (ci-dessous, « Tests du même travail ») (décision de Claude) ; rattachement quand\"""")
r('N5', """m(F, 40, "déposée, rien ne se copie dans la société et l'accord", "déposée et l'accord",""", """m(F, 40, "déposée, rien ne se copie dans la société et l'accord donné tombe", "déposée et l'accord donné tombe (décision de Claude)",""")
r('N5', """m(F, 47, "dans sa note au dossier :", "dans sa note aux échanges :",""", """m(F, 47, "dans sa note au dossier :", "dans sa note aux échanges (décision de Claude) :",""")
r('N5', """de la première déclaration de la société comptant", 'décision de Claude',""", """de la première déclaration de la société comptant toutes ses pièces « Traitée », sans ligne de suivi (décision de Claude)", 'décision de Claude',""")
r('N5', """bornés au mois et aux dossiers montrés, un mois d'un exercice clos à la naissance du lien ou de la déclaration comptant", "sur l'index""", """bornés au mois et aux dossiers montrés, un mois d'un exercice clos à la naissance du lien ou de la déclaration comptant toutes ses pièces « Traitée », sans ligne de suivi", "sur l'index""")

# N4 : la règle des exercices clos, remise à cabinet-hors-des-etablissements.md l. 35
r('N4', """une pièce déjà traitée restant « Traitée », avec son auteur ; à la fin d'un lien""", """une pièce déjà traitée restant « Traitée », avec son auteur ; une pièce d'un exercice clos à la naissance du premier lien ou de la première déclaration de la société se lit « Traitée », sans auteur, avec « Avant votre lien » ; à la fin d'un lien""")
r('N4', """'', "le successeur reprend le travail du précédent ; plus de « Avant votre lien »")""", """'', "le successeur reprend le travail du précédent")""")

# N1, N2, N3 : lignes oubliées
r('N1', """m(F, 48, "ne sont que des échéances du dossier\"""", """m(F, 34, "le projet que prépare le cabinet est sa production, remis en copie.", "le projet que prépare le comptable se remet comme pièce jointe d'un échange.", 'décision de Claude', "plus de copie ; suit la l. 18")
m(F, 50, "de tous les dossiers qui ont la mission juridique, en lecture, pour un client lié sous le partage « juridique »", "de tous les dossiers dont le client accorde le partage « juridique », en lecture", 'décision de Claude', "l'onglet suit le partage, comme à la l. 15")
m(F, 48, "ne sont que des échéances du dossier\"""")
r('N2', """m('lois-a-relire.md', 150,""", """m('lois-a-relire-suite.md', 27, "dix ans des écritures et pièces d'un dossier au lien terminé", "dix ans de la révision et des livrables d'un dossier au lien terminé", '', "les écritures sont celles de la société")
m('lois-a-relire.md', 150,""")
r('N3', """m(F, 73, None, "à l'accusé de la DGFiP""", """m(F, 48, "qui refuse de déclarer un cabinet vérifié et invite à le désigner", "qui refuse de déclarer un cabinet vérifié et actif et invite à le désigner (précisée par Claude)", 'précisée par Claude', "suit `cabinets.md` l. 76 : un cabinet parti se déclare")
m(F, 73, None, "à l'accusé de la DGFiP""")

patch('modifs.py', M)

# N4 : « Avant votre lien » revient à dessein ; il ne compte plus comme un reste
patch('appliquer.py', [('N4', '"remis par le cabinet", "remise par [cabinet]", "Le dossier vu par le cabinet", "Avant votre lien", ', '"remis par le cabinet", "remise par [cabinet]", "Le dossier vu par le cabinet", ', 1)])
