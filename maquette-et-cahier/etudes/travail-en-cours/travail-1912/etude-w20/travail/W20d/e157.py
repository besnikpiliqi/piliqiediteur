import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d')
from menus import *
DOS='images-module-11'
CPT='CM C. Martin Expert-comptable déclaré · SAS Mobile Express'
depart='images-module-11/C11.1-fec-de-l-expert-comptable-declare.html'
def ligne(f,d,etat):
    p='pastille--ok' if etat=='Utilisé' else 'pastille--attention'
    return ('<tr><td data-l="Fichier"><b>%s</b></td><td data-l="Dépôt">%s</td><td data-l="État"><span class="pastille %s pastille--petite"><span class="pastille__point"></span>%s</span></td><td data-l="Télécharger"><a class="bouton bouton--secondaire bouton--petit" href="#">%sTélécharger</a></td></tr>'
            %(f,d,p,etat,ICO_DL))
rows=''.join([
 ligne('loyer-novembre-2027-oberkampf.pdf','Hors d’une demande · déposé par S. Haddad le 02/11/2027','Utilisé'),
 ligne('energie-montreuil-EM-1127.pdf','Hors d’une demande · déposé par S. Haddad le 03/11/2027','Nouveau'),
 ligne('releve-banque-octobre-2027.pdf','Demande de documents du 05/11/2027 · déposé par S. Haddad le 08/11/2027','Utilisé'),
 ligne('assurance-flotte-AF-4410.pdf','Hors d’une demande · déposé par S. Haddad le 27/11/2027','Nouveau'),
])
champs=('<section class="carte"><div class="carte__tete"><h2 class="carte__titre">%s Choix du mois</h2></div><div class="grille-champs">'
 '<div class="champ"><label class="champ__libelle" for="exo">Exercice</label><select class="champ__saisie champ__saisie--liste" id="exo" name="exo"><option selected>Exercice 2027</option><option>Exercice 2026</option></select></div>'
 '<div class="champ"><label class="champ__libelle" for="mois">Mois</label><select class="champ__saisie champ__saisie--liste" id="mois" name="mois"><option selected>novembre 2027</option><option>octobre 2027</option></select></div></div></section>')%ICO_FEN
liste=('<section class="carte"><div class="carte__tete"><h2 class="carte__titre">%s Dépôts de novembre 2027</h2><span class="pastille pastille--neutre pastille--petite"><span class="pastille__point"></span>4 dépôts</span></div>'
 '<div class="apercu apercu--defile"><table class="apercu__table"><thead><tr><th>Fichier</th><th>Dépôt</th><th>État</th><th>Télécharger</th></tr></thead><tbody>%s</tbody></table></div>'
 '<p class="phrase-grise">Lecture seule : chaque fichier se télécharge en pièce jointe, jamais affiché dans une page de PILIQI. Un dépôt retiré par la société quitte la liste. Pour comptabiliser un dépôt, le joindre ou le classer, ouvrez « Pièces ».</p></section>')%(ICO_FEN,rows)
M=('<main class="main" id="main"><div class="page-m1 nouveau-ecran"><header class="fi-hd"><div class="tt"><h1>Justificatifs</h1></div></header>'
   '<div class="fi-stack"><div class="pile-m5">'+champs+liste+'</div></div></div></main>')
P='N11.1-justificatifs-societe-vus-expert-comptable-decla'
a=verifier_marque(nettoyer(lire(depart)))
a=titre(a,'Justificatifs · expert-comptable déclaré')
a=nav_on(a,'Justificatifs')
a=remplacer_main(a,M)
a=bande(a,[
 li_nouveau('Justificatifs · expert-comptable déclaré','la page « Justificatifs » de C. Martin dans l’espace de la société : en lecture, par mois, les dépôts de la société qu’il lit, avec leur état, nouveau ou utilisé, chaque fichier se téléchargeant en pièce jointe','cabinet-hors-des-etablissements.md l. 38'),
 li_ajout('la liste montre les dépôts d’une demande qu’il lit et, sous le partage « justificatifs déposés », ceux faits hors d’une demande ; un dépôt retiré quitte la liste (cabinet-hors-des-etablissements.md l. 38 ; echanges-cabinet-client.md l. 28).'),
 li_ajout('lecture seule : aucun geste sur un dépôt ; ils se font depuis « Pièces » (cabinet-hors-des-etablissements.md l. 38).'),
 li_ajout('les quatre dépôts de novembre 2027 et leurs noms de fichier sont des exemples inventés pour cette page ; le dépositaire est S. Haddad, propriétaire.'),
])
ecrire(DOS,P,a)
lister_liens(P,M)
enreg('E157',DOS,P,'Justificatifs · expert-comptable déclaré',CPT,'menu','La page « Justificatifs » de C. Martin : les dépôts de novembre 2027 de la société en lecture, avec leur état, chaque fichier se téléchargeant.','cabinet-hors-des-etablissements.md l. 38 ; echanges-cabinet-client.md l. 28')
enregistrer_liens(); enregistrer_crees()
