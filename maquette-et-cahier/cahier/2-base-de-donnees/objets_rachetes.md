# objets_rachetes

- Niveau : Établissement
- Partie : etablissement/livre-de-police
- Reprend : nouvelle
- Rôle : objet d'une inscription au livre de police, avec son numéro d'ordre, sa description, sa part du prix et, pour un dépôt, ses conditions de vente ; il ne change jamais et devient un produit d'occasion.
- Règles : livre-de-police-et-occasion.md:20,29,30,36,38,39,42,61-65,72,82,84, catalogue.md:71, tva-sur-la-marge.md:35,36, vitesse-et-tables-de-totaux.md:95
- Droits : ajout seul
- Formulaire : description, etat, etat_precisions, imei, numero_serie, estimation, part_prix, matiere, poids, titre, prix_convenu_ttc, prix_minimum_ttc, somme_due_montant, somme_due_pourcentage
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| livre_id | → livres_police | non | — | livre du rachat |
| rachat_id | → rachats | non | — | inscription de l'objet |
| numero | entier(1,999999) | non | — | numéro d'ordre, sans trou dans l'établissement, d'un livre à l'autre ; reporté sur l'objet et repris par la référence de son produit |
| description | texte(1,500) | non | — | nature et description qui permettent de le reconnaître |
| description_cle | clé(description) | non | — | description sans casse ni accents |
| etat | liste(neuf_jamais_utilise, comme_neuf, tres_bon, bon, correct, hors_service) | non | — | état ; « Hors service » admet un numéro illisible, ajouté plus tard par une mention |
| etat_precisions | texte(1,500) | oui | — | défauts et précisions sur l'état |
| imei | texte(15,15) | oui | — | IMEI d'un téléphone |
| numero_serie | texte(1,50) | oui | — | numéro de série d'un autre objet |
| estimation | centimes(1,99999999999) | oui | — | valeur vénale d'un objet échangé, donné ou déposé |
| part_prix | centimes(0,99999999999) | oui | — | sa part du prix du rachat ; vide pour un dépôt et pour l'objet d'un lot hétérogène au prix d'achat réputé |
| part_ht | centimes(0,99999999999) | oui | — | sa part du HT d'un lot facturé avec TVA, qui est alors son coût |
| matiere | liste(or, argent, platine, autre_metal_precieux, metaux_ferreux_et_non_ferreux) | oui | — | « Achat pour la matière » : matière de l'objet, au régime général pour toujours |
| poids | entier(1,999999999) | oui | — | poids en centigrammes |
| titre | petit(1,1000) | oui | — | titre en millièmes |
| prix_convenu_ttc | centimes(1,99999999999) | oui | — | dépôt : prix de vente convenu ; un nouveau prix se note par une mention |
| prix_minimum_ttc | centimes(1,99999999999) | oui | — | dépôt : prix jusqu'où l'établissement peut baisser |
| somme_due_montant | centimes(0,99999999999) | oui | — | dépôt : somme nette due au déposant, en montant |
| somme_due_pourcentage | taux(0,10000) | oui | — | dépôt : la même en pourcentage du prix de vente, calculée une fois à la vente |
| rang | entier(1,2147483647) | non | — | rang dans la chaîne du livre |
| empreinte | texte(64) | non | — | empreinte SHA-256 de son contenu et de l'empreinte précédente du livre |

- Unique : (etablissement_id, numero)
- Unique : (etablissement_id, livre_id, rang)
- Clé : (etablissement_id, livre_id, rachat_id) → rachats (etablissement_id, livre_id, id)
- Contrôle : `objets_rachetes_description_ecrite` : `description ~ '\S'`
- Contrôle : `objets_rachetes_imei_forme` : `(imei IS NULL OR imei ~ '^[0-9]{15}$') AND num_nonnulls(imei, numero_serie) <= 1`
- Contrôle : `objets_rachetes_matiere_pesee` : `num_nonnulls(matiere, poids) IN (0, 2) AND (titre IS NULL OR matiere IS NOT NULL)`
- Contrôle : `objets_rachetes_conditions_du_depot` : `CASE WHEN prix_convenu_ttc IS NULL THEN num_nonnulls(prix_minimum_ttc, somme_due_montant, somme_due_pourcentage) = 0 ELSE num_nonnulls(somme_due_montant, somme_due_pourcentage) = 1 AND estimation IS NOT NULL AND num_nonnulls(part_prix, part_ht, matiere) = 0 AND (prix_minimum_ttc IS NULL OR prix_minimum_ttc <= prix_convenu_ttc) END`
- Contrôle : `objets_rachetes_part_ht_du_prix` : `part_ht IS NULL OR (part_prix IS NOT NULL AND part_ht <= part_prix)`
- Contrôle : `objets_rachetes_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Index : (etablissement_id, livre_id, numero DESC) — le livre, par pages, et présentation
- Index : (etablissement_id, rachat_id, numero) — objets d'une inscription, sur sa fiche et son bon
- Index : (etablissement_id, description_cle) trigrammes — recherche par description
- Index : (etablissement_id, imei) où `imei IS NOT NULL` — recherche par IMEI, et refus d'un IMEI déjà en stock
- Index : (etablissement_id, numero_serie) où `numero_serie IS NOT NULL` — recherche par numéro de série
- Index : (etablissement_id, created_at, id) où `matiere IS NOT NULL` — « Achats de métaux de l'année »
- Déclencheur : `objets_rachetes_20_suite_du_livre` : refuse un numéro d'ordre qui ne suit pas le précédent de l'établissement, et un rang ou une empreinte qui ne suit pas la tête de la chaîne du livre, sous son verrou
- Déclencheur : `objets_rachetes_20_vingt_au_plus` : refuse un vingt et unième objet, et un objet ajouté après la transaction de son inscription
- Déclencheur : `objets_rachetes_20_imei_exact_et_seul` : refuse un IMEI dont la clé de contrôle est fausse, ou qu'un autre objet encore en stock dans l'établissement porte déjà
- Déclencheur : `objets_rachetes_20_nature_du_rachat` : refuse des conditions de dépôt hors d'un dépôt, un dépôt sans elles, et une part de prix vide hors d'un dépôt ou d'un lot hétérogène
