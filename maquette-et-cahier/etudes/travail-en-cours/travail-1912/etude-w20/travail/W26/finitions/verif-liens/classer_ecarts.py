"""Classe les écarts de destination (avant W26 → maintenant) par les tests absolus : bon→faux, faux→bon, faux→faux, bon→bon."""
import json, os, re, sys, collections
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur'
OUT = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/finitions/verif-liens/'
sys.path.insert(0, M); os.chdir(M)
import decisions, commun
ONG = ['Synthèse', 'Fiche', 'Pièces', 'Ventes et achats', 'Charges', 'Banque', 'Écritures', 'Comptes', 'TVA', 'Contrôles',
       'Paie et DSN', 'Juridique', 'Conseil et IS', 'Mission', 'Échanges']
APRES = re.compile(r'apres|validee|-note|ajoutee|supprimee|corrigee|produit|remis|fige|etat-', re.I)
pages = {}
for nn in sorted(os.listdir('parties')):
    if os.path.isfile('parties/%s/inventaire.json' % nn):
        for p in json.load(open('parties/%s/inventaire.json' % nn))['pages']:
            pages[nn + ':' + p['page']] = p
def actif(p):
    for e in p['elements']:
        cl = e.get('classes') or []
        if e['libelle'] in ONG and ('filtre--actif' in cl or 'on' in cl):
            return e['libelle']
def dossier(p):
    for x in p.get('menu_actif') or []:
        m = re.match(r'(\d{4}) ', x)
        if m: return m.group(1)
def juger(src, el, zone, eff):
    p = pages[src]
    if eff[0] != 'lien': return ['sans destination (%s)' % eff[0]]
    q = pages.get(eff[1])
    if not q: return ['cible inconnue']
    df = []
    if not commun.meme_compte(p['compte'], q['compte']) and not commun.passage_entre_espaces(p['compte'], q['compte']): df.append('autre compte')
    d = dossier(p)
    if zone == 'menu' and re.match(r'\d{4} ', el):
        if dossier(q) != el[:4]: df.append('autre dossier')
        if actif(q) != 'Synthèse': df.append('pas la Synthèse')
    elif p['sp'] == 'cab' and d and el in ONG:
        if dossier(q) != d: df.append('autre dossier')
        if actif(q) != el: df.append('autre onglet')
    if q['a_fenetre']: df.append('fenêtre ouverte')
    if APRES.search(eff[1].split(':', 1)[1]): df.append('état d’après un geste')
    return df
e = json.load(open(OUT + 'ecarts-effectifs-avec-menus.json'))
cl = collections.Counter(); det = collections.defaultdict(collections.Counter); out = []
for x in e:
    if x['fenetre']: continue  # bouton au fond d'une fenêtre ouverte : pas cliquable
    src = x['partie'] + ':' + x['page']
    a = juger(src, x['libelle'], x['zone'], x['avant']); b = juger(src, x['libelle'], x['zone'], x['apres'])
    k = ('bon' if not a else 'faux') + '→' + ('bon' if not b else 'faux')
    cl[(x['zone'] == 'menu', k)] += 1
    if k in ('bon→faux', 'faux→faux'):
        det[k][(x['zone'], x['libelle'][:24], x['avant'][1] and x['avant'][1][-40:] or x['avant'][0], (x['apres'][1] or x['apres'][0])[-48:], ','.join(b))] += 1
    out.append(dict(x, juge_avant=a, juge_apres=b, classe=k))
json.dump(out, open(OUT + 'ecarts-classes.json', 'w'), ensure_ascii=False, indent=0)
print(cl)
for k in ('bon→faux', 'faux→faux'):
    print('==', k)
    for t, v in det[k].most_common(45): print(v, t)
