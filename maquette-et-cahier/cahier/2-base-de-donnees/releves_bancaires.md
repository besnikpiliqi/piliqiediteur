# releves_bancaires

- Niveau : Société
- Partie : societe/banque
- Reprend : nouvelle
- Rôle : un relevé importé d'un compte bancaire, avec son fichier ; un relevé importé pour « Recettes et dépenses » ne nourrit ni la banque ni le rapprochement.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:35,42, production-comptable-du-cabinet.md:27, emails-audit-fichiers.md:91,101, place-des-documents.md:14, demandes-repetees.md:20, conservation-et-effacements.md:18, tables-de-la-base-suite.md:27
- Droits : ajout seul
- Formulaire : compte_bancaire_id, nom_fichier
- Conservation : dix ans depuis la clôture de l'exercice, avec son fichier
- Lecture : comptable
- Auteurs : importe_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| compte_bancaire_id | → comptes_bancaires_societe | non | — | compte bancaire |
| usage | liste(banque, recettes_et_depenses) | non | banque | banque de la société, ou seul outil « Recettes et dépenses » du comptable |
| format | liste(camt053, ofx, cfonb120, csv) | non | — | format lu dans son contenu |
| periode_du | jour | non | — | premier jour |
| periode_au | jour | non | — | dernier jour |
| solde_debut | centimes(-99999999999999,99999999999999) | oui | — | solde au premier jour, positif quand la banque doit à la société ; vide quand le fichier n'en donne pas |
| solde_fin | centimes(-99999999999999,99999999999999) | oui | — | solde au dernier jour, de même signe ; vide quand le fichier n'en donne pas |
| nombre_operations | entier(0,99999) | non | — | opérations du fichier |
| nom_fichier | texte(1,255) | non | — | nom du fichier reçu, nettoyé |
| taille | entier(1,10485760) | non | — | taille en octets ; elle ne compte pas dans la place des documents |
| empreinte | texte(64,64) | non | — | empreinte SHA-256 du fichier |
| chemin | texte(1,255) | non | — | fichier gardé dans le stockage objet, clé tirée au hasard dans l'espace de la société |
| analysee_le | instant | non | — | contrôle antivirus qui n'a rien trouvé, avant l'enregistrement |
| importe_par_nom | texte(1,500) | non | — | nom de qui l'importe, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : (societe_id, compte_bancaire_id, usage, empreinte)
- Contrôle : `releves_bancaires_dates_dans_l_ordre` : `periode_du <= periode_au`
- Contrôle : `releves_bancaires_empreinte_lisible` : `empreinte ~ '^[0-9a-f]{64}$'`
- Index : (societe_id, compte_bancaire_id, periode_au DESC, id DESC) — relevés d'un compte, solde au dernier relevé, et jours qu'aucun relevé ne couvre
- Déclencheur : `releves_bancaires_20_usage_permis` : refuse un relevé de la banque importé par un autre que le propriétaire ou un administrateur de tous les établissements, un relevé de « Recettes et dépenses » importé par un autre que le comptable ou hors du régime de la déclaration contrôlée, et un relevé d'un compte fermé avant son premier jour
