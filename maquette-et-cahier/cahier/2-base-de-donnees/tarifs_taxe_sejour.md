# tarifs_taxe_sejour

- Niveau : Établissement
- Partie : etablissement/taxe-de-sejour
- Reprend : nouvelle
- Rôle : tarif de la taxe de séjour au réel que l'établissement a confirmé pour une commune, une nature, une catégorie et une période, avec ses taxes additionnelles.
- Règles : hebergement-chantiers-location.md:25-29, isolation-et-lectures.md:53, outillage.md:54
- Droits : ajouter, modifier (departementale_taux, departementale_du, idf_grands_projets_taux, idf_grands_projets_du, idf_mobilites_taux, idf_mobilites_du, lignes_nouvelles_taux, lignes_nouvelles_du, retire_le)
- Formulaire : code_commune, nature, categorie, du, au, tarif, taux, plafond, departementale_taux, departementale_du, idf_grands_projets_taux, idf_grands_projets_du, idf_mobilites_taux, idf_mobilites_du, lignes_nouvelles_taux, lignes_nouvelles_du
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| code_commune | texte(5) | non | — | commune du tarif, celle de l'hébergement |
| nature | liste(palace, hotel, residence, meuble, village_vacances, chambre_hotes, aire_camping_cars, camping, port_plaisance, auberge_collective) | non | — | nature de l'hébergement |
| categorie | liste(non_classe, en_attente, une_etoile, deux_etoiles, trois_etoiles, quatre_etoiles, cinq_etoiles) | non | — | classement de l'hébergement |
| du | jour | non | — | premier jour du tarif |
| au | jour | non | — | dernier jour du tarif, dans la même année civile, celle du barème |
| tarif | centimes(0,100000) | oui | — | tarif voté par personne et par nuit, hors taxes additionnelles ; vide pour un taux |
| taux | taux(100,500) | oui | — | taux voté d'un hébergement non classé, de 1 % à 5 % |
| plafond | centimes(1,100000) | oui | — | plafond du taux, le tarif le plus élevé adopté par la délibération |
| limite_appliquee | centimes(0,100000) | oui | — | limite du barème que la loi applique à la place d'un tarif voté hors barème et confirmé ; vide : le tarif voté s'applique |
| source | liste(catalogue, saisie) | non | — | tarif du catalogue de la DGFiP confirmé, ou saisi à la main |
| source_reference | texte(1,300) | oui | — | référence et date de lecture du catalogue |
| departementale_taux | taux(1,30000) | oui | — | taxe du département ou de la métropole de Lyon, 10 % ; vide : pas confirmée |
| departementale_du | jour | oui | — | son début |
| idf_grands_projets_taux | taux(1,30000) | oui | — | taxe d'Île-de-France de L. 2531-17, 15 % ; vide : pas confirmée |
| idf_grands_projets_du | jour | oui | — | son début |
| idf_mobilites_taux | taux(1,30000) | oui | — | taxe d'Île-de-France de L. 2531-18, 200 % ; vide : pas confirmée |
| idf_mobilites_du | jour | oui | — | son début |
| lignes_nouvelles_taux | taux(1,30000) | oui | — | taxe de L. 4332-4, L. 4332-5 ou L. 4332-6 selon le département, 34 % ; vide : pas confirmée |
| lignes_nouvelles_du | jour | oui | — | son début |
| retire_le | instant | oui | — | retrait d'un tarif saisi par erreur ; les documents émis gardent le leur |

- Unique : (etablissement_id, code_commune, nature, categorie, du) où `retire_le IS NULL`
- Contrôle : `tarifs_taxe_sejour_code_commune_forme` : `code_commune ~ '^[0-9][0-9AB][0-9]{3}$'`
- Contrôle : `tarifs_taxe_sejour_periode_d_une_annee` : `au >= du AND extract(year FROM au) = extract(year FROM du)`
- Contrôle : `tarifs_taxe_sejour_tarif_ou_taux` : `(tarif IS NOT NULL AND taux IS NULL AND plafond IS NULL) OR (tarif IS NULL AND taux IS NOT NULL AND plafond IS NOT NULL)`
- Contrôle : `tarifs_taxe_sejour_taux_d_un_non_classe` : `taux IS NULL OR categorie IN ('non_classe', 'en_attente')`
- Contrôle : `tarifs_taxe_sejour_limite_d_un_tarif` : `limite_appliquee IS NULL OR (tarif IS NOT NULL AND limite_appliquee <> tarif)`
- Contrôle : `tarifs_taxe_sejour_source_du_catalogue` : `(source = 'catalogue') = (source_reference IS NOT NULL)`
- Contrôle : `tarifs_taxe_sejour_additionnelles_datees` : `num_nonnulls(departementale_taux, departementale_du) IN (0, 2) AND num_nonnulls(idf_grands_projets_taux, idf_grands_projets_du) IN (0, 2) AND num_nonnulls(idf_mobilites_taux, idf_mobilites_du) IN (0, 2) AND num_nonnulls(lignes_nouvelles_taux, lignes_nouvelles_du) IN (0, 2)`
- Index : (etablissement_id, au DESC, du DESC, id DESC) où `retire_le IS NULL` — onglets « Tarifs » d'une année et « Taxes additionnelles »
- Figé : quand `retire_le IS NOT NULL` : toute la ligne
- Figé : toujours : code_commune, nature, categorie, du, au, tarif, taux, plafond, limite_appliquee, source, source_reference — un tarif confirmé ne change plus
- Figé : quand `departementale_taux IS NOT NULL` : departementale_taux, departementale_du
- Figé : quand `idf_grands_projets_taux IS NOT NULL` : idf_grands_projets_taux, idf_grands_projets_du
- Figé : quand `idf_mobilites_taux IS NOT NULL` : idf_mobilites_taux, idf_mobilites_du
- Figé : quand `lignes_nouvelles_taux IS NOT NULL` : lignes_nouvelles_taux, lignes_nouvelles_du
- Sans chevauchement : (etablissement_id, code_commune, nature, categorie) de du à au où `retire_le IS NULL` — un seul tarif par jour
