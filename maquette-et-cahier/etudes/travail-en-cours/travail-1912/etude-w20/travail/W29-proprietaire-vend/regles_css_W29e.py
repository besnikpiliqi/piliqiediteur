import sys,re
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
for f in sys.argv[1:]:
    print('==',f)
    s=open(EC+f,encoding='utf-8').read()
    css='\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
    for bloc in css.split('}'):
        if '{' not in bloc: continue
        sel,corps=bloc.rsplit('{',1)
        sel=' '.join(sel.split())[-220:]; corps=' '.join(corps.split())
        if re.search(r'rf-tri|bell \.badge|\.fi-lk|--on-ac',sel+' '+corps) and re.search(r'color|--on-ac',corps):
            print(sel,'{',corps[:160],'}')
