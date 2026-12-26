import json, re, html
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
LOT = json.load(open(W + 'lots/W29c.json', encoding='utf-8'))
for e in LOT['pages_a_corriger']:
    s = open(EC + e['chemin'], encoding='utf-8').read()
    t = re.sub(r'<aside\b[^>]*class="annotation".*?</aside>|<script\b.*?</script>|<style\b.*?</style>', ' ', s, flags=re.S)
    attrs = ' '.join(re.findall(r'(?:aria-label|title|alt|data-t|data-r)="([^"]*)"', t))
    vis = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
    for quoi, txt in (('visible', vis), ('attr', attrs)):
        for m in re.finditer(r'[Vv]ente du propriétaire|[Vv]otre vente|[Vv]ous vend|[Jj]e vends|sur 4\b|étape 4|moi-même|magasin', txt):
            print(e['id'], quoi, '…', txt[max(0, m.start() - 60):m.end() + 40])
    if 'moi-même ici' in s:
        print(e['id'], 'HTML contient moi-même ici')
    for h in re.findall(r'(?:href|src)="([^"]*(?:creation-etape-3|cocher-je-vends|C1-refus|C2-refus)[^"]*)"', s):
        print(e['id'], 'lien retiré', h)
