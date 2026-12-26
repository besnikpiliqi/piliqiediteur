### operations_juridiques

- Niveau : Cabinet
- Partie : cabinet/juridique
- Reprend : nouvelle
- Rôle : une décision des associés d'un client que le cabinet programme, avec sa date et sa forme prévues ; la décision signée est une ligne de la société.
- Règles : MIS15,18,32,34,50, EQC41,72,74, ISC30, ISO49, TAB47,53, TBS16
- Droits : ajouter, modifier (objet, forme, prevue_le)
- Formulaire : nature, exercice_clos_le, objet, forme, prevue_le
- Conservation : dix ans, sans purge, même après la fin du lien ; « Effacer maintenant » d'un cabinet parti l'efface par la fonction des effacements

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| nature | liste(approbation_comptes, autre) | non | — | approbation des comptes, ou autre décision |
| exercice_clos_le | jour | oui | — | date de clôture de l'exercice à approuver, qui le désigne chez le client |
| objet | texte(1,255) | oui | — | objet d'une autre décision |
| forme | liste(assemblee, consultation_ecrite, acte_unanime, associe_unique) | non | — | assemblée, consultation écrite, acte signé de tous les associés, ou décision de l'associé unique |
| prevue_le | jour | non | — | date prévue de la décision |
| programmee_par_id | → users | non | — | juriste ou signataire qui l'a programmée |
| programmee_par_nom | texte(1,255) | non | — | son nom à cet instant |

- Unique : `operations_juridiques_une_approbation` : (societe_id, dossier_id, exercice_clos_le) où `nature = 'approbation_comptes'`
- Contrôle : `operations_juridiques_de_sa_nature` : `(nature = 'approbation_comptes') = (exercice_clos_le IS NOT NULL) AND (nature = 'autre') = (objet IS NOT NULL)`
- Index : (societe_id, dossier_id, prevue_le DESC, id DESC) — onglet « Juridique » d'un dossier, et page « Juridique » de l'espace du cabinet
- Figé : toujours : dossier_id, nature, exercice_clos_le, programmee_par_id, programmee_par_nom
- Déclencheur : `operations_juridiques_20_role_et_partage` : refuse toute écriture d'un autre que le juriste ou le signataire du dossier, sans le partage « juridique » du client, ou dans un dossier au lien terminé, et une consultation écrite ou un acte signé de tous que la société n'a pas coché prévus par ses statuts
