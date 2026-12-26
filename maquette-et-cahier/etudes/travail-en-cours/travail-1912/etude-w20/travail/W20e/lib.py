import re, os, json, html, sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
LIENS=[]  # entrées du fichier des liens
PAPIER_CSS=open(W+'travail/W20e/papier.css',encoding='utf-8').read()
MARQUE_CSS='.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}\n.marque--nouveau{color:var(--m1-accent-texte)}\n'
ICON_DOC='<svg class="i" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"/></svg>'
ICON_DL='<svg class="i" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5M16.5 12 12 16.5m0 0L7.5 12m4.5 4.5V3"/></svg>'
ICON_DL18=ICON_DL.replace('width="22" height="22"','width="18" height="18"')
ICON_X='<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18 18 6M6 6l12 12"/></svg>'

def load(p): return open(EC+p,encoding='utf-8').read()
def rep(s,old,new,n=1):
    c=s.count(old)
    assert c==n, 'rep: %d occurrence(s) de %r' % (c, old[:90])
    return s.replace(old,new)
def esc(t): return html.escape(t,quote=False)

def parts(s):
    a0=s.index('<aside class="annotation"'); a1=s.index('</aside>',a0)+8
    return a0,a1
def set_title(s,t):
    return re.sub(r'<title>.*?</title>','<title>'+t+'</title>',s,count=1,flags=re.S)
def set_band(s,items):
    a0,a1=parts(s)
    aside=s[a0:a1]
    i=aside.index('<ul class="annotation__liste">'); j=aside.index('</ul>',i)
    aside=aside[:i]+'<ul class="annotation__liste">'+''.join('<li>'+x+'</li>' for x in items)+aside[j:]
    return s[:a0]+aside+s[a1:]
def nouveau(titre,quoi,regle): return '<b class="marque marque--nouveau">Nouvel écran</b> · %s : %s (%s).' % (titre,quoi,regle)
def ajout(txt,regle): return '<b>Ajout</b> · %s (%s).' % (txt,regle)
def add_css(s,css):
    i=s.rindex('</style>')
    return s[:i]+'\n'+css+'\n'+s[i:]
def ensure_marque(s):
    if re.search(r'\.marque\{',s) is None or 'marque--nouveau{' not in s:
        s=add_css(s,MARQUE_CSS)
    return s
def strip_marks(s):
    a0,a1=parts(s)
    head,aside,tail=s[:a0],s[a0:a1],s[a1:]
    def fix(m):
        c=m.group(1)
        cs=[x for x in c.split() if x not in ('ajout','ajout-col','ajout-ligne','correction') and not x.startswith('correction--')]
        return 'class="%s"' % ' '.join(cs) if cs else ''
    tail=re.sub(r'class="([^"]*)"',fix,tail)
    tail=re.sub(r'\sdata-etiquette="[^"]*"','',tail)
    tail=re.sub(r'<(\w+)\s+>',r'<\1>',tail)
    return head+aside+tail
def main_span(s):
    i=s.index('<main'); j=s.index('</main>')+7
    return i,j
def swap_main(s,inner):
    i,j=main_span(s)
    return s[:i]+'<main class="main" id="main">'+inner+'</main>'+s[j:]
def set_account(s,old,new): return s
def menu_on(s,libelle):
    """allume l'entrée du menu de ce libellé, éteint l'ancienne"""
    i=s.index('<nav'); j=s.index('</nav>')
    nav=s[i:j]
    nav=nav.replace('class="ni on"','class="ni"')
    pat='<span class="nl">'+libelle+'</span>'
    assert nav.count(pat)==1, (libelle, nav.count(pat))
    k=nav.index(pat)
    b=nav.rindex('<button class="ni"',0,k)
    nav=nav[:b]+'<button class="ni on"'+nav[b+len('<button class="ni"'):]
    return s[:i]+nav+s[j:]
def voile(titre,sous,corps,pied,icone=ICON_DOC,large=False,lecture=False,ident='titre-fenetre'):
    cl='fenetre'+(' fenetre--large' if large else '')+(' w20-lecture' if lecture else '')
    return ('<div class="voile voile--centre"><section class="%s" role="dialog" aria-modal="true" aria-labelledby="%s">'
      '<div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="%s">%s</h2><p class="fenetre__sous-titre">%s</p></div>'
      '<button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div><div class="fenetre__corps">%s</div><div class="fenetre__pied">%s</div></section></div>') % (cl,ident,icone,ident,titre,sous,ICON_X,corps,pied)
def add_voile(s,v):
    # le voile est un enfant direct de #app : juste avant le </div></body> final
    assert s.rstrip().endswith('</div></body></html>')
    k=s.rindex('</div></body></html>')
    return s[:k]+v+s[k:]
BT_FERMER='<a class="bouton bouton--secondaire" href="#">Fermer</a>'
def bouton(txt,kind='secondaire',icon=''):
    return '<a class="bouton bouton--%s" href="#">%s%s</a>' % (kind,icon,txt)
def lien(page,libelle,cible): LIENS.append({'page':page,'libelle':libelle,'cible':cible})
def check_clean(s,name):
    a0,a1=parts(s)
    hors=s[:a0]+s[a1:]
    for m in re.finditer(r'class="([^"]*)"',hors):
        for c in m.group(1).split():
            assert c not in ('ajout','ajout-col','ajout-ligne','correction') and not c.startswith('correction--'),(name,c)
    assert not re.search(r'\sdata-etiquette="',hors), name
def write(dossier,name,s):
    check_clean(s,name)
    open(EC+dossier+'/'+name+'.html','w',encoding='utf-8').write(s)
    print('écrit',dossier+'/'+name+'.html',len(s))
def apercu_page(depart,dossier,name,title,band,titre_f,sous_f,papier,pied=BT_FERMER,icone=ICON_DOC):
    s=load(depart)
    s=set_title(s,title+' · PILIQI')
    s=strip_marks(s)
    s=ensure_marque(s)
    s=set_band(s,band)
    if 'w20-papier{' not in s: s=add_css(s,PAPIER_CSS)
    s=add_voile(s,voile(titre_f,sous_f,papier,pied,icone=icone,large=True,lecture=True))
    write(dossier,name,s)
    lien(name,'Fermer','depart')
    return s
def papier(label,ent_g,ent_d,titre,sous,corps,pied):
    return ('<article class="w20-papier" aria-label="%s"><div class="ent"><div>%s</div><div style="text-align:right">%s</div></div><h2>%s</h2><p><small>%s</small></p>%s<div class="pied">%s</div></article>') % (label,ent_g,ent_d,titre,sous,corps,pied)
def num(x): 
    return ('{:,.2f}'.format(x)).replace(',',' ').replace('.',',')
def eur(x): return num(x)+' €'
def save_liens():
    json.dump(LIENS,open(W+'lots/W20e-liens.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
