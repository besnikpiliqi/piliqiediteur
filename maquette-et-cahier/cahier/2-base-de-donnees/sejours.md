# sejours

- Niveau : Établissement
- Partie : etablissement/sejours-en-cours
- Reprend : nouvelle
- Rôle : séjour d'un client dans un hébergement, de son arrivée au document qui le facture, sans valeur fiscale tant qu'il est en cours.
- Règles : hebergement-chantiers-location.md:33,38-40,45,48,49,54-59, territoires-et-ventes-hors-de-france.md:39, caisse-et-clotures.md:57, demandes-repetees.md:17, activites-et-limites.md:52
- Droits : ajouter, modifier (hebergement_id, client_id, chambre, arrivee_le, depart_prevu_le, personnes, plateforme, exoneration, total_provisoire, ferme_le, facture_id, hebergement_libelle, hebergement_adresse, numero_declaration, depart_sans_paiement_le)
- Formulaire : hebergement_id, client_id, chambre, arrivee_le, depart_prevu_le, personnes, plateforme, exoneration
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| hebergement_id | → hebergements | non | — | hébergement du séjour |
| client_id | → clients | non | — | client du séjour |
| chambre | texte(1,50) | oui | — | chambre ou emplacement |
| arrivee_le | jour | non | — | arrivée |
| depart_prevu_le | jour | non | — | départ prévu, puis jour du départ quand le séjour se facture |
| personnes | petit(1,9999) | non | — | personnes annoncées à l'arrivée ; chaque ligne de nuitées porte les siennes |
| plateforme | texte(1,100) | oui | — | case « Taxe collectée par la plateforme » : nom de la plateforme ; vide : la case n'est pas cochée |
| exoneration | liste(saisonnier, location_longue, domicilie) | oui | — | exonération de tout le document, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon seulement |
| total_provisoire | centimes(0,99999999999) | non | 0 | total TTC de la note, lignes annulées déduites et taxe de séjour prévue comprise, écrit dans la transaction de chaque ligne |
| ferme_le | instant | oui | — | fermeture du séjour ; vide : il est en cours |
| facture_id | → factures | oui | — | ticket ou facture qui facture le séjour ; vide pour un séjour en cours, ou fermé sans aucune somme |
| hebergement_libelle | texte(1,150) | oui | — | nom de l'hébergement, figé à la facturation, que porte l'état de la taxe |
| hebergement_adresse | texte(1,500) | oui | — | adresse de l'hébergement, figée à la facturation, que porte l'état de la taxe |
| numero_declaration | texte(1,50) | oui | — | numéro de déclaration du meublé, figé à la facturation ; vide : le meublé n'en a pas, ce que l'état signale |
| depart_sans_paiement_le | jour | oui | — | signalement au maire d'un départ sans paiement |

- Unique : (etablissement_id, facture_id)
- Contrôle : `sejours_depart_apres_arrivee` : `depart_prevu_le >= arrivee_le`
- Contrôle : `sejours_facture_ferme` : `facture_id IS NULL OR ferme_le IS NOT NULL`
- Contrôle : `sejours_ferme_sans_facture_a_zero` : `ferme_le IS NULL OR facture_id IS NOT NULL OR total_provisoire = 0`
- Contrôle : `sejours_hebergement_fige_a_la_facturation` : `num_nonnulls(facture_id, hebergement_libelle, hebergement_adresse) IN (0, 3) AND (numero_declaration IS NULL OR facture_id IS NOT NULL)`
- Contrôle : `sejours_signalement_apres_facture` : `depart_sans_paiement_le IS NULL OR facture_id IS NOT NULL`
- Index : (etablissement_id, arrivee_le DESC, id DESC) — liste des séjours, filtre « Tous »
- Index : (etablissement_id, arrivee_le DESC, id DESC) où `facture_id IS NOT NULL` — liste des séjours, filtre « Facturés »
- Index : (etablissement_id, depart_prevu_le, id) où `ferme_le IS NULL` — filtres « En cours » et « Départ passé », « À faire », nombre et total provisoire du ticket Z
- Figé : quand `ferme_le IS NOT NULL` : hebergement_id, client_id, chambre, arrivee_le, depart_prevu_le, personnes, plateforme, exoneration, total_provisoire, ferme_le, facture_id, hebergement_libelle, hebergement_adresse, numero_declaration — un séjour fermé ne change plus
- Figé : quand `depart_sans_paiement_le IS NOT NULL` : depart_sans_paiement_le — un signalement par séjour
