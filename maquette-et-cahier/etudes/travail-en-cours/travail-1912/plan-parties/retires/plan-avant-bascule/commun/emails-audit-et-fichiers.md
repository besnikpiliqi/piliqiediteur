---
paths:
  - "app/Mail/**"
  - "app/Notifications/**"
  - "app/Integrations/Courriel/**"
  - "**/*Export*"
  - "**/*Export*/**"
  - "app/Domain/Tenancy/**/JournalAudit*"
  - "app/Domain/Tenancy/**/TeteJournalAudit*"
  - "app/Domain/Tenancy/**/TraceAudit*"
  - "**/*{Mail,Email,Notification,Relance,Audit,Telechargement}*"
  - "**/*{Mail,Email,Notification,Relance,Audit,Telechargement}*/**"
  - "database/migrations/*_create_journal_audit_table.php"
  - "database/migrations/*_create_tetes_journal_audit_table.php"
  - "database/migrations/*_create_traces_audit_table.php"
---

# E-mails, journal d’audit, exports, téléchargements

Fichier commun des e-mails, du journal d’audit, des exports et des téléchargements ; les fichiers reçus et la place des documents sont dans commun/fichiers-recus-et-place. Il tient les tables de tous du journal d’audit (organisation-du-travail.md:54), nées en L05 : journal_audit, tetes_journal_audit et traces_audit ; chaque partie y inscrit ses gestes par les actions de ce fichier ; la page « Journal d’audit » qui les montre est societe/journal-d-audit. Sans bouton.

## Boutons qui l’ouvrent

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Tâches

- `journal_audit` : chaque geste de chaque partie qui s’inscrit au journal d’audit, dans sa transaction (`emails-audit-fichiers.md:38`, `emails-audit-fichiers.md:39`) ; l’entrée « Connexion » par une tâche en file (`emails-audit-fichiers.md:43`).
- `tetes_journal_audit` : la ligne de tête de la chaîne, verrouillée puis changée avec chaque entrée (`tables-de-la-base.md:165`).
- `traces_audit` : écrite avec l’entrée, puis effacée après un an par la tâche des effacements (`emails-audit-fichiers.md:52`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |

## Boutons qui ouvrent


## Mène à


## Tables

- `journal_audit` : une entrée du journal d'audit d'une société ou d'un cabinet, chaînée par établissement ou par société et par catégorie.
- `tetes_journal_audit` : la dernière entrée de chaque chaîne du journal d'audit, ligne que verrouille le geste qui en ajoute une.
- `traces_audit` : l'adresse IP et le navigateur d'une entrée du journal d'audit, rangés à part de son contenu signé.

## Lot

- L05

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
comptes-et-equipe.md:94
emails-audit-fichiers.md:14
emails-audit-fichiers.md:15
emails-audit-fichiers.md:16
emails-audit-fichiers.md:17
emails-audit-fichiers.md:22
emails-audit-fichiers.md:23
emails-audit-fichiers.md:24
emails-audit-fichiers.md:25
emails-audit-fichiers.md:26
emails-audit-fichiers.md:27
emails-audit-fichiers.md:29
emails-audit-fichiers.md:30
emails-audit-fichiers.md:31
emails-audit-fichiers.md:32
emails-audit-fichiers.md:33
emails-audit-fichiers.md:34
emails-audit-fichiers.md:35
emails-audit-fichiers.md:36
emails-audit-fichiers.md:38
emails-audit-fichiers.md:39
emails-audit-fichiers.md:40
emails-audit-fichiers.md:41
emails-audit-fichiers.md:42
emails-audit-fichiers.md:43
emails-audit-fichiers.md:44
emails-audit-fichiers.md:45
emails-audit-fichiers.md:46
emails-audit-fichiers.md:47
emails-audit-fichiers.md:48
emails-audit-fichiers.md:49
emails-audit-fichiers.md:50
emails-audit-fichiers.md:51
emails-audit-fichiers.md:52
emails-audit-fichiers.md:53
emails-audit-fichiers.md:77
emails-audit-fichiers.md:78
emails-audit-fichiers.md:79
emails-audit-fichiers.md:80
