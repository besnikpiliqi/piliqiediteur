import json, re, difflib
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
d=json.load(open(W+'/lots/W29f.json'))
vu={}
for e in d['pages_a_corriger']:
    a=open(W+'/'+d['copies_avant'].rstrip('/')+'/'+e['chemin'].replace('/','__'),encoding='utf-8').read()
    b=open(EC+'/'+e['chemin'],encoding='utf-8').read()
    def cut(s):
        s=re.sub(r'<svg.*?</svg>','<svg/>',s,flags=re.S)
        return re.sub(r'>','>\n',s).split('\n')
    delta=[l for l in difflib.unified_diff(cut(a),cut(b),lineterm='',n=0) if not l.startswith(('@@','---','+++'))]
    key='\n'.join(delta)
    if key in vu:
        print('=====',e['id'],': même diff que',vu[key]); continue
    vu[key]=e['id']
    print('=====',e['id'],e['chemin'])
    for l in delta: print('  ',l[:420])
