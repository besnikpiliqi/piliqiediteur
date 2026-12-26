### sejours

- Niveau : Établissement
- Partie : etablissement/sejours-en-cours
- Reprend : nouvelle
- Rôle : séjour d'un client dans un hébergement, de son arrivée au document qui le facture, sans valeur fiscale tant qu'il est en cours ; celui d'une facture faite sans séjour ouvert naît et change avec son brouillon, et se ferme à l'émission.
- Règles : HCL116, HCL33,38-40,45,48,49,54-59, TER39, CAC57, DRE17, ACT52
- Droits : ajouter, modifier (hebergement_id, client_id, chambre, arrivee_le, depart_prevu_le, personnes, mineurs, saisonniers, hebergement_urgence, loyer_sous_seuil, domicilies, plateforme, exoneration, total_provisoire, ferme_le, facture_id, hebergement_libelle, hebergement_adresse, numero_declaration, depart_sans_paiement_le), supprimer
- Formulaire : hebergement_id, client_id, chambre, arrivee_le, depart_prevu_le, personnes, mineurs, saisonniers, hebergement_urgence, loyer_sous_seuil, domicilies, plateforme, exoneration, numero_declaration
- Conservation : dix ans, sans effacement ; celui d'une facture au brouillon se supprime avec elle

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| hebergement_id | → hebergements | non | — | hébergement du séjour |
| client_id | → clients | non | — | client du séjour |
| chambre | texte(1,50) | oui | — | chambre ou emplacement |
| arrivee_le | jour | non | — | arrivée |
| depart_prevu_le | jour | non | — | départ prévu, puis jour du départ quand le séjour se facture |
| personnes | petit(1,9999) | non | — | personnes annoncées à l'arrivée ou à la facturation ; chaque ligne de nuitées porte les siennes |
| mineurs | petit(0,9999) | non | 0 | dont mineurs, exonérés ; chaque ligne de nuitées porte les siens, comme les quatre nombres qui suivent |
| saisonniers | petit(0,9999) | non | 0 | dont saisonniers employés dans la commune, exonérés |
| hebergement_urgence | petit(0,9999) | non | 0 | dont personnes en hébergement d'urgence ou en relogement temporaire, exonérées |
| loyer_sous_seuil | petit(0,9999) | non | 0 | dont personnes au loyer sous le montant fixé par la commune, exonérées |
| domicilies | petit(0,9999) | non | 0 | dont personnes domiciliées dans la commune, non assujetties |
| plateforme | texte(1,100) | oui | — | case « Taxe collectée par la plateforme » : nom de la plateforme ; vide : la case n'est pas cochée |
| exoneration | liste(saisonnier, location_longue, domicilie) | oui | — | exonération de tout le document, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon seulement |
| total_provisoire | centimes(0,99999999999) | non | 0 | total TTC de la note, lignes annulées déduites et taxe de séjour prévue comprise, écrit dans la transaction de chaque ligne ; 0 tant que sa facture est au brouillon |
| ferme_le | instant | oui | — | fermeture du séjour ; vide : il est en cours, ou sa facture est au brouillon |
| facture_id | → factures | oui | — | ticket ou facture qui facture le séjour, ou facture au brouillon qui le porte ; vide pour un séjour en cours, ou fermé sans aucune somme |
| hebergement_libelle | texte(1,150) | oui | — | nom de l'hébergement, figé à la facturation, que porte l'état de la taxe |
| hebergement_adresse | texte(1,500) | oui | — | adresse de l'hébergement, figée à la facturation, que porte l'état de la taxe |
| numero_declaration | texte(1,50) | oui | — | numéro de déclaration du meublé, proposé depuis la fiche de l'hébergement et saisi sur la facture, figé à la facturation ; vide : le meublé n'en a pas, ce que l'état signale |
| depart_sans_paiement_le | jour | oui | — | signalement au maire d'un départ sans paiement |

- Unique : (etablissement_id, facture_id)
- Contrôle : `sejours_depart_apres_arrivee` : `depart_prevu_le >= arrivee_le`
- Contrôle : `sejours_exonerees_parmi_les_personnes` : `mineurs + saisonniers + hebergement_urgence + loyer_sous_seuil + domicilies <= personnes`
- Contrôle : `sejours_ferme_sans_facture_a_zero` : `ferme_le IS NULL OR facture_id IS NOT NULL OR total_provisoire = 0`
- Contrôle : `sejours_hebergement_fige_a_la_facturation` : `num_nonnulls(hebergement_libelle, hebergement_adresse) = CASE WHEN facture_id IS NOT NULL AND ferme_le IS NOT NULL THEN 2 ELSE 0 END AND (numero_declaration IS NULL OR facture_id IS NOT NULL)`
- Contrôle : `sejours_signalement_apres_facture` : `depart_sans_paiement_le IS NULL OR (facture_id IS NOT NULL AND ferme_le IS NOT NULL)`
- Index : (etablissement_id, arrivee_le DESC, id DESC) où `facture_id IS NULL OR ferme_le IS NOT NULL` — liste des séjours, filtre « Tous », sans celui d'une facture au brouillon
- Index : (etablissement_id, arrivee_le DESC, id DESC) où `facture_id IS NOT NULL AND ferme_le IS NOT NULL` — liste des séjours, filtre « Facturés »
- Index : (etablissement_id, depart_prevu_le, id) où `ferme_le IS NULL AND facture_id IS NULL` — filtres « En cours » et « Départ passé », « À faire », nombre et total provisoire du ticket Z
- Figé : quand `ferme_le IS NOT NULL` : hebergement_id, client_id, chambre, arrivee_le, depart_prevu_le, personnes, mineurs, saisonniers, hebergement_urgence, loyer_sous_seuil, domicilies, plateforme, exoneration, total_provisoire, ferme_le, facture_id, hebergement_libelle, hebergement_adresse, numero_declaration — un séjour fermé ne change plus
- Figé : quand `depart_sans_paiement_le IS NOT NULL` : depart_sans_paiement_le — un signalement par séjour
- Déclencheur : `sejours_20_facture_au_brouillon` : refuse de rattacher un séjour en cours à une facture au brouillon, de détacher le séjour d'une facture au brouillon ou de le passer à une autre, et de supprimer un séjour hors de celui d'une facture au brouillon
- Déclencheur : `sejours_90_ferme_a_l_emission` : différé à la fin de la transaction, refuse un séjour fermé dont la facture est au brouillon, et un séjour ouvert dont la facture est émise
