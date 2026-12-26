"""Accorde cahier/5 avec les fiches des tables : § 3.2 (lots → tables) et l'« Entrée » de chaque lot. Se relance sans rien changer de plus que le tableau."""
import re,csv
R='/tmp/claude-0/s/776445562285/scratchpad/'; C5=R+'maquette/maquette-et-cahier/cahier/5-plan-de-construction.md'; PP=R+'plan-parties/donnees/'
t=open(C5,encoding='utf-8').read()
T=list(csv.DictReader(open(PP+'tables-lots.tsv',encoding='utf-8'),delimiter='\t'))
ordre=[x.strip() for x in re.search(r'^(L01 → .*)$',t,re.M)[1].split('→')]
lots={}
for r in T: lots.setdefault(r['lot'],[]).append(r)
titre=dict(re.findall(r'^#### (L\d+) · (.+)$',t,re.M))
def cles(rs):
    d={}
    for r in rs:
        for x in filter(None,r['cles_ajoutees_par'].split(' ; ')):
            l,b=x.split(' : '); d.setdefault(l,[]).append(f"`{r['table']}` → `{b}`")
    return ' ; '.join(f"{l} : {', '.join(d[l])}" for l in ordre if l in d) or '—'
S=["### 3.2 Les tables de chaque lot","",
f"`cahier/2` a une fiche par table : {len(T)} tables, leurs colonnes, clés, unicités, contraintes, index, droits, politiques et déclencheurs, avec l'ordre de création de toute la base et les fonctions de la base (`cahier/2-base-de-donnees/0-index.md`). La base entière se crée sans erreur sur PostgreSQL 18 d'après ces fiches. Chaque table se crée dans un seul lot, par une seule migration, écrite d'après sa fiche. Une fiche prime sur ce qu'un lot de ce plan dit d'une table ; une règle prime sur la fiche.","",
"Une clé vers une table d'un lot suivant, avec sa colonne, s'ajoute à la migration de création par ce lot-là (troisième colonne) ; les données de test se refont, la base repartant de zéro (`php artisan migrate:fresh`).","",
"| Lot | Tables qu'il crée | Clés qu'un lot suivant y ajoute |","| --- | --- | --- |"]
for l in ordre:
    if l in lots: S.append(f"| {l} · {titre[l]} | {', '.join('`'+r['table']+'`' for r in lots[l])} | {cles(lots[l])} |")
S+=["","La table `migrations`, que crée Laravel, est aussi dans `cahier/2`.",""]
a=t.index('### 3.2 '); b=t.index('### 3.3 '); t=t[:a]+'\n'.join(S)+'\n'+t[b:]
def rep(x,y):
    global t
    if x in t: assert t.count(x)==1,(t.count(x),x[:60]); t=t.replace(x,y)
E='- **Entrée** : '; F='les fiches de ses tables (3.2)'
rep("- Une table se cite sous son nom de l'index de `cahier/2`, jamais sous un ancien nom.","- Une table se cite sous le nom de sa fiche de `cahier/2`, jamais sous un autre nom ; les tables d'un lot sont celles de 3.2.")
rep("(une partie de `cahier/2` écrite et validée par l'éditeur, une réponse de l'éditeur)","(les fiches de ses tables, une réponse de l'éditeur)")
rep("`cahier/2`, partie n et règle RG-BD-nn","`cahier/2`, le nom de la table")
rep(E+"`cahier/2`, parties 10 (`types_de_charge_de_la_societe`, `charges`, `lignes_de_charge`, `pieces_de_charge`) et 12 (`actions_traitees_de_la_societe`), validées, au niveau société, établissement facultatif, et lien (S154).",E+F+".")
rep("les colonnes de la fiche et des lignes, que `cahier/2` ne décrit pas.","les fiches des tables qu'il change (3.2).")
rep("les tables `modeles_produits` (donnée de l'établissement, nom unique dans l'établissement sans tenir compte de la casse ni des accents) et le réglage daté de la remise de fidélité, en ajout seul, que `cahier/2` ne décrit pas.","les fiches des tables qu'il change (3.2).")
rep("les tables du modèle répété et de ses lignes, données de l'établissement, que `cahier/2` ne décrit pas.",F+".")
rep("ses tables, que `cahier/2` ne décrit pas : `commandes_fournisseur` et `lignes_commande_fournisseur`, données de l'établissement, le fournisseur visé par (societe_id, fournisseur_id), chaque produit par (etablissement_id, produit_id), chaque ligne d'achat qui la reprend par (etablissement_id, ligne_commande_id) ; la série « BC » de l'établissement et de l'année.",F+" ; la série « BC » de l'établissement et de l'année.")
rep("`cahier/2`, partie 5 (`produits`, `taux_a_emporter`) et partie 6 (`mode_consommation` des lignes de ticket et de facture), complétées d'après TA, partie 7.3, et validées.","les fiches des tables qu'il change (3.2).")
rep("`cahier/2`, partie 6, complétée de `tarifs_taxe_sejour`, `taxes_sejour` et `etats_taxe_sejour` (TA, partie 7.3), et validée.",F+".")
rep("les tables des véhicules et des trajets, que `cahier/2` ne décrit pas ;",F+" ;")
rep(E+"les écritures, le plan de comptes et les exports de la société, que `cahier/2` ne décrit pas encore : leurs tables, ou la décision qu'ils se calculent depuis les documents.",E+"les fiches de `ecritures`, `lignes_ecriture`, `comptes` et `fec_generes` (3.2), que crée L102.")
rep("(`cahier/2`, partie 8) en L42 et L43 ; le registre des objets, le dépôt-vente, la globalisation et son option en L44, dont `cahier/2` ne décrit pas encore les tables.","en L42 et L43 ; le registre des objets, le dépôt-vente, la globalisation et son option en L44.")
rep(E+"les tables du registre des objets, du dépôt-vente, de la globalisation et de son option, que `cahier/2` ne décrit pas encore, écrites et validées.",E+F+".")
rep("les tables que `cahier/2` ne décrit pas encore : écritures saisies, lignes, mois figés, `soldes_comptes_jour`, `lignes_a_lettrer` (table de la société), lettrages en ajout seul.",F+".")
rep("la partie 11 de `cahier/2` (`comptes_bancaires_societe`, `operations_bancaires`) ; `connexions_bancaires` ne se crée pas : la banque entre",F+" ; la banque entre")
rep("`cahier/2`, partie 13 « Production comptable du cabinet (M01 à M17) », validée, avec la partie 14 pour les pièces déposées et les documents remis, et la partie 16 pour le plan comptable général, les formulaires fiscaux et la liasse ;","les fiches des tables de chaque lot (3.2) ;")
rep("`cahier/2`, partie 13 (`lettres_mission`, `missions_dossier`, `vigilances_lcbft`, `temps_passes`, `honoraires_dossier`, `taches_dossier`) ; l'écart 1 de `cahier/2` (factures d'honoraires du cabinet), tranché par TA, partie 5, et `honoraires_a_facturer` (TA, partie 7.3), écrite dans `cahier/2`, partie 13 (étude de la partie 17, C17.9).",F+".")
rep("`cahier/2`, partie 15 « Autres missions du cabinet (M19 à M25) », validée ;","les fiches des tables de chaque lot (3.2) ;")
rep("`parametres_paie`, `conventions_collectives` et les tables de la partie 15 marquées « ne se crée pas » ne se créent pas : la paie se calcule hors de PILIQI","La paie se calcule hors de PILIQI")
rep("les tables du stock avancé, décrites dans `cahier/2` par l'étude de la partie 19 : `fiches_stock`, `lignes_fiche_stock`, `pieces_fiche_stock`, `totaux_ajustements_stock_jour`, `categories_produits`, `unites_produits`, `imports_fichiers`, `lignes_import_fichier`, `imports_fournisseurs` et `lignes_import_fournisseurs`, avec les colonnes qu'elle ajoute à `produits`, `services`, `clients`, `lignes_inventaire_ouverture`, `mouvements_stock`, `periodes_activite` et aux lignes de vente et d'achat ;",F+" et de celles qu'il change (`produits`, `services`, `clients`, `lignes_inventaire_ouverture`, `mouvements_stock`, `periodes_activite`, lignes de vente et d'achat) ;")
t=re.sub(r"les tables décrites dans `cahier/2` par l'étude de la partie 20 : .*?\(C20\.2, C20\.7, C20\.8\)\.",lambda m:F+" et de celles qu'il change (`pieces_fournisseur`, `pieces_de_charge`, `fournisseurs`, `factures_achat`, `avoirs_fournisseur`).",t)
rep("`demandes_personnes`, `exports_personnes`, `violations_signalees`, `sous_traitants_ulterieurs` et les colonnes nouvelles de `clients` et de `societes`, que `cahier/2` décrit (étude de la partie 21, M21.44) ;",F+" ;")
t=re.sub(r"les tables du paiement en ligne, que `cahier/2` décrit \(étude de la partie 23\) pour un compte branché par des clés saisies : le lot les écrit d'après les règles, qui priment \((.*?)\) ; `connexions_integrations` et `connexions_bancaires` ne se créent pas\.",lambda m:"les tables du paiement en ligne, d'après leurs fiches ("+m[1]+").",t)
t=re.sub(r"les tables décrites par l'étude de la partie 25 dans `cahier/2` \([^()]*\), validées ;",lambda m:F+" ;",t)
rep(", que `cahier/2` ne décrit pas encore.",".") if t.count(", que `cahier/2` ne décrit pas encore.")==1 else None
# entrées faites des seules tables
n=0; L=t.split('\n')
for i,l in enumerate(L):
    m=re.match(r"- \*\*Entrée\*\* : (`cahier/2`(?:, | de )?[^;]*?(?:validées?))(.*)$",l)
    if m:
        reste=re.sub(r"^ ?; les? écarts?[^;.]*tranchés? \(3\.2\)",'',m[2]).strip()
        L[i]=E+F+('' if reste in('','.') else (' ' if reste[0] not in ',;.' else (' ' if reste[0]==';' else ''))+reste)
        if not L[i].endswith('.'): L[i]+='.'
        n+=1
t='\n'.join(L)
open(C5,'w',encoding='utf-8').write(t); print(n,'entrées ;',t.count('cahier/2'),'mentions')
