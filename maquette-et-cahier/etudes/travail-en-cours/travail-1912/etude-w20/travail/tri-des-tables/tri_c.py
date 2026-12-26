import csv,json,collections,sys
B='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/tri-des-tables/'
inv=list(csv.reader(open(B+'inventaire.tsv'),delimiter='\t'))
H=inv[0]; INV={x[0]:dict(zip(H,x)) for x in inv[1:]}
C=[x[0] for x in inv[1:] if x[4]=='C']
RG=json.load(open(B+'regles_c.json'))
RG.update({'cases_formulaires': ['comptabilite-cloture-banque-et-tresorerie.md:21'], 'correspondances_liasse': ['comptabilite-cloture-banque-et-tresorerie.md:21'], 'formulaires_fiscaux': ['comptabilite-cloture-banque-et-tresorerie.md:21', 'production-comptable-du-cabinet.md:31'], 'correspondances_liasse_cabinet': ['W31 conception (d)', 'comptabilite-cloture-banque-et-tresorerie.md:21'], 'changements_fin_exercice': ['administration-de-l-editeur.md:18', 'societe-et-etablissements.md:72'], 'transmissions_edi': ['W31 conception (d)', 'declaration-de-tva.md:29'], 'missions_dossier': ['W31 conception (d)', 'missions-du-cabinet.md:15'], 'taches_dossier': ['W31 conception (d)'], 'travaux_conseil': ['W31 conception (d)', 'missions-du-cabinet.md:48'], 'visas_revision': ['W31 conception (d)', 'methodes-du-cabinet.md:51'], 'feuilles_travail': ['W31 conception (d)'], 'revisions_cycle': ['W31 conception (d)', 'methodes-du-cabinet.md:37'], 'imports_ecritures': ['W31 conception (d)', 'tables-de-la-base-suite.md:27'], 'declarations_fiscales': ['W31 conception (d)', 'declaration-de-tva.md:12', 'tables-de-la-base-suite.md:27'], 'valeurs_declaration': ['W31 conception (d)', 'tables-de-la-base-suite.md:27'], 'releves_bancaires': ['W31 conception (d)', 'tables-de-la-base-suite.md:27'], 'exercices_dossier': ['W31 conception (d)', 'tables-de-la-base-suite.md:27'], 'clotures_exercice_dossier': ['W31 conception (d)', 'comptabilite-cloture-banque-et-tresorerie.md:29', 'tables-de-la-base-suite.md:27'], 'honoraires_dossier': ['W31 conception (d)', 'equipe-du-cabinet.md:67', 'methodes-du-cabinet.md:60'], 'lettres_mission': ['W31 conception (d)', 'equipe-du-cabinet.md:68', 'methodes-du-cabinet.md:60'], 'vigilances_lcbft': ['W31 conception (d)', 'equipe-du-cabinet.md:30', 'equipe-du-cabinet.md:51'], 'ouvertures_editeur': ['administration-de-l-editeur.md:42'], 'lectures_ouverture': ['administration-de-l-editeur.md:38', 'administration-de-l-editeur.md:42'], 'operateurs_editeur': ['administration-de-l-editeur.md:22'], 'fec_generes': ['W31 conception (d)', 'comptabilite.md:12']})
W31='W31 conception (d)'
S='passe à la société (W31) : BelongsToSociete, sans dossier_id, clés (societe_id, …)'
L='niveau Lien de la société cliente (W31) : clés (societe_id, lien_id) → liens_cabinet ; lisible par le lien terminé (tables des échanges)'
O='outil interne du cabinet (W31), sans clé vers une table passée à la société'
D={}
def d(t,sort,cible,raison,effet,regles=None):
    D[t]=dict(sort=sort,cible=cible,raison=raison,effet=effet,regles=regles)
# --- W31 : retirées
d('comptes_bancaires_dossier','retirer','comptes_bancaires_societe',"Une seule banque : le compte bancaire de la société suffit, le comptable le lit par son lien.","releves_bancaires et rapprochements_bancaires visent comptes_bancaires_societe (societe_id, id) ; sa politique et son contrôle de la nuit partent",[W31,'tables-de-la-base-suite.md:27'])
d('operations_bancaires_dossier','retirer','operations_bancaires',"Une seule banque : les opérations bancaires de la société suffisent.","les écritures de banque visent operations_bancaires (societe_id, id) ; sa politique et son contrôle de la nuit partent",[W31,'tables-de-la-base-suite.md:27'])
d('soldes_comptes_dossier_jour','retirer','soldes_comptes_jour',"Un seul solde par compte et par jour : celui de la société.","la feuille maîtresse et les contrôles lisent soldes_comptes_jour par le lien actif",[W31,'tables-de-la-base-suite.md:27'])
d('propositions_ecriture','retirer','',"Les écritures générées sont le livre-journal : une vente ne compte pas deux fois.","plus de file de pré-comptabilisation ; pieces_dossier perd sa file",[W31,'tables-de-la-base-suite.md:27'])
d('parametres_fiscaux_dossier','retirer','',"Les réglages fiscaux du client sont ceux de sa société.","le cabinet lit les réglages fiscaux de la société par son lien",[W31,'tables-de-la-base-suite.md:27'])
# --- W31 : fondues
for a,b in [('fils_declaration','fils_messages'),('messages_declaration','messages'),('demandes_declaration','demandes_documents'),('questions_dossier_declaration','questions_dossier')]:
    d(a,'fondre',b,"Même échange pour le cabinet lié et l'expert-comptable déclaré : une seule table pour les deux.","une colonne d'auteur (compte du cabinet ou de la société) et la contrainte d'un seul auteur (W31) ; ses clés, sa politique et son contrôle de la nuit partent",[W31,'tables-de-la-base-suite.md:27'])
# --- W31 : passent à la société
d('ecritures','garder','',"Le livre-journal de la société : chaque écriture a sa vie (brouillard, validée) et se garde dix ans.",S+" ; perd piece_dossier_id : sa pièce vise une facture, une facture d'achat, une charge, une pièce déposée ou une pièce interne")
d('lignes_ecriture','garder','',"Les lignes de chaque écriture, au débit ou au crédit.",S+" ; clés vers comptes et tiers de la société")
d('periodes_comptables','garder','',"Les mois figés de chaque journal, avec leur état : la base refuse une écriture dans un mois figé.",S)
d('journaux_dossier','garder','',"La liste des journaux de la société.",S+" ; devient journaux")
d('comptes_dossier','garder','',"Le plan de comptes de la société, qui grandit.",S+" ; devient comptes")
d('tiers_dossier','garder','',"Les comptes auxiliaires des clients et des fournisseurs.",S+" ; devient tiers")
d('lettrages','garder','',"Chaque lettrage et chaque délettrage, en ajout seul.",S)
d('lignes_lettrage','garder','',"Les lignes de chaque lettrage, avec le montant d'un lettrage partiel ; une ligne validée ne change plus, le lettrage ne peut pas y être une colonne.",S)
d('releves_bancaires','garder','',"Chaque relevé importé, son fichier et le refus d'un relevé déjà importé.",S+" ; vise comptes_bancaires_societe au lieu de comptes_bancaires_dossier")
d('rapprochements_bancaires','garder','',"Chaque rapprochement arrêté à une date, en ajout seul.",S+" ; vise comptes_bancaires_societe")
d('exercices_dossier','garder','',"Les exercices de la société, avec leur tenue et leur état.",S+" ; devient exercices ; reçoit les colonnes de clotures_exercice_dossier")
d('clotures_exercice_dossier','colonne','exercices_dossier',"Une seule clôture par exercice : ses étapes, ses contrôles et l'empreinte de son archive vont dans la ligne de l'exercice, qui a déjà « clos le » et « clos par ».","exercices (ex exercices_dossier, niveau Société comme W31 le veut) reçoit etape, controles, resultat, affectation, archive_empreinte ; le déclencheur « clôture figée » rejoint « jamais rouverts » ; une politique et un contrôle de la nuit en moins")
d('fec_generes','garder','',"Chaque FEC produit, gardé en ajout seul comme preuve.",S)
d('imports_ecritures','garder','',"Chaque import d'un fichier d'écritures, avec son rapport.",S)
d('travaux_inventaire','garder','',"Les travaux d'inventaire de chaque exercice, avec leur écriture et son extourne.",S+" ; perd piece_dossier_id")
d('declarations_fiscales','garder','',"Chaque déclaration (CA3 et autres), une seule par période, avec l'accord du client et sa transmission.",S+" ; absorbe ca3_societe (W31)")
d('valeurs_declaration','garder','',"La valeur de chaque case d'une déclaration en préparation, calculée ou saisie à la main.",S,[W31,'declaration-de-tva.md:43'])
d('echeances_dossier','garder','',"Les échéances de la société, avec leur état.",S+" ; devient echeances")
d('estimations_is','garder','',"Chaque estimation de l'impôt sur les sociétés, figée à sa remise.",S+" ; absorbe estimations_is_societe (W31)")
d('formalites','garder','',"Chaque formalité notée avec son récépissé ; la société la garde au départ de son comptable.",S+" ; sans dossier_id ni operation_id (W31)")
# --- W31 : niveau Lien
d('fils_messages','garder','',"Chaque fil d'échange entre la société et son comptable, ouvert ou clos.",L+" ; absorbe fils_declaration")
d('messages','garder','',"Chaque message d'un fil, en ajout seul.",L+" ; absorbe messages_declaration ; perd piece_deposee_id : ses fichiers sont les lignes de pieces_deposees qui le visent (message_id)")
d('demandes_documents','garder','',"Chaque demande de documents, avec son état et ses relances.",L+" ; absorbe demandes_declaration")
d('questions_dossier','garder','',"Chaque question du dossier, avec son état et sa réponse.",L+" ; absorbe questions_dossier_declaration")
d('pieces_jointes_cabinet','fondre','pieces_deposees',"Même sorte de ligne : un fichier joint à un échange, rangé et compté chez la société (W31) ; seul l'auteur change, le comptable au lieu de la société.","pieces_deposees reçoit message_id, clé (societe_id, lien_id, message_id) → messages, et l'auteur du cabinet (cabinet_id, auteur par (cabinet_id, user_id)), avec la contrainte d'un seul auteur (W31) ; le retrait reste refusé pour un fichier du comptable et l'effacement avant le terme pour tous (déclencheur selon l'auteur) ; le jeton de l'envoi d'un message est gardé ; une politique et un contrôle de la nuit en moins")
d('lectures_fils','garder','',"La dernière lecture de chaque fil par chaque compte, pour compter les fils non lus sans lire les messages (règle de vitesse).",L+" ; fil_declaration_id et son unicité partent (fils_declaration fondue)")
# --- W31 : outils internes du cabinet
d('revisions_cycle','garder','',"La révision de chaque cycle d'un exercice, avec son état.",O+" ; perd exercice_id : l'exercice se vise par sa date de clôture, copiée ; garde l'uuid de la version du réglage suivie ; tient, avant le visa, la justification des lignes, les diligences et la conclusion, que le visa fige")
d('visas_revision','garder','',"Chaque visa (niveaux 1, 2 et 3), en ajout seul, qui fige la feuille.",O+" ; le visa garde la version figée de la feuille maîtresse (lignes, contrôles, diligences) dans une colonne, sans table de plus")
d('feuilles_travail','garder','',"Les notes de travail d'un cycle.",O+" ; perd piece_dossier_id : une pièce de la société se cite par son uuid")
d('points_en_suspens','garder','',"Chaque point en suspens d'un cycle, avec son état et son report.",O+" ; perd exercice_id, reporte_vers_exercice_id et question_id (W31)")
d('controles_revision','garder','',"Le résultat de chaque contrôle d'un cycle, gardé avec la date de son calcul (règle de vitesse).",O)
d('cycles_revision','garder','',"Le réglage des cycles de révision du cabinet, en versions datées.",O+" ; versions datées en ajout seul, gardées dix ans ; l'unicité (societe_id, code) comprend la date de la version")
d('modeles_ecriture','garder','',"Les modèles d'écritures du cabinet, en versions datées.",O+" ; retirer periodicite et prochaine_date : aucune écriture ne naît seule d'un modèle (methodes-du-cabinet.md:25) ; versions datées en ajout seul")
d('regles_affectation','garder','',"Les règles d'affectation du cabinet et de chaque dossier, avec leur rang.",O+" ; versions datées en ajout seul")
d('correspondances_liasse_cabinet','garder','',"Les correspondances compte vers case que le cabinet adapte, datées, en ajout seul.",O+" ; vise cases_formulaires (qui reçoit correspondances_liasse)")
d('plaquettes','garder','',"La plaquette composée de chaque exercice ; elle attend l'attestation signée, autre objet à sa propre vie : elles ne se fondent pas.",O+" ; perd exercice_id : l'exercice se vise par sa date de clôture, copiée (W31)",[W31,'production-comptable-du-cabinet.md:37'])
d('attestations','garder','',"Chaque attestation d'un dossier, figée à sa signature.",O,[W31,'production-comptable-du-cabinet.md:37','missions-du-cabinet.md:48'])
d('lettres_mission','garder','',"Chaque version de la lettre de mission, figée à sa signature.",O+" ; vise la version du modèle suivie (modeles_lettre_mission, par son uuid)")
d('transmissions_edi','garder','',"Chaque envoi EDI et son accusé, en ajout seul.",O+" ; perd declaration_id : la CA3 se vise par le lien et son uuid")
d('paiements_sous_mandat','garder','',"Chaque paiement que le cabinet fait au titre de son mandat, en ajout seul.",O)
d('operations_juridiques','garder','',"La préparation de chaque acte juridique d'un dossier ; la décision signée est à la société.",O)
d('travaux_conseil','garder','',"Les notes de conseil que le cabinet rédige, avec leurs données ; la note remise passe par un échange.",O+" ; sans « publie » ni publie_le (W31)")
d('chronologies_controle','garder','',"La suite datée des événements d'un contrôle fiscal que le cabinet suit.",O+" ; perd piece_dossier_id (W31)",[W31])
d('foyers_fiscaux','garder','',"La situation et les parts d'un foyer ne se lisent que par l'équipe du dossier ; la ligne du dossier se lit plus largement (responsable du dispositif) : elles n'y vont pas.",O)
d('membres_foyer','garder','',"Les membres d'un foyer fiscal, une liste qui change.",O)
d('dossiers_cabinet','garder','',"Chaque dossier du cabinet, sans suppression.",O)
d('equipes_dossier','garder','',"Le rôle de chaque membre dans chaque dossier, un seul signataire et un seul chef de mission.",O+" ; le signataire se vérifie par qualites_membres_cabinet")
d('missions_dossier','garder','',"Les missions de chaque dossier, avec leur lettre.",O)
d('taches_dossier','garder','',"Les tâches d'un dossier, avec leur état et leur échéance.",O)
d('temps_passes','garder','',"Chaque saisie de temps, corrigée ou retirée en ajout seul.",O)
d('totaux_temps_jour','garder','',"Table de totaux du temps passé, que la règle de vitesse demande.",O)
d('honoraires_dossier','garder','',"Les lignes d'honoraires de la lettre (forfait, provision, temps passé…), plusieurs par mission.",O)
d('honoraires_a_facturer','garder','',"Chaque proposition d'honoraires à facturer, une par période, sans suppression.",O)
d('vigilances_lcbft','garder','',"Chaque revue de vigilance anti-blanchiment, en ajout seul, que la loi fait garder.",O+" ; la prochaine revue se date par le délai lu dans reglages_cabinet")
d('beneficiaires_effectifs','garder','',"Les bénéficiaires effectifs du client, que la vigilance anti-blanchiment demande.",O)
d('invitations_cabinet','garder','',"Chaque invitation d'un client, avec son état et son jeton.",O+" ; reçoit la liste figée des établissements lus au répertoire")
d('invitations_cabinet_etablissements','colonne','invitations_cabinet',"Une liste figée, écrite une seule fois avec l'invitation et jamais changée : elle se garde dans l'invitation.","invitations_cabinet reçoit la liste des établissements lus au répertoire (nic, nom, adresse, code et activités, date de lecture), figée ; l'unicité (invitation, nic) devient un contrôle à l'écriture ; une politique et un contrôle de la nuit en moins")
d('pieces_dossier','garder','',"Les fichiers propres du cabinet (feuilles de travail, foyer fiscal, dépôts de son équipe), réduits par W31.",O+" ; sans file de pré-comptabilisation ni clé vers la société (W31)",[W31,'demandes-repetees.md:26'])
# --- cabinet hors W31, éditeur, lien
d('attestations_editeur','garder','',"L'attestation de l'éditeur remise à chaque établissement pour chaque version majeure, l'ancienne restant téléchargeable (caisse sécurisée).","aucun")
d('modeles_attestation_editeur','garder','',"Le texte signé de l'attestation de chaque version majeure, jamais changé.","aucun")
d('cabinets','garder','',"Une ligne par cabinet (inscription à l'Ordre, motif d'un refus, responsable du dispositif) ; la mettre dans la ligne de la société n'est sûr que si aucune société cliente ne lit la ligne de son cabinet : gardée en attendant (voir les questions).","complétée par qualites_membres_cabinet (ajoutée)",['equipe-du-cabinet.md:24','production-comptable-du-cabinet.md:29','tables-de-la-base.md:39'])
d('cases_formulaires','garder','',"Les cases de chaque formulaire fiscal, par millésime.","reçoit comptes et sens de correspondances_liasse ; correspondances_liasse_cabinet la vise")
d('correspondances_liasse','colonne','cases_formulaires',"Même clé que la case (millésime, formulaire, case) : une correspondance par case, elle tient en deux colonnes de la case.","cases_formulaires reçoit comptes et sens ; correspondances_liasse_cabinet vise cases_formulaires (millesime, formulaire, case_code)")
d('formulaires_fiscaux','garder','',"La liste des formulaires de chaque millésime, que les cases visent.","aucun")
d('changements_fin_exercice','garder','',"Chaque changement de la date de clôture, décidé et justifié, en ajout seul.","aucun")
d('cles_securite_editeur','garder','',"Les clés de sécurité de chaque opérateur, plusieurs par opérateur.","aucun")
d('sessions_editeur','garder','',"Les sessions des opérateurs, à part de celles des comptes des sociétés (garde, sous-domaine et témoin propres).","aucun")
d('demandes_recuperation','garder','',"Chaque demande de récupération ou de transfert forcé, rangée sans lire aucune société.","aucun")
d('pieces_demande_recuperation','garder','',"Les fichiers d'une demande, plusieurs par demande, effacés 30 jours après la décision.","aucun")
d('recuperations_propriete','garder','',"Chaque procédure de récupération sur une société, avec son délai d'opposition et la décision des deux opérateurs.","aucun")
d('documents_remis','garder','',"Chaque livrable remis au client (plaquette, attestation, lettre de mission signée), figé, que la société garde.","perd les natures « échanges » (W31) : les échanges restent à la société")
d('factures_editeur','garder','',"Les factures et avoirs de PILIQI, pièces gardées dix ans.","aucun")
d('lignes_facture_editeur','garder','',"Les lignes de chaque facture de PILIQI, calculées une seule fois.","clé formule_id à revoir : formules_abonnement est retirée")
d('paiements_factures_editeur','garder','',"Chaque paiement, retour ou imputation d'une facture de PILIQI, en ajout seul ; l'événement du prestataire sert de jeton.","aucun")
d('relances_factures_editeur','garder','',"Chaque relance et mise en demeure d'une facture en retard, figée, preuve de l'envoi.","aucun")
d('series_factures_editeur','garder','',"Le verrou de numérotation des factures de PILIQI, une ligne par société ; dans la ligne de la société, le cabinet lié qui travaille chez son client la lirait, et chaque numéro verrouillerait la ligne de la société.","aucun",['abonnements.md:47','tables-de-la-base.md:226'])
d('gestes_a_deux','garder','',"Chaque geste grave de l'éditeur, préparé par un opérateur et décidé par un autre.","aucun")
d('journal_editeur','garder','',"Le journal de l'éditeur, en ajout seul et chaîné.","aucun")
d('tetes_journal_editeur','garder','',"La tête de chaque chaîne du journal de l'éditeur ; l'empreinte d'avant la première ligne gardée ne se recalcule pas après un effacement.","aucun")
d('journaux_systeme','garder','',"Les erreurs, alertes et comptes rendus des tâches, effacés après un an.","aucun")
d('lectures_ouverture','garder','',"Chaque page lue par l'éditeur pendant une ouverture, que le propriétaire voit.","aucun")
d('ouvertures_editeur','garder','',"Chaque ouverture, seule voie par laquelle l'éditeur lit une société.","aucun")
d('maintenances','garder','',"Chaque maintenance annoncée.","aucun")
d('operateurs_editeur','garder','',"Les comptes des personnes qui agissent pour l'éditeur.","aucun")
d('pieces_deposees','garder','',"Chaque fichier d'un échange, déposé par la société ou joint par son comptable, rangé et compté chez la société.","reçoit pieces_jointes_cabinet (message_id, auteur du cabinet) ; la lecture d'un lien terminé couvre les dépôts qui répondent à un échange et les fichiers joints à un message")
d('questions_pieces','garder','',"Une question sur une pièce d'un établissement se lit par les comptes de cet établissement ; la question du dossier se lit au niveau de la société : les fondre mêlerait un établissement et la société.","reçoit etablissement_id, copié du suivi de la pièce (vitesse-et-tables-de-totaux.md:45)")
d('suivis_pieces_cabinet','garder','',"Le suivi de chaque pièce par le comptable, lu par son index (règle de vitesse).","aucun")
d('suspensions_societe','garder','',"Chaque suspension, datée et levée ; un jour suspendu ne compte pas.","aucun")
d('tarifs_abonnement','garder','',"Les prix datés du forfait, que la règle met dans une table du site.","voir la proposition : une seule table avec tarifs_fonctions")
d('tarifs_fonctions','garder','',"Le prix daté de chaque fonction ; la règle la nomme à part de tarifs_abonnement.","voir la proposition : une seule table avec tarifs_abonnement")
d('tarifs_propres','garder','',"Le forfait propre d'une société, daté, écrit par un geste à deux.","aucun")
d('variables_paie','garder','',"Les variables de paie du mois envoyées au comptable.","aucun")
d('violations_editeur','garder','',"Le registre des violations de l'éditeur, que la loi impose (RGPD, art. 33, § 5).","aucun")
# --- ajouts
d('qualites_membres_cabinet','ajouter','',"La règle garde la qualité de chaque membre (expert-comptable inscrit, salarié autorisé…), sa vérification et ses changements, en ajout seul : aucune table ne la tient.","table du cabinet (BelongsToSociete), membre visé par (societe_id, user_id) ; une seule qualité en cours par compte et n° d'inscription unique dans le cabinet (unicités partielles) ; déclencheur qui refuse une société qui n'est pas un cabinet ; le signataire de equipes_dossier se vérifie par elle ; politique et contrôle de la nuit",['equipe-du-cabinet.md:23','fiche cabinets (note)'])
d('modeles_lettre_mission','ajouter','',"Les modèles de lettres de mission, en versions datées, sont une méthode que la règle met dans une table du cabinet : aucune ne les tient.","table du cabinet (BelongsToSociete), versions datées en ajout seul, gardées dix ans ; lettres_mission vise la version suivie ; politique et contrôle de la nuit",['methodes-du-cabinet.md:16','methodes-du-cabinet.md:57','methodes-du-cabinet.md:60'])
d('reglages_cabinet','ajouter','',"La règle fait régler, datés et en ajout seul, le délai de revue de chaque niveau de risque, le pourcentage de la revue analytique et ceux du seuil, et le modèle de la plaquette : aucune table ne les tient.","une seule table pour ces réglages, une ligne par réglage et par date, au lieu d'une table par réglage ; vigilances_lcbft et la révision la lisent ; politique et contrôle de la nuit",['equipe-du-cabinet.md:51','methodes-du-cabinet.md:36','production-comptable-du-cabinet.md:37'])
d('etablissements_facturation_dossier','ajouter','',"La règle garde, en ajout seul, l'historique des établissements de facturation d'un dossier, avec sa fiche client : aucune table ne le tient.","table du cabinet, fiche client visée par (etablissement_id, client_id) ; l'onglet « Mission » y lit les établissements où chercher les factures d'honoraires du client ; politique et contrôle de la nuit",['equipe-du-cabinet.md:64','equipe-du-cabinet.md:44'])
# --- contrôles
miss=[t for t in C if t not in D]; extra=[t for t in D if t not in C and D[t]['sort']!='ajouter']
assert not miss and not extra,(miss,extra)
leaving={t for t,v in D.items() if v['sort'] in('fondre','colonne','retirer')}
known=set(INV)|{'societes','operations_bancaires','soldes_comptes_jour','comptes_bancaires_societe'}
for t,v in D.items():
    c=v['cible']
    if v['sort'] in('fondre','colonne'):
        assert c in known,(t,c); assert c not in leaving,(t,c)
rows=[]
for t in C+[t for t in D if D[t]['sort']=='ajouter']:
    v=D[t]; r=v['regles'] or RG.get(t) or []
    if INV.get(t,{}).get('decision_W31') and W31 not in r and v['regles'] is None: r=[W31]+r
    rows.append([t,v['sort'],v['cible'],v['raison'],' ; '.join(r) if r else 'aucune ligne trouvée',v['effet']])
cnt=collections.Counter(x[1] for x in rows)
print(cnt, 'avant',len(C),'apres',cnt['garder']+cnt['ajouter'])
with open(B+'tri-C.tsv','w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(['table','sort','cible','raison','regles','effet']); w.writerows(rows)
json.dump(dict(cnt),open(B+'tri-C-compte.json','w'))
# niveaux des fusions
for t,v in D.items():
    if v['sort']=='fondre': print('F',t,INV[t]['niveau'],'->',v['cible'],INV.get(v['cible'],{}).get('niveau'))
    if v['sort']=='colonne': print('C',t,INV[t]['niveau'],'->',v['cible'],INV.get(v['cible'],{}).get('niveau'))
