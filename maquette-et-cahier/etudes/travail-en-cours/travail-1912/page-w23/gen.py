import html, json, os
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__))
EC = os.path.join(ICI, '..', 'maquette', 'maquette-et-cahier', 'en-cours')
ns = {}
exec(compile(open(os.path.join(ICI, 'ecrans.py'), encoding='utf-8').read(), 'ecrans.py', 'exec'), ns)
e = lambda t: html.escape(t, quote=True)
os.makedirs(os.path.join(ICI, 'img'), exist_ok=True)
fichiers = {}

def image(src, nom):
    assert os.path.exists(src), src
    dst = 'img/%s.webp' % nom
    im = Image.open(src).convert('RGB')
    if im.width > 1100:
        im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
    im.save(os.path.join(ICI, dst), 'WEBP', quality=82, method=5)
    fichiers[dst] = dst
    return dst

def panneau(rang, etiquette, src, nom, alt, neuf=False, rien=''):
    tete = '<figcaption><i>%s</i>%s</figcaption>' % (rang, e(etiquette))
    if not src:
        return '<figure>%s<div class="rien">%s</div></figure>' % (tete, e(rien))
    d = image(src, nom)
    return ('<figure class="%s">%s<a class="cadre" href="%s" target="_blank" rel="noopener" aria-label="%s, en grand">'
            '<img src="%s" alt="%s" loading="lazy"></a></figure>') % ('neuf' if neuf else '', tete, d, e(alt), d, e(alt))

def vue(v):
    cle = v['cle']
    nouv = v.get('rendu') or os.path.join(EC, v['nouveau'] + '-clair-1280.webp')
    trio = (panneau('1', 'L’écran d’origine (maquette unique)', v.get('modele'), cle + '-modele', v['titre'] + ' : origine',
                    rien=v.get('modele_rien', ''))
            + panneau('2', 'Mon écran d’avant', v.get('avant'), cle + '-avant', v['titre'] + ' : avant', rien=v.get('avant_rien', ''))
            + panneau('3', 'Le nouvel écran', nouv, cle + '-nouveau', v['titre'] + ' : nouveau', neuf=True))
    tag = '<span class="tag tag--n">Fenêtre nouvelle</span>' if v.get('nouvelle') else '<span class="tag">Page d’essai refaite</span>'
    change = ''.join('<li>%s</li>' % e(x) for x in v['change'])
    return ('<article class="vue g--%s" id="e-%s">%s<h3>%s</h3><div class="ecran__texte"><p>%s</p><ul class="change">%s</ul></div>'
            '<div class="bascule" role="group" aria-label="Choisir l’écran à montrer">'
            '<button type="button" data-b="1" aria-pressed="false">L’origine</button>'
            '<button type="button" data-b="2" aria-pressed="false">Mon écran d’avant</button>'
            '<button type="button" data-b="3" aria-pressed="true">Le nouvel écran</button>'
            '<button type="button" data-b="tous" aria-pressed="false">Les trois côte à côte</button></div>'
            '<div class="trio" data-vue="3">%s</div><div class="ecran__texte"><p class="ecran__nom">%s</p>'
            '<button type="button" class="refus" data-refus="%s" aria-pressed="false">Je refuse ce nouvel écran</button>'
            '<label class="rq"><span>Remarque (facultative)</span><textarea id="rq-e-%s" data-rq="%s" rows="2" placeholder="Ce que vous voulez changer"></textarea></label>'
            '</div></article>') % (v.get('g', 'ab'), e(cle), tag, e(v['titre']), e(v['phrase']), change, trio,
                                   e(v['nouveau'].split('/')[-1]), e(cle), e(cle), e(cle))

toutes = [v for s in ns['SECTIONS'] for v in s[3]]
plan = {'ecrans': [v['cle'] for v in toutes], 'questions': []}
g = open(os.path.join(ICI, 'gabarit.html'), encoding='utf-8').read()
sections = ''.join(
    '  <section class="sec-%s" aria-labelledby="t-%s">\n    <h2 id="t-%s">%s</h2>\n    <p class="chapo">%s</p>\n    %s\n  </section>\n\n'
    % (k, k, k, e(t), e(c), ''.join(vue(v) for v in l)) for k, t, c, l in ns['SECTIONS'])
nn = sum(1 for v in toutes if v.get('nouvelle'))
out = (g.replace('@@SECTIONS@@', sections)
        .replace('<!--@@QUESTIONS@@@@NQ@@-->', '')
        .replace('@@NNOUV@@', str(nn))
        .replace('@@NCHG@@', str(len(toutes) - nn))
        .replace('@@NECR@@', str(len(toutes)))
        .replace('@@H1@@', e(ns['H1']))
        .replace('@@INTRO@@', e(ns['INTRO']))
        .replace('@@PLAN@@', json.dumps(plan, ensure_ascii=False).replace('<', '\\u003c')))
assert '@@' not in out
open(os.path.join(ICI, 'ecrans-w23.html'), 'w', encoding='utf-8').write(out)
json.dump(fichiers, open(os.path.join(ICI, 'fichiers.json'), 'w'), indent=0)
print('ok', len(out), len(fichiers))
