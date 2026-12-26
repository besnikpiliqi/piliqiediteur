import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20b')
from lib import *
import base_o as o
e=ecran('E089'); d=e['depart']; nomp=e['page_nouvelle']
p=Page(d['chemin'])
p.titre('Nomination gardée · S. Haddad')
p.retirer_pop().nettoyer().css_marque()
m=re.search(r'<li data-a-faire="nomination".*?</li>(?=<li data-a-faire="mots_de_passe")',p.s,re.S)
assert m
p.s=p.s[:m.start()]+p.s[m.end():]
p.css('.fi-banner.ok{background:var(--ok50);color:var(--ok700);box-shadow:inset 0 0 0 1px rgba(22,163,74,.25)}:root[data-theme="dark"] .fi-banner.ok{background:rgba(34,197,94,.1);color:var(--ok400)}@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .fi-banner.ok{background:rgba(34,197,94,.1);color:var(--ok400)}}','w20b-banner-ok')
ban='<div class="fi-banner ok" role="status">'+o.SVG_OK.replace('width="20" height="20"','width="20" height="20"')+'<div>Nomination gardée : K. Benali reste responsable de Paris 11e · Oberkampf. Votre choix est inscrit au journal d’audit.</div></div>'
p.rem('<div class="fi-stack"><section class="fi-sec nohd">','<div class="fi-stack">'+ban+'<section class="fi-sec nohd">')
R='comptes-et-equipe.md l. 43'
p.bande([
 li_nouveau('Nomination d’un responsable gardée par le propriétaire','l’« À faire » de l’espace de la société après « Garder » : la carte de la nomination de K. Benali en est partie',R),
 li_ajout('bandeau de réussite court, « Nomination gardée », qui dit que le choix est inscrit au journal d’audit',R),
 li_ajout('la nomination quitte l’« À faire », où elle restait jusqu’à ce que le propriétaire la garde ou l’annule ; K. Benali reste responsable, avec ses autorisations de responsable',R),
])
p.ecrire(e['dossier'],nomp)
print(nomp)
