import re,os,sys
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/plan/'; F={}; MANQUE=[]; FAIT=[0]
def lire(p):
    if p not in F: F[p]=open(P+p+'.md',encoding='utf-8').read().split('\n')
    return F[p]
def idx(p,b):
    L=lire(p); o=[]
    for i,l in enumerate(L):
        if l.startswith('| '):
            c=re.split(r'(?<!\\)\|',l)
            if len(c)==7 and (c[1].strip()==b or c[1].strip().startswith(b+' (')): o.append((i,c))
    ex=[x for x in o if x[1][1].strip()==b]
    return ex or o
JET='enregistrements_fiscaux tetes_registre_fiscal traces_evenements'
FIN='exercices demandes_documents questions_dossier questions_pieces fils_messages telechargements_documents'
def a(parts,boutons,add='',rem='',mets=None,txt=None,fin=None,regle='',ecrans=None,souple=False):
    parts=[parts] if isinstance(parts,str) else parts; boutons=[boutons] if isinstance(boutons,str) else boutons
    for b in boutons:
        vu=False
        for p in parts:
            for i,c in idx(p,b):
                vu=True; t=re.findall(r'`([a-z][a-z0-9_]+)`',c[4]) if c[4].strip()!='—' else []
                if mets is not None: t=mets.split()
                t=[x for x in t if x not in rem.split()]+[x for x in add.split() if x not in t]
                c[4]=' '+', '.join(f'`{x}`' for x in t)+' '
                if txt: c[3]=' '+txt+' '
                if fin and fin.split(',')[0][:18] not in c[3] and not ('double authentification' in fin and 'double authentification' in c[3]):
                    s=c[3].strip(); c[3]=' '+(s[:-1] if s.endswith('.') else s)+', '+fin+'. '
                if ecrans: c[2]=' '+ecrans+' '
                for r in regle.split():
                    if r not in c[5]: c[5]=' '+(c[5].strip()+', '+r).lstrip(', ')+' '
                F[p][i]='|'.join(c); FAIT[0]+=1
        if not vu and not souple: MANQUE.append((parts,b))
def ligne(p,b,e,q,t,g):
    if any(c[1].strip()==b for _,c in idx(p,b)): MANQUE.append((p,'DÉJÀ LÀ : '+b)); return
    L=lire(p); h=next(i for i,l in enumerate(L) if l.startswith('| Bouton | Écrans |')); k=h+2
    while L[k].startswith('| '): k+=1
    L.insert(k,f'| {b} | {e} | {q} | '+', '.join(f'`{x}`' for x in t.split())+f' | {g} |'); FAIT[0]+=1
def ote(p,b):
    o=[i for i,c in idx(p,b) if c[1].strip()==b]
    if not o: MANQUE.append((p,'ôter '+b)); return
    for i in reversed(o): del F[p][i]
def puce(p,titre,x):
    L=lire(p); m=[i for i,l in enumerate(L) if l.strip()==titre]
    if not m: MANQUE.append((p,titre)); return
    if '- '+x in L: return
    L.insert(m[0]+2,'- '+x)
E='etablissement/'; S='societe/'; C='cabinet/'
# ---- établissement
enc={E+'chantiers':['Encaisser la retenue'],E+'contrats-de-location':['Garder'],E+'factures':['Encaisser','Contre-passer','Encaisser la retenue'],E+'paiement-en-ligne':['Encaisser','Contre-passer'],E+'paiements':['Créer','Contre-passer'],E+'retenues-a-encaisser':['Encaisser','Enregistrer l’encaissement']}
for p,b in enc.items():
    a(p,b,'factures totaux_ventes_taux_jour')
    if p!=E+'contrats-de-location': a(p,b,'chantiers')
a(E+'avoirs','Émettre l’avoir','factures totaux_encaissements_jour liens_paiement periodes_taxe_sejour avoirs_fournisseur lignes_avoir_fournisseur taux_factures_achat contrats_depot totaux_achats_jour')
a(E+'avoirs','Noter le remboursement','avoirs totaux_ventes_taux_jour repartitions_encaissements totaux_micro_jour')
a([E+'factures'],'Contre-passer','avoirs'); a(E+'paiement-en-ligne','Contre-passer','avoirs'); a(E+'paiements','Contre-passer','avoirs')
a(E+'contrats-de-location','Recevoir','totaux_ventes_taux_jour factures lignes_facture paiement_allocations transmissions_pdp',regle='hebergement-chantiers-location.md:109')
a(E+'contrats-de-location','Garder','liens_paiement totaux_micro_jour')
a(E+'paiements','Encaisser l’acompte','totaux_ventes_taux_jour transmissions_pdp')
a(E+'sejours-en-cours','Facturer le séjour','periodes_taxe_sejour')
a(E+'caisse','Encaisser','avoirs periodes_taxe_sejour contrats_depot factures_achat lignes_achat taux_factures_achat totaux_achats_jour traces_evenements')
a(E+'factures','Émettre la sélection','periodes_taxe_sejour contrats_depot factures_achat lignes_achat taux_factures_achat totaux_achats_jour recus_paiement')
a(E+'factures','Annuler et refaire','periodes_taxe_sejour')
a(E+'factures','Transformer en facture','periodes_taxe_sejour',rem='mouvements_stock produits totaux_stock_jour')
a(E+'factures','Émettre l’avoir et la facture',rem='mouvements_stock produits totaux_stock_jour')
a(E+'livre-de-police','Inscrire le rachat','taux_factures_achat prix_de_vente'); a(E+'livre-de-police','Ajouter la mention','totaux_achats_jour')
a(E+'avoirs-fournisseur','Émettre l’avoir','livres_police'); a(E+'factures-d-achat','Émettre l’avoir','livres_police')
a(E+'produits','Valider la fiche','mentions_rachat livres_police contrats_depot totaux_depots_jour',regle='livre-de-police-et-occasion.md:76')
a(S+'stock-et-occasions','Noter le règlement',rem='factures_achat totaux_a_payer')
a(E+'clotures-de-caisse','Clôturer la journée','factures avoirs paiements')
a(E+'devis',['Nouvelle version','Retirer le lien de réponse'],'traces_evenements'); a(E+'sejours-en-cours','Annuler la ligne','traces_evenements')
a(E+'factures',['Retransmettre','Redéposer','Redéposer sous le même numéro','Relancer la transmission'],'traces_evenements')
a(E+'chantiers',['Émettre la situation','Émettre la facture de solde'],'recus_paiement'); a(E+'contrats-de-location','Émettre la sélection (1)','recus_paiement')
a(E+'chantiers',['Noter la réception','Noter l’opposition','Lever l’opposition'],'totaux_a_encaisser')
a(E+'produits',['Créer','Enregistrer'],'sequences_documents'); a(E+'services','Importer 2 articles fabriqués','sequences_documents prix_de_vente')
a(E+'chantiers',['Noter la réception','Noter l’opposition'],'fichiers_en_controle'); a(E+'clients','Noter un engagement','fichiers_en_controle'); a(E+'factures','Noter (preuve)','fichiers_en_controle')
a(E+'factures-et-devis',['Déposer un logo','Remplacer'],'fichiers_en_controle'); a(E+'devis',['Noter l’acceptation','Noter la rétractation'],'fichiers_en_controle')
ligne(E+'chantiers','Réserves levées','N8.4','Note la date de la levée des réserves, sans changer l’échéance de la retenue.','chantiers','hebergement-chantiers-location.md:98, demandes-repetees.md:17')
ligne(E+'factures','Enregistrer (facture répétée)','N6.14','Enregistre les changements d’un modèle répété, qui vaudront pour ses prochains brouillons.','modeles_repetes lignes_modele_repete','documents-de-vente.md:118, demandes-repetees.md:33')
ligne(S+'stock-et-occasions','L’objet revient à l’établissement','E12.4','À la fin d’un dépôt dont le contrat le prévoit, inscrit l’acquisition gratuite de l’objet au livre de police.','mentions_rachat livres_police contrats_depot produits totaux_depots_jour','livre-de-police-et-occasion.md:82, livre-de-police-et-occasion.md:87')
ligne(S+'stock-et-occasions','Contre-passer le règlement','E12.4','Corrige un règlement noté par erreur, par une contre-passation liée, avec son motif : la somme redevient due.','paiements contrats_depot mentions_rachat livres_police totaux_depots_jour totaux_pieces_jour enregistrements_fiscaux tetes_registre_fiscal traces_evenements clotures_caisse_personnelles_paiements ecritures lignes_ecriture soldes_comptes_jour lignes_a_lettrer','livre-de-police-et-occasion.md:86')
for p in [E+'factures',E+'avoirs',E+'devis',E+'sejours-en-cours']:
    L=lire(p); n=0
    for i,l in enumerate(L):
        m=re.sub(r'propriétaire seulement là où il a coché « Je vends moi-même ici »','propriétaire d’office, dans chaque établissement de sa société',l)
        if m!=l: L[i]=m; n+=1
    if not n: MANQUE.append((p,'Je vends moi-même'))
# ---- société
PF=[S+'parametres-fiscaux',S+'tableau-de-bord']
jet=['Enregistrer (page)','Enregistrer (régime de TVA)','Enregistrer (rythme de la CA3)','Enregistrer (TGCA)','Choisir ce régime','Retirer (motif d’exonération)','Opter','Renoncer à l’option','Déclarer','Passer au mensuel','Changer le rythme','Certifier','Signaler','Enregistrer l’entrée','Enregistrer la sortie','Annuler cette saisie','Confirmer','Confirmer la date']
DA='avec la double authentification, même sur un appareil de confiance'
for b in jet:
    a(S+'parametres-fiscaux',b,JET,fin=DA,regle='societe-et-etablissements.md:92')
for b in ['Confirmer (fin de l’exercice en cours)','Certifier','Signaler','Passer au mensuel','Changer le rythme','Confirmer la date','Annuler cette saisie']:
    a(S+'tableau-de-bord',b,JET,fin=DA,regle='societe-et-etablissements.md:92 tva-exigible-et-regimes.md:74',souple=True)
a(S+'parametres-fiscaux',['Enregistrer (régime d’imposition des bénéfices)','Enregistrer (globalisation de la marge)','Enregistrer (profession)'],fin=DA)
a(S+'parametres-fiscaux',['Enregistrer (page)','Confirmer la date'],'exercices',regle='caisse-et-clotures.md:95')
a(S+'parametres-fiscaux','Enregistrer (rythme de la CA3)','societes',txt='La fenêtre enregistre le rythme de la CA3, sa date d’effet et le jour habituel de dépôt, facultatif, avec la double authentification, même sur un appareil de confiance.',regle='declaration-de-tva.md:34')
a(S+'guichet-unique-oss',['Noter l’inscription','Noter la fin'],JET,fin='avec la double authentification',regle='guichet-unique-oss.md:20 guichet-unique-oss.md:28')
a(S+'fonctions-et-options',['Ajouter « Votre comptable »','Enregistrer le changement'],JET,regle='isolation-cabinets.md:63 caisse-et-clotures.md:88')
SEUL='par le propriétaire seul, avec la double authentification, jamais depuis un poste reconnu'
a(S+'abonnement',['Annuler ce changement','Annuler la résiliation'],fin=SEUL,regle='abonnements.md:64 comptes-et-equipe.md:101')
a(S+'fonctions-et-options',['Annuler ce changement','Annuler la résiliation'],fin=SEUL,regle='abonnements.md:64 comptes-et-equipe.md:101',souple=True)
a(S+'fonctions-et-options','Enregistrer le changement',fin=SEUL,regle='comptes-et-equipe.md:101')
a([S+'tableau-de-bord',S+'fonctions-et-options'],'Refuser l’invitation',txt='Confirmé avec la double authentification par le propriétaire, refuse l’invitation du cabinet.')
RIB=[S+'tableau-de-bord',S+'integrations',S+'etablissements',S+'abonnement',S+'fournisseurs']
for p in RIB:
    try: L=lire(p)
    except FileNotFoundError: continue
    for i,l in enumerate(L):
        c=re.split(r'(?<!\\)\|',l)
        if len(c)==7 and '`rib_fournisseurs`' in c[4] and c[1].strip().startswith('Confirmer') and 'double authentification' not in c[3]:
            c[3]=' '+c[3].strip().rstrip('.')+', par le propriétaire, avec la double authentification. '
            if 'comptes-et-equipe.md:100' not in c[5]: c[5]=' '+c[5].strip()+', comptes-et-equipe.md:100 '
            L[i]='|'.join(c); FAIT[0]+=1; print('rib',p,c[1])
a(S+'parametres-fiscaux','Retirer le compte',txt='Par le propriétaire seul, avec la double authentification, retire un compte de paiement des impôts, qui reste gardé.',regle='comptes-et-equipe.md:98')
for b,d in [('Fermer l’établissement','Confirmé avec le mot de passe redemandé, '),('Rouvrir l’établissement','Confirmé avec le mot de passe redemandé, '),('Céder l’établissement','Par le propriétaire seul, le nom de l’établissement retapé et le mot de passe redemandé, une fois la société validée, ')]:
    for i,c in idx(S+'etablissements',b):
        s=c[3].strip(); s=re.sub(r'^Confirmée?,? ?(?:par [^,]+, )?','',s); print('étab.',b,'|',c[3].strip()); c[3]=' '+d+s[0].lower()+s[1:]+' '; c[5]=' '+c[5].strip()+(', societe-et-etablissements.md:26' if 'Céder' in b and 'etablissements.md:26' not in c[5] else '')+' '; F[S+'etablissements'][i]='|'.join(c)
a(S+'donnees-personnelles','Effacer maintenant',txt='Par le propriétaire, avec la double authentification et le nom de la société retapé, enregistre l’instruction d’effacer, que la fonction des effacements applique.')
a(S+'donnees-personnelles','Effacer l’exercice 2016','exercices')
a(S+'facture-electronique','Déconnecter',mets='connexions_pdp adresses_reception_pdp echanges_interfaces '+JET,txt='Par le propriétaire seul, le nom de la société retapé et le mot de passe redemandé, déconnecte la société de la plateforme agréée : PILIQI n’envoie plus rien par elle.',regle='facture-electronique.md:25 comptes-et-equipe.md:97')
a(S+'etablissements','Changer de SIRET',JET,fin='sa nouvelle adresse de réception inscrite le même jour',regle='facture-electronique.md:25'); a(S+'etablissements','Céder l’établissement','traces_evenements')
a(S+'abonnement','Réactiver','abonnements fonctions_societe reglages_abonnement societes periodes_activite')
a(S+'verification','Valider (code du courrier)','periodes_activite',fin='et ouvre la période d’activité de chaque établissement ouvert qui n’en a pas',regle='societe-et-etablissements.md:22')
a(S+'charges',['Valider','Valider les 3 charges'],'lignes_de_charge pieces_de_charge',regle='charges-et-tva.md:52')
a(S+'charges',['Ajouter le véhicule','Remplacer'],mets='vehicules_personnels fichiers_en_controle_societe')
for b in ['Enregistrer (à valider par le comptable)','Enregistrer (à valider par le cabinet)','Déposer la pièce','Remplacer la pièce','Déposer la note','Ajouter la charge','Supprimer','Supprimer la charge']: a(S+'charges',b,'place_documents',regle='place-des-documents.md:16')
for i,l in enumerate(lire(S+'charges')):
    if l.startswith('| Ajouter une charge'):
        c=re.split(r'(?<!\\)\|',l); print('charge',c[1],c[4])
        if len(c)==7 and 'place_documents' not in c[4]: c[4]=' '+c[4].strip()+', `place_documents` '; c[5]=' '+c[5].strip()+', place-des-documents.md:16 '; F[S+'charges'][i]='|'.join(c)
a(S+'credit-de-tva-et-prorata','Noter la décision','fichiers_en_controle_societe declarations_fiscales')
a([S+'ecritures',S+'fichier-des-ecritures'],'Figer novembre',mets='periodes_comptables controles_societe',regle='comptabilite-cloture-banque-et-tresorerie.md:47')
a(S+'ecritures',['Enregistrer au brouillard','Valider'],'pieces_deposees'); a(S+'cloture-de-l-exercice','Valider','pieces_internes',regle='comptabilite.md:30')
a(S+'tva','Télétransmettre','echanges_interfaces')
ligne(C+'declaration','Remplacer le dépôt','R17.1','Prépare une CA3 qui remplace celle déposée pour la même période, à renvoyer pour accord.','declarations_fiscales valeurs_declaration','declaration-de-tva.md:42')
ligne(C+'declaration','Déposer une rectificative','R17.1','Prépare la rectificative complète de la même période, liée à la CA3 qu’elle corrige, à renvoyer pour accord.','declarations_fiscales valeurs_declaration','declaration-de-tva.md:42')
ligne(S+'tenue-de-l-exercice','Enregistrer le brouillon (bilan d’ouverture)','N11.14, R9.4','Enregistre au brouillon les lignes saisies ou corrigées et chaque fiche d’immobilisation.','bilans_ouverture ecritures lignes_ecriture immobilisations','comptabilite-cloture-banque-et-tresorerie.md:25, comptabilite-cloture-banque-et-tresorerie.md:28')
ligne(S+'charges','Cocher un type habituel','N10.1','Coche ou décoche un type de PILIQI « habituel » pour la société : sa ligne reste au tableau même sans charge.','societes','charges-et-tva.md:26, charges-et-tva.md:31')
ligne(S+'comptes','Enregistrer (dirigeant non salarié)','E21.2','Déclare qu’un compte est dirigeant non salarié, ou ne l’est plus : ses notes de frais vont au compte des dirigeants.','users','comptabilite.md:49, comptabilite.md:50')
for p,b in [(S+'facture-electronique','Déclarer'),(S+'identite','Enregistrer'),(S+'parametres-fiscaux','Enregistrer (identité de la société)')]:
    for i,c in idx(p,b)[:1]: print('taille |',p,c[1],'|',c[3].strip(),'|',c[4].strip())
    a(p,b,'regimes_tva_societe',fin='et, si la société anticipe, la date où elle émet par une plateforme agréée, datée',regle='societe-et-etablissements.md:73')
# ---- comptable
B11=['Valider les 11 propositions prêtes','Valider les 3 propositions prêtes','Valider les 4 propositions prêtes','Valider les 5 propositions prêtes']
a(C+'banque',['Valider']+B11+['Affecter','Classer','Mettre en attente','Contre-passer l’affectation'],'soldes_comptes_jour')
a(C+'banque','Mettre en attente','lignes_a_lettrer')
a(C+'banque',['Affecter','Valider']+B11+['Classer','Contre-passer l’affectation'],'paiements versements_prestataire factures_achat totaux_a_payer')
a(C+'banque',['Affecter','Valider']+B11+['Classer'],'comptes_bancaires_societe'); a(C+'banque','Affecter','comptes')
a(C+'ecritures',['Valider','Extourner'],'soldes_comptes_jour lignes_a_lettrer'); a(C+'controles',['Clôturer l’exercice 2027','Clôturer l’exercice'],'soldes_comptes_jour')
a(C+'pieces',['Valider l’écriture','Valider les 12 propositions prêtes'],'soldes_comptes_jour lignes_a_lettrer')
a(C+'comptes','Délettrer',rem='lignes_lettrage'); a(C+'controles',['Viser au niveau 1','Viser aux niveaux 1 et 2'],mets='visas_revision revisions_cycle',regle='methodes-du-cabinet.md:37')
a(C+'controles','Relancer les contrôles',mets='controles_societe controles_revision revisions_cycle',txt='Recalcule les contrôles et garde leurs résultats avec la date du calcul : ceux de la société pour les deux comptables, ceux de la révision pour le cabinet lié seulement.',regle='cabinets.md:83')
a(C+'controles','Valider',mets='travaux_inventaire annuites_amortissement ecritures lignes_ecriture soldes_comptes_jour lignes_a_lettrer',regle='comptabilite-cloture-banque-et-tresorerie.md:33')
ligne(C+'controles','Ajouter le travail','N17.1','Ajoute un travail d’inventaire que PILIQI ne propose pas, avec son écriture au brouillard.','travaux_inventaire ecritures lignes_ecriture','comptabilite-cloture-banque-et-tresorerie.md:30')
ligne(C+'controles','Marquer sans objet','N17.1','Marque « Sans objet », avec un motif écrit, un travail d’inventaire que PILIQI ne calcule pas.','travaux_inventaire','comptabilite-cloture-banque-et-tresorerie.md:30')
ligne(C+'controles','Reprendre','N17.1','Reprend un travail marqué « Sans objet », jusqu’à l’arrêté des comptes.','travaux_inventaire','comptabilite-cloture-banque-et-tresorerie.md:30')
ligne(C+'controles','Préparer la liasse','N17.1','Prépare la liasse fiscale depuis la balance de clôture, les comptes une fois arrêtés.','comptes_annuels valeurs_declaration','comptabilite-cloture-banque-et-tresorerie.md:21')
ligne(C+'ecritures','Supprimer le brouillard','N16.6','Supprime un brouillard : le sien pour son auteur ; celui d’un autre pour l’expert-comptable déclaré, le collaborateur comptable, le chef de mission et le signataire, jamais l’assistant.','ecritures lignes_ecriture','comptabilite.md:27')
a(C+'ecritures',['Enregistrer au brouillard','Créer le brouillard'],'comptes',regle='production-comptable-du-cabinet.md:19'); a(C+'ecritures','Enregistrer au brouillard','fichiers_en_controle_societe')
ACC=[C+x for x in ['accueil','dossiers','echanges','identification-du-client','recettes-et-depenses']]
for p in ACC: a(p,'Accepter',JET+' users '+FIN+' honoraires_a_facturer',regle='caisse-et-clotures.md:88 cabinets.md:77')
a(C+'identification-du-client','Refuser la mission',JET+' '+FIN+' honoraires_a_facturer',regle='caisse-et-clotures.md:88'); a(C+'fiche','Mettre fin au lien',JET+' '+FIN+' honoraires_a_facturer',regle='caisse-et-clotures.md:88 comptabilite.md:17')
SC=S+'cabinet-comptable'
a(SC,['Mettre fin au lien','Enregistrer','Confirmer','Déclarer','Retirer Jean P.','Accepter l’invitation','Ajouter « Votre comptable » et accepter'],JET,regle='caisse-et-clotures.md:88')
a(SC,['Mettre fin au lien','Déclarer','Retirer Jean P.'],FIN+' honoraires_a_facturer',regle='comptabilite.md:17'); a(SC,'Déclarer','autorisations_cabinet etablissements_cabinet',regle='cabinets.md:79')
a(SC,['Confirmer','Enregistrer'],'exercices telechargements_documents',regle='isolation-cabinets.md:72'); a(SC,'Accepter l’invitation','periodes_activite place_documents sirets_etablissements reglages_abonnement')
ote(C+'identification-du-client','Reprendre l’identité légale'); puce(C+'identification-du-client','### Sans effet','Reprendre l’identité légale')
a(C+'juridique','Enregistrer les réglages',mets='reglages_missions_societe associes',regle='missions-du-cabinet.md:33'); a(C+'juridique','Noter',mets='lignes_distribution fichiers_en_controle_societe')
a(C+'paie-et-dsn',['Noter le dépôt','Noter le nouveau dépôt'],mets='dsn_societe pieces_paie fichiers_en_controle_societe'); a(C+'paie-et-dsn',['Déposer','Déposer en remplaçant le précédent'],'dsn_societe fichiers_en_controle_societe')
a(C+'echanges',['Envoyer la réponse','Envoyer (message)','Créer le fil'],'fichiers_en_controle_societe place_documents',regle='place-des-documents.md:13')
a(C+'conseil-et-is','Enregistrer le dépôt','fichiers_en_controle_societe'); a(C+'declaration','Enregistrer le dépôt','fichiers_en_controle_societe'); a(C+'juridique',['Noter la formalité','Déposer la décision'],'fichiers_en_controle_societe'); a(C+'banque','Importer le relevé','fichiers_en_controle_societe',souple=True)
a(C+'echanges','Relancer',mets='demandes_documents questions_dossier questions_pieces')
a(C+'honoraires-a-facturer',['Émettre la facture','Émettre les 5 factures prêtes','Préciser et émettre'],'sequences_documents '+JET.replace(' traces_evenements','')+' totaux_ventes_jour totaux_ventes_taux_jour totaux_clients_jour totaux_factures_jour totaux_a_encaisser repartitions_encaissements transmissions_pdp etats_preuve_facture totaux_pieces_jour temps_passes',regle='production-comptable-du-cabinet.md:29')
a(C+'honoraires-a-facturer','Noter la répartition',mets='repartitions_provisions factures recus_paiement dossiers_cabinet',regle='tables-de-la-base-suite.md:23')
a(C+'membres-et-equipes','Enregistrer l’équipe',mets='equipes_dossier users',fin='sur les dossiers d’un cabinet lié, ou sur les comptes de ses membres pour l’expert-comptable déclaré',regle='equipe-du-cabinet.md:80')
a(C+'membres-et-equipes','Retirer du cabinet',mets='users equipes_dossier qualites_membres_cabinet telechargements_documents',regle='isolation-cabinets.md:72'); a(C+'membres-et-equipes','Suspendre','telechargements_documents')
a(C+'conseil-et-is','Remettre au client',mets='plaquettes attestations documents_remis',txt='Remet un livrable au client : il est copié dans sa société, avec sa date de remise.',ecrans='N17.3')
a(C+'mission','Déposer la lettre','place_documents',regle='place-des-documents.md:25'); a(C+'foyer-fiscal','Déposer la pièce','place_documents',regle='place-des-documents.md:25'); a(C+'controles','Enregistrer la justification','place_documents',regle='place-des-documents.md:25'); a(C+'honoraires-a-facturer','Ajouter les honoraires','place_documents',regle='place-des-documents.md:25'); a(C+'identification-du-client','Enregistrer l’identification','place_documents',regle='place-des-documents.md:25')
a(C+'verification','Valider',mets='codes_confirmation societes users sessions sirets_etablissements abonnements',regle='inscription-et-verification.md:43 abonnements.md:23')
a(C+'verification','Déposer la pièce',mets='pieces_verification'); a(C+'verification',['Demander un nouveau courrier','Envoyer un nouveau courrier'],mets='codes_confirmation echanges_interfaces')
# ---- accès, éditeur
a('acces/inscription','Confirmer et envoyer le courrier recommandé','verifications_societe echanges_interfaces',regle='emails-audit-fichiers.md:45')
a('editeur/a-traiter',['Approuver','Préparer'],'tetes_registre_fiscal abonnements users transmissions_propriete clients dossiers_cabinet relations_dossier liens_cabinet '+FIN+' honoraires_a_facturer',regle='cabinets.md:34')
a('editeur/a-traiter','Faire','liens_cabinet dossiers_cabinet relations_dossier '+FIN+' honoraires_a_facturer '+JET,regle='cabinets.md:34 isolation-cabinets.md:81')
a('editeur/societes','Préparer','gestes_a_deux suspensions_societe societes etablissements tarifs_propres'); a('editeur/abonnements','Noter le virement','societes',regle='administration-de-l-editeur.md:59')
a('editeur/recuperations','Préparer la décision','gestes_a_deux recuperations_propriete users transmissions_propriete affectations')
ligne('editeur/ouvertures','Prolonger l’interdiction','N25.11','Un seul opérateur, avec la pièce de l’autorité, note la nouvelle date jusqu’à laquelle l’accès reste caché.','ouvertures_editeur','administration-de-l-editeur.md:45')
ligne('editeur/ouvertures','Produire l’export','N25.11','Produit l’export limité à ce que la réquisition désigne, avec son empreinte.','ouvertures_editeur','administration-de-l-editeur.md:41')
print('fait',FAIT[0]); [print('MANQUE',x) for x in MANQUE]
if '--ecrit' in sys.argv:
    for p,L in F.items(): open(P+p+'.md','w',encoding='utf-8').write('\n'.join(L))
