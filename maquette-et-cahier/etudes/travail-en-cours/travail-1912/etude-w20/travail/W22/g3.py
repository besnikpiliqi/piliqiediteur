import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from g2 import *
import html as _h
def rub(titre,idf,txt):
    if txt: comp='%d caractères'%len(txt); tag=''
    else: comp='0 caractère'; tag=past('attention','Vide')
    return ('<div class="m22-rub"><div class="m22-rub__tete"><label class="champ__libelle" for="%s">%s</label><span>%s <span class="m22-rub__compteur">%s</span></span></div><textarea class="champ__saisie m22-texte" id="%s" name="%s" rows="3">%s</textarea></div>'%(idf,titre,tag,comp,idf,idf,_h.escape(txt)))
T={'droits':'Le client remet ses pièces avant le 10 du mois suivant ; le cabinet répond à ses demandes sous cinq jours ouvrés.',
 'deonto':'Le cabinet exerce sa mission dans le respect du code de déontologie et des normes professionnelles de l’Ordre.',
 'mandat':'Le mandat comprend les missions cochées ci-dessous et rien d’autre ; toute mission supplémentaire fait l’objet d’un avenant.',
 'duree':'La lettre vaut pour un an et se renouvelle par tacite reconduction, sauf dénonciation avec préavis de trois mois.',
 'hono':'Les honoraires sont fixés dans la lettre, au forfait mensuel ; un budget de temps en donne la mesure.',
 'cg':'Les conditions générales du cabinet, dans leur version du 01/12/2027, font partie de la lettre.'}
COMM=[('Droits et obligations de chacun','droits'),('Renvoi au code de déontologie et aux normes de l’Ordre','deonto'),('Étendue du mandat','mandat'),('Durée et renouvellement','duree'),('Conditions des honoraires','hono'),('Conditions générales','cg')]
NP=[('Nature et objectif de la mission : ni audit ni examen limité','np1','Mission de présentation des comptes annuels : ni un audit ni un examen limité ; aucune assurance n’est donnée sur les comptes.'),
 ('Responsabilités de chacun','np2','Le cabinet répond de ses diligences ; le client répond de ses comptes et de ses informations.'),
 ('Renvoi au code de déontologie et à la norme','np3','La mission suit le code de déontologie et la norme professionnelle applicable à la mission de présentation.'),
 ('La mission ne vise pas à déceler les erreurs, actes illégaux ou autres irrégularités','np4','La mission n’a pas pour objet de déceler les erreurs, les actes illégaux ou les autres irrégularités.'),
 ('Limites des diligences','np5','Les diligences ne comprennent ni le contrôle de la réalité et de l’exhaustivité des opérations, ni celui des inventaires physiques, ni l’appréciation du contrôle interne.'),
 ('Responsabilité de l’entité sur les informations fournies','np6','L’entité répond de la fiabilité, de l’exhaustivité et de l’exactitude des informations qu’elle fournit.'),
 ('Référentiel comptable','np7','Plan comptable général.'),
 ('Conclusion par une attestation','np8','La mission se conclut par une attestation sur la cohérence et la vraisemblance des comptes annuels.')]
def taches(rows,idp):
    lig=[ligne([cell('Tâche','<span>%s</span>'%t),cell('Qui',select('Qui','%s%d'%(idp,i),['Cabinet','Client'],q).replace('<div class="champ">','<div class="champ" style="margin:0">').replace('<label class="champ__libelle" for="%s%d">Qui</label>'%(idp,i),'<label class="champ__libelle" for="%s%d" style="position:absolute;left:-9999px">Qui</label>'%(idp,i))),cell('Gestes',btn('Retirer','secondaire',True),True)]) for i,(t,q) in enumerate(rows)]
    return table('minmax(0,2fr) minmax(0,1fr) auto',['Tâche','Cabinet ou client','Gestes'],lig,'Répartition des tâches')+'<div style="margin-top:8px">'+btn('Ajouter une tâche','secondaire',True,PLUS)+'</div>'
def bloc_mission(nom,idm,coche,contenu=''):
    return '<div class="m22-pile" style="padding:14px 16px;border-radius:14px;box-shadow:inset 0 0 0 1px var(--m1-trait)">'+case(idm,'<b style="font-weight:650">%s</b>'%nom,coche)+(contenu if coche else '')+'</div>'
def c9(etat):
    vide=(etat=='vide')
    def tx(k): return '' if vide else T[k]
    msg=''
    if etat=='refus-version': msg=alerte('danger','Cette méthode a changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état.')
    if etat=='apres': msg=alerte('ok','Version du 03/12/2027 enregistrée. Les lettres déjà préparées ou signées ne changent pas.')
    nom='' if vide else 'Présentation et paie'
    fil='<nav class="m22-fil" aria-label="Fil d’Ariane"><a class="lien-discret" href="#">Méthodes du cabinet</a> › <a class="lien-discret" href="#">Lettres de mission</a> › %s</nav>'%(nom or 'Nouveau modèle')
    communs=carte('Textes communs','<div class="m22-pile">'+''.join(rub(t,'tc-'+k,tx(k)) for t,k in COMM)+'</div>')
    pres=('<div class="m22-pile">'+rub('Ce qu’elle comprend','pr-comp','' if vide else 'Établissement des comptes annuels à partir de la comptabilité, bilan, compte de résultat et annexe.')
       +rub('Pièces à fournir et délais','pr-pieces','' if vide else 'Relevés bancaires, factures et inventaire de fin d’exercice, au plus tard le 31 janvier.')
       +'<div class="m22-pile"><span class="champ__libelle">Répartition des tâches</span>'+taches([('Établir les comptes annuels','Cabinet'),('Tenir et classer les pièces justificatives','Client')],'pt')+'</div>'
       +'<div class="m22-pile"><h4 style="margin:0;font-size:13.5px;line-height:19px;font-weight:650">Rubriques de la mission de présentation</h4>'+''.join(rub(t,k,'' if vide else x) for t,k,x in NP)+'</div></div>')
    paie=('<div class="m22-pile">'+rub('Ce qu’elle comprend','pa-comp','Bulletins de paie, déclarations sociales (DSN) et registre du personnel.')
       +rub('Pièces à fournir et délais','pa-pieces','Variables de paie avant le 20 du mois.')
       +'<div class="m22-pile"><span class="champ__libelle">Répartition des tâches</span>'+taches([('Établir les bulletins et la DSN','Cabinet'),('Envoyer les variables de paie','Client')],'pp')+'</div>'
       +rub('Clauses de l’article 28 du RGPD','pa-rgpd','Le cabinet traite les données de paie sur instruction du client, garantit leur confidentialité et leur sécurité, et ne recourt à un sous-traitant ultérieur qu’avec son accord.')+'</div>')
    types=carte('Types de mission','<p class="petit13" style="margin-bottom:10px">Cocher un type de mission montre ou cache son bloc.</p><div class="m22-pile">'
       +bloc_mission('Tenue de la comptabilité','tm-tenue',False)+bloc_mission('Présentation des comptes annuels','tm-pres',True,pres)
       +bloc_mission('Déclarations fiscales','tm-decl',False)+bloc_mission('Paie et DSN','tm-paie',not vide,paie)
       +bloc_mission('Juridique','tm-jur',False)+bloc_mission('Conseil','tm-cons',False)+'</div>')
    remplit=('<div class="m22-lecture"><h3>Ce que PILIQI remplit dans la lettre</h3><ul><li>l’identité du cabinet, son inscription et la mention du tableau de l’Ordre</li><li>le client et le signataire</li><li>le partenaire EDI</li><li>la case de l’article 163</li></ul><span class="petit13">Il donne chaque autre rubrique vide, avec son titre, et ne livre aucun texte.</span></div>')
    return (fil+msg+carte('Modèle',champ('Nom','lm-nom',nom,'100 caractères au plus.',largeur='max-width:420px'))+communs+types+remplit
       +'<div class="m22-barre m22-barre--fin">'+btn('Enregistrer le modèle','principal',icone=CHECK)+'</div>')
def l9(t,quoi):
    return [nouv(t,quoi,M+' l. 57 à 59 ; '+EQ+' l. 52'),
     ajt('le nom du modèle (100 caractères au plus) et les textes communs : droits et obligations, renvoi au code de déontologie et aux normes de l’Ordre, étendue du mandat, durée et renouvellement, conditions des honoraires, conditions générales',M+' l. 57'),
     ajt('un bloc par type de mission, avec sa case : ce qu’elle comprend, les pièces et délais, la répartition des tâches ligne par ligne (« Cabinet » ou « Client ») ; la présentation des comptes y ajoute les huit rubriques de NP 2300, A4, la paie les clauses de l’article 28 du RGPD',M+' l. 57 et l. 58'),
     ajt('l’encadré, en lecture, de ce que PILIQI remplit : identité et inscription du cabinet, mention du tableau, client, signataire, partenaire EDI, case de l’article 163 ; chaque autre rubrique reste vide',M+' l. 59'),
     donnees('les textes du cabinet, leurs formules et les délais sont inventés : PILIQI n’écrit aucune clause (%s l. 59)'%M)]
def mk9(nom,etat,tg,quoi,sorte='menu'):
    mk(nom,'W22-9',tg,sorte,quoi,M+' l. 57 à 59','Lettres de mission',c9(etat),l9(tg,quoi),hautes=True)
mk9('N16.7-modele-de-lettre-de-mission','rempli','Méthodes · modèle de lettre','Le modèle « Présentation et paie » : textes communs, blocs « Présentation des comptes annuels » et « Paie et DSN » cochés, encadré de ce que PILIQI remplit.')
mk9('N16.7-modele-de-lettre-de-mission-vide','vide','Méthodes · modèle de lettre · nouveau','Un nouveau modèle : chaque rubrique vide, avec son titre et « Vide ».')
mk9('N16.7-modele-de-lettre-de-mission-refus-version','refus-version','Méthodes · modèle de lettre · version changée','Refus : « Cette méthode a changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir son état. »')
mk9('N16.7-modele-de-lettre-de-mission-apres','apres','Méthodes · modèle de lettre enregistré','« Version du 03/12/2027 enregistrée. Les lettres déjà préparées ou signées ne changent pas. »','après')
print('g3 ok')
