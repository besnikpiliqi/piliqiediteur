import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
NOM=nom('E338'); DOS=dos('E338'); DEP=dep('E338')
RD='donnees-personnelles.md l. 49, l. 50 et l. 51'
s=lire(DEP); s=strip_marques(s); s=marque_css(s)
k=s.index('<div class="voile'); s=s[:k]+'</div></body></html>'
s=sans_inert(s)
ref=lire('images-module-21/N21.8-apres-votre-depart-export-pret.html')
ico=re.search(r'<div class="p21-bandeau">(<svg(?:(?!</svg>).)*</svg>)',ref,re.S).group(1)
ico_ok=re.search(r'<div class="p21-note p21-note--ok">(<svg(?:(?!</svg>).)*</svg>)',ref,re.S).group(1)
main=('<div class="nouveau-ecran"><header class="fi-hd"><div class="tt"><h1>Après votre départ</h1><p class="p21-sous">SIREN 006 679 310</p></div><div class="acts"></div></header>'
 '<div class="fi-stack"><div class="lx-page"><div class="p21-bandeau">%s Effacée. Les données de l’activité de la société ont été effacées le 03/12/2027, sur votre instruction écrite.</div>'
 '<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Ce qui reste</h3></div></div><div class="sb"><ul class="p21-liste">'
 '<li>La ligne de la société et celles de ses établissements, vidées de tout sauf le SIREN, les SIRET, les codes d’établissement et les dates d’inscription, de résiliation (15/11/2027) et d’effacement (03/12/2027) : aucun numéro ne sera redonné.</li>'
 '<li>Les pièces propres de PILIQI : ses factures et avoirs, leurs paiements et leurs relances, l’abonnement et ses suspensions, que l’éditeur garde dix ans.</li>'
 '<li>Les comptes de la société gardent leur ligne, sous le nom « Compte effacé ».</li></ul></div></section>'
 '<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Attestation de départ</h3></div></div><div class="sb"><div class="p21-note p21-note--ok">%s<div><b>Annoncée par e-mail</b> · l’attestation de départ se télécharge depuis cet e-mail, par un lien valable 30 jours.</div></div></div></section>'
 '</div></div></div>')%(ico,ico_ok)
s=remplacer_main(s,main)
# en-tête et sélecteur : la société et le compte sont vidés (« Compte effacé »)
s=rempl(s,'<span class="av av-soc" title="J. Masson · Propriétaire · SARL Troc Multimédia">JM</span>','<span class="av av-soc" title="Compte effacé">CE</span>')
s=rempl(s,'<b>J. Masson</b><small>Propriétaire · SARL Troc Multimédia</small>','<b>Compte effacé</b><small>Société effacée</small>')
s=rempl(s,'<span class="tav">TR</span><span style="min-width:0"><b>TROC MULTIMÉDIA</b>','<span class="tav">SE</span><span style="min-width:0"><b>SOCIÉTÉ EFFACÉE</b>')
s=titre(s,'Après votre départ : société effacée · PILIQI')
s=bande(s,[nouveau('Après votre départ · données effacées','page « Après votre départ » après « Effacer maintenant » : la société est effacée, il ne reste que sa ligne et celles de ses établissements, les pièces propres de PILIQI et l’attestation de départ annoncée par e-mail',RD),
 ajout('effacée, la société garde sa ligne et celles de ses établissements, vidées de tout sauf le SIREN, les SIRET, les codes d’établissement et les dates d’inscription, de résiliation et d’effacement (donnees-personnelles.md l. 49).'),
 ajout('« Effacer maintenant » n’efface jamais les factures et avoirs de PILIQI, leurs paiements, leurs relances, l’abonnement ni ses suspensions, que l’éditeur garde dix ans (donnees-personnelles.md l. 50).'),
 ajout('un compte ne se supprime jamais : il se vide comme sa société, son nom remplacé par « Compte effacé » (donnees-personnelles.md l. 51).'),
 ajout('l’attestation de départ se télécharge depuis l’e-mail qui l’annonce, par un lien valable 30 jours (donnees-personnelles.md l. 49).')])
ecrire(DOS,NOM,s)
sauver_liens()
print('ok')
