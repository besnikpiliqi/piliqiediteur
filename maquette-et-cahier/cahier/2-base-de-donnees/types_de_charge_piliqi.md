# types_de_charge_piliqi

- Niveau : Site (globale)
- Partie : societe/charges
- Reprend : nouvelle
- Rôle : la liste datée des types de charge de PILIQI, chacun avec son compte, sa nature proposée et sa règle du mois de TVA.
- Règles : charges-et-tva.md:27,31,32,50,75, comptabilite.md:49, tables-de-la-base.md:30
- Droits : lecture seule
- Formulaire : aucune
- Conservation : sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| code | liste(matieres_premieres, autres_approvisionnements, sous_traitance, fournitures, electricite, gaz, eau, carburant, loyer, location_materiel, location_vehicule_tourisme, entretien_reparations, entretien_vehicule_tourisme, assurances, formation, honoraires, publicite, cadeaux, transport_marchandises, repas_receptions, transport_personnes, indemnites_kilometriques, hebergement, telephone_internet, frais_bancaires, autres, impots_taxes, abonnements_logiciels) | non | — | clé du type, celle que porte une charge |
| libelle | texte(1,80) | non | — | nom affiché |
| compte | texte(3,8) | non | — | compte du PCG en vigueur |
| achat | calculé booléen : `left(compte, 3) IN ('601', '602', '606')` | non | — | marque « achat » |
| nature_proposee | liste(toute_nature, vehicule_tourisme, logement, transport_personnes, cadeau, sans_tva) | oui | — | nature que le type propose à chaque ligne ; « sans_tva » propose une ligne de toute nature, sans taux ; vide pour « Carburant », qui se choisit selon le véhicule et le carburant |
| regle_du_mois | liste(biens, services) | non | — | mois de TVA proposé : celui de la pièce pour des biens, celui du paiement pour des services |
| ordre | petit(1,1000) | non | — | rang dans la liste |
| debut | jour | non | — | premier jour de validité |
| fin | jour | oui | — | dernier jour de validité |
| source | texte(1,300) | non | — | texte publié d'où vient le compte |
| lu_le | jour | non | — | date de la lecture de la source |

- Contrôle : `types_de_charge_piliqi_dates` : `fin IS NULL OR fin >= debut` — la fin suit le début
- Contrôle : `types_de_charge_piliqi_compte_de_charge` : `compte ~ '^6[0-9]{2,7}$'` — un compte de charge
- Contrôle : `types_de_charge_piliqi_carburant_a_choisir` : `(code = 'carburant') = (nature_proposee IS NULL)` — seul le carburant n'a pas de nature proposée
- Sans chevauchement : (code) de debut à fin — un seul compte par type et par jour
