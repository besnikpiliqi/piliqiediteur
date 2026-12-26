### lignes_sejour

- Niveau : Établissement
- Partie : etablissement/sejours-en-cours
- Reprend : nouvelle
- Rôle : ligne de la note d'un séjour : des nuitées, une consommation, ou l'annulation d'une ligne ; celles du séjour d'une facture au brouillon s'écrivent à son émission.
- Règles : HCL116, HCL29,31-33,51,55-57, CAC87, PTV62
- Droits : ajout seul
- Formulaire : produit_id, service_id, description, quantite, prix_unitaire_ttc, taux_tva, consommation, premiere_nuit, personnes, mineurs, saisonniers, hebergement_urgence, loyer_sous_seuil, domicilies, motif_annulation
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sejour_id | → sejours | non | — | séjour de la note |
| sorte | liste(nuitees, consommation, annulation) | non | — | un groupe de nuits de même prix et de mêmes occupants, une consommation, ou l'annulation d'une ligne |
| ligne_annulee_id | grand | oui | — | ligne du même séjour que celle-ci annule |
| motif_annulation | texte(1,300) | oui | — | motif de l'annulation |
| produit_id | → produits | oui | — | produit consommé |
| service_id | → services | oui | — | service rendu, nuitée comprise ; vide avec produit_id vide : ligne libre |
| description | texte(1,255) | oui | — | libellé imprimé sur la note ; vide pour une annulation |
| quantite | entier(1,99999) | oui | — | quantité, ou nombre de nuits ; vide pour une annulation |
| prix_unitaire_ttc | centimes(0,99999999999) | oui | — | prix TTC noté sur le séjour, repris à la facturation ; vide pour une annulation |
| taux_tva | taux(0,2000) | oui | — | taux de TVA noté sur le séjour ; vide pour une annulation |
| consommation | liste(sur_place, a_emporter) | oui | — | mode d'une ligne de restauration |
| premiere_nuit | jour | oui | — | première nuit du groupe, pour des nuitées seulement |
| personnes | petit(1,9999) | oui | — | occupants de ces nuits, exonérés compris, pour des nuitées seulement |
| mineurs | petit(0,9999) | non | 0 | occupants mineurs, exonérés |
| saisonniers | petit(0,9999) | non | 0 | saisonniers employés dans la commune, exonérés |
| hebergement_urgence | petit(0,9999) | non | 0 | occupants en hébergement d'urgence ou en relogement temporaire, exonérés |
| loyer_sous_seuil | petit(0,9999) | non | 0 | occupants au loyer sous le montant fixé par la commune, exonérés |
| domicilies | petit(0,9999) | non | 0 | occupants domiciliés dans la commune, non assujettis |
| auteur_id | → users | non | — | compte qui a ajouté la ligne, dont la caisse est l'origine de la consommation |

- Unique : (etablissement_id, ligne_annulee_id)
- Clé : (etablissement_id, sejour_id, ligne_annulee_id) → lignes_sejour (etablissement_id, sejour_id, id)
- Contrôle : `lignes_sejour_annulation_complete` : `num_nonnulls(ligne_annulee_id, motif_annulation) = CASE WHEN sorte = 'annulation' THEN 2 ELSE 0 END`
- Contrôle : `lignes_sejour_vente_complete` : `num_nonnulls(description, quantite, prix_unitaire_ttc, taux_tva) = CASE WHEN sorte = 'annulation' THEN 0 ELSE 4 END`
- Contrôle : `lignes_sejour_un_article` : `num_nonnulls(produit_id, service_id) <= CASE WHEN sorte = 'annulation' THEN 0 ELSE 1 END AND (sorte <> 'nuitees' OR produit_id IS NULL)`
- Contrôle : `lignes_sejour_mode_d_une_consommation` : `consommation IS NULL OR sorte = 'consommation'`
- Contrôle : `lignes_sejour_nuitees_completes` : `num_nonnulls(premiere_nuit, personnes) = CASE WHEN sorte = 'nuitees' THEN 2 ELSE 0 END`
- Contrôle : `lignes_sejour_exonerees_parmi_les_occupants` : `mineurs + saisonniers + hebergement_urgence + loyer_sous_seuil + domicilies <= coalesce(personnes, 0)`
- Déclencheur : `lignes_sejour_20_sejour_en_cours` : le séjour verrouillé en partage, refuse une ligne d'un séjour fermé ou dont la facture est au brouillon, et l'annulation d'une annulation
