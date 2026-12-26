import re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
AV=P+'/travail/charges-correction-2/avant-origine/charges.ecrans.md'
a=open(AV,encoding='utf-8').read()
b=open(P+'/sortie/societe/charges.ecrans.md',encoding='utf-8').read()+'\n'+open(P+'/sortie/societe/charges.ecrans-2.md',encoding='utf-8').read()
def ecr(t):
    d={}
    for m in re.finditer(r'^- \*\*([^*]+)\*\* · (.*)$',t,re.M):
        d[m.group(1)]=m.group(2)
    return d
def gestes(t):
    d={}
    for m in re.finditer(r'^\| ([A-Z]\d+) \(([^)]*)\) \| (.*)$',t,re.M):
        d[m.group(1)]=(m.group(2),m.group(3))
    return d
ea,eb=ecr(a),ecr(b)
print('écrans avant',len(ea),'après',len(eb),'manquants',set(ea)-set(eb),'nouveaux',set(eb)-set(ea))
for k in ea:
    if k in eb:
        ba=re.search(r'Boutons \((\d+)\) : ([^.]*)',ea[k]); bb=re.search(r'Boutons \((\d+)\) : ([^.]*)',eb[k])
        pa=re.search(r'(\d+) pages? : ([^.]*?)\. Qui',ea[k]); pb=re.search(r'(\d+) pages? : ([^.]*?)\. Qui',eb[k])
        if (ba and bb and ba.groups()!=bb.groups()) or (pa and pb and pa.groups()!=pb.groups()):
            print('DIFF',k); print('  avant:',ba.groups() if ba else None, pa.group(1) if pa else None); print('  après:',bb.groups() if bb else None, pb.group(1) if pb else None)
        if ea[k]!=eb[k]:
            # show textual diff words
            wa=set(re.findall(r"[\w'’-]+",ea[k])); wb=set(re.findall(r"[\w'’-]+",eb[k]))
            if wa-wb: print('mots disparus',k,sorted(wa-wb))
ga,gb=gestes(a),gestes(b)
print('gestes avant',len(ga),'après',len(gb),'manquants',set(ga)-set(gb),'nouveaux',set(gb)-set(ga))
for k in ga:
    if k in gb and ga[k][0]!=gb[k][0]: print('compte',k,ga[k][0],gb[k][0])
    if k in gb:
        wa=set(re.findall(r"[\w'’-]+",ga[k][1])); wb=set(re.findall(r"[\w'’-]+",gb[k][1]))
        if wa-wb: print('geste',k,'mots disparus',sorted(wa-wb))
