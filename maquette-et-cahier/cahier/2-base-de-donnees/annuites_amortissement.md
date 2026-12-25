# annuites_amortissement

- Niveau : Société
- Partie : societe/immobilisations
- Reprend : nouvelle
- Rôle : la dotation aux amortissements d'une immobilisation pour un exercice, proposée par PILIQI, puis validée ou corrigée.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:30,33, comptabilite.md:19, demandes-repetees.md:20, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (jours, dotation, ecriture_id, validee_par_nom, lien_id, cabinet_id, validee_par_id, validee_par_cabinet_id), supprimer
- Formulaire : dotation
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Lecture : comptable
- Auteurs : validee_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| immobilisation_id | → immobilisations | non | — | fiche amortie |
| exercice_id | → exercices | non | — | exercice de la dotation |
| jours | petit(1,720) | non | — | jours amortis dans l'exercice, sur une année de 360 jours |
| dotation | centimes(0,999999999999) | non | — | dotation de l'exercice, linéaire ; le cumul et la valeur nette s'additionnent à la lecture |
| ecriture_id | → ecritures | oui | — | écriture d'inventaire validée ; vide tant que la dotation est proposée |
| validee_par_nom | texte(1,500) | oui | — | nom de qui l'a validée, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : (societe_id, immobilisation_id, exercice_id)
- Contrôle : `annuites_amortissement_validation_entiere` : `(ecriture_id IS NULL) = (validee_par_nom IS NULL) AND (ecriture_id IS NULL) = (num_nonnulls(validee_par_id, validee_par_cabinet_id) = 0)`
- Figé : toujours : immobilisation_id, exercice_id
- Déclencheur : `annuites_amortissement_20_dans_la_valeur` : refuse une dotation dont le cumul, amortissements antérieurs compris, dépasse la valeur de la fiche, et une dotation d'une fiche sans durée ou sans mise en service
- Déclencheur : `annuites_amortissement_20_avant_l_arrete` : refuse tout changement et toute suppression une fois les comptes de l'exercice arrêtés, et la suppression d'une dotation validée
