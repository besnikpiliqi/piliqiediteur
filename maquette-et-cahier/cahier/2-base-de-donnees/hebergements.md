# hebergements

- Niveau : Établissement
- Partie : etablissement/taxe-de-sejour
- Reprend : nouvelle
- Rôle : hébergement que loue l'établissement ; sa nature, sa catégorie et sa commune donnent son tarif de taxe de séjour, ses prestations la TVA de sa nuitée.
- Règles : hebergement-chantiers-location.md:26,38-41, prix-et-tva.md:60,61
- Droits : ajouter, modifier (libelle, nature, categorie, adresse, complement_adresse, code_postal, ville, code_commune, numero_declaration, petit_dejeuner, nettoyage, linge, reception, retire_le)
- Formulaire : libelle, nature, categorie, adresse, complement_adresse, code_postal, ville, code_commune, numero_declaration, petit_dejeuner, nettoyage, linge, reception
- Conservation : dix ans, sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| libelle | texte(1,150) | non | — | nom de l'hébergement |
| nature | liste(palace, hotel, residence, meuble, village_vacances, chambre_hotes, aire_camping_cars, camping, port_plaisance, auberge_collective) | non | — | une des dix natures de l'article R. 2333-44 du CGCT |
| categorie | liste(non_classe, en_attente, une_etoile, deux_etoiles, trois_etoiles, quatre_etoiles, cinq_etoiles) | non | — | classement |
| adresse | texte(1,255) | non | — | adresse de l'hébergement |
| complement_adresse | texte(1,255) | oui | — | complément de l'adresse |
| code_postal | texte(5) | non | — | code postal |
| ville | texte(1,100) | non | — | ville |
| code_commune | texte(5) | non | — | code officiel de la commune, qui vote le tarif ; il donne le département des taxes additionnelles |
| numero_declaration | texte(1,50) | oui | — | numéro de déclaration d'un meublé de tourisme, sans format imposé ; vide : PILIQI avertit |
| petit_dejeuner | booléen | non | false | petit-déjeuner offert à tout client |
| nettoyage | booléen | non | false | nettoyage régulier des locaux offert à tout client |
| linge | booléen | non | false | linge de maison offert à tout client |
| reception | booléen | non | false | réception de la clientèle offerte à tout client |
| retire_le | instant | oui | — | retrait de l'hébergement, qui ne reçoit plus de séjour ; vide : il est actif |

- Contrôle : `hebergements_code_postal_forme` : `code_postal ~ '^[0-9]{5}$'`
- Contrôle : `hebergements_code_commune_forme` : `code_commune ~ '^[0-9][0-9AB][0-9]{3}$'`
- Déclencheur : `hebergements_20_fige_par_un_sejour` : refuse de changer la nature, la catégorie ou les prestations d'un hébergement qui porte un séjour
