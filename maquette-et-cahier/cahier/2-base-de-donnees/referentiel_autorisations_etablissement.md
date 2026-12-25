# referentiel_autorisations_etablissement

- Niveau : Site (globale)
- Partie : etablissement/equipe-de-l-etablissement
- Reprend : `database/migrations/2026_10_02_095000_create_referentiel_autorisations_magasin_table.php` (`referentiel_autorisations_magasin`)
- Rôle : la liste fermée des cases qui se cochent : à un compte dans un établissement, à un administrateur pour la société, à un comptable pour son client, et les partages d'un dossier.
- Règles : tables-de-la-base.md:30, comptes-et-equipe.md:53, comptes-et-equipe.md:54, comptes-et-equipe.md:55, comptes-et-equipe.md:56, comptes-et-equipe.md:59, comptes-et-equipe.md:60, comptes-et-equipe.md:62, comptes-et-equipe.md:63, cabinet-hors-des-etablissements.md:16, cabinet-hors-des-etablissements.md:38, cabinets.md:58, cabinets.md:61
- Droits : lecture seule
- Formulaire : aucune
- Conservation : sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| espace | liste(etablissement, societe, cabinet, partage) | non | — | où la case se coche : affectation, autorisation de société, case du comptable, ou partage du dossier |
| cle | texte(1,60) | non | — | clé de la case |
| libelle | texte(1,200) | non | — | libellé montré dans la grille |
| ordre | petit(1,500) | non | — | rang dans la grille |
| famille | liste(commune, articles) | oui | — | famille d'une case d'établissement ; « articles » ne se coche que là où « Revente d'articles » est cochée |
| modele_vendeur | booléen | non | false | case précochée par le modèle du vendeur |
| modele_observateur | booléen | non | false | case précochée par le modèle de l'observateur |
| cochee_au_depart | booléen | non | false | case du comptable cochée à la naissance du lien |

- Unique : (espace, cle)
- Contrôle : `referentiel_autorisations_cle_forme` : `cle ~ '^[a-z][a-z_]*(\.[a-z_]+)*$'` — minuscules, points et tirets bas
- Contrôle : `referentiel_autorisations_famille_d_un_etablissement` : `(espace = 'etablissement') = (famille IS NOT NULL)` — la famille ne vaut que pour une case d'établissement
- Contrôle : `referentiel_autorisations_modeles_d_un_etablissement` : `espace = 'etablissement' OR NOT (modele_vendeur OR modele_observateur)` — les modèles aussi
- Contrôle : `referentiel_autorisations_depart_du_comptable` : `espace = 'cabinet' OR NOT cochee_au_depart` — seules les cases du comptable naissent cochées
