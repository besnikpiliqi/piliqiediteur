# Lit plan.md et en tire, pour chaque lot W24x, sa liste fermée de pages, la sorte de chaque page et sa source.
import re,os,json
ICI=os.path.dirname(os.path.abspath(__file__))
PLAN=os.path.join(ICI,'..','plan.md')
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def copie1d(ch):
    d,n=ch.split('/',1); return 'images-module-1d/images-module-%s-%s'%(d.replace('images-module-',''),n)
def lire():
    s=open(PLAN,encoding='utf-8').read().split('\n')
    lots={}; cur=None; defaut=None; section=None
    for i,l in enumerate(s):
        m=re.match(r'^## (\d+)\. (.*)$',l)
        if m:
            section=int(m.group(1)); titre=m.group(2)
            ml=re.findall(r'W24[a-z]',titre)
            cur=ml[0] if len(ml)==1 else None; defaut=None
            continue
        if l.startswith('## '): cur=None; section=None; continue
        m=re.match(r'^\*\*Pages(?:, lot (W24[a-z]))?',l)
        if m:
            if m.group(1): cur=m.group(1)
            defaut='fond' if ('fond' in l and 'redessiné' in l or 'fond comme' in l) else None
            continue
        if l.startswith('La fiche derrière') or l.startswith('Les fenêtres du lot W23e'):
            defaut='fond'; continue
        if l.startswith('**Hors du lot**') or l.startswith('**Revient') : 
            if l.startswith('**Revient'): pass
            continue
        m=re.match(r'^(\d+)\. `([^`]+\.html)`(.*)$',l)
        if m and cur:
            num=int(m.group(1)); ch=m.group(2); note=m.group(3).strip(' :')
            lst=lots.setdefault(cur,{'pages':[],'sections':set()})
            lst['sections'].add(section)
            m2=re.match(r'^et (\d+)\. sa copie(?: `([^`]+)`| 1d)?$',note)
            if m2:
                lst['pages'].append(dict(num=num,page=ch,note='',defaut=defaut,section=section))
                c=m2.group(2) or copie1d(ch)
                lst['pages'].append(dict(num=int(m2.group(1)),page=c,note='copie de %d'%num,defaut=defaut,section=section))
            else:
                lst['pages'].append(dict(num=num,page=ch,note=note,defaut=defaut,section=section))
    return lots
FORCES={'images-module-13/R13.3-nouveau-dossier.html':'fenetre'}
def classer(lots):
    for k,v in lots.items():
        par={p['num']:p for p in v['pages']}
        for p in v['pages']:
            n=p['note']; c=None; src=None
            m=re.search(r'copie de (\d+)(?: de (W24[a-z]))?',n)
            if m:
                c='copie'
                if m.group(2): src=next(q['page'] for q in lots[m.group(2)]['pages'] if q['num']==int(m.group(1)))
                else: src=par[int(m.group(1))]['page']
            elif 'reprend octet pour octet la page refaite en W23b' in n:
                c='copie'; src='images-module-14/R14.1-mois-par-mois.html'
            elif 'correction à elle' in n:
                c='correction'
            elif p['page'] in FORCES: c=FORCES[p['page']]
            elif p['defaut']=='fond' or re.search(r'\bfenêtre\b|fond comme|même fond|aperçu',n): c='fond'
            else: c='principale'
            p['classe']=c; p['source']=src
            if c=='correction' and ('fond comme' in n): p['classe']='correction-fond'
    return lots
if __name__=='__main__':
    L=classer(lire())
    tot=0
    for k in sorted(L):
        v=L[k]; tot+=len(v['pages'])
        print('##',k,len(v['pages']),sorted(v['sections']))
        for p in v['pages']:
            e=os.path.exists(EC+p['page'])
            print('  %2d %-16s %s%s%s'%(p['num'],p['classe'],p['page'],'' if e else '  ABSENTE',('  <= '+p['source']) if p['source'] else ''))
    print('total',tot)
    json.dump({k:{'pages':v['pages'],'sections':sorted(v['sections'])} for k,v in L.items()},open(os.path.join(ICI,'lots.json'),'w'),ensure_ascii=False,indent=1)
