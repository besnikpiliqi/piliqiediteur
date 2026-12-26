"""Fabrique les essais de controle.py dans essais/ : un JSON vide, des faux JSON qui doivent échouer et un bon JSON.

Usage : python3 -I fabriquer_essais.py [--depot CHEMIN]
Chaque essai est écrit avec ce que controle.py doit dire (essais/attendus.json) ; essayer.py les lance. L'essai de
l'identifiant de modèle d'IA ne s'écrit dans aucun fichier : essayer.py le construit en mémoire et le passe sur l'entrée standard.
"""
import json
import os
import sys

DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30'
ICI = os.path.dirname(os.path.abspath(__file__))
ESSAIS = os.path.join(ICI, 'essais')
# le plan et ses textes restent dans le dossier du lot 2 (lus seulement)
PLAN = os.path.join('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/propositions-lot2', 'plan-lot2.json')
sys.path.insert(0, os.path.join('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/propositions-lot2', 'travail'))
import textes_cb  # noqa: E402  (textes exacts des points de cabinets.md, ceux du plan)


def entrees_cabinets():
    """Les douze points de cabinets.md du plan, avec leurs textes exacts, en propositions (raison : la source du point)."""
    with open(PLAN, encoding='utf-8') as fh:
        plan = {p['ligne']: p for p in json.load(fh) if p['fichier'] == '.claude/rules/cabinets.md'}
    with open(os.path.join(DEPOT, '.claude/rules/cabinets.md'), encoding='utf-8') as fh:
        exacts = textes_cb.appliquer(fh.read().split('\n'))
    return [{'fichier': '.claude/rules/cabinets.md', 'ligne': n, 'avant': avant, 'apres': apres,
             'raison': plan[n]['source'], 'questions': plan[n]['questions']} for n, (avant, apres) in sorted(exacts.items())]


def ligne(rel, n):
    with open(os.path.join(DEPOT, rel), encoding='utf-8') as fh:
        return fh.read().split('\n')[n - 1]


def entree(rel, n, apres, raison='essai', questions=None, avant=None):
    return {'fichier': rel, 'ligne': n, 'avant': ligne(rel, n) if avant is None else avant, 'apres': apres,
            'raison': raison, 'questions': questions or []}


def entrees_fins():
    """Les lignes « fin » du plan, en propositions (raison : la source du point) : texte tiré de « quoi »."""
    with open(PLAN, encoding='utf-8') as fh:
        plan = [p for p in json.load(fh) if p['ligne'] == 'fin']
    sortie = []
    for p in plan:
        q = p['quoi']
        if q.startswith('Ligne nouvelle « '):
            titre, reste = q[len('Ligne nouvelle « '):].split(' » : ', 1)
            apres = '  - ' + titre + ' : ' + reste.rsplit('.', 1)[0] + '.'
        elif q.startswith('Ligne nouvelle : « '):
            apres = '- ' + q[len('Ligne nouvelle : « '):].split(' » (fichier non nommé', 1)[0]
        elif q.startswith('Ligne de titre, en fin de fichier : « '):
            apres = q[len('Ligne de titre, en fin de fichier : « '):].split(' » ;', 1)[0]
        else:
            apres = q[len('« '):q.rindex(' »')]
        sortie.append({'fichier': p['fichier'], 'ligne': 'fin', 'avant': '', 'apres': apres, 'raison': p['source'],
                       'questions': p['questions']})
    # pr16 : seul reste d'un fichier que ces lignes touchent (production-comptable-du-cabinet.md), pour que le fichier soit propre
    pr = '.claude/rules/production-comptable-du-cabinet.md'
    l16 = ligne(pr, 16)
    vieux = "la comptabilité d'un client non lié et, pour un client lié, celle d'un exercice « Tenue par mon cabinet »"
    assert vieux in l16
    sortie.append({'fichier': pr, 'ligne': 16, 'avant': l16,
                   'apres': l16.replace(vieux, "la comptabilité d'un exercice « Tenue par mon cabinet » d'un client lié"),
                   'raison': "décision de l'éditeur (option A) ; A22", 'questions': []})
    return sortie


def main(argv):
    global DEPOT
    if argv[:1] == ['--depot']:
        DEPOT = argv[1]
    os.makedirs(ESSAIS, exist_ok=True)
    me = '.claude/rules/methodes-du-cabinet.md'
    eq = '.claude/rules/equipe-du-cabinet.md'
    cb = '.claude/rules/cabinets.md'
    m21 = ligne(me, 21)
    bon = m21.replace('(client non lié, ou exercice « Tenue par mon cabinet »)', '(exercice « Tenue par mon cabinet »)')
    essais = {
        'vide': ([], '--', ['reste « non lié »', 'reste lettre de mission « signée hors de PILIQI »',
                             'reste création d\'un dossier à la main', 'reste « le cabinet gardant son dossier, sans lien »']),
        'bon-partiel': ([entree(me, 21, bon)], '--partiel', ['AUCUNE ERREUR', 'Reste, autre groupe']),
        'mauvais-avant': ([entree(me, 21, bon, avant=m21 + ' x')], '', ['« avant » ne correspond pas à la ligne actuelle']),
        'ligne-videe': ([entree(me, 21, '')], '', ['« apres » vide (une ligne ne se retire pas']),
        'saut-de-ligne': ([entree(me, 21, bon + '\n- deuxième ligne')], '', ['saut de ligne dans « apres »']),
        'doublon': ([entree(me, 21, bon), entree(me, 21, bon + ' ')], '', ['deuxième entrée pour cette ligne']),
        'trop-long': ([{'fichier': cb, 'ligne': 'fin', 'avant': '', 'apres': '- ' + 'règle longue ' * 120,
                        'raison': 'essai', 'questions': []}], '', ['caractères après les propositions (limite : moins de 40000)']),
        'question-manquante': ([entree(me, 21, bon + ' (décision de Claude, option recommandée, QW30-99)', questions=['QW30-99'])], '',
                               ['QW30-99 cité, sans sa question dans questions-lot2.md']),
        # Essais de la critique du plan (partie C) : chacun doit maintenant échouer, sauf ceux nommés « bon-… ».
        't2-date-en-lettres': ([entree(me, 21, bon + ' (décision de l\'éditeur, 24 décembre)')], '', ['date de décision dans le texte ajouté']),
        'u4-arrete-le': ([entree(me, 21, bon + ' (arrêté le 24/12/2026)')], '', ['date de décision dans le texte ajouté (« arrêté le 24/12/2026']),
        'bon-arrete-legal': ([entree(me, 21, bon + ' (arrêté du 3 août 2013)')], '--partiel', ['AUCUNE ERREUR']),
        't3-titre-mal-ecrit': ([entree(me, 21, bon + ' (voir « Autres misions du cabinet »)')], '',
                               ['le renvoi ajouté « voir « Autres misions du cabinet » » ne se lit pas']),
        't4-forme-inverse': ([entree(me, 21, bon + ' (« une phrase absente de ce fichier » dans `cabinets.md`)')], '',
                             ['le renvoi ajouté « « une phrase absente de ce fichier » dans `cabinets.md` » ne se lit pas']),
        't5-dossier-hors-piliqi': ([entree(me, 21, bon + ' Le dossier d\'un client hors de PILIQI, sans lien, reste au cabinet.')], '',
                                   ['reste « dossier d\'un client hors de PILIQI »']),
        't6-dossier-sans-lien': ([entree(me, 21, bon + ' Le cabinet ouvre un dossier sans lien pour un prospect.')], '',
                                 ['reste « dossier sans lien »']),
        't7-regle-de-claude-sans-marque': ([{'fichier': eq, 'ligne': 'fin', 'avant': '', 'apres': '  - Une règle nouvelle du cabinet.',
                                             'raison': 'décision de Claude, option recommandée', 'questions': []}], '',
                                           ['n\'en porte aucune marque']),
        't3b-second-titre-mal-ecrit': ([entree(me, 21, bon + ' (voir « Équipe et dossiers du cabinet » et « Autres misions du cabinet »)')], '--partiel',
                                       ['le renvoi ajouté « voir « Équipe et dossiers du cabinet » et « Autres misions du cabinet » » ne se lit pas']),
        't4b-second-element-absent': ([entree(me, 21, bon + ' (voir `donnees-personnelles.md`, « Départ » et « Une phrase absente de ce fichier »)')], '',
                                      ['ne se lit pas dans .claude/rules/donnees-personnelles.md']),
        'mention-absente': ([entree(me, 21, bon + ' (voir `fichier-qui-n-existe-pas.md`)')], '',
                            ['`fichier-qui-n-existe-pas.md` est nommé mais n\'existe pas']),
        'bon-v1-suite': ([{'fichier': '.claude/rules/cabinets-suite.md', 'ligne': 'nouveau', 'avant': '',
                           'apres': '---\npaths:\n  - "app/**"\n---\n# Cabinets d\'expertise comptable, suite\n\n'
                                    '- Aucun dossier ne se crée à la main : un dossier naît seulement dans la transaction d\'un lien '
                                    '(voir « Équipe et dossiers du cabinet » et « Tables de la base, suite » ; voir `cabinets.md`) '
                                    '(décision de Claude, option recommandée).\n',
                           'raison': 'décision de Claude, option recommandée', 'questions': []}], '--partiel', ['AUCUNE ERREUR']),
        'bon-cabinets': (entrees_cabinets(), '--partiel', ['AUCUNE ERREUR']),
        'bon-fins': (entrees_fins(), '--partiel', ['AUCUNE ERREUR']),
        'question-e2': ([entree(me, 21, bon, questions=['E2'])], '', ['E2 cité, sans sa section dans questions-lot2.md']),
        'nouveau-sans-tableau': ([{'fichier': '.claude/rules/essai-suite.md', 'ligne': 'nouveau', 'avant': '',
                                   'apres': '---\npaths:\n  - "app/**"\n---\n# Essai, suite\n\n- Une règle.\n',
                                   'raison': 'essai', 'questions': []}], '', ['essai-suite.md n\'a pas sa ligne dans le tableau de CLAUDE.md']),
        'nouveau-sans-paths': ([{'fichier': '.claude/rules/essai-suite.md', 'ligne': 'nouveau', 'avant': '',
                                 'apres': '# Essai, suite\n\n- Une règle.\n', 'raison': 'essai', 'questions': []}], '',
                               ['doit commencer par un en-tête --- avec une clé « paths »']),
        'reste-ajoute': ([entree(me, 21, m21.replace('(client non lié, ou exercice', '(dossier non lié, ou exercice'))], '',
                         ['reste « non lié »']),
        'code-etude': ([entree(me, 21, bon + ' (K6, N3, E1)')], '', ['code de l\'étude dans le texte ajouté (« K6 »)',
                                                                     '(« N3 »)', '(« E1 »)']),
        'puce-changee': ([entree(me, 21, bon.lstrip(' -').strip())], '', ['retrait ou puce changés']),
        'mots-gardes': ([entree(eq, 76, ligne(eq, 76).replace('se garde cinq ans après la fin', 'dure cinq ans après la fin'))], '',
                        ['« se garde cinq ans après la fin » ne s\'y lit plus']),
        'renvoi-ajoute-casse': ([entree(me, 21, bon + ' (voir `cabinets.md`, « Une phrase qui n\'existe nulle part »)')], '',
                                ['le renvoi ajouté']),
        'lois-allonge': ([entree('.claude/rules/lois-a-relire.md', 3, ligne('.claude/rules/lois-a-relire.md', 3) + ' ajout')], '',
                         ['lois-a-relire.md ne prend rien de plus']),
        'fin-avec-avant': ([{'fichier': me, 'ligne': 'fin', 'avant': 'x', 'apres': '- Une règle.', 'raison': 'essai',
                             'questions': []}], '', ['« avant » doit être vide pour "fin"']),
        'je-vends': ([entree(me, 21, bon + ' « Je vends moi-même ici »')], '', ['reste « Je vends moi-même ici »']),
        'mois-offerts': ([entree(me, 21, bon + ' trois mois offerts')], '', ['reste « trois mois offerts »']),
        'tableau-mal': ([entree('CLAUDE.md', 48, '| Autre | `x.md` |\n| Encore | `y.md` |')], '',
                        ['garde la ligne actuelle en premier']),
    }
    attendus = {}
    for nom, (contenu, option, messages) in essais.items():
        with open(os.path.join(ESSAIS, nom + '.json'), 'w', encoding='utf-8') as fh:
            json.dump(contenu, fh, ensure_ascii=False, indent=1)
        attendus[nom] = {'option': option, 'messages': messages}
    with open(os.path.join(ESSAIS, 'attendus.json'), 'w', encoding='utf-8') as fh:
        json.dump(attendus, fh, ensure_ascii=False, indent=1)
    print(len(essais), 'essais écrits dans', ESSAIS)


if __name__ == '__main__':
    main(sys.argv[1:])
