# distributions

- Niveau : Société
- Partie : societe/associes-et-dividendes
- Reprend : nouvelle
- Rôle : la distribution de dividendes ou l'acompte que prend une décision, avec sa date de mise en paiement.
- Règles : missions-du-cabinet.md:18,37,38,42,49, vitesse-et-tables-de-totaux.md:76, demandes-repetees.md:27, tables-de-la-base.md:48-55
- Lecture : hors établissement
- Droits : ajout seul
- Auteurs : note_par
- Formulaire : montant_total, mise_en_paiement_le, benefice_bilan
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| decision_id | → decisions_associes | non | — | décision qui la prend |
| nature | liste(dividende, acompte) | non | — | dividende, ou acompte sur dividende |
| exercice | jour | non | — | date de clôture de l'exercice distribué ou anticipé |
| montant_total | centimes(1,99999999999999) | non | — | somme distribuée |
| mise_en_paiement_le | jour | non | — | date de mise en paiement |
| justice_chemin | texte(1,255) | oui | — | décision de justice qui prolonge les neuf mois, clé du fichier |
| justice_taille | grand(1,9223372036854775807) | oui | — | octets |
| justice_empreinte | texte(64,64) | oui | — | son SHA-256 |
| bilan_chemin | texte(1,255) | oui | — | bilan certifié d'un acompte, clé du fichier |
| bilan_taille | grand(1,9223372036854775807) | oui | — | octets |
| bilan_empreinte | texte(64,64) | oui | — | son SHA-256 |
| benefice_bilan | centimes(0,99999999999999) | oui | — | bénéfice distribuable de ce bilan |
| note_par_nom | texte(1,255) | non | — | auteur de la note, son nom à cet instant |
| note_par_qualite | liste(proprietaire, expert_comptable, juriste, signataire) | non | — | sa qualité |

- Unique : (societe_id, decision_id)
- Contrôle : `distributions_neuf_mois` : `mise_en_paiement_le <= (exercice + interval '9 months')::date OR justice_chemin IS NOT NULL` — neuf mois au plus après la clôture, sauf décision de justice jointe
- Contrôle : `distributions_justice_entiere` : `num_nonnulls(justice_chemin, justice_taille, justice_empreinte) IN (0, 3) AND (justice_empreinte IS NULL OR justice_empreinte ~ '^[0-9a-f]{64}$')`
- Contrôle : `distributions_acompte_sur_bilan` : `num_nonnulls(bilan_chemin, bilan_taille, bilan_empreinte, benefice_bilan) = CASE nature WHEN 'acompte' THEN 4 ELSE 0 END AND (bilan_empreinte IS NULL OR bilan_empreinte ~ '^[0-9a-f]{64}$') AND (benefice_bilan IS NULL OR montant_total <= benefice_bilan)` — un acompte se note sur un bilan certifié, pour son bénéfice au plus
- Contrôle : `distributions_qualite_de_l_auteur` : `(note_par_cabinet_id IS NOT NULL) = (note_par_qualite IN ('juriste', 'signataire'))` — le propriétaire et l'expert-comptable déclaré écrivent par un compte de la société, les autres par le lien
- Index : (societe_id, exercice, id) — page « Associés et dividendes », distributions d'un exercice
- Déclencheur : `distributions_20_de_sa_decision` : refuse une distribution dont l'exercice, la nature ou le montant n'est pas celui de sa décision, et une décision remplacée
- Déclencheur : `distributions_20_part_de_chacun` : refuse, à la fin de la transaction, une distribution dont le montant n'est pas la somme de ses lignes
- Déclencheur : `distributions_20_auteur_permis` : refuse une note d'un comptable hors d'un lien actif ou d'une déclaration en cours qui a le partage « juridique »
