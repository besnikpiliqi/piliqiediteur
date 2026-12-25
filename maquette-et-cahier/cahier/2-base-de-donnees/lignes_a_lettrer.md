# lignes_a_lettrer

- Niveau : Société
- Partie : societe/lettrage
- Reprend : nouvelle
- Rôle : chaque ligne validée d'un compte lettrable qu'aucun lettrage total ne solde, avec ce qu'il en reste.
- Règles : vitesse-et-tables-de-totaux.md:72, comptabilite-cloture-banque-et-tresorerie.md:43-46, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (restant), supprimer
- Formulaire : aucune
- Conservation : le temps que la ligne reste à lettrer ; l'historique est dans les lettrages
- Lecture : comptable
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| ligne_ecriture_id | → lignes_ecriture | non | — | ligne validée, hors les à-nouveaux que donne la clôture : les lignes d'origine restent à lettrer |
| compte_id | → comptes | non | — | son compte |
| tiers_id | → tiers | oui | — | son compte auxiliaire |
| date_ecriture | jour | non | — | sa date |
| restant | centimes(-99999999999999,99999999999999) | non | — | montant qui reste à lettrer, positif au débit, négatif au crédit |

- Unique : (societe_id, ligne_ecriture_id)
- Contrôle : `lignes_a_lettrer_restant_non_nul` : `restant <> 0`
- Index : (societe_id, compte_id, tiers_id, date_ecriture, id) — page « Lettrage », lettrages proposés, balance âgée et solde du compte `4711` par ligne
- Figé : toujours : ligne_ecriture_id, compte_id, tiers_id, date_ecriture
- Déclencheur : `lignes_a_lettrer_20_copie_de_sa_ligne` : refuse une ligne au brouillard, d'un compte qui ne se lettre pas ou des à-nouveaux d'une clôture, un compte, un compte auxiliaire ou une date qui ne sont pas les siens, et un restant qui n'est pas son montant moins ses lettrages en vigueur
