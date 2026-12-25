# lignes_distribution

- Niveau : Société
- Partie : societe/associes-et-dividendes
- Reprend : nouvelle
- Rôle : la part d'un associé dans une distribution, son paiement et la déclaration 2777 déposée pour lui.
- Règles : missions-du-cabinet.md:18,37-42,49, vitesse-et-tables-de-totaux.md:76, demandes-repetees.md:27, tables-de-la-base.md:48-55
- Lecture : hors établissement
- Droits : ajouter, modifier (dispense_demandee_le, paye_le, en_compte_courant, retenue_prelevement, retenue_prelevements_sociaux, declaration_2777_le, base_2777, prelevement_2777, prelevements_sociaux_2777, piece_2777_chemin, piece_2777_taille, piece_2777_empreinte, note_par_id, note_par_cabinet_id, lien_id, cabinet_id, note_par_nom, note_par_qualite)
- Auteurs : note_par
- Formulaire : montant, motif_hors_prorata, dispense_demandee_le, paye_le, en_compte_courant, retenue_prelevement, retenue_prelevements_sociaux, declaration_2777_le, base_2777, prelevement_2777, prelevements_sociaux_2777
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| distribution_id | → distributions | non | — | distribution |
| associe_id | → associes | non | — | associé |
| associe_nom | texte(1,300) | non | — | son nom à cet instant |
| montant | centimes(0,99999999999999) | non | — | sa part |
| motif_hors_prorata | texte(1,500) | oui | — | motif d'une part qui n'est pas au prorata de ses titres |
| personne_physique_en_france | booléen | non | — | personne physique domiciliée en France à la distribution : rappel de la 2777 et de l'IFU |
| dispense_demandee_le | jour | oui | — | date de la demande de dispense de prélèvement |
| paye_le | jour | oui | — | date du paiement |
| en_compte_courant | booléen | oui | — | payé en compte courant d'associé plutôt que par la banque |
| retenue_prelevement | centimes(0,99999999999999) | oui | — | prélèvement retenu, saisi avec le paiement |
| retenue_prelevements_sociaux | centimes(0,99999999999999) | oui | — | prélèvements sociaux retenus, saisis avec le paiement |
| declaration_2777_le | jour | oui | — | date de dépôt de la 2777 |
| base_2777 | centimes(0,99999999999999) | oui | — | base déclarée |
| prelevement_2777 | centimes(0,99999999999999) | oui | — | prélèvement déclaré |
| prelevements_sociaux_2777 | centimes(0,99999999999999) | oui | — | prélèvements sociaux déclarés |
| piece_2777_chemin | texte(1,255) | oui | — | clé de la pièce dans le stockage |
| piece_2777_taille | grand(1,9223372036854775807) | oui | — | octets |
| piece_2777_empreinte | texte(64,64) | oui | — | son SHA-256 |
| note_par_nom | texte(1,255) | non | — | auteur de la dernière note, son nom à cet instant |
| note_par_qualite | liste(proprietaire, expert_comptable, juriste, signataire) | non | — | sa qualité |

- Unique : (societe_id, distribution_id, associe_id)
- Contrôle : `lignes_distribution_motif_ecrit` : `motif_hors_prorata IS NULL OR motif_hors_prorata ~ '\S'`
- Contrôle : `lignes_distribution_paiement_entier` : `num_nonnulls(paye_le, en_compte_courant, retenue_prelevement, retenue_prelevements_sociaux) IN (0, 4) AND (paye_le IS NULL OR retenue_prelevement + retenue_prelevements_sociaux <= montant)`
- Contrôle : `lignes_distribution_2777_entiere` : `num_nonnulls(declaration_2777_le, base_2777, prelevement_2777, prelevements_sociaux_2777, piece_2777_chemin, piece_2777_taille, piece_2777_empreinte) IN (0, 7) AND (declaration_2777_le IS NULL OR (paye_le IS NOT NULL AND declaration_2777_le >= paye_le)) AND (piece_2777_empreinte IS NULL OR piece_2777_empreinte ~ '^[0-9a-f]{64}$')`
- Contrôle : `lignes_distribution_qualite_de_l_auteur` : `(note_par_cabinet_id IS NOT NULL) = (note_par_qualite IN ('juriste', 'signataire'))` — le propriétaire et l'expert-comptable déclaré écrivent par un compte de la société, les autres par le lien
- Index : (societe_id, paye_le) où `personne_physique_en_france AND paye_le IS NOT NULL AND declaration_2777_le IS NULL` — « À faire », 2777 à déposer
- Index : (societe_id, distribution_id) où `paye_le IS NULL` — « À faire », dividendes décidés à payer
- Index : (societe_id, paye_le, id) où `personne_physique_en_france` — « À faire » de janvier, IFU des paiements de l'année
- Figé : toujours : distribution_id, associe_id, associe_nom, montant, motif_hors_prorata, personne_physique_en_france
- Figé : quand `dispense_demandee_le IS NOT NULL` : dispense_demandee_le
- Figé : quand `paye_le IS NOT NULL` : paye_le, en_compte_courant, retenue_prelevement, retenue_prelevements_sociaux — un paiement se note une fois
- Figé : quand `declaration_2777_le IS NOT NULL` : declaration_2777_le, base_2777, prelevement_2777, prelevements_sociaux_2777, piece_2777_chemin, piece_2777_taille, piece_2777_empreinte
- Déclencheur : `lignes_distribution_20_avec_sa_distribution` : refuse une part ajoutée après la transaction où sa distribution est née
- Déclencheur : `lignes_distribution_20_prorata_ou_motif` : refuse une part qui n'est pas au prorata des titres sans motif, l'arrondi au centime toléré
- Déclencheur : `lignes_distribution_20_auteur_permis` : refuse une note d'un comptable hors d'un lien actif ou d'une déclaration en cours qui a le partage « juridique »
