import re,difflib
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
noms=['PR1-postes-reconnus-bulle','PR1-postes-reconnus-vide','PR4-retirer-ce-navigateur','PR4-retirer-deja-retire','PR4-retirer','PR5-lecture-seule-cede','PR5-lecture-seule-suspendu']
def split(s):
    return re.sub(r'([;{}>])',r'\1\n',s).splitlines()
for n in noms:
    a=open(EC+'images-remises-p1-p2/%s.html'%n).read()
    b=open(EC+'images-module-1d/images-remises-p1-p2-%s.html'%n).read()
    sa=re.findall(r'<style[^>]*>(.*?)</style>',a,re.S); sb=re.findall(r'<style[^>]*>(.*?)</style>',b,re.S)
    print('==',n,len(sa),len(sb))
    da=[l for l in difflib.unified_diff(split('\n'.join(sa)),split('\n'.join(sb)),lineterm='',n=0) if l[:1] in '+-' and not l.startswith(('+++','---'))]
    print(len(da),' | '.join(da)[:1800])
