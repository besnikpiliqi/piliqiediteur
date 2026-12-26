import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20c')
from lib import *
_t=lire('images-module-26/R26.1-menu-du-compte-du-cabinet-ouvert.html')
_i=_t.index('id="pop"'); _i=_t.rfind('<div',0,_i); _a,_b=bloc(_t,_i); _pop=_t[_i:_b]
IC={}
for m in re.finditer(r'<button[^>]*>(<svg.*?</svg>)\s*([^<]*)',_pop,flags=re.S): IC.setdefault(m.group(2).strip(),m.group(1))
EXT,CHEV=re.findall(r'<span class="p26-(?:ext|chev)">(<svg.*?</svg>)',_pop,flags=re.S)
def pop_menu(nom,role,entrees,sujet=None):
    h=('<div class="pop wide" id="pop" style="width:min(360px,calc(100vw - 24px));top:62px;right:16px;left:auto"><div class="pop-h">%s<small style="display:block;font-weight:400;color:var(--tx3)">%s</small></div><div class="fi-ddl">'%(H.escape(nom),H.escape(role)))
    for e in entrees:
        if e=='sep': h+='<div class="sep"></div>'
        elif e=='Votre profil': h+='<button data-a="go">%s Votre profil</button>'%IC[e]
        elif e=='Thème clair ou sombre': h+='<button data-a="theme">%sThème clair ou sombre</button>'%IC[e]
        elif e=='Aide et contact': h+='<button data-a="go">%s Aide et contact<span class="p26-ext">%s</span></button>'%(IC[e],EXT)
        elif e=='Écrire à l’éditeur': h+='<button data-a="ecrire" data-sujet="Question de %s" title="Ouvre la messagerie de l’appareil · sujet : Question de %s">%s Écrire à l’éditeur</button>'%(sujet,sujet,IC[e])
        elif e=='Informations légales': h+='<button aria-expanded="false" data-a="legal">%s Informations légales<span class="p26-chev">%s</span></button>'%(IC[e],CHEV)
        elif e=='Déconnexion': h+='<button data-a="umout">%sDéconnexion</button>'%IC[e]
        else: raise ValueError(e)
    return h+'</div></div>'
def menu_ouvert(dep,nom,titre_ecran,nomc,role,entrees,sujet,compte_txt,regles_extra,cible_decon,cible_profil,cible_aide):
    s=base(dep,titre_ecran)
    s=retire_pop(s)
    s=pose_ov(s,pop_menu(nomc,role,entrees,sujet))
    s=fixc(s)
    lis=[nouveau(titre_ecran,'le menu du compte ouvert sous la barre du haut, vu par '+compte_txt,'ecrans.md l. 74 à l. 79')]
    lis+=regles_extra
    s=bande(s,lis)
    ecrire('images-module-26',nom,s)
    L=[]
    for e in entrees:
        if e=='sep': continue
        L.append((e,{'Votre profil':cible_profil,'Thème clair ou sombre':'affichage','Aide et contact':cible_aide,'Écrire à l’éditeur':'affichage','Informations légales':'affichage','Déconnexion':cible_decon}[e]))
    liens(nom,*L)
