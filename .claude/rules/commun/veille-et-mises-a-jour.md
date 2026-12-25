---
paths:
  - "app/Filament/**/Pages/Veille*"
  - "tests/Browser/Veille/**"
  - "**/*{VersionDesRegles,VersionsDesRegles,Veille}*"
  - "**/*{VersionDesRegles,VersionsDesRegles,Veille}*/**"
  - "database/migrations/*_create_codes_du_site_table.php"
  - "database/migrations/*_create_versions_des_regles_table.php"
---

# Veille et mises à jour

Page des versions des règles fiscales (en vigueur, à venir, rétroactives), dossiers concernés, documents à vérifier (E3.4, F3.10-13, N3.4, N3.9). Règles : commun/versions-des-regles-fiscales (DEV50-55) et ECR90-91 (commun/ecrans-et-gestes). Table : versions_des_regles.

## Boutons qui l’ouvrent

- « Veille et mises à jour » (entrée de menu) : membres du cabinet
- « Règles fiscales (version) · Veille et mises à jour, au pied du menu » (entrée de menu) : propriétaire, administrateurs, expert-comptable déclaré, membres du cabinet

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Tâches

- `versions_des_regles` : la migration livrée avec le code, validée par l’éditeur avant sa mise en ligne (`DEV52`) ; aucun écran ne saisit une version.
- `codes_du_site` : la migration de création ou une commande de l’éditeur inscrite à son journal (`OUT50`, `OUT55`, `OUT58`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E3.4 | `images-module-03/E3.4-veille-du-cabinet-aucune-version-a-venir`, `images-module-03/E3.4-veille-du-cabinet-versions` | Veille et mises à jour ; Règles appliquées aujourd’hui ; Journal des mises à jour ; Ce qui se met à jour tout seul |
| F3.10 | `images-module-03/F3.10-veille-du-cabinet-validation-par-l-editeur` | Veille et mises à jour ; Règles appliquées aujourd’hui ; Journal des mises à jour ; Ce qui se met à jour tout seul |
| F3.11 | `images-module-03/F3.11-veille-du-cabinet-dossiers-concernes` | Veille et mises à jour ; Règles appliquées aujourd’hui ; Journal des mises à jour ; Ce qui se met à jour tout seul |
| F3.12 | `images-module-03/F3.12-veille-du-cabinet-rien-ne-se-recalcule` | Veille et mises à jour ; Règles appliquées aujourd’hui ; Journal des mises à jour ; Ce qui se met à jour tout seul |
| F3.13 | `images-module-03/F3.13-veille-du-cabinet-taux-des-dom` | Veille et mises à jour ; Règles appliquées aujourd’hui ; Journal des mises à jour ; Ce qui se met à jour tout seul |
| N3.4 | `images-module-03/N3.4-documents-verifier-dossier-vue-cabinet` | Veille et mises à jour ; Règles appliquées aujourd’hui ; Journal des mises à jour ; Ce qui se met à jour tout seul |
| N3.9 | `images-module-03/N3.9-veille-et-mises-a-jour`, `images-module-03/N3.9-veille-et-mises-a-jour-loi-retroactive`, `images-module-03/N3.9-veille-et-mises-a-jour-sans-version-a-venir` | Veille et mises à jour ; À venir ; Ce qui vaut pour votre société ; Journal des versions |
| SP12 | `site-public/SP12-etat-du-service` | Tous les services fonctionnent. ; Les 90 derniers jours, service par service ; Connexion et espace ; Caisse ; Facture électronique par la plateforme agréée ; E-mails ; L’historique des incidents ; E-… |

## Boutons qui ouvrent

- « Voir les documents à vérifier » (E3.4) : N3.4 · Documents à vérifier · cabinet · PILIQI
- « i » (N3.4)
- « Tout » (N3.9)
- « TVA » (N3.9)
- « TGCA » (N3.9)
- « Seuils » (N3.9)
- « Mentions » (N3.9)

## Mène à

- `societe/parametres-fiscaux` : « Voir la liste »

## Tables

- `codes_du_site` : les codes publics que PILIQI lit : codes d'activité des deux nomenclatures, codes de la facture électronique et de l'e-reporting.
- `versions_des_regles` : les versions des règles fiscales de PILIQI, leurs changements datés (taux, seuils, motifs, mentions), et les versions des conditions générales.

## Lot

- L06

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/versions-des-regles-fiscales`, `commun/isolation-cabinets`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
