### avoirs_fournisseur

- Niveau : Établissement
- Partie : etablissement/avoirs-fournisseur
- Reprend : `database/migrations/2026_10_07_100003_create_avoirs_fournisseur_table.php`
- Rôle : avoir d'un fournisseur sur une facture d'achat validée : il sort du stock ce qui est retourné, ou rend un montant sans retour, et baisse la TVA déductible au mois de la note d'avoir.
- Règles : ACS25,29-33,48-53,107,109,116, PTA22,24,25, LDP53,55,85, TEX21, TDB20, VIT52,62
- Droits : ajouter, modifier (statut, numero, sans_retour, date_retour, motif, note_a_recevoir, numero_fournisseur, date_note, total_ht, total_tva, tva_autoliquidee, total_ttc, tva_a_verifier, piece_manquante, emis_le, emis_par_id), supprimer
- Formulaire : sans_retour, date_retour, motif, note_a_recevoir, numero_fournisseur, date_note
- Conservation : dix ans, sans effacement ; un brouillon se supprime avec ses lignes et ses fichiers

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_achat_id | → factures_achat | non | — | facture d'achat validée, dont il reprend l'identité du fournisseur |
| source | liste(manuel, facture_recue, depot_vente) | non | manuel | saisi à la main, reçu par la plateforme agréée, ou « Créé par le dépôt-vente » |
| avoir_id | → avoirs | oui | — | avoir du client qui annule la vente d'un objet déposé, dont la somme due s'annule |
| statut | liste(brouillon, emis) | non | brouillon | état ; un avoir du dépôt-vente naît brouillon, reçoit ses lignes et s'émet dans la même transaction |
| numero | texte(1,40) | oui | — | numéro de la série des avoirs fournisseur, donné à l'émission |
| sans_retour | booléen | non | false | « Avoir sans retour (rabais, ristourne, escompte) » : ses lignes rendent un montant HT, aucune quantité, et rien ne sort du stock |
| date_retour | jour | non | — | jour du retour, ou date d'un avoir sans retour, jamais à venir, qui date son mouvement de stock |
| motif | texte(1,500) | oui | — | motif du retour, ou de l'avoir sans retour |
| note_a_recevoir | booléen | non | false | « Note d'avoir à recevoir » : le stock rendu est sorti, aucune TVA ne baisse encore |
| numero_fournisseur | texte(1,60) | oui | — | numéro de la note d'avoir du fournisseur, tel que saisi ; son absence avertit sans refuser |
| numero_fournisseur_cle | calculé texte : `lower(btrim(numero_fournisseur))` | oui | — | numéro comparé sans la casse ni les espaces de tête et de fin |
| date_note | jour | oui | — | date de la note d'avoir, jamais à venir ; mois de sa TVA |
| total_ht | centimes(0,99999999999) | non | 0 | HT rendu |
| total_tva | centimes(0,99999999999) | non | 0 | TVA facturée rendue |
| tva_autoliquidee | centimes(0,99999999999) | non | 0 | TVA autoliquidée qui se réduit avec lui |
| total_ttc | centimes(0,99999999999) | non | 0 | total rendu, qui baisse le restant à payer de l'achat |
| tva_a_verifier | booléen | non | false | montants acceptés au-delà de la tolérance |
| piece_manquante | booléen | non | false | « Pièce du fournisseur manquante », posée à l'émission et levée par la première pièce |
| cree_par_id | → users | non | — | compte qui a créé l'avoir |
| emis_le | instant | oui | — | instant de l'émission |
| emis_par_id | → users | oui | — | compte qui l'a émis |

- Unique : (etablissement_id, numero)
- Unique : `avoirs_fournisseur_un_numero_par_achat` : (etablissement_id, facture_achat_id, numero_fournisseur_cle) où `statut = 'emis'`
- Unique : `avoirs_fournisseur_un_par_avoir_du_client` : (etablissement_id, avoir_id, facture_achat_id)
- Contrôle : `avoirs_fournisseur_source_liee` : `(source = 'depot_vente') = (avoir_id IS NOT NULL)`
- Contrôle : `avoirs_fournisseur_emission_complete` : `num_nonnulls(numero, emis_le, emis_par_id) = CASE WHEN statut = 'emis' THEN 3 ELSE 0 END`
- Contrôle : `avoirs_fournisseur_note_recue` : `CASE WHEN note_a_recevoir THEN num_nonnulls(numero_fournisseur, date_note) = 0 ELSE statut = 'brouillon' OR date_note IS NOT NULL END`
- Contrôle : `avoirs_fournisseur_ne_du_depot_vente` : `source <> 'depot_vente' OR (NOT sans_retour AND NOT note_a_recevoir AND NOT piece_manquante AND total_tva = 0)`
- Contrôle : `avoirs_fournisseur_total_rendu` : `total_ttc = total_ht + total_tva AND (total_tva = 0 OR tva_autoliquidee = 0)`
- Index : (etablissement_id, date_retour DESC, id DESC) — liste des avoirs fournisseur, filtre « Période », journal des achats d'un mois et contrôle de chaque nuit des totaux du jour
- Index : (etablissement_id, statut, date_retour DESC, id DESC) — liste, filtre « État »
- Index : (etablissement_id, numero) trigrammes — recherche par numéro
- Index : (etablissement_id, numero_fournisseur_cle) trigrammes — recherche par numéro de la note d'avoir
- Index : (etablissement_id, created_at, id) où `statut = 'brouillon'` — brouillons à émettre et leur compteur, « À faire »
- Index : (etablissement_id, date_retour, id) où `piece_manquante` — « Pièce du fournisseur manquante », filtre et « À faire »
- Index : (etablissement_id, date_retour, id) où `note_a_recevoir AND statut = 'emis'` — « Note d'avoir à recevoir », filtre de la liste
- Index : (societe_id, date_note, id) où `statut = 'emis' AND date_note IS NOT NULL` — TVA d'une période
- Figé : toujours : facture_achat_id, source, avoir_id, cree_par_id
- Figé : quand `statut = 'emis'` : statut, numero, sans_retour, date_retour, motif, emis_le, emis_par_id — un avoir émis ne change plus et ne se supprime pas
- Figé : quand `statut = 'emis' AND NOT note_a_recevoir` : note_a_recevoir, date_note, total_ht, total_tva, tva_autoliquidee, total_ttc, tva_a_verifier — la note d'avoir se note une seule fois
- Figé : quand `statut = 'emis' AND numero_fournisseur IS NOT NULL` : numero_fournisseur
- Déclencheur : `avoirs_fournisseur_20_achat_retournable` : refuse un avoir sur un achat en brouillon ou créé par le livre de police, et un avoir né du dépôt-vente hors d'une facture du dépôt-vente ou une fois le déposant réglé
- Déclencheur : `avoirs_fournisseur_20_emission_permise` : refuse d'émettre un avoir sans ligne, dont un fichier est encore en contrôle, dont une date est à venir ou dont le retour précède l'achat
- Déclencheur : `avoirs_fournisseur_90_totaux_des_lignes` : différé à la fin de la transaction, refuse un avoir émis dont les totaux ne sont pas les sommes de ses lignes et de ses taux, un avoir émis sans retour dont une ligne porte une quantité ou n'a pas de montant HT, un avoir émis avec retour dont une ligne de produit ou d'objet n'a pas sa quantité, et un avoir du dépôt-vente resté en brouillon
