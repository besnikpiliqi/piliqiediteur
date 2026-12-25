# preparations_modele_repete

- Niveau : Établissement
- Partie : etablissement/factures
- Reprend : nouvelle
- Rôle : préparation du brouillon d'un modèle répété pour une date prévue ; la facture la désigne, et un brouillon supprimé ne se prépare plus.
- Règles : documents-de-vente.md:119
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| modele_repete_id | → modeles_repetes | non | — | modèle |
| date_prevue | jour | non | — | date prévue du brouillon préparé |

- Unique : (etablissement_id, modele_repete_id, date_prevue)
