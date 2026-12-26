# Lot W24l : « Mes dossiers » (membres) et « Vos dossiers » (pages « après ») en tableau à colonnes du modèle 209.
import re, sys, os, html, json, subprocess
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24l')
sys.path.insert(1, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24k')
from bs4 import BeautifulSoup
from liste import *
import refaire as K          # refaire.py du lot W24k (tableau, cellules, CSS)
import donnees as D
from marques import sans_marques

AV = W + 'travail/W24l/avant/'
PRINC = [n for n, ch, so, src in LISTE if so in ('principale', 'correction')]

CSS = K.CSS.replace('<style id="w24k">', '<style id="w24l">')
MOBILE = """@media (max-width:760px){
.dos13 tbody tr{grid-template-columns:repeat(6,minmax(0,1fr));gap:9px 12px;padding:12px 4px}
.dos13 td{grid-column:span 2}
.dos13 td:first-child{grid-column:span 4;order:-2}
.dos13 td.ouvrir13{grid-column:span 2;order:-1;justify-self:end;align-self:start}
.dos13 td[data-l="Factures à encaisser"],.dos13 td[data-l="Charges"]{grid-column:span 3;order:5}
.dos13 .role13{white-space:normal}
.dos13 td.vide-ligne13{grid-column:1 / -1;order:0}
}
"""
CSS = CSS.replace('</style>', MOBILE + '</style>')
CSS = CSS.replace('</style>', '@media (min-width:761px) and (max-width:1200px){.dos13--huit{min-width:780px}}\n</style>')

def section(s, titre):
    i = s.index(titre + '</h2>')
    a = s.rfind('<section class="carte">', 0, i)
    b = s.index('</section>', i) + len('</section>')
    assert '<section' not in s[a + 10:b - 10]
    return a, b

def lire(sec):
    rows = D.lignes(sec)
    soup = BeautifulSoup(sec, 'html.parser')
    for r, l in zip(rows, soup.select('div.tab13__ligne')):
        cell = [c for c in l.select('div[role=cell]') if c.get('data-l') == 'Mon rôle'][0]
        r['role_all'] = ''.join(str(c) for c in cell.select_one('.roles13').contents)
    return rows

def cellules(d, avec_fc):
    n = d['dsq']
    etat = d['etat'] + (f'<small>{K.esc(d["note"])}</small>' if d['note'] else '')
    out = ('<tr>'
        f'<td><span class="nom13"><span class="{n}" aria-hidden="true"></span><span class="code13">{d["code"]}</span><b>{K.esc(d["nom"])}</b></span></td>'
        f'<td data-l="SIREN"><span class="nombre-fixe">{d["siren"]}</span></td>'
        f'<td data-l="État de la société">{etat}</td>'
        f'<td data-l="Fin d’exercice">{K.esc(d["fin"])}</td>'
        f'<td class="c13 nb13" data-l="Établissements">{K.esc(d["etabs"])}</td>')
    if avec_fc:
        out += (f'<td data-l="Factures à encaisser">{K.cell_factures(d["fact"])}</td>'
                f'<td data-l="Charges">{K.cell_charges(d["charges"])}</td>')
    out += (f'<td class="nb13" data-l="Lié depuis">{d["lie"]}</td>'
        f'<td data-l="Mon rôle"><span class="roles13">{d["role_all"]}</span></td>'
        '<td class="ouvrir13"><a class="bouton bouton--secondaire" href="#">Ouvrir</a></td></tr>')
    return out

def table(rows, avec_fc=True):
    ds = []
    for r in rows:
        d = D.__dict__  # (inutile, garde la lecture claire)
        d = K.donnees(r)
        d['role_all'] = r['role_all']
        if d['fact'] is None: d['fact'] = '—'
        if d['charges'] is None: d['charges'] = '—'
        ds.append(d)
    cols = [c for c in K.ENTETES if avec_fc or c not in ('Factures à encaisser', 'Charges')]
    cls = 'dos13' + ('' if avec_fc else ' dos13--huit')
    return ('<div class="tw13"><table class="%s">' % cls + K.thead(cols) + '<tbody>' + ''.join(cellules(d, avec_fc) for d in ds) + '</tbody></table></div>')

def table_vide(vide_div):
    n = len(K.ENTETES) + 1
    return ('<div class="tw13"><table class="dos13">' + K.thead() + '<tbody><tr><td class="vide-ligne13" colspan="%d">' % n + vide_div + '</td></tr></tbody></table></div>')

PHRASE_PREMIER = {
 'membre': ' « Mes dossiers » reprend le tableau à colonnes de 209 (dix colonnes, qui défile dans sa carte) : les seuls dossiers où le membre a un rôle, son rôle sur chaque ligne (cabinets.md l. 40).',
 'assistant': ' « Mes dossiers » reprend le tableau à colonnes de 209, sans « Factures à encaisser » ni « Charges », que ces rôles ne lisent pas (cabinets.md l. 40).',
 'vide': ' « Mes dossiers » reprend le tableau de 209, vide, la phrase gardée (cabinets.md l. 40).',
 'proprietaire': ' « Vos dossiers » reprend le tableau à colonnes de 209 ; puces de filtre et « Établissement de facturation » au-dessus.',
}

def maj_bande(s, kind, nouveau_li, remplacements):
    a = s.index('<ul class="annotation__liste">') + len('<ul class="annotation__liste">')
    b = s.index('</aside>', a)
    bande = s[a:b]
    # 1re ligne : ajoute la phrase de disposition
    k = bande.index('</li>')
    bande = bande[:k].rstrip() + PHRASE_PREMIER[kind] + bande[k:]
    for ancien, nouveau in remplacements:
        if isinstance(ancien, re.Pattern):
            bande, n = ancien.subn(nouveau, bande)
        else:
            n = bande.count(ancien); bande = bande.replace(ancien, nouveau)
    return s[:a] + nouveau_li + bande + s[b:]

REMPL = [
 (re.compile(r'(\(SAS [^)]*\) |\(SARL [^)]*\) )?dans la liste des dossiers : « (\d{3} \d{3} \d{3}) · (\d) établissements? ouverts? » (→|devient) « \2 · (\d) établissements? ouverts? »'),
  r'\1dans la liste des dossiers (SIREN \2), colonne « Établissements » : « \3 » \4 « \5 »'),
 ('« lié depuis le 05/01/2027 » devient « lié depuis le 06/01/2027 »', 'dans la liste des dossiers, colonne « Lié depuis », « 05/01/2027 » devient « 06/01/2027 »'),
]

def faire(n, chemin, sorte, maxh=None):
    s = open(AV + chemin, encoding='utf-8').read()
    titre = 'Mes dossiers' if 'Mes dossiers</h2>' in s else 'Vos dossiers'
    a, b = section(s, titre)
    sec = s[a:b]
    nom = chemin.split('/')[-1]
    rows = lire(sec)
    if 'membre-sans-role' in nom:
        i = sec.index('<div class="verif-vide')
        nouvelle = sec[:i] + table_vide(sec[i:-len('</section>')]) + '</section>'
        kind = 'vide'
    else:
        tete = sec[:sec.index('<div class="tab13"')]
        if 'assistante-paie' in nom:
            nouvelle = tete + table(rows, avec_fc=False) + '</section>'; kind = 'assistant'
        elif titre == 'Vos dossiers':
            nouvelle = tete + table(rows) + '</section>'; kind = 'proprietaire'
        else:
            nouvelle = tete + table(rows) + '</section>'; kind = 'membre'
    s = s[:a] + nouvelle + s[b:]
    s = sans_marques(s)
    css = CSS
    if maxh: css = css.replace('</style>', '@media (max-width:640px){main.main{max-height:%dpx;overflow:hidden}}</style>' % maxh)
    assert '<style id="w24l">' not in s
    s = s.replace('</head>', css + '</head>', 1)
    li = ('<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>')
    s = maj_bande(s, kind, li, REMPL)
    return s

if __name__ == '__main__':
    quoi = [int(x) for x in sys.argv[1:]] or PRINC
    for n, ch, so, src in LISTE:
        if n in quoi and so in ('principale', 'correction'):
            out = faire(n, ch, so)
            open(EC + ch, 'w', encoding='utf-8').write(out)
            print('écrit', n, ch, len(out))
    # 2e passe : la page ne dépasse jamais 8190 px à 390 (limite des images) ; le bas de la page n'est coupé que si c'est inévitable
    chs = [ch for n, ch, so, src in LISTE if n in quoi and so in ('principale', 'correction')]
    env = dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g']).decode().strip())
    r = json.loads(subprocess.check_output(['node', W + 'travail/W24l/nat2.js'] + chs, env=env))
    for n, ch, so, src in LISTE:
        if ch in r:
            permis = 8190 - r[ch]['top'] - 4
            maxh = min(r[ch]['nat'], permis)
            out = faire(n, ch, so, maxh)
            open(EC + ch, 'w', encoding='utf-8').write(out)
            print('hauteur', n, ch, r[ch], '->', maxh, '(coupée)' if r[ch]['nat'] > permis else '')
