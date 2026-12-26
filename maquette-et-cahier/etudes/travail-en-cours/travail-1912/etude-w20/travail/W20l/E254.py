import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
def base(I,t):
    s=lire(dep(I)); s=titre(s,t); s=strip_marques(s); s=marque_css(s)
    s=rempl(s,'<details class="menu-gestes" open="">','<details class="menu-gestes">')
    return s
I='E254'; NOM=nom(I)
s=base(I,'Corriger avec un motif · PILIQI')
corps=('<p class="fi-desc">La charge « Loyer » de Foncière de l’Est (pièce du 01/11/2027, 3 480,00 € TTC) est validée : elle ne change jamais. La correction crée une extourne et une charge nouvelle, liées à elle et que la société voit, toutes deux au mois de TVA de la charge (novembre 2027).</p>'
 '<div class="fi-form"><label class="fi-fld full"><span class="lb">Motif<sup aria-hidden="true">*</sup></span><span class="fi-in"><textarea maxlength="1000" name="motif" required="" rows="3">Le loyer de novembre comprenait une régularisation de charges de 2026.</textarea></span><span class="hp">Obligatoire : il est inscrit au journal d’audit de la société.</span></label></div>')
pied='<button class="fi-btn" type="button">Corriger</button><button class="fi-btn gray" data-a="mclose" type="button">Annuler</button>'
a=poser_voile(s,fenetre('Corriger avec un motif',corps,pied,'w2'))
a=bande(a,[nouveau('Charges · corriger avec un motif','fenêtre « Corriger avec un motif » d’une charge validée : le motif obligatoire, puis une extourne et une charge nouvelle liées à elle','charges-et-tva.md l. 46'),
 ajout('validée, une charge ne se modifie ni ne s’efface jamais ; « Corriger », par qui valide et avec un motif, crée une extourne et une charge nouvelle, au mois de TVA de la charge, ou au mois en cours quand celui-ci est déjà déclaré (charges-et-tva.md l. 46).'),
 ajout('le geste porte son jeton de demande répétée et s’inscrit au journal d’audit de la société (charges-et-tva.md l. 48).')])
ecrire(dos(I),NOM,a)
lien(NOM,'Corriger','10:'+NOM+'-apres'); lien(NOM,'Annuler','depart'); lien(NOM,'Fermer','depart'); lien(NOM,'Motif','affichage')
# après
b=base(I,'Charge corrigée · PILIQI')
i=b.index('<tr class="chx-r" data-charge="e672">'); j=b.index('</tr>',i)+5
orig=b[i:j]
def cellules(r): return re.findall(r'<td.*?</td>',r,re.S)
c=cellules(orig); assert len(c)==7
def etat(cls,sym,lab,petit): return '<td class="chx-et"><span class="piliqi-charges__etat"><span aria-hidden="true" class="piliqi-charges__case piliqi-charges__case--%s">%s</span>%s</span><small>%s</small></td>'%(cls,sym,lab,petit)
orig2=orig.replace(c[0],etat('validee','✓','Validée','Validée par le cabinet · corrigée le 03/12/2027'))
ext='<tr class="chx-r" data-charge="e672x">'+etat('validee','✓','Validée','Extourne du loyer du 01/11/2027')+c[1]+c[2]+c[3]+c[4].replace('3 480,00 €','−3 480,00 €')+c[5].replace('580,00 €','−580,00 €')+c[6]+'</tr>'
nou='<tr class="chx-r" data-charge="e672n">'+etat('a_valider','!','À valider','Correction du loyer du 01/11/2027')+c[1]+c[2]+c[3]+c[4]+c[5]+c[6]+'</tr>'
b=b[:i]+orig2+ext+nou+b[j:]
b=rempl(b,'<dd class="v pc-wa">5</dd>','<dd class="v pc-wa">6</dd>')
b=rempl(b,'<small>14 charges chiffrées sur 15</small>','<small>16 charges chiffrées sur 17</small>')
b=flash_dans_main(b,flash('Charge corrigée','Le loyer du 01/11/2027 est extourné et remplacé par une charge nouvelle, liées à lui, toutes deux en novembre 2027. Le motif est inscrit au journal d’audit.'))
b=bande(b,[nouveau('Charges · charge corrigée','la liste du mois après « Corriger avec un motif » : la charge d’origine, son extourne et la charge nouvelle, liées','charges-et-tva.md l. 46'),
 ajout('l’extourne et la charge nouvelle se montrent à la société sous la charge d’origine (charges-et-tva.md l. 46).')])
ecrire(dos(I),NOM+'-apres',b)
sauver_liens(); print('ok')
