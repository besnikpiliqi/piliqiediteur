import re
B='maquette/maquette-et-cahier/en-cours/'
def sty(p): return [re.sub(r'url\([^)]{100,}\)','url(x)',x) for x in re.findall(r'<style[^>]*>(.*?)</style>',open(B+p).read(),re.S)]
files={'N26':'images-module-1d/images-module-26-N26.23-aide-societe.html','F10':'images-module-1d/images-module-10-F10.12-impots-et-taxes-quatrieme-acompte.html','N17':'images-module-1d/images-module-17-N17.10-impots-et-taxes-depot-note.html','R18':'images-module-18/R18.1-conseil-et-is-estimation-preparee.html'}
S={k:sty(v) for k,v in files.items()}
for c in ['fgrid','fl','cond18','case13','isres','tot','kvd','kvd-t','tabp','petit13','flash','co','phrase-grise','stack','bulle-i','fi-btn','bouton','acts','info','muted','small']:
    r=re.compile(r'\.'+c+r'(?![\w-])')
    print(c,{k:[i for i,x in enumerate(v) if r.search(x)] for k,v in S.items()})
for k in ['R18','N26']:
    for i,x in enumerate(S[k]):
        for rule in x.split('}'):
            if re.search(r'\.(cond18|isres|case13|fgrid|kvd|flash|flash__\w+)(?![\w-])' if k=='R18' else r'\.flash(__\w+)?(?![\w-])',rule):
                print(k,i,rule.strip()[-220:]+'}')
