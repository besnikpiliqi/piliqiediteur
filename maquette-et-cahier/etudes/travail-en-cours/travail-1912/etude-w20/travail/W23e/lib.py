import re, os, sys, html
from donnees import *

EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
IM = EC + '/images-module-14/'

def esc(s): return html.escape(s, quote=False)

SVG = ('<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
       'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>')
D_DOC = 'M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z'
D_TICKET = 'M16.5 6v.75m0 3v.75m0 3v.75m0 3V18m-9-5.25h5.25M7.5 15h3M3.375 5.25c-.621 0-1.125.504-1.125 1.125v3.026a2.999 2.999 0 0 1 0 5.198v3.026c0 .621.504 1.125 1.125 1.125h17.25c.621 0 1.125-.504 1.125-1.125v-3.026a2.999 2.999 0 0 1 0-5.198V6.375c0-.621-.504-1.125-1.125-1.125H3.375Z'
D_X = 'M6 18 18 6M6 6l12 12'
D_CHECK = 'M9 12.75 11.25 15 15 9.75M21 12c0 1.268-.63 2.39-1.593 3.068a3.745 3.745 0 0 1-1.043 3.296 3.745 3.745 0 0 1-3.296 1.043A3.745 3.745 0 0 1 12 21c-1.268 0-2.39-.63-3.068-1.593a3.746 3.746 0 0 1-3.296-1.043 3.745 3.745 0 0 1-1.043-3.296A3.745 3.745 0 0 1 3 12c0-1.268.63-2.39 1.593-3.068a3.745 3.745 0 0 1 1.043-3.296 3.746 3.746 0 0 1 3.296-1.043A3.746 3.746 0 0 1 12 3c1.268 0 2.39.63 3.068 1.593a3.746 3.746 0 0 1 3.296 1.043 3.746 3.746 0 0 1 1.043 3.296A3.745 3.745 0 0 1 21 12Z'
D_Q = 'M9.879 7.519c1.171-1.025 3.071-1.025 4.242 0 1.172 1.025 1.172 2.687 0 3.712-.203.179-.43.326-.67.442-.745.361-1.45.999-1.45 1.827v.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Zm-9 5.25h.008v.008H12v-.008Z'
D_DL = 'M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5M16.5 12 12 16.5m0 0L7.5 12m4.5 4.5V3'
D_CALC = 'M15.75 15.75V18m-7.5-6.75h.008v.008H8.25v-.008Zm0 2.25h.008v.008H8.25V13.5Zm0 2.25h.008v.008H8.25v-.008Zm0 2.25h.008v.008H8.25V18Zm2.498-6.75h.007v.008h-.007v-.008Zm0 2.25h.007v.008h-.007V13.5Zm0 2.25h.007v.008h-.007v-.008Zm0 2.25h.007v.008h-.007V18Zm2.504-6.75h.008v.008h-.008v-.008Zm0 2.25h.008v.008h-.008V13.5Zm0 2.25h.008v.008h-.008v-.008Zm0 2.25h.008v.008h-.008V18Zm2.498-6.75h.008v.008h-.008v-.008Zm0 2.25h.008v.008h-.008V13.5ZM8.25 6h7.5v2.25h-7.5V6ZM12 2.25c-1.892 0-3.758.11-5.593.322C5.307 2.7 4.5 3.65 4.5 4.757V19.5a2.25 2.25 0 0 0 2.25 2.25h10.5a2.25 2.25 0 0 0 2.25-2.25V4.757c0-1.108-.806-2.057-1.907-2.185A48.507 48.507 0 0 0 12 2.25Z'
D_ARROW = 'M10.5 19.5 3 12m0 0 7.5-7.5M3 12h18'
D_CLIP = 'm18.375 12.739-7.693 7.693a4.5 4.5 0 0 1-6.364-6.364l10.94-10.94A3 3 0 1 1 19.5 7.372L8.552 18.32m.009-.01-.01.01m5.699-9.941-7.81 7.81a1.5 1.5 0 0 0 2.112 2.13'
D_WARN = 'M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.007v.008H12v-.008Z'
D_BOLT = 'm3.75 13.5 10.5-11.25L12 10.5h8.25L9.75 21.75 12 13.5H3.75Z'
D_MAIL = 'M21.75 6.75v10.5a2.25 2.25 0 0 1-2.25 2.25h-15a2.25 2.25 0 0 1-2.25-2.25V6.75m19.5 0A2.25 2.25 0 0 0 19.5 4.5h-15a2.25 2.25 0 0 0-2.25 2.25m19.5 0v.243a2.25 2.25 0 0 1-1.07 1.916l-7.5 4.615a2.25 2.25 0 0 1-2.36 0L3.32 8.91a2.25 2.25 0 0 1-1.07-1.916V6.75'
def svg(d, n=18): return SVG % (n, n, d)

# ------------------------------------------------------------------ CSS commun des fenêtres de lecture (disposition de l'écran d'origine)
CSS_DOC = """<style>
.fenetre-doc{width:min(860px,100%)}
.fenetre-doc .fenetre__corps{gap:14px;padding:4px 24px 22px}
.d23{display:grid;gap:14px;min-width:0;padding:20px;border-radius:12px;background:var(--sf);box-shadow:inset 0 0 0 1px var(--ln)}
.d23 p{margin:0}
.d23__tete{display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px}
.d23__tete p{font-size:13px;line-height:20px}
.d23__em{font:600 16px/22px var(--f-b);letter-spacing:.01em;color:var(--tx)}
.d23__droite{text-align:right}
.d23__type{font:700 15px/22px var(--f-b);letter-spacing:.06em;text-transform:uppercase;color:var(--m1-accent-texte)}
.d23__mu{color:var(--tx2)}
.d23__mono{font-family:var(--f-m)}
.d23__tiers{display:grid;gap:2px;padding:10px 12px;border-radius:8px;background:var(--sf2);font-size:14px;line-height:20px}
.d23__tiers span{font-size:12px;line-height:16px;color:var(--tx2)}
.d23__tw{min-width:0;overflow-x:auto}
.d23__t{width:100%;border-collapse:collapse;font-size:13px;line-height:19px}
.d23__t th{padding:6px 8px;border-bottom:1px solid var(--ln2);text-align:left;font-weight:600;color:var(--tx2);white-space:nowrap}
.d23__t td{padding:6px 8px;border-bottom:1px solid var(--ln)}
.d23__t .r{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.d23__t tfoot td{border-bottom:0;border-top:1px solid var(--ln2)}
.d23__liste{max-height:232px;overflow-y:auto;border-radius:8px;box-shadow:inset 0 0 0 1px var(--ln)}
.d23__liste .d23__t th{position:sticky;top:0;background:var(--sf2)}
.d23__liste .d23__t tr:last-child td{border-bottom:0}
.d23__num{font:600 13px/19px var(--f-m);color:var(--m1-accent-texte);text-decoration:underline;text-underline-offset:3px}
.d23__pied{display:flex;flex-wrap:wrap;align-items:flex-start;justify-content:space-between;gap:16px}
.d23__pied .d23__tw{flex:0 1 auto}
.d23__pied .d23__t{width:auto;min-width:240px}
.d23__tot{display:grid;min-width:220px;font-size:14px;line-height:20px}
.d23__tot p{display:flex;justify-content:space-between;gap:16px;padding:4px 0}
.d23__tot b{font-variant-numeric:tabular-nums;font-weight:600}
.d23__tot .g{margin-top:4px;padding-top:8px;border-top:1px solid var(--ln2);font-size:15px}
.d23__note{font-size:13px;line-height:19px;color:var(--tx2)}
.d23__piece{display:flex;align-items:center;gap:12px;padding:12px;border-radius:10px;box-shadow:inset 0 0 0 1px var(--ln2)}
.d23__piece p{font-size:13px;line-height:19px}
.d23__piece .d23__pic{display:grid;place-items:center;width:40px;height:40px;border-radius:10px;flex:none;background:var(--m1-accent-fond);color:var(--m1-accent-texte)}
.d23__piece--manque .d23__pic{background:var(--m1-att-fond);color:var(--m1-att-texte)}
.d23__etat{display:flex;flex-wrap:wrap;align-items:center;gap:8px;font-size:13px;line-height:19px;color:var(--tx2)}
.d23__q{display:grid;gap:10px;margin:0;padding:0;list-style:none}
.d23__q>li{display:grid;grid-template-columns:auto minmax(0,1fr);gap:10px;align-items:start;font-size:13.5px;line-height:19px}
.d23__q small{display:block;margin-top:2px;font-size:13.5px;line-height:19px;color:var(--tx)}
.d23__q b{font-weight:600}
.d23__qt{margin:0;font:700 12px/16px var(--f-b);letter-spacing:.04em;text-transform:uppercase;color:var(--tx2)}
.d23__ok{color:var(--m1-ok-texte)}
@media (max-width:640px){
.voile--centre:has(.fenetre-doc){padding:24px 8px}
.fenetre-doc{max-height:calc(100dvh - 48px);overflow-y:auto;padding:14px 12px}
.fenetre-doc .fenetre__corps{padding:4px 0 6px}
.d23{padding:10px}
.d23__tete{flex-direction:column;gap:10px}
.d23__droite{text-align:left}
.d23__pied{flex-direction:column;align-items:stretch}
.d23__pied .d23__tw{width:100%}
.d23__tot{min-width:0;width:100%}
.d23__pied .d23__t{min-width:0;width:100%}
.d23__t{font-size:12px;line-height:17px}
.d23__t th,.d23__t td{padding:5px 3px}
.d23__t th{white-space:normal}
}
</style>"""

def pastille(etat):
    cl = {'todo': ('attention', 'À traiter'), 'q': ('info', 'Question au client'), 'ok': ('ok', 'Traitée')}[etat]
    return '<span class="pastille pastille--%s"><span class="pastille__point"></span>%s</span>' % cl

def entete(gauche, type_, lignes_droite):
    g = '<div><p class="d23__em">%s</p><p>%s</p><p class="d23__mu">%s</p></div>' % tuple(esc(x) for x in gauche[:3])
    if len(gauche) > 3: g = g.replace('</div>', '<p class="d23__mu">SIRET %s</p></div>' % esc(gauche[3]))
    d = '<div class="d23__droite"><p class="d23__type">%s</p>%s</div>' % (esc(type_), ''.join(lignes_droite))
    return '<div class="d23__tete">' + g + d + '</div>'

def mono(s): return '<p class="d23__mono">%s</p>' % esc(s)

def table(cols, rows, foot=None, cls=''):
    """cols : [(libellé, droite?)] ; rows : listes de cellules déjà échappées."""
    h = '<div class="d23__tw %s"><table class="d23__t"><thead><tr>' % cls
    h += ''.join('<th%s>%s</th>' % (' class="r"' if r else '', esc(l)) for l, r in cols) + '</tr></thead><tbody>'
    for row in rows:
        h += '<tr>' + ''.join('<td%s>%s</td>' % (' class="r"' if cols[i][1] else '', c) for i, c in enumerate(row)) + '</tr>'
    h += '</tbody>'
    if foot: h += '<tfoot>' + foot + '</tfoot>'
    return h + '</table></div>'

def tableau_taux(V):
    return table([('Taux', 0), ('Base HT', 1), ('TVA', 1)], [[taux_lab(t), eur(ht), eur(tva)] for t, ht, tva in V])

def totaux(ht, tva, ttc):
    return '<div class="d23__tot"><p><span>Total HT</span><b>%s</b></p><p><span>TVA</span><b>%s</b></p><p class="g"><span>Total TTC</span><b>%s</b></p></div>' % (eur(ht), eur(tva), eur(ttc))

def pied_taux(V, ht, tva, ttc):
    return '<div class="d23__pied">' + tableau_taux(V) + totaux(ht, tva, ttc) + '</div>'

def bouton(libelle, kind='secondaire', icone=None):
    return '<a class="bouton bouton--%s" href="#">%s%s</a>' % (kind, svg(icone) if icone else '', esc(libelle))

LECTURE = 'Lecture seule : la pièce est telle que l’établissement l’a émise ou reçue.'

def etat_ligne(etat=None):
    if etat is None:
        return '<p class="d23__etat"><span>%s</span></p>' % LECTURE
    return '<p class="d23__etat">%s<span>%s</span></p>' % (pastille(etat), LECTURE)

def fil(items):
    """items : (initiales, auteur, quand, texte, reponse_recue)"""
    h = '<p class="d23__qt">Questions et réponses</p><ul class="d23__q">'
    for ini, auteur, quand, texte in items:
        h += '<li><span class="av13">%s</span><span><b>%s</b> · %s<small>%s</small></span></li>' % (ini, esc(auteur), quand, esc(texte))
    return h + '</ul>'

def pied_boutons(etat, extra_avant=()):
    b = list(extra_avant)
    if etat == 'ok': b.append(bouton('Remettre à traiter'))
    if etat in ('todo', 'q'): b.append(bouton('Marquer traitée', 'principal', D_CHECK))
    b.append(bouton('Poser une question', 'secondaire', D_Q))
    b.append(bouton('Fermer'))
    return '<div class="fenetre__pied">' + ''.join(b) + '</div>'

def fenetre_doc(titre, sous, icone, corps, pied):
    return ('<div class="voile voile--centre"><section class="fenetre fenetre-doc" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
            '<div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2>%s</div>'
            '<button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div>'
            '<div class="fenetre__corps">%s</div>%s</section></div>') % (
        svg(icone, 22), esc(titre), ('<p class="fenetre__sous-titre">%s</p>' % esc(sous)) if sous else '', svg(D_X, 20), corps, pied)

# ------------------------------------------------------------------ pages
def lire(p): return open(p, encoding='utf-8').read()

def marques_retirees(h):
    a = h.find('<aside class="annotation"'); b = h.find('</aside>', a) + len('</aside>')
    return h[:a] + h[a:b] + re.sub(r' data-etiquette="[^"]*"', '', h[b:])

def bande(h, items):
    a = h.find('<ul class="annotation__liste">'); b = h.find('</ul>', a)
    assert a > 0 and b > a
    return h[:a] + '<ul class="annotation__liste">' + ''.join('<li>%s</li>' % i for i in items) + h[b:]

def unique(h, old, new):
    assert h.count(old) == 1, (h.count(old), old[:90])
    return h.replace(old, new)

TAIL = '</main></div></div></body></html>'
def poser_fenetre(h, f):
    assert h.count(TAIL) == 1
    return h.replace(TAIL, '</main></div>' + f + '</div></body></html>')

def page_sur(depart, titre, items, fenetre_html, css=CSS_DOC):
    h = lire(IM + depart + '.html')
    t0 = h[h.find('<title>'):h.find('</title>') + 8]
    h = h.replace(t0, '<title>%s · PILIQI</title>' % titre, 1)
    h = marques_retirees(h)
    h = bande(h, items)
    h = unique(h, '</head>', css + '</head>')
    return poser_fenetre(h, fenetre_html)

NOUVEAU = '<b class="marque marque--nouveau">Nouvel écran</b>'
R23 = 'cabinet-hors-des-etablissements.md l. 23'
