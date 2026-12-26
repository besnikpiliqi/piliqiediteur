"""Construit la partie cliquable : applique l'inventaire et decisions.json aux pages de la maquette.

Usage :  python3 -I construire.py <NN> [--strict]
Écrit :  parties/NN/sortie/            pages (noms de page + .html) et index.html
         parties/NN/liens-entre-parties.json   (règle 3 : écrans d'une autre partie, avec la page visée)
         parties/NN/ecrans-a-dessiner.json     (règle 3 : écrans dessinés nulle part)
Un élément encore « à décider » reste sans effet, cerclé de rouge en pointillés ; --strict refuse de construire.
"""
import base64
import hashlib
import json
import html as htmllib
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import *  # noqa: E402,F403
from css_boutons import dup_css  # noqa: E402
import decisions  # noqa: E402

TITRE_HORS = 'Hors de cette partie'
TITRE_DESSINER = 'Écran à dessiner'
TITRE_AFFICHAGE = 'Geste d’affichage : pas d’écran propre'
TITRE_SANS_EFFET = 'Bouton désactivé dans le dessin'
TITRE_A_DECIDER = 'À décider'
TITRE_EXEMPLE = 'Autre exemple : le même écran, dessiné pour une autre société, un autre compte ou d’autres données'

BASE_CSS = """
a:where(.essai-s){color:inherit;text-decoration:none;cursor:pointer;font:inherit}
a:where(.essai-dans){color:inherit;text-decoration:none;font:inherit}
a:where(.essai-b){display:inline-block;box-sizing:border-box;padding:1px 6px;border:2px outset buttonborder;background-color:buttonface;color:buttontext;font:400 13.3333px Arial;text-align:center;text-decoration:none;cursor:pointer;text-indent:0;text-transform:none;letter-spacing:normal;word-spacing:normal;line-height:normal}
"""

MARQUES_CSS = """
.essai-manque{outline:2px dashed #d97706 !important;outline-offset:2px}
.essai-hors{opacity:.45;cursor:not-allowed}
.essai-exemple{outline:2px dotted #2563eb !important;outline-offset:2px}
.essai-adecider{outline:2px dotted #dc2626 !important;outline-offset:2px}
#essai-pied{clear:both;padding:12px 16px 24px;font:14px/1.45 system-ui,Arial,sans-serif}
.essai-retour{display:inline-block;background:#0f172a;color:#fff;font:600 13px/1 system-ui,Arial,sans-serif;padding:9px 12px;border-radius:999px;text-decoration:none;margin:0 0 10px}
.essai-retour:hover{opacity:.9}
#essai-notes{margin:0;font:14px/1.45 system-ui,Arial,sans-serif}
#essai-notes>summary{cursor:pointer;font-weight:600}
"""

HAM_JS = """(function(){var d=document;d.addEventListener('click',function(e){var t=e.target;if(!t||!t.closest)return;var h=t.closest('.ham');var s=d.getElementById('side');if(h&&s){s.classList.toggle('open');d.body.classList.toggle('nav-open');return;}if(t.closest('.scrim')&&s){s.classList.remove('open');d.body.classList.remove('nav-open');}});})();"""

DATA_ESSAI = {'page': 'lien', 'hors': 'hors', 'a_dessiner': 'manque', 'affichage': 'affichage', 'sans_effet': 'sans-effet'}


def ajouter_classe(el, *noms):
    c = el.get('class') or []
    if isinstance(c, str):
        c = c.split()
    for x in noms:
        if x not in c:
            c.append(x)
    el['class'] = c


def en_lien(el, href, soup=None):
    if el.name == 'a':
        el['href'] = href
        return
    if el.name == 'summary':
        # un `summary` renommé laisserait son `details` sans titre et replié : on garde le `summary`
        # et on met son contenu dans un lien
        a = (soup or BeautifulSoup('', 'html.parser')).new_tag('a', href=href)
        a['class'] = ['essai-dans']
        for c in list(el.contents):
            a.append(c.extract())
        el.append(a)
        return
    origine = el.name
    el.name = 'a'
    for k in ('type', 'disabled', 'formaction', 'name', 'value'):
        if k in el.attrs:
            del el.attrs[k]
    el['href'] = href
    # un bouton prend la copie des règles « button » ; un `span` (onglet `role=tab`…) celle des règles « span »
    ajouter_classe(el, 'essai-b' if origine == 'button' else 'essai-s')


def sans_effet(el):
    if el.name == 'a':
        el['href'] = '#sans-effet'
        if el.get('target'):
            del el.attrs['target']


def appliquer(soup, el, d, ids):
    act = d['action']
    if act is None:  # encore à décider
        sans_effet(el)
        ajouter_classe(el, 'essai-adecider')
        el['title'] = TITRE_A_DECIDER
        el['data-essai'] = 'a-decider'
        return
    el['data-essai'] = DATA_ESSAI[act]
    if act == 'page':
        en_lien(el, d['cible'] + '.html', soup)
        if d.get('autre_exemple'):
            el['data-essai'] = 'lien-exemple'
            ajouter_classe(el, 'essai-exemple')
            el['title'] = TITRE_EXEMPLE
    elif act == 'hors':
        sans_effet(el)
        ajouter_classe(el, 'essai-hors')
        el['title'] = TITRE_HORS
    elif act == 'a_dessiner':
        sans_effet(el)
        ajouter_classe(el, 'essai-manque')
        el['title'] = TITRE_DESSINER
    elif act == 'affichage':
        if el.name == 'a':
            h = el.get('href') or ''
            if not (h.startswith('#') and len(h) > 1 and h[1:] in ids):
                el['href'] = '#sans-effet'
        if not el.get('title'):
            el['title'] = TITRE_AFFICHAGE
    elif act == 'sans_effet':
        sans_effet(el)
        if not el.get('title'):
            el['title'] = TITRE_SANS_EFFET


def relier(soup, el, r):
    """Élément « hors de cette partie » (entrée de menu, bouton, lien de l'en-tête ou d'une fenêtre) relié à une page d'une
    autre partie (surcouche `_reliure.json`, relier.py)."""
    exemple = r.endswith('|x')
    mm, cible = (r[:-2] if exemple else r).split(':', 1)
    en_lien(el, '../%s/%s.html' % (mm, cible), soup)
    el['data-essai'] = 'lien-partie'
    if exemple:
        ajouter_classe(el, 'essai-exemple')
        el['title'] = TITRE_EXEMPLE


def charger_reliure(nn):
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '_reliure.json')
    if not os.path.isfile(f):
        return {}
    with open(f, encoding='utf8') as o:
        return json.load(o)['liens'].get(nn, {})


SITE_PUBLIC = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'maquette',
                           'maquette-et-cahier', 'en-cours', 'site-public')


def en_donnees(nom, sorte):
    with open(os.path.join(SITE_PUBLIC, nom), 'rb') as f:
        return 'data:%s;base64,%s' % (sorte, base64.b64encode(f.read()).decode('ascii'))


def incruster_le_site_public(soup):
    """Les pages légales lient les polices et l'icône du site public : elles sont mises dans la page."""
    for ln in soup.head.find_all('link'):
        h = ln.get('href') or ''
        if h.startswith('../site-public/'):
            if 'icon' in (ln.get('rel') or []):
                ln['href'] = en_donnees('favicon.svg', 'image/svg+xml')
            else:
                ln.decompose()
    for st in soup.head.find_all('style'):
        txt = st.string or ''
        if '../site-public/' in txt:
            st.string = re.sub(r'url\((["\']?)\.\./site-public/(polices/[A-Za-z0-9._-]+\.woff2)\1\)',
                               lambda m: 'url("%s")' % en_donnees(m.group(2), 'font/woff2'), txt)


def construire_page(P, n, finals, titre):
    soup = BeautifulSoup(lire_fichier(P['src'][n][1]), 'html.parser')
    els = extraire(soup)
    inv_els = P['pages'][n]['elements']
    if len(els) != len(inv_els):
        raise SystemExit('%s : %d éléments dans la source, %d dans l\'inventaire : relancer inventaire.py' % (n, len(els), len(inv_els)))
    for d, e in zip(els, inv_els):
        if norm(d['libelle']) != norm(e['libelle']):
            raise SystemExit('%s #%d : libellé « %s » ≠ inventaire « %s » : relancer inventaire.py' % (n, d['index'], d['libelle'], e['libelle']))
    ids = {t.get('id') for t in soup.find_all(id=True)}
    head = soup.head
    for st in head.find_all('style'):
        txt = st.string or ''
        if '@font-face' in txt and len(txt) > 20000:
            continue
        st.string = dup_css(txt)
    incruster_le_site_public(soup)
    base = soup.new_tag('style', id='essai-base')
    base.string = BASE_CSS
    head.insert(0, base)
    for d in els:
        if d['zone'] == 'note':
            continue
        x = finals[n][d['index']]
        r = P['reliure'].get(n, {}).get(str(d['index']))
        if r and x['action'] == 'hors':
            relier(soup, d['el'], r)
        else:
            appliquer(soup, d['el'], x, ids)
    for fo in soup.find_all('form'):
        fo.name = 'div'
        fo['role'] = 'form'
        for k in [k for k in fo.attrs if k.lower().startswith('on') or k.lower() in ('action', 'method', 'target', 'enctype')]:
            del fo.attrs[k]
        if 'novalidate' in fo.attrs:
            del fo.attrs['novalidate']
    asides = soup.find_all('aside', class_='annotation')
    det = soup.new_tag('details', id='essai-notes')
    sm = soup.new_tag('summary')
    sm.string = 'Notes du dessin'
    det.append(sm)
    for a in asides:
        det.append(a.extract())
    pied = soup.new_tag('div', id='essai-pied')
    back = soup.new_tag('a', href='index.html')
    back['class'] = ['essai-retour']
    back.string = '← Index de la partie %s' % P['nn']
    pied.append(back)
    pied.append(det)
    soup.body.append(pied)
    mq = soup.new_tag('style', id='essai-marques')
    mq.string = MARQUES_CSS
    head.append(mq)
    sc = soup.new_tag('script', id='essai-menu')
    sc.string = HAM_JS
    soup.body.append(sc)
    if soup.title is not None:
        soup.title.string = titre
    # les grandes feuilles de style (thème, polices) sont les mêmes d'une page à l'autre : écrites une fois dans
    # sortie/styles/, chaque page les lie à la même place (même ordre de cascade, même apparence)
    for st in list(head.find_all('style')):
        txt = st.string or ''
        if len(txt) < 20000:
            continue
        h = hashlib.sha1(txt.encode('utf8')).hexdigest()[:20]
        chemin = os.path.join(P['sortie'], 'styles', h + '.css')
        if not os.path.isfile(chemin):
            with open(chemin, 'w', encoding='utf8') as f:
                f.write(txt)
        ln = soup.new_tag('link', rel='stylesheet', href='styles/%s.css' % h)
        for k in ('media',):
            if st.get(k):
                ln[k] = st[k]
        st.replace_with(ln)
    return str(soup)


CSS_INDEX = """
:root{--bg:#f7f8fa;--fg:#14202b;--mut:#5b6876;--card:#fff;--ln:#dde3ea;--ac:#0f6e56;--acbg:#e6f4ef;--warn:#b45309}
@media (prefers-color-scheme:dark){:root{--bg:#0f151b;--fg:#e8edf2;--mut:#a3afbb;--card:#18212a;--ln:#2a3641;--ac:#5fd0ad;--acbg:#12342b;--warn:#f2a54a}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
.w{max-width:980px;margin:0 auto;padding:24px 16px 64px}
h1{font-size:26px;margin:0 0 4px}h3{font-size:16px;margin:0}
p{margin:6px 0}.m{color:var(--mut)}
.go{display:inline-block;margin:14px 0 6px;padding:12px 22px;background:var(--ac);color:var(--bg);font-weight:700;border-radius:10px;text-decoration:none}
.card{background:var(--card);border:1px solid var(--ln);border-radius:12px;padding:14px 16px;margin:10px 0}
.card .c{font-weight:700;color:var(--ac)}
ul.s{list-style:none;margin:8px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
ul.s a{display:inline-block;padding:4px 10px;border:1px solid var(--ln);border-radius:999px;background:var(--acbg);color:var(--fg);text-decoration:none;font-size:14px}
ul.s a:hover{border-color:var(--ac)}
a{color:var(--ac)}
.leg{border-left:4px solid var(--ac);padding:4px 12px;margin:16px 0}
.leg b.o{color:var(--warn)}
"""


def titre_court(t):
    t = re.sub(r'^\S+ · ', '', t)
    return re.split(r' : | — ', t, maxsplit=1)[0]


def construire_index(P, commencer, stats_html):
    nn = P['nn']
    ordre = []
    par_ecran = {}
    for p in P['pages_liste']:
        c = p['ecran']
        if c not in par_ecran:
            par_ecran[c] = []
            ordre.append(c)
        par_ecran[c].append(p)
    titres = {g['code']: titre_court(g['titre']) for g in P['groupes']}
    esc = htmllib.escape
    o = ['<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">']
    o.append('<title>Maquette cliquable · partie %s</title><style>%s</style></head><body><div class="w">' % (esc(nn), CSS_INDEX))
    o.append('<h1>Maquette cliquable · partie %s</h1>' % esc(nn))
    o.append('<p class="m">%d écrans, %d pages (un état ou un compte différent d’un même écran = une page). Les écrans sont ceux déjà dessinés ; seuls les boutons sont devenus des liens.</p>' % (len(ordre), len(P['pages_liste'])))
    o.append('<a class="go" href="%s.html">Commencer</a>' % esc(commencer))
    o.append('<div class="leg"><p><b>Comment lire les pages.</b> Un bouton qui mène à un écran dessiné de cette partie est un lien. '
             '<b>Grisé (« %s »)</b> : le résultat est un écran d’une autre partie. '
             '<b class="o">Contour orange en tirets (« %s »)</b> : l’écran du résultat n’est dessiné nulle part. '
             '<b>Pointillés bleus (« Autre exemple »)</b> : le lien mène au même écran, dessiné pour une autre société, un autre compte ou d’autres données d’exemple (autre facture, autre client). '
             'Un geste qui ne change que l’affichage (onglet courant, filtre, tri) n’a pas de page. '
             'En bas de chaque page, « ← Index » revient ici ; les notes du dessin sont dans un bloc fermé.</p></div>' % (TITRE_HORS, TITRE_DESSINER))
    for c in ordre:
        o.append('<div class="card"><h3><span class="c">%s</span> · %s</h3><ul class="s">' % (esc(c), esc(titres.get(c) or par_ecran[c][0]['titre'])))
        for p in par_ecran[c]:
            o.append('<li><a href="%s.html">%s</a></li>' % (esc(p['page']), esc(p['titre'])))
        o.append('</ul></div>')
    o.append('<p class="m">%s</p>' % esc(stats_html))
    o.append('</div></body></html>')
    return '\n'.join(o)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    strict = '--strict' in sys.argv
    if len(args) != 1 or not nom_partie_ok(args[0]):
        raise SystemExit('usage : python3 -I construire.py <NN> [--strict]')
    nn = args[0]
    inv, dec = decisions.charger(nn)
    final, erreurs, stats = decisions.fusionner(inv, dec)
    if erreurs:
        print('ERREURS dans decisions.json :')
        for e in erreurs:
            print('  ', e)
        raise SystemExit(1)
    if strict and stats['a_decider']:
        raise SystemExit('%d éléments encore à décider (--strict)' % stats['a_decider'])
    groupes, pages_gal = galerie(nn)
    src, manque = sources(nn, pages_gal)
    # pages appariées par leur nom, pas par leur rang : une page ajoutée à la galerie après l'inventaire
    # (un lot de dessin) ne décale rien ; elle attend le prochain inventaire
    inv_par_nom = {q['page']: q for q in inv['pages']}
    pages_liste = [{'page': p['page'], 'titre': p['titre'], 'ecran': inv_par_nom[p['page']]['ecran']}
                   for p in pages_gal if p['page'] in src and p['page'] in inv_par_nom]
    P = {'nn': nn, 'src': src, 'pages': {p['page']: p for p in inv['pages']}, 'groupes': inv['groupes'], 'pages_liste': pages_liste,
         'reliure': charger_reliure(nn)}
    sortie = os.path.join(dossier_sortie(nn), 'sortie')
    if os.path.isdir(sortie):
        shutil.rmtree(sortie)
    os.makedirs(os.path.join(sortie, 'styles'))
    P['sortie'] = sortie
    titres = {p['page']: p['titre'] for p in pages_gal}
    for n in P['pages']:
        if n not in src:
            raise SystemExit('%s : page de l\'inventaire absente de la galerie : relancer inventaire.py' % n)
        h = construire_page(P, n, final, titres.get(n) or P['pages'][n]['titre'])
        with open(os.path.join(sortie, n + '.html'), 'w', encoding='utf8') as f:
            f.write(h)
    ecrire_json(os.path.join(dossier_sortie(nn), 'sources.json'), {n: src[n][1] for n in P['pages']})
    commencer = dec.get('commencer') or inv['pages'][0]['page']
    if commencer not in P['pages']:
        raise SystemExit('commencer : « %s » n\'est pas une page courante' % commencer)
    cnt = {}
    for n, dd in final.items():
        for i, x in dd.items():
            if P['pages'][n]['elements'][i]['zone'] == 'note':
                continue
            k = 'page (autre exemple)' if x.get('autre_exemple') else x['action']
            cnt[k] = cnt.get(k, 0) + 1
    txt = 'Éléments cliquables : %d (%s).' % (sum(cnt.values()), ', '.join('%d %s' % (v, k or 'à décider') for k, v in sorted(cnt.items(), key=lambda kv: str(kv[0]))))
    with open(os.path.join(sortie, 'index.html'), 'w', encoding='utf8') as f:
        f.write(construire_index(P, commencer, txt))
    # enregistrements de la règle 3
    liens, dessiner = [], {}
    for n, p in P['pages'].items():
        for e in p['elements']:
            x = final[n][e['i']]
            if x['action'] == 'hors':
                liens.append({'page': n, 'index': e['i'], 'libelle': e['libelle'], 'zone': e['zone'],
                              'cible_hors': x.get('cible_hors'), 'candidats_hors': x.get('candidats_hors', []),
                              'relie': P['reliure'].get(n, {}).get(str(e['i'])),
                              'route': e['data_r'], 'regle': x['regle'], 'source': x['source'], 'raison': x['motif']})
            elif x['action'] == 'a_dessiner':
                g = dessiner.setdefault(x['ecran'], {'ecran': x['ecran'], 'regle': x['regle'], 'boutons': []})
                g['boutons'].append({'page': n, 'index': e['i'], 'libelle': e['libelle'], 'source': x['source'], 'raison': x['motif']})
            elif x['action'] == 'page' and x.get('au_plus_proche'):
                pass
    # une décision « au plus proche » mène à une page de la partie (cible) ou d'une autre partie (« hors » : cible_hors)
    proches = [{'page': n, 'index': e['i'], 'libelle': e['libelle'], 'cible': final[n][e['i']].get('cible') or final[n][e['i']].get('cible_hors'),
                'raison': final[n][e['i']]['motif']}
               for n, p in P['pages'].items() for e in p['elements'] if final[n][e['i']].get('au_plus_proche')]
    ecrire_json(os.path.join(dossier_sortie(nn), 'liens-entre-parties.json'), {'partie': nn, 'nombre': len(liens),
                 'avertissement': '`cible_hors` est une suggestion, pas une vérité : la recherche des cibles se fait par route, libellé de menu ou titre, '
                                  'et vise souvent la bonne famille d\'écrans mais pas la bonne page (un « Voir » peut tomber sur un autre écran, un état précis manque). '
                                  'Une cible nulle = présumée dans une autre partie, non vérifiée. À revoir par la passe sur toute la maquette avant usage.',
                 'liens': liens})
    ecrire_json(os.path.join(dossier_sortie(nn), 'ecrans-a-dessiner.json'),
                {'partie': nn, 'nombre_ecrans': len(dessiner), 'nombre_boutons': sum(len(g['boutons']) for g in dessiner.values()),
                 'ecrans': list(dessiner.values()), 'au_plus_proche': proches})
    print('partie %s construite : %d pages dans %s' % (nn, len(P['pages']), sortie))
    print('  décisions : %d mécaniques, %d par règle, %d par élément, %d encore à décider' % (stats['mecanique'], stats['regle'], stats['element'], stats['a_decider']))
    print('  %s' % txt)
    print('  liens entre parties : %d (dont %d entrées de menu reliées) ; écrans à dessiner : %d (%d boutons) ; « au plus proche » : %d' % (
        len(liens), sum(1 for l in liens if l['relie']), len(dessiner), sum(len(g['boutons']) for g in dessiner.values()), len(proches)))


if __name__ == '__main__':
    main()
