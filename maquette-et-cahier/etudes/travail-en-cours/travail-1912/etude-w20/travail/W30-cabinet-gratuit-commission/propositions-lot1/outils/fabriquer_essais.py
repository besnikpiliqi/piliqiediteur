"""Fabrique les essais de controle.py : essai-complet.json, qui doit passer, et un faux JSON par défaut planté, qui doit échouer.

Usage : python3 -I fabriquer_essais.py [--depot CHEMIN]
Écrit dans essais/ (à côté de ce fichier). essai-complet.json part de sa version d'origine (essai-complet.origine.json,
gardée à la première fabrication) et y ajoute une entrée ESSAI pour chaque ligne du dépôt qui garde un reste de
l'abonnement à part du cabinet (« page dédiée », « abonnement à part », « ne fixe pas sa place comprise »), changée par
simple substitution, et une entrée juste à marques séparées (décision P de l'éditeur et partie de Claude) qui ne doit pas
être refusée : ce ne sont pas des propositions, seulement de quoi isoler chaque défaut planté.
Un faux JSON = essai-complet.json + un seul défaut. L'identifiant de modèle d'IA ne s'écrit dans aucun fichier :
essayer.py le construit au moment de l'essai et le passe sur l'entrée standard.
"""
import copy
import json
import os
import re
import shutil
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
ESSAIS = os.path.join(ICI, 'essais')
DEPOT = '/home/user/piliqiediteur'
if len(sys.argv) >= 3 and sys.argv[1] == '--depot':
    DEPOT = sys.argv[2]

ORIGINE = os.path.join(ESSAIS, 'essai-complet.origine.json')
COMPLET = os.path.join(ESSAIS, 'essai-complet.json')
if not os.path.exists(ORIGINE):
    shutil.copyfile(COMPLET, ORIGINE)
with open(ORIGINE, encoding='utf-8') as fh:
    base = json.load(fh)

SUBSTITUTIONS = [
    ("la page dédiée de l'abonnement d'un cabinet d'expertise comptable ne fixe pas ce qu'il prend", "la gratuité d'un cabinet d'expertise comptable ne fixe pas ce qu'il prend"),
    ("a son abonnement à part, qui suit sa page dédiée", "est gratuit"),
    ("dont l'abonnement est à part", "gratuit"),
    ("a son abonnement à part", "est gratuit"),
    ("tant que son abonnement ne fixe pas sa place comprise", "sans limite"),
    ("suivant sa page dédiée", "gratuit"),
    ("suit sa page dédiée", "est gratuit"),
    ("selon sa page dédiée", "gratuitement"),
    ("ce que dit sa page dédiée", "ce que dit sa gratuité"),
    ("ce que dira sa page dédiée", "ses commissions"),
    ("page dédiée", "gratuité"),
]
RESTE = re.compile(r'page dédiée|abonnement (?:est )?à part|ne fixe pas sa place comprise')


def lignes_de(rel):
    with open(os.path.join(DEPOT, rel), encoding='utf-8') as fh:
        return fh.read().split('\n')


deja = {(e['fichier'], e['ligne']) for e in base}
fichiers = ['CLAUDE.md', '.claude/feuille-de-route.md'] + sorted(
    '.claude/rules/' + n for n in os.listdir(os.path.join(DEPOT, '.claude', 'rules')) if n.endswith('.md'))
complet = list(base)
for rel in fichiers:
    for n, ligne in enumerate(lignes_de(rel), 1):
        if not RESTE.search(ligne) or (rel, n) in deja:
            continue
        apres = ligne
        for vieux, neuf in SUBSTITUTIONS:
            apres = apres.replace(vieux, neuf)
        assert not RESTE.search(apres), (rel, n)
        complet.append({'fichier': rel, 'ligne': n, 'avant': ligne, 'apres': apres,
                        'raison': f'ESSAI de l\'outil, pas une proposition : reste de l\'abonnement à part ôté ({rel}:{n})',
                        'questions': []})

# Entrée juste à marques séparées, dont la raison cite une décision P : le contrôle des marques ne doit pas la refuser
l36 = lignes_de('.claude/rules/abonnements.md')[35]
complet.append({'fichier': '.claude/rules/abonnements.md', 'ligne': 36, 'avant': l36,
                'apres': l36 + ' Il lit aussi les factures des commissions (factures des commissions : décision de l\'éditeur ; '
                         'le reste : décision de Claude, option recommandée).',
                'raison': 'ESSAI de l\'outil, pas une proposition : marques séparées sur une décision P2', 'questions': []})


def ecrire(nom, donnees):
    with open(os.path.join(ESSAIS, nom), 'w', encoding='utf-8') as fh:
        json.dump(donnees, fh, ensure_ascii=False, indent=1)
        fh.write('\n')


ecrire('essai-complet.json', complet)


def trouver(donnees, fichier, ligne):
    for e in donnees:
        if e['fichier'] == fichier and e['ligne'] == ligne:
            return e
    raise KeyError((fichier, ligne))


def ligne_du_depot(rel, n):
    return lignes_de(rel)[n - 1]


faux = {}

# 1. paths vide
d = copy.deepcopy(complet)
e = trouver(d, '.claude/rules/commission-paiement-en-ligne.md', 'nouveau')
e['apres'] = re.sub(r'^---\npaths:\n(?:[ \t]+-.*\n)+---\n', '---\npaths:\n---\n', e['apres'])
faux['faux-01-paths-vide.json'] = d

# 2. date de décision
d = copy.deepcopy(complet)
e = trouver(d, '.claude/rules/abonnements-formules.md', 19)
e['apres'] = e['apres'] + ' Décision de l\'éditeur du 24/12.'
faux['faux-02-date-de-decision.json'] = d

# 3. citation de l'éditeur
d = copy.deepcopy(complet)
e = trouver(d, '.claude/rules/abonnements-formules.md', 19)
e['apres'] = e['apres'] + ' Le comptable peut mettre autant de document mais le client paie.'
faux['faux-03-citation-editeur.json'] = d

# 4. entrée « fin » dans lois-a-relire.md
d = copy.deepcopy(complet)
d.append({'fichier': '.claude/rules/lois-a-relire.md', 'ligne': 'fin', 'avant': '',
          'apres': '- **W30-9** · essai d\'une entrée ajoutée au mauvais fichier.', 'raison': 'ESSAI : fin dans lois-a-relire.md', 'questions': []})
faux['faux-04-fin-lois-a-relire.json'] = d

# 5. entrée de lois-a-relire.md remplacée par « déplacé »
lois = lignes_de('.claude/rules/lois-a-relire.md')
n_w221 = next(i for i, l in enumerate(lois, 1) if l.startswith('- **W22-1**'))
d = copy.deepcopy(complet)
d.append({'fichier': '.claude/rules/lois-a-relire.md', 'ligne': n_w221, 'avant': lois[n_w221 - 1],
          'apres': '- (déplacé dans lois-a-relire-suite.md)', 'raison': 'ESSAI : entrée déplacée', 'questions': []})
faux['faux-05-loi-deplacee.json'] = d

# 6. ligne du tableau en fin de CLAUDE.md, hors du tableau
d = copy.deepcopy(complet)
e84 = trouver(d, 'CLAUDE.md', 84)
nouvelle_ligne = e84['apres'].split('\n')[1]
d.remove(e84)
d.append({'fichier': 'CLAUDE.md', 'ligne': 'fin', 'avant': '', 'apres': nouvelle_ligne,
          'raison': 'ESSAI : ligne du tableau en fin de fichier', 'questions': []})
faux['faux-06-tableau-en-fin.json'] = d

# 7. « apres » identique à « avant »
d = copy.deepcopy(complet)
l37 = ligne_du_depot('.claude/rules/abonnements.md', 37)
d.append({'fichier': '.claude/rules/abonnements.md', 'ligne': 37, 'avant': l37, 'apres': l37,
          'raison': 'ESSAI : rien ne change', 'questions': []})
faux['faux-07-apres-egal-avant.json'] = d

# 8. « Paiement par lien » (vingt euros)
d = copy.deepcopy(complet)
e = trouver(d, '.claude/rules/abonnements-formules.md', 19)
e['apres'] = e['apres'].replace('« TVA en temps réel », 8 €', '« Paiement par lien » (vingt euros) ; « TVA en temps réel », 8 €', 1)
assert 'vingt euros' in e['apres']
faux['faux-08-vingt-euros.json'] = d

# 9. « neuf fonctions » hors de CLAUDE.md
d = copy.deepcopy(complet)
e = trouver(d, '.claude/rules/abonnements-formules.md', 44)
e['apres'] = e['apres'] + ' Les neuf fonctions restent lisibles.'
faux['faux-09-neuf-fonctions.json'] = d

# 10. identifiant de modèle d'IA : construit par essayer.py, jamais écrit

# 11. marque de Claude sur une décision P
d = copy.deepcopy(complet)
l37 = ligne_du_depot('.claude/rules/abonnements.md', 37)
assert l37.endswith(';')
d.append({'fichier': '.claude/rules/abonnements.md', 'ligne': 37, 'avant': l37,
          'apres': l37[:-1] + 'et la commission de chaque paiement en ligne (décision de Claude, option recommandée) ;',
          'raison': 'ESSAI : P2, commission de l\'éditeur marquée de Claude', 'questions': []})
faux['faux-11-marque-sur-P.json'] = d

# 12. QW30-9 cité dans la raison seulement
d = copy.deepcopy(complet)
e = trouver(d, '.claude/rules/abonnements-formules.md', 44)
e['raison'] = e['raison'] + ' ; voir QW30-9'
faux['faux-12-question-absente.json'] = d

# 13. « page dédiée » laissée
d = copy.deepcopy(complet)
d.remove(trouver(d, '.claude/rules/abonnements.md', 28))
faux['faux-13-page-dediee.json'] = d

# 14. « abonnement à part » laissé
d = copy.deepcopy(complet)
d.remove(trouver(d, '.claude/rules/cabinets.md', 35))
faux['faux-14-abonnement-a-part.json'] = d

# 15. code de l'étude dans le texte
d = copy.deepcopy(complet)
e = trouver(d, '.claude/rules/abonnements-formules.md', 44)
e['apres'] = e['apres'] + ' (K8)'
faux['faux-15-code-etude.json'] = d

for nom, donnees in faux.items():
    ecrire(nom, donnees)
print(f'essai-complet.json : {len(complet)} entrées ({len(complet) - len(base)} ajoutées, dont une à marques séparées) ; {len(faux)} faux JSON')
