import sys, json, re, html
sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/outils")
from meta import *
from bs4 import BeautifulSoup
OUT = "/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23/"
B = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/outils/build.json'))
info = B['info']
G = gallery()
soup = BeautifulSoup(open(D23 + '/index.html', encoding='utf8').read(), 'html.parser')
codes = {}
for li in soup.select('ul li a[href^="#sec-"]'):
    t = li.get_text(' ', strip=True)
    m = re.match(r'^(\S+) · (.*)$', t)
    if m:
        codes[m.group(1)] = m.group(2)
def code_of(n):
    return re.match(r'^([A-Z]+\d+\.\d+)', n).group(1)
pages_by_code = {}
for n in info:
    pages_by_code.setdefault(code_of(n), []).append(n)
for c in pages_by_code:
    assert c in codes or c == 'N23.7', c
codes.setdefault('N23.7', 'Pages d’erreur du serveur')

PARCOURS = [
 ("Lien de paiement d’une facture (côté vendeur)", "Le vendeur ouvre la fiche d’une facture, crée le lien, envoie la facture, note un remboursement ou conteste un paiement.",
  ['E23.1', 'E23.3', 'E23.2', 'E23.6', 'N23.13', 'E23.8']),
 ("Compte Stripe (Stripe Connect)", "Le propriétaire connecte, confirme, coupe son compte Stripe ; l’état du compte se lit dans chaque établissement.",
  ['E23.10', 'N23.5', 'N23.8', 'N23.11', 'N23.12', 'N23.1', 'N23.9', 'N23.7']),
 ("Page publique du lien (côté client)", "Ce que voit le client qui ouvre le lien : choix des traceurs, page de Stripe, retours de Stripe.",
  ['N23.3', 'N23.4']),
 ("Banque, versements et écritures", "Les versements de Stripe à affecter, côté société et côté cabinet.",
  ['E23.7', 'N23.10', 'R23.1', 'R23.2']),
 ("Tableaux de bord, listes et journal", "« À faire », liste des paiements, clôture du jour, journal d’audit.",
  ['E23.9', 'F23.1', 'E23.11']),
 ("E-mails reçus", "Alertes envoyées au propriétaire ou au vendeur.",
  ['EM23.1', 'EM23.2', 'EM23.3']),
]
used = set(c for _, _, cs in PARCOURS for c in cs)
assert used == set(pages_by_code), (used ^ set(pages_by_code))
nscreens = len(pages_by_code); npages = len(info)

def esc(x): return html.escape(x, quote=True)
CSS = """
:root{--bg:#f7f8fa;--fg:#14202b;--mut:#5b6876;--card:#fff;--ln:#dde3ea;--ac:#0f6e56;--acbg:#e6f4ef;--warn:#b45309}
@media (prefers-color-scheme:dark){:root{--bg:#0f151b;--fg:#e8edf2;--mut:#a3afbb;--card:#18212a;--ln:#2a3641;--ac:#5fd0ad;--acbg:#12342b;--warn:#f2a54a}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
.w{max-width:980px;margin:0 auto;padding:24px 16px 64px}
h1{font-size:26px;margin:0 0 4px}h2{font-size:19px;margin:32px 0 4px}h3{font-size:16px;margin:0}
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
parts = []
parts.append('<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">')
parts.append('<title>Maquette cliquable · partie 23 · essai</title><style>%s</style></head><body><div class="w">' % CSS)
parts.append('<h1>Maquette cliquable · partie 23 · essai</h1>')
parts.append('<p class="m">Paiement d’une facture par un lien Stripe : %d écrans, %d pages (état ou compte différent d’un même écran = une page). Les écrans sont ceux déjà dessinés et acceptés ; seuls les boutons sont devenus des liens.</p>' % (nscreens, npages))
parts.append('<a class="go" href="N23.8-compte-de-la-societe-non-branche.html">Commencer</a>')
parts.append('<p class="m">Début du parcours : le propriétaire n’a pas encore connecté son compte Stripe (« Compte Stripe de la société : non connecté »). Les autres points d’entrée sont dans la liste ci-dessous.</p>')
parts.append('<div class="leg"><p><b>Comment lire les pages.</b> Un bouton qui mène à un écran dessiné de la partie 23 est un lien. <b class="o">Contour orange en tirets (« Écran à dessiner »)</b> : l’écran du résultat n’existe pas encore. <b>Grisé (« Hors de l’essai »)</b> : le résultat est un écran d’une autre partie de la maquette, ou une entrée de menu qui sort de la partie 23. Un geste qui ne change que l’affichage (onglet, filtre, copier) n’a pas de page. En bas à gauche de chaque page, « ← Index de l’essai » revient ici ; les notes du dessin sont dans un bloc fermé en bas de page.</p></div>')
for ti, de, cs in PARCOURS:
    parts.append('<h2>%s</h2><p class="m">%s</p>' % (esc(ti), esc(de)))
    for c in cs:
        pg = sorted(pages_by_code[c])
        parts.append('<div class="card"><h3><span class="c">%s</span> · %s</h3><ul class="s">' % (esc(c), esc(codes[c])))
        for n in pg:
            parts.append('<li><a href="%s.html">%s</a></li>' % (esc(n), esc(info[n]['title'])))
        parts.append('</ul></div>')
parts.append('</div></body></html>')
open(OUT + 'index.html', 'w', encoding='utf8').write('\n'.join(parts))
json.dump(dict(nscreens=nscreens, npages=npages, codes=codes, pages_by_code=pages_by_code), open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/outils/index.json', 'w'), ensure_ascii=False)
print('index écrit', nscreens, 'écrans', npages, 'pages')
