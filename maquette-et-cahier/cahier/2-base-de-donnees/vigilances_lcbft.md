# vigilances_lcbft

- Niveau : Cabinet
- Partie : cabinet/identification-du-client
- Reprend : nouvelle
- Rôle : la vigilance anti-blanchiment d'un dossier : à l'entrée en relation puis à chaque revue, l'identité du client, son niveau de risque, les diligences et la décision ; aucune colonne ne dit qu'une déclaration de soupçon a été faite.
- Règles : equipe-du-cabinet.md:24,30,49-51,68,76, tables-de-la-base-suite.md:19, cabinets-suite.md:28,37,51, isolation-cabinets.md:38,52, isolation-et-lectures.md:49, conservation-et-effacements.md:34, donnees-personnelles.md:49
- Droits : ajouter, modifier (lien_id, decision, accord_par_id, accord_par_nom, accord_le, remplacee_le)
- Formulaire : faite_le, niveau, personne_politiquement_exposee, pays_liste, diligences, motif_du_niveau, decision
- Conservation : cinq ans après la fin de la relation avec le client ou le refus de la mission, relation par relation, puis supprimée par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| lien_id | → relations_dossier | non | — | lien de la relation où la vigilance se range |
| faite_le | jour | non | — | date réelle de la vigilance, saisie ; `created_at` dit celle de l'enregistrement |
| denomination | texte(1,255) | non | — | dénomination du client, copiée de son identité légale |
| forme_juridique | texte(1,100) | oui | — | forme juridique, copiée de même |
| immatriculation | texte(1,150) | oui | — | immatriculation, copiée de même |
| adresse_siege | texte(1,500) | oui | — | adresse du siège, copiée de même |
| representant_legal | texte(1,255) | oui | — | représentant légal, copié de même |
| identite_source | liste(rne, sirene) | non | — | registre national des entreprises, ou répertoire Sirene |
| identite_lue_le | instant | non | — | date de la lecture de cette source |
| niveau | liste(faible, moyen, eleve) | non | — | niveau de risque choisi par le signataire, jamais précoché |
| personne_politiquement_exposee | booléen | non | — | le client ou son bénéficiaire effectif est une personne politiquement exposée |
| pays_liste | booléen | non | — | un pays listé est en cause |
| renforcee | calculé booléen : `niveau = 'eleve' OR personne_politiquement_exposee OR pays_liste` | non | — | « Vigilance renforcée », sinon « Vigilance standard » |
| diligences | texte(1,10000) | oui | — | diligences consignées par le signataire |
| motif_du_niveau | texte(1,1000) | oui | — | motif d'un niveau changé à une revue |
| decision | liste(acceptee, refusee, en_attente_accord) | non | — | accepter ou garder la mission, la refuser, ou attendre l'accord exigé |
| accord_par_id | → users | oui | — | responsable du dispositif ou propriétaire qui donne son accord |
| accord_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| accord_le | instant | oui | — | accord exigé pour une personne politiquement exposée ou un pays listé |
| prochaine_revue_le | jour | oui | — | date de la revue suivante, d'après le délai du niveau ; vide sans délai réglé |
| revue_par_id | → users | non | — | signataire du dossier |
| revue_par_nom | texte(1,255) | non | — | son nom à cet instant |
| remplacee_le | instant | oui | — | revue suivante de la même relation |

- Unique : `vigilances_lcbft_une_en_cours_par_relation` : (societe_id, lien_id) où `remplacee_le IS NULL`
- Clé : (societe_id, dossier_id, lien_id) → relations_dossier (societe_id, dossier_id, lien_id)
- Contrôle : `vigilances_lcbft_accord_entier` : `num_nonnulls(accord_par_id, accord_par_nom, accord_le) IN (0, 3) AND (accord_le IS NULL OR personne_politiquement_exposee OR pays_liste)` — un accord a son auteur et sa date, là où il est exigé
- Contrôle : `vigilances_lcbft_accord_exige` : `CASE WHEN personne_politiquement_exposee OR pays_liste THEN decision <> 'acceptee' OR accord_le IS NOT NULL ELSE decision <> 'en_attente_accord' END AND (accord_le IS NULL OR decision = 'acceptee')` — la mission ne s'accepte ni ne se garde sans l'accord exigé
- Contrôle : `vigilances_lcbft_revue_apres` : `prochaine_revue_le IS NULL OR prochaine_revue_le > faite_le` — la revue suivante vient après
- Index : (societe_id, dossier_id, faite_le DESC, id DESC) — vigilance d'un dossier et son historique
- Index : (societe_id, prochaine_revue_le) où `remplacee_le IS NULL AND prochaine_revue_le IS NOT NULL` — revues échues, « À faire » du signataire et du responsable du dispositif
- Index : (societe_id, niveau, id) où `remplacee_le IS NULL` — registre de la vigilance, dossiers par niveau de risque
- Index : (societe_id, id) où `remplacee_le IS NULL AND decision = 'en_attente_accord'` — accords à donner
- Figé : toujours : dossier_id, faite_le, denomination, forme_juridique, immatriculation, adresse_siege, representant_legal, identite_source, identite_lue_le, niveau, personne_politiquement_exposee, pays_liste, diligences, motif_du_niveau, prochaine_revue_le, revue_par_id, revue_par_nom — une vigilance enregistrée ne se réécrit pas : une revue en ajoute une autre
- Figé : quand `decision <> 'en_attente_accord'` : decision, accord_par_id, accord_par_nom, accord_le — une décision prise et son accord ne se reprennent pas
- Déclencheur : `vigilances_lcbft_20_auteur_et_accord` : refuse un auteur qui n'est pas le signataire valable du dossier, un accord d'un autre que le responsable du dispositif ou le propriétaire, et une date de vigilance à venir
- Déclencheur : `vigilances_lcbft_20_niveau_change_motive` : refuse sans motif un niveau différent de celui de la vigilance qu'elle remplace
- Déclencheur : `vigilances_lcbft_20_relation_du_dossier` : refuse une vigilance hors du lien actif de son dossier, et tout changement de lien autre que le passage de l'ancienne relation, sans fin notée, à la nouvelle à la reliaison du dossier
