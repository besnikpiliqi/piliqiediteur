# Redessin de la liste des dossiers de l'accueil du cabinet (lot W24k) : tableau à colonnes du modèle 209.
import re, sys, html
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24k')
from bs4 import BeautifulSoup
from pages import *
from donnees import section_dossiers, lignes

ICON = '<svg class="i" width="{n}" height="{n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{p}"/></svg>'
P_OK = 'M9 12.75 11.25 15 15 9.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z'
P_NO = 'M8.625 12a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H8.25m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0H12m4.125 0a.375.375 0 1 1-.75 0 .375.375 0 0 1 .75 0Zm0 0h-.375M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z'
P_SHIELD = 'M9 12.75 11.25 15 15 9.75m-3-7.036A11.959 11.959 0 0 1 3.598 6 11.99 11.99 0 0 0 3 9.749c0 5.592 3.824 10.29 9 11.623 5.176-1.332 9-6.03 9-11.622 0-1.31-.21-2.571-.598-3.751h-.152c-3.196 0-6.1-1.248-8.25-3.285Z'
P_LOCK = 'M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z'
def ic(p, n=20): return ICON.format(n=n, p=p)

CSS = '''<style id="w24k">
.tw13{overflow-x:auto;margin:0 -22px;padding:0 10px;min-width:0}
.dos13{width:100%;border-collapse:collapse;font-size:13px;line-height:18px;color:var(--tx)}
.dos13 th{padding:9px 4px;text-align:left;vertical-align:bottom;font:600 12px/16px var(--f-b);color:var(--tx2);background:var(--m1-fond-doux);border-bottom:1px solid var(--m1-trait)}
.dos13 th.etab13{white-space:nowrap}
.dos13 th:first-child{border-top-left-radius:10px;padding-left:10px}
.dos13 th:last-child{border-top-right-radius:10px}
.dos13 td{padding:11px 4px;vertical-align:top;border-bottom:1px solid var(--m1-trait)}
.dos13 td:first-child{padding-left:10px}
.dos13 tbody tr:last-child td{border-bottom:0}
.dos13 tbody tr:hover td{background:var(--m1-fond-doux)}
.dos13 .nom13{display:flex;flex-wrap:wrap;align-items:flex-start;gap:3px 6px;min-width:0}
.dos13 .nom13 .dsq{margin-top:6px}
.dos13 .nom13 .code13{min-width:36px;padding:0 5px}
.dos13 .nom13 b{font-weight:650;font-size:13.5px;line-height:18px;flex:1 1 90px;min-width:0}
.dos13 .nom13 small{flex:1 1 100%;margin:0}
.dos13 small{display:block;margin-top:3px;font-size:12px;line-height:16px;color:var(--tx2)}
.dos13 .c13{text-align:center}
@media (min-width:761px){.dos13 td[data-l="Charges"]{min-width:90px}}
.dos13 .nb13{font-variant-numeric:tabular-nums;white-space:nowrap}
.dos13 .retard13{color:var(--m1-dan-texte);font-weight:600}
.dos13 .vide13{color:var(--tx2)}
.dos13 .bouton{min-height:30px;padding:4px 10px;font-size:13px}
.dos13 .geste-refuse13{min-height:30px;padding:0 9px;font-size:13px}
.dos13 .geste-refuse13 .i{width:14px;height:14px}
.dos13 .pastille{font-size:12px;padding:2px 8px;min-height:22px;white-space:normal;line-height:15px}
.dos13 .role13{font-size:12px;padding:2px 7px;white-space:normal;line-height:15px}
.dos13 a.lien-discret{font-weight:600}
.dos13 a.lien-discret+a.lien-discret{display:block;margin-top:3px}
.dos13 td.vide-ligne13{padding:0}
.dos13 td.vide-ligne13 .verif-vide{padding:22px 18px}
@media (min-width:761px) and (max-width:1200px){.dos13{min-width:900px}
.dos13 th:last-child,.dos13 td:last-child{position:sticky;right:0;background:var(--sf);box-shadow:-10px 0 10px -10px rgba(16,24,40,.25)}
.dos13 th:last-child{background:var(--m1-fond-doux)}}
@media (min-width:761px) and (max-width:1200px){.dos13--simple{min-width:640px}}
@media (max-width:760px){
.tw13{margin:0 -22px;padding:0 14px}
.dos13,.dos13--simple{min-width:0!important}
.dos13 thead{display:none}
.dos13,.dos13 tbody{display:block}
.dos13 tbody tr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px 14px;padding:14px 4px;border-bottom:1px solid var(--m1-trait)}
.dos13 tbody tr:last-child{border-bottom:0}
.dos13 td,.dos13 td:first-child{display:block;padding:0;border:0;min-width:0;background:none}
.dos13 tbody tr:hover td{background:none}
.dos13 td[data-l]::before{content:attr(data-l);display:block;margin-bottom:2px;font-size:11.5px;line-height:15px;font-weight:600;color:var(--tx2)}
.dos13 td:first-child,.dos13 td.ouvrir13,.dos13 td.vide-ligne13{grid-column:1 / -1}
.dos13 td.ouvrir13{position:static;box-shadow:none;background:none}
.dos13 .c13{text-align:left}
}
.etapes13{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.etapes13 li{display:flex;gap:12px;align-items:flex-start;font-size:14px;line-height:20px}
.etapes13 .ok,.etapes13 .no{flex:none;display:grid;place-items:center;width:24px;height:24px}
.etapes13 .ok{color:var(--m1-ok-texte)}
.etapes13 .no{color:var(--tx2)}
.etapes13 li>div{min-width:0}
.etapes13 a.lien-discret{text-decoration:underline;text-underline-offset:3px;overflow-wrap:anywhere}
.etapes13 .pastille{margin-left:8px;min-height:22px;padding:1px 9px;font-size:12px;vertical-align:1px}
.etapes13 p{margin:2px 0 0;font-size:13.5px;line-height:19px;color:var(--tx2)}
.etapes13 p .bouton{margin-top:8px}
.verif13 p{margin:0;font-size:14px;line-height:20px;color:var(--tx)}
</style>'''

def esc(t): return html.escape(t, quote=False)

def donnees(r):
    """Champs d'une ligne, lus du petit texte sous le nom."""
    sm = r['small']
    d = dict(r)
    m = re.search(r'(\d+) établissements? ouverts?', sm)
    d['etabs'] = m.group(1) if m else ('Aucun' if 'aucun établissement ouvert' in sm else '—')
    m = re.search(r'[Ff]in d’exercice (\w+)', sm)
    d['fin'] = m.group(1).capitalize() if m else '—'
    m = re.search(r'lié depuis le (\d\d/\d\d/\d{4})', sm)
    d['lie'] = m.group(1) if m else '—'
    note = None
    if ' | ' in sm:
        note = sm.split(' | ', 1)[1]
        note = re.sub(r'^Fin d’exercice \w+ · lié depuis le \S+$', '', note)
    d['note'] = note or None
    return d

LIEN = '<a class="lien-discret" href="#">{}</a>'
def cell_factures(f):
    if not f or f == '—': return '<span class="vide13">—</span>'
    m = re.match(r'^(\d+ · [\d  ,]+ €), (dont [\d  ,]+ € en retard)$', f)
    assert m, f
    return f'<span class="nb13">{esc(m.group(1))}</span><small class="retard13">{esc(m.group(2))}</small>'
def cell_charges(c):
    if not c or c == '—': return '<span class="vide13">—</span>'
    parts = [p.strip() for p in c.split(' · ')]
    out = []
    for p in parts:
        out.append(LIEN.format(esc(p[0].upper() + p[1:])))
    return ''.join(out)

def ligne_complete(d):
    n = d['dsq']
    etat = d['etat'] + (f'<small>{esc(d["note"])}</small>' if d['note'] else '')
    return ('<tr>'
        f'<td><span class="nom13"><span class="{n}" aria-hidden="true"></span><span class="code13">{d["code"]}</span><b>{esc(d["nom"])}</b></span></td>'
        f'<td data-l="SIREN"><span class="nombre-fixe">{d["siren"]}</span></td>'
        f'<td data-l="État de la société">{etat}</td>'
        f'<td data-l="Fin d’exercice">{esc(d["fin"])}</td>'
        f'<td class="c13 nb13" data-l="Établissements">{esc(d["etabs"])}</td>'
        f'<td data-l="Factures à encaisser">{cell_factures(d["fact"])}</td>'
        f'<td data-l="Charges">{cell_charges(d["charges"])}</td>'
        f'<td class="nb13" data-l="Lié depuis">{d["lie"]}</td>'
        f'<td data-l="Mon rôle"><span class="roles13">{d["role"]}</span></td>'
        '<td class="ouvrir13"><a class="bouton bouton--secondaire" href="#">Ouvrir</a></td></tr>')

ENTETES = ['Dossier', 'SIREN', 'État de la société', 'Fin d’exercice', 'Établissements', 'Factures à encaisser', 'Charges', 'Lié depuis', 'Mon rôle']
def thead(cols=ENTETES, ouvrir=True):
    h = ''.join(('<th scope="col" class="etab13">%s</th>' if c == 'Établissements' else '<th scope="col">%s</th>') % c for c in cols)
    if ouvrir: h += '<th scope="col" aria-label="Ouvrir"></th>'
    return f'<thead><tr>{h}</tr></thead>'

def table_complete(rows):
    ds = [donnees(r) for r in rows]
    for d in ds:
        if d['fact'] is None: d['fact'] = '—'
        if d['charges'] is None: d['charges'] = '—'
        if 'non lié' in d['small'] and d['etabs'] == '—': pass
    return ('<div class="tw13"><table class="dos13">' + thead() + '<tbody>' + ''.join(ligne_complete(d) for d in ds) + '</tbody></table></div>')

def table_suspendu(rows):
    out = []
    for r in rows:
        d = donnees(r)
        sm = r['small'].replace('SIREN ' + r['siren'], '').strip(' ·')
        out.append('<tr>'
            f'<td><span class="nom13"><span class="{d["dsq"]}" aria-hidden="true"></span><span class="code13">{d["code"]}</span><span><b>{esc(d["nom"])}</b><small>SIREN <span class="nombre-fixe">{d["siren"]}</span> · {esc(sm)}</small></span></span></td>'
            f'<td data-l="État de la société">{d["etat"]}</td><td data-l="Mon rôle"><span class="roles13">{d["role"]}</span></td>'
            f'<td class="ouvrir13"><span class="geste-refuse13">{ic(P_LOCK,15)}Ouvrir</span></td></tr>')
    return ('<div class="tw13"><table class="dos13 dos13--simple">' + thead(['Dossier', 'État de la société', 'Mon rôle']) + '<tbody>' + ''.join(out) + '</tbody></table></div>')

def table_vide(vide_div, bouton_div):
    n = len(ENTETES) + 1
    return ('<div class="tw13"><table class="dos13">' + thead() + '<tbody><tr><td class="vide-ligne13" colspan="%d">' % n + vide_div + bouton_div.replace('<div style="margin-top:14px">', '<div style="margin:0 18px 18px">') + '</td></tr></tbody></table></div>')

def liste_etapes(ol_html, marge=True):
    soup = BeautifulSoup(ol_html, 'html.parser')
    lis = []
    for li in soup.select('li.verif-etape'):
        fait = 'verif-etape--fait' in li['class']
        nom = li.select_one('.verif-etape__nom').get_text(strip=True)
        det = li.select_one('.verif-etape__detail')
        det_html = ''.join(str(c) for c in det.contents) if det else ''
        past = li.select_one('.pastille')
        if fait:
            ico = f'<span class="ok" role="img" aria-label="Faite">{ic(P_OK,24)}</span>'
            pas = ''
        else:
            ico = f'<span class="no" role="img" aria-label="{esc(past.get_text(strip=True))}">{ic(P_NO,24)}</span>'
            pas = str(past)
        lis.append(f'<li>{ico}<div><a class="lien-discret" href="#">{esc(nom)}</a>{pas}' + (f'<p>{det_html}</p>' if det_html else '') + '</div></li>')
    st = ' style="margin-top:16px"' if marge else ''
    return f'<ol class="etapes13"{st}>' + ''.join(lis) + '</ol>'

def carte_verification(texte, siren):
    return ('<section class="carte verif13"><div class="carte__tete"><h2 class="carte__titre">' + ic(P_SHIELD) + 'Vérification du cabinet</h2></div>'
            f'<p>{texte}</p><p>SIREN : <span class="nombre-fixe">{siren}</span></p></section>')

MARQUES = [
 (r'<span style="outline:2px dashed #b45309;outline-offset:2px;border-radius:3px">\s*(.*?)</span>', r'\1'),
]

def maj_bande(s, nouveau_li, remplacements):
    a = s.index('<ul class="annotation__liste">') + len('<ul class="annotation__liste">')
    b = s.index('</aside>', a)
    bande = s[a:b]
    for ancien, nouveau in remplacements:
        if isinstance(ancien, re.Pattern):
            bande, n = ancien.subn(nouveau, bande)
        else:
            n = bande.count(ancien); bande = bande.replace(ancien, nouveau)
        if n == 0: print('   (rien à changer dans la bande pour)', str(ancien)[:70])
    return s[:a] + nouveau_li + bande + s[b:]

LI_NEUF = '<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>'

BANDE_COMMUNE = [
 ('montre le nombre ouvert au lien, jamais 0, dit sous le nom du dossier ; colonne « Mon rôle » ajoutée ; « SIREN », « Fin d’exercice » et « Lié depuis » passent aussi sous le nom du dossier.',
  'montre le nombre ouvert au lien, jamais 0, dans sa colonne ; colonne « Mon rôle » ajoutée ; « SIREN », « Fin d’exercice » et « Lié depuis » gardent chacun leur colonne, comme dans le tableau de 209, avec en plus le détail d’état des dossiers non liés sous leur état.'),
 (re.compile(r'(\(SAS [^)]*\) |\(SARL [^)]*\) )?dans la liste des dossiers : « (\d{3} \d{3} \d{3}) · (\d) établissements? ouverts? » (→|devient) « \2 · (\d) établissements? ouverts? »'),
  r'\1dans la liste des dossiers (SIREN \2), colonne « Établissements » : « \3 » \4 « \5 »'),
]

def construire(n, chemin, sorte):
    src = open(W + 'travail/W24k/avant/' + chemin, encoding='utf-8').read()
    s = src
    # 1. liste des dossiers
    a, b = section_dossiers(s)
    sec = s[a:b]
    rows = lignes(sec)
    nom = chemin.split('/')[-1]
    tete = sec[:sec.index('<div class="tab13"')] if '<div class="tab13"' in sec else None
    rem = list(BANDE_COMMUNE)
    if 'accueil-cabinet-non-actif' in nom:
        nouvelle = tete + table_complete(rows) + '</section>'
        for r in rows: pass
    elif 'accueil-cabinet-suspendu' in nom:
        nouvelle = tete + table_suspendu(rows) + '</section>'
    elif 'accueil-sans-dossier' in nom:
        i = sec.index('<div class="verif-vide'); j = sec.index('<div style="margin-top:14px">')
        nouvelle = sec[:i] + table_vide(sec[i:j], sec[j:-len('</section>')]) + '</section>'
    else:
        nouvelle = tete + table_complete(rows) + '</section>'
    s = s[:a] + nouvelle + s[b:]
    return s, rows, rem

if __name__ == '__main__':
    pass
