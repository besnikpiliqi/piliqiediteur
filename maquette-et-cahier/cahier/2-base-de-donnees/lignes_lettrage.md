# lignes_lettrage

- Niveau : Société
- Partie : societe/lettrage
- Reprend : nouvelle
- Rôle : une ligne d'écriture réunie par un lettrage, avec le montant qu'il en solde.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:43-45, demandes-repetees.md:20, vitesse-et-tables-de-totaux.md:72, conservation-et-effacements.md:18, tables-de-la-base-suite.md:27
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Lecture : comptable

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| lettrage_id | → lettrages | non | — | lettrage |
| ligne_ecriture_id | → lignes_ecriture | non | — | ligne validée |
| montant | centimes(-99999999999999,99999999999999) | non | — | montant lettré, positif au débit, négatif au crédit |

- Unique : (societe_id, lettrage_id, ligne_ecriture_id)
- Contrôle : `lignes_lettrage_montant_non_nul` : `montant <> 0`
- Index : (societe_id, ligne_ecriture_id, lettrage_id) — lettre d'une ligne au grand livre et au FEC, et lettrage en vigueur d'une ligne
- Déclencheur : `lignes_lettrage_20_ligne_permise` : refuse une ligne au brouillard, d'un autre compte ou d'un autre compte auxiliaire que le lettrage, déjà dans un lettrage en vigueur, un montant du mauvais côté ou au-delà de celui de la ligne, et une ligne d'une annulation
