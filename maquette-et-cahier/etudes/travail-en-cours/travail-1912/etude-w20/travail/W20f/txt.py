import re,sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20f')
from vue import *
def texte(s):
    s=re.sub(r'<svg.*?</svg>','',s,flags=re.S)
    s=re.sub(r'<(/?)(li|p|h[1-6]|tr|div|section|button|a|td|th|span)\b[^>]*>',lambda m:'\n' if m.group(2) in('li','p','h1','h2','h3','tr','section') else ' ',s)
    s=re.sub(r'<[^>]+>','',s)
    s=re.sub(r'[ \t]+',' ',s)
    s=re.sub(r'\n\s*\n+','\n',s)
    return s
def annot(s):
    m=re.search(r'<aside class="annotation".*?</aside>',s,re.S)
    return m.group(0) if m else ''
def corps(s):
    i=s.find('<main'); j=s.find('</main>')
    return s[i:j]
if __name__=='__main__':
    s=court(lire(sys.argv[1]))
    m=sys.argv[2] if len(sys.argv)>2 else 'main'
    if m=='annot': print(texte(annot(s)))
    elif m=='main': print(texte(corps(s)))
    elif m=='voile':
        i=s.find('class="voile'); print(texte(s[i:]) if i>=0 else 'AUCUN VOILE')
    elif m=='tout': print(texte(s[s.find('<body'):]))
