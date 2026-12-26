# Page « Seize images à accepter » : sortie/index.html et sortie/NN.webp. Usage : python3 -I faire.py
import html,os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
ICI=os.path.dirname(os.path.abspath(__file__))+'/'; B=os.path.normpath(ICI+'../..')+'/'; S=ICI+'sortie/'; os.makedirs(S,exist_ok=True)
G=[('graphiques','A. Les graphiques du tableau de bord',[
 ('graphiques/images/1-par-annee.png','Par année, et par vendeur','« Découper par » : mois, trimestre ou année, sur dix ans au plus. À droite, les ventes de chaque vendeur.'),
 ('graphiques/images/2-par-trimestre.png','Par trimestre, avec le cumul','Le cumul depuis le début de l’année, et la comparaison avec l’année d’avant.'),
 ('graphiques/images/3-ecart-et-tendance.png','Écart en % sur un an, et la tendance','Chaque mois comparé au même mois de l’an dernier. À droite, la tendance sur trois mois.'),
 ('graphiques/images/4-detail-d-un-mois.png','Cliquer pour voir le détail','Un clic sur un mois montre ses jours, un clic sur un jour montre ses documents, « Revenir » ramène au début.'),
 ('graphiques/images/5-telephone.png','Sur un téléphone','Les mêmes graphiques, l’un sous l’autre.')]),
('sans-comptable','B. Une société qui fait sa comptabilité seule',[
 ('sans-comptable/images/1-declaration-2035-a-preparer.png','La déclaration 2035 à préparer','Pour une profession libérale : PILIQI la prépare depuis les écritures validées.'),
 ('sans-comptable/images/2-declaration-2035-preparee.png','La déclaration 2035 préparée','Les montants sont remplis ; elle la dépose sur le site des impôts, puis note le dépôt.'),
 ('sans-comptable/images/3-pieces.png','Pièces','Toutes ses pièces au même endroit, avec celles qui n’ont pas encore d’écriture.'),
 ('sans-comptable/images/4-ecriture-depuis-un-modele.png','Une écriture depuis un modèle','Elle choisit un modèle et saisit le montant : les comptes sont déjà là.'),
 ('sans-comptable/images/5-modeles-d-ecritures.png','Ses modèles d’écritures','Pour les écritures qui reviennent, comme un loyer.'),
 ('sans-comptable/images/6-regles-d-affectation.png','Les règles de sa banque','Une opération qui porte un mot choisi est proposée au bon compte.'),
 ('sans-comptable/images/7-editions.png','Les éditions','Livre-journal, totaux par mois, grand livre, balance, et ce que chacun doit selon son retard.')]),
('guide','C. L’aide « Faire sa comptabilité pas à pas »',[
 ('aide-compta/images-2/1-guide-de-la-comptabilite-v2.png','Le sommaire du guide','Trente chapitres rangés par moment : avant de commencer, au fil des jours, chaque mois, en fin d’année…'),
 ('aide-compta/images-2/2-ajouter-une-charge-champ-par-champ-v2.png','Un chapitre, champ par champ','Pour chaque champ : quoi mettre, où le trouver, et un exemple.'),
 ('aide-compta/images/3-sur-telephone.png','Le même chapitre sur un téléphone','Le même texte, l’un sous l’autre.'),
 ('aide-compta/images-2/4-la-recherche-trouve-un-champ-v2.png','La recherche','Elle trouve un champ par son nom.')])]
n=0; corps=''
for g,nom,es in G:
    corps+=f'<section id="{g}"><h2>{html.escape(nom)}</h2>'
    for f,t,ph in es:
        n+=1; im=Image.open(B+f).convert('RGB')
        if im.size[0]>1600: im=im.resize((1600,round(im.size[1]*1600/im.size[0])),Image.LANCZOS)
        im.save(f'{S}{n:02d}.webp',quality=80,method=5); w,h=im.size; st=' style="max-width:420px;margin-inline:auto"' if w<1000 else ''
        corps+=f'<figure id="e{n}"><figcaption><b>{n}</b><div><h3>{html.escape(t)}</h3><p>{html.escape(ph)}</p></div></figcaption><button type="button"{st} aria-label="Voir en grand : {html.escape(t)}"><img src="{n:02d}.webp" width="{w}" height="{h}" loading="lazy" alt="{html.escape(t)}"></button></figure>'
    corps+='</section>'
nav=''.join(f'<a href="#{g}">{html.escape(nom)} <span>{len(es)}</span></a>' for g,nom,es in G)
m=open(B+'ecrans-manquants/page/modele.html',encoding='utf-8').read()
for a,b in (('<title>Écrans à accepter</title>','<title>Seize images à accepter</title>'),('rangés par espace : établissement, société, comptable, éditeur.','en trois groupes : les graphiques, la comptabilité faite seul, et son aide pas à pas.'),('<h1>@@N@@ écrans à accepter</h1>','<h1>@@N@@ images à accepter</h1>'),('aria-label="Espaces"','aria-label="Groupes"')): assert a in m,a; m=m.replace(a,b)
open(S+'index.html','w',encoding='utf-8').write(m.replace('@@N@@',str(n)).replace('@@NAV@@',nav).replace('@@CORPS@@',corps)); print(n,'images',sum(os.path.getsize(S+f) for f in os.listdir(S))//1024,'Ko')
