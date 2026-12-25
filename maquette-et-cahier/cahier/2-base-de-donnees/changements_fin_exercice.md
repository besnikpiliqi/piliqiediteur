# changements_fin_exercice

- Niveau : Société
- Partie : editeur/a-traiter
- Reprend : `database/migrations/2026_10_02_100016_create_changements_fin_exercice_table.php`
- Rôle : un changement légal de la fin de l'exercice en cours d'une société, sur procès-verbal, par la procédure à deux opérateurs de l'éditeur, dans la transaction qui change `exercices` et `societes`.
- Règles : caisse-et-clotures.md:93-96, administration-de-l-editeur.md:30,33,39, societe-et-etablissements.md:92, tables-de-la-base.md:163,174, conservation-et-effacements.md:18
- Lecture : hors établissement — chaque établissement en lit la trace à son journal des événements
- Droits : ajout seul
- Formulaire : fin_apres, decision_du, organe, expert_comptable_consulte, depose_au_registre_le
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement ; le procès-verbal, avec elle, même une fois son geste à deux vidé

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| exercice_id | → exercices | non | — | exercice en cours, dont la fin change |
| fin_avant | jour | non | — | fin de l'exercice avant ce changement |
| fin_apres | jour | non | — | fin que fixe le procès-verbal ; son mois devient le mois de fin d'exercice de la société |
| decision_du | jour | non | — | date de la décision |
| organe | liste(assemblee_generale_extraordinaire, decision_des_associes, organe_prevu_par_les_statuts, associe_unique, entrepreneur_individuel) | non | — | organe qui l'a prise |
| expert_comptable_consulte | texte(1,150) | oui | — | nom d'un expert-comptable consulté |
| depose_au_registre_le | jour | oui | — | dépôt au registre |
| piece_chemin | texte(1,255) | non | — | clé tirée au hasard du procès-verbal chiffré dans le stockage |
| piece_empreinte | texte(64,64) | non | — | empreinte SHA-256 de ce fichier |
| geste_id | → gestes_a_deux | non | — | geste à deux qui l'a décidé, avec ses opérateurs et sa justification |

- Unique : (societe_id, geste_id)
- Clé : (societe_id, geste_id) → gestes_a_deux (societe_id, id)
- Contrôle : `changements_fin_exercice_raccourci` : `fin_apres < fin_avant` — un exercice raccourci seulement
- Contrôle : `changements_fin_exercice_fin_de_mois` : `extract(day FROM fin_apres + 1) = 1` — le dernier jour d'un mois
- Index : (societe_id, exercice_id) — déclencheurs de `exercices` et de `societes`, qui n'admettent le changement qu'avec cette ligne
- Déclencheur : `changements_fin_exercice_20_exercice_ouvert` : refuse un exercice clos ou sans objet, une fin d'avant qui n'est pas la sienne, une nouvelle fin avant son premier jour ou avant la dernière clôture d'exercice de la caisse, et un geste à deux qui n'est pas ce changement, pour cette société, approuvé
