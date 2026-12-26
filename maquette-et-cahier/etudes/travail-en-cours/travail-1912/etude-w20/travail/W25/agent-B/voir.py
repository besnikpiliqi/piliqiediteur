import sys,re,os,html
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
def fichier(nn,page):
    for f in (f'{EC}/images-module-{nn}/{page}.html', f'{EC}/images-module-1d/images-module-{nn}-{page}.html'):
        if os.path.exists(f): return f
    return None
def txt(s):
    s=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
    s=re.sub(r'<[^>]+>',' ',s); s=html.unescape(s)
    return re.sub(r'\s+',' ',s).strip()
if __name__=='__main__':
    nn,page=sys.argv[1],sys.argv[2]
    idx=[int(x) for x in sys.argv[3:]]
    p=I.P(nn).pages[page]
    print('TITRE',p['titre'],'| COMPTE',p['compte'])
    f=fichier(nn,page); print(f)
    s=open(f,encoding='utf8').read()
    m=re.search(r'<aside class="annotation".*?</aside>',s,flags=re.S)
    if m: print('ANNOT',txt(m.group(0))[:1500])
    for e in p['elements']:
        if not idx or e['i'] in idx or (idx and e['zone'] not in('menu','entete') and any(abs(e['i']-k)<=3 for k in idx)):
            d=e['decision']
            print(e['i'],e['zone'],e['libelle'][:60],'->',d.get('action'),d.get('cible') or d.get('cible_hors') or '', (d.get('motif') or '')[:50])
