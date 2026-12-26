"""Contrôle absolu des onglets de dossier et des entrées de dossier du menu (espace du cabinet) : la cible effective
est-elle une page du même compte, du même dossier, à l'onglet attendu, sans fenêtre ouverte, sans état d'après un geste ?
N'écrit que dans finitions/verif-liens/ (copie de relecture-finale/outils/onglets_absolus.py)."""
import json, os, re, sys, collections
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
OUT = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/finitions/verif-liens/'
sys.path.insert(0, M); os.chdir(M)
import decisions, commun
ONG = ['Synthèse', 'Fiche', 'Pièces', 'Ventes et achats', 'Charges', 'Banque', 'Écritures', 'Comptes', 'TVA', 'Contrôles',
       'Paie et DSN', 'Juridique', 'Conseil et IS', 'Mission', 'Échanges']
APRES = re.compile(r'apres|-apres|validee|note|ajoutee|supprimee|corrigee|produit|remis|fige|depot-note|etat-', re.I)
rel = json.load(open('_reliure.json'))['liens']
pages, finals = {}, {}
for nn in sorted(os.listdir('parties')):
    if not os.path.isfile('parties/%s/inventaire.json' % nn): continue
    inv, dec = decisions.charger(nn)
    finals[nn] = decisions.fusionner(inv, dec)[0]
    for p in inv['pages']:
        pages[nn + ':' + p['page']] = p
def actif(p):
    for e in p['elements']:
        cl = e.get('classes') or []
        if e['libelle'] in ONG and ('filtre--actif' in cl or ('tab' in cl and 'on' in cl) or 'on' in cl):
            return e['libelle']
    return None
def dossier(p):
    for x in p.get('menu_actif') or []:
        m = re.match(r'(\d{4}) ', x)
        if m: return m.group(1)
    return None
def cible(nn, pg, e):
    x = finals[nn][pg][e['i']]
    if x['action'] == 'page': return nn + ':' + x['cible']
    if x['action'] == 'hors':
        l = rel.get(nn, {}).get(pg, {}).get(str(e['i']))
        return l.replace('|x', '') if l else None
    return x['action']
res = []
for k, p in pages.items():
    if p['sp'] != 'cab': continue
    nn, pg = k.split(':', 1)
    d = dossier(p)
    if not d: continue
    for e in p['elements']:
        estmenu = e['zone'] == 'menu' and re.match(r'\d{4} ', e['libelle'])
        estong = e['zone'] == 'contenu' and e['libelle'] in ONG and d
        if not (estmenu or estong): continue
        if p['a_fenetre'] and e['zone'] != 'fenetre': continue  # fond d'une fenêtre : pas cliquable
        t = cible(nn, pg, e)
        attendu_dossier = e['libelle'][:4] if estmenu else d
        attendu_onglet = 'Synthèse' if estmenu else e['libelle']
        if estong and e['libelle'] == actif(p):
            continue
        if t in (None, 'affichage', 'sans_effet', 'a_dessiner'):
            res.append({'page': k, 'compte': p['compte'], 'element': e['libelle'], 'zone': e['zone'], 'cible': t, 'defauts': ['sans destination (%s)' % t]})
            continue
        q = pages.get(t)
        if not q:
            res.append({'page': k, 'compte': p['compte'], 'element': e['libelle'], 'zone': e['zone'], 'cible': t, 'defauts': ['cible inconnue']}); continue
        df = []
        if not commun.meme_compte(p['compte'], q['compte']): df.append('autre compte : ' + q['compte'][:30])
        if dossier(q) != attendu_dossier: df.append('autre dossier : %s' % dossier(q))
        if actif(q) != attendu_onglet: df.append('onglet %s au lieu de %s' % (actif(q), attendu_onglet))
        if q['a_fenetre']: df.append('fenêtre ouverte')
        if APRES.search(t.split(':', 1)[1]): df.append('état d’après un geste')
        if df:
            res.append({'page': k, 'compte': p['compte'], 'element': e['libelle'], 'zone': e['zone'], 'cible': t, 'defauts': df})
json.dump(res, open(OUT + 'onglets-absolus.json', 'w'), ensure_ascii=False, indent=0)
print(len(res))
c = collections.Counter()
for r in res:
    for x in r['defauts']:
        c[(r['zone'], re.sub(r' : .*', '', x) if 'compte' in x else x[:40])] += 1
for k, v in c.most_common(40): print(v, k)
