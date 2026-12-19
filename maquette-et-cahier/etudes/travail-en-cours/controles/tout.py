"""Lance tous les contrôles et écrit resultats/<date>/<sorte>.json et un résumé (resume.json, resume.md).

Usage : python3 -I tout.py [--commit 4f55a495] [--date AAAA-MM-JJ] [--sans-pages] [--sans-registre]

Ordre : pages.py (pages suivies), registre.py (registre et conflits), puis chaque contrôle c-<sorte>.py, chacun avec le même commit
(ou le dossier de travail sans --commit) : les dix contrôles de départ, puis les neuf venus de l'étude V et c-contraste.py (15/12/2026). --sans-pages et --sans-registre reprennent pages-suivies.json et registre.json tels quels.
"""
import collections
import datetime
import json
import os
import subprocess
import sys
import time

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import commun as c  # noqa: E402

CONTROLES = [
    ('documents', 'c-documents.py', 'un numéro a partout un seul type, une date, un client, un montant et un état possible ; forme et série des numéros'),
    ('personnes', 'c-personnes.py', 'nom, initiales, rôle par société et par dossier ; piles d’avatars et équipe du registre'),
    ('dossiers', 'c-dossiers.py', 'client, missions (paie), honoraires et DSN d’un dossier ; ce que la société dit de sa paie'),
    ('compteurs', 'c-compteurs.py', 'pagination, onglets et lignes montrées des listes entières'),
    ('calculs', 'c-calculs.py', 'HT + TVA = TTC, TVA d’une ligne, quantité × prix, totaux de colonne, écritures équilibrées'),
    ('ordre', 'c-ordre.py', 'listes rangées par date, numéros d’une série croissant avec les dates, rang des Z'),
    ('etats', 'c-etats.py', 'pastille de chaque état, même couleur pour un même état'),
    ('identifiants', 'c-identifiants.py', 'graphie des noms, clés des SIREN, SIRET, TVA, IBAN, EAN, numéros du registre, sélecteur du menu'),
    ('dates', 'c-dates.py', 'dates qui existent, jour de la semaine, échéance après émission, faits passés après le 03/12/2027, documents avant la validation'),
    ('etablissements', 'c-etablissements.py', 'un établissement nommé avec sa société, et son code, sont de cette société ; une page d’une entreprise ne montre que ses établissements (QM100)'),
    # contrôles venus de l'étude V (branchés le 15/12/2026), et le contrôle du contraste de la palette (QM101)
    ('totaux', 'c-totaux.py', 'pied, tuile ou total d’une liste égal à la somme ou au nombre de ses lignes'),
    ('ordre-annonce', 'c-ordre-annonce.py', 'liste datée rangée dans l’ordre qu’elle annonce'),
    ('par-page', 'c-par-page.py', 'journal pas plus long que son « par page »'),
    ('cellule-etat', 'c-cellule-etat.py', 'mot d’état d’une cellule dans sa pastille'),
    ('filtre-couleur', 'c-filtre-couleur.py', 'filtre ou tuile de la couleur de son état'),
    ('stripe', 'c-stripe.py', 'Stripe nommé comme les règles le nomment'),
    ('dates-calculees', 'c-dates-calculees.py', 'date calculée qui suit sa date de départ'),
    ('bande-ecran', 'c-bande-ecran.py', 'ligne de bande « avant → après » que l’écran montre'),
    ('api', 'c-api.py', 'ni API ni jeton à l’écran (API non acceptée)'),
    ('contraste', 'c-contraste.py', 'palette des pastilles, boutons, liens, filtres et « Parcourir » au contraste AA, en clair et en sombre'),
]


# Site public (EC/site-public/) : contrôlé à part, compté sous « site public », jamais dans un lot de la maquette. Les contrôles
# « personnes » et « dossiers » ne s'y appliquent pas (LISEZMOI, « Site public »).
SITE_PUBLIC = ['documents', 'compteurs', 'calculs', 'ordre', 'etats', 'identifiants', 'dates', 'etablissements']


def arg(nom, defaut=None):
    for i, a in enumerate(sys.argv):
        if a == nom and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return defaut


def lancer(script, extra):
    t0 = time.time()
    cmd = [sys.executable, '-I', os.path.join(ICI, script)] + extra
    r = subprocess.run(cmd, cwd=ICI, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit('échec de %s :\n%s\n%s' % (script, r.stdout[-2000:], r.stderr[-4000:]))
    return round(time.time() - t0, 1), r.stdout.strip()


def main():
    commit = arg('--commit')
    date = arg('--date', datetime.date.today().isoformat())
    base = ['--commit', commit] if commit else []
    dossier = os.path.join(ICI, 'resultats', date)
    os.makedirs(dossier, exist_ok=True)
    durees = {}
    if '--sans-pages' not in sys.argv:
        durees['pages.py'], _ = lancer('pages.py', base)
    if '--sans-registre' not in sys.argv:
        durees['registre.py'], _ = lancer('registre.py', base)
    ps = c.pages_suivies(commit)
    reg = c.lire_json(os.path.join(ICI, 'registre.json'))
    resume = {'commit': commit or 'dossier de travail', 'date': date,
              'pages': {'en_tout': ps['nombre_pages'], 'suivies': ps['nombre_suivies'], 'ecartees': ps['nombre_ecartees'],
                        'ecartees_par_raison': ps['ecartees_par_raison'], 'groupes_de_copies': len(ps.get('groupes_de_copies', [])),
                        'candidats_sans_preuve': len(ps.get('candidats_sans_preuve', []))},
              'registre': {k: len(v) for k, v in reg.items() if isinstance(v, dict)},
              'conflits': [], 'controles': []}
    with open(os.path.join(ICI, 'conflits.md'), encoding='utf-8') as f:
        resume['conflits'] = [l[3:].strip() for l in f if l.startswith('## ')]
    for sorte, script, couvre in CONTROLES:
        sortie = os.path.join(dossier, sorte + '.json')
        durees[script], _ = lancer(script, base + ['--sortie', sortie])
        r = c.lire_json(sortie)
        resume['controles'].append({'sorte': sorte, 'script': script, 'couvre': couvre, 'erreurs': r['nombre'],
                                    'couvertes_par_exception': len(r['couvertes_par_exception']),
                                    'par_genre': dict(collections.Counter(e.get('genre', '') for e in r['erreurs']).most_common()),
                                    'pages_touchees': len({e['page'] for e in r['erreurs']}), 'notes': len(r.get('notes', []))})
    resume['erreurs_en_tout'] = sum(x['erreurs'] for x in resume['controles'])
    # site public, à part
    resume['site_public'] = {'pages': len(c.pages_du_site_public(commit)), 'controles': []}
    os.makedirs(os.path.join(dossier, 'site-public'), exist_ok=True)
    for sorte, script, couvre in CONTROLES:
        if sorte not in SITE_PUBLIC:
            continue
        sortie = os.path.join(dossier, 'site-public', sorte + '.json')
        durees[script + ' (site public)'], _ = lancer(script, base + ['--site-public', '--sortie', sortie])
        r = c.lire_json(sortie)
        resume['site_public']['controles'].append({'sorte': sorte, 'erreurs': r['nombre'], 'couvertes_par_exception': len(r['couvertes_par_exception']),
                                                   'par_genre': dict(collections.Counter(e.get('genre', '') for e in r['erreurs']).most_common()),
                                                   'pages_touchees': len({e['page'] for e in r['erreurs']})})
    resume['site_public']['erreurs_en_tout'] = sum(x['erreurs'] for x in resume['site_public']['controles'])
    resume['durees_s'] = durees
    c.ecrire_json(os.path.join(dossier, 'resume.json'), resume)
    L = ['# Résumé des contrôles', '', 'Commit : `%s` · lancé le %s · fichiers : `resultats/%s/<sorte>.json`.' % (resume['commit'], date, date), '',
         '## Pages', '', '- %d pages, %d suivies, %d écartées : %s.' % (resume['pages']['en_tout'], resume['pages']['suivies'], resume['pages']['ecartees'],
                                                                         ', '.join('%s %d' % kv for kv in resume['pages']['ecartees_par_raison'].items())), '',
         '## Erreurs par contrôle', '', '| Contrôle | Erreurs | Pages touchées | Couvertes par une exception | Par genre |', '|---|---:|---:|---:|---|']
    for x in resume['controles']:
        L.append('| %s | %d | %d | %d | %s |' % (x['sorte'], x['erreurs'], x['pages_touchees'], x['couvertes_par_exception'],
                                                ', '.join('%s %d' % kv for kv in x['par_genre'].items())))
    L += ['| **en tout** | **%d** | | | |' % resume['erreurs_en_tout'], '']
    L += ['## Site public (à part, hors lots)', '', '%d pages de `EC/site-public/` ; « personnes » et « dossiers » ne s’y appliquent pas (LISEZMOI). Fichiers : `resultats/%s/site-public/<sorte>.json`.' % (resume['site_public']['pages'], date), '',
          '| Contrôle | Erreurs | Pages touchées | Couvertes par une exception | Par genre |', '|---|---:|---:|---:|---|']
    for x in resume['site_public']['controles']:
        L.append('| %s | %d | %d | %d | %s |' % (x['sorte'], x['erreurs'], x['pages_touchees'], x['couvertes_par_exception'],
                                                ', '.join('%s %d' % kv for kv in x['par_genre'].items())))
    L += ['| **en tout** | **%d** | | | |' % resume['site_public']['erreurs_en_tout'], '', '## Conflits du registre (`conflits.md`)', '']
    L += ['- %s' % x for x in resume['conflits']]
    L += ['', 'Registre : ' + ', '.join('%s %d' % kv for kv in resume['registre'].items()) + '.', '']
    with open(os.path.join(dossier, 'resume.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L))
    print('\n'.join(L))


if __name__ == '__main__':
    main()
