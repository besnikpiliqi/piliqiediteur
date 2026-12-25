# recus_paiement

- Niveau : Établissement
- Partie : etablissement/paiements
- Reprend : `database/migrations/2026_10_04_100000_create_recus_paiement_table.php`
- Rôle : reçu numéroté remis au client pour un paiement, une contre-passation, un remboursement, un acompte ou une indemnité gardée sur un dépôt ; un reçu d'acompte suit aussi ce qui reste à imputer sur la facture finale, et ce qui y redevient dû après un impayé.
- Règles : documents-de-vente.md:32,34,36,106, paiements-et-avoirs.md:42-48,53,55,61,85, hebergement-chantiers-location.md:103,107,109, tables-de-la-base-suite.md:15,23,24, comptabilite.md:45, production-comptable-du-cabinet.md:28,42
- Droits : ajouter, modifier (acompte_non_impute, reste_du, provision_repartie_le, provision_gardee, pdf_chemin, pdf_empreinte)
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| numero | texte(1,40) | non | — | numéro de la série de sa nature : « RP », « RR », « RAC » ou « IND » |
| nature | liste(paiement, remboursement, acompte, indemnite) | non | — | nature du reçu, qui donne sa série |
| client_id | → clients | non | — | client |
| emis_le | jour | non | — | jour de l'émission, au calendrier de l'établissement |
| montant | centimes(-99999999999,99999999999) | non | — | montant du reçu, TTC pour un acompte ; négatif pour une contre-passation |
| auteur_id | → users | oui | — | compte qui l'a émis ; vide pour un paiement en ligne et sa contre-passation |
| auteur_nom | texte(1,255) | oui | — | son nom à cet instant |
| devis_id | → devis | oui | — | devis dont le reçu est l'acompte |
| lettre_mission_id | → lettres_mission | oui | — | lettre de mission dont le reçu est la provision sur honoraires, dans un établissement d'un cabinet |
| honoraire_a_facturer_id | → honoraires_a_facturer | oui | — | provision d'« Honoraires à facturer » que le reçu constate |
| contrat_location_id | → contrats_location | oui | — | contrat dont le reçu est la part taxable d'un versement, ou l'indemnité |
| acompte_non_impute | centimes(0,99999999999) | non | 0 | part encaissée d'un acompte encore ni déduite d'une facture ni constatée par un avoir d'acompte ; une contre-passation la baisse, au plus de ce qui en reste hors la part gardée |
| reste_du | centimes(0,99999999999) | non | 0 | part déjà déduite d'une facture dont l'encaissement a été contre-passé, encore due par le client |
| provision_repartie_le | jour | oui | — | répartition d'une provision notée à la fin du lien avec le client |
| provision_gardee | centimes(0,99999999999) | non | 0 | part de cette provision gardée par le cabinet, qui ne s'impute jamais |
| pdf_chemin | texte(1,255) | oui | — | PDF archivé du reçu, clé tirée au hasard dans l'espace de l'établissement ; il garde l'identité imprimée |
| pdf_empreinte | texte(64) | oui | — | empreinte SHA-256 de ce PDF |

- Unique : (etablissement_id, numero)
- Contrôle : `recus_paiement_non_nul` : `montant <> 0 AND (montant > 0 OR nature <> 'acompte')`
- Contrôle : `recus_paiement_auteur_nomme` : `(auteur_id IS NULL) = (auteur_nom IS NULL)`
- Contrôle : `recus_paiement_origine` : `CASE nature WHEN 'acompte' THEN num_nonnulls(devis_id, lettre_mission_id, contrat_location_id) = 1 WHEN 'indemnite' THEN contrat_location_id IS NOT NULL AND num_nonnulls(devis_id, lettre_mission_id) = 0 ELSE num_nonnulls(devis_id, lettre_mission_id, contrat_location_id) = 0 END`
- Contrôle : `recus_paiement_reste_d_un_acompte` : `(acompte_non_impute = 0 AND reste_du = 0) OR (nature = 'acompte' AND acompte_non_impute + reste_du <= montant)`
- Contrôle : `recus_paiement_honoraire_d_une_lettre` : `honoraire_a_facturer_id IS NULL OR lettre_mission_id IS NOT NULL`
- Contrôle : `recus_paiement_repartition_d_une_provision` : `(provision_repartie_le IS NULL AND provision_gardee = 0) OR (provision_repartie_le IS NOT NULL AND lettre_mission_id IS NOT NULL AND provision_gardee <= acompte_non_impute)`
- Contrôle : `recus_paiement_pdf_entier` : `(pdf_chemin IS NULL) = (pdf_empreinte IS NULL)`
- Index : (etablissement_id, client_id, id) où `acompte_non_impute > provision_gardee` — acomptes à déduire de la facture finale, et provisions à régler à la fin d'un lien et au départ d'un cabinet
- Index : (etablissement_id, client_id, id) où `reste_du > 0` — acomptes impayés d'un client, « À encaisser »
- Figé : toujours : numero, nature, client_id, emis_le, montant, auteur_id, auteur_nom, devis_id, lettre_mission_id, honoraire_a_facturer_id, contrat_location_id — un reçu émis ne change plus
- Figé : quand `provision_repartie_le IS NOT NULL` : provision_repartie_le, provision_gardee — une répartition ne se note qu'une fois
- Figé : quand `pdf_empreinte IS NOT NULL` : pdf_chemin, pdf_empreinte — le PDF archivé ne se remplace pas
- Déclencheur : `recus_paiement_20_provision_repartie` : refuse d'écrire la date et la part gardée d'une répartition hors de la transaction de sa ligne de `repartitions_provisions`, ou autres que `notee_le` et `part_gardee` de cette ligne
- Déclencheur : `recus_paiement_20_honoraire_du_client` : refuse un honoraire d'une autre lettre de mission, qui n'est pas une provision, ou que reprend déjà une facture ou un autre reçu qu'aucun avoir n'annule
- Déclencheur : `recus_paiement_20_acompte_entier` : en fin de la transaction où il naît, refuse un reçu d'acompte dont le montant n'est pas la somme de ses parts, ou n'est pas celle de ses encaissements
- Déclencheur : `recus_paiement_20_reste_du_juste` : différé à la fin de la transaction, refuse un reste dû qui n'est pas ce que les contre-passations de ses encaissements ont retiré au-delà de sa part non déduite, moins ce qui en a été réglé depuis, et un encaissement au-delà de ce reste dû sur un reçu déjà émis
- Déclencheur : `recus_paiement_20_acompte_permis` : refuse un reçu d'acompte sur un devis qui n'est ni émis ni accepté, ou sur une lettre de mission remplacée ou pas signée des deux côtés
- Déclencheur : `recus_paiement_20_client_lie` : dans un établissement d'un cabinet, refuse un reçu d'acompte dont le dossier du client n'a pas de lien actif, verrouillé en partage
