# temps_passes

- Niveau : Cabinet
- Partie : cabinet/mon-temps
- Reprend : nouvelle
- Rôle : un temps passé qu'un membre saisit sur un dossier ; une correction est une nouvelle ligne, un retrait marque la sienne.
- Règles : equipe-du-cabinet.md:43,45,46,72,77, production-comptable-du-cabinet.md:28, isolation-et-lectures.md:48,49, isolation-cabinets.md:52, tables-de-la-base.md:47, tables-de-la-base-suite.md:16, vitesse-et-tables-de-totaux.md:39,42, demandes-repetees.md:26
- Droits : ajouter, modifier (corrigee_le, retiree_le, honoraire_id)
- Formulaire : dossier_id, mission_id, jour, minutes, note
- Conservation : dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| mission_id | → missions_dossier | oui | — | mission d'une lettre signée des deux côtés ; vide tant qu'aucune ne l'est |
| user_id | → users | non | — | membre qui a passé ce temps et le saisit |
| jour | jour | non | — | jour du travail |
| minutes | entier(1,1440) | non | — | minutes passées |
| note | texte(1,500) | oui | — | ce qui a été fait |
| corrige_id | → temps_passes | oui | — | saisie du même membre que celle-ci corrige, qui garde l'ancienne valeur |
| corrigee_le | instant | oui | — | corrigée par une autre ligne : elle ne compte plus |
| retiree_le | instant | oui | — | « Retirée le … » : elle ne compte plus |
| honoraire_id | → honoraires_a_facturer | oui | — | honoraires émis qui reprennent ce temps, qui ne se corrige ni ne se retire plus |

- Unique : `temps_passes_corrigee_une_fois` : (societe_id, corrige_id) où `corrige_id IS NOT NULL`
- Clé : (societe_id, dossier_id, mission_id) → missions_dossier (societe_id, dossier_id, id)
- Clé : (societe_id, user_id, corrige_id) → temps_passes (societe_id, user_id, id)
- Clé : (societe_id, dossier_id, honoraire_id) → honoraires_a_facturer (societe_id, dossier_id, id)
- Contrôle : `temps_passes_pas_elle_meme` : `corrige_id IS NULL OR corrige_id <> id`
- Contrôle : `temps_passes_un_seul_sort` : `num_nonnulls(corrigee_le, retiree_le, honoraire_id) <= 1` — corrigée, retirée ou facturée
- Index : (societe_id, user_id, jour DESC, id DESC) — « Mon temps »
- Index : (societe_id, dossier_id, jour DESC, id DESC) — temps d'un dossier, et heures d'une période à facturer
- Figé : toujours : dossier_id, mission_id, user_id, jour, minutes, note, corrige_id — une saisie ne se réécrit pas
- Figé : quand `num_nonnulls(corrigee_le, retiree_le, honoraire_id) > 0` : toute la ligne
- Déclencheur : `temps_passes_20_equipe_et_dossier_lie` : refuse une saisie, une correction ou un retrait d'un autre que son membre, d'un compte sans rôle dans le dossier, sur une mission d'une lettre non signée des deux côtés, ou dans un dossier au lien terminé
- Déclencheur : `temps_passes_20_correction` : refuse une saisie marquée corrigée sans la ligne qui la corrige dans la même transaction, et un temps rattaché à des honoraires qui ne passent pas « Émise » dans la même transaction
