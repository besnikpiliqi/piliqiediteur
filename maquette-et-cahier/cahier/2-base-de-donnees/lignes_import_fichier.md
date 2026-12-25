# lignes_import_fichier

- Niveau : Établissement
- Partie : etablissement/inventaire-d-ouverture
- Reprend : nouvelle
- Rôle : ligne lue dans un fichier importé dans un établissement, avec son contrôle et son choix dans l'aperçu.
- Règles : catalogue.md:76-79, emails-audit-fichiers.md:92, conservation-et-effacements.md:26, vitesse-et-tables-de-totaux.md:60
- Droits : ajouter, modifier (statut, choisie, raison)
- Formulaire : choisie
- Conservation : la ligne reste avec son rang et sa raison ; ses valeurs s'effacent trente jours après la fin de l'import
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| import_fichier_id | → imports_fichiers | non | — | import de la ligne |
| rang | entier(1,20000) | non | — | rang dans le fichier, en-tête exclu ; il désigne la ligne à l'écran |
| statut | liste(prete, a_verifier, refusee, appliquee) | non | — | résultat du contrôle, ou fiche créée |
| choisie | booléen | non | false | ligne à vérifier choisie pour « Importer » |
| raison | texte(1,500) | oui | — | raison d'une ligne à vérifier ou refusée, au contrôle ou à l'application, et colonne en cause, sans recopier la ligne |
| valeurs | json | oui | — | cellules lues, chacune comme du texte, pour l'aperçu et l'application ; vides une fois effacées |

- Unique : (etablissement_id, import_fichier_id, rang)
- Contrôle : `lignes_import_fichier_raison_ecrite` : `CASE WHEN statut = 'prete' THEN raison IS NULL WHEN statut = 'appliquee' THEN raison IS NULL OR choisie ELSE raison IS NOT NULL AND raison ~ '\S' END` — une ligne à vérifier ne s'applique que choisie
- Contrôle : `lignes_import_fichier_choix_a_verifier` : `NOT choisie OR (raison IS NOT NULL AND statut <> 'prete')`
- Contrôle : `lignes_import_fichier_valeurs_en_objet` : `valeurs IS NULL OR jsonb_typeof(valeurs) = 'object'`
- Index : (etablissement_id, import_fichier_id, statut, rang) — aperçu, cinquante lignes par page, et rapport des refus
- Figé : toujours : import_fichier_id, rang, valeurs — une ligne lue ne change pas ; la fonction des effacements vide seule ses valeurs
- Figé : quand `statut IN ('refusee', 'appliquee')` : toute la ligne
- Déclencheur : `lignes_import_fichier_20_import_ouvert` : refuse d'ajouter une ligne hors de la lecture de son import, d'en choisir une hors de l'attente d'« Importer », et d'en appliquer une hors de l'application
