# beneficiaires_effectifs

- Niveau : Cabinet
- Partie : cabinet/identification-du-client
- Reprend : nouvelle
- Rôle : un bénéficiaire effectif du client d'un dossier, saisi par le cabinet.
- Règles : equipe-du-cabinet.md:30,49,50,76, tables-de-la-base-suite.md:19, isolation-et-lectures.md:49, conservation-et-effacements.md:34, donnees-personnelles.md:49
- Droits : ajouter, modifier (lien_id, au)
- Formulaire : nom, prenoms, date_naissance, nationalite, part, modalite_controle, du, au
- Conservation : cinq ans après la fin de la relation avec le client ou le refus de la mission, relation par relation, puis supprimé par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| lien_id | → relations_dossier | non | — | lien de la relation où la vigilance se range |
| nom | texte(1,150) | non | — | nom |
| prenoms | texte(1,150) | non | — | prénoms |
| date_naissance | jour | oui | — | date de naissance |
| nationalite | texte(2,2) | oui | — | code ISO du pays |
| part | entier(0,1000000) | oui | — | part du capital ou des droits de vote, en millionièmes (250000 pour 25 %) |
| modalite_controle | texte(1,255) | oui | — | contrôle exercé autrement que par une part |
| du | jour | non | — | début, tel que le cabinet le connaît |
| au | jour | oui | — | fin ; vide tant qu'il l'est |
| saisi_par_id | → users | non | — | membre du cabinet qui l'a saisi |
| saisi_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Clé : (societe_id, dossier_id, lien_id) → relations_dossier (societe_id, dossier_id, lien_id)
- Contrôle : `beneficiaires_effectifs_nom_ecrit` : `nom ~ '\S' AND prenoms ~ '\S'` — jamais des espaces seuls
- Contrôle : `beneficiaires_effectifs_pays_forme` : `nationalite IS NULL OR nationalite ~ '^[A-Z]{2}$'` — code de deux lettres
- Contrôle : `beneficiaires_effectifs_part_ou_controle` : `num_nonnulls(part, modalite_controle) >= 1` — il l'est par une part ou par un autre contrôle
- Contrôle : `beneficiaires_effectifs_dates_dans_l_ordre` : `au IS NULL OR au >= du`
- Index : (societe_id, dossier_id, du DESC, id DESC) — bénéficiaires effectifs d'un dossier et leur historique
- Figé : toujours : dossier_id, nom, prenoms, date_naissance, nationalite, part, modalite_controle, du, saisi_par_id, saisi_par_nom — une correction finit la ligne et en ajoute une autre
- Figé : quand `au IS NOT NULL` : au — une fin notée ne change plus
- Déclencheur : `beneficiaires_effectifs_20_relation_du_dossier` : refuse une ligne hors du lien actif de son dossier, et tout changement de lien autre que le passage de l'ancienne relation, sans fin notée, à la nouvelle à la reliaison du dossier
