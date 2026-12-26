"""Pour une page : chaque élément clic (index) avec le texte de sa ligne de tableau ou de sa carte parente proche."""
import re,sys,json,os
BASE='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
def src(part,n):
    f='%s/images-module-1d/images-module-%s-%s.html'%(BASE,part,n)
    if not os.path.exists(f): f='%s/images-module-%s/%s.html'%(BASE,part,n)
    return open(f,encoding='utf8').read()
part,n=sys.argv[1],sys.argv[2]
inv=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/%s/inventaire.json'%part))
p=[x for x in inv['pages'] if x['page']==n][0]
h=src(part,n)
h=re.sub(r'<style.*?</style>|<script.*?</script>','',h,flags=re.S)
# repère les lignes <tr>
trs=[(m.start(),m.end(),re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',m.group(0)))) for m in re.finditer(r'<tr\b.*?</tr>',h,re.S)]
clic=[m.start() for m in re.finditer(r'<(a|button|summary)\b',h)]
# les éléments d'inventaire (hors menu/entete) dans l'ordre : on aligne sur les <button>/<a> du <main>
main=h.find('<main')
cl=[pos for pos in clic if pos>=main]
els=[e for e in p['elements'] if e['zone'] not in('menu','entete','note')]
print(len(cl),len(els))
for k,e in enumerate(els):
    if k<len(cl):
        pos=cl[k]
        row=[t for (a,b,t) in trs if a<=pos<b]
        print(e['i'],e['zone'],e['libelle'][:40],'||',(row[0][:130] if row else ''))
