# livres_police

- Niveau : Établissement
- Partie : etablissement/livre-de-police
- Reprend : nouvelle
- Rôle : livre de police d'un établissement « Objets d'occasion », ouvert à la création de la ligne, avec la tête de sa chaîne d'empreintes ; clos, il ne reçoit plus de rachat, mais encore les mentions et les règlements de ses lignes.
- Règles : livre-de-police-et-occasion.md:14-20,24, comptes-et-equipe.md:62, tables-de-la-base.md:173
- Droits : ajouter, modifier (papier_clos_le, papier_lieu, papier_note_par_id, clos_le, clos_par_id, dernier_rang, derniere_empreinte)
- Formulaire : papier_clos_le, papier_lieu
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| declaration_prealable_id | → declarations_prealables | non | — | déclaration préalable en vigueur à l'ouverture |
| ouvert_par_id | → users | non | — | compte qui l'a ouvert |
| papier_clos_le | jour | oui | — | clôture de l'ancien livre papier, au plus tard le jour de l'ouverture de celui-ci |
| papier_lieu | texte(1,255) | oui | — | lieu où l'ancien livre papier est rangé |
| papier_note_par_id | → users | oui | — | compte qui l'a noté |
| clos_le | instant | oui | — | instant de la clôture ; vide : ouvert |
| clos_par_id | → users | oui | — | compte qui l'a clos |
| dernier_rang | entier(0,2147483647) | non | 0 | rang du dernier maillon de la chaîne : ligne, objet, contrat ou mention |
| derniere_empreinte | texte(64) | oui | — | empreinte de ce maillon, que reprend le suivant |

- Unique : `livres_police_un_ouvert` : (etablissement_id) où `clos_le IS NULL`
- Contrôle : `livres_police_papier_entier` : `num_nonnulls(papier_clos_le, papier_lieu, papier_note_par_id) IN (0, 3)`
- Contrôle : `livres_police_cloture_signee` : `(clos_le IS NULL) = (clos_par_id IS NULL)`
- Contrôle : `livres_police_tete_de_chaine` : `(dernier_rang = 0) = (derniere_empreinte IS NULL) AND (derniere_empreinte IS NULL OR derniere_empreinte ~ '^[0-9a-f]{64}$')`
- Index : (etablissement_id, created_at DESC, id DESC) — livres de l'établissement, l'ouvert et les clos
- Figé : toujours : declaration_prealable_id, ouvert_par_id
- Figé : quand `papier_clos_le IS NOT NULL` : papier_clos_le, papier_lieu, papier_note_par_id — l'ancien livre papier se note une seule fois
- Figé : quand `clos_le IS NOT NULL` : papier_clos_le, papier_lieu, papier_note_par_id, clos_le, clos_par_id — un livre clos ne se rouvre pas
- Déclencheur : `livres_police_20_ouverture_permise` : refuse un livre dans un établissement sans « Objets d'occasion », sous une déclaration remplacée, ou dont l'ancien livre papier est clos après son ouverture
- Déclencheur : `livres_police_20_chaine_avance` : refuse une tête de chaîne qui recule, qui saute un rang ou qui change sans maillon nouveau
- Déclencheur : `livres_police_20_jamais_supprime` : refuse la suppression d'un livre
