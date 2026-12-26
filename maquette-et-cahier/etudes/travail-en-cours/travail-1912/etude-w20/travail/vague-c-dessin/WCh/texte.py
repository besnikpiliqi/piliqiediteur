import re,os,html,sys
def txt(s):
    s=re.sub(r'<style.*?</style>|<script.*?</script>|<svg.*?</svg>','',s,flags=re.S)
    s=re.sub(r'</(tr|li|p|div|h\d|header|section|button|a|label|td|th)>',lambda m:' ¶ ' if m[1] in('tr','li','p','h1','h2','h3','header','section') else ' | ',s)
    s=re.sub(r'<[^>]+>','',s); s=html.unescape(s); s=re.sub(r'\s*\|(\s*\|)+\s*',' | ',s); s=re.sub(r'(\s*¶\s*(\|\s*)?)+',' ¶ ',s); return re.sub(r'[ \t\n]+',' ',s)
for p in sys.argv[1:]:
    s=open(p,encoding='utf8').read()
    b=s[s.index('<body'):]
    print('=====',p,len(s))
    a=re.search(r'<aside class="annotation".*?</aside>',b,re.S)
    print('ANNOT:',txt(a[0]) if a else None)
    nav=re.search(r'<nav\b[^>]*id="side".*?</nav>',b,re.S)
    who=re.search(r'<button class="who".*?</button>',b,re.S)
    bctx=re.search(r'class="bctx">([^<]*)',b)
    print('BCTX:',bctx and bctx[1],'| WHO:',who and txt(who[0]))
    if nav: print('NAV:',txt(nav[0])[:900])
    i=b.find('<main'); j=b.find('</main>')
    print('MAIN:',txt(b[i:j]))
    print('APRES:',txt(b[j:])[:1500])
