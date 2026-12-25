# bilans_ouverture

- Niveau : Société
- Partie : societe/tenue-de-l-exercice
- Reprend : nouvelle
- Rôle : le bilan d'ouverture d'un exercice tenu dans PILIQI qu'aucune clôture de PILIQI n'ouvre, dont la validation donne l'écriture d'à-nouveaux.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:24-28,60, regime-micro-et-reel.md:26,28, comptabilite.md:18,19, demandes-repetees.md:20, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (source, import_id, ecriture_id, statut, valide_le, valide_par_nom, lien_id, cabinet_id, valide_par_id, valide_par_cabinet_id)
- Formulaire : source
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Lecture : comptable
- Auteurs : valide_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| exercice_id | → exercices | non | — | exercice qu'il ouvre |
| source | liste(fec, balance, saisie, regime_micro) | non | — | FEC de l'exercice précédent, balance, saisie, ou proposition de PILIQI à la sortie du régime micro |
| import_id | → imports_ecritures | oui | — | fichier importé, FEC ou balance |
| ecriture_id | → ecritures | oui | — | écriture d'à-nouveaux au journal « AN », au brouillard jusqu'à la validation ; ses lignes portent les soldes par compte et par compte auxiliaire |
| statut | liste(brouillon, valide) | non | brouillon | un bilan validé ne change plus |
| valide_le | instant | oui | — | validation |
| valide_par_nom | texte(1,500) | oui | — | nom de qui l'a validé, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : (societe_id, exercice_id)
- Unique : (societe_id, ecriture_id)
- Contrôle : `bilans_ouverture_fichier_d_un_import` : `(source IN ('fec', 'balance')) = (import_id IS NOT NULL)` — un import a son fichier
- Contrôle : `bilans_ouverture_validation_entiere` : `(statut = 'valide') = (valide_le IS NOT NULL) AND (valide_le IS NULL) = (valide_par_nom IS NULL) AND (valide_le IS NULL) = (num_nonnulls(valide_par_id, valide_par_cabinet_id) = 0) AND (statut = 'brouillon' OR ecriture_id IS NOT NULL)`
- Figé : toujours : exercice_id — un bilan garde son exercice
- Figé : quand `statut = 'valide'` : toute la ligne — un bilan validé ne change plus
- Déclencheur : `bilans_ouverture_20_sans_a_nouveaux` : refuse un bilan d'un exercice « Tenue hors de PILIQI », ou d'un exercice qui commence le lendemain d'un exercice ni « Tenue hors de PILIQI » ni sans objet, dont la clôture donne ses à-nouveaux
- Déclencheur : `bilans_ouverture_20_validation_permise` : refuse la validation avant le premier jour de l'exercice, une écriture déséquilibrée ou d'un autre exercice, et un compte qui ne tient pas la comptabilité de l'exercice
