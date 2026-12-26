import sys, difflib
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24d')
from lib24 import *
def structure(c):
    c = re.sub(r'<svg.*?</svg>', '', c, flags=re.S)
    c = re.sub(r'<(section|div|ol|ul|li|p|details|summary|h2|h3|button|a|tr)\b', lambda m: '\n<'+m.group(1), c)
    c = re.sub(r'<(?!/?(?:b|small)\b)[^>]+>', lambda m: '', c)
    c = c.replace('\n','\n')
    out=[l.strip() for l in H.unescape(c).replace('\u202f',' ').replace('\xa0',' ').split('\n')]
    return [l for l in out if l]
def contenu(n):
    s=lire('images-module-17',n)
    return s[fin_tete(s):s.rindex('</div></main>')]
if __name__=='__main__':
    ref=structure(contenu('R17.1-tva-preparee'))
    for n in P17[1:]:
        o=structure(contenu(n))
        print('=====',n)
        for l in difflib.unified_diff(ref,o,lineterm='',n=0):
            if l.startswith(('---','+++','@@')): continue
            print(l[:400])
