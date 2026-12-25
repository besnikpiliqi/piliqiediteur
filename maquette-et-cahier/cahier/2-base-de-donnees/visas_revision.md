# visas_revision

- Niveau : Cabinet
- Partie : cabinet/controles
- Reprend : nouvelle
- Rôle : les visas de la révision d'un exercice, chacun avec la version figée de ce qu'il vise : une feuille maîtresse aux niveaux 1 et 2, toute la révision au niveau 3.
- Règles : methodes-du-cabinet.md:19,37,42,49-55, equipe-du-cabinet.md:25-29,33,72,74, isolation-cabinets.md:30, isolation-et-lectures.md:49, tables-de-la-base.md:47,53, tables-de-la-base-suite.md:16, demandes-repetees.md:27, vitesse-et-tables-de-totaux.md:42
- Droits : ajouter, modifier (tombe_le, chute, rouverte_motif, rouverte_par_id, rouverte_par_nom)
- Formulaire : note_synthese, rouverte_motif
- Conservation : dix ans, sans purge, même après la fin du lien

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| dossier_id | → dossiers_cabinet | non | — | dossier |
| exercice_clos_le | jour | non | — | date de clôture de l'exercice révisé |
| revision_cycle_id | → revisions_cycle | oui | — | feuille visée ; vide au niveau 3 |
| niveau | petit(1,3) | non | — | 1 collaborateur comptable, 2 chef de mission, 3 signataire |
| version | entier(1,1000000) | non | — | version de la feuille, ou de la révision, à ce niveau |
| contenu | json | non | — | références json : `ligne` → `feuilles_travail`, `controle` → `controles_revision`, `point` → `points_en_suspens`, `visa` → `visas_revision` ; à un visa d'une feuille, ses comptes avec leurs intitulés, leurs soldes en centimes, leur variation, leur état, leur justification et ses renvois, les contrôles et la date de leur calcul, les diligences, les points, la conclusion, le seuil et la version du réglage ; au niveau 3, les visas de niveau 2 réunis |
| note_synthese | texte(1,8000) | oui | — | note de synthèse du niveau 3 |
| au_titre_de | liste(collaborateur_comptable, chef_de_mission, signataire) | non | — | rôle de qui vise ; au-dessus du niveau quand le dossier n'a pas son titulaire, ce que dit la feuille |
| vise_par_id | → users | non | — | qui vise |
| vise_par_nom | texte(1,255) | non | — | son nom à cet instant |
| tombe_le | instant | oui | — | instant où le visa ne compte plus ; il reste à l'historique |
| chute | liste(a_revoir, rouverte) | oui | — | feuille à revoir, constatée par PILIQI, ou feuille rouverte |
| rouverte_motif | texte(1,1000) | oui | — | motif écrit de la réouverture |
| rouverte_par_id | → users | oui | — | chef de mission ou signataire qui rouvre |
| rouverte_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : `visas_revision_une_version` : (societe_id, dossier_id, exercice_clos_le, revision_cycle_id, niveau, version) nuls égaux
- Unique : `visas_revision_un_en_vigueur` : (societe_id, dossier_id, exercice_clos_le, revision_cycle_id, niveau) nuls égaux où `tombe_le IS NULL`
- Clé : (societe_id, dossier_id, exercice_clos_le, revision_cycle_id) → revisions_cycle (societe_id, dossier_id, exercice_clos_le, id)
- Contrôle : `visas_revision_niveau_3_sur_l_exercice` : `(niveau = 3) = (revision_cycle_id IS NULL) AND (niveau = 3) = (note_synthese IS NOT NULL)`
- Contrôle : `visas_revision_role_du_niveau` : `CASE niveau WHEN 1 THEN true WHEN 2 THEN au_titre_de <> 'collaborateur_comptable' ELSE au_titre_de = 'signataire' END`
- Contrôle : `visas_revision_chute_entiere` : `(tombe_le IS NULL) = (chute IS NULL) AND num_nonnulls(rouverte_motif, rouverte_par_id, rouverte_par_nom) = CASE WHEN chute = 'rouverte' THEN 3 ELSE 0 END` — une réouverture a son motif et son auteur
- Figé : toujours : dossier_id, exercice_clos_le, revision_cycle_id, niveau, version, contenu, note_synthese, au_titre_de, vise_par_id, vise_par_nom — une version visée ne change plus
- Figé : quand `tombe_le IS NOT NULL` : toute la ligne
- Déclencheur : `visas_revision_20_dans_l_ordre` : refuse un niveau 1 sans conclusion, ou avec un contrôle en anomalie sans explication ou une diligence sans marque, un niveau 2 sans niveau 1 en vigueur, un niveau 3 tant qu'une feuille n'est ni « Sans objet » ni visée au niveau 2, et une version qui ne suit pas la dernière
- Déclencheur : `visas_revision_20_role_tenu` : refuse un visa ou une réouverture d'un compte qui ne tient pas ce rôle dans le dossier, un rôle au-dessus quand le niveau a son titulaire, et tout visa sans signataire valable
- Déclencheur : `visas_revision_20_chute_de_l_exercice` : à la chute d'un visa d'une feuille, fait tomber dans la même transaction ses autres visas et le niveau 3 de l'exercice ; refuse de rouvrir après la signature de l'attestation de l'exercice
- Déclencheur : `visas_revision_20_dossier_lie` : refuse toute écriture dans un dossier au lien terminé
