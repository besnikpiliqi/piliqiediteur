# periodes_comptables

- Niveau : Société
- Partie : societe/ecritures
- Reprend : nouvelle
- Rôle : un mois d'un exercice verrouillé pour travail ou figé ; un mois sans ligne est ouvert.
- Règles : comptabilite.md:33-34, production-comptable-du-cabinet.md:20, demandes-repetees.md:20, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (etat, change_le, change_par_nom, lien_id, cabinet_id, change_par_id, change_par_cabinet_id)
- Formulaire : aucune
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Lecture : comptable
- Auteurs : change_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| exercice_id | → exercices | non | — | exercice du mois |
| mois | jour | non | — | premier jour du mois, pour tous les journaux |
| etat | liste(ouverte, verrouillee, figee) | non | — | ouverte : verrou de travail levé ; verrouillée : aucune écriture saisie ne s'y valide, les écritures générées y entrent ; figée : plus aucune écriture, hors l'inventaire de l'exercice |
| change_le | instant | non | — | instant du dernier état |
| change_par_nom | texte(1,500) | non | — | nom de qui l'a donné, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » ; « PILIQI » pour un mois figé de lui-même |

- Unique : (societe_id, exercice_id, mois)
- Contrôle : `periodes_comptables_premier_jour` : `extract(day FROM mois) = 1`
- Contrôle : `periodes_comptables_auteur` : `etat = 'figee' OR num_nonnulls(change_par_id, change_par_cabinet_id) = 1` — seul le figement se fait de lui-même
- Figé : toujours : exercice_id, mois
- Figé : quand `etat = 'figee'` : toute la ligne — un mois figé ne se rouvre pas
- Déclencheur : `periodes_comptables_20_figement` : sous le verrou de l'exercice, refuse un mois hors de l'exercice, un exercice clos, de figer un mois qui n'est pas fini ou dont le précédent ne l'est pas, et, par une personne, un mois où reste un brouillard
