# `referentiel_autorisations_cabinet`

- Partie : [3 · Cabinet, dossiers et lien avec le client](partie-03-cabinet-et-dossiers.md)
- Niveau : Site (globale)
- Nom dans le code existant : aucun (nouvelle table)
- Migration existante : aucune (nouvelle table)
- État : nouvelle
- Ce qui change : Décision du 7 décembre 2026 (huit cases) ; RG-M18-07 ; S70

## Description

- Ancien nom : aucun (nouvelle table)
- Niveau : Site (globale) · portée `GLOBALE`
- Modèle et scope : aucun : référentiel
- État : nouvelle
- Source : Décision du 7 décembre 2026 (huit cases) ; RG-M18-07 ; S70
- Rôle : Les huit cases que le client coche pour le cabinet lié ou l'expert-comptable déclaré.

| Colonne | Type | Nul | Défaut | Rôle |
| --- | --- | --- | --- | --- |
| `cle` | varchar(60) | non | — | clé primaire |
| `libelle` | varchar(150) | non | — | libellé de la case |

- Unicités : 
  - clé primaire (cle)
- Clés étrangères : aucune
- Contraintes : aucune
- Déclencheurs : aucun
- Huit lignes, écrites par sa migration de création : factures (toutes celles de l'établissement), paiements, avoirs, clôtures de caisse (toutes), factures d'achat, avoirs fournisseur, charges (« Charges : voir, ajouter, saisir et valider », S131), téléchargement par période.
- Il rend impossible, en base, d'accorder au cabinet la liste des clients, des fournisseurs ou des produits, la saisie d'un achat ou l'ouverture d'un écran d'établissement.
