# tva_collectee_des_cadeaux

- Niveau : Société
- Partie : societe/charges
- Reprend : nouvelle
- Rôle : la TVA qu'une charge validée ajoute à la déclaration en cours : TVA collectée d'un cadeau déjà déduit, ou régularisation d'une ligne mixte au prorata définitif ; écrite par les fonctions de la base qui valident un cadeau et qui confirment un prorata, dans toute la société.
- Règles : charges-et-tva.md:71-74, prorata-et-credit-de-tva.md:18,21, declaration-de-tva.md:61,63, comptabilite.md:57,58, tva-exigible-et-regimes.md:31
- Droits : lecture seule
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Lecture : hors établissement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(cadeau, prorata) | non | — | TVA collectée d'un cadeau, ou régularisation du prorata |
| ligne_de_charge_id | → lignes_de_charge | non | — | ligne de la charge validée |
| prorata_id | → prorata_deduction | oui | — | prorata définitif confirmé, pour une régularisation |
| mois_tva | jour | non | — | premier jour du mois de la déclaration en cours, où elle compte |
| base_ht | centimes(0,99999999999) | oui | — | valeur d'achat HT d'un cadeau |
| taux | taux(1,2000) | oui | — | taux du bien, pour un cadeau |
| tva | centimes(-99999999999,99999999999) | non | — | cadeau : TVA collectée, base × taux, arrondie une fois ; prorata : TVA déductible au prorata définitif, arrondie une fois, moins celle déjà déduite, négative quand elle se reverse |

- Unique : `tva_collectee_des_cadeaux_une_fois` : (societe_id, ligne_de_charge_id) où `sorte = 'cadeau'`
- Unique : `tva_collectee_des_cadeaux_un_prorata` : (societe_id, prorata_id, ligne_de_charge_id) où `sorte = 'prorata'`
- Contrôle : `tva_collectee_des_cadeaux_de_sa_sorte` : `CASE sorte WHEN 'cadeau' THEN prorata_id IS NULL AND num_nonnulls(base_ht, taux) = 2 AND tva >= 0 ELSE prorata_id IS NOT NULL AND num_nonnulls(base_ht, taux) = 0 END`
- Contrôle : `tva_collectee_des_cadeaux_premier_jour` : `extract(day FROM mois_tva) = 1`
- Index : (societe_id, mois_tva, sorte) — TVA d'une période dans l'espace de la société ou le dossier du client, page « TVA » et déclaration
- Figé : toujours : toute la ligne
- Déclencheur : `tva_collectee_des_cadeaux_20_ligne_validee` : refuse une ligne d'une charge qui n'est pas validée, un cadeau dont la TVA n'a pas été déduite, et une régularisation d'une ligne qui n'est pas mixte ou d'un prorata qui n'est pas confirmé
