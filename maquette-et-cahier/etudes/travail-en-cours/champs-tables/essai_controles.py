# Évalue les contrôles tels que la base les a créés, sur des lignes d'essai (types de la table, sans clés).
import subprocess,re,os,shutil,tempfile
B='/usr/lib/postgresql/18/bin/'
D=tempfile.mkdtemp(prefix='pg-champs-',dir='/dev/shm')
shutil.copy('/dev/shm/tables/base.sql',D)
subprocess.run(['chown','-R','postgres:postgres',D]); 
def pg(*a,**k): return subprocess.run(['runuser','-u','postgres','--',*a],capture_output=True,text=True,**k)
pg(B+'initdb','-D',D+'/data','-U','postgres','--auth=trust','-E','UTF8','--locale-provider=builtin','--builtin-locale=C.UTF-8')
pg(B+'pg_ctl','-D',D+'/data','-o',f"-k {D} -c listen_addresses='' -c fsync=off",'-l',D+'/l','-w','start')
def q(sql): return pg(B+'psql','-X','-q','-At','-h',D,'-U','postgres','-d','postgres','-c',sql)
pg(B+'psql','-X','-q','-h',D,'-U','postgres','-d','postgres','-f',D+'/base.sql')
J="date '2027-12-01'"; J2="date '2027-12-05'"; T="timestamptz '2027-12-01 10:00Z'"
cas=[
('echeances_foyer','echeances_foyer_faite_ou_sans_objet',[(dict(faite_le='NULL'),1),(dict(faite_le=T,motif_sans_objet="'x'"),1),(dict(faite_le=T,piece_id='1'),1),(dict(faite_le=T,piece_id='1',motif_sans_objet="'x'"),0),(dict(motif_sans_objet="'x'"),0),(dict(piece_id='1'),0),(dict(faite_le=T,motif_sans_objet="'  '"),0)]),
('devis','devis_periode_prevue',[({},1),(dict(date_prevue=J),1),(dict(date_prevue_debut=J,date_prevue=J2),1),(dict(date_prevue_debut=J),0),(dict(date_prevue_debut=J,date_prevue=J),0),(dict(date_prevue_debut=J2,date_prevue=J),0)]),
('pieces_rachat','pieces_rachat_declaration_entiere',[(dict(nature="'photo_objet'"),1),(dict(nature="'photo_objet'",declaration_lieu="'mairie'"),0),(dict(nature="'declaration_demenagement'"),0),(dict(nature="'declaration_demenagement'",declaration_lieu="'mairie'",declaration_service="'x'",declaration_recepisse_numero="'1'"),1)]),
('relations_dossier','relations_dossier_motif_d_un_refus',[({},1),(dict(motif_refus="'x'"),0),(dict(motif_refus="'x'",issue="'finie'"),0),(dict(motif_refus="'x'",issue="'refus'"),1),(dict(issue="'refus'"),1),(dict(motif_refus="' '",issue="'refus'"),0)]),
('demandes_documents','demandes_documents_reponse_entiere',[(dict(statut="'demandee'"),1),(dict(statut="'demandee'",reponse="'x'"),0),(dict(statut="'recue'",reponse="'x'",repondue_le=T,repondue_par_id='1',repondue_par_nom="'n'"),1),(dict(statut="'demandee'",reponse="'x'",repondue_le=T,repondue_par_id='1',repondue_par_nom="'n'"),1)]),
('avoirs_fournisseur','avoirs_fournisseur_ne_du_depot_vente',[(dict(source="'manuel'",sans_retour='true',note_a_recevoir='false',piece_manquante='false',total_tva='0'),1),(dict(source="'depot_vente'",sans_retour='true',note_a_recevoir='false',piece_manquante='false',total_tva='0'),0),(dict(source="'depot_vente'",sans_retour='false',note_a_recevoir='false',piece_manquante='false',total_tva='0'),1)]),
('factures_achat','factures_achat_tva_etrangere_regularisee',[({},1),(dict(tva_etrangere_remboursee_le=J),0),(dict(statut="'validee'",tva_etrangere='5',regularisation_tva_etrangere="'remboursement'",regularisee_le=T,regularisee_par_id='1'),0),(dict(statut="'validee'",tva_etrangere='5',regularisation_tva_etrangere="'remboursement'",regularisee_le=T,regularisee_par_id='1',tva_etrangere_remboursee_le=J),1),(dict(statut="'validee'",tva_etrangere='5',regularisation_tva_etrangere="'facture_rectificative'",regularisee_le=T,regularisee_par_id='1',tva_etrangere_remboursee_le=J),0),(dict(statut="'validee'",tva_etrangere='5',regularisation_tva_etrangere="'autre'",regularisation_motif="'x'",regularisee_le=T,regularisee_par_id='1'),1)]),
('operations_bancaires','operations_bancaires_origine_d_une_recette',[(dict(recette='false'),1),(dict(recette='true'),0),(dict(recette='true',origine_recette="'autre'"),1),(dict(recette='false',origine_recette="'autre'"),0)]),
('categories_produits','categories_produits_du_seul_modele',[(dict(sorte="'categorie'"),1),(dict(sorte="'categorie'",reference="'r'"),0),(dict(sorte="'categorie'",categorie_id='2'),0),(dict(sorte="'modele'",categorie_id='2',reference="'r'"),1)]),
('categories_produits','categories_produits_pas_elle_meme',[(dict(id='1',categorie_id='1'),0),(dict(id='1',categorie_id='2'),1),(dict(id='1'),1)]),
('services','services_hebergement_d_une_nuitee',[(dict(lieu_taxation="'regle_generale'"),1),(dict(lieu_taxation="'regle_generale'",hebergement_id='1'),0),(dict(lieu_taxation="'hebergement'",hebergement_id='1'),1)]),
('transmissions_pdp','transmissions_pdp_routage_d_une_facture_emise',[(dict(nature="'document'",facture_id='1'),1),(dict(nature="'document'",facture_id='1',code_routage_client="'SRV-1'"),1),(dict(nature="'document'",avoir_id='1',code_routage_client="'SRV-1'"),0),(dict(nature="'recue'",code_routage_client="'SRV-1'"),0),(dict(nature="'document'",facture_id='1',code_routage_client="'a b'"),0)]),
('remboursements_credit_tva','remboursements_credit_tva_decision_entiere',[(dict(montant='1400',demandee_le=J),1),(dict(montant='1400',demandee_le=J,decidee_le=J2,accorde='1400',impute='200',refuse_forme='0',refuse_fond='0',decide_par_nom="'n'",decide_par_id='1'),1),(dict(montant='1400',demandee_le=J,decidee_le=J2,accorde='1400',refuse_forme='0',refuse_fond='0',decide_par_nom="'n'",decide_par_id='1'),0),(dict(montant='1400',demandee_le=J,decidee_le=J2,accorde='100',impute='200',refuse_forme='1300',refuse_fond='0',decide_par_nom="'n'",decide_par_id='1'),0)]),
('transmissions_propriete','transmissions_propriete_une_issue',[({},1),(dict(refusee_le=T),1),(dict(refusee_le=T,annulee_le=T),0),(dict(refusee_le=T,acceptee_le=T),0)]),
('sejours','sejours_exonerees_parmi_les_personnes',[(dict(personnes='2',mineurs='1',saisonniers='1',hebergement_urgence='0',loyer_sous_seuil='0',domicilies='0'),1),(dict(personnes='2',mineurs='1',saisonniers='1',hebergement_urgence='0',loyer_sous_seuil='0',domicilies='1'),0)]),
('sejours','sejours_hebergement_fige_a_la_facturation',[({},1),(dict(facture_id='1'),1),(dict(facture_id='1',numero_declaration="'9'"),1),(dict(numero_declaration="'9'"),0),(dict(facture_id='1',ferme_le=T),0),(dict(facture_id='1',ferme_le=T,hebergement_libelle="'h'",hebergement_adresse="'a'"),1),(dict(facture_id='1',hebergement_libelle="'h'",hebergement_adresse="'a'"),0),(dict(ferme_le=T),1)]),
('sejours','sejours_signalement_apres_facture',[(dict(depart_sans_paiement_le=J,facture_id='1'),0),(dict(depart_sans_paiement_le=J,facture_id='1',ferme_le=T),1),({},1)]),
('sejours','sejours_ferme_sans_facture_a_zero',[(dict(ferme_le=T,total_provisoire='5'),0),(dict(facture_id='1',total_provisoire='0'),1)]),
]
n=bad=0
for t,c,l in cas:
    e=q(f"select pg_get_expr(conbin,conrelid) from pg_constraint where conname='{c}'").stdout.strip()
    if not e: print('ABSENT',c); bad+=1; continue
    cols=[x.split('|') for x in q(f"select attname,format_type(atttypid,atttypmod) from pg_attribute where attrelid='{t}'::regclass and attnum>0 and not attisdropped").stdout.strip().split('\n')]
    for v,att in l:
        inc=set(v)-{x for x,_ in cols}
        if inc: print('COLONNE',t,inc); bad+=1
        sel=','.join(f"({v.get(x,'NULL')})::{ty} AS {x}" for x,ty in cols)
        o=q(f"select coalesce(({e}),true) from (select {sel}) {t}")
        ok=o.stdout.strip()==('t' if att else 'f'); n+=1
        if not ok: bad+=1; print('FAUX',c,v,att,o.stdout.strip(),o.stderr[:200])
print(n,'cas,',bad,'défauts')
print(q("select conname,pg_get_constraintdef(oid) from pg_constraint where contype='f' and (conrelid='services'::regclass and conname like '%hebergement%' or conrelid='categories_produits'::regclass and conname like '%categorie%' or conrelid='echeances_foyer'::regclass and conname like '%piece%')").stdout)
print(q("select indexdef from pg_indexes where tablename='pieces_dossier' and indexdef like '%UNIQUE%' ; select indexdef from pg_indexes where tablename='transmissions_propriete' and indexdef like '%refusee%'").stdout)
print(q("select polname,pg_get_expr(polqual,polrelid) from pg_policy where polrelid='relations_dossier'::regclass").stdout)
print(q("select privilege_type,string_agg(column_name,',') from information_schema.column_privileges where table_name='sejours' and column_name in ('mineurs','numero_declaration','facture_id') group by 1; select grantee,privilege_type from information_schema.table_privileges where table_name='sejours' and grantee<>'postgres'").stdout)
pg(B+'pg_ctl','-D',D+'/data','-m','immediate','-w','stop'); shutil.rmtree(D)
