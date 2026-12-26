### factures_achat

- Niveau : Établissement
- Partie : etablissement/factures-d-achat
- Reprend : `database/migrations/2026_10_07_100001_create_factures_achat_table.php`
- Rôle : facture d'achat de marchandises de l'établissement, saisie, importée d'une facture reçue, ou née du livre de police ou d'un dépôt vendu ; sa validation entre le stock ; la facture d'un transporteur ou d'un transitaire s'y rattache à celle des marchandises.
- Règles : ACS21-36,42,47,96-112, PTA15-27, LDP26,55,57,84, TEX20, FEL39-42, TDB20,43, ISS55, VIT52,62, CCB38,50
- Droits : ajouter, modifier (statut, fournisseur_id, fournisseur_nom, fournisseur_siren, fournisseur_siret, fournisseur_numero_tva, fournisseur_adresse, fournisseur_complement_adresse, fournisseur_code_postal, fournisseur_ville, fournisseur_pays, frais_de_facture_achat_id, numero, numero_fournisseur, numero_bon_commande, date_facture, a_recevoir, bon_livraison_numero, bon_livraison_date, nature_achat, motif_autoliquidation, date_livraison, devise, taux_change, source_taux_change, total_ttc_monnaie, declaration_douane_numero, declaration_douane_date, droits_douane, tva_etrangere, regularisation_tva_etrangere, regularisation_motif, tva_etrangere_remboursee_le, regularisee_le, regularisee_par_id, escompte_ht, total_ht, total_tva, tva_autoliquidee, total_ttc, tva_a_verifier, piece_manquante, date_echeance, restant_a_payer, payee_le, paiement_note_mode, paiement_note_par_id, doublon_verifie_le, doublon_verifie_par_id, notes, valide_le, valide_par_id), supprimer
- Formulaire : fournisseur_id, frais_de_facture_achat_id, numero_fournisseur, numero_bon_commande, date_facture, a_recevoir, bon_livraison_numero, bon_livraison_date, nature_achat, motif_autoliquidation, date_livraison, devise, taux_change, total_ttc_monnaie, declaration_douane_numero, declaration_douane_date, droits_douane, tva_etrangere, regularisation_tva_etrangere, regularisation_motif, tva_etrangere_remboursee_le, escompte_ht, date_echeance, payee_le, paiement_note_mode, notes
- Conservation : dix ans, sans effacement ; un brouillon se supprime avec ses lignes et ses fichiers

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| source | liste(manuelle, facture_recue, livre_de_police, depot_vente) | non | manuelle | saisie à la main, importée d'une facture reçue, « Créée par le livre de police » ou « Créée par le dépôt-vente » |
| statut | liste(brouillon, validee) | non | brouillon | état ; une facture du livre ou du dépôt-vente naît brouillon, reçoit ses lignes et se valide dans la même transaction |
| fournisseur_id | → fournisseurs | oui | — | fournisseur de la société ; vide pour une facture du livre de police ou du dépôt-vente, et sur un brouillon importé dont le fournisseur n'est pas encore choisi |
| fournisseur_nom | texte(1,255) | oui | — | nom figé à la validation ; nom de la personne qui vend ou qui dépose, écrit sur la pièce, pour une facture du livre ou du dépôt-vente |
| fournisseur_siren | texte(9,9) | oui | — | SIREN figé à la validation |
| fournisseur_siret | texte(14,14) | oui | — | SIRET figé à la validation |
| fournisseur_numero_tva | texte(4,14) | oui | — | n° de TVA figé à la validation |
| fournisseur_adresse | texte(1,255) | oui | — | adresse figée à la validation |
| fournisseur_complement_adresse | texte(1,255) | oui | — | complément figé à la validation |
| fournisseur_code_postal | texte(1,10) | oui | — | code postal figé à la validation |
| fournisseur_ville | texte(1,100) | oui | — | ville figée à la validation |
| fournisseur_pays | texte(2,2) | oui | — | pays figé à la validation |
| rachat_id | → rachats | oui | — | rachat à un particulier, ou dépôt, dont la facture est née |
| vente_id | → factures | oui | — | ticket ou facture qui a vendu l'objet déposé |
| frais_de_facture_achat_id | → factures_achat | oui | — | achat de marchandises dont cette facture d'un transporteur ou d'un transitaire porte les frais d'approche |
| numero | texte(1,40) | oui | — | numéro de la série des factures d'achat, donné à la validation |
| numero_fournisseur | texte(1,60) | oui | — | numéro de la facture du fournisseur, tel que saisi ; les numéros d'ordre du livre, « premier à dernier » pour un lot, pour une facture du livre ou du dépôt-vente |
| numero_fournisseur_cle | calculé texte : `lower(btrim(numero_fournisseur))` | oui | — | numéro comparé sans la casse ni les espaces de tête et de fin, qui refuse un doublon |
| numero_fournisseur_compact | compacte(numero_fournisseur) | oui | — | numéro sans espace, tiret, point ni barre, qui avertit d'une ressemblance |
| numero_bon_commande | texte(1,35) | oui | — | numéro du bon de commande de la société |
| date_facture | jour | oui | — | date de la facture du fournisseur, jamais à venir ; jour du rachat ou de la vente pour une facture du livre ou du dépôt-vente |
| a_recevoir | booléen | non | false | « Facture à recevoir » : validée sur le bon de livraison, aux prix attendus, sans TVA à déduire |
| bon_livraison_numero | texte(1,60) | oui | — | numéro du bon de livraison |
| bon_livraison_date | jour | oui | — | date du bon de livraison |
| date_piece | calculé jour : `coalesce(date_facture, bon_livraison_date)` | oui | — | date de l'achat dans les listes et les journaux |
| nature_achat | liste(france, acquisition_intracommunautaire, importation, autoliquidation) | non | france | achat en France ou à Monaco ; biens expédiés d'un autre État membre ; importation ; autre TVA autoliquidée, saisie à la main |
| motif_autoliquidation | texte(1,500) | oui | — | motif d'une TVA autoliquidée saisie à la main |
| date_livraison | jour | oui | — | livraison d'une acquisition intracommunautaire |
| jour_tva | calculé jour : `CASE nature_achat WHEN 'importation' THEN declaration_douane_date WHEN 'acquisition_intracommunautaire' THEN least(date_facture, (date_trunc('month', date_livraison::timestamp) + interval '1 month 14 days')::date) ELSE date_facture END` | oui | — | jour où la TVA devient déductible ou exigible : date de la facture ; pour une acquisition, au plus tard le 15 du mois qui suit la livraison ; pour une importation, la déclaration en douane |
| devise | texte(3,3) | non | EUR | monnaie de la facture |
| taux_change | grand(1,999999999999999) | oui | — | unités de la monnaie pour un euro, en cent-millionièmes ; vide en euros |
| source_taux_change | liste(banque_centrale_europeenne, arrete, douane) | oui | — | taux publié par la Banque centrale européenne, taux de l'arrêté du CIBS, ou taux de la déclaration en douane |
| total_ttc_monnaie | centimes(0,99999999999) | oui | — | total que demande la facture, dans sa monnaie ; vide en euros |
| declaration_douane_numero | texte(1,40) | oui | — | numéro de la déclaration en douane |
| declaration_douane_date | jour | oui | — | date de la déclaration en douane |
| droits_douane | centimes(0,99999999999) | oui | — | droits recopiés de la déclaration, et TVA payée à la douane quand elle ne se déduit pas, répartis dans le coût des lignes |
| tva_etrangere | centimes(0,99999999999) | non | 0 | TVA d'un autre État membre écrite sur la facture, à régulariser : ni déductible, ni dans le coût ; 0 dans un régime où aucune TVA ne se déduit, où elle est la TVA de la facture |
| regularisation_tva_etrangere | liste(facture_rectificative, remboursement, autre) | oui | — | comment cette TVA est régularisée ; vide tant qu'elle reste à régulariser |
| regularisation_motif | texte(1,500) | oui | — | motif d'une régularisation « autre » |
| tva_etrangere_remboursee_le | jour | oui | — | date où un remboursement est obtenu, jamais à venir |
| regularisee_le | instant | oui | — | instant où la régularisation est notée |
| regularisee_par_id | → users | oui | — | compte qui l'a notée |
| escompte_ht | centimes(0,99999999999) | non | 0 | « Escompte déduit sur la facture », réparti entre les lignes |
| total_ht | centimes(0,99999999999) | non | 0 | total HT en euros, escompte déduit |
| total_tva | centimes(0,99999999999) | non | 0 | TVA écrite sur la facture, hors celle d'un autre pays à régulariser |
| tva_autoliquidee | centimes(0,99999999999) | non | 0 | TVA due par la société : calculée pour une acquisition, recopiée de la déclaration en douane, ou saisie |
| total_ttc | centimes(0,99999999999) | non | 0 | total que demande la facture, en euros |
| tva_a_verifier | booléen | non | false | montants acceptés au-delà de la tolérance |
| piece_manquante | booléen | non | false | « Pièce du fournisseur manquante », posée à la validation et levée par la première pièce ; pour une facture du livre ou du dépôt-vente, bon de rachat ou contrat signé manquant, que montrent le livre et le comptable, jamais l'« À faire » |
| date_echeance | jour | oui | — | échéance écrite sur la facture |
| restant_a_payer | centimes(0,99999999999) | non | 0 | total demandé moins les avoirs fournisseur, les opérations de banque affectées et, pour le lot d'un professionnel, les espèces et la reprise réglées au livre de police ; un paiement noté ne le change pas |
| payee_le | jour | oui | — | jour du paiement noté, ou du règlement au livre de police ou de l'opération de banque qui solde l'achat |
| paiement_note_mode | liste(virement, prelevement, cheque, carte_bancaire) | oui | — | mode donné par « Noter le paiement » ; vide pour un achat soldé par la banque ou au livre de police |
| paiement_note_par_id | → users | oui | — | compte qui a noté le paiement |
| doublon_verifie_le | instant | oui | — | « C'est vérifié » : la carte « Achats à vérifier » ne montre plus de paire avec cet achat |
| doublon_verifie_par_id | → users | oui | — | compte qui l'a vérifié |
| notes | texte(1,2000) | oui | — | notes libres sur l'achat, modifiables après sa validation |
| cree_par_id | → users | non | — | compte qui a créé la facture |
| valide_le | instant | oui | — | instant de la validation |
| valide_par_id | → users | oui | — | compte qui a validé |

- Unique : (etablissement_id, numero)
- Unique : `factures_achat_un_numero_par_fournisseur` : (etablissement_id, fournisseur_id, numero_fournisseur_cle) où `statut = 'validee'`
- Unique : `factures_achat_une_par_rachat_et_vente` : (etablissement_id, rachat_id, vente_id) nuls égaux où `rachat_id IS NOT NULL`
- Contrôle : `factures_achat_source_liee` : `(source IN ('livre_de_police', 'depot_vente')) = (rachat_id IS NOT NULL) AND (source = 'depot_vente') = (vente_id IS NOT NULL) AND (rachat_id IS NULL OR num_nonnulls(fournisseur_id, frais_de_facture_achat_id) = 0)`
- Contrôle : `factures_achat_du_livre_sans_tva` : `rachat_id IS NULL OR (NOT a_recevoir AND NOT tva_a_verifier AND nature_achat = 'france' AND devise = 'EUR' AND escompte_ht = 0 AND total_tva = 0)` — une facture du livre ou du dépôt-vente n'a pas de TVA
- Contrôle : `factures_achat_validation_complete` : `num_nonnulls(numero, valide_le, valide_par_id, fournisseur_nom) = CASE WHEN statut = 'validee' THEN 4 ELSE 0 END`
- Contrôle : `factures_achat_fournisseur_fige` : `CASE WHEN statut = 'validee' AND rachat_id IS NULL THEN fournisseur_id IS NOT NULL AND fournisseur_pays IS NOT NULL ELSE num_nonnulls(fournisseur_siren, fournisseur_siret, fournisseur_numero_tva, fournisseur_adresse, fournisseur_complement_adresse, fournisseur_code_postal, fournisseur_ville, fournisseur_pays) = 0 END` — un brouillon lit la fiche ; une facture du livre ne porte que le nom de la personne
- Contrôle : `factures_achat_identifiants_forme` : `(fournisseur_siren IS NULL OR fournisseur_siren ~ '^[0-9]{9}$') AND (fournisseur_siret IS NULL OR fournisseur_siret ~ '^[0-9]{14}$') AND (fournisseur_pays IS NULL OR fournisseur_pays ~ '^[A-Z]{2}$') AND devise ~ '^[A-Z]{3}$'`
- Contrôle : `factures_achat_numero_et_date_exiges` : `CASE WHEN a_recevoir THEN num_nonnulls(numero_fournisseur, date_facture) = 0 AND (statut = 'brouillon' OR num_nonnulls(bon_livraison_numero, bon_livraison_date) = 2) ELSE statut = 'brouillon' OR (num_nonnulls(numero_fournisseur, date_facture) = 2 AND numero_fournisseur ~ '\S') END` — un achat se valide sur le numéro et la date de la facture, ou du bon de livraison
- Contrôle : `factures_achat_frais_d_un_autre_achat` : `frais_de_facture_achat_id IS NULL OR frais_de_facture_achat_id <> id`
- Contrôle : `factures_achat_livraison_d_une_acquisition` : `CASE WHEN nature_achat = 'acquisition_intracommunautaire' THEN statut = 'brouillon' OR date_livraison IS NOT NULL ELSE date_livraison IS NULL AND tva_etrangere = 0 END`
- Contrôle : `factures_achat_tva_de_sa_nature` : `CASE WHEN nature_achat = 'france' THEN tva_autoliquidee = 0 ELSE total_tva = 0 END` — une TVA est facturée ou autoliquidée
- Contrôle : `factures_achat_autoliquidation_motivee` : `(motif_autoliquidation IS NULL OR nature_achat = 'autoliquidation') AND (statut = 'brouillon' OR nature_achat <> 'autoliquidation' OR (motif_autoliquidation IS NOT NULL AND motif_autoliquidation ~ '\S'))`
- Contrôle : `factures_achat_declaration_en_douane` : `num_nonnulls(declaration_douane_numero, declaration_douane_date, droits_douane) IN (0, 3) AND (nature_achat = 'importation' OR declaration_douane_date IS NULL) AND (nature_achat <> 'importation' OR declaration_douane_date IS NOT NULL OR tva_autoliquidee = 0)` — sans déclaration, une importation validée a un coût provisoire et aucune TVA
- Contrôle : `factures_achat_monnaie` : `(taux_change IS NULL) = (source_taux_change IS NULL) AND CASE WHEN devise = 'EUR' THEN num_nonnulls(taux_change, total_ttc_monnaie) = 0 ELSE statut = 'brouillon' OR num_nonnulls(taux_change, total_ttc_monnaie) = 2 END AND (source_taux_change IS NULL OR (source_taux_change = 'douane') = (nature_achat = 'importation'))` — une monnaie sans taux ne se valide pas
- Contrôle : `factures_achat_tva_etrangere_regularisee` : `num_nonnulls(regularisation_tva_etrangere, regularisee_le, regularisee_par_id) IN (0, 3) AND (regularisee_le IS NULL OR (statut = 'validee' AND tva_etrangere > 0)) AND (regularisation_motif IS NOT NULL) = (regularisation_tva_etrangere IS NOT DISTINCT FROM 'autre') AND (tva_etrangere_remboursee_le IS NOT NULL) = (regularisation_tva_etrangere IS NOT DISTINCT FROM 'remboursement')`
- Contrôle : `factures_achat_total_demande` : `total_ttc = total_ht + total_tva + tva_etrangere`
- Contrôle : `factures_achat_restant_a_payer` : `restant_a_payer <= total_ttc AND (statut = 'validee' OR (restant_a_payer = 0 AND payee_le IS NULL)) AND (rachat_id IS NULL OR (restant_a_payer = 0 AND num_nonnulls(date_echeance, payee_le) = 0))` — une facture du livre ou du dépôt-vente se paie par le livre
- Contrôle : `factures_achat_payee` : `(paiement_note_mode IS NULL) = (paiement_note_par_id IS NULL) AND (paiement_note_mode IS NULL OR payee_le IS NOT NULL) AND (payee_le IS NULL OR paiement_note_mode IS NOT NULL OR restant_a_payer = 0)`
- Contrôle : `factures_achat_doublon_verifie` : `(doublon_verifie_le IS NULL) = (doublon_verifie_par_id IS NULL) AND (doublon_verifie_le IS NULL OR statut = 'validee')`
- Index : (etablissement_id, date_piece DESC, id DESC) — liste des factures d'achat, filtre « Période », journal des achats d'un mois et contrôle de chaque nuit des totaux du jour
- Index : (etablissement_id, statut, date_piece DESC, id DESC) — liste, filtre « État »
- Index : (etablissement_id, fournisseur_id, date_piece DESC, id DESC) — liste, filtre « Fournisseur »
- Index : (etablissement_id, total_ttc, id) — liste, tri par montant
- Index : (etablissement_id, numero) trigrammes — recherche par numéro
- Index : (etablissement_id, numero_fournisseur_cle) trigrammes — recherche par numéro du fournisseur
- Index : (etablissement_id, fournisseur_nom) trigrammes — recherche par nom du fournisseur, de la personne qui vend ou qui dépose
- Index : (etablissement_id, created_at, id) où `statut = 'brouillon'` — brouillons à valider et leur compteur, « À faire »
- Index : (etablissement_id, valide_le, id) où `statut = 'validee'` — achats validés d'une période, écart des prix d'achat, et dernier achat validé d'un produit
- Index : (etablissement_id, date_piece, id) où `piece_manquante` — « Pièce du fournisseur manquante », filtre, « À faire » hors les factures du livre et du dépôt-vente, et pièces sans fichier du comptable
- Index : (etablissement_id, bon_livraison_date, id) où `a_recevoir AND statut = 'validee'` — « Facture à recevoir », filtre, et « À faire » trente jours après la réception
- Index : (etablissement_id, valide_le, id) où `nature_achat = 'importation' AND statut = 'validee' AND declaration_douane_date IS NULL` — liste « Dédouanement à compléter »
- Index : (etablissement_id, date_facture, id) où `tva_etrangere > 0 AND statut = 'validee' AND regularisee_le IS NULL` — liste « TVA étrangère à régulariser »
- Index : (etablissement_id, date_echeance, id) où `restant_a_payer > 0 AND payee_le IS NULL` — achats à payer, par échéance
- Index : (societe_id, restant_a_payer, id) où `restant_a_payer > 0` — achats proposés contre une opération de banque, paiements notés compris
- Index : `factures_achat_ressemblance` : (societe_id, fournisseur_id, numero_fournisseur_compact) où `numero_fournisseur IS NOT NULL` — avertissement à l'enregistrement d'un brouillon, dans son établissement, et paires de la carte « Achats à vérifier »
- Index : (societe_id, fournisseur_id, etablissement_id, valide_le DESC) où `statut = 'validee'` — page « Fournisseurs » : dernier achat validé d'un fournisseur, établissement par établissement
- Index : (societe_id, jour_tva, id) où `statut = 'validee' AND jour_tva IS NOT NULL` — TVA d'une période
- Figé : toujours : source, rachat_id, vente_id, cree_par_id — l'origine d'une facture ne change pas
- Figé : quand `statut = 'validee'` : statut, numero, valide_le, valide_par_id, fournisseur_id, fournisseur_nom, fournisseur_siren, fournisseur_siret, fournisseur_numero_tva, fournisseur_adresse, fournisseur_complement_adresse, fournisseur_code_postal, fournisseur_ville, fournisseur_pays, bon_livraison_numero, bon_livraison_date — un achat validé garde son numéro et l'identité de son fournisseur, et ne se supprime pas
- Figé : quand `statut = 'validee' AND NOT a_recevoir` : a_recevoir — la facture d'un achat se note une seule fois
- Figé : quand `declaration_douane_date IS NOT NULL AND statut = 'validee'` : declaration_douane_numero, declaration_douane_date, droits_douane — la déclaration en douane se saisit une seule fois
- Figé : quand `regularisee_le IS NOT NULL` : regularisation_tva_etrangere, regularisation_motif, tva_etrangere_remboursee_le, regularisee_le, regularisee_par_id
- Déclencheur : `factures_achat_20_etablissement_qui_revend` : refuse une facture d'achat dans un établissement sans « Revente d'articles »
- Déclencheur : `factures_achat_20_facture_recue_conforme` : refuse de changer les totaux d'un achat que désigne une facture électronique reçue, et de le valider quand elle est refusée ou contestée
- Déclencheur : `factures_achat_20_validation_permise` : refuse de valider un achat sans ligne, dont un fichier est encore en contrôle, ou dont une date est à venir
- Déclencheur : `factures_achat_20_frais_rattaches` : refuse des frais d'approche rattachés à un achat qui porte lui-même des frais, qui vient du livre de police ou du dépôt-vente, ou qu'un avoir fournisseur vise
- Déclencheur : `factures_achat_20_correction_permise` : refuse tout changement des montants, des dates, de la nature et des numéros d'un achat validé qu'un avoir fournisseur ou un rachat vise, ou qui n'est pas saisi à la main, hors la facture reçue d'un achat « Facture à recevoir » et la TVA et les droits d'une déclaration en douane
- Déclencheur : `factures_achat_20_paiement_confirme` : refuse de retirer un paiement noté qu'une opération de banque a confirmé
- Déclencheur : `factures_achat_20_remboursement_obtenu` : refuse une date de remboursement de la TVA étrangère à venir dans le calendrier de l'établissement
- Déclencheur : `factures_achat_90_totaux_des_lignes` : différé à la fin de la transaction, refuse un achat validé dont les totaux ne sont pas les sommes de ses lignes et de ses taux, et une facture du livre ou du dépôt-vente restée en brouillon
