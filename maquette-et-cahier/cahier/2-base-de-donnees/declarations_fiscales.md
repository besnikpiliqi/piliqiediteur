# declarations_fiscales

- Niveau : Société
- Partie : societe/declaration-ca3
- Reprend : nouvelle
- Rôle : les déclarations de TVA de la société, une ligne par version d'une période, préparée puis télétransmise, ou déposée hors de PILIQI et notée ; la CA3, la déclaration annuelle du régime simplifié agricole et celle du guichet unique.
- Règles : declaration-de-tva.md:27-55,66,68-72, emails-audit-fichiers.md:86, tva-exigible-et-regimes.md:15,67,81, prorata-et-credit-de-tva.md:26,32-34, guichet-unique-oss.md:57-70, isolation-cabinets.md:59,73-75, demandes-repetees.md:26, vitesse-et-tables-de-totaux.md:42, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (statut, depot, motif, ligne_22, ligne_26, ligne_27, montant_du, total_a_payer, numero_reference, envoyee_le, envoyee_par_nom, question, derniere_relance_le, accord_le, accord_par_id, accord_par_nom, telereglement_1_compte_id, telereglement_1_fin, telereglement_1_montant, telereglement_2_compte_id, telereglement_2_fin, telereglement_2_montant, telereglement_3_compte_id, telereglement_3_fin, telereglement_3_montant, transmise_le, partenaire_edi, mandat_nom, mandat_qualite, rejetee_le, motif_rejet, depose_le, piece_nom, piece_type, piece_taille, piece_empreinte, piece_chemin, piece_analysee_le, lien_id, cabinet_id, saisie_par_id, saisie_par_cabinet_id, saisie_par_nom)
- Formulaire : periode_du, periode_au, motif, ligne_26, ligne_27, montant_du, numero_reference, depose_le, piece_nom, question, telereglement_1_compte_id, telereglement_1_montant, telereglement_2_compte_id, telereglement_2_montant, telereglement_3_compte_id, telereglement_3_montant
- Conservation : dix ans, sans effacement ; chaque version d'une période se garde
- Lecture : comptable
- Auteurs : saisie_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| formulaire | liste(ca3, ca12a, oss) | non | — | CA3, déclaration annuelle du régime simplifié agricole, ou déclaration du guichet unique (OSS) |
| periode_du | jour | non | — | premier jour de la période |
| periode_au | jour | non | — | dernier jour de la période |
| statut | liste(en_preparation, preparee, a_accorder, question, accordee, transmise, acceptee, rejetee, notee, remplacee) | non | en_preparation | étape du circuit ; acceptée ou notée, la période est déclarée |
| depot | liste(initial, substitution, rectificatif, nouvelle_note) | non | initial | premier dépôt, dépôt qui remplace le précédent, rectificative complète, ou note qui en corrige une autre |
| remplace_id | → declarations_fiscales | oui | — | déclaration de la même période que celle-ci remplace ou corrige |
| motif | texte(1,500) | oui | — | motif d'une nouvelle note |
| ligne_22 | centimes(0,999999999999) | oui | — | crédit reporté de la période d'avant |
| ligne_26 | centimes(0,999999999999) | oui | — | remboursement de crédit demandé |
| ligne_27 | centimes(0,999999999999) | oui | — | crédit à reporter, qui ancre la chaîne du crédit |
| montant_du | centimes(0,999999999999) | oui | — | TVA nette due, ligne 28 ; au guichet unique, total à payer déclaré |
| total_a_payer | centimes(0,999999999999) | oui | — | ligne 32 d'une déclaration préparée, taxes assimilées comprises |
| numero_reference | texte(1,60) | oui | — | numéro de référence unique de la déclaration du guichet unique |
| envoyee_le | instant | oui | — | validée et envoyée au client pour accord |
| envoyee_par_nom | texte(1,500) | oui | — | nom de qui l'a validée, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |
| question | texte(1,2000) | oui | — | question que le propriétaire pose à la place de son accord |
| derniere_relance_le | jour | oui | — | dernière relance de l'accord, une par jour au plus |
| accord_le | instant | oui | — | accord de la société ; il tombe à un rejet et à un recalcul |
| accord_par_id | → users | oui | — | propriétaire qui l'a donné |
| accord_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| telereglement_1_compte_id | → comptes_paiement_impots | oui | — | compte du premier télérèglement choisi dans l'accord |
| telereglement_1_fin | texte(4,4) | oui | — | quatre derniers caractères de son IBAN, seuls lus par le comptable |
| telereglement_1_montant | centimes(1,999999999999) | oui | — | montant que la DGFiP prélève sur ce compte à l'échéance |
| telereglement_2_compte_id | → comptes_paiement_impots | oui | — | compte du deuxième télérèglement choisi dans l'accord |
| telereglement_2_fin | texte(4,4) | oui | — | quatre derniers caractères de son IBAN, seuls lus par le comptable |
| telereglement_2_montant | centimes(1,999999999999) | oui | — | montant que la DGFiP prélève sur ce compte à l'échéance |
| telereglement_3_compte_id | → comptes_paiement_impots | oui | — | compte du troisième télérèglement choisi dans l'accord |
| telereglement_3_fin | texte(4,4) | oui | — | quatre derniers caractères de son IBAN, seuls lus par le comptable |
| telereglement_3_montant | centimes(1,999999999999) | oui | — | montant que la DGFiP prélève sur ce compte à l'échéance |
| transmise_le | instant | oui | — | télétransmission par le cabinet lié |
| partenaire_edi | texte(1,255) | oui | — | partenaire EDI qui l'a transmise |
| mandat_nom | texte(1,255) | oui | — | signataire au titre du mandat de qui elle part |
| mandat_qualite | texte(1,255) | oui | — | sa qualité vérifiée |
| rejetee_le | jour | oui | — | dernier rejet du partenaire EDI ou de la DGFiP |
| motif_rejet | texte(1,2000) | oui | — | motif de ce rejet |
| depose_le | jour | oui | — | date de dépôt, écrite à l'accusé de la DGFiP ou notée ; date de l'écriture de liquidation |
| piece_nom | texte(1,255) | oui | — | accusé de la DGFiP, compte rendu du partenaire EDI compris, ou attestation de dépôt du guichet unique : nom du fichier |
| piece_type | liste(pdf, jpeg, png, texte, xml) | oui | — | type lu dans son contenu ; texte ou xml pour le seul compte rendu du partenaire EDI |
| piece_taille | entier(1,10485760) | oui | — | taille en octets |
| piece_empreinte | texte(64,64) | oui | — | empreinte SHA-256 |
| piece_chemin | texte(1,255) | oui | — | clé tirée au hasard dans l'espace de la société |
| piece_analysee_le | instant | oui | — | contrôle antivirus qui n'a rien trouvé, avant l'enregistrement |
| saisie_par_nom | texte(1,500) | non | — | nom de qui l'a préparée ou notée, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : (societe_id, remplace_id)
- Unique : `declarations_fiscales_une_en_vigueur` : (societe_id, formulaire, periode_du, periode_au) où `statut IN ('acceptee', 'notee')`
- Unique : `declarations_fiscales_une_en_circuit` : (societe_id, formulaire, periode_du, periode_au) où `statut IN ('en_preparation', 'preparee', 'a_accorder', 'question', 'accordee', 'transmise', 'rejetee')`
- Clé : (societe_id, remplace_id, formulaire, periode_du, periode_au) → declarations_fiscales (societe_id, id, formulaire, periode_du, periode_au)
- Clé : (societe_id, telereglement_1_compte_id, telereglement_1_fin) → comptes_paiement_impots (societe_id, id, iban_fin)
- Clé : (societe_id, telereglement_2_compte_id, telereglement_2_fin) → comptes_paiement_impots (societe_id, id, iban_fin)
- Clé : (societe_id, telereglement_3_compte_id, telereglement_3_fin) → comptes_paiement_impots (societe_id, id, iban_fin)
- Contrôle : `declarations_fiscales_mois_entiers` : `periode_du < periode_au AND EXTRACT(day FROM periode_du) = 1 AND EXTRACT(day FROM periode_au + 1) = 1` — une période va du premier jour d'un mois au dernier jour d'un mois
- Contrôle : `declarations_fiscales_trimestre_du_guichet` : `formulaire <> 'oss' OR (EXTRACT(month FROM periode_du) IN (1, 4, 7, 10) AND periode_au = (periode_du + INTERVAL '3 months')::date - 1)` — le guichet unique se déclare par trimestre civil
- Contrôle : `declarations_fiscales_guichet_jamais_transmis` : `formulaire <> 'oss' OR (statut IN ('en_preparation', 'notee', 'remplacee') AND depot IN ('initial', 'nouvelle_note'))` — PILIQI ne transmet jamais la déclaration du guichet unique
- Contrôle : `declarations_fiscales_montants_du_formulaire` : `CASE WHEN formulaire = 'oss' THEN num_nonnulls(ligne_22, ligne_26, ligne_27, total_a_payer) = 0 AND (statut = 'en_preparation' OR num_nonnulls(montant_du, numero_reference) = 2) ELSE numero_reference IS NULL AND (statut = 'en_preparation' OR num_nonnulls(ligne_26, ligne_27, montant_du) = 3) END` — hors de la préparation, les montants sont là
- Contrôle : `declarations_fiscales_en_euros` : `formulaire = 'oss' OR (COALESCE(ligne_22, 0) % 100 = 0 AND COALESCE(ligne_26, 0) % 100 = 0 AND COALESCE(ligne_27, 0) % 100 = 0 AND COALESCE(montant_du, 0) % 100 = 0 AND COALESCE(total_a_payer, 0) % 100 = 0)` — la CA3 se dépose en euros entiers
- Contrôle : `declarations_fiscales_credit_ou_dette` : `COALESCE(montant_du, 0) = 0 OR COALESCE(ligne_26, 0) + COALESCE(ligne_27, 0) = 0` — une même déclaration n'a pas une TVA due et un crédit
- Contrôle : `declarations_fiscales_remplacement_lie` : `(depot = 'initial') = (remplace_id IS NULL) AND (depot = 'nouvelle_note') = (motif IS NOT NULL)` — une nouvelle note a son motif
- Contrôle : `declarations_fiscales_envoi_entier` : `(envoyee_le IS NULL) = (envoyee_par_nom IS NULL) AND (statut NOT IN ('a_accorder', 'question', 'accordee', 'transmise', 'acceptee') OR envoyee_le IS NOT NULL)`
- Contrôle : `declarations_fiscales_accord_entier` : `num_nonnulls(accord_le, accord_par_id, accord_par_nom) IN (0, 3) AND (statut NOT IN ('accordee', 'transmise', 'acceptee') OR accord_le IS NOT NULL) AND (statut NOT IN ('en_preparation', 'preparee', 'a_accorder', 'question', 'rejetee') OR accord_le IS NULL)` — rien ne part sans l'accord, qui tombe à un rejet
- Contrôle : `declarations_fiscales_question_posee` : `statut <> 'question' OR question IS NOT NULL`
- Contrôle : `declarations_fiscales_telereglements_entiers` : `num_nonnulls(telereglement_1_compte_id, telereglement_1_fin, telereglement_1_montant) IN (0, 3) AND num_nonnulls(telereglement_2_compte_id, telereglement_2_fin, telereglement_2_montant) IN (0, 3) AND num_nonnulls(telereglement_3_compte_id, telereglement_3_fin, telereglement_3_montant) IN (0, 3) AND (telereglement_2_compte_id IS NULL OR (telereglement_1_compte_id IS NOT NULL AND telereglement_2_compte_id <> telereglement_1_compte_id)) AND (telereglement_3_compte_id IS NULL OR (telereglement_2_compte_id IS NOT NULL AND telereglement_3_compte_id NOT IN (telereglement_1_compte_id, telereglement_2_compte_id)))` — un à trois télérèglements, chacun sur son compte
- Contrôle : `declarations_fiscales_telereglements_dans_l_accord` : `telereglement_1_compte_id IS NULL OR (accord_le IS NOT NULL AND statut <> 'notee' AND formulaire <> 'oss')` — ils se choisissent dans l'accord et tombent avec lui ; une déclaration notée se paie hors de PILIQI
- Contrôle : `declarations_fiscales_telereglements_au_plus_le_du` : `COALESCE(telereglement_1_montant, 0) + COALESCE(telereglement_2_montant, 0) + COALESCE(telereglement_3_montant, 0) <= COALESCE(total_a_payer, montant_du, 0)` — le reste est à payer par la société
- Contrôle : `declarations_fiscales_transmise_avec_son_paiement` : `statut NOT IN ('transmise', 'acceptee') OR depot = 'rectificatif' OR COALESCE(total_a_payer, montant_du, 0) = 0 OR telereglement_1_compte_id IS NOT NULL` — une TVA due part avec son télérèglement ; une rectificative peut n'en ajouter aucun
- Contrôle : `declarations_fiscales_transmission_entiere` : `num_nonnulls(transmise_le, partenaire_edi, mandat_nom, mandat_qualite) IN (0, 4) AND (statut NOT IN ('transmise', 'acceptee') OR transmise_le IS NOT NULL)` — la page nomme le partenaire EDI et le signataire
- Contrôle : `declarations_fiscales_rejet_entier` : `(rejetee_le IS NULL) = (motif_rejet IS NULL) AND (statut <> 'rejetee' OR rejetee_le IS NOT NULL)`
- Contrôle : `declarations_fiscales_depot_prouve` : `statut NOT IN ('acceptee', 'notee', 'remplacee') OR (depose_le IS NOT NULL AND piece_nom IS NOT NULL)` — une période déclarée a sa date de dépôt et son accusé
- Contrôle : `declarations_fiscales_piece_entiere` : `num_nonnulls(piece_nom, piece_type, piece_taille, piece_empreinte, piece_chemin, piece_analysee_le) IN (0, 6)`
- Contrôle : `declarations_fiscales_compte_rendu_du_partenaire` : `piece_type IS NULL OR piece_type NOT IN ('texte', 'xml') OR transmise_le IS NOT NULL` — un fichier déposé par une personne est un PDF ou une image
- Contrôle : `declarations_fiscales_attestation_du_guichet` : `formulaire <> 'oss' OR piece_type IS NULL OR piece_type = 'pdf'` — l'attestation de dépôt du guichet unique est un PDF
- Contrôle : `declarations_fiscales_piece_empreinte_lisible` : `piece_empreinte IS NULL OR piece_empreinte ~ '^[0-9a-f]{64}$'`
- Sans chevauchement : (societe_id, formulaire) de periode_du à periode_au où `statut IN ('acceptee', 'notee')` — un jour n'est déclaré que par une période
- Index : (societe_id, formulaire, periode_au DESC, id DESC) — pages « TVA » et « Guichet unique (OSS) », périodes et leurs versions, et dernière ligne 27
- Index : (societe_id, statut, periode_au) où `statut IN ('en_preparation', 'preparee', 'a_accorder', 'question', 'accordee', 'transmise', 'rejetee')` — « À faire » des déclarations qui attendent un geste
- Figé : toujours : formulaire, periode_du, periode_au, remplace_id — une version garde sa période
- Figé : quand `statut <> 'en_preparation'` : ligne_22, ligne_26, ligne_27, montant_du, total_a_payer, numero_reference — une déclaration préparée fige ses montants ; un recalcul la remet d'abord en préparation
- Figé : quand `statut IN ('acceptee', 'notee', 'remplacee')` : depot, motif, envoyee_le, envoyee_par_nom, question, accord_le, accord_par_id, accord_par_nom, telereglement_1_compte_id, telereglement_1_fin, telereglement_1_montant, telereglement_2_compte_id, telereglement_2_fin, telereglement_2_montant, telereglement_3_compte_id, telereglement_3_fin, telereglement_3_montant, transmise_le, partenaire_edi, mandat_nom, mandat_qualite, rejetee_le, motif_rejet, depose_le, piece_nom, piece_type, piece_taille, piece_empreinte, piece_chemin, piece_analysee_le, lien_id, cabinet_id, saisie_par_id, saisie_par_cabinet_id, saisie_par_nom — un dépôt ne change plus ; seul son état passe à remplacée
- Déclencheur : `declarations_fiscales_20_etapes_du_circuit` : refuse un changement d'état hors du circuit : en préparation, préparée, à accorder, question ou accordée, transmise, puis acceptée ou rejetée ; ou notée, depuis la préparation, préparée ou accordée ; acceptée ou notée, remplacée ; un rejet ou un recalcul la rend préparée ou en préparation, le retrait d'un compte de paiement choisi la rend à accorder ; refuse une télétransmission par un autre que le cabinet lié
- Déclencheur : `declarations_fiscales_20_accord_du_proprietaire` : refuse un accord ou une question d'un autre compte que le propriétaire actif de la société, un accord sans télérèglement quand le cabinet lié doit télétransmettre une TVA à payer, hors une rectificative, et un télérèglement posé ou changé hors de cet accord, sauf pour le vider quand l'accord tombe
- Déclencheur : `declarations_fiscales_20_compte_en_service` : refuse un accord et une télétransmission dont un télérèglement vise un compte de paiement retiré
- Déclencheur : `declarations_fiscales_20_remplace_une_deposee` : refuse un remplacement, une rectificative ou une nouvelle note qui ne vise pas la déclaration acceptée ou notée de la période, et marque celle-ci remplacée quand la nouvelle devient acceptée ou notée
- Déclencheur : `declarations_fiscales_20_societe_au_regime` : refuse une CA3 hors du réel normal, une déclaration annuelle hors du régime simplifié agricole, une déclaration du guichet unique d'un trimestre sans inscription notée, et tout geste sur une déclaration d'une société suspendue, résiliée, révoquée ou close, ou membre d'un assujetti unique, hors l'accusé ou le rejet d'une déclaration déjà transmise
