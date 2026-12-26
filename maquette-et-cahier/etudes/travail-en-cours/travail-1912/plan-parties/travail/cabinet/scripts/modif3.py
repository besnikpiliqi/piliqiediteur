P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/cabinet/scripts/construire.py'
s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1:
        raise SystemExit(f'motif trouvé {s.count(a)} fois : {a[:80]}')
    s = s.replace(a, b)
rep("""mettre(plage(EQ, 59, 77), 'commun/dossiers-du-cabinet')
mettre(plage(ME, 56, 61), 'commun/dossiers-du-cabinet')""",
"""mettre(plage(EQ, 59, 77), 'commun/dossiers-du-cabinet')
# méthodes du cabinet : réglées sur la page « Méthodes du cabinet », appliquées dans Banque, Écritures, Contrôles et Mission
mettre(plage(ME, 15, 37), 'commun/methodes-du-cabinet')
mettre(plage(ME, 56, 61), 'commun/methodes-du-cabinet')""")
rep("""COMPTA = 'commun/comptabilite-du-dossier'""", """COMPTA = 'commun/comptabilite-du-dossier'
METHODES = 'commun/methodes-du-cabinet'""")
# communs lus par les parties
rep("""         communs=communs(EQUIPE, DOSSIERS, COMPTA, REPET, VERSIONS), lots=['L47', 'L54', 'L55', 'L57', 'L63', 'L69']),""",
    """         communs=communs(EQUIPE, DOSSIERS, COMPTA, METHODES, REPET, VERSIONS), lots=['L47', 'L54', 'L55', 'L57', 'L63', 'L69']),""")
rep("""         communs=communs(EQUIPE, DOSSIERS, COMPTA, REPET), lots=['L57']),""",
    """         communs=communs(EQUIPE, DOSSIERS, COMPTA, METHODES, REPET), lots=['L57']),""")
rep("""         communs=communs(EQUIPE, DOSSIERS, COMPTA, REPET), lots=['L53', 'L55', 'L65']),""",
    """         communs=communs(EQUIPE, DOSSIERS, COMPTA, METHODES, REPET), lots=['L53', 'L55', 'L65']),""")
rep("""         communs=communs(EQUIPE, DOSSIERS, COMPTA, REPET), lots=['L62', 'L63', 'L64']),""",
    """         communs=communs(EQUIPE, DOSSIERS, COMPTA, METHODES, REPET), lots=['L62', 'L63', 'L64']),""")
rep("""         communs=communs(EQUIPE, DOSSIERS, REPET), lots=['L47', 'L69']),""",
    """         communs=communs(EQUIPE, DOSSIERS, METHODES, REPET), lots=['L47', 'L69']),""")
rep("""     'sujet': "Dossiers du cabinet : création par SIREN, états d'un dossier, établissement de facturation, lettre de mission et modèles de lettres, uuid, fin du lien, sous-traitance, conservation, production du cabinet et vue miroir (equipe-du-cabinet.md:59 et ses sous-puces, methodes-du-cabinet.md:56 et ses sous-puces, cabinet-hors-des-etablissements.md:39-40)",""",
    """     'sujet': "Dossiers du cabinet : création par SIREN, états d'un dossier, établissement de facturation, lettre de mission d'un dossier, uuid, fin du lien, sous-traitance, conservation, production du cabinet et vue miroir (equipe-du-cabinet.md:59 et ses sous-puces, cabinet-hors-des-etablissements.md:39-40)",""")
rep("""    {'id': COMPTA,""", """    {'id': METHODES,
     'sujet': "Méthodes du cabinet : règles communes (propriétaire seul, versions datées en ajout seul, rien d'enregistré ne change), modèles d'écritures, règles d'affectation du cabinet et du dossier, réglage des cycles de révision et seuils, modèles de lettres de mission et préparation d'une lettre (methodes-du-cabinet.md:15-37 et 56-61) ; réglées sur la page « Méthodes du cabinet », appliquées dans « Banque », « Écritures », « Contrôles » et « Mission »",
     'vient_de': sorted(vient[METHODES]),
     'paths': ['app/Domain/Production/**', 'app/Filament/Cabinet/Pages/MethodesDuCabinet*', 'app/Filament/Cabinet/**/Dossier/**',
               'tests/Feature/Production/**', 'tests/Browser/Cabinet/**'],
     'taille_estimee': taille(METHODES)},
    {'id': COMPTA,""")
rep("""Ses 12 écrans du cabinet""", """Ses 13 écrans du cabinet""")
rep("""(commun/equipe-du-cabinet), :59-77 et methodes-du-cabinet.md:56-61 (commun/dossiers-du-cabinet),""",
    """(commun/equipe-du-cabinet), :59-77 (commun/dossiers-du-cabinet), methodes-du-cabinet.md:15-37 et :56-61 (commun/methodes-du-cabinet), :38-55 (cabinet/controles),""")
open(P, 'w', encoding='utf-8').write(s)
print('ok')
