# tva_collectee_des_cadeaux

- Niveau : Société
- Partie : societe/charges
- Reprend : nouvelle
- Rôle : la TVA qu'une charge validée ajoute à la déclaration en cours : TVA collectée d'un cadeau déjà déduit, régularisation d'une ligne mixte au prorata définitif, ou annulation de l'une d'elles quand sa charge se corrige ; écrite par les fonctions de la base qui valident un cadeau, confirment un prorata et corrigent une charge, dans toute la société.
- Règles : charges-et-tva.md:71-74, prorata-et-credit-de-tva.md:18,21, declaration-de-tva.md:61,63, comptabilite.md:57,58, tva-exigible-et-regimes.md:31
- Droits : lecture seule
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Lecture : hors établissement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(cadeau, prorata, annulation) | non | — | TVA collectée d'un cadeau, régularisation du prorata, ou annulation d'une de ces lignes |
| ligne_de_charge_id | → lignes_de_charge | non | — | ligne de la charge validée |
| prorata_id | → prorata_deduction | oui | — | prorata définitif confirmé, pour une régularisation |
| annule_id | → tva_collectee_des_cadeaux | oui | — | ligne que celle-ci annule |
| mois_tva | jour | non | — | premier jour du mois de la déclaration en cours, où elle compte |
| base_ht | centimes(0,99999999999) | oui | — | valeur d'achat HT d'un cadeau |
| taux | taux(1,2000) | oui | — | taux du bien, pour un cadeau |
| tva | centimes(-99999999999,99999999999) | non | — | cadeau : TVA collectée, base × taux, arrondie une fois ; prorata : TVA déductible au prorata définitif, arrondie une fois, moins celle déjà déduite, négative quand elle se reverse ; annulation : l'opposé de la ligne annulée |

- Unique : `tva_collectee_des_cadeaux_une_fois` : (societe_id, ligne_de_charge_id) où `sorte = 'cadeau'`
- Unique : `tva_collectee_des_cadeaux_un_prorata` : (societe_id, prorata_id, ligne_de_charge_id) où `sorte = 'prorata'`
- Unique : `tva_collectee_des_cadeaux_une_annulation` : (societe_id, annule_id) où `annule_id IS NOT NULL`
- Contrôle : `tva_collectee_des_cadeaux_de_sa_sorte` : `CASE sorte WHEN 'cadeau' THEN num_nonnulls(prorata_id, annule_id) = 0 AND num_nonnulls(base_ht, taux) = 2 AND tva >= 0 WHEN 'prorata' THEN prorata_id IS NOT NULL AND num_nonnulls(base_ht, taux, annule_id) = 0 ELSE annule_id IS NOT NULL AND num_nonnulls(prorata_id, base_ht, taux) = 0 END`
- Contrôle : `tva_collectee_des_cadeaux_premier_jour` : `extract(day FROM mois_tva) = 1`
- Index : (societe_id, mois_tva, sorte) — TVA d'une période dans l'espace de la société ou le dossier du client, page « TVA » et déclaration
- Figé : toujours : toute la ligne
- Déclencheur : `tva_collectee_des_cadeaux_20_ligne_validee` : refuse une ligne d'une charge qui n'est pas validée, un cadeau dont la TVA n'a pas été déduite, une régularisation d'une ligne qui n'est pas mixte ou d'un prorata qui n'est pas confirmé, et une annulation d'une annulation, d'une ligne d'une autre charge, ou dont la TVA n'est pas l'opposé de la ligne annulée
