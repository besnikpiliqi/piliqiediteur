import re, os, json, html
from bs4 import BeautifulSoup
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
T = W + 'travail/W24j/'
AVANT = T + 'avant/'
SUFFIXES = ['-clair-1280.webp', '-sombre-1280.webp', '-clair-390.webp', '-sombre-390.webp']

# page : sorte (P = page principale, F = page de fond)
PAGES = {
    'images-module-18/R18.3-juridique-comptes-approuves.html': 'P',
    'images-module-18/R18.3-juridique-comptes-a-approuver.html': 'P',
    'images-module-18/R18.3-juridique-associe-unique-dirigeant.html': 'P',
    'images-module-18/R18.3-juridique-delai-passe.html': 'P',
    'images-module-18/R18.3-juridique-fenetre-formalite.html': 'F',
    'images-module-18/R18.3-juridique-fenetre-programmer.html': 'F',
    'images-module-18/N18.3-apercu-document-juridique-depose-recepisse-depot.html': 'F',
    'images-module-18/N18.3-cabinet-deposer-une-decision-et-noter-une-distribution.html': 'F',
    'images-module-18/N18.3-cabinet-noter-le-paiement-et-la-2777.html': 'F',
}
LISTE = list(PAGES)
FOND_DE = {  # page refaite qui sert de fond
    'R18.3-juridique-fenetre-formalite': '1 Atelier Morel',
    'R18.3-juridique-fenetre-programmer': '2 Mobile Express',
    'N18.3-apercu-document-juridique-depose-recepisse-depot': '2 Mobile Express',
    'N18.3-cabinet-deposer-une-decision-et-noter-une-distribution': '3 Troc Multimédia',
    'N18.3-cabinet-noter-le-paiement-et-la-2777': '3 Troc Multimédia',
}

L_PAGE = '<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>'
L_FOND = '<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page refaite dans ce lot qui montre le même dossier (%s) ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (nouveau-piliqi.md l. 19).</li>'

LOCK = '<svg class="i" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2"></rect><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"></path></svg>'

CSS = ('<style>'
       '.tabp .cond18{display:grid;gap:8px;margin:14px 0 4px}'
       '.tabp .card > .champ{margin-top:14px}'
       '.tabp .card > .note17{margin:12px 0}'
       '.tabp .card .acts{margin-top:14px}'
       '.tabp .tw{margin:0}'
       '.tabp .tw .t.jur{table-layout:auto}'
       '.tabp .tw .t.jur th,.tabp .tw .t.jur td{padding:8px 6px;font-size:13px}'
       '.tabp .tw .t.jur th:first-child,.tabp .tw .t.jur td:first-child{padding-left:2px}'
       '.tabp .tw .t.jur th:last-child,.tabp .tw .t.jur td:last-child{padding-right:2px}'
       '.tabp .tw .t.jur td small{display:block;margin-top:2px;font-size:12px;line-height:1.35}'
       '.tabp .tw .t.jur td .chip{white-space:nowrap}'
       '.tabp .tw .t.jur .jur-a{text-align:right;width:1%}'
       '.tabp .tw .t.jur .jur-a .bouton{min-height:30px;padding:0 9px;font-size:12.5px;gap:5px;white-space:normal;text-align:left;line-height:1.25}'
       '.tabp .tw .t.jur .jur-a .bouton .i{width:15px;height:15px;flex:none}'
       '.tabp .card .acts .bouton,.tabp .card .acts .geste-refuse13{font-size:13px}'
       '@media (max-width:640px){'
       '.tabp .tw .t.jur,.tabp .tw .t.jur tbody,.tabp .tw .t.jur tr,.tabp .tw .t.jur td{display:block}'
       '.tabp .tw .t.jur thead{display:none}'
       '.tabp .tw .t.jur tr{padding:10px 0;border-bottom:1px solid var(--ln)}'
       '.tabp .tw .t.jur td,.tabp .tw .t.jur td:first-child,.tabp .tw .t.jur td:last-child{border:0;padding:3px 0}'
       '.tabp .tw .t.jur td[data-l]::before{content:attr(data-l);display:block;margin-bottom:2px;font-size:11px;line-height:14px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--tx3)}'
       '.tabp .tw .t.jur td[data-l=""]{padding-top:6px}'
       '.tabp .tw .t.jur td[data-l=""]::before{display:none}'
       '.tabp .tw .t.jur td[data-l=""]:empty{display:none}'
       '.tabp .tw .t.jur .jur-a{text-align:left;width:auto}'
       '}'
       '</style>')


def coupe(s):
    m = re.search(r'<p class="roles-ici13">.*?</p>', s, re.S)
    assert m
    k = s.rindex('</div></main>')
    return s[:m.end()], s[m.end():k], s[k:]


def edite_bande(s, li, swaps=()):
    a0 = s.index('<aside'); a1 = s.index('</aside>')
    band = s[a0:a1]
    i = band.index('<li>')
    band = band[:i] + li + band[i:]
    for old, new in swaps:
        assert band.count(old) == 1, old
        band = band.replace(old, new)
    return s[:a0] + band + s[a1:]


def norm(t):
    return re.sub(r'[\s\u00a0\u202f]+', ' ', t).strip()


def tx(x):
    return norm(x.get_text(' ')) if x is not None else ''


def e(t):
    return html.escape(t, quote=False)
