"""Écrit les quinze écrans acceptés dans les tableaux de leur partie. Se rejoue sans doubler."""
import re
R='/home/user/piliqiediteur/.claude/rules/'; a='images-module-1d/images-module-'
def lire(p): return open(R+p+'.md',encoding='utf-8').read()
def ecran(s,code,pages,plus=''):
    L=s.split('\n'); k=[i for i,l in enumerate(L) if l.startswith('| '+code+' | `')]; assert len(k)==1,(code,k)
    c=L[k[0]].split(' | '); 
    for p in pages:
        if '`'+a+p+'`' not in c[1]: c[1]+=', `'+a+p+'`'
    if plus and plus not in L[k[0]]: c[-1]=c[-1].replace(' |','',1).rstrip()+' ; '+plus+' |'
    L[k[0]]=' | '.join(c); return '\n'.join(L)
def apres(s,debut,ligne):
    if ligne in s: return s
    L=s.split('\n'); k=[i for i,l in enumerate(L) if l.startswith(debut)]; assert len(k)>=1,debut
    L.insert(k[-1]+1,ligne); return '\n'.join(L)
def rempl(s,x,y):
    if y in s: return s
    assert s.count(x)==1,(s.count(x),x); return s.replace(x,y)
def ecrit(p,s):
    v=lire(p); open(R+p+'.md','w',encoding='utf-8').write(s); print(p,'changé' if s!=v else 'pareil',len(s))
p='societe/cloture-de-l-exercice'; s=lire(p)
s=ecran(s,'N11.10',['11-N11.10-cloture-attend-le-comptable']); s=ecran(s,'N11.21',['11-N11.21-fenetre-noter-le-depot'],'Noter le dépôt'); s=ecran(s,'N11.9',['11-N11.9-fenetre-valider-l-impot'])
s=rempl(s,'| CCB30, CCB31, CCB33, CPT30 |','| CCB30, CCB31, CCB33, CCB66, CPT30 |')
s=apres(s,'- « Sans objet » (N11.9)','- « Noter le dépôt » (N11.21) : N11.21 · Noter le dépôt'); ecrit(p,s)
p='societe/pieces'; s=lire(p)
s=ecran(s,'N11.22',['11-N11.22-fenetre-'+x for x in ('joindre-a-une-ecriture','joindre-a-une-operation','classer-sans-ecriture')],'Joindre à une écriture ; Joindre à une opération bancaire ; Classer sans écriture')
s=apres(s,'- « Toutes 10 » (N11.22)','- « Joindre à une écriture » (N11.22) : N11.22 · Joindre à une écriture'); s=apres(s,'- « Joindre à une écriture » (N11.22)','- « Joindre à une opération de banque » (N11.22) : N11.22 · Joindre à une opération bancaire'); s=apres(s,'- « Joindre à une opération de banque » (N11.22)','- « Classer sans écriture » (N11.22) : N11.22 · Classer sans écriture')
s=s.replace('- `societe/banque` : « Joindre à une opération de banque »\n','').replace('« Saisir l’écriture », « Joindre à une écriture »','« Saisir l’écriture »'); ecrit(p,s)
p='societe/ecritures'; s=lire(p); s=ecran(s,'N11.23',['11-N11.23-fenetre-nouveau-modele'],'Nouveau modèle d’écriture'); s=apres(s,'- Nouveau modèle','- Ajouter une ligne'); s=apres(s,'- Ajouter une ligne','- Retirer (ligne)')
s=apres(s,'- « Synthèse » (F16.16)','- « Nouveau modèle » (N11.23) : N11.23 · Nouveau modèle d’écriture'); ecrit(p,s)
p='societe/banque'; s=lire(p); s=ecran(s,'N11.24',['11-N11.24-fenetre-nouvelle-regle'],'Nouvelle règle d’affectation'); s=apres(s,'- « Banque » (N11.1)','- « Nouvelle règle » (N11.24) : N11.24 · Nouvelle règle d’affectation'); ecrit(p,s)
p='cabinet/honoraires-a-facturer'; s=lire(p); s=ecran(s,'N17.5',['17-N17.5-derniere-facture-liste','17-N17.5-fenetre-derniere-facture'],'Dernière facture')
m=re.search(r'^\| Émettre la facture \| N17\.5 \| .*? \| (`.*?`) \| PRO28, PRO29 \|$',s,re.M); assert m
s=apres(s,'| Émettre la facture | N17.5','| Émettre la dernière facture | N17.5 | Émet la seule facture permise après la fin du lien, les provisions non imputées déduites, et passe « Close » les lignes laissées. | '+m[1]+' | PRO42, CBS15, CBS18 |')
s=apres(s,'- Ajouter des honoraires','- Faire la dernière facture'); s=apres(s,'- « Préciser et émettre » (N17.5)','- « Faire la dernière facture » (N17.5) : N17.5 · Dernière facture'); ecrit(p,s)
p='cabinet/membres-et-equipes'; s=lire(p); s=ecran(s,'R13.4',['13-R13.4-membres-du-comptable-declare','13-R13.4-demande-d-un-compte-envoyee','13-R13.4-nouveau-membre-du-comptable-declare'],'Membres du comptable déclaré')
s=rempl(s,'qui choisit son mot de passe en présence du propriétaire. | `users` | EQC16 |','qui choisit son mot de passe en présence du propriétaire, ou du comptable déclaré, dans la limite des comptes ouverts par son client, avec son rôle. | `users` | EQC16, EQC80, EQC82 |')
s=apres(s,'| Créer le membre |','| Demander un compte | R13.4 | Note la demande du comptable déclaré, une seule en attente à la fois, que le propriétaire de la société lit dans son « À faire ». | `liens_cabinet` | EQC82 |')
s=re.sub(r'## Points ouverts\n\n- cabinet/membres-et-equipes : `EQC82`[^\n]*\n\n','',s); ecrit(p,s)
p='societe/tableau-de-bord'; s=lire(p); s=ecran(s,'N24.14',['24-N24.14-a-faire-demande-d-un-compte'],'TROC MULTIMÉDIA')
s=apres(s,'| Refuser l’invitation | N24.14 |','| Refuser (demande d’un compte) | N24.14 | Refuse la demande du comptable déclaré : la carte s’en va, et il peut demander de nouveau. | `liens_cabinet` | EQC82 |')
s=apres(s,'- Ajouter votre équipe','- Ajouter un compte (membre du comptable)'); s=rempl(s,'- `societe/fonctions-et-options` : « Changer vos fonctions et vos options »','- `societe/fonctions-et-options` : « Changer vos fonctions et vos options », « Ajouter un compte »'); ecrit(p,s)
p='societe/fonctions-et-options'; s=lire(p); s=ecran(s,'N24.10',['24-N24.10-changer-vos-fonctions-membres-du-comptable'])
s=rempl(s,'ajoute les fonctions tout de suite et note pour plus tard les baisses et le nombre de factures. | `fonctions_societe`, `reglages_abonnement`,','ajoute les fonctions et les comptes ouverts aux membres du comptable déclaré tout de suite, et note pour plus tard les baisses et le nombre de factures. | `fonctions_societe`, `reglages_abonnement`, `liens_cabinet`,'); s=rempl(s,'| AFO33, AFO42, AFO43, ISC63, CAC88, CEQ101 |','| AFO33, AFO42, AFO43, EQC82, ISC63, CAC88, CEQ101 |'); ecrit(p,s)
