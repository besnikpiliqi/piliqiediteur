import csv,collections
B='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/tri-des-tables/'
r=list(csv.reader(open(B+'tri-C.tsv'),delimiter='\t'))[1:]
c=collections.Counter(x[1] for x in r)
av=sum(1 for x in r if x[1]!='ajouter'); ap=c['garder']+c['ajouter']; part=c['retirer']+c['fondre']+c['colonne']
W31set={'comptes_bancaires_dossier','operations_bancaires_dossier','soldes_comptes_dossier_jour','propositions_ecriture','parametres_fiscaux_dossier','fils_declaration','messages_declaration','demandes_declaration','questions_dossier_declaration'}
L=["# Tri des tables du groupe C (cabinet et éditeur)\n",
f"- Avant : **{av} tables** (groupe C de l'inventaire ; 9 d'entre elles sont déjà retirées ou fondues par W31).",
f"- Après : **{ap} tables** = {c['garder']} gardées + {c['ajouter']} à ajouter.",
f"- Partent : {part} ({c['retirer']} retirées, {c['fondre']} fondues, {c['colonne']} devenues des colonnes) : 9 par W31, {part-9} par ce tri.",
f"- Par rapport au compte de W31 (280, qui ne compte plus les 9), ce tri enlève {part-9} tables du groupe C et en ajoute {c['ajouter']}.",
"- Trois d'entre elles (`pieces_jointes_cabinet`, `clotures_exercice_dossier`, `invitations_cabinet_etablissements`) vont plus loin que W31, qui les gardait comme tables ; chacune reste au niveau que W31 lui donne et peut se reprendre seule.\n"]
def grp(titre,pred):
    L.append(f"## {titre}\n")
    for x in r:
        if pred(x):
            cib=f" → `{x[2]}`" if x[2] else ""
            L.append(f"- `{x[0]}` ({x[1]}{cib}) : {x[3]}")
    L.append("")
grp("Retirées ou fondues par W31 (reprises telles quelles)",lambda x:x[0] in W31set)
grp("Fondues par ce tri",lambda x:x[1]=='fondre' and x[0] not in W31set)
grp("Devenues des colonnes",lambda x:x[1]=='colonne')
grp("À ajouter : une règle ne tient pas sans elles",lambda x:x[1]=='ajouter')
L.append("## Gardées après examen\n")
for t in ['questions_pieces','foyers_fiscaux','plaquettes','cabinets','series_factures_editeur','lignes_lettrage','tetes_journal_editeur','tarifs_fonctions']:
    x=[y for y in r if y[0]==t][0]; L.append(f"- `{t}` : {x[3]}")
L.append("- Les 20 tables que W31 fait passer à la société et les 6 du lien sont gardées (hors les deux ci-dessus), avec leur nouveau nom et leurs clés dans la colonne « effet ». tables-de-la-base-suite.md:27 nomme « clôtures » et « pièces jointes » parmi les données de la société et du lien : elles y restent, dans `exercices` et `pieces_deposees`, et cette ligne reste vraie.\n")
L.append("## Proposition de règle (l'éditeur décide)\n")
L.append("- Fondre `tarifs_fonctions` dans `tarifs_abonnement` : une table des prix datés du site, une colonne « objet » (forfait, option, fonction, commission). Gain : une table. Lignes à changer : tables-de-la-base.md:226, abonnements-formules.md:55 et 56, place-des-documents.md:20, commission-paiement-en-ligne.md:22.\n")
L.append("## Questions\n")
Q=["Les « désignations de comptes » laissées ouvertes par W31 : colonne de `comptes`, table de la société, ou rien ? Aucune ligne ici tant que ce n'est pas tranché.",
"Le seuil de signification d'un exercice (daté, en ajout seul, avec sa base et son calcul, methodes-du-cabinet.md:39) : une ligne de `reglages_cabinet` qui vise le dossier et la date de clôture (option recommandée, sans table de plus), ou sa propre table ?",
"L'historique d'un dossier, lu par toute son équipe alors que le journal d'audit du cabinet reste au propriétaire (equipe-du-cabinet.md:52) : des lignes du journal d'audit du cabinet qui visent le dossier, que l'équipe lit (option recommandée, sans table de plus), ou une table à part ? Aucune table ne le tient aujourd'hui.",
"`cabinets` en colonnes de `societes` (une table de moins) : à faire seulement si aucune société cliente ne lit la ligne de son cabinet dans `societes` ; à vérifier au lot qui écrit les politiques de lecture."]
for q in Q: L.append(f"- {q}")
L.append("")
open(B+'tri-C.md','w').write('\n'.join(L))
json_q=Q
import json; json.dump(dict(avant=av,apres=ap,**c,questions=Q),open(B+'tri-C-compte.json','w'),ensure_ascii=False,indent=1)
print(av,ap,dict(c))
