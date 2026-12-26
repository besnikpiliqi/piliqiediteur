# Page « Écrans de l'essai gratuit » : sortie/index.html et sortie/img/NN.webp. Usage : python3 -I faire.py
import html,os
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
ICI=os.path.dirname(os.path.abspath(__file__))+'/'; B=os.path.normpath(ICI+'../..')+'/'; S=ICI+'sortie/'; os.makedirs(S+'img',exist_ok=True)
M='images-module-'
G=[('inscription','S’inscrire et essayer',[
 (M+'2-L3-lien-confirmation','La dernière étape de l’inscription','Un clic sur « Commencer l’essai gratuit » : 14 jours, sans payer et sans courrier.',0,0),
 (M+'2b-EM02-accuse-de-reception','L’e-mail de bienvenue','Il dit le dernier jour gratuit et mène à la démonstration.',0,0),
 (M+'24-N24.11-premieres-etapes-essai','L’accueil pendant les 14 jours','La société voit les jours qui restent, regarde la démonstration, prépare son espace et s’abonne quand elle veut.',0,1500),
 (M+'24-N24.11-premieres-etapes-micro-entrepreneur','Le même accueil pour un micro-entrepreneur','Les mêmes étapes, avec ses livres de micro-entrepreneur dans le menu.',0,1000)]),
('payer','Payer, puis recevoir le courrier',[
 (M+'24-N24.11-s-abonner','S’abonner','Le prix, « Chaque mois » ou « À l’année », la carte et l’adresse. Elle paie, et le courrier part aussitôt.',0,820),
 (M+'2-EM-abonnement-courrier-parti','L’e-mail après le paiement','L’argent est reçu, le courrier est parti. Son mois commence le jour où elle saisit le code.',0,0),
 (M+'24-N24.11-paiement-en-cours','Paiement par prélèvement','La banque met quelques jours : le courrier part dès que l’argent est reçu.',0,0),
 (M+'24-N24.11-s-abonner-paiement-refuse','La banque refuse le paiement','Rien n’est payé, aucun courrier ne part. La société recommence.',0,1000),
 (M+'24-N24.11-s-abonner-siren-deja-pris','Le SIREN est déjà pris','Une autre société s’est abonnée avant avec ce SIREN : refus, sans rien payer.',0,1000),
 (M+'24-N24.11-s-abonner-adresse-introuvable','L’adresse du siège est introuvable','La société paie, aucun courrier ne part ; elle vous envoie des pièces et vous la validez.',0,900),
 (M+'24-E24.1-verification-validee-abonnement-proprietaire','Le code est saisi','La société est validée : ventes et factures sont ouvertes, et son mois commence.',0,0)]),
('partir','Ne pas s’abonner, ou partir',[
 (M+'2-EM-essai-finit-dans-trois-jours','L’e-mail trois jours avant la fin','Il rappelle la date et propose de s’abonner.',0,0),
 (M+'2-X2-essai-termine-proprietaire','Les 14 jours sont finis','L’espace est bloqué : s’abonner, ou quitter PILIQI.',0,0),
 (M+'2-X2-essai-termine-administrateur','La même page pour un administrateur','Seul le propriétaire peut s’abonner ou partir.',0,0),
 (M+'2-EM-essai-termine','L’e-mail du jour où l’espace se bloque','Il dit jusqu’à quand les données attendent.',0,0),
 (M+'2-X2-quitter-piliqi','Quitter PILIQI','La société confirme avec son mot de passe ; ses données s’effacent 30 jours après.',0,620),
 (M+'2-EM-inscription-close-dans-sept-jours','L’e-mail sept jours avant la fermeture','Le dernier rappel.',0,0),
 (M+'2-X1-inscription-close-apres-l-essai','L’inscription est fermée','30 jours après la fin de l’essai, sans abonnement.',0,0)]),
('cabinet','Cabinet d’expertise comptable',[
 (M+'13-R13.1-accueil-essai','L’accueil d’un cabinet','Les mêmes 14 jours. PILIQI est gratuit pour lui : il demande le courrier, sans payer.',0,0),
 (M+'13-R13.1-demander-le-courrier','Demander le courrier','Le destinataire et l’adresse, sans aucun prix.',0,640)]),
('editeur','Votre espace d’éditeur',[
 (M+'25-N25.4-fiche-societe-essai','Une société en essai','Vous voyez son dernier jour gratuit, sans courrier ni abonnement.',0,0)])]
def bande(im):
    px=im.load(); fin=0; X=[int(im.size[0]*q) for q in (.01,.35,.7,.99)]
    for y in range(0,min(im.size[1],400)):
        if all(b>200 and r<110 and g<170 for r,g,b in (px[x,y][:3] for x in X)): fin=y
    return fin+1
def image(a):
    n,(p,t,ph,h,b)=a; im=Image.open(f'{B}essai-gratuit/images/{p}-clair-1280.webp').convert('RGB'); k=im.size[0]/1280; y0=bande(im)
    im=im.crop((0,int(y0+h*k),im.size[0],min(im.size[1],int(y0+b*k)) if b else im.size[1])); im=im.resize((1600,round(im.size[1]*1600/im.size[0])),Image.LANCZOS); im.save(f'{S}img/{n:02d}.webp',quality=74,method=5); return im.size
if __name__=='__main__':
    L=[(g,nom,e) for g,nom,es in G for e in es]
    with ProcessPoolExecutor(6) as x: T=list(x.map(image,enumerate((e for _,_,e in L),1)))
    corps='';n=0
    for g,nom,es in G:
        corps+=f'<section id="{g}"><h2>{html.escape(nom)}</h2>'
        for p,t,ph,h,b in es:
            n+=1; w,hh=T[n-1]; corps+=f'<figure id="e{n}"><figcaption><b>{n}</b><div><h3>{html.escape(t)}</h3><p>{html.escape(ph)}</p></div></figcaption><button type="button" aria-label="Voir en grand : {html.escape(t)}"><img src="img/{n:02d}.webp" width="{w}" height="{hh}" loading="lazy" alt="{html.escape(t)}"></button></figure>'
        corps+='</section>'
    nav=''.join(f'<a href="#{g}">{html.escape(nom)} <span>{len(es)}</span></a>' for g,nom,es in G)
    m=open(B+'ecrans-manquants/page/modele.html',encoding='utf-8').read().replace('<title>Écrans à accepter</title>','<title>Écrans de l’essai gratuit</title>').replace('rangés par espace : établissement, société, comptable, éditeur.','dans l’ordre : essayer, payer, recevoir le courrier, partir.').replace('<h1>@@N@@ écrans à accepter</h1>','<h1>L’essai gratuit : @@N@@ écrans à accepter</h1>').replace('aria-label="Espaces"','aria-label="Étapes"')
    open(S+'index.html','w',encoding='utf-8').write(m.replace('@@N@@',str(n)).replace('@@NAV@@',nav).replace('@@CORPS@@',corps)); print(n,'écrans',sum(os.path.getsize(S+'img/'+f) for f in os.listdir(S+'img'))//1024,'Ko')
