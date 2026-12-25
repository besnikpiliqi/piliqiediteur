# lignes_ecriture

- Niveau : Société
- Partie : societe/ecritures
- Reprend : nouvelle
- Rôle : une ligne d'une écriture : son compte, son compte auxiliaire, son débit ou son crédit.
- Règles : comptabilite.md:25-31,36,40,72, comptabilite-cloture-banque-et-tresorerie.md:57,61, vitesse-et-tables-de-totaux.md:69,73, conservation-et-effacements.md:18, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (ordre, compte_id, tiers_id, libelle, debit, credit, date_ecriture, journal_id), supprimer
- Formulaire : compte_id, tiers_id, libelle, debit, credit
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Lecture : comptable

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| ecriture_id | → ecritures | non | — | écriture |
| ordre | entier(1,99999) | non | — | rang dans l'écriture |
| compte_id | → comptes | non | — | compte |
| tiers_id | → tiers | oui | — | compte auxiliaire, sur chaque ligne d'un compte de tiers |
| libelle | texte(1,255) | oui | — | libellé propre à la ligne ; vide : celui de l'écriture |
| debit | centimes(0,99999999999999) | non | 0 | débit |
| credit | centimes(0,99999999999999) | non | 0 | crédit |
| date_ecriture | jour | oui | — | date de l'écriture, écrite à sa validation ; vide au brouillard, qui n'entre dans aucun état |
| journal_id | grand | oui | — | journal de l'écriture, écrit de même |

- Unique : (societe_id, ecriture_id, date_ecriture, journal_id, ordre) nuls égaux
- Clé : (societe_id, ecriture_id) → ecritures (societe_id, id)
- Clé : (societe_id, ecriture_id, date_ecriture, journal_id) → ecritures (societe_id, id, date_ecriture, journal_id)
- Contrôle : `lignes_ecriture_d_un_seul_cote` : `debit = 0 OR credit = 0`
- Contrôle : `lignes_ecriture_validee_entiere` : `(date_ecriture IS NULL) = (journal_id IS NULL) AND (date_ecriture IS NULL OR debit + credit > 0)`
- Index : (societe_id, compte_id, date_ecriture, id) — grand livre d'un compte par pages de 50, et lignes d'un compte de banque absentes d'un relevé
- Index : (societe_id, tiers_id, compte_id, date_ecriture, id) — grand livre d'un compte auxiliaire
- Figé : toujours : ecriture_id
- Figé : quand `date_ecriture IS NOT NULL` : toute la ligne — une ligne validée ne change plus
- Déclencheur : `lignes_ecriture_20_compte_permis` : refuse, hors les à-nouveaux et les extournes, un compte archivé ou hors de la liste en vigueur, et, à la validation, un compte auxiliaire absent d'un compte de tiers ou présent sur un autre compte
- Déclencheur : `lignes_ecriture_90_equilibre` : à la fin de la transaction, refuse des lignes dont le nombre, le débit et le crédit ne sont pas ceux de leur écriture, ce qui interdit toute ligne ajoutée à une écriture validée ; refuse une ligne sans date d'une écriture validée, et une ligne datée d'un brouillard
