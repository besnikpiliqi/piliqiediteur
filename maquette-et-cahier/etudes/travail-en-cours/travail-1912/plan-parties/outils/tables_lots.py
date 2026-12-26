"""Lot qui crée chaque table : donnees/tables-lots.tsv (table, lot). Part de '+PP+'donnees/lots-tables-base.tsv et des choix ci-dessous, puis contrôle l'ordre des clés."""
import csv,re,sys
PP='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'
C5='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/5-plan-de-construction.md'
M='''
L05 : 
L07 : appareils_de_confiance cles_securite_editeur
L08 : actions_traitees_societe
L09 : codes_du_site
L21 : totaux_produits_jour totaux_clients_jour
L22 : totaux_encaissements_jour totaux_a_encaisser reglages_dates
L23 : totaux_avoirs_ouverts etats_preuve_facture
L24 : lignes_cloture
L16 : 
L10 : verifications_documents
L13 : engagements_clients
L17 : totaux_stock_jour totaux_achats_jour totaux_a_payer totaux_pieces_jour
L19 : prix_de_vente
L28 : 
L31 : hebergements sejours lignes_sejour periodes_taxe_sejour taxe_de_sejour_du_site tarifs_taxe_sejour
L32 : chantiers modeles_de_mentions attestations_assurance attestations_assurance_etablissements
L33 : contrats_location
L34 : types_de_charge_piliqi tva_collectee_des_cadeaux
L100 : baremes_kilometriques vehicules_personnels trajets
L35 : declarations_fiscales valeurs_declaration comptes_paiement_impots repartitions_encaissements calendrier_fiscal
L36 : echeances
L42 : livres_police rachats consultations_livre declarations_prealables mentions_rachat objets_rachetes pieces_rachat presentations_livre
L44 : contrats_depot totaux_depots_jour releves_marge_globale
L45 : inscriptions_oss paiements_oss totaux_ventes_union_mois
L47 : qualites_membres_cabinet
L48 : relations_dossier vigilances_lcbft beneficiaires_effectifs lettres_mission missions_dossier foyers_fiscaux membres_foyer
L93 : commandes_fournisseur lignes_commande
L98 : modeles_repetes lignes_modele_repete preparations_modele_repete
L91 : reprises_totaux reprises_totaux_societe
L102 : exercices comptes tiers journaux ecritures lignes_ecriture periodes_comptables designations_comptes documentation_comptable imports_ecritures pieces_internes fec_generes lettrages lignes_a_lettrer lignes_lettrage soldes_comptes_jour modeles_ecriture
L103 : releves_bancaires rapprochements_bancaires regles_affectation
L104 : immobilisations annuites_amortissement travaux_inventaire comptes_annuels bilans_ouverture estimations_is controles_societe
L105 : totaux_micro_jour
L55 : reglages_cabinet
L56 : pieces_dossier
L60 : transmissions_edi echeances_foyer
L63 : cycles_revision feuilles_travail points_en_suspens controles_revision revisions_cycle visas_revision
L67 : attestations plaquettes
L69 : modeles_lettre_mission etablissements_facturation_dossier paiements_sous_mandat honoraires_dossier honoraires_a_facturer temps_passes totaux_temps_jour
L71 : dsn_societe lignes_paie_mois pieces_paie totaux_paie_mois variables_paie
L72 : operations_juridiques formalites associes decisions_associes distributions lignes_distribution reglages_missions_societe
L73 : travaux_conseil
L78 : unites_produits categories_produits
L82 : connexions_stripe_en_cours comptes_paiement_en_ligne
L83 : totaux_factures_jour
L84 : adresses_ip_editeur alertes_editeur cles_securite_editeur
L107 : maintenances
L21b : tickets_bordereau_detaxe
'''
choix={}
for l in M.strip().split('\n'):
    lot,ts=l.split(' : ') if ' : ' in l else (l.strip(' :'),'')
    for x in ts.split(): choix[x]=lot.rstrip('b')
base={r[0]:r[3] for r in csv.reader(open(PP+'donnees/lots-tables-base.tsv',encoding='utf-8'),delimiter='\t')}
t=open(C5,encoding='utf-8').read(); ordre=[x.strip() for x in re.search(r'^(L01 → .*)$',t,re.M)[1].split('→')]; rang={l:i for i,l in enumerate(ordre)}
lot={n:choix.get(n) or v for n,v in base.items()}
sans=[n for n,v in lot.items() if not v]; faux=[n for n in choix if n not in base]
print('sans lot',sans,'inconnues',faux)
if sans or faux: sys.exit(1)
O=list(csv.DictReader(open(PP+'donnees/tables-ordre.tsv',encoding='utf-8'),delimiter='\t'))
av=[]
for r in O:
    for v in re.split(r'[ ,;]+',r['vise'] or ''):
        if v in lot and rang[lot[v]]>rang[lot[r['table']]]: av.append((r['table'],lot[r['table']],v,lot[v]))
with open(PP+'donnees/tables-lots.tsv','w',encoding='utf-8') as f:
    f.write('table\tlot\tcles_ajoutees_par\n')
    for r in O: f.write('\t'.join([r['table'],lot[r['table']],' ; '.join(f'{c} : {b}' for a,_,b,c in av if a==r['table'])])+'\n')
print(len(O),'tables ;',len(av),'clés vers une table d\'un lot suivant')
for a in av: print(*a)
