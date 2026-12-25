# traces_evenements

- Niveau : Établissement
- Partie : etablissement/caisse-securisee
- Reprend : `database/migrations/2026_10_14_100004_create_traces_evenements_table.php`
- Rôle : l'adresse IP et le navigateur d'un événement du registre signé, rangés à part de son contenu signé.
- Règles : emails-audit-fichiers.md:52, conservation-et-effacements.md:23
- Droits : ajouter, supprimer
- Formulaire : aucune
- Conservation : un an, puis supprimée
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| enregistrement_fiscal_id | → enregistrements_fiscaux | non | — | événement du registre |
| ip | texte(2,45) | oui | — | adresse IP |
| agent_utilisateur | texte(1,500) | oui | — | navigateur, tel qu'il se nomme |

- Unique : (etablissement_id, enregistrement_fiscal_id)
- Contrôle : `traces_evenements_une_trace` : `num_nonnulls(ip, agent_utilisateur) >= 1` — jamais une ligne vide
- Index : (etablissement_id, created_at) — tâche qui supprime les traces de plus d'un an
- Déclencheur : `traces_evenements_20_suppression_au_terme` : refuse la suppression d'une trace de moins d'un an
