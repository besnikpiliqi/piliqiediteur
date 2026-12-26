import sys,re
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
motif=sys.argv[1]
for f in sys.argv[2:]:
    print('==',f)
    s=open(EC+f,encoding='utf-8').read()
    css='\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',s,re.S))
    contexte=''
    for bloc in css.split('}'):
        if '{' not in bloc: contexte=''; continue
        sel,corps=bloc.rsplit('{',1)
        sel=' '.join(sel.split()); corps=' '.join(corps.split())
        if '@media' in sel: contexte=sel[sel.index('@media'):sel.index('{',sel.index('@media'))] if '{' in sel[sel.index('@media'):] else ''
        if re.search(motif,sel):
            print(contexte,'|',sel[-200:],'{',corps[:170],'}')
