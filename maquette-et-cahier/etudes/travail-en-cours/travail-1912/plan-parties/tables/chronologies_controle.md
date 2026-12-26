### chronologies_controle

- Niveau : Cabinet (société du cabinet)
- Partie : cabinet/conseil-et-is
- Reprend : nouvelle
- À faire : outil interne du cabinet (W31), sans clé vers une table passée à la société ; perd piece_dossier_id (W31)
- Droits : À RÉGLER
- Règles : W31 conception (d)

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier du cabinet |
| mission_id | → missions_dossier | non | — |  |
| nature | texte(10) | non | — | fiscal ou urssaf |
| evenement | texte(150) | non | — |  |
| survenu_le | jour | non | — |  |
| echeance_le | jour | oui | — |  |
| piece_dossier_id | → pieces_dossier | oui | — |  |

