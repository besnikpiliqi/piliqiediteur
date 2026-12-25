# etablissements_facturation_dossier

- Niveau : Cabinet
- Partie : cabinet/mission
- Reprend : nouvelle
- Rôle : l'historique des établissements de facturation d'un dossier et de sa fiche client dans chacun, par lequel l'onglet « Mission » trouve toutes ses factures d'honoraires ; une ligne naît avec la fiche, ou avec sa reprise à un changement d'établissement.
- Règles : equipe-du-cabinet.md:44,46,63-65,72, tables-de-la-base.md:53, tables-de-la-base-suite.md:20, isolation-et-lectures.md:49, demandes-repetees.md:23
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| etablissement_facturation_id | → etablissements | non | — | établissement du cabinet où se font les factures du dossier depuis cette ligne |
| client_id | grand | non | — | fiche client du dossier dans cet établissement |
| choisi_par_id | → users | non | — | qui a créé la fiche, ou changé l'établissement |
| choisi_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Clé : (etablissement_facturation_id, client_id, dossier_id) → clients (etablissement_id, id, dossier_id)
- Index : (societe_id, dossier_id, id DESC) — onglet « Mission » : fiches du dossier, dont les factures se lisent établissement par établissement
- Déclencheur : `etablissements_facturation_dossier_20_celui_du_dossier` : refuse, à la fin de la transaction, un établissement qui n'est pas celui que porte le dossier, et toute ligne d'un dossier au lien terminé
