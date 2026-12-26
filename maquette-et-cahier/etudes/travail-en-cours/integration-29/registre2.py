"""Les quinze écrans acceptés dans le relevé des dossiers. Se rejoue sans doubler ; un numéro ne se reprend jamais."""
import csv,os
R='/tmp/claude-0/s/776445562285/scratchpad/'; F=R+'plan-parties/donnees/dossiers-ecrans.tsv'; M=R+'maquette/maquette-et-cahier/en-cours/'
D=list(csv.DictReader(open(F,encoding='utf-8'),delimiter='\t')); C=list(D[0]); a='images-module-1d/images-module-'
mx={'societe':1101,'comptable':617}
for r in D:
    if r['dossier'] in mx: mx[r['dossier']]=max(mx[r['dossier']],int(r['numero']))
S='societe/'
N=[('societe',S+'pieces','N11.22','Pièces · joindre à une écriture','La pièce va avec une écriture déjà saisie, choisie dans la liste.','11-N11.22-fenetre-joindre-a-une-ecriture'),
('societe',S+'pieces','N11.22','Pièces · joindre à une opération de banque','Les opérations du même montant viennent en premier.','11-N11.22-fenetre-joindre-a-une-operation'),
('societe',S+'pieces','N11.22','Pièces · classer sans écriture','La pièce ne sert pas à la comptabilité : le motif s’écrit.','11-N11.22-fenetre-classer-sans-ecriture'),
('societe',S+'ecritures','N11.23','Écritures · nouveau modèle','Une écriture qui revient se prépare une seule fois.','11-N11.23-fenetre-nouveau-modele'),
('societe',S+'banque','N11.24','Banque · nouvelle règle d’affectation','Le texte de l’opération, et le compte à proposer.','11-N11.24-fenetre-nouvelle-regle'),
('societe',S+'cloture-de-l-exercice','N11.9','Travaux d’inventaire · valider l’impôt sur les sociétés','Le montant de la dernière estimation, à corriger si besoin, puis à valider.','11-N11.9-fenetre-valider-l-impot'),
('societe',S+'cloture-de-l-exercice','N11.21','Déclaration 2035 · noter le dépôt','La date du dépôt fait hors de PILIQI, et son accusé.','11-N11.21-fenetre-noter-le-depot'),
('societe',S+'cloture-de-l-exercice','N11.10','Clôture · attend le comptable','Le cabinet lié présente les comptes : la clôture attend qu’il ait terminé.','11-N11.10-cloture-attend-le-comptable'),
('societe',S+'tableau-de-bord','N24.14','À faire · le comptable demande un compte','Le propriétaire ajoute un compte pour un membre de son comptable, ou refuse.','24-N24.14-a-faire-demande-d-un-compte'),
('societe',S+'fonctions-et-options','N24.10','Changer vos fonctions · membres de votre comptable','La société choisit le nombre de comptes ouverts à l’équipe de son comptable.','24-N24.10-changer-vos-fonctions-membres-du-comptable'),
('comptable','cabinet/honoraires-a-facturer','N17.5','Honoraires · dernière facture à faire','Après la fin du lien, une seule dernière facture reste à faire pour le dossier.','17-N17.5-derniere-facture-liste'),
('comptable','cabinet/honoraires-a-facturer','N17.5','Dernière facture','Les lignes à facturer se cochent ; les provisions déjà payées se déduisent.','17-N17.5-fenetre-derniere-facture'),
('comptable','cabinet/membres-et-equipes','R13.4','Membres · comptable déclaré','Les membres créés dans la limite des comptes ouverts par son client.','13-R13.4-membres-du-comptable-declare'),
('comptable','cabinet/membres-et-equipes','R13.4','Membres · demande d’un compte envoyée','Une seule demande attend à la fois, sans aucun prix.','13-R13.4-demande-d-un-compte-envoyee'),
('comptable','cabinet/membres-et-equipes','R13.4','Nouveau membre · comptable déclaré','Le comptable crée son membre et choisit son rôle.','13-R13.4-nouveau-membre-du-comptable-declare')]
ici={r['chemin'] for r in D}
for d,s,c,t,p,ch in N:
    ch=a+ch+'.html'; assert os.path.exists(M+ch),ch
    if ch in ici: continue
    mx[d]+=1; D.append(dict(dossier=d,numero=str(mx[d]),section=s,code=c,titre=t,phrase=p,largeur='1280',chemin=ch)); print(d,mx[d],t)
O=['comptable','societe','etablissement','editeur','site-public','connexion']; D.sort(key=lambda r:O.index(r['dossier']))
w=csv.DictWriter(open(F,'w',encoding='utf-8',newline=''),C,delimiter='\t',lineterminator='\n'); w.writeheader(); w.writerows(D); print(len(D))
