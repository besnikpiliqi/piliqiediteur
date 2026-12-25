# revisions_cycle

- Niveau : Cabinet
- Partie : cabinet/controles
- Reprend : nouvelle
- Rôle : la feuille maîtresse d'un cycle dans la révision d'un exercice d'un dossier : la version du réglage qu'elle suit et sa conclusion ; ses soldes se lisent chez le client, son état se calcule à la lecture.
- Règles : methodes-du-cabinet.md:19,21,37,42,43,46,47,49,51-55, isolation-cabinets.md:30, isolation-et-lectures.md:49, tables-de-la-base.md:47,53, tables-de-la-base-suite.md:16, equipe-du-cabinet.md:72,74, vitesse-et-tables-de-totaux.md:42, demandes-repetees.md:27
- Droits : ajouter, modifier (cycle_revision_id, revue_analytique_id, conclusion, conclue_le, conclue_par_id, conclue_par_nom)
- Formulaire : conclusion
- Conservation : dix ans, sans purge, même après la fin du lien

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| exercice_clos_le | jour | non | — | date de clôture de l'exercice révisé, qui le désigne chez le client |
| code | texte(1,40) | non | — | repère du cycle dans le réglage du cabinet |
| cycle_revision_id | → cycles_revision | oui | — | version du cycle, fixée au premier visa de l'exercice ; vide, le réglage en vigueur vaut |
| revue_analytique_id | → reglages_cabinet | oui | — | pourcentage de la revue analytique, fixé au même visa ; vide quand le cabinet n'en a réglé aucun |
| conclusion | texte(1,2000) | oui | — | conclusion du cycle |
| conclue_le | instant | oui | — | dernière écriture de la conclusion |
| conclue_par_id | → users | oui | — | son auteur |
| conclue_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : (societe_id, dossier_id, exercice_clos_le, code)
- Clé : (societe_id, cycle_revision_id, code) → cycles_revision (societe_id, id, code)
- Contrôle : `revisions_cycle_conclusion_signee` : `num_nonnulls(conclusion, conclue_le, conclue_par_id, conclue_par_nom) IN (0, 4)`
- Contrôle : `revisions_cycle_revue_analytique_fixee` : `revue_analytique_id IS NULL OR cycle_revision_id IS NOT NULL`
- Figé : toujours : dossier_id, exercice_clos_le, code
- Figé : quand `cycle_revision_id IS NOT NULL` : cycle_revision_id, revue_analytique_id — le premier visa fixe le réglage pour tout l'exercice
- Déclencheur : `revisions_cycle_20_reglage_de_l_exercice` : refuse deux versions du réglage ou deux revues analytiques dans la révision d'un même exercice, une version qui n'est pas celle en vigueur au premier visa, et un réglage d'une autre nature que la revue analytique
- Déclencheur : `revisions_cycle_20_feuille_ouverte` : refuse une conclusion sur une feuille visée, après la signature de l'attestation de l'exercice, ou d'un autre que le collaborateur comptable, le chef de mission ou le signataire du dossier
- Déclencheur : `revisions_cycle_20_dossier_lie` : refuse toute écriture dans un dossier au lien terminé
