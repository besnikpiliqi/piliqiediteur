# honoraires_dossier

- Niveau : Cabinet
- Partie : cabinet/mission
- Reprend : nouvelle
- Rôle : un honoraire que fixe une lettre de mission, hors taxe : forfait de chaque période, provision, temps passé, travail en plus ou honoraire lié à un résultat.
- Règles : equipe-du-cabinet.md:67,68,72,77, production-comptable-du-cabinet.md:28,41, methodes-du-cabinet.md:60,61, isolation-et-lectures.md:49, tables-de-la-base.md:47, tables-de-la-base-suite.md:16
- Droits : ajouter, modifier (mission_id, montant_ht, taux_horaire, periodicite, facturation, conditions), supprimer
- Formulaire : nature, mission_id, montant_ht, taux_horaire, periodicite, facturation, conditions
- Conservation : avec sa lettre, dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| lettre_mission_id | → lettres_mission | non | — | lettre qui le porte |
| mission_id | → missions_dossier | oui | — | mission de cette lettre ; vide : toutes ses missions |
| nature | liste(forfait, provision, temps, travail_en_plus, resultat) | non | — | nature de l'honoraire |
| montant_ht | centimes(1,99999999999) | oui | — | montant hors taxe de chaque période du forfait, ou de la provision |
| taux_horaire | centimes(1,99999999) | oui | — | taux horaire hors taxe |
| periodicite | liste(mois, trimestre, annee) | oui | — | période du forfait, ou du temps à facturer |
| facturation | liste(debut, fin) | oui | — | forfait facturé au début ou à la fin de chaque période |
| conditions | texte(1,2000) | oui | — | ce qui se convient pour un travail en plus, ou le résultat fixé d'avance |

- Unique : (societe_id, lettre_mission_id, mission_id, nature) nuls égaux
- Clé : (societe_id, dossier_id, lettre_mission_id) → lettres_mission (societe_id, dossier_id, id)
- Clé : (societe_id, dossier_id, lettre_mission_id, mission_id) → missions_dossier (societe_id, dossier_id, lettre_mission_id, id)
- Contrôle : `honoraires_dossier_de_sa_nature` : `CASE nature WHEN 'forfait' THEN num_nonnulls(montant_ht, periodicite, facturation) = 3 AND taux_horaire IS NULL WHEN 'provision' THEN montant_ht IS NOT NULL AND num_nonnulls(taux_horaire, periodicite, facturation) = 0 WHEN 'temps' THEN num_nonnulls(taux_horaire, periodicite) = 2 AND num_nonnulls(montant_ht, facturation) = 0 WHEN 'travail_en_plus' THEN conditions IS NOT NULL AND num_nonnulls(montant_ht, periodicite, facturation) = 0 ELSE num_nonnulls(conditions, mission_id) = 2 AND num_nonnulls(montant_ht, taux_horaire, periodicite, facturation) = 0 END` — un honoraire lié à un résultat dit sa mission et le résultat fixé d'avance
- Figé : toujours : dossier_id, lettre_mission_id, nature
- Déclencheur : `honoraires_dossier_20_lettre_en_preparation` : refuse d'ajouter, de changer ou de supprimer un honoraire d'une lettre que le cabinet a signée, ou d'un dossier au lien terminé
- Déclencheur : `honoraires_dossier_20_resultat_permis` : refuse un honoraire lié à un résultat sur une mission autre que juridique ou de conseil
