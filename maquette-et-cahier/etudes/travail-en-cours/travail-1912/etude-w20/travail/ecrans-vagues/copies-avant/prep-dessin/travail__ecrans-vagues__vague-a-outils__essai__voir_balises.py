import os, re, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
f = [x for x in os.listdir(EC + 'images-module-06') if x.startswith('N6.10-caisse-securisee') and x.endswith('.html')][0]
s = open(EC + 'images-module-06/' + f, encoding='utf-8').read()
m = re.search(r'<nav\b[^>]*(?:class="side|id="side"|aria-label="Menu principal")[^>]*>(.*?)</nav>', s, re.S)
i = m.group(1).find('Ventes')
print(m.group(1)[i - 200:i + 700])
b = re.search(r'<aside\b[^>]*class="annotation"[^>]*>.*?</aside>', s, re.S).group(0)
print(b[:900])
t = open(EC + 'images-module-1d/images-module-2-T3-transmission-acceptee.html', encoding='utf-8').read()
for k in ['Cochez', 'se décoche à chaque', 'Voir les établissements', 'Signez les attestations']:
    j = t.find(k)
    print('==', k, t[j - 300:j + 200].replace('\n', ' ') if j >= 0 else 'ABSENT')
