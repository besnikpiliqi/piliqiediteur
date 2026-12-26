### periodes_activite

- Niveau : Établissement
- Partie : societe/etablissements
- Reprend : `database/migrations/2026_10_02_100004_create_periodes_activite_table.php`
- Rôle : chaque période où un établissement est ouvert, de sa création ou d'une réouverture à sa fermeture ; elle compte les établissements de l'abonnement et suit une cession.
- Règles : TAB36, SOC25, SOC107, ADM99, ABO28, ABO81, AFO36, VIT91, VIT93, DRE28
- Droits : ajouter, modifier (fin, motif_fin, fermee_par_id, fermee_par_nom, cession_terminee_le, valeur_stock_cede_ht, raison_avant_cession, cession_annulee_le)
- Formulaire : aucune
- Conservation : jamais supprimée

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| debut | instant | non | — | ouverture |
| ouverte_par_id | → users | oui | — | compte qui a ouvert ; vide à l'inscription |
| ouverte_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| fin | instant | oui | — | fermeture ; vide tant que l'établissement est ouvert |
| motif_fin | liste(temporaire, cessation, cession, resiliation_societe, revocation_societe) | oui | — | raison de la fermeture ; une fermeture peut passer ensuite à la cession |
| fermee_par_id | → users | oui | — | compte qui a fermé ou cédé ; vide quand la fermeture vient de PILIQI ou de l'éditeur |
| fermee_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| cession_terminee_le | instant | oui | — | fin de la sortie du stock d'un établissement cédé ; vide pendant « Cession en cours » |
| valeur_stock_cede_ht | centimes(0,99999999999999) | oui | — | valeur HT au coût moyen du stock sorti à la cession, remise au propriétaire |
| raison_avant_cession | liste(temporaire, cessation) | oui | — | raison de la fermeture que la cession a remplacée ; vide quand l'établissement était ouvert |
| cession_annulee_le | instant | oui | — | annulation de la cession par deux opérateurs de l'éditeur |

- Unique : `periodes_activite_une_ouverte` : (etablissement_id) où `fin IS NULL`
- Unique : `periodes_activite_une_cession` : (etablissement_id) où `motif_fin = 'cession' AND cession_annulee_le IS NULL`
- Contrôle : `periodes_activite_fin_motivee` : `(fin IS NULL) = (motif_fin IS NULL) AND (fin IS NULL OR fin >= debut)` — une fin a sa raison et suit le début
- Contrôle : `periodes_activite_auteurs_entiers` : `(ouverte_par_id IS NULL) = (ouverte_par_nom IS NULL) AND (fermee_par_id IS NULL) = (fermee_par_nom IS NULL) AND (fermee_par_id IS NULL OR fin IS NOT NULL)` — un auteur va avec son nom
- Contrôle : `periodes_activite_cession_terminee` : `(cession_terminee_le IS NULL) = (valeur_stock_cede_ht IS NULL) AND (cession_terminee_le IS NULL OR motif_fin = 'cession')` — la valeur du stock se pose à la fin de la cession
- Contrôle : `periodes_activite_cession_annulee` : `(raison_avant_cession IS NULL OR motif_fin = 'cession') AND (cession_annulee_le IS NULL OR (cession_terminee_le IS NOT NULL AND cession_annulee_le >= cession_terminee_le))` — seule une cession finie s'annule
- Index : (societe_id, etablissement_id, debut) — établissements comptés du mois affiché, page « Abonnement »
- Index : (societe_id, fin) — tâche du 1er du mois, périodes d'une société qui touchent le mois écoulé
- Figé : toujours : debut, ouverte_par_id, ouverte_par_nom — une ouverture ne se réécrit pas
- Figé : quand `fin IS NOT NULL` : fin — une fermeture garde son instant
- Figé : quand `motif_fin = 'cession'` : motif_fin, raison_avant_cession, fermee_par_id, fermee_par_nom — la société ne revient pas sur une cession
- Figé : quand `cession_terminee_le IS NOT NULL` : cession_terminee_le, valeur_stock_cede_ht — une cession terminée garde sa valeur
- Figé : quand `cession_annulee_le IS NOT NULL` : toute la ligne
- Déclencheur : `periodes_activite_20_a_la_suite` : refuse une période qui commence avant la fin de la précédente du même établissement, et toute période après une cession qui n'est pas annulée
- Déclencheur : `periodes_activite_20_motif_vers_cession` : refuse de changer le motif d'une période finie autrement que vers la cession, et hors de la dernière période
- Déclencheur : `periodes_activite_20_annulation_permise` : refuse d'annuler une cession sans le geste à deux `annulation_cession` fait dans la même transaction, ou quand un document, un paiement ou un mouvement de stock de l'établissement est postérieur à la fin de la cession
