# modeles_repetes

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : nouvelle
- Rôle : modèle d'une facture qui revient, qui prépare un brouillon à chaque date prévue.
- Règles : documents-de-vente.md:116-121, tableau-de-bord.md:22
- Droits : ajouter, modifier
- Formulaire : client_id, rythme, jour_du_mois, premiere_date, fin_le, nombre_factures, periode, conditions_paiement, notes
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| client_id | → clients | non | — | client identifié de l'établissement, jamais le client comptoir |
| auteur_id | → users | non | — | compte au nom de qui se prépare chaque brouillon ; qui le modifie le devient |
| rythme | liste(mois, trimestre, semestre, annee) | non | — | rythme des factures |
| jour_du_mois | petit(1,28) | oui | — | jour de la préparation ; vide : le dernier jour du mois |
| premiere_date | jour | non | — | première date prévue |
| fin_le | jour | oui | — | dernière date possible ; vide sans date de fin |
| nombre_factures | petit(1,999) | oui | — | nombre de factures à préparer ; vide sans nombre |
| periode | liste(a_echoir, echue) | non | — | période de la prestation : elle commence à la date prévue, ou finit la veille |
| conditions_paiement | texte(1,1000) | oui | — | conditions de paiement reprises sur chaque brouillon |
| notes | texte(1,2000) | oui | — | texte libre repris sur chaque brouillon |
| statut | liste(actif, suspendu, arrete) | non | actif | actif, suspendu, ou arrêté à la main ou à sa fin |
| prochaine_date | jour | oui | — | prochain brouillon à préparer, avancé dans la transaction de chaque préparation ; vide pour un modèle arrêté |
| a_revoir | liste(client_archive, client_anonymise, client_limite, fiche_indisponible, auteur_sans_droit) | oui | — | raison pour laquelle le brouillon prévu n'a pas pu se préparer ; vidée à la correction |

- Contrôle : `modeles_repetes_une_seule_fin` : `num_nonnulls(fin_le, nombre_factures) <= 1 AND (fin_le IS NULL OR fin_le >= premiere_date)` — aucune fin, une date ou un nombre
- Contrôle : `modeles_repetes_prochaine_date` : `(statut = 'arrete') = (prochaine_date IS NULL) AND (prochaine_date IS NULL OR prochaine_date >= premiere_date)`
- Contrôle : `modeles_repetes_a_revoir_actif` : `a_revoir IS NULL OR statut <> 'arrete'`
- Index : (etablissement_id, statut, prochaine_date, id) — liste des modèles répétés, filtre « Statut »
- Index : (etablissement_id, auteur_id, prochaine_date, id) — modèles d'un vendeur
- Index : (etablissement_id, prochaine_date) où `statut = 'actif'` — tâche qui prépare les brouillons
- Index : (etablissement_id, prochaine_date, id) où `a_revoir IS NOT NULL` — « Modèle répété à revoir » de l'« À faire »
- Figé : quand `statut = 'arrete'` : toute la ligne — un modèle arrêté ne reprend pas
- Déclencheur : `modeles_repetes_20_client_identifie` : refuse le client comptoir
