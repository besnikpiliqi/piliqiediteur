# comptes_annuels

- Niveau : Société
- Partie : societe/cloture-de-l-exercice
- Reprend : nouvelle
- Rôle : les comptes annuels d'un exercice et sa liasse fiscale, leur catégorie, leur arrêté et leur PDF ; leurs cases sont dans `valeurs_declaration`.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:12-23, production-comptable-du-cabinet.md:27,35-39, comptabilite.md:19,21, demandes-repetees.md:20, conservation-et-effacements.md:18, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (categorie, effectif_moyen, statut, arrete_le, arrete_par_nom, arrete_par_qualite, pdf_chemin, pdf_empreinte, lien_id, cabinet_id, arrete_par_id, arrete_par_cabinet_id)
- Formulaire : categorie, effectif_moyen
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Lecture : comptable
- Auteurs : arrete_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| exercice_id | → exercices | non | — | exercice |
| sorte | liste(comptes, liasse) | non | — | bilan, compte de résultat et annexe, ou liasse fiscale |
| millesime | petit(2026,2100) | non | — | année de la table datée des modèles et des cases |
| categorie | liste(micro, petite, moyenne, grande) | oui | — | catégorie des comptes annuels, proposée par PILIQI aux seuils datés |
| effectif_moyen | entier(0,9999999) | oui | — | nombre moyen de salariés, saisi |
| statut | liste(brouillon, arrete) | non | brouillon | arrêtés, ils ne changent plus |
| arrete_le | instant | oui | — | « Arrêter les comptes » |
| arrete_par_nom | texte(1,500) | oui | — | nom imprimé au pied du PDF, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |
| arrete_par_qualite | texte(1,255) | oui | — | sa qualité dans PILIQI, imprimée au pied du PDF |
| pdf_chemin | texte(1,255) | oui | — | PDF archivé, clé tirée au hasard dans l'espace de la société |
| pdf_empreinte | texte(64,64) | oui | — | empreinte SHA-256 de ce PDF, que cite l'attestation du cabinet |

- Unique : (societe_id, exercice_id, sorte)
- Contrôle : `comptes_annuels_arrete_entier` : `(statut = 'arrete') = (arrete_le IS NOT NULL) AND (arrete_le IS NULL) = (arrete_par_nom IS NULL) AND (arrete_le IS NULL) = (arrete_par_qualite IS NULL) AND (arrete_le IS NULL) = (num_nonnulls(arrete_par_id, arrete_par_cabinet_id) = 0)`
- Contrôle : `comptes_annuels_categorie_choisie` : `CASE sorte WHEN 'liasse' THEN num_nonnulls(categorie, effectif_moyen) = 0 ELSE statut = 'brouillon' OR categorie IS NOT NULL END` — des comptes arrêtés ont leur catégorie
- Contrôle : `comptes_annuels_pdf_des_arretes` : `(pdf_chemin IS NULL) = (pdf_empreinte IS NULL) AND (pdf_chemin IS NULL OR statut = 'arrete')`
- Contrôle : `comptes_annuels_pdf_empreinte_lisible` : `pdf_empreinte IS NULL OR pdf_empreinte ~ '^[0-9a-f]{64}$'`
- Figé : toujours : exercice_id, sorte, millesime
- Figé : quand `statut = 'arrete'` : categorie, effectif_moyen, statut, arrete_le, arrete_par_nom, arrete_par_qualite, lien_id, cabinet_id, arrete_par_id, arrete_par_cabinet_id — une correction passe par l'exercice suivant
- Figé : quand `pdf_empreinte IS NOT NULL` : pdf_chemin, pdf_empreinte — le PDF archivé ne se remplace pas
- Déclencheur : `comptes_annuels_20_dans_l_ordre` : refuse des comptes d'un exercice « Tenue hors de PILIQI » ou pas fini, un arrêté avec un travail d'inventaire encore proposé, une liasse avant l'arrêté des comptes de son exercice, hors la 2035 d'un exercice à la déclaration contrôlée, et l'arrêté d'un compte qui ne tient pas la comptabilité de l'exercice ou dont le rôle n'arrête pas les comptes
