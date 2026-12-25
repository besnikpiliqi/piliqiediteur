# soldes_comptes_jour

- Niveau : Établissement
- Partie : societe/ecritures
- Reprend : nouvelle
- Rôle : débit et crédit des lignes validées d'un jour, par compte, compte auxiliaire et journal ; écrits par une fonction de la base dans la transaction de chaque validation, et lus par le comptable par une fonction de la base.
- Règles : vitesse-et-tables-de-totaux.md:18,38,68-70,74, comptabilite.md:35-36,67, comptabilite-cloture-banque-et-tresorerie.md:29,42
- Droits : lecture seule
- Formulaire : aucune
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| exercice_id | → exercices | non | — | exercice |
| compte_id | → comptes | non | — | compte |
| tiers_id | → tiers | oui | — | compte auxiliaire ; vide pour un compte qui n'en a pas |
| journal_id | → journaux | non | — | journal ; l'établissement de la ligne est le sien, le siège pour un journal de la société |
| jour | jour | non | — | date des écritures |
| debit | centimes(0,99999999999999) | non | 0 | somme des débits |
| credit | centimes(0,99999999999999) | non | 0 | somme des crédits |

- Unique : (etablissement_id, exercice_id, compte_id, tiers_id, journal_id, jour) nuls égaux
- Index : (societe_id, exercice_id, compte_id, jour) — balance, centralisation du livre-journal et contrôle de chaque nuit, toute la société
- Index : (societe_id, compte_id, tiers_id, jour) — solde d'ouverture d'un compte au grand livre, et solde du compte de banque de l'état de rapprochement
- Figé : toujours : exercice_id, compte_id, tiers_id, journal_id, jour
- Déclencheur : `soldes_comptes_jour_20_etablissement_du_journal` : refuse une ligne d'un autre établissement que celui de son journal, ou que le siège pour un journal de la société
