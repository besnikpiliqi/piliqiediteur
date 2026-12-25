# fec_generes

- Niveau : Société
- Partie : societe/fichier-des-ecritures
- Reprend : nouvelle
- Rôle : un FEC produit pour un exercice clos, avec son fichier, sa description et le résultat de son contrôle.
- Règles : comptabilite.md:71-76, production-comptable-du-cabinet.md:26, demandes-repetees.md:20, conservation-et-effacements.md:18, tables-de-la-base-suite.md:27
- Droits : ajout seul
- Formulaire : aucune
- Conservation : dix ans depuis sa production, avec ses fichiers
- Lecture : comptable
- Auteurs : produit_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| exercice_id | → exercices | non | — | exercice clos |
| champs | petit(18,22) | non | — | dix-huit ; vingt et un aux bénéfices agricoles et vingt-deux aux bénéfices non commerciaux, pour une comptabilité de trésorerie |
| nom_fichier | texte(20,20) | non | — | « SIRENFECAAAAMMJJ », à la date de clôture |
| taille | grand | non | — | taille en octets |
| empreinte | texte(64,64) | non | — | empreinte SHA-256 du fichier |
| chemin | texte(1,255) | non | — | fichier gardé dans le stockage objet, clé tirée au hasard dans l'espace de la société |
| description_empreinte | texte(64,64) | non | — | empreinte SHA-256 de la description en PDF |
| description_chemin | texte(1,255) | non | — | description en PDF, gardée de même |
| nombre_ecritures | entier(0,999999999) | non | — | écritures contrôlées, équilibrées et numérotées sans trou |
| nombre_lignes | entier(0,999999999) | non | — | lignes du fichier, en-tête exclu |
| total_debit | centimes(0,999999999999999) | non | — | total des débits, égal à celui de la balance de clôture |
| total_credit | centimes(0,999999999999999) | non | — | total des crédits, de même |
| produit_par_nom | texte(1,500) | non | — | nom de qui le produit, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Contrôle : `fec_generes_champs_du_tableau` : `champs IN (18, 21, 22)`
- Contrôle : `fec_generes_nom_du_fichier` : `nom_fichier ~ '^[0-9]{9}FEC[0-9]{8}$'`
- Contrôle : `fec_generes_empreintes_lisibles` : `empreinte ~ '^[0-9a-f]{64}$' AND description_empreinte ~ '^[0-9a-f]{64}$'`
- Contrôle : `fec_generes_taille_connue` : `taille > 0`
- Contrôle : `fec_generes_equilibre` : `total_debit = total_credit`
- Index : (societe_id, exercice_id, id DESC) — page « Fichier des écritures », productions d'un exercice, la dernière d'abord
- Déclencheur : `fec_generes_20_exercice_clos` : refuse un exercice qui n'est pas clos ou qui est tenu hors de PILIQI, et un nom qui n'est pas celui du SIREN et de la date de clôture
