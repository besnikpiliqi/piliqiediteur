# imports_ecritures

- Niveau : Société
- Partie : societe/ecritures
- Reprend : nouvelle
- Rôle : le fichier d'un bilan d'ouverture importé, FEC de l'exercice précédent ou balance.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:24-25,60, emails-audit-fichiers.md:101, conservation-et-effacements.md:18, place-des-documents.md:14, demandes-repetees.md:20, tables-de-la-base-suite.md:27
- Droits : ajout seul
- Formulaire : nom_fichier
- Conservation : dix ans depuis la clôture de l'exercice qu'il ouvre, avec son fichier
- Lecture : comptable
- Auteurs : importe_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| exercice_id | → exercices | non | — | exercice que le bilan ouvre |
| format | liste(fec, balance) | non | — | format lu dans son contenu |
| nom_fichier | texte(1,255) | non | — | nom du fichier reçu, nettoyé |
| taille | entier(1,10485760) | non | — | taille en octets ; elle ne compte pas dans la place des documents |
| empreinte | texte(64,64) | non | — | empreinte SHA-256 du fichier |
| chemin | texte(1,255) | non | — | fichier gardé dans le stockage objet, clé tirée au hasard dans l'espace de la société |
| analysee_le | instant | non | — | contrôle antivirus qui n'a rien trouvé, avant l'enregistrement |
| importe_par_nom | texte(1,500) | non | — | nom de qui l'importe, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Contrôle : `imports_ecritures_empreinte_lisible` : `empreinte ~ '^[0-9a-f]{64}$'`
- Index : (societe_id, exercice_id, id DESC) — bilan d'ouverture d'un exercice, ses fichiers importés
