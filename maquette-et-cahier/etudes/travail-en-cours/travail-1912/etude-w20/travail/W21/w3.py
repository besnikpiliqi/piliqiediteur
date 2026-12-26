import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W21")
from h import *
D='images-module-11/'
src=D+'N11.4-grand-livre'
nom='N11.4-plan-de-comptes-de-la-societe'
CSS=open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W21/tab13-net.css',encoding='utf-8').read()
CSS+='''.petit13{display:block;font-size:12.5px;line-height:17px;color:var(--tx2);font-weight:400}
@media (max-width:760px){
  .tab13__tete{display:none}
  .tab13__ligne{display:flex;flex-direction:column;align-items:flex-start;gap:7px;padding:14px 16px}
  .tab13__ligne>[data-l]::before{content:attr(data-l) " : ";color:var(--tx2);font-weight:500}
  .tab13__ligne>[data-l].tab13__droite::before{content:none}
  .tab13__droite{justify-content:flex-start}
}
@media (max-width:760px){.tab13__ligne{padding:10px 12px;gap:4px}}
.plan-sous{padding-top:9px;padding-bottom:9px}
.plan-sous>.plan-sous__gestes{grid-column:4/-1}
.plan-sous>[data-l="Subdivision"]{padding-left:14px}
.plan-sous .plan-note{color:var(--tx2)}
@media (max-width:760px){.plan-sous>[data-l="Subdivision"]{padding-left:0}.plan-sous>[data-l]::before{content:attr(data-l) " : "}}
.plan-intro{display:grid;gap:12px}
'''
def mono(x,b=False): return '<span class="mono13"%s>%s</span>'%(' style="font-weight:600"' if b else '',x)
def compte(num,lib,nsub,des,depuis,geste):
    return ('<div class="tab13__ligne" role="row"><div data-l="Compte de PILIQI" role="cell">%s</div><div data-l="Intitulé" role="cell"><span><b style="font-weight:600">%s</b></span></div>'
     '<div data-l="Vos subdivisions" role="cell"><span>%s</span></div><div data-l="Compte des écritures générées" role="cell">%s</div><div data-l="Depuis le" role="cell"><span>%s</span></div>'
     '<div data-l="Gestes" role="cell" class="tab13__droite">%s</div></div>')%(mono(num,True),lib,nsub,des,depuis,geste)
BTN='<button type="button" class="bouton bouton--secondaire bouton--petit">Désigner une subdivision</button>'
def sous(num,lib,etat,gestes):
    g=''.join('<button type="button" class="bouton bouton--secondaire bouton--petit">%s</button>'%x for x in gestes)
    return ('<div class="tab13__ligne tab13__ligne--grise plan-sous" role="row"><div data-l="Subdivision" role="cell">%s</div><div data-l="Intitulé" role="cell"><span>%s</span></div>'
     '<div data-l="État" role="cell"><span>%s</span></div><div data-l="Gestes" role="cell" class="tab13__droite plan-sous__gestes">%s</div></div>')%(mono(num),lib,etat,g)
AUCUNE='<span class="pastille pastille--neutre pastille--petite"><span class="pastille__point"></span>Aucune écriture</span>'
PORTE='<span class="pastille pastille--info pastille--petite"><span class="pastille__point"></span>Porte des écritures</span>'
PILIQI='<span>— (compte de PILIQI)</span>'
def tableau(rows, cles=None):
    cols='84px minmax(0,1.4fr) minmax(0,1fr) minmax(0,1.3fr) 112px max-content'
    return ('<div class="tab13 tab15" style="--cols:%s" role="table" aria-label="Plan de comptes de la société"><div class="tab13__tete" role="row"><span role="columnheader">Compte de PILIQI</span><span role="columnheader">Intitulé</span><span role="columnheader">Vos subdivisions</span>'
      '<span role="columnheader">Compte des écritures générées</span><span role="columnheader">Depuis le</span><span role="columnheader">Gestes</span></div>%s</div>')%(cols,''.join(rows))
def corps(des401='<span>— (compte de PILIQI)</span>',dep401='—',extra512='',bandeau='',sub512=''):
    rows=[
     compte('401','Fournisseurs','1 subdivision',des401,dep401,BTN),
     sous('401100','Fournisseurs de marchandises',PORTE,['Archiver']),
     compte('512','Banques','2 subdivisions'+(' dont une de plus' if False else ''),mono('512100'),'01/01/2027',BTN),
     sous('512100','Banque principale',PORTE,['Archiver']),
     sous('512200','Banque du prêt',PORTE,['Archiver']),
     compte('6064','Fournitures administratives','1 subdivision',PILIQI,'—',BTN),
     sous('606410','Fournitures de bureau · Paris 11e',AUCUNE,['Changer l’intitulé','Supprimer']),
     compte('6226','Honoraires','Aucune',PILIQI,'—',''),
     compte('44566','TVA sur autres biens et services','Aucune',PILIQI,'—',''),
    ]
    return rows
LOUP='<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>'
PLUS='<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4.5v15m7.5-7.5h-15"/></svg>'
def main(rows,bandeau_ok=''):
    arch=('<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Subdivisions archivées</h2></div>'
     '<div class="tab13 tab15" style="--cols:84px minmax(0,1.4fr) minmax(0,1fr) 112px minmax(0,2fr)" role="table" aria-label="Subdivisions archivées"><div class="tab13__tete" role="row"><span role="columnheader">Numéro</span><span role="columnheader">Intitulé</span><span role="columnheader">Compte de PILIQI</span><span role="columnheader">Archivée le</span><span role="columnheader">Ce qui reste</span></div>'
     '<div class="tab13__ligne" role="row"><div data-l="Numéro" role="cell">'+mono('512300',True)+'</div><div data-l="Intitulé" role="cell"><span>Ancien compte courant</span></div><div data-l="Compte de PILIQI" role="cell"><span>512 · Banques</span></div><div data-l="Archivée le" role="cell"><span>15/06/2027</span></div><div data-l="Ce qui reste" role="cell"><span>Ne reçoit plus d’écriture ; reste au grand livre, à la balance et au FEC.</span></div></div></div></section>')
    return ('<main class="main" id="main"><div class="page-m1 nouveau-ecran"><header class="fi-hd"><div class="tt"><h1>Plan de comptes</h1></div><div class="acts"><a class="bouton bouton--principal" href="#">'+PLUS+'Ouvrir une subdivision</a></div></header><div class="fi-stack"><div class="pile-m5">'
     +bandeau_ok+
     '<section class="carte plan-intro"><p class="plan-chapeau">Votre plan est la liste datée des comptes de PILIQI, gardée entière, que vous complétez de vos subdivisions. Pour chaque compte de PILIQI, vous pouvez désigner l’une de vos subdivisions pour les écritures générées, à partir d’une date, sans changer aucune écriture enregistrée ; sans désignation, elles prennent le compte de PILIQI.</p>'
     '<div class="barre-outils"><label class="champ-recherche">'+LOUP+'<input type="search" placeholder="Rechercher un compte" aria-label="Rechercher un compte"></label></div>'
     '<p class="petit13 plan-extrait"><span class="pastille pastille--info"><span class="pastille__point"></span>Extrait · liste des comptes de PILIQI en vigueur depuis le 12/12/2026</span></p>'
     +tableau(rows)+'</section>'+arch+'</div></div></div></main>')
if __name__=='__main__':
    s=lire(src)
    a=s.index('<main class="main" id="main">',s.rfind('</style>')); b=s.index('</main>',a)+len('</main>')
    s=s[:a]+main(corps())+s[b:]
    s=avec_css(s,CSS)
    s=titre(s,'Plan de comptes · PILIQI')
    s=sans_marques(s)
    lis=[nouveau_li('Plan de comptes','la liste datée des comptes de PILIQI, gardée entière, que la société complète de ses subdivisions, et, pour chaque compte, le compte des écritures générées désigné à partir d’une date ; la page s’ouvre du bouton « Plan de comptes » du grand livre','comptabilite-cloture-banque-et-tresorerie.md l. 55 à 57'),
     ajout_li('le tableau, en extrait, a la disposition du plan standard du cabinet ; chaque subdivision a son numéro de chiffres seulement, douze au plus, qui prolonge celui de son compte parent, et son intitulé de 100 caractères au plus','comptabilite-cloture-banque-et-tresorerie.md l. 56 ; production-comptable-du-cabinet.md l. 19'),
     ajout_li('« Désigner une subdivision » : la désignation s’ajoute, datée, sans rien retirer ni changer aucune écriture enregistrée ; sans désignation, une écriture générée prend le compte de PILIQI','comptabilite-cloture-banque-et-tresorerie.md l. 59'),
     ajout_li('« Supprimer » sur une subdivision sans écriture, « Archiver » sur une subdivision qui porte une écriture, « Changer l’intitulé » seulement tant qu’aucun exercice clos ne porte d’écriture sur elle (ici 606410, pas 401100) ; une subdivision archivée ne reçoit plus d’écriture et reste au grand livre, à la balance et au FEC','comptabilite-cloture-banque-et-tresorerie.md l. 58'),
     ajout_li('la liste « Subdivisions archivées »','comptabilite-cloture-banque-et-tresorerie.md l. 58'),
     '<li><b>Données fixes</b> · un extrait de cinq comptes de PILIQI ; les subdivisions, leurs intitulés, leurs dates et les écritures qu’elles portent sont inventés : 401100 porte des écritures d’un exercice clos, d’où l’absence de « Changer l’intitulé » (comptabilite-cloture-banque-et-tresorerie.md l. 56 à 59).</li>']
    s=vide_liste(s,''.join(lis))
    open(EC+D+nom+'.html','w',encoding='utf-8').write(s)
    liens_ajoute('W21',[{"page":nom,"libelle":"Ouvrir une subdivision","cible":"11:N11.4-fenetre-ouvrir-une-subdivision"},
      {"page":nom,"libelle":"Désigner une subdivision","cible":"11:N11.4-fenetre-designer-une-subdivision"},
      {"page":nom,"libelle":"Rechercher un compte","cible":"affichage"},{"page":nom,"libelle":"Archiver","cible":"affichage"},
      {"page":nom,"libelle":"Changer l’intitulé","cible":"affichage"},{"page":nom,"libelle":"Supprimer","cible":"affichage"}])
    print('ok')
