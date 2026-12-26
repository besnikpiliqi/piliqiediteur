"""Finitions W26 : docstring de relier.py et marque « Autre exemple » des entrées de menu « au plus proche » (decisions.py)."""
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/'
f = M + 'relier.py'
t = open(f, encoding='utf-8').read()
old = "virtuelle `roles` (menus de référence) ne sont jamais une page d'arrivée.\"\"\""
new = ("virtuelle `roles` (menus de référence) ne sont jamais une page d'arrivée.\n\n"
       "Finitions W26 (22/12/2026) : une entrée de dossier « NNNN Nom » du menu du cabinet mène à l'accueil du dossier (onglet\n"
       "« Synthèse ») du même compte, pris dans ACCUEILS_DES_DOSSIERS, sinon à celui d'un autre membre du cabinet pour le même\n"
       "dossier, marqué « |x » ; un titre qui dit un état d'après un geste (« noté », « validée »…) est un état particulier ;\n"
       "un lien de contenu « au plus proche » vers une autre partie porte « |x ».\"\"\"")
if 'Finitions W26 (22/12/2026) : une entrée de dossier' not in t:
    assert t.count(old) == 1
    t = t.replace(old, new)
    open(f, 'w', encoding='utf-8').write(t)
f = M + 'decisions.py'
t = open(f, encoding='utf-8').read()
old = ("            if x['action'] == 'page' and x['cible'] != n and e['zone'] in ('menu', 'entete') \\\n"
       "                    and menu_autre_exemple(p['compte'], pages[x['cible']]['compte']):\n"
       "                x['autre_exemple'] = True\n")
new = ("            # finitions W26 (22/12/2026) : ou, posée « au plus proche » à la main, vers un autre compte du même côté\n"
       "            # (accueil d'un dossier pris chez un autre membre du cabinet)\n"
       "            if x['action'] == 'page' and x['cible'] != n and e['zone'] in ('menu', 'entete') \\\n"
       "                    and (menu_autre_exemple(p['compte'], pages[x['cible']]['compte'])\n"
       "                         or x.get('au_plus_proche') and x['source'] != 'mecanique'\n"
       "                         and autre_exemple(p['compte'], pages[x['cible']]['compte'])):\n"
       "                x['autre_exemple'] = True\n")
if 'finitions W26 (22/12/2026) : ou, posée' not in t:
    assert t.count(old) == 1, t.count(old)
    t = t.replace(old, new)
    open(f, 'w', encoding='utf-8').write(t)
print('ok')
