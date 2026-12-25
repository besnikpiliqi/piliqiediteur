# factures_editeur

- Niveau : Société
- Partie : editeur/abonnements
- Reprend : nouvelle
- Rôle : chaque facture et chaque avoir que PILIQI émet à une société : premier mois ou année payés en s'abonnant, abonnement du mois ou de l'année, hausse en cours d'année, factures au-delà, commissions des paiements en ligne ; une pièce émise ne change plus et se corrige par un avoir.
- Règles : inscription-et-verification.md:88-93, abonnements.md:42-55, abonnements.md:58-63, abonnements.md:68-70, abonnements.md:91-96, abonnements-formules.md:48-52, commission-paiement-en-ligne.md:23-25, commission-paiement-en-ligne.md:30, commission-paiement-en-ligne.md:36, administration-de-l-editeur.md:97, vitesse-et-tables-de-totaux.md:92, vitesse-et-tables-de-totaux.md:93, tables-de-la-base.md:91-93, conservation-et-effacements.md:48
- Droits : ajouter, modifier (abonnement_id, du, au, reste_du, envoyee_le, debits_demandes, debit_refuse_le, pdf_chemin, pdf_empreinte, transmission, reference_plateforme, deposee_le, statut_plateforme, statut_plateforme_le)
- Lecture : hors établissement
- Formulaire : aucune
- Conservation : dix ans après la fin de l'exercice de l'éditeur où elle est émise, même après « Effacer maintenant »

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| abonnement_id | → abonnements | oui | — | abonnement qu'elle facture ; pour les commissions, le dernier de la société ; vide pour le premier paiement, ou l'avoir qui le rend, tant que le code n'est pas saisi |
| sorte | liste(premier_mois, mois, annee, hausse, au_dela, commissions, commissions_complement, avoir, avoir_commissions) | non | — | premier mois payé en s'abonnant, abonnement du mois, de l'année payée d'avance, hausse en cours d'année, factures au-delà du nombre de l'année, commissions du mois, commissions trouvées après leur facture, avoir, avoir de commissions que l'éditeur a remboursées |
| facture_corrigee_id | → factures_editeur | oui | — | facture que corrige un avoir |
| suspension_id | → suspensions_societe | oui | — | suspension sans faute dont un avoir rend les jours payés à l'année |
| numero | texte(23,30) | non | — | code de la série de la société, tiret, numéro d'au moins six chiffres |
| emise_le | jour | non | — | jour de l'émission, au calendrier de Paris |
| du | jour | oui | — | premier jour de la période facturée ; vide pour un avoir, qui a celle de sa facture, et pour le premier paiement jusqu'à la saisie du code |
| au | jour | oui | — | dernier jour de cette période |
| client_denomination | texte(1,200) | non | — | dénomination de la société à l'émission |
| client_siren | texte(9,9) | non | — | son SIREN |
| client_adresse | texte(1,255) | non | — | voie de son siège |
| client_complement_adresse | texte(1,255) | oui | — | complément de cette adresse |
| client_code_postal | texte(1,10) | non | — | code postal du siège |
| client_ville | texte(1,100) | non | — | ville du siège |
| client_numero_tva | texte(13,13) | oui | — | son numéro de TVA intracommunautaire |
| total_ht | centimes(-99999999999,99999999999) | non | — | somme des HT de ses lignes, négative pour un avoir |
| total_tva | centimes(-99999999999,99999999999) | non | — | somme des TVA de ses lignes |
| total_ttc | calculé centimes : `total_ht + total_tva` | non | — | TTC ; pour les commissions, ce que Stripe a retenu |
| echeance_le | jour | oui | — | échéance d'une facture, jour du prélèvement ou du débit ; pour les commissions, jour de la dernière retenue ; vide pour un avoir |
| moyen_paiement_id | → moyens_paiement_abonnement | oui | — | moyen actif à l'émission, imprimé masqué ; vide : la société règle par virement ou par « Régler maintenant » |
| envoyee_le | instant | oui | — | envoi de l'e-mail qui porte la facture et vaut notification du prélèvement |
| reste_du | centimes(-99999999999,99999999999) | non | — | reste à payer d'une facture, négatif de l'excédent encore à imputer ou à rembourser quand un paiement confirmé dépasse ce qui restait dû, ou crédit d'un avoir ni imputé ni remboursé ; écrit dans la transaction de chaque mouvement de paiements_factures_editeur |
| debits_demandes | petit(0,2) | non | 0 | débits demandés au prestataire : un à l'échéance, un second sept jours après pour une carte refusée |
| debit_refuse_le | instant | oui | — | refus du dernier débit demandé, dit par la notification signée |
| pdf_chemin | texte(1,255) | oui | — | PDF dans le stockage de l'éditeur, fait à l'émission |
| pdf_empreinte | texte(64,64) | oui | — | empreinte SHA-256 de ce PDF |
| transmission | liste(a_deposer, deposee, rejetee, pdf_seul) | non | a_deposer | dépôt sur la plateforme agréée de l'éditeur ; PDF seul pour une société sans établissement dans un territoire de la TVA |
| reference_plateforme | texte(1,100) | oui | — | référence du dépôt |
| deposee_le | instant | oui | — | instant du dépôt |
| statut_plateforme | texte(1,60) | oui | — | dernier statut reçu de la plateforme |
| statut_plateforme_le | instant | oui | — | instant de ce statut |

- Unique : (societe_id, numero)
- Unique : `factures_editeur_une_par_periode` : (societe_id, sorte, du) où `sorte IN ('mois', 'annee', 'au_dela', 'commissions')`
- Unique : `factures_editeur_un_premier_mois` : (societe_id) où `sorte = 'premier_mois'`
- Unique : `factures_editeur_un_premier_paiement` : (societe_id) où `abonnement_id IS NULL AND sorte IN ('premier_mois', 'annee')`
- Unique : `factures_editeur_un_avoir_par_suspension` : (societe_id, suspension_id, facture_corrigee_id) où `suspension_id IS NOT NULL`
- Contrôle : `factures_editeur_avoir_de_sa_facture` : `(facture_corrigee_id IS NOT NULL) = (sorte IN ('avoir', 'avoir_commissions')) AND (suspension_id IS NULL OR sorte = 'avoir')` — un avoir cite sa facture
- Contrôle : `factures_editeur_periode` : `CASE WHEN sorte IN ('avoir', 'avoir_commissions') THEN num_nonnulls(du, au) = 0 WHEN sorte = 'premier_mois' THEN num_nonnulls(du, au) = 0 OR (num_nonnulls(du, au) = 2 AND au - du BETWEEN 27 AND 30) WHEN sorte = 'annee' THEN num_nonnulls(du, au) = 0 OR (num_nonnulls(du, au) = 2 AND au - du BETWEEN 364 AND 365) WHEN sorte = 'hausse' THEN num_nonnulls(du, au) = 2 AND au >= du ELSE num_nonnulls(du, au) = 2 AND extract(day FROM du) = 1 AND au = (du + interval '1 month' - interval '1 day')::date END` — le premier mois, un mois civil entier, une année, ou les jours qui en restent
- Contrôle : `factures_editeur_premier_paiement_sans_abonnement` : `CASE WHEN sorte IN ('premier_mois', 'annee') THEN (abonnement_id IS NULL) = (du IS NULL) ELSE abonnement_id IS NOT NULL OR sorte = 'avoir' END` — le premier paiement prend son abonnement et sa période à la saisie du code
- Contrôle : `factures_editeur_numero_forme` : `numero ~ '^[2-9A-HJ-NP-Z]{16}-[0-9]{6,}$'`
- Contrôle : `factures_editeur_siren_forme` : `client_siren ~ '^[0-9]{9}$'`
- Contrôle : `factures_editeur_signe` : `CASE WHEN sorte IN ('avoir', 'avoir_commissions') THEN total_ht <= 0 AND total_tva <= 0 AND total_ht + total_tva < 0 ELSE total_ht >= 0 AND total_tva >= 0 END` — seul un avoir est négatif
- Contrôle : `factures_editeur_reste_du_borne` : `reste_du <= abs(total_ht + total_tva) AND (reste_du >= 0 OR sorte IN ('premier_mois', 'mois', 'annee', 'hausse', 'au_dela')) AND (reste_du = 0 OR sorte NOT IN ('commissions', 'commissions_complement', 'avoir_commissions'))` — les commissions naissent payées, leur avoir déjà remboursé
- Contrôle : `factures_editeur_echeance` : `CASE WHEN sorte IN ('avoir', 'avoir_commissions') THEN echeance_le IS NULL WHEN sorte IN ('commissions', 'commissions_complement') THEN echeance_le IS NOT NULL AND echeance_le <= emise_le WHEN sorte = 'premier_mois' THEN echeance_le IS NOT NULL AND echeance_le = emise_le ELSE echeance_le IS NOT NULL AND (echeance_le BETWEEN emise_le + 14 AND emise_le + 60 OR (sorte = 'annee' AND echeance_le = emise_le)) END` — le premier paiement est reçu à l'émission ; ailleurs, quatorze jours au moins, soixante au plus
- Contrôle : `factures_editeur_debit` : `(debits_demandes = 0 AND moyen_paiement_id IS NULL OR sorte IN ('premier_mois', 'mois', 'annee', 'hausse', 'au_dela')) AND (debit_refuse_le IS NULL OR debits_demandes > 0)` — seule une facture d'abonnement se prélève
- Contrôle : `factures_editeur_pdf_entier` : `(pdf_chemin IS NULL) = (pdf_empreinte IS NULL) AND (pdf_empreinte IS NULL OR pdf_empreinte ~ '^[0-9a-f]{64}$')` — un PDF a son empreinte
- Contrôle : `factures_editeur_transmission_coherente` : `CASE transmission WHEN 'deposee' THEN num_nonnulls(reference_plateforme, deposee_le) = 2 WHEN 'pdf_seul' THEN num_nonnulls(reference_plateforme, deposee_le, statut_plateforme) = 0 ELSE true END AND (statut_plateforme IS NULL) = (statut_plateforme_le IS NULL)` — un dépôt a sa référence
- Index : (societe_id, emise_le DESC, id DESC) — « Factures de PILIQI » d'une société, 25 par page
- Index : (societe_id) où `reste_du > 0` — reste dû, crédit à imputer, bandeau et « À faire »
- Index : (echeance_le) où `reste_du > 0 AND echeance_le IS NOT NULL` — tâche quotidienne des débits, des relances et de la suspension pour impayé
- Index : (au) où `sorte = 'annee'` — tâche qui renouvelle une année payée et l'annonce un mois avant
- Index : (emise_le DESC, id DESC) — « Factures de PILIQI » de l'espace de l'éditeur
- Index : (id) où `transmission IN ('a_deposer', 'rejetee')` — tâche du dépôt sur la plateforme et pièces rejetées
- Index : (uuid) — facture que nomme une notification du prestataire, lue par sa fonction avant tout contexte
- Figé : quand `abonnement_id IS NOT NULL` : abonnement_id, du, au — la saisie du code les donne une seule fois au premier paiement
- Figé : toujours : sorte, facture_corrigee_id, suspension_id, numero, emise_le, client_denomination, client_siren, client_adresse, client_complement_adresse, client_code_postal, client_ville, client_numero_tva, total_ht, total_tva, echeance_le, moyen_paiement_id — une pièce émise ne change plus
- Figé : quand `envoyee_le IS NOT NULL` : envoyee_le
- Figé : quand `pdf_empreinte IS NOT NULL` : pdf_chemin, pdf_empreinte — le PDF ne se remplace pas
- Déclencheur : `factures_editeur_20_numero_de_sa_serie` : refuse un numéro qui n'est pas le code de la série de la société suivi de son dernier numéro
- Déclencheur : `factures_editeur_20_societe_facturable` : refuse à une société jamais validée toute autre pièce que son premier mois ou son année payés en s'abonnant et l'avoir qui les rend, et à un cabinet toute autre pièce que ses commissions et leurs avoirs
- Déclencheur : `factures_editeur_20_avoir_dans_sa_facture` : refuse un avoir d'un avoir, un avoir de commissions d'une autre facture que celles des commissions et l'inverse, et des avoirs qui dépassent ensemble, à un taux, ce que leur facture porte
- Déclencheur : `factures_editeur_20_totaux_de_ses_lignes` : différé à la fin de la transaction, refuse une pièce sans ligne, ou dont les totaux ne sont pas la somme de ses lignes
- Déclencheur : `factures_editeur_20_reste_du_juste` : différé à la fin de la transaction, refuse un reste dû qui n'est pas le total de la facture moins ses paiements et les crédits imputés sur elle, plus ses retours et ce qui est imputé ailleurs ou remboursé de son excédent, et un crédit qui n'est pas le total de l'avoir moins ce qui en est imputé et remboursé
