# pieces_paie

- Niveau : Société et établissement
- Partie : societe/remunerations
- Reprend : nouvelle
- Rôle : un fichier de paie d'un mois et d'un établissement employeur : bulletin, journal de paie, fichier de la DSN ou son compte rendu.
- Règles : missions-du-cabinet.md:20-22,24-26,28,29, vitesse-et-tables-de-totaux.md:76,79, donnees-personnelles.md:28,44,60, conservation-et-effacements.md:19, demandes-repetees.md:27, tables-de-la-base.md:48-55
- Lecture : hors établissement
- Droits : ajout seul
- Auteurs : depose_par
- Formulaire : nature, salarie_nom
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| depot_id | → totaux_paie_mois | oui | — | dépôt de paie ; vide pour une pièce de la DSN jointe à part |
| mois | jour | non | — | premier jour du mois de la paie |
| nature | liste(bulletin, journal_paie, fichier_dsn, compte_rendu_dsn) | non | — | nature de la pièce |
| salarie_nom | texte(1,255) | oui | — | salarié d'un bulletin ; vide quand un seul fichier les réunit |
| salarie_cle | clé(salarie_nom) | oui | — | son nom, sans casse ni accents |
| nom_fichier | texte(1,255) | non | — | nom du fichier reçu |
| chemin | texte(1,255) | non | — | clé du fichier dans le stockage |
| taille | grand(1,9223372036854775807) | non | — | octets |
| empreinte | texte(64,64) | non | — | SHA-256 du fichier |
| depose_par_nom | texte(1,255) | non | — | auteur du dépôt, son nom à cet instant |
| depose_par_qualite | liste(proprietaire, expert_comptable, gestionnaire_paie, signataire) | non | — | sa qualité |

- Unique : `pieces_paie_un_journal_par_depot` : (societe_id, depot_id) où `nature = 'journal_paie'`
- Clé : (societe_id, etablissement_id, mois, depot_id) → totaux_paie_mois (societe_id, etablissement_id, mois, id)
- Contrôle : `pieces_paie_d_un_employeur` : `etablissement_id IS NOT NULL`
- Contrôle : `pieces_paie_premier_du_mois` : `extract(day from mois) = 1`
- Contrôle : `pieces_paie_de_sa_nature` : `(depot_id IS NOT NULL OR nature IN ('fichier_dsn', 'compte_rendu_dsn')) AND (salarie_nom IS NULL OR (nature = 'bulletin' AND salarie_nom ~ '\S'))`
- Contrôle : `pieces_paie_empreinte_forme` : `empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `pieces_paie_qualite_de_l_auteur` : `(depose_par_cabinet_id IS NOT NULL) = (depose_par_qualite IN ('gestionnaire_paie', 'signataire'))` — le propriétaire et l'expert-comptable déclaré écrivent par un compte de la société, les autres par le lien
- Index : (societe_id, etablissement_id, mois, nature, id) — « Rémunérations », pièces du mois, vingt par page
- Index : (societe_id, etablissement_id, salarie_cle, mois) où `salarie_nom IS NOT NULL` — « Pièces d'un salarié » et recherche d'une personne
- Déclencheur : `pieces_paie_20_auteur_permis` : refuse un dépôt d'un comptable hors d'un lien actif ou d'une déclaration en cours qui a le partage « paie » et ouvre l'établissement
