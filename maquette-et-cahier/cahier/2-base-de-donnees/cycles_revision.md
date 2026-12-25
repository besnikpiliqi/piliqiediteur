# cycles_revision

- Niveau : Cabinet
- Partie : cabinet/methodes-du-cabinet
- Reprend : nouvelle
- Rôle : le réglage des cycles de révision du cabinet, une ligne par cycle et par version ; chaque changement réécrit tous les cycles dans une version de plus, que suit la révision d'un exercice.
- Règles : methodes-du-cabinet.md:16-20,33,34,37, demandes-repetees.md:27, vitesse-et-tables-de-totaux.md:42
- Droits : ajout seul
- Formulaire : nom, rang, racines, diligences, actif
- Conservation : dix ans, sans purge ; chaque version se garde

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| version | entier(1,1000000) | non | — | version du réglage entier ; la plus haute est en vigueur |
| code | texte(1,40) | non | — | repère du cycle, le même d'une version à l'autre : celui de PILIQI, ou donné à un cycle que le cabinet crée |
| nom | texte(1,60) | non | — | nom du cycle |
| rang | petit(1,1000) | non | — | rang dans la révision |
| racines | liste de texte | non | '{}' | débuts des numéros de compte du cycle ; un compte va au cycle de sa plus longue racine |
| diligences | liste de texte | non | '{}' | programme de travail, dans son ordre |
| actif | booléen | non | true | un cycle désactivé ne se propose plus |
| regle_par_id | → users | oui | — | propriétaire du cabinet ; vide pour la première version, reprise du réglage de PILIQI |
| regle_par_nom | texte(1,255) | oui | — | son nom à cet instant |

- Unique : (societe_id, version, code)
- Contrôle : `cycles_revision_autres_comptes` : `code <> 'autres_comptes' OR (actif AND cardinality(racines) = 0)` — « Autres comptes » n'a pas de racine et ne se désactive pas
- Contrôle : `cycles_revision_auteur_nomme` : `(regle_par_id IS NULL) = (regle_par_nom IS NULL) AND (regle_par_id IS NOT NULL OR version = 1)`
- Déclencheur : `cycles_revision_20_racines_et_diligences` : refuse une racine qui n'a pas de 1 à 12 chiffres, et une diligence vide ou de plus de 300 caractères
- Déclencheur : `cycles_revision_20_auteur_permis` : refuse un auteur autre que le propriétaire du cabinet
- Déclencheur : `cycles_revision_90_version_entiere` : différé à la fin de la transaction, refuse une version qui ne suit pas la dernière, sans « Autres comptes », où un cycle de la version précédente manque, ou dont une racine est à deux cycles actifs
