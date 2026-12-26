import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from g6c import *
def radio(idf,nom,txt,coche,petit=''):
    return '<label class="case13" for="%s"><input type="radio" name="%s" id="%s"%s><span>%s%s</span></label>'%(idf,nom,idf,' checked' if coche else '',txt,('<small>%s</small>'%petit) if petit else '')
MISSIONS=[('Tenue de la comptabilité',False),('Présentation des comptes annuels',True),('Déclarations fiscales',False),('Paie et DSN',True),('Juridique annuel',True),('Conseil',False)]
def corps19(etat,version=True):
    if etat=='vide':
        return alerte('info','Aucun modèle de lettre de mission : le propriétaire du cabinet les règle dans Méthodes du cabinet.')+'<p class="petit13">Le modèle se choisit parmi les modèles actifs du cabinet.</p>'
    haut=''
    ms=MISSIONS if etat!='refus' else [(n,False) for n,_ in MISSIONS]
    if etat=='refus': haut=alerte('danger','Cochez au moins une mission.')
    c=haut+select('Modèle de lettre de mission','p-modele',['Présentation et paie · version du 01/12/2027','Tenue et déclarations · version du 15/11/2027'],'Présentation et paie · version du 01/12/2027','Les textes de la version en vigueur du modèle sont copiés dans la lettre ; ils s’y changent tant qu’elle n’est pas signée.')
    c+='<div class="m22-pile"><span class="champ__libelle">Missions de la lettre</span>'+''.join(case('p-m%d'%i,n,v) for i,(n,v) in enumerate(ms))+'</div>'
    if version:
        c+='<div class="m22-pile"><span class="champ__libelle">Nouvelle version de la lettre</span>'+radio('p-b1','p-base','Partir de la version du 03/12/2027',True,'Les textes déjà écrits dans la version précédente sont repris.')+radio('p-b2','p-base','Repartir du modèle',False,'Les textes du modèle en vigueur y sont recopiés ; ce que remplit le dossier reste.')+'</div>'
    return c
def mk19(nom,etat,tg,quoi,version=True):
    s=lire(N176)
    f=fen('Préparer la lettre de mission','Dossier 0427 SAS Atelier Morel',corps19(etat,version),btn('Annuler','secondaire')+btn('Préparer la lettre','principal',icone=CHECK),grande=False)
    mkd(D17,nom,'W22-19',tg,'fenêtre',quoi,M+' l. 60 et l. 61',s,[nouv(tg,quoi,M+' l. 60 et l. 61'),
      ajt('le choix du modèle actif et les cases des missions ; pour une nouvelle version, « Partir de la version du [date] » ou « Repartir du modèle » ; « Préparer la lettre » copie dans la lettre les textes de la version en vigueur du modèle, que le chef de mission et le signataire changent tant qu’elle n’est pas signée',M+' l. 60 et l. 61'),
      ajt('sans modèle actif, la fenêtre dit « Aucun modèle de lettre de mission : le propriétaire du cabinet les règle dans Méthodes du cabinet. » ; « Préparer la lettre » porte son jeton et s’inscrit à l’historique du dossier',M+' l. 60'),
      donnees('les modèles, les missions et les dates sont inventés')],CLAIRE,css=CSSF,hautes=True,fenetre=f)
mk19('N17.16-fenetre-preparer-la-lettre-de-mission','rempli','Préparer la lettre · nouvelle version','Fenêtre « Préparer la lettre de mission » ouverte par « Repartir du modèle » : le modèle actif, les missions cochées et le choix « Partir de la version du 03/12/2027 » ou « Repartir du modèle ».')
mk19('N17.16-fenetre-preparer-la-lettre-de-mission-premiere-lettre','rempli','Préparer la lettre · première lettre','La même fenêtre pour une première lettre : le modèle et les missions, sans choix de version.',version=False)
mk19('N17.16-fenetre-preparer-la-lettre-de-mission-sans-modele','vide','Préparer la lettre · sans modèle','« Aucun modèle de lettre de mission : le propriétaire du cabinet les règle dans Méthodes du cabinet. »',version=False)
mk19('N17.16-fenetre-preparer-la-lettre-de-mission-refus','refus','Préparer la lettre · aucune mission','Refus : « Cochez au moins une mission. »')
def n176_apres():
    s=lire(N176); j=s.rfind('</style>')
    a=s.index('<section class="carte">',s.index('<header class="page-tete13">',j))
    return s[:a]+alerte('ok','Lettre préparée d’après le modèle « Présentation et paie » du 01/12/2027 : les rubriques de la version en vigueur sont remplies, les autres restent vides.')+s[a:]
mkd(D17,'N17.16-fenetre-preparer-la-lettre-de-mission-apres','W22-19','Lettre de mission · préparée','après','Retour à la lettre : « Lettre préparée d’après le modèle « Présentation et paie » du 01/12/2027 », rubriques remplies et vides.',M+' l. 60',n176_apres(),[nouv('Lettre de mission · préparée','la lettre de mission après « Préparer la lettre » : les textes de la version du modèle copiés, la rubrique encore vide signalée avant la signature',M+' l. 60 et l. 61'),donnees('le modèle, les missions et les dates sont inventés')],CLAIRE,css=CSSF,hautes=True)
print('g6d ok')
