# `series_factures_editeur`

- Partie : [1 · Socle : sociétés, établissements, comptes](partie-01-socle.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Étape 12 (L83) ; module 24 de la maquette : série de numéros des factures de l'éditeur propre à chaque société facturée (AB1)

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : SerieFacturesEditeur · aucun scope (table de l'éditeur, lue seulement dans son espace)
- État : nouvelle
- Source : Étape 12 (L83) ; module 24 de la maquette : série de numéros des factures de l'éditeur propre à chaque société facturée (AB1)
- Rôle : La série des factures de l'éditeur pour une société : un préfixe propre, qui ne dit rien de l'ordre ni du nombre des inscriptions, et son prochain numéro.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `id` | bigint identité | non | — | clé primaire |
| `societe_id` | bigint | non | — | société facturée |
| `code` | varchar(12) | non | — | préfixe de la série, tiré au hasard à la première facture |
| `prochain_numero` | bigint | non | 1 |  |
| `created_at` | timestamptz | non | — | instant de l'inscription |

- Unicités : 
  - (societe_id)
  - (code)
- Clés étrangères : 
  - societe_id → societes (id)
- Contraintes : 
  - `series_factures_editeur_code_lisible` : `code ~ '^[A-Z0-9]{6,12}$'`
  - `series_factures_editeur_numero_positif` : `prochain_numero >= 1`
- Déclencheurs : 
  - `series_factures_editeur_sans_suppression_delete`
  - `series_factures_editeur_sans_suppression_truncate`
  - `series_factures_editeur_code_figee`
- Hors de `BelongsToSociete` : la série est une donnée de facturation de l'éditeur, que seule écrit la facturation mensuelle (commande planifiée, sans société active) et que seul lit l'espace de l'éditeur ; aucun écran d'une société ne la lit. Chaque lecture et chaque écriture filtrent explicitement par `societe_id` (`CLAUDE.md`, point 2), la facturation sous verrou de la ligne de la société qu'elle facture ; le contrôle de la nuit est dans `0-controle-verifier-isolation.md`, « Tables de l'éditeur hors des scopes ».
