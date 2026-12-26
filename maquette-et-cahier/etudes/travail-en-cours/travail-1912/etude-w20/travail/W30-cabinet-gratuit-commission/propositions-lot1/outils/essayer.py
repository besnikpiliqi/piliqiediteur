"""Essais de controle.py : chaque essai dit le code de sortie attendu et ce que doit dire chaque erreur.

Usage : python3 -I essayer.py
Un faux JSON doit échouer (code 1) et chacune de ses erreurs doit être celle du défaut planté : aucune autre erreur
ne s'y mêle. L'identifiant de modèle d'IA se construit ici, au moment de l'essai, et passe par l'entrée standard :
il ne s'écrit dans aucun fichier.
Affiche une ligne par essai et « TOUS LES ESSAIS PASSENT » ou le nombre d'essais en échec ; code de sortie 0 ou 1.
"""
import json
import os
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
ESSAIS = os.path.join(ICI, 'essais')
CONTROLE = os.path.join(ICI, 'controle.py')


def lancer(args, entree=None):
    p = subprocess.run([sys.executable, '-I', CONTROLE] + args, input=entree, capture_output=True, text=True, cwd=ICI)
    sortie = p.stdout + p.stderr
    erreurs = []
    dans = False
    for ligne in sortie.split('\n'):
        if ligne.startswith('ERREURS ('):
            dans = True
            continue
        if dans and ligne.startswith('- '):
            erreurs.append(ligne[2:])
    return p.returncode, sortie, erreurs


resultats = []


def essai(nom, args, code_attendu, motifs=None, entree=None, aucune_erreur=False):
    code, sortie, erreurs = lancer(args, entree)
    ok = code == code_attendu
    detail = f'code {code}'
    if aucune_erreur:
        ok = ok and 'AUCUNE ERREUR' in sortie
    if motifs is not None:
        hors = [e for e in erreurs if not any(m in e for m in motifs)]
        manquants = [m for m in motifs if not any(m in e for e in erreurs)]
        ok = ok and bool(erreurs) and not hors and not manquants
        detail += f', {len(erreurs)} erreur(s)'
        if hors:
            detail += f' ; erreur étrangère au défaut : « {hors[0][:140]} »'
        if manquants:
            detail += f' ; message attendu absent : « {manquants[0]} »'
    resultats.append(ok)
    print(('OK    ' if ok else 'ÉCHEC ') + f'{nom} : {detail}')
    if not ok and motifs is None:
        print('      ' + sortie.strip().replace('\n', '\n      ')[:1500])


def e(nom):
    return os.path.join(ESSAIS, nom)


# Essais qui doivent passer, ou dont le résultat est connu
essai('JSON vide, contrôle partiel', ['--partiel', e('vide.json')], 0, aucune_erreur=True)
code, sortie, erreurs = lancer([e('vide.json')])
restes = all(('reste' in x) for x in erreurs)
resultats.append(code == 1 and restes and bool(erreurs))
print(('OK    ' if resultats[-1] else 'ÉCHEC ') + f'JSON vide, contrôle final : code {code}, {len(erreurs)} reste(s) du dépôt à changer, aucune autre erreur')
essai('essai-complet.json (toutes les corrections, sans défaut)', [e('essai-complet.json')], 0, aucune_erreur=True)
essai('essai-erreurs.json (onze défauts d\'origine)', [e('essai-erreurs.json')], 1)

# Un faux JSON par défaut planté : seules ses erreurs, toutes attendues
FAUX = [
    ('faux-01-paths-vide.json', ['ne liste aucun chemin']),
    ('faux-02-date-de-decision.json', ['date de décision']),
    ('faux-03-citation-editeur.json', ['citation de l\'éditeur']),
    ('faux-04-fin-lois-a-relire.json', ['lois-a-relire-suite.md']),
    ('faux-05-loi-deplacee.json', ['jamais ne se déplace', 'a disparu']),
    ('faux-06-tableau-en-fin.json', ['ne s\'ajoute pas en fin de CLAUDE.md', 'n\'a pas sa ligne dans le tableau']),
    ('faux-07-apres-egal-avant.json', ['identique à « avant »']),
    ('faux-08-vingt-euros.json', ['à 20 € ou à vingt euros']),
    ('faux-09-neuf-fonctions.json', ['« neuf fonctions » reste']),
    ('faux-11-marque-sur-P.json', ['sans « décision de l\'éditeur »']),
    ('faux-12-question-absente.json', ['QW30-9 cité, sans sa question']),
    ('faux-13-page-dediee.json', ['abonnements.md:28 : reste « page dédiée »']),
    ('faux-14-abonnement-a-part.json', ['cabinets.md:35 : reste « abonnement à part »']),
    ('faux-15-code-etude.json', ['code de l\'étude']),
]
for nom, motifs in FAUX:
    essai(nom, [e(nom)], 1, motifs)

# Défaut 10 : identifiants de modèle d'IA de plusieurs formes, construits ici, passés sur l'entrée standard
with open(e('essai-complet.json'), encoding='utf-8') as fh:
    complet = json.load(fh)
FORMES = [
    'cla' + 'ude-' + 'son' + 'net-' + '4',
    'Cla' + 'ude ' + 'Op' + 'us ' + '5',
    'cla' + 'ude-' + '3-' + '5-' + 'hai' + 'ku',
    'an' + 'thropic.' + 'cla' + 'ude-v2',
    'g' + 'pt-' + '4o',
    'o' + '3-' + 'mini',
    'gem' + 'ini-' + '1.5-pro',
    'lla' + 'ma-' + '3',
]
for i, forme in enumerate(FORMES, 1):
    d = json.loads(json.dumps(complet))
    for x in d:
        if x['fichier'] == '.claude/rules/abonnements-formules.md' and x['ligne'] == 44:
            x['raison'] = x['raison'] + ' ; relu par ' + forme
    essai(f'faux-10 identifiant de modèle, forme {i} (construite, jamais écrite)', ['-'], 1,
          ['identifiant de modèle d\'IA'], entree=json.dumps(d, ensure_ascii=False))

echecs = resultats.count(False)
print('TOUS LES ESSAIS PASSENT' if not echecs else f'{echecs} ESSAI(S) EN ÉCHEC', f'({len(resultats)} essais)')
sys.exit(0 if not echecs else 1)
