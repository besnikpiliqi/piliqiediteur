"""Page des quinze écrans à accepter : integration-29/page/index.html et i/NN.webp. Relançable."""
import html,os
from PIL import Image
R='/tmp/claude-0/s/776445562285/scratchpad/'; S=R+'integration-29/page/'; os.makedirs(S+'i',exist_ok=True)
a='images-module-11-'; c13='images-module-13-R13.4-'; b='images-module-17-N17.5-'
G=[('pieces','Pièces',[
 (a+'N11.22-fenetre-joindre-a-une-ecriture','Joindre à une écriture','La facture de la climatisation, 360,00 €, va avec une écriture déjà saisie. Vous choisissez laquelle.',830),
 (a+'N11.22-fenetre-joindre-a-une-operation','Joindre à une opération de banque','Le prélèvement de 360,00 € est déjà dans la banque. PILIQI montre d’abord les opérations du même montant.',830),
 (a+'N11.22-fenetre-classer-sans-ecriture','Classer sans écriture','La pièce ne sert à rien en comptabilité, par exemple une facture reçue deux fois. Vous écrivez pourquoi.',620)]),
 ('gagner','Modèles et règles de banque',[
 (a+'N11.23-fenetre-nouveau-modele','Nouveau modèle','Une écriture qui revient chaque mois, comme le loyer, se prépare une seule fois. Ensuite, un clic la remplit.',880),
 (a+'N11.24-fenetre-nouvelle-regle','Nouvelle règle de banque','« Quand le texte de l’opération contient URSSAF, propose le compte 431. » Vous validez toujours vous-même.',895)]),
 ('annee','Fin de l’année',[
 (a+'N11.9-fenetre-valider-l-impot','Valider l’impôt sur les sociétés','Le montant vient de l’estimation faite par PILIQI. Il peut se corriger avant de valider.',800),
 (a+'N11.21-fenetre-noter-le-depot','Noter le dépôt de la 2035','La déclaration est déposée sur impots.gouv.fr. On note la date et on garde l’accusé.',760),
 (a+'N11.10-cloture-attend-le-comptable','La clôture attend le comptable','La société a un cabinet lié qui présente ses comptes. Le bouton « Clôturer l’exercice » attend qu’il ait fini.',900)]),
 ('derniere','Dernière facture d’un cabinet',[
 (b+'derniere-facture-liste','La liste, chez le comptable','Le lien avec Café Rivoli est fini. En bas des honoraires, une seule dernière facture reste à faire.',0),
 (b+'fenetre-derniere-facture','La dernière facture','Le cabinet coche ce qu’il facture : 684,00 €. Les 240,00 € déjà payés d’avance sont enlevés : il reste 444,00 €.',860)]),
 ('membres','Les membres de votre comptable',[
 (c13+'membres-du-comptable-declare','Les membres, chez le comptable','Jean P. travaille avec deux personnes. Son client a ouvert 2 comptes : ils sont tous pris. Il en demande un autre.',560),
 (c13+'demande-d-un-compte-envoyee','La demande est envoyée','Une seule demande attend à la fois. Le comptable ne voit aucun prix.',560),
 ('images-module-24-N24.14-a-faire-demande-d-un-compte','La demande, chez la société','Le propriétaire la lit dans « À faire ». Il ajoute un compte, ou il refuse.',470),
 ('images-module-24-N24.10-changer-vos-fonctions-membres-du-comptable','La société choisit le nombre','Le propriétaire passe de 2 à 3. Le prix ne change que le jour où le troisième membre est créé : 5,00 € HT de plus par mois.',0),
 (c13+'nouveau-membre-du-comptable-declare','Nouveau membre','Le comptable crée lui-même son membre et choisit son rôle.',0)])]
n=0; sec=[]; nav=[]
for g,nom,L in G:
    c=[]
    for f,t,p,h in L:
        n+=1; im=Image.open(f'/dev/shm/p29/{f}.png').convert('RGB')
        if h: im=im.crop((0,0,im.width,min(im.height,h*2)))
        im=im.resize((1800,round(im.height*1800/im.width)),Image.LANCZOS); im.save(f'{S}i/{n:02d}.webp',quality=80,method=5); e=html.escape
        c.append(f'<figure id="e{n}"><figcaption><b>{n}</b><div><h3>{e(t)}</h3><p>{e(p)}</p></div></figcaption><button type="button" aria-label="Voir en grand : {e(t)}"><img src="i/{n:02d}.webp" width="{im.width}" height="{im.height}" loading="lazy" alt="{e(t)}"></button></figure>')
    sec.append(f'<section id="{g}"><h2>{html.escape(nom)}</h2>{"".join(c)}</section>'); nav.append(f'<a href="#{g}">{html.escape(nom)} <span>{len(L)}</span></a>')
m=open(R+'ecrans-manquants/page/modele.html',encoding='utf-8').read()
m=m.replace('<title>Écrans à accepter</title>','<title>Quinze écrans à accepter</title>').replace('@@N@@ écrans à accepter','Quinze écrans à accepter').replace('Page de revue des écrans du logiciel PILIQI. Chaque écran a un numéro, une phrase simple et son image, rangés par espace : établissement, société, comptable, éditeur.','Quinze écrans de PILIQI, chacun avec son numéro, une phrase simple et son image : pièces, modèles, règles de banque, fin de l’année, dernière facture d’un cabinet, membres du comptable.').replace('Chaque écran a un numéro.','Ce sont les écrans qui s’ouvrent derrière des boutons déjà acceptés.').replace('aria-label="Espaces"','aria-label="Sujets"').replace('@@NAV@@',''.join(nav)).replace('@@CORPS@@',''.join(sec))
assert '@@' not in m and 'Quinze écrans à accepter</h1>' in m
m=m.replace('Dites « c’est bon » pour tous, ou le numéro de celui qui ne va pas','Dites « c’est bon » pour tous, ou le numéro de celui qui ne va pas'); assert 'celui qui ne va pas' in m
m=m.replace('« ','«\u00a0').replace(' »','\u00a0»').replace(' €','\u00a0€').replace(' : ','\u00a0: ')
open(S+'index.html','w',encoding='utf-8').write(m); print(n,sum(os.path.getsize(S+'i/'+f) for f in os.listdir(S+'i'))//1024,'Ko')
