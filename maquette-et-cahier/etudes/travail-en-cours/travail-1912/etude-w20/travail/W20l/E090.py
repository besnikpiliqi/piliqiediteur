import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from lib import *
MODEL='images-module-07/E7.2-fiche-devis-retracte.html'
def main_modele():
    m=lire(MODEL); return strip_marques(m[m.index('<main'):m.index('</main>')])[len('<main class="main" id="main">'):]
def ligne(ref,art,q,pht,pttc,tht,tva,ttc):
    c=['',''];
    return ('<tr><td>%s</td><td>%s</td><td class="r">%s</td><td class="r">%s</td><td class="r">%s</td><td class="r">—</td><td class="r">20 %%</td><td class="r">%s</td><td class="r">%s</td><td class="r">%s</td></tr>')%(ref,art,q,pht,pttc,tht,tva,ttc)
def fiche(num,statut_html,banner,client,envoi,valide,extra_dl,accepte,transf,transfo_txt,envois,lignes,tots):
    m=main_modele()
    m=m.replace('DEV-MTR-2027-000079',num)
    m=regsub(m,r'<div class="fi-banner danger">.*?</div></div>',banner,1) if banner else regsub(m,r'<div class="fi-banner danger">.*?</div></div>','',1)
    m=rempl(m,'<span class="fi-badge danger ctr">Rétracté</span>',statut_html)
    m=rempl(m,'<dd>Camille Roux</dd>','<dd>%s</dd>'%client)
    m=rempl(m,'<dt>Dernier envoi le</dt><dd>29/11/2027</dd>','<dt>Dernier envoi le</dt><dd>%s</dd>'%envoi)
    m=rempl(m,'<dt>Valide jusqu’au</dt><dd>29/12/2027</dd></div>','<dt>Valide jusqu’au</dt><dd>%s</dd></div>%s'%(valide,extra_dl))
    m=rempl(m,'<dd>03/12/2027 · Camille Roux · ACC-MTR-2027-0005</dd>','<dd>%s</dd>'%accepte)
    m=rempl(m,'<dt>Transformé en facture</dt><dd>FAC-MTR-2027-000414</dd>','<dt>Transformé en facture</dt><dd>%s</dd>'%transf)
    m=rempl(m,'<dd>Un compte autorisé à vendre transforme le devis en facture.</dd>','<dd>%s</dd>'%transfo_txt)
    # envois
    i=m.index('<tbody>'); j=m.index('</tbody>')   # premier tbody = envois
    m=m[:i]+'<tbody>'+envois+m[j:]
    # lignes (deuxième tbody)
    i=m.index('<tbody>',m.index('<h3>Lignes</h3>')); j=m.index('</tbody>',i)
    m=m[:i]+'<tbody>'+lignes+m[j:]
    m=rempl(m,'<dd>110,75 €</dd>','<dd>%s</dd>'%tots[0]); m=rempl(m,'<dd>22,15 €</dd>','<dd>%s</dd>'%tots[1]); m=rempl(m,'<dd><b>132,90 €</b></dd>','<dd><b>%s</b></dd>'%tots[2])
    return m
def env(date,nature,dest,etat='ok',lab='Remis au serveur du destinataire'):
    return '<tr><td>%s</td><td>%s</td><td>%s</td><td><span class="pastille pastille--%s pastille--petite">%s</span></td><td><a class="lien-action" href="#">Voir le message envoyé</a></td></tr>'%(date,nature,dest,etat,lab)
OKB='<svg aria-hidden="true" class="i" fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="20"><circle cx="12" cy="12" r="9"></circle><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"></path></svg>'
def banner(txt): return '<div class="fi-banner gray">'+OKB+'<div>'+txt+'</div></div>'
# E090
I='E090'
s=titre(lire(dep(I)),'Fiche d’un devis refusé · PILIQI'); s=strip_marques(s); s=marque_css(s)
m=fiche('DEV-MTR-2027-000070','<span class="fi-badge danger ctr">Refusé</span>',
  banner('<b>Devis refusé.</b> Le client l’a refusé le 06/11/2027 par le lien du devis. Il reste figé : il ne s’envoie plus.'),
  'Place de marché en ligne','24/10/2027','23/11/2027','<div><dt>Refusé le</dt><dd>06/11/2027 · Place de marché en ligne · par le lien du devis</dd></div>','—','—','—',
  env('24/10/2027 à 11:05','Envoi','achats@placedemarche.example'),
  ligne('ECR-IP12','Écran de remplacement iPhone 12','1','149,17 €','179,00 €','149,17 €','29,83 €','179,00 €')+ligne('Service','Pose et main d’œuvre','1','33,33 €','40,00 €','33,33 €','6,67 €','40,00 €')+ligne('FILM-IP12','Film de protection écran','1','24,83 €','29,80 €','24,83 €','4,97 €','29,80 €'),
  ('207,33 €','41,47 €','248,80 €'))
s=remplacer_main(s,m)
s=bande(s,[nouveau('Devis · fiche d’un devis refusé','la fiche de DEV-MTR-2027-000070 refusé : son état, la date du refus, ses envois et ses lignes ; aucun geste d’envoi ni d’acceptation','devis.md l. 24–26'),
 ajout('un devis refusé reste figé et ne s’envoie plus (devis.md l. 24 et l. 26).'),
 ajout('la réponse du client est enregistrée une seule fois, avec ses traces, et l’établissement en est prévenu (devis.md l. 40).')])
ecrire(dos(I),nom(I),s)
# E111
I='E111'
s=titre(lire(dep(I)),'Fiche d’un devis transformé en facture · PILIQI'); s=strip_marques(s); s=marque_css(s)
m=fiche('DEV-MTR-2027-000069','<span class="fi-badge success ctr">Transformé en facture</span>',
  banner('<b>Devis transformé en facture.</b> La facture FAC-MTR-2027-000381 reprend ses lignes et ses prix et porte « Établie d’après le devis n° DEV-MTR-2027-000069 accepté le 29/10/2027 ». Le devis reste, figé.'),
  'SAS Nettoyage Pro Est','14/10/2027','13/11/2027','','29/10/2027 · SAS Nettoyage Pro Est · ACC-MTR-2027-000004','FAC-MTR-2027-000381','Faite le 29/10/2027 : un devis ne se transforme qu’une seule fois.',
  env('29/10/2027 à 16:12','Confirmation d’acceptation','compta@sasnettoyagepr.example')+env('14/10/2027 à 10:30','Envoi','compta@sasnettoyagepr.example'),
  ligne('BAT-IP13','Batterie de remplacement iPhone 13','1','99,17 €','119,00 €','99,17 €','19,83 €','119,00 €')+ligne('Service','Pose et main d’œuvre','1','32,50 €','39,00 €','32,50 €','6,50 €','39,00 €')+ligne('CAB-USBC1','Câble USB-C 1 m','2','10,75 €','12,90 €','21,50 €','4,30 €','25,80 €')+ligne('VERRE-IP13','Verre trempé iPhone 13','2','16,71 €','20,05 €','33,42 €','6,68 €','40,10 €'),
  ('186,59 €','37,31 €','223,90 €'))
s=remplacer_main(s,m)
s=bande(s,[nouveau('Devis · fiche d’un devis transformé en facture','la fiche de DEV-MTR-2027-000069 : état « Transformé en facture », numéro de la facture née du devis, envois et lignes','devis.md l. 70'),
 ajout('un devis accepté se transforme en facture une seule fois ; la facture reprend ses lignes et ses prix et porte « Établie d’après le devis n° … accepté le … » ; le devis reste, transformé et figé (devis.md l. 70).')])
ecrire(dos(I),nom(I),s)
for I in ['E090','E111']:
    lien(nom(I),'Voir le message envoyé','07:N7.3-modele-envoi-d-un-devis'); lien(nom(I),'Télécharger le PDF','affichage'); lien(nom(I),'Devis','07:E7.1-devis-colonne-envoi')
sauver_liens(); print('ok')
