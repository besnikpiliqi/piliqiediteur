# cases_formulaires

- Niveau : Site (globale)
- Partie : cabinet/conseil-et-is
- Reprend : nouvelle
- Rôle : la table datée des cases de chaque formulaire : son libellé, et ce qui la remplit, dont les comptes qu'elle range.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:14,20,21, declaration-de-tva.md:62, outillage.md:54-57
- Droits : lecture seule
- Formulaire : aucune
- Conservation : sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| millesime | petit(2026,2100) | non | — | année du formulaire |
| formulaire | texte(1,20) | non | — | formulaire de la case |
| lu_le | jour | non | — | date de la lecture de ce formulaire ; la dernière lue vaut |
| case_code | texte(1,40) | non | — | code de la case, précédé de son formulaire et d'un tiret ; `valeurs_declaration` le recopie |
| ordre | petit(1,9999) | non | — | place de la case sur le formulaire |
| libelle | texte(1,255) | non | — | libellé imprimé |
| nature | liste(montant, nombre, texte) | non | — | ce que la case reçoit |
| remplie_par | liste(comptes, cases, piliqi, saisie) | non | — | ses comptes, d'autres cases, un calcul de PILIQI depuis les documents, ou la saisie d'une personne quand PILIQI ne sait pas la remplir |
| comptes | liste de texte | non | '{}' | débuts des numéros de compte de la case ; un compte va à la case de sa plus longue racine |
| sens | liste(debit, credit, debiteurs_seuls, crediteurs_seuls) | oui | — | débit moins crédit, crédit moins débit, ou les seuls comptes au solde débiteur ou créditeur |
| cases_ajoutees | liste de texte | non | '{}' | codes des cases que le total ajoute |
| cases_retranchees | liste de texte | non | '{}' | codes des cases que le total retranche |

- Unique : (millesime, case_code, lu_le)
- Unique : (millesime, formulaire, ordre, lu_le)
- Clé : (millesime, formulaire, lu_le) → formulaires_fiscaux (millesime, code, lu_le)
- Contrôle : `cases_formulaires_code_porte_son_formulaire` : `starts_with(case_code, formulaire || '-') AND char_length(case_code) > char_length(formulaire) + 1`
- Contrôle : `cases_formulaires_ce_qui_la_remplit` : `(remplie_par = 'comptes') = (cardinality(comptes) > 0) AND (remplie_par = 'comptes') = (sens IS NOT NULL) AND (remplie_par = 'cases') = (cardinality(cases_ajoutees) + cardinality(cases_retranchees) > 0) AND (nature = 'montant' OR remplie_par NOT IN ('comptes', 'cases'))` — des comptes ou d'autres cases ne remplissent qu'un montant
