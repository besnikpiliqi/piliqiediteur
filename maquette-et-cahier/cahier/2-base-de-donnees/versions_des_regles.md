# versions_des_regles

- Niveau : Site (globale)
- Partie : commun/veille-et-mises-a-jour
- Reprend : nouvelle
- Rôle : les versions des règles fiscales de PILIQI, leurs changements datés (taux, seuils, motifs, mentions), et les versions des conditions générales.
- Règles : tables-de-la-base.md:30, developpement.md:50, developpement.md:51, developpement.md:52, developpement.md:53, developpement.md:54, developpement.md:55, ecrans.md:90, ecrans.md:91, comptes-et-equipe.md:22, comptes-et-equipe.md:23, comptes-et-equipe.md:24, prix-et-tva.md:131, regime-micro-et-reel.md:18, prorata-et-credit-de-tva.md:15, prix-et-tva.md:134, missions-du-cabinet.md:43, comptabilite-cloture-banque-et-tresorerie.md:13
- Droits : lecture seule
- Formulaire : aucune
- Conservation : sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(regles, changement, conditions_generales) | non | — | version des règles fiscales, un de ses changements, ou version des conditions générales |
| numero | texte(1,20) | oui | — | numéro de la version ; vide pour un changement |
| version_id | → versions_des_regles | oui | — | version des règles que ce changement compose |
| effet_le | jour | non | — | date d'effet de la version, ou du changement |
| mise_en_ligne_le | jour | oui | — | entrée de la version dans PILIQI |
| validee_par_editeur_le | instant | oui | — | validation par l'éditeur, avant la mise en ligne |
| texte_source | texte(1,2000) | non | — | textes publiés avec leur date au Journal officiel, ou article du changement |
| resume | texte(1,2000) | non | — | ce qui change, en clair |
| nature | liste(taux, taux_tgca, seuil, motif, mention) | oui | — | nature d'un changement |
| cle | texte(1,80) | oui | — | taux, seuil, motif ou mention que le changement vise, les taux de l'impôt sur les sociétés, le plafond de son taux réduit et les seuils des catégories de comptes annuels compris |
| lieu | liste(metropole, corse, guadeloupe, martinique, reunion, guyane, mayotte, saint_martin, saint_barthelemy, saint_pierre_et_miquelon) | oui | — | territoire du changement ; vide pour tous |
| ancienne_valeur | texte(1,1000) | oui | — | valeur d'avant ; vide pour une entrée nouvelle |
| nouvelle_valeur | texte(1,1000) | oui | — | valeur à partir de la date d'effet, un seuil en centimes et un taux en centièmes de point ; vide quand le changement y met fin |
| droit_a_deduction | booléen | oui | — | un motif sans TVA ouvre-t-il droit à déduction ; vide pour tout autre changement |
| annulee_le | jour | oui | — | annulation d'une version ou d'un changement qui ne s'applique pas |
| annulation_source | texte(1,500) | oui | — | texte qui annule |
| pdf_chemin | texte(1,255) | oui | — | PDF d'une version des conditions générales |
| pdf_empreinte | texte(64,64) | oui | — | empreinte SHA-256 de ce PDF |

- Unique : `versions_des_regles_un_numero` : (sorte, numero) où `numero IS NOT NULL`
- Unique : `versions_des_regles_une_valeur_par_date` : (version_id, nature, cle, lieu, effet_le) où `sorte = 'changement' AND annulee_le IS NULL` nuls égaux
- Contrôle : `versions_des_regles_version_entiere` : `sorte = 'changement' OR (num_nonnulls(numero, mise_en_ligne_le, validee_par_editeur_le) = 3 AND num_nonnulls(version_id, nature, cle, lieu, ancienne_valeur, nouvelle_valeur) = 0)` — une version a son numéro, sa mise en ligne et la validation de l'éditeur
- Contrôle : `versions_des_regles_changement_entier` : `sorte <> 'changement' OR (num_nonnulls(version_id, nature, cle) = 3 AND num_nonnulls(numero, mise_en_ligne_le, validee_par_editeur_le) = 0 AND num_nonnulls(ancienne_valeur, nouvelle_valeur) >= 1)` — un changement a sa version et sa valeur
- Contrôle : `versions_des_regles_droit_d_un_motif` : `(nature IS NOT DISTINCT FROM 'motif') = (droit_a_deduction IS NOT NULL)` — chaque motif dit s'il ouvre droit à déduction
- Contrôle : `versions_des_regles_valeurs_en_entiers` : `nature IS NULL OR nature NOT IN ('taux', 'taux_tgca', 'seuil') OR ((ancienne_valeur IS NULL OR ancienne_valeur ~ '^[0-9]{1,15}$') AND (nouvelle_valeur IS NULL OR nouvelle_valeur ~ '^[0-9]{1,15}$'))` — un seuil et un taux sont des entiers
- Contrôle : `versions_des_regles_annulation_entiere` : `(annulee_le IS NULL) = (annulation_source IS NULL)` — une annulation a son texte
- Contrôle : `versions_des_regles_pdf_des_conditions` : `num_nonnulls(pdf_chemin, pdf_empreinte) = CASE WHEN sorte = 'conditions_generales' THEN 2 ELSE 0 END` — seules les conditions générales ont un PDF
- Contrôle : `versions_des_regles_pdf_empreinte_lisible` : `pdf_empreinte IS NULL OR pdf_empreinte ~ '^[0-9a-f]{64}$'` — empreinte en hexadécimal
- Index : (nature, cle, effet_le DESC, id DESC) où `sorte = 'changement' AND annulee_le IS NULL` — valeur d'un seuil, d'un motif ou d'une mention au jour de l'opération, la dernière version en ligne l'emportant
- Index : (sorte, effet_le DESC, id DESC) — « Veille et mises à jour », journal des versions, version en vigueur et version à venir
- Déclencheur : `versions_des_regles_20_changement_d_une_version` : refuse un changement dont la version n'est pas une version des règles, et toute modification d'une ligne, hors son annulation
