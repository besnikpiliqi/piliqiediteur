import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from lib import *

def corps_nav(s):
    i=s.index('<nav '); j=s.index('</nav>')+6
    return i,j

def nav_on(s,libelle):
    """éteint l'entrée allumée du menu, allume celle qui porte ce libellé"""
    i,j=corps_nav(s)
    nav=s[i:j]
    nav=re.sub(r'class="ni on"','class="ni"',nav)
    nav=nav.replace(' aria-current="page"','').replace(' aria-current="true"','')
    k=nav.index('<span class="nl">%s</span>'%libelle)
    b=nav.rindex('<button class="ni"',0,k)
    nav=nav[:b]+'<button class="ni on" aria-current="page"'+nav[b+len('<button class="ni"'):]
    return s[:i]+nav+s[j:]

def remplacer_main(s,main):
    i=s.index('<main'); j=s.index('</main>')+7
    return s[:i]+main+s[j:]

def main_de(s):
    return s[s.index('<main'):s.index('</main>')+7]

def lister_liens(page,main,cibles=None):
    cibles=cibles or {}
    vus=set()
    for lib in controles(main):
        if lib in vus: continue
        vus.add(lib)
        lien(page,lib,cibles.get(lib,'affichage'))
    # libellés des cases et boutons radio (texte du <span>)
    for m in re.finditer(r'<label class="fi-chk[^"]*"><input[^>]*>(?:<span>(.*?)</span>)</label>',main):
        t=re.sub(r'<[^>]+>','',m.group(1)).strip()
        if t and t not in vus:
            vus.add(t); lien(page,t,cibles.get(t,'affichage'))
    for m in re.finditer(r'<input[^>]*data-c="(dldu|dlau)"',main): pass
