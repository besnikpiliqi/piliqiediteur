# Partie 18 · Tables supprimées

L'ancien site de démonstration disparaît : sa démonstration est désormais la maquette, une page à part qui ne touche à aucune base. Ses tables, celles de la base du registre et celles de la base de démonstration disparaissent avec leurs migrations ; aucune donnée réelle n'existe.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| `site_de_la_base` | Site (globale) | supprimée | Elle marquait une base comme site réel ou démonstration. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `demonstrations` | Société | supprimée | Les démonstrations demandées par une société. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `messages_vers_la_demonstration` | Société | supprimée | Les ordres envoyés au registre des démonstrations. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.modeles` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les bases modèles. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.copies` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les copies de démonstration. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.liens` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les liens de démonstration. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.temoins` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les témoins de démonstration. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.messages_recus` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les ordres reçus des sites. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.archives` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : les archives des démonstrations. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.jobs` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : sa file d'attente. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.job_batches` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : ses lots de tâches. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.failed_jobs` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : ses tâches en échec. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.cache` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : son cache. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `registre.cache_locks` | Autre base | supprimée | Base du registre des démonstrations (database/migrations-registre) : ses verrous. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `demonstration.comptes_du_bandeau` | Autre base | supprimée | Base de démonstration (database/migrations-demonstration) : les comptes du bandeau. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |
| `demonstration.courriels_de_la_demonstration` | Autre base | supprimée | Base de démonstration (database/migrations-demonstration) : les courriels montrés. Ancien site de démonstration, remplacé par la maquette (décision du 7 décembre 2026). |

## `site_de_la_base`

- Ancien nom : `site_de_la_base`
- Niveau : Site (globale) · portée `GLOBALE`
- État : supprimée : Elle marquait une base comme site réel ou démonstration. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `demonstrations`

- Ancien nom : `demonstrations`
- Niveau : Société · portée `SOCIETE`
- État : supprimée : Les démonstrations demandées par une société. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `messages_vers_la_demonstration`

- Ancien nom : `messages_vers_la_demonstration`
- Niveau : Société · portée `SOCIETE`
- État : supprimée : Les ordres envoyés au registre des démonstrations. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `registre.modeles`

- Ancien nom : `modeles`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : les bases modèles. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `registre.copies`

- Ancien nom : `copies`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : les copies de démonstration. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `registre.liens`

- Ancien nom : `liens`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : les liens de démonstration. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `registre.temoins`

- Ancien nom : `temoins`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : les témoins de démonstration. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `registre.messages_recus`

- Ancien nom : `messages_recus`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : les ordres reçus des sites. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `registre.archives`

- Ancien nom : `archives`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : les archives des démonstrations. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `registre.jobs`

- Ancien nom : `jobs`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : sa file d'attente. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `registre.job_batches`

- Ancien nom : `job_batches`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : ses lots de tâches. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `registre.failed_jobs`

- Ancien nom : `failed_jobs`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : ses tâches en échec. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `registre.cache`

- Ancien nom : `cache`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : son cache. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `registre.cache_locks`

- Ancien nom : `cache_locks`, base registre
- Niveau : Autre base
- État : supprimée : Base du registre des démonstrations (database/migrations-registre) : ses verrous. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `demonstration.comptes_du_bandeau`

- Ancien nom : `comptes_du_bandeau`, base démonstration
- Niveau : Autre base
- État : supprimée : Base de démonstration (database/migrations-demonstration) : les comptes du bandeau. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## `demonstration.courriels_de_la_demonstration`

- Ancien nom : `courriels_de_la_demonstration`, base démonstration
- Niveau : Autre base
- État : supprimée : Base de démonstration (database/migrations-demonstration) : les courriels montrés. L'ancien site de démonstration disparaît (décision du 7 décembre 2026) : la démonstration publique est la maquette, qui ne touche à aucune base.

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.
