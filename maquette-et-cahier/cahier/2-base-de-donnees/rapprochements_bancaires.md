# rapprochements_bancaires

- Niveau : Société
- Partie : societe/banque
- Reprend : nouvelle
- Rôle : un état de rapprochement arrêté d'un compte bancaire, à la date de fin d'un relevé.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:41-42,46, demandes-repetees.md:20, vitesse-et-tables-de-totaux.md:73, conservation-et-effacements.md:18, tables-de-la-base-suite.md:27
- Droits : ajout seul
- Formulaire : explication
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Lecture : comptable
- Auteurs : arrete_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| releve_id | → releves_bancaires | non | — | relevé |
| compte_bancaire_id | → comptes_bancaires_societe | non | — | compte bancaire du relevé |
| arrete_au | jour | non | — | date de fin du relevé |
| solde_releve | centimes(-99999999999999,99999999999999) | non | — | solde du relevé, positif quand la banque doit à la société |
| operations_non_affectees | centimes(-99999999999999,99999999999999) | non | — | somme des opérations du relevé pas encore affectées, entrées moins sorties |
| ecritures_absentes | centimes(-99999999999999,99999999999999) | non | — | somme des écritures du compte de banque absentes du relevé, débits moins crédits |
| solde_comptable | centimes(-99999999999999,99999999999999) | non | — | solde du compte de banque, débits moins crédits |
| ecart | calculé centimes : `(solde_releve - operations_non_affectees) - (solde_comptable - ecritures_absentes)` | non | — | écart |
| explication | texte(1,2000) | oui | — | explication écrite, exigée quand l'écart n'est pas nul |
| arrete_par_nom | texte(1,500) | non | — | nom de qui l'arrête, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Clé : (societe_id, releve_id, compte_bancaire_id, arrete_au) → releves_bancaires (societe_id, id, compte_bancaire_id, periode_au)
- Contrôle : `rapprochements_bancaires_ecart_explique` : `ecart = 0 OR explication IS NOT NULL`
- Index : (societe_id, compte_bancaire_id, arrete_au DESC, id DESC) — états d'un compte, le dernier arrêté d'une date valant, et étapes de la clôture
- Déclencheur : `rapprochements_bancaires_20_releve_de_la_banque` : refuse un relevé de « Recettes et dépenses », un relevé sans solde de fin, et des montants qui ne sont pas ceux du relevé et des soldes du compte à cette date
