import re,sys,csv,os
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def txt(x):
    x=re.sub(r'<(svg|script|style)\b.*?</\1>','',x,flags=re.S)
    x=re.sub(r'</(tr|li|p|h\d|div|button|a|label|legend|option|section|header)>','\n',x)
    x=re.sub(r'<(input|select|textarea)\b[^>]*>',lambda m:'['+m[0][:200]+']',x)
    x=re.sub(r'<[^>]*>',' ',x)
    x=re.sub(r'[ \t]+',' ',x); return re.sub(r'\s*\n\s*','\n',x).strip()
def voir(p,parts='bnwmf'):
    s=open(p if p.startswith('/') else EC+p,encoding='utf8').read()
    print('=====',p,len(s))
    if 'b' in parts:
        a=re.search(r'<aside class="annotation".*?</aside>',s,re.S); print('-- BANDE:',txt(a[0].replace('</li>','</li>\n')) if a else None)
    if 'n' in parts:
        n=re.search(r'<nav\b[^>]*id="side".*?</nav>',s,re.S)
        print('-- NAV:',' | '.join(txt(n[0]).split('\n')) if n else None)
    if 'w' in parts:
        for w in re.findall(r'<button class="who".*?</button>',s,re.S): print('-- WHO:',' · '.join(txt(w).split('\n')))
        for w in re.findall(r'<span class="bctx">.*?</header>',s,re.S)[:1]: print('-- BAR:',' · '.join(txt(w).split('\n'))[:400])
    if 'm' in parts:
        i=s.find('<main'); j=s.find('</main>')
        if i>=0: print('-- MAIN:\n'+txt(s[i:j]))
    if 'f' in parts:
        j=s.find('</main>'); k=s.rfind('</body>')
        t=txt(re.sub(r'<aside class="annotation".*?</aside>','',s[j+7:k],flags=re.S))
        if t: print('-- APRES MAIN:\n'+t[:2500])
if __name__=='__main__':
    parts=sys.argv[1]
    for p in sys.argv[2:]: voir(p,parts)
