"""Page de revue du plan U : chaque écran corrigé par les lots demandés, entier, tel qu'il est (image du commit
0d41c96e, base du plan U) et ce que je vais faire (image actuelle). La première partie porte aussi les questions
QM92 à QM100. Le lot, le compte, la façon et les points de chaque page viennent de etude-u/plan.json ; les copies ne
se montrent pas ; une page retirée ne montre que son image d'avant ; un écran nouveau, que son image d'après.
Usage : python3 -I generer-u.py <partie> U1 U2 … (écrit pub-u<partie>/, a-publier-u<partie>-1.json, -2.json…)."""
import html
import json
import os
import re
import shutil
import subprocess
import sys

from PIL import Image

R = '/tmp/claude-0/s/776445562285/scratchpad/'
DEPOT = R + 'maquette/'
EC_REL = 'maquette-et-cahier/en-cours/'
EC = DEPOT + EC_REL
ICI = R + 'revue-menus/'
AVANT = '0d41c96e'
PLAN = json.load(open(R + 'etude-u/plan.json', encoding='utf-8'))
URL_T = open(ICI + 't-url.txt').read().strip()

if len(sys.argv) < 3 or not sys.argv[1].isdigit():
    raise SystemExit(__doc__)
PARTIE = int(sys.argv[1])
LOTS = sys.argv[2:]
for _l in LOTS:
    if _l not in PLAN['lots']:
        raise SystemExit('lot inconnu : ' + _l)
PUB = ICI + 'pub-u%d/' % PARTIE
IMG = PUB + 'i/'
URL_U1 = open(ICI + 'u1-url.txt').read().strip() if PARTIE > 1 and os.path.exists(ICI + 'u1-url.txt') else ''


def e(t):
    return html.escape(str(t), quote=True)


# ---------------------------------------------------------------- points et lots
POINTS = {}
_md = open(R + 'etude-u/plan.md', encoding='utf-8').read()
for m in re.finditer(r'^- \*\*(U\d\d) · (.*?)\*\* \([^)]*\) : (.*)$', _md, re.M):
    desc = m.group(3).replace('`', '')
    k = desc.find('. ')
    POINTS[m.group(1)] = (m.group(2), desc[:k + 1] if 0 < k < 400 else desc[:400])
if len(POINTS) != 17:
    raise SystemExit('points U01 à U17 attendus dans plan.md, lus : %d' % len(POINTS))


def points_du_lot(lot):
    vus = []
    for x in PLAN['lots'][lot]:
        for p in x['points']:
            if p not in vus:
                vus.append(p)
    return sorted(vus)


def titre_lot(lot):
    return 'Lot %s · %s' % (lot, ' ; '.join(POINTS[p][0] for p in points_du_lot(lot)))


def desc_lot(lot):
    return ' '.join('%s : %s' % (POINTS[p][0], POINTS[p][1]) for p in points_du_lot(lot))


# ---------------------------------------------------------------- questions (partie 1)
def _questions():
    t = open(R + 'etude-u/questions.txt', encoding='utf-8').read()
    res = []
    for bloc in re.split(r'(?:^|\n)### ', t)[1:]:
        tete, _, corps = bloc.partition('\n')
        qid, _, titre = tete.partition(' · ')
        paras, opts = [], []
        for l in corps.strip().split('\n'):
            l = l.strip()
            if not l:
                continue
            m = re.match(r'- \*\*([abc])\b[^*]*\*\* : (.*)$', l)
            if m:
                opts.append((m.group(1), m.group(2).replace('`', '')))
            else:
                paras.append(l.replace('`', ''))
        if len(opts) not in (2, 3) or opts[0][0] != 'a':
            raise SystemExit('options de ' + qid)
        res.append((qid.strip(), titre.strip() + ' · ' + ' '.join(paras), opts))
    return res


QUESTIONS = _questions() if PARTIE == 1 else []
if PARTIE == 1 and [q for q, _, _ in QUESTIONS] != ['QM%d' % n for n in range(92, 101)]:
    raise SystemExit('questions QM92 à QM100 attendues')


# ---------------------------------------------------------------- pages
def lignes_bande_texte(s):
    m = re.search(r'<aside\b[^>]*\bclass="annotation"[^>]*>', s)
    if not m:
        return []
    a = m.start()
    b = s.find('</aside>', a)
    out = []
    for li in re.findall(r'<li>(.*?)</li>', s[a:b], flags=re.S):
        m = re.match(r'\s*<b[^>]*>(.*?)</b>\s*(.*)$', li, flags=re.S)
        if m:
            lab = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip()
            txt = html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
        else:
            lab, txt = '', html.unescape(re.sub(r'<[^>]+>', '', li)).strip()
        txt = re.sub(r'^[·\s]+', '', txt)
        out.append((lab, re.sub(r'\s+', ' ', txt)))
    return out


def au_commit(rel):
    r = subprocess.run(['git', '-C', DEPOT, 'show', AVANT + ':' + EC_REL + rel], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def origine(x):
    m = re.search(r'depuis (images-[^ ]+?\.html)', x['facon_texte'])
    return m.group(1) if m else None


def reduire(im):
    w, h = im.size
    if w > 1000:
        im = im.resize((1000, round(h * 1000 / w)), Image.LANCZOS)
    return im


def vers_webp(donnees, dst):
    tmp = dst + '.tmp'
    open(tmp, 'wb').write(donnees)
    reduire(Image.open(tmp).convert('RGB')).save(dst, 'WEBP', quality=68, method=5)
    os.remove(tmp)


FACON = {
    'cabinet': 'à sa place (espace du cabinet, modernisé)',
    'claude': 'à sa place (page de Claude)',
    'part': 'page à part de 1d',
    'galerie': 'galerie du dossier (pas un écran, aucune image)',
    'retiree': 'page retirée : elle ne se redessine pas, ne se supprime pas et sort de la revue',
    'nouveau': 'écran nouveau',
}

if os.path.isdir(IMG):
    shutil.rmtree(IMG)
os.makedirs(IMG)
items, manquants = [], []
for lot in LOTS:
    lis = EC + 'images-module-1d/LISEZMOI-ECH-%s.md' % lot
    if not os.path.exists(lis):
        manquants.append('LISEZMOI de ' + lot)
    for x in PLAN['lots'][lot]:
        if x['facon'] == 'copie':
            continue
        rel = x['page']
        if not os.path.exists(EC + rel):
            manquants.append(rel)
            continue
        cle = '%03d' % (len(items) + 1)
        facon = x['facon']
        cree = facon == 'part' and 'à créer' in x['facon_texte']
        av_rel = origine(x) if (cree or facon == 'nouveau') else rel
        av_html = au_commit(av_rel) if av_rel else None
        a_avant = facon not in ('nouveau', 'galerie') and av_html is not None
        a_apres = facon not in ('retiree', 'galerie')
        if a_apres:
            ap = EC + rel[:-5] + '-clair-1280.webp'
            if not os.path.exists(ap):
                ap = EC + rel[:-5] + '-clair-390.webp'
            if not os.path.exists(ap):
                ap = EC + rel[:-5] + '-clair-a4.webp'
            if not os.path.exists(ap) or os.path.getmtime(ap) < os.path.getmtime(EC + rel):
                manquants.append('image après absente ou plus vieille que la page : ' + rel)
                continue
            reduire(Image.open(ap).convert('RGB')).save(IMG + cle + '-apres.webp', 'WEBP', quality=68, method=5)
        if a_avant:
            img = au_commit(av_rel[:-5] + '-clair-1280.webp') or au_commit(av_rel[:-5] + '-clair-390.webp') or au_commit(av_rel[:-5] + '-clair-a4.webp')  # page d'impression : image A4 seule au commit
            if img is None:
                manquants.append('image avant absente au commit : ' + av_rel)
                continue
            vers_webp(img, IMG + cle + '-avant.webp')
        lav = lignes_bande_texte(av_html.decode('utf-8')) if av_html else []
        lap = lignes_bande_texte(open(EC + rel, encoding='utf-8').read())
        lignes = [l for l in lap if l not in lav]
        if facon in ('retiree', 'galerie') or not lignes:
            lignes = [tuple(ch['texte'].split(' · ', 1)) if ' · ' in ch['texte'] else ('', ch['texte']) for ch in x['changements']]
        f = ('page à part créée dans 1d : copie corrigée de ' + av_rel + ', qui ne change pas') if cree else FACON[facon]
        items.append({'id': 'u-' + rel[:-5].replace('/', '-'), 'lot': lot, 'page': rel[:-5], 'compte': x['compte'],
                      'facon': f, 'fk': facon, 'cle': cle, 'avant': a_avant, 'apres': a_apres, 'lignes': lignes})

if manquants:
    raise SystemExit('manquant :\n  ' + '\n  '.join(manquants))


def bloc_lignes(lignes):
    if not lignes:
        return '<p class="vide">Aucune ligne nouvelle dans la bande.</p>'
    out = ['<ul class="chg">']
    for lab, txt in lignes:
        k = {'Retiré': 'ret', 'Changé': 'chg-l', 'Ajout': 'aj', 'Ajouté': 'aj', 'Données fixes': 'fix', 'Correction proposée': 'corr',
             'Nouvel écran': 'aj', 'Modernisé': 'chg-l'}.get(lab, 'aut')
        out.append('<li><b class="t t--%s">%s</b> %s</li>' % (k, e(lab or 'Note'), e(txt)))
    out.append('</ul>')
    return ''.join(out)


def bloc_reponse(pid):
    return ('<div class="rep" data-id="%s"><div class="rep__btns" role="group" aria-label="Votre réponse">'
            '<button type="button" class="b b--oui" data-r="oui" aria-pressed="false">D’accord</button>'
            '<button type="button" class="b b--non" data-r="non" aria-pressed="false">Non</button></div>'
            '<label class="rq"><span>Remarque</span><textarea id="rq-%s" data-remarque="%s" rows="2" placeholder="Facultatif"></textarea></label></div>') % (e(pid), e(pid), e(pid))


def figure(cle, quoi, legende):
    return ('<figure%s><figcaption>%s</figcaption><button type="button" class="zoom" data-src="i/%s-%s.webp" aria-label="Agrandir">'
            '<img loading="lazy" src="i/%s-%s.webp" alt="%s"></button></figure>') % ('' if quoi == 'paire' else '', e(legende), cle, quoi, cle, quoi, e(legende))


modele = open(ICI + 'modele.html', encoding='utf-8').read()
nav, sections, ids = [], [], []
for lot in LOTS:
    its = [i for i in items if i['lot'] == lot]
    nav.append('<a href="#lot-%s">%s <span>%d</span></a>' % (lot, e(lot), len(its)))
    h = ['<section id="lot-%s" class="sec"><h2>%s</h2><p class="intro">%s</p>' % (lot, e(titre_lot(lot)), e(desc_lot(lot)))]
    for i in its:
        fk = 'corr' if i['fk'] == 'part' else 'red'
        if i['avant'] and i['apres']:
            fig = '<div class="paire">%s%s</div>' % (figure(i['cle'], 'avant', 'Tel qu’il est'), figure(i['cle'], 'apres', 'Ce que je vais faire'))
        elif i['avant']:
            fig = ('<figure class="un"><figcaption>Tel qu’il est (cet écran sort de la revue : il ne se montre plus)</figcaption>'
                   '<button type="button" class="zoom" data-src="i/%s-avant.webp" aria-label="Agrandir"><img loading="lazy" src="i/%s-avant.webp" alt="Tel qu’il est"></button></figure>') % (i['cle'], i['cle'])
        elif i['apres']:
            fig = ('<figure class="un"><figcaption>Ce que je vais faire (écran nouveau)</figcaption>'
                   '<button type="button" class="zoom" data-src="i/%s-apres.webp" aria-label="Agrandir"><img loading="lazy" src="i/%s-apres.webp" alt="Ce que je vais faire"></button></figure>') % (i['cle'], i['cle'])
        else:
            fig = '<p class="vide">Pas d’image : la galerie du dossier n’est pas un écran.</p>'
        h.append('<article class="it" id="%s"><header class="it__t"><h3>%s</h3><p>%s · <span class="f f--%s">%s</span></p></header>%s%s%s</article>'
                 % (e(i['id']), e(i['page']), e(i['compte']), fk, e(i['facon']), fig, bloc_lignes(i['lignes']), bloc_reponse(i['id'])))
        ids.append(i['id'])
    h.append('</section>')
    sections.append(''.join(h))

if QUESTIONS:
    nav.append('<a href="#questions">Questions <span>%d</span></a>' % len(QUESTIONS))
    h = ['<section id="questions" class="sec"><h2>Questions</h2><p class="intro">Sans réponse, l’option a s’applique (décision de Claude, option recommandée) ; votre réponse la remplace.</p>']
    for q, txt, opts in QUESTIONS:
        h.append('<article class="it it--q" id="%s"><header class="it__t"><h3>%s</h3></header><p>%s</p><div class="opts" data-q="%s">' % (e(q), e(q), e(txt), e(q)))
        for lettre, o in opts:
            h.append('<button type="button" class="opt" data-choix="%s" aria-pressed="false"><b>%s</b> %s</button>' % (e(lettre), e(lettre), e(o)))
        h.append('</div><label class="rq"><span>Remarque</span><textarea id="rq-%s" data-remarque="%s" rows="2" placeholder="Facultatif"></textarea></label></article>' % (e(q), e(q)))
    h.append('</section>')
    sections.append(''.join(h))

titre = 'Plan U, partie %d' % PARTIE
h1 = 'Plan U, partie %d : %d écrans (lots %s à %s), tels qu’ils sont et corrigés' % (PARTIE, len(items), LOTS[0], LOTS[-1])
if PARTIE == 1:
    chapo = ('Le plan U corrige la maquette jusqu’à zéro erreur (décision de l’éditeur du 14/12/2026) : 1 039 pages en 31 lots. '
             'Chaque écran entier, tel qu’il est (à gauche) et ce que je vais faire (à droite) ; les copies identiques ne se montrent pas. '
             'Les neuf questions QM92 à QM100 sont en bas : sans réponse, mon option a s’applique déjà. '
             'Les corrections d’avant sont sur <a href="%s" target="_blank" rel="noopener">les restes T</a>.') % e(URL_T)
else:
    chapo = ('Suite du plan U. Chaque écran entier, tel qu’il est (à gauche) et ce que je vais faire (à droite) ; les copies identiques ne se montrent pas. '
             'Les questions QM92 à QM100 sont sur <a href="%s" target="_blank" rel="noopener">la partie 1</a>.') % e(URL_U1)
page = (modele.replace('<title>Menus des comptes</title>', '<title>%s</title>' % e(titre))
        .replace('<h1>Menus des comptes : %%NB%% écrans corrigés, %%NBREF%% pages de référence</h1>', '<h1>%s</h1>' % e(h1))
        .replace('%%NAV%%', ''.join(nav))
        .replace('%%SECTIONS%%', ''.join(sections))
        .replace('%%IDS%%', json.dumps(ids, ensure_ascii=False).replace('<', '\\u003c'))
        .replace('%%QIDS%%', json.dumps([q for q, _, _ in QUESTIONS]).replace('<', '\\u003c')))
page = page.replace('Chaque menu ne montre plus que ce que le compte peut ouvrir, d’après les règles. ', '')
k = page.index('</header>')
page = page[:k] + '<p class="chapo">' + chapo + '</p>' + page[k:]
if '%%' in page:
    raise SystemExit('marque non remplacée')
nom = 'plan-u-%d.html' % PARTIE
open(PUB + nom, 'w', encoding='utf-8').write(page)
fichiers = sorted(os.listdir(IMG))
paquets = [fichiers[i:i + 250] for i in range(0, len(fichiers), 250)]
for n, paq in enumerate(paquets, 1):
    json.dump([{'path': 'i/' + f} for f in paq], open(ICI + 'a-publier-u%d-%d.json' % (PARTIE, n), 'w'), ensure_ascii=False, separators=(',', ':'))
taille = sum(os.path.getsize(IMG + f) for f in fichiers) + os.path.getsize(PUB + nom)
print('page', PUB + nom)
print('écrans', len(items), 'images', len(fichiers), 'envois', len(paquets), 'taille %.1f Mo' % (taille / 1e6))
for lot in LOTS:
    print(' ', lot, len([i for i in items if i['lot'] == lot]), titre_lot(lot))
if len(fichiers) > 500:
    raise SystemExit('trop d’images pour une version (511 fichiers au plus)')
