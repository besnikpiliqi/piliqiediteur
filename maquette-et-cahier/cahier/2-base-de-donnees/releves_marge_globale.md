# releves_marge_globale

- Niveau : Société
- Partie : societe/tva
- Reprend : nouvelle
- Rôle : le relevé de la marge globale d'une période, une ligne par taux du bien neuf sous un même numéro, calculé une seule fois à la clôture de la période.
- Règles : tva-sur-la-marge.md:37-45, tva-exigible-et-regimes.md:32,81, prix-et-tva.md:146, declaration-de-tva.md:59, demandes-repetees.md:21, isolation-espace-de-la-societe.md:44, isolation-et-lectures.md:40, vitesse-et-tables-de-totaux.md:95
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Lecture : comptable

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| periode_du | jour | non | — | premier jour de la période, celle de la CA3 |
| periode_au | jour | non | — | dernier jour de la période |
| numero | calculé texte : `'RMG-' || EXTRACT(year FROM periode_au)::integer::text || '-' || lpad(EXTRACT(month FROM periode_au)::integer::text, 2, '0')` | non | — | numéro du relevé, tiré du dernier mois de sa période : « RMG-2027-03 » |
| taux_tva | taux(1,2700) | non | — | taux du bien neuf |
| ventes_ttc | centimes(-999999999999,999999999999) | non | — | ventes TTC sur la marge de la période, avoirs déduits, des établissements des territoires de la TVA |
| achats | centimes(-999999999999,999999999999) | non | — | prix d'achat des objets entrés sur la marge dans la période, corrections comprises |
| achats_retires | centimes(-999999999999,999999999999) | non | 0 | valeur d'achat des objets exportés ou vendus « TVA sur le prix total », avoirs déduits, retirée des achats |
| regularisation_stock | centimes(-999999999999,999999999999) | non | 0 | au premier relevé de l'année : baisse de la valeur d'achat du stock sur la marge pendant l'année précédente, ajoutée aux achats ; une hausse est négative |
| excedent_reporte | centimes(0,999999999999) | non | 0 | excédent d'achats du relevé précédent au même taux |
| base | calculé centimes : `GREATEST(ventes_ttc - (achats - achats_retires + regularisation_stock) - excedent_reporte, 0)` | non | — | marge globale, TVA comprise ; nulle quand les achats dépassent les ventes ; le reste des ventes est la part hors marge |
| tva | calculé centimes : `round(GREATEST(ventes_ttc - (achats - achats_retires + regularisation_stock) - excedent_reporte, 0)::numeric * taux_tva / (10000 + taux_tva))` | non | — | TVA de cette marge, arrondie une fois, un demi-centime au centime supérieur ; le HT en est la base moins la TVA |
| excedent | calculé centimes : `GREATEST((achats - achats_retires + regularisation_stock) + excedent_reporte - ventes_ttc, 0)` | non | — | excédent d'achats qui passe à la période suivante, jamais restitué |

- Unique : (societe_id, periode_du, taux_tva)
- Contrôle : `releves_marge_globale_periode_de_la_ca3` : `EXTRACT(day FROM periode_du) = 1 AND EXTRACT(day FROM periode_au + 1) = 1 AND periode_au > periode_du AND periode_au < (periode_du + INTERVAL '3 months')::date AND (EXTRACT(month FROM periode_du) IN (1, 4, 7, 10) OR periode_au < (periode_du + INTERVAL '1 month')::date)` — un mois, un trimestre civil, ou le début d'un trimestre quand la société passe au mensuel
- Contrôle : `releves_marge_globale_stock_en_debut_d_annee` : `regularisation_stock = 0 OR EXTRACT(month FROM periode_du) = 1` — le stock ne corrige que le premier relevé de l'année
- Sans chevauchement : (societe_id, taux_tva) de periode_du à periode_au — un jour n'entre que dans un relevé
- Déclencheur : `releves_marge_globale_20_suite_des_periodes` : refuse un relevé d'une période pas encore finie, qui n'est pas celle de la CA3, qui ne suit pas le relevé précédent ou commence hors de la globalisation, et un excédent reporté autre que celui du relevé précédent au même taux
- Déclencheur : `releves_marge_globale_20_releve_entier` : à la fin de la transaction, refuse un relevé sans un taux qui a une vente, un achat ou un excédent à reporter, et une ligne ajoutée à un relevé né dans une autre transaction ; une période sans rien a sa ligne à zéro, au taux normal
