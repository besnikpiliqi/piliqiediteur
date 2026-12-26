"""Essai de verif/porte-lot-w29.py sur un dessin simulé, sans toucher la maquette.

Trois entrées se « dessinent » par script dans un dossier superposé (essai/<cas>/ec) avec leur copie « avant »
(essai/<cas>/avant) : W29i-C4 (menu seul), W29f-C9 (texte de T3), W29d-C18 (index du module 1b).
- Le cas « juste » doit donner 0 problème en C, D et E.
- Chaque cas falsifié doit être refusé par le motif attendu : C (menu, case, lien, index, bande), E (images, rapport, marque
  de travail), variante figée changée (deux passages : le premier note les empreintes, le second change la variante),
  D (les seize pages retirées lues comme absentes, avec --absentes : documents qui les nomment encore, ou documents justes).
Les adresses e-mail fictives des pages copiées sont masquées (« adresse-masquee ») dans les copies de l'essai ; les fichiers
de chaque cas sont réécrits à chaque passage, jamais effacés.
Lancer : python3 -I -B essai_porte.py
"""
import json
import os
import re
import subprocess
import sys
import time

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
ICI = os.path.dirname(os.path.abspath(__file__)) + '/'
PORTE = W + 'verif/porte-lot-w29.py'
VERROU = W + 'verif/porte.lock'
ADRESSE = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+')
DOCS = ['images-module-2/TEXTES.md', 'images-module-1/LISEZMOI.md', 'images-module-1b/LISEZMOI.md', 'images-module-2/LISEZMOI.md']
RETIRES = [r['chemin'] for x in 'abcdefghij' for r in json.load(open(W + 'lots/W29%s.json' % x, encoding='utf-8'))['pages_a_retirer']]


def entree(lot, ident):
    d = json.load(open(W + 'lots/%s.json' % lot, encoding='utf-8'))
    return d, next(e for e in d['pages_a_corriger'] if e['id'] == ident)


def lit_masque(c):
    return ADRESSE.sub('adresse-masquee', open(EC + c, encoding='utf-8').read())


def ecrit(f, s):
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w', encoding='utf-8').write(s)


def ligne_changee(texte):
    return '<li><b class="marque marque--change">Changé</b> · %s</li>' % texte[len('Changé · '):]


def ajoute_ligne(s, texte):
    return re.sub(r'(<ul class="annotation__liste">)', r'\1' + ligne_changee(texte).replace('\\', '\\\\'), s, count=1)


def dessine_menu(s, apres_clients=False):
    m = re.search(r'<button class="ni"[^>]*>(?:(?!</button>).)*<span class="nl">Clients</span></button>', s, re.S)
    caisse = m.group(0).replace('"t":"clients"', '"t":"caisse"').replace('<span class="nl">Clients</span>', '<span class="nl">Caisse</span>')
    if apres_clients:
        return s[:m.end()] + caisse + s[m.end():]
    return s[:m.start()] + caisse + s[m.start():]


def dessine_t3(s):
    return re.sub(r'<li\b[^>]*>(?:(?!</li>|<li\b).)*Cochez « Je vends moi-même ici »(?:(?!</li>).)*</li>', '', s, count=1, flags=re.S)


def dessine_index_1b(s):
    return re.sub(r'\s*<a\b[^>]*href="[^"]*A-creation-etape-3\.html"[^>]*>(?:(?!</a>).)*</a>,?', '', s, count=1, flags=re.S)


_, C4 = entree('W29i', 'W29i-C4')
_, C9 = entree('W29f', 'W29f-C9')
FIGEE = next(fg for x in 'fcdgi' for e in json.load(open(W + 'lots/W29%s.json' % x, encoding='utf-8'))['pages_a_corriger'] for fg in e.get('figees', []))


def prepare(cas, falsif):
    base = ICI + cas + '/'
    for lot, ident in (('W29i', 'W29i-C4'), ('W29f', 'W29f-C9'), ('W29d', 'W29d-C18')):
        d, e = entree(lot, ident)
        c = e['chemin']
        s = lit_masque(c)
        ecrit(base + 'avant/' + d['copies_avant'] + c.replace('/', '__'), s)
        if ident == 'W29i-C4':
            s = dessine_menu(s, apres_clients=(falsif == 'caisse-mal-placee'))
            if falsif != 'sans-ligne-change':
                s = ajoute_ligne(s, e['ligne_changee_proposee'][0])
            if falsif == 'marque-de-travail':
                s = s.replace('<main', '<main class="ajout"', 1) if '<main' in s else s.replace('<body', '<body class="ajout"', 1)
        elif ident == 'W29f-C9':
            s = dessine_t3(s)
            s = ajoute_ligne(s, e['ligne_changee_proposee'][0])
            if falsif == 'case-dans-attribut':
                s = s.replace('<section', '<section aria-label="Je vends moi-même ici"', 1)
            if falsif == 'lien-retire':
                s = s.replace('</section>', '<a href="../images-module-2/L2-lien-vente.html">Votre étape</a></section>', 1)
        else:
            if falsif != 'index-non-corrige':
                s = dessine_index_1b(s)
            else:
                s = s.replace('</body>', '<!-- -->\n</body>', 1)
        page = base + 'ec/' + c
        ecrit(page, s)
        if not c.endswith('/index.html'):
            futur = time.time() + 10
            for v_ in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
                if falsif == 'images' and ident == 'W29f-C9' and v_ == 'sombre-390':
                    continue
                im = os.path.join(os.path.dirname(page), '%s-%s.webp' % (e['page'], v_))
                open(im, 'wb').close()
                quand = time.time() - 100 if (falsif == 'images' and ident == 'W29i-C4' and v_ == 'clair-1280') else futur
                os.utime(im, (quand, quand))
    for lot in ('W29i', 'W29f', 'W29d'):
        rap = {}
        if falsif == 'rapport-alerte' and lot == 'W29i':
            rap = {C4['page']: ['[light 1280] contraste insuffisant : texte du bouton « Caisse » sur le fond du menu']}
        ecrit(base + 'rapports/ECH-%s/rapport-cumule.json' % lot, json.dumps(rap, ensure_ascii=False))
    if falsif == 'figee-changee':
        ecrit(base + 'ec/' + FIGEE, lit_masque(FIGEE))
    if falsif in ('retraits-docs-anciens', 'retraits-docs-justes'):
        ecrit(base + 'absentes.txt', '\n'.join(RETIRES) + '\n')
    if falsif == 'retraits-docs-justes':
        for doc in DOCS:
            t = lit_masque(doc)
            for c in RETIRES:
                racine = re.sub(r'^images-(?:module-1|remises-p1-p2)-', '', os.path.basename(c)[:-5])
                t = re.sub(r'(?<![\w-])%s(?![\w-])' % re.escape(racine), 'ancienne-page', t)
            ecrit(base + 'ec/' + doc, t)
    return base


def lance(base, absentes=False):
    sortie = base + 'o-porte.txt'
    ecrit(sortie, '')
    cmd = ['flock', VERROU, sys.executable, '-I', PORTE, '--superpose', base + 'ec', '--avant', base + 'avant',
           '--rapports', base + 'rapports', '--sortie', sortie, '--empreintes', base + 'empreintes.json']
    if absentes:
        cmd += ['--absentes', base + 'absentes.txt']
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    texte = open(sortie, encoding='utf-8').read()
    if r.returncode not in (0, 1) or 'Traceback' in r.stderr or not texte:
        texte += '\nPORTE EN ÉCHEC : code %d\n%s' % (r.returncode, r.stderr[-2000:])
    return r.returncode, texte


def section(texte, k):
    m = re.search(r'^== %s\. [^\n]*?: (\d+) problème' % k, texte, re.M)
    return int(m.group(1)) if m else -1


def reste(texte, k):
    m = re.search(r'^== %s\. Reste [^\n]*?: (\d+) ' % k, texte, re.M)
    return int(m.group(1)) if m else -1


CAS = [
    ('juste', None, []),
    ('caisse-mal-placee', 'caisse-mal-placee', ['W29i-C4 : menu différent du menu cible', 'W29i-C4 : « Caisse » n’est pas en tête de « Ventes »']),
    ('case-dans-attribut', 'case-dans-attribut', ['W29f-C9 : « moi-même ici » reste dans le HTML']),
    ('lien-retire', 'lien-retire', ['W29f-C9 : lien vers la page retirée L2-lien-vente']),
    ('index-non-corrige', 'index-non-corrige', ['W29d-C18 : « A-creation-etape-1 A-creation-etape-3 A-creation-etape-4 » est encore sur la page',
                                                'W29d-C18 : lien vers la page retirée']),
    ('sans-ligne-change', 'sans-ligne-change', ['W29i-C4 : la bande n’a pas de nouvelle ligne « Changé »']),
    ('images', 'images', ['%s : image clair-1280 plus vieille que la page' % C4['page'], '%s : image absente sombre-390' % C9['page']]),
    ('rapport-alerte', 'rapport-alerte', ['%s : alerte [light 1280] contraste' % C4['page']]),
    ('marque-de-travail', 'marque-de-travail', ['%s : marque de travail à l’écran' % C4['page']]),
    ('figee-changee', 'figee-changee', ['la variante figée %s a changé' % FIGEE]),
    ('retraits-docs-anciens', 'retraits-docs-anciens', ['images-module-2/TEXTES.md : nomme encore la page retirée L2-lien-vente',
                                                        'images-module-1/LISEZMOI.md : nomme encore la page retirée B-cocher-je-vends',
                                                        'images-module-1b/LISEZMOI.md : nomme encore la page retirée A-creation-etape-3',
                                                        '== F. Reste à retirer (coordinateur) : 0 page(s)']),
    ('retraits-docs-justes', 'retraits-docs-justes', ['== F. Reste à retirer (coordinateur) : 0 page(s)']),
]
bilan = []
ok = True
for cas, falsif, attendus in CAS:
    base = prepare(cas, falsif)
    absentes = falsif in ('retraits-docs-anciens', 'retraits-docs-justes')
    if falsif == 'figee-changee':
        code0, texte0 = lance(base)
        premier = section(texte0, 'C') == 0 and 'PORTE EN ÉCHEC' not in texte0
        s = lit_masque(FIGEE).replace('</body>', '<p>changée</p></body>', 1)
        ecrit(base + 'ec/' + FIGEE, s)
        code, texte = lance(base)
    else:
        premier = True
        code, texte = lance(base, absentes)
    b, c, d_, e_ = section(texte, 'B'), section(texte, 'C'), section(texte, 'D'), section(texte, 'E')
    restants = [x for x in ('W29i-C4 ', 'W29f-C9 ', 'W29d-C18 ') if re.search(r'^   %s.*copie avant absente' % re.escape(x), texte, re.M)]
    sain = 'PORTE EN ÉCHEC' not in texte and premier and b == 0 and not restants
    if cas in ('juste', 'retraits-docs-justes'):
        bon = sain and c == 0 and d_ == 0 and e_ == 0 and all(a in texte for a in attendus)
        if cas == 'retraits-docs-justes':
            bon = bon and '(pas encore dessiné)' not in re.search(r'^== D\.[^\n]*', texte, re.M).group(0)
    else:
        bon = sain and all(a in texte for a in attendus)
    ok = ok and bon
    bilan.append('%-22s %s  B=%d C=%d D=%d E=%d F=%d code=%d%s' % (cas, 'OK ' if bon else 'ÉCHEC', b, c, d_, e_, reste(texte, 'F'), code,
                                                                  '' if bon else ' ; attendu : ' + ' | '.join(a for a in attendus if a not in texte) + ' ; restants : ' + ','.join(restants)))
    if not bon:
        bilan += ['    ' + l_ for l_ in texte.split('\n') if (l_.startswith('   ') and 'copie avant absente' not in l_ and 'decisions.json' not in l_
                                                                and '_reliure' not in l_ and '_global' not in l_) or 'PORTE EN ÉCHEC' in l_][:15]
open(ICI + 'bilan-essai.txt', 'w', encoding='utf-8').write('\n'.join(bilan) + '\n')
print('\n'.join(bilan))
sys.exit(0 if ok else 1)
