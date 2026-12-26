"""Deux usages.

1. appliquer-plan.py <cahier/5-plan-de-construction.md> <etude-w16/plan-a-ajouter.md> : applique les ajouts au plan de
construction, comme etude-w15/verif/appliquer-plan.py. Chaque ajout « ## n. … » donne sa zone (`#### Lnn ·`, du titre au
titre `#### ` suivant, ou tout le plan), puis deux blocs de code : le texte à remplacer, qui doit se trouver une seule fois
dans la zone, et son remplacement. Les ajouts s'appliquent dans leur ordre ; au moindre ancrage absent ou en double, rien
n'est écrit.

2. appliquer-plan.py W16<x> [--base <rév>] [--sortie <dossier>] : essai de la porte. Écrit, dans etude-w16/verif/essai-<lot>/ (ou --sortie) (calque de EC, hors de
la maquette), chaque page du lot telle que le plan la demande, faite d'office depuis la base : remplacements de HTML et de
texte, retraits, ajouts (un paragraphe en fin de <main> quand un texte manque), lignes de bande, titre d'une page nouvelle,
puis les copies depuis leur source. Sert à lancer la porte avec --dans et --sans-images : elle doit dire 0 problème si
elle lit bien le plan (essai positif) ; un changement que l'essai ne sait pas faire se dit à l'écran.
Ne touche jamais la maquette. Python : python3 -I.
"""
import html as H
import json
import os
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
DEPOT = R + 'maquette'
PREF = 'maquette-et-cahier/en-cours/'
PLAN_F = R + 'etude-w16/plan.json'
BANDE_RE = re.compile(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', re.S)


def base(rel, rev):
    r = subprocess.run(['git', '-C', DEPOT, 'show', rev + ':' + PREF + rel], capture_output=True)
    return r.stdout.decode('utf-8') if r.returncode == 0 else None


def hors_bande_remplace(t, fn):
    m = BANDE_RE.search(t)
    if not m:
        return fn(t)
    return fn(t[:m.start()]) + m.group(0) + fn(t[m.end():])


def variantes_texte(a):
    return [a, a.replace('’', '&rsquo;'), a.replace('’', "'"), H.escape(a, quote=False), H.escape(a, quote=False).replace('’', "'")]


def inserer(t, morceau):
    i = t.rfind('</main>')
    if i < 0:
        i = t.rfind('</body>')
    return t[:i] + morceau + t[i:]


def appliquer(t, d, notes, rel):
    for v in d['verifs']:
        k = v[0]
        if k == 'html':
            t = hors_bande_remplace(t, lambda s, a=v[1], b=v[2]: s.replace(a, b))
        elif k == 'html_retire':
            t = hors_bande_remplace(t, lambda s, a=v[1]: s.replace(a, ''))
        elif k == 'html_ajout':
            if v[1] not in BANDE_RE.sub(' ', t):
                t = inserer(t, v[1] + ('>' if v[1].endswith('"') else ''))
        elif k in ('texte', 'retire'):
            avant = v[1] if k == 'texte' else None
            for a in ([v[1]] if k == 'texte' else v[1]):
                fait = False
                for x in variantes_texte(a):
                    if x in BANDE_RE.sub(' ', t):
                        t = hors_bande_remplace(t, lambda s, x=x, b=(v[2] if k == 'texte' else ''): s.replace(x, b))
                        fait = True
                        break
                if not fait:
                    notes.append('%s : « %s » pas trouvé tel quel dans le HTML (texte coupé par des balises ?)' % (rel, a[:70]))
            if k == 'texte' and avant is not None and v[2] not in visible(t):
                t = inserer(t, '<p>%s</p>' % H.escape(v[2], quote=False))
        elif k == 'ajout':
            if v[1] not in visible(t):
                t = inserer(t, '<p>%s</p>' % H.escape(v[1], quote=False))
    return t


def visible(t):
    t = BANDE_RE.sub(' ', t)
    t = re.sub(r'<head\b.*?</head>', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style|svg|template|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = H.unescape(t).replace('\u00a0', ' ').replace('\u202f', ' ').replace("'", '’')
    return re.sub(r'\s+', ' ', t).strip()


def bande(t, lignes, vider):
    m = BANDE_RE.search(t)
    a = m.group(0)
    u = re.search(r'(<ul\b[^>]*>)(.*?)(</ul>)', a, re.S)
    corps = '' if vider else u.group(2).rstrip()
    a2 = a[:u.start(2)] + corps + ''.join(lignes) + a[u.end(2):]
    return t[:m.start()] + a2 + t[m.end():]


def main():
    lot = next((x for x in sys.argv[1:] if re.fullmatch(r'W16[a-h]', x)), None)
    rev = sys.argv[sys.argv.index('--base') + 1] if '--base' in sys.argv else 'HEAD'
    plan = json.load(open(PLAN_F, encoding='utf-8'))
    pages = plan['lots'][lot]['pages']
    sortie = os.path.abspath(sys.argv[sys.argv.index('--sortie') + 1]) + '/' if '--sortie' in sys.argv else R + 'etude-w16/verif/essai-%s/' % lot
    notes = []
    faits = {}
    for rel, d in sorted(pages.items()):
        if d['facon'] == 'copie':
            continue
        t = base(d.get('texte_base_de') or rel, rev)
        t = appliquer(t, d, notes, rel)
        if d['facon'] in ('nouveau', 'ajout-a-part'):
            t = re.sub(r'<title>.*?</title>', lambda _: '<title>%s</title>' % H.escape(d['titre'], quote=False), t, count=1, flags=re.S)
            t = bande(t, d['bande'], True)
        elif d['facon'] != 'galerie':
            t = bande(t, d['bande'], False)
        faits[rel] = t
    for rel, d in sorted(pages.items()):
        if d['facon'] != 'copie':
            continue
        vieux = base(rel, rev)
        src = faits[d['source']]
        m = BANDE_RE.search(vieux)
        neuf = BANDE_RE.sub(lambda _: bande(m.group(0), d['bande'], False), src, count=1)
        tv = re.search(r'<title>.*?</title>', vieux, re.S)
        if tv:
            neuf = re.sub(r'<title>.*?</title>', lambda _: tv.group(0), neuf, count=1, flags=re.S)
        mv = re.search(r'<meta\b[^>]*name="description"[^>]*>', vieux)
        if mv:
            neuf = re.sub(r'<meta\b[^>]*name="description"[^>]*>', lambda _: mv.group(0), neuf, count=1)
        faits[rel] = neuf
    for rel, t in faits.items():
        os.makedirs(os.path.dirname(sortie + rel), exist_ok=True)
        open(sortie + rel, 'w', encoding='utf-8').write(t)
    print('%s : %d pages écrites dans %s' % (lot, len(faits), sortie))
    for n in notes:
        print('  essai : ' + n)


def appliquer_au_plan(P, A):
    s = open(P, encoding='utf-8').read()
    a = open(A, encoding='utf-8').read()
    sections = re.split(r'\n(?=## \d+\. )', a)
    ajouts = []
    for sec in sections[1:]:
        m = re.match(r'## (\d+)\. ', sec)
        num = int(m.group(1))
        z = re.search(r'\nZone : (?:`#### (L\d+) ·`|(tout le plan))\n', sec)
        assert z, 'ajout %d : zone illisible' % num
        blocs = re.findall(r'```\n(.*?)\n```', sec, re.S)
        assert len(blocs) == 2, 'ajout %d : %d blocs au lieu de 2' % (num, len(blocs))
        ajouts.append((num, z.group(1), blocs[0], blocs[1]))
    attendu = re.search(r'\n(\d+) ajouts\.\n', a)
    assert attendu and int(attendu.group(1)) == len(ajouts), (attendu and attendu.group(1), len(ajouts))
    assert [n for n, *_ in ajouts] == list(range(1, len(ajouts) + 1)), 'numéros des ajouts'

    def zone(lot):
        if lot is None:
            return 0, len(s)
        i = s.find('\n#### %s ·' % lot)
        assert i != -1, 'zone %s absente' % lot
        assert s.find('\n#### %s ·' % lot, i + 1) == -1, 'zone %s en double' % lot
        j = s.find('\n#### ', i + 1)
        return i, (j if j != -1 else len(s))

    for num, lot, vieux, neuf in ajouts:
        i, j = zone(lot)
        k = s.find(vieux, i)
        assert k != -1 and k + len(vieux) <= j, 'ajout %d (%s) : ancrage absent de la zone : %s' % (num, lot, vieux[:90])
        k2 = s.find(vieux, k + 1)
        assert k2 == -1 or k2 + len(vieux) > j, 'ajout %d (%s) : ancrage en double dans la zone : %s' % (num, lot, vieux[:90])
        assert neuf != vieux, 'ajout %d : rien ne change' % num
        s = s[:k] + neuf + s[k + len(vieux):]
    open(P, 'w', encoding='utf-8').write(s)
    print('ok', len(ajouts), 'ajouts,', len(s), 'caractères')


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1].endswith('.md') and sys.argv[2].endswith('.md'):
        appliquer_au_plan(sys.argv[1], sys.argv[2])
    else:
        main()
