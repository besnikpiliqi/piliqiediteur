### services

- Niveau : Établissement
- Partie : etablissement/services
- Reprend : `database/migrations/2026_10_02_200005_create_services_table.php`
- Rôle : fiche d'un service vendu par l'établissement, avec son prix de référence, son taux et ce qui décide de sa TVA et de ses mentions.
- Règles : CAT35,44-46,55-59,76,81, PTV55,63,64,139, HCL30,88,111, TER59, SOC83
- Droits : ajouter, modifier (nom, categorie_id, prix_ttc, taux_tva, unite_vente, propose_a_la_caisse, frais_accessoires, lieu_taxation, hebergement_id, moyen_de_transport, service_electronique, prestation_immaterielle, operation_metier, travaux_logement, travaux_decennale, reparation_entretien, formule, composants_noms, composants_prix_ttc, composants_taux, composant_hebergement)
- Formulaire : nom, categorie_id, prix_ttc, taux_tva, unite_vente, propose_a_la_caisse, frais_accessoires, lieu_taxation, hebergement_id, moyen_de_transport, service_electronique, prestation_immaterielle, operation_metier, travaux_logement, travaux_decennale, reparation_entretien, formule, composants_noms, composants_prix_ttc, composants_taux, composant_hebergement
- Conservation : jamais supprimé ni archivé

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nom | texte(1,150) | non | — | nom |
| nom_cle | clé(nom) | non | — | nom sans casse ni accents |
| categorie_id | → categories_produits | oui | — | catégorie, de sorte « catégorie » |
| prix_ttc | centimes(0,99999999999) | oui | — | prix de référence TTC ; vide : le prix se fixe à chaque vente |
| taux_tva | taux(0,2000) | non | — | taux de TVA du prix de référence, proposé à la vente |
| unite_vente | texte(1,50) | oui | — | unité imprimée sur la ligne (« l'heure », « le quart d'heure ») |
| propose_a_la_caisse | booléen | non | true | « Proposé à la caisse » ; décoché, il quitte la caisse et les ventes |
| frais_accessoires | booléen | non | false | frais de livraison ou accessoires : vendus avec des biens, ils suivent leur taux |
| lieu_taxation | liste(regle_generale, immeuble, restauration, hebergement, location_courte_duree, transport_personnes, manifestation) | non | regle_generale | « Où ce service est-il taxé ? » |
| hebergement_id | → hebergements | oui | — | hébergement que loue un service de nuitée, qui donne sa nature, sa commune et son numéro de déclaration |
| moyen_de_transport | booléen | non | false | « Moyen de transport » : sa location longue à un client établi hors de France est refusée ; le contrat en porte la durée |
| service_electronique | booléen | non | false | service électronique, de télécommunication ou de radiodiffusion |
| prestation_immaterielle | booléen | non | false | prestation immatérielle ; cochée d'office dans un cabinet |
| operation_metier | booléen | non | false | « Opération métier (CIBS L. 233-11) » |
| travaux_logement | booléen | non | false | « Travaux dans un logement », dans un établissement « Chantiers » |
| travaux_decennale | booléen | non | false | « Travaux soumis à l'assurance décennale », cochée d'office dans un établissement « Chantiers » |
| reparation_entretien | booléen | non | false | « Réparation ou entretien », dans un établissement « Chantiers » |
| formule | booléen | non | false | formule d'hébergement à prix unique ; elle ne se vend pas sans ses composants |
| composants_noms | liste de texte | oui | — | noms des composants de la formule, dans leur ordre |
| composants_prix_ttc | liste de grand | oui | — | prix TTC à la carte de chacun, en centimes, dans le même ordre |
| composants_taux | liste de petit | oui | — | taux de TVA de chacun, en centièmes de point |
| composant_hebergement | petit(1,30) | oui | — | rang du composant qui est l'hébergement, base de la taxe de séjour |

- Unique : (etablissement_id, nom_cle)
- Contrôle : `services_nom_ecrit` : `nom ~ '\S'`
- Contrôle : `services_cases_de_la_regle_generale` : `lieu_taxation = 'regle_generale' OR (NOT service_electronique AND NOT prestation_immaterielle)`
- Contrôle : `services_formule_d_un_hebergement` : `NOT formule OR lieu_taxation = 'hebergement'`
- Contrôle : `services_hebergement_d_une_nuitee` : `hebergement_id IS NULL OR lieu_taxation = 'hebergement'`
- Contrôle : `services_composants_d_une_formule` : `CASE WHEN composants_noms IS NULL THEN num_nonnulls(composants_prix_ttc, composants_taux, composant_hebergement) = 0 ELSE formule AND cardinality(composants_noms) BETWEEN 2 AND 30 AND cardinality(composants_prix_ttc) = cardinality(composants_noms) AND cardinality(composants_taux) = cardinality(composants_noms) AND composant_hebergement <= cardinality(composants_noms) END IS TRUE` — un nom, un prix et un taux par composant, dont l'hébergement
- Contrôle : `services_composants_valeurs` : `composants_noms IS NULL OR (array_position(composants_noms, NULL) IS NULL AND 0 < ALL (composants_prix_ttc) AND 0 <= ALL (composants_taux) AND 2000 >= ALL (composants_taux)) IS TRUE`
- Index : (etablissement_id, propose_a_la_caisse, nom_cle, id) — services proposés à la caisse et sur un document, tri et filtre « Proposé à la caisse », compteur des services retirés
- Index : (etablissement_id, prix_ttc, id) — tri « Prix de référence TTC », filtres « Prix de référence fixé » et « Fixé à la vente »
- Index : (etablissement_id, taux_tva, id) — tri « TVA % »
- Index : (etablissement_id, categorie_id, nom_cle, id) — filtre « Catégorie », et les fiches d'une catégorie
- Index : (etablissement_id, nom_cle) trigrammes — recherche d'un service dans la liste, à la caisse et sur un document
- Déclencheur : `services_20_choix_permis` : refuse, quand elle change, une catégorie archivée ou de sorte « modèle », un hébergement retiré, et une case de travaux cochée dans un établissement sans « Chantiers »
