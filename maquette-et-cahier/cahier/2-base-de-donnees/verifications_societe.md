# verifications_societe

- Niveau : Société et établissement
- Partie : societe/verification
- Reprend : `database/migrations/2026_10_02_100011_create_verifications_societe_table.php`
- Rôle : un contrôle de la société ou d'un de ses établissements dans un registre public, ou l'examen de ses pièces par l'éditeur, avec son résultat.
- Règles : inscription-et-verification.md:20,23,25,33,41,53,54,56,58, cabinets.md:20,23, societe-et-etablissements.md:23, emails-audit-fichiers.md:110,111,115, conservation-et-effacements.md:33
- Droits : ajout seul
- Formulaire : aucune
- Conservation : cinq ans après la fin de la relation ou la clôture de l'inscription (`societes.verification_conservee_jusqu_au`), puis supprimée par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| objet | liste(sirene, rne, pieces) | non | — | répertoire Sirene, registre national des entreprises, ou pièces déposées |
| resultat | liste(concluant, negatif) | non | — | un registre muet n'écrit rien |
| motif | texte(1,500) | oui | — | raison d'un résultat négatif, montrée à la société |
| donnees | json | oui | — | réponses retenues du registre, sous les seules clés etat, denomination, categorie_juridique, creation_le, code_activite, nomenclature_activite, adresse, code_postal, code_commune, ville, siret, representant_legal et diffusion_partielle ; aucune ligne n'y est citée |
| depot | petit(1,2) | oui | — | dépôt de pièces examiné |

- Unique : `verifications_societe_une_decision_par_depot` : (societe_id, depot) où `depot IS NOT NULL`
- Contrôle : `verifications_societe_negatif_motive` : `resultat = 'concluant' OR motif IS NOT NULL` — un refus dit sa raison
- Contrôle : `verifications_societe_depot_examine` : `(objet = 'pieces') = (depot IS NOT NULL) AND (objet = 'pieces') = (donnees IS NULL)` — l'examen vise un dépôt, un registre rend des données
- Contrôle : `verifications_societe_etablissement_au_sirene` : `etablissement_id IS NULL OR objet = 'sirene'` — un établissement se contrôle au répertoire Sirene
- Contrôle : `verifications_societe_donnees_connues` : `donnees IS NULL OR (jsonb_typeof(donnees) = 'object' AND donnees - ARRAY['etat', 'denomination', 'categorie_juridique', 'creation_le', 'code_activite', 'nomenclature_activite', 'adresse', 'code_postal', 'code_commune', 'ville', 'siret', 'representant_legal', 'diffusion_partielle'] = '{}'::jsonb)` — aucune autre clé
- Index : (societe_id, etablissement_id, created_at DESC, id DESC) — page « Vérification » : dernier contrôle de la société et de chaque établissement
