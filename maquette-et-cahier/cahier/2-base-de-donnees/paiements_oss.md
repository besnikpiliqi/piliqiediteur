# paiements_oss

- Niveau : Société
- Partie : societe/guichet-unique-oss
- Reprend : nouvelle
- Rôle : chaque paiement noté d'une déclaration du guichet unique (OSS) ; une correction est une nouvelle note, qui remplace celle qu'elle désigne.
- Règles : guichet-unique-oss.md:68-71,74,82,86,92, comptabilite-cloture-banque-et-tresorerie.md:36, tables-de-la-base-suite.md:27
- Droits : ajout seul
- Formulaire : paye_le, montant, reference_virement, motif
- Conservation : dix ans, sans effacement
- Lecture : comptable
- Auteurs : notee_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| declaration_id | → declarations_fiscales | non | — | déclaration notée en vigueur quand le paiement se note |
| trimestre | jour | non | — | premier jour de son trimestre ; les paiements d'un trimestre comptent pour toutes les versions de sa déclaration |
| paye_le | jour | non | — | date du paiement |
| montant | centimes(0,999999999999) | non | — | montant payé ; zéro pour une note qui en annule une autre |
| reference_virement | texte(1,140) | non | — | référence du virement, qui cite le numéro de référence unique de la déclaration |
| remplace_id | → paiements_oss | oui | — | note que celle-ci remplace, d'une autre déclaration s'il le faut ; seule une note que rien ne remplace compte |
| motif | texte(1,500) | oui | — | motif de la correction |
| notee_par_nom | texte(1,500) | non | — | nom de qui l'a noté, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : (societe_id, remplace_id)
- Clé : (societe_id, declaration_id, trimestre) → declarations_fiscales (societe_id, id, periode_du)
- Contrôle : `paiements_oss_correction_motivee` : `(remplace_id IS NULL) = (motif IS NULL) AND (remplace_id IS NULL OR remplace_id <> id)` — une correction a son motif
- Contrôle : `paiements_oss_montant_d_un_paiement` : `montant > 0 OR remplace_id IS NOT NULL` — seule une correction ramène un paiement à zéro
- Index : (societe_id, trimestre, id) — page « Guichet unique (OSS) » : paiements d'une déclaration, reste à payer, état et retard
- Index : (societe_id, montant, paye_le) — paiement noté proposé contre une opération de banque du même montant
- Déclencheur : `paiements_oss_20_apres_le_depot` : refuse un paiement dont la déclaration n'est pas celle du guichet unique, notée et en vigueur, une date à venir, et toute note d'une société suspendue, résiliée, révoquée ou close
- Déclencheur : `paiements_oss_20_correction_permise` : refuse de remplacer une note affectée à une opération de banque par une note d'un autre montant ou d'un autre trimestre, tant que son affectation n'est pas défaite
- Déclencheur : `paiements_oss_20_auteur_permis` : refuse une note d'un autre compte que le propriétaire et, s'il voit la TVA de la société, l'expert-comptable déclaré ou le chef de mission du cabinet lié
