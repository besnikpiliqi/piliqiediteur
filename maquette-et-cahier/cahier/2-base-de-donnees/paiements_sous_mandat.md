# paiements_sous_mandat

- Niveau : Cabinet
- Partie : cabinet/mission
- Reprend : nouvelle
- Rôle : la note d'un paiement de cotisations ou d'impôt que le cabinet a fait hors de PILIQI au nom du client, sous le mandat spécial de sa lettre de mission.
- Règles : missions-du-cabinet.md:17, equipe-du-cabinet.md:67,72,77, isolation-et-lectures.md:49, tables-de-la-base.md:47, tables-de-la-base-suite.md:16, demandes-repetees.md:27
- Droits : ajout seul
- Formulaire : paye_le, montant, nature, organisme, piece_dossier_id
- Conservation : dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| lettre_mission_id | → lettres_mission | non | — | lettre signée des deux côtés qui porte le mandat spécial |
| nature | liste(cotisations, impot) | non | — | dette payée |
| paye_le | jour | non | — | date du paiement |
| montant | centimes(1,99999999999999) | non | — | montant payé |
| organisme | texte(1,255) | non | — | organisme payé |
| piece_dossier_id | → pieces_dossier | non | — | pièce du paiement |
| note_par_id | → users | non | — | qui l'a noté |
| note_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Unique : (societe_id, piece_dossier_id)
- Clé : (societe_id, dossier_id, lettre_mission_id) → lettres_mission (societe_id, dossier_id, id)
- Clé : (societe_id, dossier_id, piece_dossier_id) → pieces_dossier (societe_id, dossier_id, id)
- Index : (societe_id, dossier_id, paye_le DESC, id DESC) — onglet « Mission », paiements faits sous mandat
- Déclencheur : `paiements_sous_mandat_20_mandat_en_vigueur` : refuse une lettre sans mandat spécial, non signée des deux côtés ou remplacée, une pièce d'une autre nature, un auteur sans rôle dans le dossier ou à la consultation, et un dossier au lien terminé
