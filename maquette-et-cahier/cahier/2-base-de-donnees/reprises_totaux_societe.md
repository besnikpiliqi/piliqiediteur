# reprises_totaux_societe

- Niveau : Société
- Partie : etablissement/tableau-de-bord
- Reprend : nouvelle
- Rôle : écart trouvé par le contrôle de la nuit dans un total de la société, et sa reprise, que dit pendant 30 jours la page qui montre ce total.
- Règles : vitesse-et-tables-de-totaux.md:18-19
- Droits : ajouter, modifier (refait_le)
- Formulaire : aucune
- Conservation : dix ans, sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| total | liste(lignes_a_lettrer, place_documents, commissions_mois, totaux_factures_jour, totaux_paie_mois, totaux_temps_jour, dossiers_cabinet) | non | — | total trouvé en écart |
| jour | jour | oui | — | jour du total en écart ; vide pour un total sans jour |
| ecart | grand(-99999999999999,99999999999999) | non | — | écart corrigé, en centimes, en octets pour la place des documents, ou en nombre pour un total qui compte des factures |
| trouve_le | instant | non | — | instant du contrôle de la nuit qui a trouvé l'écart |
| refait_le | instant | oui | — | instant où le total est refait et vérifié ; vide : la page dit « Contrôle échoué » |

- Contrôle : `reprises_totaux_societe_ecart_reel` : `ecart <> 0` — un total juste n'a pas de reprise
- Contrôle : `reprises_totaux_societe_refait_apres` : `refait_le IS NULL OR refait_le >= trouve_le`
- Index : (societe_id, total, trouve_le DESC) — message de la page qui montre ce total
- Index : (trouve_le) où `refait_le IS NULL` — totaux que le contrôle de la nuit suivante reprend, et alerte de l'éditeur
- Figé : toujours : total, jour, ecart, trouve_le — un écart trouvé reste écrit
- Figé : quand `refait_le IS NOT NULL` : refait_le — une reprise se fait une fois
