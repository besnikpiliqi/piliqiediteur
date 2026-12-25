# types_de_charge_de_la_societe

- Niveau : Société
- Partie : societe/charges
- Reprend : `database/migrations/2026_10_15_100001_create_types_de_charge_de_la_societe_table.php`
- Rôle : un type de charge que la société ajoute, sous un type de PILIQI dont il reprend le compte, la nature proposée et la règle du mois.
- Règles : charges-et-tva.md:31,32, demandes-repetees.md:29, isolation-cabinets.md:33
- Droits : ajouter, modifier (archive_le), supprimer
- Formulaire : nom, type_piliqi
- Conservation : dix ans avec les charges qui le portent ; un type qu'aucune charge ne porte se supprime
- Lecture : comptable
- Auteurs : cree_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nom | texte(1,80) | non | — | nom du type, unique dans la société |
| nom_cle | clé(nom) | non | — | nom sans casse ni accents |
| type_piliqi | liste(matieres_premieres, autres_approvisionnements, sous_traitance, fournitures, electricite, gaz, eau, carburant, loyer, location_materiel, location_vehicule_tourisme, entretien_reparations, entretien_vehicule_tourisme, assurances, formation, honoraires, publicite, cadeaux, transport_marchandises, repas_receptions, transport_personnes, hebergement, telephone_internet, frais_bancaires, autres, impots_taxes, abonnements_logiciels) | non | — | type de PILIQI qu'il précise ; jamais « Indemnités kilométriques » |
| archive_le | instant | oui | — | archivé : il ne se propose plus et reste sur ses charges |
| cree_par_nom | texte(1,500) | non | — | nom de qui l'a créé, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : (societe_id, nom_cle)
- Contrôle : `types_de_charge_de_la_societe_nom_ecrit` : `nom ~ '\S'` — un nom n'est pas fait d'espaces
- Figé : toujours : nom, type_piliqi, lien_id, cabinet_id, cree_par_id, cree_par_cabinet_id, cree_par_nom — un type garde son nom et le type de PILIQI qu'il précise
