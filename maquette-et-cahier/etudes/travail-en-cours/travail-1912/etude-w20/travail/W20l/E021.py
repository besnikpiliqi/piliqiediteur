import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
DEP='images-module-1d/images-module-10-E10.1-ajouter-une-charge-service-hors-de-france.html'
NOM='N10.1-fenetre-types-charge-types-habituels-coches-type'
s=lire(DEP)
s=titre(s,'Types de charge · PILIQI'); s=strip_marques(s); s=marque_css(s)
s=css_en_plus(s,'''.w20-tc{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:4px 18px;margin:8px 0 4px}
.w20-tc .fi-chk{font-weight:400;font-size:13.5px;line-height:22px}
.w20-h{margin:16px 0 4px;font:650 14px/20px var(--f-b);color:var(--tx)}
.w20-tc-liste{list-style:none;margin:6px 0 0;padding:0}
.w20-tc-liste li{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:8px 0;border-bottom:1px dashed var(--ln)}
.w20-tc-liste small{color:var(--tx3);font-size:12.5px}
.w20-tc-act{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}''')
liste=['Loyer','Électricité','Gaz','Eau','Téléphone et internet','Assurances','Honoraires','Entretien et réparations','Fournitures','Carburant','Location d’un véhicule de tourisme','Entretien d’un véhicule de tourisme','Hébergement','Repas et réceptions','Cadeaux','Transport de personnes','Frais bancaires','Publicité','Transport de marchandises','Sous-traitance','Location de matériel','Formation','Abonnements et logiciels','Autres']
chk=''.join('<label class="fi-chk"><input type="checkbox"%s/><span>%s</span></label>'%(' checked=""' if t in('Loyer','Électricité') else '',t) for t in liste)
corps=('<p class="fi-desc">Un type « habituel » de la liste de PILIQI garde sa ligne dans le tableau des charges même sans charge dans l’année. Le loyer et l’électricité le sont par défaut.</p>'
 '<h3 class="w20-h">Types de PILIQI habituels de la société</h3><div class="w20-tc">'+chk+'</div>'
 '<h3 class="w20-h">Types de la société</h3><ul class="w20-tc-liste">'
 '<li><span>Réparations sous-traitées (écrans)<br><small>Sous-traitance · 4 charges</small></span><span class="fi-badge success">Actif</span></li>'
 '<li><span>Nettoyage des vitrines<br><small>Entretien et réparations · aucune charge</small></span><span class="fi-badge success">Actif</span></li>'
 '<li><span>Maintenance des caisses<br><small>Entretien et réparations · 5 charges de 2026</small></span><span class="fi-badge">Archivé</span></li></ul>'
 '<div class="w20-tc-act"><button class="fi-btn gray sm" type="button">Ajouter un type</button><button class="fi-btn gray sm" type="button">Supprimer un type</button></div>')
pied='<button class="fi-btn gray" data-a="mclose" type="button">Fermer</button>'
s=poser_voile(s,fenetre('Types de charge',corps,pied,'w4'))
s=bande(s,[nouveau('Charges · types de charge','fenêtre « Types de charge » : les types de PILIQI cochés « habituels » et les types de la société, actifs ou archivés','charges-et-tva.md l. 26 et l. 31'),
 ajout('types « habituels » : un type sans charge de l’année n’a pas de ligne, sauf ceux de la liste de PILIQI que la société coche, le loyer et l’électricité par défaut (charges-et-tva.md l. 26).'),
 ajout('types de la société : un type qu’aucune charge ne porte se supprime, un type qui sert s’archive ; seuls le propriétaire et l’administrateur coché y touchent, jamais le comptable (charges-et-tva.md l. 31).')])
ecrire('images-module-10',NOM,s)
lien(NOM,'Fermer','depart')
lien(NOM,'Ajouter un type','09:E9.7-ajouter-un-type-de-charge')
lien(NOM,'Supprimer un type','09:E9.7-supprimer-un-type-de-charge')
lien(NOM,'Loyer','affichage')
sauver_liens()
print('ok')
