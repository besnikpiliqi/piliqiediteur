# tetes_journal_audit

- Niveau : Société et établissement
- Partie : commun/emails-audit-et-fichiers
- Reprend : `database/migrations/2026_10_02_100009_create_tetes_journal_audit_table.php`
- Rôle : la dernière entrée de chaque chaîne du journal d'audit, ligne que verrouille le geste qui en ajoute une.
- Règles : tables-de-la-base.md:163,165,173, emails-audit-fichiers.md:39,43
- Droits : ajouter, modifier (sequence, empreinte)
- Formulaire : aucune
- Conservation : sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| categorie | liste(operations, acces, connexions, verification) | non | — | catégorie de la chaîne |
| sequence | grand(0,9223372036854775807) | non | 0 | rang de la dernière entrée ; 0 avant la première |
| empreinte | texte(64,64) | oui | — | empreinte de chaîne de la dernière entrée |

- Unique : `tetes_journal_audit_une_par_chaine` : (societe_id, etablissement_id, categorie) nuls égaux
- Contrôle : `tetes_journal_audit_empreinte_de_l_entree` : `(sequence = 0) = (empreinte IS NULL)` — une chaîne commencée a son empreinte
- Figé : toujours : categorie — une tête garde sa chaîne
- Déclencheur : `tetes_journal_audit_20_avance_d_un_rang` : refuse tout rang qui ne suit pas celui d'avant
