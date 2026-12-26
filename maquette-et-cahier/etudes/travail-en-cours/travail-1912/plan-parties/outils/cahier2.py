"""Écrit cahier/2 (la base de données) d'après les fiches : python3 -I outils/cahier2.py <dossier de sortie>"""
import csv,glob,os,re,shutil,sys
PP='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'; S=sys.argv[1].rstrip('/')+'/'; os.makedirs(S,exist_ok=True)
lire=lambda p:open(p,encoding='utf-8').read()
canon={r['table']:r for r in csv.DictReader(open(PP+'donnees/tables-canon.tsv',encoding='utf-8'),delimiter='\t')}
O=list(csv.DictReader(open(PP+'donnees/tables-ordre.tsv',encoding='utf-8'),delimiter='\t')); lot={r['table']:r['lot'] for r in csv.DictReader(open(PP+'donnees/tables-lots.tsv',encoding='utf-8'),delimiter='\t')}
rang={r['table']:r['rang'] for r in O}
G=[('socle','Société, établissements et vérification'),('acces-et-communs','Comptes, connexion et tables communes'),('catalogue','Clients, produits, services, fournisseurs'),('achats-et-occasion','Achats, stock et livre de police'),('ventes','Devis, avoirs et totaux des ventes'),('factures','Factures'),('encaissements','Paiements et paiement en ligne'),('caisse-securisee','Caisse et registre sécurisé'),('activites','Hébergement, chantiers et location'),('charges','Charges'),('exercice-et-tva','Exercices, TVA et impôts'),('comptabilite-societe','Comptabilité et banque de la société'),('societe-personnes','Paie, associés et données personnelles'),('lien-du-cabinet','Cabinet, dossiers et liens'),('echanges','Échanges entre le comptable et la société'),('production-saisie','Méthodes et saisie du cabinet'),('production-revision','Révision du cabinet'),('missions','Missions et honoraires du cabinet'),('abonnements','Abonnements et factures de PILIQI'),('editeur',"Espace de l'éditeur"),('technique','Tables techniques')]
titres=dict(G); reste={r['groupe'] for r in canon.values()}-set(titres); assert not reste,reste
I=["# Base de données de PILIQI","",f"Une fiche par table : {len(canon)} tables. Une fiche dit le niveau de la table, sa partie dans le plan, son rôle, les règles qu'elle suit, ses droits, ses colonnes, ses unicités, ses contrôles, ses index, ce qui s'y fige et ses déclencheurs. Une règle de `.claude/rules/` prime toujours sur une fiche (`commun/tables-de-la-base`).","",
"- `0-lire-une-fiche.md` : la forme d'une fiche, et ce que le programme ajoute de lui-même à chaque table.",
"- `0-ordre-de-creation.tsv` : l'ordre de création des tables, le lot de chacune (`cahier/5`, 3.2) et les clés qui se posent après.",
"- `0-fonctions-de-la-base.md` et `0-declencheurs.tsv` : les fonctions de la base et ce que refuse chaque déclencheur, à écrire et à essayer dans le lot de leur table.",
"- `outils/tables_sql.py` : contrôle les fiches, écrit `base.sql` et l'essaie sur PostgreSQL 18 ; `outils/tables_ordre.py` : écrit l'ordre de création.","",
"Colonne « Rang » : place dans l'ordre de création. Colonne « Lot » : lot du plan de construction qui crée la table.",""]
for g,ti in G:
    ts=sorted(t for t,r in canon.items() if r['groupe']==g); I+=[f"## {ti}","","| Table | Niveau | Partie | Lot | Rang | Rôle |","| --- | --- | --- | --- | --- | --- |"]
    for t in ts:
        f=lire(f'{PP}tables/{t}.md'); role=re.search(r'^- Rôle : (.+)$',f,re.M)[1]; niv=re.search(r'^- Niveau : (.+)$',f,re.M)[1]; part=re.search(r'^- Partie : (.+)$',f,re.M)[1]
        I.append(f"| [`{t}`]({t}.md) | {niv} | `{part}` | {lot.get(t,'Laravel')} | {rang.get(t,'—')} | {role} |"); open(S+t+'.md','w',encoding='utf-8').write(re.sub(r'^### ','# ',f,count=1))
    I.append('')
open(S+'0-index.md','w',encoding='utf-8').write('\n'.join(I))
c=lire(PP+'CONSIGNES-TABLES.md'); c=c[c.index('## Forme d'):]; n=re.search(r'\n## (?!Forme)',c); c=c[:n.start()] if n else c
open(S+'0-lire-une-fiche.md','w',encoding='utf-8').write('# Lire une fiche\n\n'+c.split('\n',1)[1].lstrip().replace('### factures_exemple','# factures_exemple')+'\n')
shutil.copyfile(PP+'donnees/fonctions-de-la-base.md',S+'0-fonctions-de-la-base.md'); shutil.copyfile(PP+'donnees/declencheurs-a-ecrire.tsv',S+'0-declencheurs.tsv')
with open(S+'0-ordre-de-creation.tsv','w',encoding='utf-8') as f:
    f.write('rang\ttable\tlot\tvise\tcles_posees_apres\n')
    for r in O: f.write('\t'.join([r['rang'],r['table'],lot[r['table']],r['vise'] or '',r['cles_posees_apres'] or ''])+'\n')
os.makedirs(S+'outils',exist_ok=True)
for x in ('tables_sql.py','tables_ordre.py'): shutil.copyfile(PP+'outils/'+x,S+'outils/'+x)
print(len(canon),'fiches écrites dans',S)
