import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20n')
from lib import *
DOS='images-module-20'
CAT='catalogue.md'
ACH='achats-et-stock.md'
ECH='echanges-cabinet-client.md'

def champ(i,lib,val,fac=False,extra=''):
    return '<div class="champ"><label class="champ__libelle" for="%s">%s%s</label><input class="champ__saisie" id="%s" name="%s" type="text" value="%s"%s/></div>'%(i,lib,' <span class="champ__facultatif">facultatif</span>' if fac else '',i,i,val,extra)

# ---------- E011 : fenêtre Modifier le fournisseur de la société, et après ----------
def e011():
    NOM='N20.5-fenetre-modifier-fournisseur-societe'
    DEP='images-module-20/E20.5-fiche-fournisseur-archivee-compte-et-documents.html'
    pays=('<div class="champ"><label class="champ__libelle" for="f-pays">Pays ou territoire</label><select class="champ__saisie champ__saisie--liste" id="f-pays" name="f-pays"><option selected="">France métropolitaine</option><option>Guadeloupe</option><option>Martinique</option><option>Guyane</option><option>La Réunion</option><option>Mayotte</option><option>Saint-Martin</option><option>Saint-Barthélemy</option><option>Saint-Pierre-et-Miquelon</option><option>Monaco</option><option>Allemagne (DE)</option><option>Belgique (BE)</option><option>Espagne (ES)</option><option>Italie (IT)</option><option>Pays-Bas (NL)</option></select><p class="champ__aide">Un fournisseur établi en France a son SIREN ; hors de France ou à Monaco, son n° de TVA ou un autre identifiant, sans SIREN.</p></div>')
    corps=(pays+champ('f-nom','Nom du fournisseur','Distrimobile France')
      +'<div class="grille-champs">'+champ('f-siren','SIREN','009307554')+champ('f-siret','SIRET','00930755487459',True)+'</div>'
      +champ('f-tva','N° de TVA','FR60009307554',True)
      +'<div class="grille-champs">'+champ('f-adresse','Adresse','12 rue de la Réunion',True)+champ('f-ville','Code postal et ville','75020 Paris',True)+'</div>'
      +'<div class="grille-champs">'+champ('f-tel','Téléphone','01 55 00 12 40',True)+champ('f-mail','E-mail','factures@distrimobilefr.example',True)+'</div>'
      +'<div class="grille-champs">'+champ('f-contact','Contact','Nadia Weber',True)+champ('f-fonction','Fonction','Responsable commerciale',True)+'</div>')
    pied='<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">Enregistrer</a>'
    v=('<div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre fenetre--large" role="dialog"><div class="fenetre__tete"><span class="fenetre__icone"></span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Modifier le fournisseur</h2><p class="fenetre__sous-titre">Distrimobile France · la fiche sert à toute la société</p></div><button aria-label="Fermer" class="bouton-fermer" type="button"></button></div><div class="fenetre__corps">'+corps+'</div><div class="fenetre__pied">'+pied+'</div></section></div>')
    s=nouvelle(DEP,'Fenêtre modifier le fournisseur de la société'); s=nettoie(s); s=marques(s)
    s=pose_voile(s,v)
    s=bande(s,[nouveau('Modifier le fournisseur de la société','la fenêtre qui s’ouvre depuis « Modifier » sur la fiche d’un fournisseur, avec les champs de « Nouveau fournisseur » préremplis ; un fournisseur archivé reste modifiable dans l’espace de la société (%s l. 90)'%CAT)+'.',
      '<b>Ajout</b> · la modification vaut pour toute la société et s’inscrit au journal d’audit (%s l. 85).'%CAT,
      '<b>Ajout</b> · le SIRET est unique dans la société : un SIRET déjà pris est refusé (%s l. 91 et l. 94).'%CAT,
      '<b>Ajout</b> · le contact et sa fonction sont facultatifs, 100 caractères au plus ; le compte bancaire et les documents se changent depuis leurs propres blocs (%s l. 99 à l. 105).'%CAT])
    print(ecrire(DOS,NOM,s))
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Enregistrer','20:'+NOM+'-apres'))
    # après
    s=nouvelle(DEP,'Fiche du fournisseur modifiée'); s=nettoie(s); s=marques(s)
    s=une(s,'<dd>01 55 00 12 34</dd>','<dd>01 55 00 12 40</dd>')
    s=une(s,'modifiée le 04/11/2027 dans Vincennes · Château par T. Girard.','modifiée le 03/12/2027 dans La société par S. Haddad.')
    s=pose_flash_apres(s,'<main class="main" id="main"><div class="nouveau-ecran">','Fiche du fournisseur enregistrée','Les changements valent pour toute la société. La modification est inscrite au journal d’audit.')
    s=bande(s,[nouveau('Fiche du fournisseur modifiée','la fiche de Distrimobile France après « Enregistrer » : téléphone changé, ligne « modifiée le … par … » mise à jour (%s l. 85)'%CAT)+'.'])
    print(ecrire(DOS,NOM+'-apres',s))

# ---------- E012 : liste des fichiers après retrait ----------
def e012():
    NOM='N20.1-liste-fichiers-piece-brouillon-apres-retrait-fic'
    DEP='images-module-1d/images-module-20-E20.1-073-nouvelle-facture-d-achat-fichiers-acceptes-et-documents-joints.html'
    s=nouvelle(DEP,'Fichiers d’une pièce de brouillon après le retrait d’un fichier'); s=nettoie(s); s=marques(s)
    s=re_une(s,r'<li class="p20-f"><span class="p20-f__ic">(?:(?!</li>).)*?2 · IMG_2041\.HEIC.*?</li>',
      '<li class="p20-f p20-f--retire"><span class="p20-f__ic"></span><p class="p20-f__nom">IMG_2041.HEIC</p><div class="p20-f__etat"><span class="pastille pastille--neutre"><span class="pastille__point"></span>Retiré · gardé</span></div><p class="p20-f__meta">Photo d’iPhone · 3,1 Mo · retirée à 10:47 par H. Perrin · gardée avec sa copie IMG_2041.jpg</p></li>')
    s=une(s,'3 · facture-0412-page-2-nette.jpg','2 · facture-0412-page-2-nette.jpg')
    s=pose_flash_apres(s,'<main class="main" id="main">','Fichier retiré','IMG_2041.HEIC ne fait plus partie de la pièce ; il reste gardé, marqué « Retiré ». Le retrait est inscrit au journal d’audit.')
    s=bande(s,[nouveau('Fichiers d’une pièce de brouillon après un retrait','la liste des fichiers de la pièce après « Retirer » : le fichier reste gardé, marqué « Retiré », les autres gardent leur ordre (%s l. 30)'%ACH)+'.',
      '<b>Ajout</b> · dans un brouillon un fichier se retire ou se remplace, gardé et marqué ; après la validation, rien ne se retire (%s l. 30).'%ACH])
    print(ecrire(DOS,NOM,s))

# ---------- E173 : relance envoyée ----------
def e173():
    NOM='N20.1-relance-envoyee-demande-comptable'
    DEP='images-module-20/F20.1-R15.1-joindre-des-fichiers-trop-lourd.html'
    s=nouvelle(DEP,'Relance envoyée d’une demande du comptable'); s=nettoie(s); s=marques(s)
    s=retire_bloc(s,'<div class="voile voile--centre">')
    refus=re.search(r'<span class="geste-refuse13">.*?</span>',s,re.S).group(0)
    i=s.find('Avenant au crédit-bail du fourgon'); assert i>0
    a=s.find('<div class="dem15__g">',i); b=s.find('</div>',a)+6
    bloc_g=s[a:b]
    annul=re.search(r'<a class="bouton bouton--secondaire" href="#">(?:(?!</a>).)*?Annuler la demande</a>',bloc_g,re.S).group(0)
    neuf='<p class="dem15__note"><span>Relancée 1 fois, le 03/12/2027 à 10:20.</span></p><div class="dem15__g">'+refus+annul+'</div>'
    s=s[:a]+neuf+s[b:]
    s=pose_flash_apres(s,'<div class="page-m1">','Relance envoyée','Le client reçoit le même avis : « Votre comptable vous a posé une question. Connectez-vous à PILIQI pour y répondre. » Une relance par jour au plus pour chaque échange.')
    s=bande(s,[nouveau('Relance envoyée d’une demande du comptable','la demande « Avenant au crédit-bail du fourgon » après « Relancer » : la relance est notée, le geste se grise jusqu’au lendemain (%s l. 18)'%ECH)+'.',
      '<b>Ajout</b> · la relance se fait à la main, une fois par jour et par échange au plus, et renvoie le même avis ; aucune relance ne part d’elle-même (%s l. 18).'%ECH])
    print(ecrire(DOS,NOM,s))

# ---------- E174 : fil clos ----------
def e174():
    NOM='N20.1-fil-comptable-clos'
    DEP='images-module-20/F20.1-R15.1-joindre-des-fichiers-trop-lourd.html'
    s=nouvelle(DEP,'Fil du comptable clos'); s=nettoie(s); s=marques(s)
    s=retire_bloc(s,'<div class="voile voile--centre">')
    s=re_une(s,r'</svg>Fil ouvert</h2><a class="bouton bouton--secondaire" href="#">(?:(?!</a>).)*?Clore le fil</a>','</svg>Fil clos</h2>')
    s=une(s,'<span class="pastille pastille--info"><span class="pastille__point"></span>Ouvert</span></div><h3 style="margin:0;font-size:16px">Tickets de novembre</h3>','<span class="pastille pastille--neutre"><span class="pastille__point"></span>Clos</span></div><h3 style="margin:0;font-size:16px">Tickets de novembre</h3>')
    i,j=bloc(s,'<div class="comp15">')
    s=s[:i]+'<p class="petit13">Fil clos le 03/12/2027 par Claire D. Il se lit sans plus recevoir de message ; un nouveau fil reprend le sujet.</p>'+s[j:]
    s=une(s,'Inès B. : Merci, je termine novembre cette semaine…','Claire D. : Fil clos le 03/12/2027.')
    s=pose_flash_apres(s,'<div class="page-m1">','Fil clos','Le fil « Tickets de novembre » se lit sans plus recevoir de message. La clôture est inscrite au journal d’audit.')
    s=bande(s,[nouveau('Fil du comptable clos','le fil « Tickets de novembre » après « Clore le fil » : marqué « Fil clos le JJ/MM/AAAA par [nom] », sans zone d’écriture (%s l. 19)'%ECH)+'.',
      '<b>Ajout</b> · un fil se clôt, du côté du comptable, par tout membre de l’équipe du dossier sauf la consultation, jamais par la société ; un nouveau fil reprend le sujet (%s l. 19).'%ECH])
    print(ecrire(DOS,NOM,s))
if __name__=='__main__':
    e011(); e012(); e173(); e174()
