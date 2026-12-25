# traces_audit

- Niveau : Société et établissement
- Partie : commun/emails-audit-et-fichiers
- Reprend : `database/migrations/2026_10_02_100010_create_traces_audit_table.php`
- Rôle : l'adresse IP et le navigateur d'une entrée du journal d'audit, rangés à part de son contenu signé.
- Règles : emails-audit-fichiers.md:43,52,53,116, connexion-et-securite.md:58, conservation-et-effacements.md:23
- Droits : ajouter, supprimer
- Formulaire : aucune
- Conservation : un an, puis supprimée
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| entree_audit_id | → journal_audit | non | — | entrée du journal d'audit |
| ip | texte(2,45) | oui | — | adresse IP |
| agent_utilisateur | texte(1,500) | oui | — | navigateur, tel qu'il se nomme |

- Unique : (societe_id, entree_audit_id)
- Contrôle : `traces_audit_une_trace` : `num_nonnulls(ip, agent_utilisateur) >= 1` — jamais une ligne vide
- Index : (societe_id, created_at) — tâche qui supprime les traces de plus d'un an
- Déclencheur : `traces_audit_20_suppression_au_terme` : refuse la suppression d'une trace de moins d'un an
