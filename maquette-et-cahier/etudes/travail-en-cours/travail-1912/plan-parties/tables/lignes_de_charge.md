### lignes_de_charge

- Niveau : Société et établissement
- Partie : societe/charges
- Reprend : `database/migrations/2026_10_15_100003_create_lignes_de_charge_table.php`
- Rôle : une ligne d'une charge, d'un taux et d'une nature, avec sa TVA déductible ; celles d'un avoir et d'une extourne portent le signe de leur charge.
- Règles : CHT14,22,37,38,47,61-74,78,79,95,96, PRR14,16-18,20,22, TEX27, CCB33
- Droits : ajouter, modifier (rang, nature, affectation, taux, ht, tva, tva_autoliquidee, ttc, pourcentage, prorata, tva_deductible, tva_a_verifier, immobilisation, immeuble, compte_du_bien_id, duree_mois, mise_en_service_le, beneficiaire, nature_article), supprimer
- Formulaire : nature, affectation, taux, ht, tva, ttc, pourcentage, tva_deductible, immobilisation, immeuble, compte_du_bien_id, duree_mois, mise_en_service_le, beneficiaire, nature_article
- Conservation : dix ans, sans effacement ; celles d'une charge qui n'est pas validée se suppriment avec elle

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| charge_id | → charges | non | — | charge, dont la ligne porte l'établissement, vide pour « Toute la société » |
| portee | calculé grand : `coalesce(etablissement_id, 0)` | non | — | établissement de la ligne, ou 0 quand il est vide ; toujours celle de sa charge |
| rang | petit(1,999) | non | — | rang dans la charge |
| nature | liste(toute_nature, vehicule_tourisme, vehicule_tourisme_excepte, vehicule_utilitaire, carburant_gazole_essence, carburant_gpl_gaz_naturel, carbureacteur, recharge_electrique, logement, logement_de_fonction, transport_personnes, transport_permanent_du_personnel, cadeau) | oui | — | nature, qui donne la part déductible proposée, que propose le type de la charge ; vide : à choisir, exigée pour valider ; « excepté » : véhicule de tourisme dont la TVA se déduit ; « de fonction » : logement de qui doit résider sur le lieu de travail |
| affectation | liste(taxees, exonerees, mixte) | oui | — | ventes auxquelles la ligne sert, dans une société mixte seulement ; vide sans TVA ou à 0 % |
| taux | taux(0,2000) | oui | — | taux de TVA en vigueur à la date de la pièce ; vide : « sans TVA » |
| ht | centimes(-99999999999,99999999999) | non | — | HT de la pièce ; sans TVA, montant entier de la ligne |
| tva | centimes(-99999999999,99999999999) | non | 0 | TVA que la pièce facture ; 0 pour une ligne autoliquidée |
| tva_autoliquidee | centimes(-99999999999,99999999999) | non | 0 | TVA que la société doit elle-même, HT × taux, arrondie une fois |
| ttc | centimes(-99999999999,99999999999) | non | — | TTC de la pièce |
| pourcentage | petit(0,100) | oui | — | part déductible de la nature, que qui valide corrige ; vide sans TVA, à 0 % ou sans nature |
| prorata | petit(0,100) | oui | — | prorata de déduction appliqué à une ligne mixte, copié à la validation |
| tva_deductible | centimes(-99999999999,99999999999) | non | 0 | TVA × pourcentage × prorata, arrondie une seule fois, ou montant corrigé par qui valide |
| tva_a_verifier | booléen | non | false | « TVA à vérifier » : montant confirmé à plus d'un centime du calcul |
| immobilisation | booléen | non | false | « Immobilisation », que qui valide confirme |
| immeuble | booléen | non | false | « Immeuble » |
| compte_du_bien_id | → comptes | oui | — | compte d'immobilisation du bien, que la fiche reprend, exigé pour valider une ligne « Immobilisation » |
| duree_mois | petit(1,1200) | oui | — | durée d'amortissement proposée à la fiche d'immobilisation, exigée comme le compte |
| mise_en_service_le | jour | oui | — | date de mise en service, pour la même fiche, exigée comme le compte |
| beneficiaire | texte(1,120) | oui | — | bénéficiaire d'un cadeau, exigé pour valider |
| beneficiaire_cle | clé(beneficiaire) | oui | — | ce nom sans casse ni accents |
| nature_article | texte(1,80) | oui | — | nature d'article d'un cadeau, exigée pour valider |
| nature_article_cle | clé(nature_article) | oui | — | cette nature sans casse ni accents |

- Unique : (societe_id, charge_id, rang)
- Clé : (societe_id, charge_id, portee) → charges (societe_id, id, portee) — garde seule l'égalité des établissements : `portee` n'étant jamais vide, elle vaut pour un établissement comme pour « Toute la société »
- Contrôle : `lignes_de_charge_ttc` : `ttc = ht + tva AND (tva = 0 OR tva_autoliquidee = 0) AND (coalesce(taux, 0) > 0 OR (tva = 0 AND tva_autoliquidee = 0))` — sans taux, aucune TVA
- Contrôle : `lignes_de_charge_un_seul_signe` : `least(ht, tva, tva_autoliquidee, tva_deductible) >= 0 OR greatest(ht, tva, tva_autoliquidee, tva_deductible) <= 0`
- Contrôle : `lignes_de_charge_deductible` : `abs(tva_deductible) <= abs(tva + tva_autoliquidee) AND (tva_deductible = 0 OR (nature IS NOT NULL AND affectation IS DISTINCT FROM 'exonerees'))` — jamais plus que la TVA de la ligne, ni rien avant de choisir sa nature
- Contrôle : `lignes_de_charge_part_d_une_tva` : `(pourcentage IS NOT NULL) = (nature IS NOT NULL AND coalesce(taux, 0) > 0) AND (affectation IS NULL OR coalesce(taux, 0) > 0) AND (prorata IS NULL OR affectation IS NOT DISTINCT FROM 'mixte')` — une ligne sans TVA ou à 0 % n'est jamais mixte
- Contrôle : `lignes_de_charge_immobilisation` : `immobilisation OR (NOT immeuble AND num_nonnulls(compte_du_bien_id, duree_mois, mise_en_service_le) = 0)`
- Contrôle : `lignes_de_charge_cadeau` : `nature IS NOT DISTINCT FROM 'cadeau' OR num_nonnulls(beneficiaire, nature_article) = 0` — seul un cadeau a un bénéficiaire et une nature d'article
- Index : (societe_id, beneficiaire_cle, nature_article_cle, charge_id) où `nature = 'cadeau'` — cumul des cadeaux d'un bénéficiaire par année et par nature d'article, dans toute la société, par la fonction de la base qui valide un cadeau
- Index : (societe_id, charge_id) où `affectation = 'mixte'` — régularisation des lignes mixtes de l'année au prorata définitif, dans toute la société, par la fonction de la base qui le confirme
- Index : (societe_id, id) où `immobilisation` — immobilisations de la carte du prorata
- Figé : toujours : charge_id — l'établissement ne se change qu'avec celui de la charge, par `changer_l_etablissement_d_une_charge`
- Déclencheur : `lignes_de_charge_20_charge_modifiable` : refuse d'ajouter, de changer ou de supprimer une ligne d'une charge validée
- Déclencheur : `lignes_de_charge_20_taux_en_vigueur` : refuse, hors une ligne d'extourne, copie de celle qu'elle annule, un taux qui n'est pas en vigueur à la date de la pièce ni, pour un avoir, celui d'une ligne de sa charge, tout taux pour un établissement hors des territoires de la TVA, une TVA autoliquidée sans cas d'autoliquidation, et une affectation dans une société qui n'est pas mixte à la date de la pièce, hors celle qu'une ligne d'avoir garde de sa charge
