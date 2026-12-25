# valeurs_declaration

- Niveau : Société
- Partie : societe/declaration-ca3
- Reprend : nouvelle
- Rôle : les lignes d'une déclaration de TVA, ou les cases des comptes annuels et de la liasse d'un exercice.
- Règles : declaration-de-tva.md:38,56-72, guichet-unique-oss.md:54,60-65, comptabilite-cloture-banque-et-tresorerie.md:14,21, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (valeur, texte, base, tva_enregistree, origine, saisie_manuelle), supprimer
- Formulaire : valeur, texte
- Conservation : dix ans, avec sa déclaration ou ses comptes, sans effacement
- Lecture : comptable

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| declaration_id | → declarations_fiscales | oui | — | déclaration dont c'est une ligne |
| comptes_annuels_id | → comptes_annuels | oui | — | comptes annuels ou liasse dont c'est une case |
| case_code | texte(1,40) | non | — | code de la case, précédé de son formulaire et d'un tiret, comme dans `cases_formulaires` ; `oss_ligne` ou `oss_correction` au guichet unique |
| exercice_precedent | booléen | non | false | colonne de l'exercice précédent |
| pays | texte(2) | oui | — | pays du client du guichet unique |
| type_oss | liste(biens, services) | oui | — | type d'une ligne du guichet unique |
| taux_tva | taux(0,2700) | oui | — | taux d'une ligne du guichet unique |
| trimestre_corrige | jour | oui | — | premier jour du trimestre que corrige une correction du guichet unique |
| valeur | centimes(-999999999999,999999999999) | oui | — | montant de la case ; au guichet unique, TVA du portail d'une ligne, ou montant de la correction |
| texte | texte(1,2000) | oui | — | contenu d'une case qui n'est pas un montant |
| base | centimes(-999999999999,999999999999) | oui | — | base hors taxe d'une ligne du guichet unique |
| tva_enregistree | centimes(-999999999999,999999999999) | oui | — | TVA enregistrée des documents d'une ligne du guichet unique |
| origine | texte(1,500) | oui | — | d'où vient le montant : comptes de la case, ou documents comptés |
| saisie_manuelle | booléen | non | false | case saisie, que PILIQI ne sait pas remplir ou qu'une personne a corrigée |

- Unique : (societe_id, declaration_id, comptes_annuels_id, case_code, exercice_precedent, pays, type_oss, taux_tva, trimestre_corrige) nuls égaux
- Contrôle : `valeurs_declaration_un_parent` : `num_nonnulls(declaration_id, comptes_annuels_id) = 1`
- Contrôle : `valeurs_declaration_un_contenu` : `num_nonnulls(valeur, texte) = 1`
- Contrôle : `valeurs_declaration_exercice_precedent_des_comptes` : `NOT exercice_precedent OR comptes_annuels_id IS NOT NULL`
- Contrôle : `valeurs_declaration_du_guichet_unique` : `CASE case_code WHEN 'oss_ligne' THEN num_nonnulls(declaration_id, pays, type_oss, taux_tva, base, tva_enregistree, valeur) = 7 AND trimestre_corrige IS NULL WHEN 'oss_correction' THEN num_nonnulls(declaration_id, pays, trimestre_corrige, valeur) = 4 AND num_nonnulls(type_oss, taux_tva, base, tva_enregistree) = 0 ELSE num_nonnulls(pays, type_oss, taux_tva, trimestre_corrige, base, tva_enregistree) = 0 END` — une ligne par pays, type et taux ; une correction par trimestre corrigé et par pays, sans taux
- Contrôle : `valeurs_declaration_pays_lisible` : `pays IS NULL OR pays ~ '^[A-Z]{2}$'`
- Contrôle : `valeurs_declaration_trimestre` : `trimestre_corrige IS NULL OR (EXTRACT(day FROM trimestre_corrige) = 1 AND EXTRACT(month FROM trimestre_corrige) IN (1, 4, 7, 10))` — un trimestre se désigne par son premier jour
- Figé : toujours : declaration_id, comptes_annuels_id, case_code, exercice_precedent, pays, type_oss, taux_tva, trimestre_corrige — une ligne garde sa case
- Déclencheur : `valeurs_declaration_20_en_preparation` : refuse tout ajout, tout changement et toute suppression quand la déclaration n'est plus en préparation ou que les comptes sont arrêtés ; refuse une ligne du guichet unique hors de sa déclaration
