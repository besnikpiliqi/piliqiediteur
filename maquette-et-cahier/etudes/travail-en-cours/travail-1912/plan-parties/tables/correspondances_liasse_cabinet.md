### correspondances_liasse_cabinet

- Niveau : Cabinet (société du cabinet)
- Partie : cabinet/conseil-et-is
- Reprend : nouvelle
- À faire : outil interne du cabinet (W31), sans clé vers une table passée à la société ; vise cases_formulaires (qui reçoit correspondances_liasse)
- Droits : À RÉGLER
- Règles : W31 conception (d) ; comptabilite-cloture-banque-et-tresorerie.md:21

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| millesime | petit | non | — |  |
| formulaire | texte(20) | non | — |  |
| case_code | texte(20) | non | — |  |
| comptes | texte(255) | non | — | plages de comptes |
| date_effet | instant | non | — | adaptation tracée |
| adaptee_par | → users | non | — | compte auteur |
| adaptee_par_nom | texte(255) | non | — | nom du compte, figé |

- Unique : (societe_id, millesime, formulaire, case_code, date_effet)
- Clé : (millesime, formulaire, case_code) → cases_formulaires (millesime, formulaire, case_code)
- Déclencheur : `correspondances_liasse_cabinet_ajout_seul_delete`
- Déclencheur : `correspondances_liasse_cabinet_ajout_seul_truncate`
- Déclencheur : `correspondances_liasse_cabinet_ajout_seul_update`
