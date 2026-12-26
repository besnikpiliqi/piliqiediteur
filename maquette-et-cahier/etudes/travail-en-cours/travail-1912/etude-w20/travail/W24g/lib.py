import re, os, json, html
from bs4 import BeautifulSoup
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
T = R + 'etude-w20/travail/W24g/'
AVANT = T + 'avant/'
W = R + 'etude-w20/'
LISTE = json.load(open(T + 'liste.json'))
SUFFIXES = ['-clair-1280.webp', '-sombre-1280.webp', '-clair-390.webp', '-sombre-390.webp']

L_PAGE = '<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>'

CHECK = '<svg class="i" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7"></path></svg>'
PEN = '<svg class="i" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20h4L19.5 8.5a2.1 2.1 0 0 0-3-3L5 17z"></path><path d="M14 7l3 3"></path></svg>'
LOCK = '<svg class="i" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2"></rect><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"></path></svg>'

ROLES = {
    'CD': 'Claire D. · Expert-comptable associée',
    'PR': 'Paul R. · Chef de mission',
    'IB': 'Inès B. · Collaboratrice comptable',
    'SV': 'Sarah V. · Gestionnaire de paie',
    'ML': 'Marc L. · Juriste',
}

CSS = ('<style>'
       '.tabp .kv li.kvd{align-items:flex-start}'
       '.tabp .kv li.kvd > .kvd-t{min-width:0;flex:1;text-align:left}'
       '.tabp .kvd-t small{display:block;color:var(--tx3);font-size:12.5px;font-weight:400;margin-top:2px}'
       '.tabp .sig li > span{min-width:0}'
       '.tabp .sig .sig-d{display:block;font-size:12.5px;margin-top:2px}'
       '.tabp .sig{margin-top:0}'
       '.tabp .ch h3 .bulle-i{margin-left:6px;vertical-align:middle}'
       '.tabp .sig li > small{max-width:118px;text-align:right}'
       '.tabp .tw .t .mono,.tabp .tw .t td.num{white-space:nowrap}'
       '.tabp .tw .t td .chip{white-space:nowrap}'
       '.tabp .tw .t.tfac td,.tabp .tw .t.tfac th{padding:6px 6px;font-size:12.5px}'
       '.tabp .tw .t.tfac .mono{font-size:11.5px;letter-spacing:-.02em}'
       '.tabp .mois-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(76px,1fr));gap:6px;margin:6px 0 10px}'
       '.tabp .mois-g div{background:var(--sf2);border-radius:8px;padding:6px 9px;display:grid}'
       '.tabp .mois-g small{color:var(--tx3);font-size:11.5px}'
       '.tabp .mois-g b{font-variant-numeric:tabular-nums;font-size:13.5px}'
       '.tabp .sous{font-size:12.5px;font-weight:600;color:var(--tx2);margin:14px 0 2px}'
       '.tabp .avb .pct{font-variant-numeric:tabular-nums}'
       '.tabp .card .acts{margin-top:14px}'
       '.tabp .card > .note17,.tabp .card > .alerte{margin:12px 0}'
       '.tabp .card .stack > .alerte,.tabp .card .stack > .note17{margin:0}'
       '.tabp .tw table .chip{margin:0}'
       '.tabp .tw table td small.muted{display:block;margin-top:2px}'
       '.tabp .fl textarea{min-height:120px}'
       '.tabp .barre-outils{margin-bottom:14px}'
       '.tabp .isres .kv li.tot b{font-weight:700}'
       '.tabp .cond18{display:grid;gap:8px;margin:6px 0 4px}'
       '</style>')


def coupe(s):
    """(tête, queue) : tête = tout jusqu'à la fin de la ligne du rôle ; queue = '</div></main>…' """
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


def av(ini, nom=None):
    nom = nom or ini
    return '<span class="av av-cab xs" title="%s">%s</span>' % (ROLES.get(ini, nom), ini)


def norm(t):
    return re.sub(r'[\s\u00a0\u202f]+', ' ', t).strip()
