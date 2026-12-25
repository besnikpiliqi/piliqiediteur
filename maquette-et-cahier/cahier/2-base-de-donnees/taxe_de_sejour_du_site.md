# taxe_de_sejour_du_site

- Niveau : Site (globale)
- Partie : etablissement/taxe-de-sejour
- Reprend : nouvelle
- Rôle : données publiques de la taxe de séjour : barème de chaque année, taxes additionnelles de chaque département et catalogue des tarifs de la DGFiP.
- Règles : outillage.md:53-57, hebergement-chantiers-location.md:26-28, isolation-et-lectures.md:53, tables-de-la-base.md:30
- Droits : ajout seul
- Formulaire : aucune — une migration ou une commande de l'éditeur écrit la table
- Conservation : sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(bareme, additionnelle, catalogue) | non | — | barème de la loi, taxe additionnelle d'un département, ou tarif voté du catalogue |
| du | jour | non | — | premier jour d'effet |
| au | jour | oui | — | dernier jour d'effet ; vide : jusqu'à la ligne qui la suit |
| code_commune | texte(5) | oui | — | commune du tarif, pour le catalogue |
| code_departement | texte(2,3) | oui | — | département de la taxe additionnelle ; 69M pour la métropole de Lyon |
| taxe | liste(departementale, idf_grands_projets, idf_mobilites, lignes_nouvelles) | oui | — | taxe additionnelle : L. 3333-1, L. 2531-17, L. 2531-18, ou L. 4332-4 à L. 4332-6 du CGCT |
| nature | liste(palace, hotel, residence, meuble, village_vacances, chambre_hotes, aire_camping_cars, camping, port_plaisance, auberge_collective) | oui | — | nature d'hébergement, pour le barème et le catalogue |
| categorie | liste(non_classe, en_attente, une_etoile, deux_etoiles, trois_etoiles, quatre_etoiles, cinq_etoiles) | oui | — | classement, pour le barème et le catalogue |
| tarif | centimes(0,100000) | oui | — | tarif voté par personne et par nuit, pour le catalogue |
| taux | taux(0,30000) | oui | — | pourcentage d'une taxe additionnelle, 0 quand elle prend fin ; taux voté d'un hébergement non classé, pour le catalogue |
| plancher | centimes(0,100000) | oui | — | tarif le plus bas que permet le barème |
| plafond | centimes(0,100000) | oui | — | tarif le plus haut que permet le barème ; plafond voté d'un taux, pour le catalogue |
| source | texte(1,500) | non | — | texte ou fichier publié, avec sa référence |
| lu_le | jour | non | — | date de lecture de la source ; de deux lignes du même jour d'effet, la dernière lue vaut |

- Unique : (nature, categorie, du, lu_le) où `sorte = 'bareme'`
- Unique : (code_departement, taxe, du, lu_le) où `sorte = 'additionnelle'`
- Unique : (code_commune, nature, categorie, du, lu_le) où `sorte = 'catalogue'`
- Contrôle : `taxe_de_sejour_du_site_periode` : `au IS NULL OR au >= du`
- Contrôle : `taxe_de_sejour_du_site_bareme_complet` : `sorte <> 'bareme' OR (num_nonnulls(nature, categorie, plancher, plafond) = 4 AND num_nonnulls(code_commune, code_departement, taxe, tarif, taux) = 0 AND plafond >= plancher)`
- Contrôle : `taxe_de_sejour_du_site_additionnelle_complete` : `sorte <> 'additionnelle' OR (num_nonnulls(code_departement, taxe, taux) = 3 AND num_nonnulls(code_commune, nature, categorie, tarif, plancher, plafond) = 0)`
- Contrôle : `taxe_de_sejour_du_site_catalogue_complet` : `sorte <> 'catalogue' OR (num_nonnulls(code_commune, nature, categorie) = 3 AND num_nonnulls(code_departement, taxe, plancher) = 0 AND ((tarif IS NOT NULL AND num_nonnulls(taux, plafond) = 0) OR (tarif IS NULL AND num_nonnulls(taux, plafond) = 2)))`
- Contrôle : `taxe_de_sejour_du_site_code_departement_forme` : `code_departement IS NULL OR code_departement ~ '^(0[1-9]|1[0-9]|2[1-9AB]|[3-8][0-9]|9[0-5]|97[1-8]|69M)$'`
- Contrôle : `taxe_de_sejour_du_site_code_commune_forme` : `code_commune IS NULL OR code_commune ~ '^[0-9][0-9AB][0-9]{3}$'`
