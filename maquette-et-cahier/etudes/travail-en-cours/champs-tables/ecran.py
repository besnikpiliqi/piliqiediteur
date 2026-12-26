import re,sys,html
sys.path.insert(0,'/dev/shm')
D='/tmp/claude-0/s/776445562285/scratchpad/'
P=[l.rstrip('\n').split('\t') for l in open(D+'plan-parties/donnees/dossiers-ecrans.tsv',encoding='utf-8')]
def T(f):
    s=open(f,encoding='utf-8').read()
    s=re.sub(r'<style.*?</style>|<script.*?</script>|<svg.*?</svg>','',s,flags=re.S)
    s=re.sub(r'<(?:input|textarea|select)[^>]*?>',lambda m:' ['+' '.join(re.findall(r'(?:name|type|value|placeholder)="[^"]*"',m[0]))+(' coché' if re.search(r'\bchecked',m[0]) else '')+'] ',s)
    t=html.unescape(re.sub(r'<[^>]+>','|',s)); return re.sub(r'[|\s]*\|[|\s]*',' | ',t)
esp=sys.argv[1]; mots=sys.argv[3] if len(sys.argv)>3 else None
for n in sys.argv[2].split(','):
    for r in P:
        if r[0]==esp and r[1]==n:
            t=T(D+'maquette/maquette-et-cahier/en-cours/'+r[-1])
            i=0
            if mots:
                m=re.search(mots,t); i=max(0,m.start()-200) if m else 0
            print('=====',n,r[2],r[3],r[4]); print(t[i:i+int(sys.argv[4]) if len(sys.argv)>4 else i+3000])
