# demandes_personnes

- Niveau : Société et établissement
- Partie : societe/donnees-personnelles
- Reprend : nouvelle
- Rôle : la demande d'une personne sur ses données, son échéance et sa réponse.
- Règles : donnees-personnelles.md:18-26,31,33-36,58, tableau-de-bord.md:55, vitesse-et-tables-de-totaux.md:78,80, demandes-repetees.md:30, conservation-et-effacements.md:42
- Droits : ajouter, modifier (etat, natures, recue_le, prolongee_mois, prolongee_le, prolongee_motif, prolongee_par_id, prolongee_par_nom, donnees_gardees, etablissements_vises, notee_le, notee_par_id, notee_par_nom, repondue_le, repondue_par_id, repondue_par_nom, reponse_chemin, reponse_empreinte)
- Formulaire : personne_nom, personne_email, natures, recue_le, canal, prolongee_mois, prolongee_motif, donnees_gardees
- Conservation : la fonction des effacements vide la personne et la réponse cinq ans après celle-ci ; la ligne reste avec son état et ses dates

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| etat | liste(transmise, recue, prolongee, faite, faite_en_partie, refusee) | non | recue | « transmise » par l'éditeur attend d'être notée |
| personne_nom | texte(1,150) | oui | — | nom de la personne ; vide une fois effacé |
| personne_email | texte(3,254) | oui | — | son adresse e-mail, si elle la donne |
| natures | liste de texte | non | — | droits demandés : acces, rectification, effacement, limitation, opposition, portabilite |
| canal | liste(courrier, email, comptoir, telephone, editeur, autre) | non | — | par où elle est arrivée |
| texte_transmis | texte(1,10000) | oui | — | texte de la demande que l'éditeur transmet |
| transmise_le | instant | oui | — | instant de cette transmission |
| recue_le | jour | oui | — | jour de la réception, au calendrier du territoire du siège ; vide tant qu'une demande transmise n'est pas notée |
| echeance_le | calculé jour : `((recue_le + interval '1 month')::date + make_interval(months => coalesce(prolongee_mois, 0)::int))::date` | oui | — | un mois après la réception, au même quantième ou au dernier jour du mois, plus la prolongation |
| prolongee_mois | petit(1,2) | oui | — | mois de prolongation |
| prolongee_le | instant | oui | — | instant de la prolongation |
| prolongee_motif | texte(1,1000) | oui | — | son motif |
| prolongee_par_id | → users | oui | — | qui l'a notée |
| prolongee_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| donnees_gardees | liste de texte | non | '{}' | données gardées, chaque code disant la donnée, son motif et son terme : documents, livre_police, paie, echanges, facture_due, devis_sans_reponse, brouillon, droit_en_justice |
| client_id | → clients | oui | — | fiche d'où la demande a été notée |
| etablissements_vises | liste de uuid | non | '{}' | établissements que vise une demande notée dans l'espace de la société |
| notee_le | instant | oui | — | instant de la note |
| notee_par_id | → users | oui | — | qui l'a notée |
| notee_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| repondue_le | instant | oui | — | instant de la réponse |
| repondue_par_id | → users | oui | — | qui a répondu |
| repondue_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| reponse_chemin | texte(1,255) | oui | — | clé du PDF de la réponse dans le stockage |
| reponse_empreinte | texte(64,64) | oui | — | son SHA-256 |
| effacee_le | instant | oui | — | instant où la fonction des effacements a vidé la demande |

- Contrôle : `demandes_personnes_listes_connues` : `cardinality(natures) >= 1 AND natures <@ ARRAY['acces', 'rectification', 'effacement', 'limitation', 'opposition', 'portabilite']::text[] AND donnees_gardees <@ ARRAY['documents', 'livre_police', 'paie', 'echanges', 'facture_due', 'devis_sans_reponse', 'brouillon', 'droit_en_justice']::text[]`
- Contrôle : `demandes_personnes_transmise_par_l_editeur` : `(canal = 'editeur') = (transmise_le IS NOT NULL) AND (texte_transmis IS NULL OR canal = 'editeur') AND (etat <> 'transmise' OR canal = 'editeur')`
- Contrôle : `demandes_personnes_notee_entiere` : `num_nonnulls(recue_le, notee_le, notee_par_id, notee_par_nom) = CASE etat WHEN 'transmise' THEN 0 ELSE 4 END`
- Contrôle : `demandes_personnes_prolongation_entiere` : `num_nonnulls(prolongee_mois, prolongee_le, prolongee_motif, prolongee_par_id, prolongee_par_nom) IN (0, 5) AND (etat <> 'prolongee' OR prolongee_le IS NOT NULL) AND (etat NOT IN ('transmise', 'recue') OR prolongee_le IS NULL)`
- Contrôle : `demandes_personnes_reponse_entiere` : `num_nonnulls(repondue_le, repondue_par_id, repondue_par_nom) = CASE WHEN etat IN ('faite', 'faite_en_partie', 'refusee') THEN 3 ELSE 0 END AND num_nonnulls(reponse_chemin, reponse_empreinte) = CASE WHEN repondue_le IS NOT NULL AND effacee_le IS NULL THEN 2 ELSE 0 END AND (reponse_empreinte IS NULL OR reponse_empreinte ~ '^[0-9a-f]{64}$')`
- Contrôle : `demandes_personnes_partie_motivee` : `etat <> 'faite_en_partie' OR cardinality(donnees_gardees) >= 1`
- Contrôle : `demandes_personnes_de_son_etablissement` : `(etablissement_id IS NULL) = (client_id IS NULL) AND (etablissement_id IS NULL OR cardinality(etablissements_vises) = 0)` — la demande notée depuis une fiche ne dit aucun autre établissement
- Contrôle : `demandes_personnes_nommee_ou_videe` : `CASE WHEN effacee_le IS NULL THEN personne_nom IS NOT NULL AND personne_nom ~ '\S' ELSE repondue_le IS NOT NULL AND num_nonnulls(personne_nom, personne_email, texte_transmis) = 0 END`
- Index : (societe_id, etat, echeance_le) où `etat IN ('transmise', 'recue', 'prolongee')` — « À faire » et e-mail à huit jours de l'échéance
- Index : (societe_id, created_at DESC, id DESC) — « Données personnelles », cinquante par page
- Index : (societe_id, etablissement_id, created_at DESC, id DESC) où `etablissement_id IS NOT NULL` — demandes que voit le responsable d'un établissement
- Index : (societe_id, repondue_le) où `repondue_le IS NOT NULL AND effacee_le IS NULL` — fonction des effacements, cinq ans après la réponse
- Figé : toujours : canal, transmise_le, client_id
- Figé : quand `notee_le IS NOT NULL` : recue_le, notee_le, notee_par_id, notee_par_nom
- Figé : quand `prolongee_le IS NOT NULL` : prolongee_mois, prolongee_le, prolongee_motif, prolongee_par_id, prolongee_par_nom — une demande se prolonge une seule fois
- Figé : quand `repondue_le IS NOT NULL` : etat, natures, donnees_gardees, etablissements_vises, repondue_le, repondue_par_id, repondue_par_nom — une réponse donnée ne change plus
- Déclencheur : `demandes_personnes_20_dans_les_delais` : refuse une prolongation notée après l'échéance, un vidage moins de cinq ans après la réponse ou hors de la fonction des effacements, tout autre changement du fichier d'une réponse donnée, et toute suppression
- Déclencheur : `demandes_personnes_20_note_permise` : refuse une demande notée par un autre compte que le propriétaire, l'administrateur de tous les établissements ou le responsable de l'établissement de la fiche
