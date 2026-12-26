import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from lib3 import *
import html as _h
from g1 import tab_regles,REG,REGD
def contenu_de(page):
    s=lire(page); j=s.rfind('</style>'); i=s.index('<p class="roles-ici13">',j); e=s.index('</p>',i)+4
    return s[e:s.rfind('</div></main>')]
# ====================================================== écran 10
def c10():
    c=contenu_de('images-module-16/R16.5-ecritures-brouillards')
    a=c.index('<div class="gestes13">'); b=c.index('</div>',a)+6
    c=c[:a]+c[b:]
    n='Nouvelle écriture</a>'
    assert c.count(n)==1
    c=c.replace(n,n+'<a class="bouton bouton--secondaire" href="#">Depuis un modèle</a>')
    return c
def fen10(etat):
    haut=''
    if etat=='vide':
        corps=('<p class="m22-vide">Aucun modèle actif : le propriétaire du cabinet les règle dans Méthodes du cabinet.</p>')
        return fen('Écriture depuis un modèle','Dossier 0427 · SAS Atelier Morel',corps,btn('Annuler','secondaire'))
    date='03/12/2027'; 
    msg=''
    if etat=='mois-fige':
        date='15/09/2027'; msg=alerte('info','Le mois de septembre est figé : l’écriture s’enregistrera au 01/11/2027, avec sa date d’origine.')
    ligne3=lambda cpt,intit,sens,montant,idx,aux='',calc=False:('<div class="m22-ligne" style="grid-template-columns:minmax(0,1.3fr) 90px minmax(0,1.2fr) 170px"><div><span class="champ__libelle">Compte</span><div><b style="font-weight:600" class="mono13">%s</b> <span class="petit13" style="display:inline">%s</span></div></div><div><span class="champ__libelle">Sens</span><div>%s</div></div>%s%s</div>'%(cpt,intit,sens,
        (champ('Compte auxiliaire','aux%d'%idx,aux,'Compte de tiers : à choisir à l’application.') if aux else '<div></div>'),
        ('<div><span class="champ__libelle">Montant · équilibre</span><div class="m22-nombre" style="padding-top:8px"><b>%s €</b></div></div>'%montant if calc else champ('Montant à saisir','mont%d'%idx,montant))))
    corps=(msg+'<p class="petit13">L’écriture naît au brouillard : elle ne se valide qu’avec sa pièce. Le modèle ne change aucune écriture déjà créée.</p>'
      +'<div class="m22-grille2">'+select('Modèle','mo-mod',['Loyer mensuel','Échéance d’emprunt'],'Loyer mensuel','Les modèles actifs du cabinet.')+champ('Date','mo-date',date,'D’un mois de l’exercice.')+select('Journal','mo-jr',['OD','IN'],'OD')+champ('Libellé','mo-lib','Loyer de décembre','Repris du modèle ; vous pouvez le changer.')+'</div>'
      +'<div class="m22-pile">'+ligne3('613200','Loyers immobiliers','Débit','2 600,00',1)+ligne3('445660','TVA déductible sur autres biens et services','Débit','520,00',2)+ligne3('401000','Fournisseurs','Crédit','3 120,00',3,aux='SCI Les Charpentiers',calc=True)+'</div>'
      +'<div class="m22-total"><b>Débit 3 120,00 € · Crédit 3 120,00 € · équilibrée.</b><span class="petit13" style="align-self:center">Les totaux et la ligne d’équilibre se calculent dans la page, sans appel au serveur.</span></div>')
    return fen('Écriture depuis un modèle','Dossier 0427 · SAS Atelier Morel',corps,pied('Créer le brouillard'),grande=True)
def l10(t,quoi):
    return [nouv(t,quoi,M+' l. 24'),
      ajt('« Depuis un modèle », à côté de « Nouvelle écriture », pour les rôles qui saisissent, assistant compris ; il montre les modèles actifs',M+' l. 24'),
      ajt('le choix du modèle fait saisir la date, le journal, le libellé repris du modèle, les montants « à saisir » et le compte auxiliaire de chaque ligne de tiers ; la ligne d’équilibre et les totaux se calculent dans la page, sans appel au serveur',M+' l. 24'),
      ajt('« Créer le brouillard » crée un brouillard, jamais une écriture validée, qui dit « D’après le modèle « [nom] » du JJ/MM/AAAA » et suit toutes les règles du brouillard ; le geste porte son jeton unique',M+' l. 20 et l. 24'),
      donnees('le modèle « Loyer mensuel », ses montants de 2 600,00 € et 520,00 € et le compte auxiliaire « SCI Les Charpentiers » sont inventés ; la liste d’écritures est celle de R16.5')]
def mk10(nom,etat,tg,quoi,sorte='fenêtre'):
    s=dossier('sarah','Écritures',c10())
    mkd(D16,nom,'W22-10',tg,sorte,quoi,M+' l. 24',s,l10(tg,quoi),'Sarah V., assistante',fenetre=fen10(etat),hautes=True)
mk10('N16.11-fenetre-ecriture-depuis-un-modele','rempli','Écriture depuis un modèle','Fenêtre « Écriture depuis un modèle » : « Loyer mensuel », 2 600,00 € et 520,00 €, 401000 « SCI Les Charpentiers », ligne d’équilibre calculée.')
mk10('N16.11-fenetre-ecriture-depuis-un-modele-vide','vide','Écriture depuis un modèle · aucun modèle actif','« Aucun modèle actif : le propriétaire du cabinet les règle dans Méthodes du cabinet. », sans « Créer le brouillard ».')
mk10('N16.11-fenetre-ecriture-depuis-un-modele-mois-fige','mois-fige','Écriture depuis un modèle · mois figé','La date tombe dans un mois figé : « Le mois de septembre est figé : l’écriture s’enregistrera au 01/11/2027, avec sa date d’origine. »')
# après : la liste avec le nouveau brouillard
def c10_apres():
    c=c10()
    k=c.index('<div class="ecriture13">')
    nouveau=('<div class="ecriture13"><div class="ecriture13__tete"><span style="font-variant-numeric:tabular-nums">03/12</span><span class="code13">OD</span><span><b>Loyer de décembre</b><span class="ecriture13__qui">brouillon n° 119 · D’après le modèle « Loyer mensuel » du 01/12/2027 · Sarah V., Cabinet Exemple</span><span class="ecriture13__qui" style="color:var(--m1-att-texte)">Indiquez la pièce de cette écriture : un document, un fichier ou une pièce interne.</span></span>'
       '<span class="chips14">'+past('attention','Brouillard')+past('attention','Pièce à indiquer')+'</span><span class="ecriture13__montant">3 120,00 €</span></div>'
       '<div class="ecriture13__lignes"><div><span>613200</span><span>Loyers immobiliers</span><span>2 600,00</span><span></span></div><div><span>445660</span><span>TVA déductible sur autres biens et services</span><span>520,00</span><span></span></div><div><span>401000</span><span>Fournisseurs · SCI Les Charpentiers</span><span></span><span>3 120,00</span></div></div></div>')
    c=c[:k]+nouveau+c[k:]
    c=c.replace('<p class="petit13">117 écritures','<p class="petit13">118 écritures',1)
    return alerte('ok','Brouillard créé d’après le modèle « Loyer mensuel ».')+c
s=dossier('sarah','Écritures',c10_apres())
mkd(D16,'N16.11-fenetre-ecriture-depuis-un-modele-apres','W22-10','Écriture depuis un modèle · brouillard créé','après','La liste « Écritures » montre le brouillard « D’après le modèle « Loyer mensuel » du 01/12/2027 · Sarah V., Cabinet Exemple · Pièce à indiquer ».',M+' l. 24',s,[nouv('Écriture depuis un modèle · brouillard créé','la liste des écritures après « Créer le brouillard » : le brouillard « D’après le modèle « Loyer mensuel » du 01/12/2027 · Sarah V., Cabinet Exemple », avec « Pièce à indiquer »',M+' l. 24'),ajt('un brouillard né d’un modèle suit toutes les règles du brouillard : il ne se valide qu’avec sa pièce',M+' l. 24')],'Sarah V., assistante')
print('g4a ok')
