import re,os,glob,sys
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
S='(?:[ \u00a0\u202f]|&nbsp;|&#160;)+'
A=lambda t: re.sub(' ',lambda m:S,re.escape(t).replace('\\ ',' '))
R=[(A('TVA non applicable, art. 293 B du CGI'),'TVA non applicable, article L. 233-3 du CIBS'),
   (A('(groupe TVA, art. 256 C du CGI)'),'(groupe TVA, art. L. 234-2 du CIBS, ancien art. 256 C du CGI)'),
   (A('Livraison exonérée de TVA : article 262 ter, I du CGI'),'Exonération de TVA, art. L. 213-12, 1° et L. 213-13 du CIBS'),
   (A('Exonération de TVA, article 262 ter I du CGI'),'Exonération de TVA, art. L. 213-12, 1° et L. 213-13 du CIBS'),
   (A('un motif des articles 261 à 261 E du CGI'),'un motif des anciens articles 261 à 261 E du CGI'),
   (A('(CGI, art. 260, 2°)'),'(ancien art. 260, 2° du CGI)')]
ec='--ecrit' in sys.argv; ch=[]; N={}
for p in sorted(glob.glob(E+'*/*.html')):
    b=os.path.basename(p)
    if b.startswith('depart') or 'essai-factures' in p: continue
    s=open(p,encoding='utf-8').read()
    if not re.search('CGI',s): continue
    parts=re.split(r'(<style[\s\S]*?</style>|<script[\s\S]*?</script>)',s); k=0
    for i in range(0,len(parts),2):
        for a,n in R:
            parts[i],c=re.subn(a,n,parts[i]); k+=c; N[n]=N.get(n,0)+c
    if k:
        ch.append(p[len(E):])
        if ec: open(p,'w',encoding='utf-8').write(''.join(parts))
print(len(ch),N); open('/tmp/claude-0/s/776445562285/scratchpad/sans-code/cibs.txt','w').write('\n'.join(ch))
