# css.py <page relative à en-cours> <motif>... : règles CSS de la page qui portent ces motifs
import re,sys
s=open(sys.argv[1],encoding='utf8').read()
css=''.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
css=re.sub(r'url\([^)]*\)','url()',css)
regles=css.split('}')
for m in sys.argv[2:]:
    r=[x.strip()[:220] for x in regles if re.search(m,x.split('{')[0])]
    print('==',m,len(r)); print('\n'.join(r[:8]))
