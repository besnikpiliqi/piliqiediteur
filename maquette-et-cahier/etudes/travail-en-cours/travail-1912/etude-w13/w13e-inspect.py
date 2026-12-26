import sys,re
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    print("==",f,len(s), s.count('cx-tabs p21-t'))
    i=s.index('<div class="cx-tabs p21-t" role="tablist">')
    j=s.index('</div>',i)+6
    seg=s[i:j]
    print(len(seg), seg.count('<div'), seg[:100].encode('utf8') and '' )
    print(re.sub(r'<svg.*?</svg>','<svg/>',seg)[:900])
    print("AFTER:",s[j:j+120])
    # bande end
    k=s.find('</ul>', s.find('annotation__liste'))
    print("BANDE END:",s[k-300:k+10])
    n=s.count('Dernière notification reçue</span>')
    print("DNR count", n)
