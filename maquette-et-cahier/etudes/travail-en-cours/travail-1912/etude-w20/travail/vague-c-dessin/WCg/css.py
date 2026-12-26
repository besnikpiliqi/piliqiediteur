# Usage : python3 -I css.py <page-contenu> <page-hôte> : classes du <main> et des fenêtres du contenu sans règle chez l'hôte mais avec une règle chez le contenu
import re,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def css(s): return ''.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
a=open(sys.argv[1],encoding='utf8').read(); h=open(sys.argv[2],encoding='utf8').read()
b=a[a.index('<main'):]
b=re.sub(r'<(script|style|svg)\b.*?</\1>','',b,flags=re.S)
cls=sorted({c for x in re.findall(r'class="([^"]*)"',b) for c in x.split()})
ca,ch=css(a),css(h)
for c in cls:
    r=re.compile(r'\.'+re.escape(c)+r'(?![\w-])')
    if r.search(ca) and not r.search(ch): print(c, end=' ')
    elif r.search(ca) and r.search(ch): pass
print()
