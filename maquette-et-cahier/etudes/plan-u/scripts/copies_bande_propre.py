"""Refait les copies à bande propre d'un lot (etude-u/copies-a-bande-propre.json).

Usage : python3 -I copies_bande_propre.py U9 [--essai]
Pour chaque copie du lot : HTML de sa source tel qu'il est aujourd'hui (écran corrigé), dont la bande
(<aside class="annotation">) est remplacée par la bande de la copie au commit 0d41c96e, ses <li> tels quels,
suivis des <li> nouveaux de la source (ceux d'après les lignes de la source au commit de base) ; la balise
<meta name="description"> reste celle de la copie au commit de base. L'ancien fichier est gardé dans
u<n>/copies-avant-bande/. Les quatre images se recapturent ensuite (cap-lot.sh).
"""
import json, os, re, shutil, subprocess, sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
PREF = 'maquette-et-cahier/en-cours/'
lot = sys.argv[1]
essai = '--essai' in sys.argv
PLAN = json.load(open(R + 'etude-u/plan.json', encoding='utf-8'))
BP = json.load(open(R + 'etude-u/copies-a-bande-propre.json', encoding='utf-8')).get(lot, [])
ASIDE = re.compile(r'<aside class="annotation"[^>]*>.*?</aside>', re.S)
UL = re.compile(r'(<ul class="annotation__liste">)(.*?)(</ul>)', re.S)
META = re.compile(r'<meta name="description" content="[^"]*">')


def base(rel):
    r = subprocess.run(['git', '-C', R + 'maquette', 'show', '0d41c96e:' + PREF + rel], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def lis(txt):
    a = ASIDE.search(txt)
    m = UL.search(a.group(0))
    inner = m.group(2)
    blocs = re.findall(r'<li>.*?</li>', inner, re.S)
    assert re.sub(r'\s+', '', ''.join(blocs)) == re.sub(r'\s+', '', inner), 'liste de bande inattendue'
    return blocs


def origine(pg):
    m = re.match(r'images-module-1d/(images-remises-p1-p2|images-(?:module|remises)-[0-9a-z]+(?:-exemples)?)-(.*)$', pg)
    return (m.group(1) + '/' + m.group(2)) if m else None


entrees = {x['page']: x for x in PLAN['lots'][lot]}
out_dir = R + lot.lower() + '/copies-avant-bande/'
os.makedirs(out_dir, exist_ok=True)
for pg in BP:
    x = entrees[pg]
    src = re.search(r'depuis (images-[^ ]+\.html)', x['facon_texte']).group(1)
    s_now = open(EC + src, encoding='utf-8').read()
    s_base = base(src)
    if s_base is not None:
        n_src = len(lis(s_base))
    else:
        n_src = 1 + len(lis(base(origine(src))))
    nouv_s = lis(s_now)[n_src:]
    assert nouv_s, 'source sans ligne nouvelle : ' + src
    c_base = base(pg)
    a_c = ASIDE.search(c_base).group(0)
    m = UL.search(a_c)
    a_new = a_c[:m.start(2)] + m.group(2) + ''.join(nouv_s) + a_c[m.end(2):]
    out = ASIDE.sub(lambda _: a_new, s_now, count=1)
    mc = META.search(c_base)
    if mc and META.search(out):
        out = META.sub(lambda _: mc.group(0), out, count=1)
    assert len(lis(out)) == len(lis(c_base)) + len(nouv_s)
    print(pg, '| lignes d’avant', len(lis(c_base)), '+ nouvelles', len(nouv_s), '| source', src)
    if not essai:
        dst = out_dir + pg.replace('/', '__')
        if not os.path.exists(dst):
            shutil.copy2(EC + pg, dst)
        open(EC + pg, 'w', encoding='utf-8').write(out)
