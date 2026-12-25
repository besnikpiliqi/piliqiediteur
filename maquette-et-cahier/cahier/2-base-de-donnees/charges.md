# charges

- Niveau : Société et établissement
- Partie : societe/charges
- Reprend : `database/migrations/2026_10_15_100002_create_charges_table.php`
- Rôle : une charge de toute la société ou d'un établissement, note de frais et trajet compris, avec son avoir et son extourne ; ceux-ci portent leurs montants en négatif.
- Règles : charges-et-tva.md:14-22,24-28,31-54,56-59,75-79,84-93, prorata-et-credit-de-tva.md:17,20, comptabilite.md:49,50, comptabilite-cloture-banque-et-tresorerie.md:36,50, facture-electronique.md:45-47, territoires-et-ventes-hors-de-france.md:33,34, tva-exigible-et-regimes.md:21,24, vitesse-et-tables-de-totaux.md:40,50,54, isolation-cabinets.md:33, tables-de-la-base-suite.md:27, demandes-repetees.md:29, conservation-et-effacements.md:46
- Droits : ajouter, modifier (etat, type, type_de_la_societe_id, objet, fournisseur, fournisseur_id, fournisseur_siren, numero_piece, date_piece, date_paiement, date_livraison, mois_tva, mois_tva_fixe, option_debits, autoliquidation, note, total_ht, total_tva, total_ttc, total_tva_deductible, tgca_ht, tgca_taxe, traitee_par_id, traitee_lien_id, traitee_cabinet_id, traitee_par_cabinet_id, traitee_par_nom, traitee_le, motif_renvoi), supprimer — l'établissement ne se change que par la fonction de la base `changer_l_etablissement_d_une_charge`, appelée dans l'espace de la société par qui peut écrire dans l'ancien et dans le nouveau : elle change, dans une seule commande, la charge, ses lignes, ses fichiers, son trajet et ses envois en contrôle, dont les clés se contrôlent à la fin de cette commande ; elle refuse une charge validée, un avoir, une charge née d'une facture électronique reçue, un établissement hors des territoires de la TVA tant qu'une ligne porte un taux, et un établissement hors de Saint-Martin tant que la charge garde le HT et la taxe de sa pièce
- Formulaire : type, type_de_la_societe_id, objet, fournisseur, fournisseur_id, numero_piece, date_piece, date_paiement, date_livraison, mois_tva, option_debits, autoliquidation, note, total_ttc, tgca_ht, tgca_taxe, motif_correction, motif_renvoi
- Conservation : dix ans, sans effacement ; une charge qui n'est pas validée se supprime, avec ses lignes, son trajet et ses fichiers
- Auteurs : deposee_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| portee | calculé grand : `coalesce(etablissement_id, 0)` | non | — | établissement de la charge, ou 0 pour « Toute la société » : ses lignes, ses fichiers, son trajet, ses envois en contrôle et ses avoirs la portent par leur clé |
| nature | liste(charge, avoir, extourne) | non | charge | charge, avoir d'un fournisseur sur une charge validée, ou extourne que crée « Corriger » |
| avoir_de_id | → charges | oui | — | charge validée que l'avoir réduit ; l'extourne d'un avoir la reprend |
| corrige_id | → charges | oui | — | charge ou avoir validé que « Corriger » a repris, sur l'extourne et sur la charge nouvelle |
| motif_correction | texte(1,500) | oui | — | motif de la correction |
| etat | liste(piece_sans_chiffres, a_valider, renvoyee, validee) | non | a_valider | état |
| note_de_frais_de_id | → users | oui | — | compte de la société dont c'est la note de frais ou le trajet ; vide pour toute autre charge |
| objet | texte(1,255) | oui | — | objet d'une note de frais |
| facture_de_piliqi | booléen | non | false | née d'une facture de PILIQI : sa pièce ne se lit que par qui voit tous les établissements de la société |
| type | liste(matieres_premieres, autres_approvisionnements, sous_traitance, fournitures, electricite, gaz, eau, carburant, loyer, location_materiel, location_vehicule_tourisme, entretien_reparations, entretien_vehicule_tourisme, assurances, formation, honoraires, publicite, cadeaux, transport_marchandises, repas_receptions, transport_personnes, indemnites_kilometriques, hebergement, telephone_internet, frais_bancaires, autres, impots_taxes, abonnements_logiciels) | oui | — | type de PILIQI, qui donne le compte à la date de la pièce ; vide tant que personne ne l'a choisi |
| type_de_la_societe_id | → types_de_charge_de_la_societe | oui | — | type de la société qui le précise |
| fournisseur | texte(1,120) | oui | — | nom du fournisseur, écrit librement ou copié de sa fiche |
| fournisseur_cle | clé(fournisseur) | oui | — | ce nom sans casse ni accents |
| fournisseur_id | → fournisseurs | oui | — | fiche du fournisseur |
| fournisseur_siren | texte(9,9) | oui | — | SIREN du fournisseur, copié de sa fiche ou de la facture reçue |
| numero_piece | texte(1,60) | oui | — | numéro de la pièce |
| numero_piece_cle | compacte(numero_piece) | oui | — | ce numéro, lettres et chiffres seuls |
| date_piece | jour | non | — | date de la pièce ou du trajet ; jour du dépôt tant qu'une pièce n'a pas ses chiffres |
| date_paiement | jour | oui | — | date du paiement, passée ou prévue |
| date_livraison | jour | oui | — | date de la livraison d'un bien expédié d'un autre pays de l'Union |
| mois_tva | jour | non | — | premier jour du mois de TVA, proposé puis fixé par qui valide |
| mois_tva_fixe | booléen | non | false | quelqu'un a changé le mois proposé : il ne suit plus les dates |
| option_debits | booléen | non | false | « Fournisseur qui a opté pour les débits » |
| autoliquidation | liste(service_hors_france, bien_union, non_etabli_en_france, sous_traitance_travaux) | oui | — | cas d'autoliquidation ; vide sans elle |
| note | texte(1,2000) | oui | — | note libre |
| total_ht | centimes(-99999999999,99999999999) | non | 0 | somme du HT des lignes ; pour une note de frais sans ligne, son TTC |
| total_tva | centimes(-99999999999,99999999999) | non | 0 | somme de la TVA que facturent les lignes |
| total_ttc | centimes(-99999999999,99999999999) | non | 0 | somme du TTC des lignes ; pour une note de frais sans ligne, le montant saisi ; pour un trajet, son montant, calculé à la validation |
| total_tva_deductible | centimes(-99999999999,99999999999) | non | 0 | somme de la TVA déductible des lignes |
| tgca_ht | centimes(-99999999999,99999999999) | oui | — | HT de la pièce d'une charge d'un établissement de Saint-Martin, pour le seul état de la TGCA |
| tgca_taxe | centimes(-99999999999,99999999999) | oui | — | taxe de cette pièce, pour le même état |
| deposee_par_nom | texte(1,500) | non | — | nom de qui l'a déposée, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |
| traitee_par_id | → users | oui | — | compte de la société qui l'a validée ou renvoyée : son propriétaire, ou l'expert-comptable déclaré, avec sa déclaration |
| traitee_lien_id | → liens_cabinet | oui | — | lien ou déclaration du comptable qui l'a validée ou renvoyée ; vide pour le propriétaire |
| traitee_cabinet_id | grand | oui | — | cabinet de ce lien |
| traitee_par_cabinet_id | grand | oui | — | compte du cabinet qui l'a validée ou renvoyée |
| traitee_par_nom | texte(1,500) | oui | — | nom de qui l'a validée ou renvoyée, écrit de même |
| traitee_le | instant | oui | — | instant de la validation ou du renvoi |
| motif_renvoi | texte(1,1000) | oui | — | mot du comptable qui la renvoie |

- Unique : `charges_une_extourne` : (societe_id, corrige_id) où `nature = 'extourne'`
- Unique : `charges_une_charge_nouvelle` : (societe_id, corrige_id) où `nature <> 'extourne' AND corrige_id IS NOT NULL`
- Clé : (societe_id, type, type_de_la_societe_id) → types_de_charge_de_la_societe (societe_id, type_piliqi, id)
- Clé : (societe_id, avoir_de_id, portee) → charges (societe_id, id, portee) — un avoir est de l'établissement de sa charge, ou comme elle de « Toute la société »
- Clé : (societe_id, traitee_lien_id) → liens_cabinet (societe_id, id)
- Clé : (societe_id, traitee_lien_id, traitee_cabinet_id) → liens_cabinet (societe_id, id, cabinet_id)
- Clé : (traitee_cabinet_id, traitee_par_cabinet_id) → users (societe_id, id)
- Contrôle : `charges_liens_de_la_nature` : `CASE nature WHEN 'charge' THEN avoir_de_id IS NULL WHEN 'avoir' THEN avoir_de_id IS NOT NULL ELSE corrige_id IS NOT NULL END AND (corrige_id IS NULL) = (motif_correction IS NULL) AND (corrige_id IS NULL OR corrige_id <> id) AND (avoir_de_id IS NULL OR avoir_de_id <> id)` — un avoir a sa charge, une correction son motif
- Contrôle : `charges_signe_des_montants` : `CASE nature WHEN 'charge' THEN least(total_ht, total_tva, total_ttc, total_tva_deductible, tgca_ht, tgca_taxe) >= 0 WHEN 'avoir' THEN greatest(total_ht, total_tva, total_ttc, total_tva_deductible, tgca_ht, tgca_taxe) <= 0 ELSE true END` — un avoir compte en moins ; une extourne prend le signe contraire de ce qu'elle annule
- Contrôle : `charges_totaux` : `total_ttc = total_ht + total_tva`
- Contrôle : `charges_type_choisi` : `type IS NOT NULL OR (type_de_la_societe_id IS NULL AND (etat IN ('piece_sans_chiffres', 'renvoyee') OR (etat = 'a_valider' AND note_de_frais_de_id IS NOT NULL)))` — seules une pièce sans chiffres et une note de frais attendent leur type
- Contrôle : `charges_piece_sans_chiffres` : `etat <> 'piece_sans_chiffres' OR (nature <> 'extourne' AND total_ttc = 0 AND note_de_frais_de_id IS NULL)`
- Contrôle : `charges_note_de_frais` : `CASE WHEN note_de_frais_de_id IS NULL THEN objet IS NULL AND type IS DISTINCT FROM 'indemnites_kilometriques' ELSE objet IS NOT NULL OR type IS NOT DISTINCT FROM 'indemnites_kilometriques' END` — une note a son objet, un trajet a son compte
- Contrôle : `charges_trajet_sans_tva` : `type IS DISTINCT FROM 'indemnites_kilometriques' OR (total_tva = 0 AND total_tva_deductible = 0 AND autoliquidation IS NULL)`
- Contrôle : `charges_mois_tva_premier_jour` : `extract(day FROM mois_tva) = 1`
- Contrôle : `charges_livraison_d_un_bien_de_l_union` : `(date_livraison IS NOT NULL) = (autoliquidation IS NOT DISTINCT FROM 'bien_union')`
- Contrôle : `charges_tgca_de_la_piece` : `num_nonnulls(tgca_ht, tgca_taxe) IN (0, 2) AND (tgca_ht IS NULL OR (etablissement_id IS NOT NULL AND total_tva = 0 AND autoliquidation IS NULL))`
- Contrôle : `charges_fournisseur_nomme` : `(fournisseur IS NOT NULL OR num_nonnulls(fournisseur_id, fournisseur_siren) = 0) AND (fournisseur_siren IS NULL OR fournisseur_siren ~ '^[0-9]{9}$')`
- Contrôle : `charges_traitee_entiere` : `(etat IN ('validee', 'renvoyee')) = (traitee_le IS NOT NULL) AND (traitee_le IS NULL) = (traitee_par_nom IS NULL) AND num_nonnulls(traitee_par_id, traitee_par_cabinet_id) = CASE WHEN traitee_le IS NULL THEN 0 ELSE 1 END AND (etat = 'renvoyee') = (motif_renvoi IS NOT NULL)` — une validation et un renvoi ont leur auteur et leur instant, un renvoi son mot
- Contrôle : `charges_traitee_cabinet_exige` : `(traitee_par_cabinet_id IS NULL) = (traitee_cabinet_id IS NULL) AND (traitee_cabinet_id IS NULL OR traitee_lien_id IS NOT NULL) AND (traitee_le IS NOT NULL OR traitee_lien_id IS NULL)`
- Index : (societe_id, mois_tva, type, date_piece, id) — page des charges de la société : totaux de l'année, tableau « type de charge × mois », liste du mois ; TVA d'une période
- Index : (societe_id, etablissement_id, mois_tva, type, date_piece, id) — les mêmes pour un établissement, et dans son panneau
- Index : (societe_id, etat, etablissement_id, id) où `etat <> 'validee'` — « N charges à valider », « N charges renvoyées par votre comptable », colonne « Charges » du cabinet, et leurs listes
- Index : (societe_id, fournisseur_cle, numero_piece_cle) où `fournisseur IS NOT NULL AND numero_piece IS NOT NULL` — refus d'une seconde charge du même fournisseur et du même numéro
- Index : (societe_id, fournisseur_cle, mois_tva, total_ttc) où `fournisseur IS NOT NULL AND numero_piece IS NULL` — confirmation d'une charge sans numéro du même mois et du même TTC
- Index : (societe_id, fournisseur_id, numero_piece_cle) où `fournisseur_id IS NOT NULL` — paire d'une charge et d'une facture d'achat du même numéro, carte « Achats à vérifier »
- Index : (societe_id, fournisseur_id, traitee_le DESC) où `etat = 'validee' AND nature = 'charge' AND fournisseur_id IS NOT NULL` — type prérempli d'une facture reçue, par la fiche du fournisseur
- Index : (societe_id, fournisseur_siren, traitee_le DESC) où `etat = 'validee' AND nature = 'charge' AND fournisseur_siren IS NOT NULL` — type prérempli d'une facture reçue, à défaut par le SIREN
- Index : (societe_id, note_de_frais_de_id, date_piece DESC, id DESC) où `note_de_frais_de_id IS NOT NULL` — « Mes notes de frais »
- Index : (societe_id, date_piece, id) — documents d'une période à télécharger, et leur nombre
- Index : (societe_id, traitee_le) où `etat = 'validee'` — charges validées après la déclaration de leur mois, comptées sur la déclaration en cours
- Index : (societe_id, total_ttc, date_piece) où `etat = 'validee'` — rapprochement proposé d'une opération de banque
- Index : (societe_id, date_paiement, id) où `date_paiement IS NOT NULL` — « Semaines à venir » de la trésorerie
- Figé : toujours : nature, avoir_de_id, corrige_id, motif_correction, note_de_frais_de_id, facture_de_piliqi, lien_id, cabinet_id, deposee_par_id, deposee_par_cabinet_id, deposee_par_nom
- Figé : quand `etat = 'validee'` : toute la ligne — une charge validée ne se modifie ni ne s'efface jamais
- Déclencheur : `charges_20_validation_permise` : refuse la validation ou le renvoi par un compte qui ne valide pas les charges de la société, la validation par le propriétaire quand un comptable les valide, et toute validation dans une société qui n'est pas active
- Déclencheur : `charges_20_complete_pour_valider` : refuse de valider, hors une extourne, une charge sans fichier gardé, dont un fichier est encore en contrôle, dont une ligne n'a pas sa nature, un cadeau son bénéficiaire et sa nature d'article, ou une ligne mixte son prorata, ou un trajet dont le véhicule n'a pas sa carte grise
- Déclencheur : `charges_20_facture_recue` : refuse de valider une charge dont la facture électronique reçue est refusée ou en litige
- Déclencheur : `charges_20_correction_permise` : sous le verrou de la charge visée, refuse un avoir hors d'une charge validée, ou au-delà de ce qui en reste, et une correction hors d'une charge ou d'un avoir validé, d'une extourne, ou d'une charge dont un avoir validé n'est pas extourné
- Déclencheur : `charges_20_depot_permis` : refuse un dépôt par un compte qui n'ajoute pas de charge dans cette portée, par un vendeur toute autre charge que sa note de frais, et tout dépôt dans une société qui n'est pas active
- Déclencheur : `charges_20_type_en_vigueur` : refuse, hors une extourne et un avoir, qui gardent le type de leur charge, un type de PILIQI hors de sa période, et un type archivé de la société posé sur une charge
- Déclencheur : `charges_90_totaux_des_lignes` : différé à la fin de la transaction, refuse une charge dont les totaux ne sont pas les sommes de ses lignes, hors une note de frais encore sans ligne, une charge validée sans ligne, une extourne qui n'est pas l'exact contraire de ce qu'elle annule, dans le même établissement, et, hors une extourne, une charge « Indemnités kilométriques » sans son trajet, ou validée d'un autre montant que celui de son calcul
