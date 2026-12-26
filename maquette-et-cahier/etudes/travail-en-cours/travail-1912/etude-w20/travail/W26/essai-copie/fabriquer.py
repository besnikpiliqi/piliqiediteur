"""Essai de la porte : fabrique, dans la copie (W26_EC), une page jetable par sorte, selon les consignes W26a."""
import json, os, re, sys, time
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26')
import barres as B
EC = B.EC.rstrip('/') + '/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
lot = json.load(open(W + 'lots/W26a.json'))
ids = sys.argv[1:]
def lire(p):
    with open(p, encoding='utf-8', newline='') as f: return f.read()
def contenu_apres(s, bloc):
    """Garde tout jusqu'à la ligne du rôle comprise, met `bloc` après, retire les frères qui suivent dans le même parent."""
    p = B.P(s); p.feed(s); p.close()
    ri = next(n for n in p.nodes if n['tag'] == 'p' and n['attrs'].get('class') == 'roles-ici13')
    par = ri['parent']
    sib = par['children']; k = sib.index(ri)
    fin = sib[-1]['end'] if k + 1 < len(sib) else ri['end']
    return s[:ri['end']] + bloc + s[fin:]
for e in lot['ecrans']:
    if e['id'] not in ids: continue
    s = lire(EC + e['cadre'])
    ann = re.search(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', s, re.S)
    s = s.replace(ann.group(0), '') if ann else s
    _, bs, _ = B.barres_src(s); b = bs[0]
    # allumer l'onglet
    for it in reversed(b['items']):
        h = s[it['start']:it['end']]
        lab = re.sub(r'\d+$', '', it['lab']).strip()
        if b['tag'] == 'div':
            h2 = h.replace('class="filtre filtre--actif"', 'class="filtre"')
            if lab == e['onglet']: h2 = h2.replace('class="filtre"', 'class="filtre filtre--actif"', 1)
        else:
            h2 = h.replace('aria-current="page" class="tab on"', 'class="tab"')
            if lab == e['onglet']: h2 = h2.replace('class="tab"', 'aria-current="page" class="tab on"', 1)
        s = s[:it['start']] + h2 + s[it['end']:]
    if e['sorte'] == 'refus-role':
        bloc = '<section class="carte"><div class="vide14"><b>Cette page n’est pas ouverte à votre compte.</b></div></section>'
    elif e['sorte'] == 'mission-non-prevue':
        mot = {'Paie et DSN': 'la paie', 'Juridique': 'le juridique', 'Conseil et IS': 'le conseil'}[e['onglet']]
        bloc = '<section class="bandeau"><p class="bandeau__texte">La lettre de mission de ce dossier ne prévoit pas %s.</p></section>' % mot
    elif e['sorte'] == 'lien-termine':
        bloc = '<section class="bandeau"><p class="bandeau__texte">Le lien avec Café Rivoli a pris fin le 30/11/2027 : sa paie ne se lit plus ici.</p></section>'
    elif e['onglet'] == 'Paie et DSN':
        bloc = '<section class="carte"><p>Totaux du mois et état des DSN seulement</p><button class="btn">Voir le compte rendu</button></section>'
    else:
        bloc = '<section class="carte"><p>Lecture seule · Le propriétaire du cabinet lit le juridique sans aucun geste.</p><a class="btn" href="#">Voir le document</a></section>'
    s = contenu_apres(s, bloc)
    if e['sorte'] == 'refus-role':
        # rien entre la barre et la ligne du rôle (ni bandeau du dossier)
        _, bs2, _ = B.barres_src(s); fin = [x for x in bs2 if not x['note']][0]['end']
        k = s.index('<p class="roles-ici13">')
        s = s[:fin] + s[k:]
    s = re.sub(r'<title>.*?</title>', '<title>%s · %s · essai · PILIQI</title>' % (e['onglet'], e['page_nouvelle'][-20:]), s, count=1, flags=re.S)
    bande = ('<aside class="annotation" aria-label="Annotation de maquette"><ul><li><b class="marque marque--nouveau">Nouvel écran</b> · essai '
             '(missions-du-cabinet.md l. 15).</li></ul></aside>')
    s = s.replace('</main>', bande + '</main>', 1)
    f = EC + e['dossier'] + '/' + e['page_nouvelle'] + '.html'
    with open(f, 'w', encoding='utf-8', newline='') as h: h.write(s)
    time.sleep(0.05)
    for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
        open(EC + e['dossier'] + '/%s-%s.webp' % (e['page_nouvelle'], v), 'wb').write(b'RIFF')
    print('fabriquée', e['id'], e['page_nouvelle'])
