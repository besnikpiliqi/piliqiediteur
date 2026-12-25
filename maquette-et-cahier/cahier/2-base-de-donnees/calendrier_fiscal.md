# calendrier_fiscal

- Niveau : Site (globale)
- Partie : societe/impots-et-taxes
- Reprend : nouvelle
- Rôle : les dates limites de chaque déclaration, par millésime : la règle légale, la date publiée, sa source et sa date de lecture.
- Règles : outillage.md:59, production-comptable-du-cabinet.md:31,34, guichet-unique-oss.md:59, facture-electronique.md:101-106, missions-du-cabinet.md:47
- Droits : lecture seule
- Formulaire : aucune
- Conservation : sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| declaration | liste(resultat_is, resultat_bic, resultat_bnc, acompte_is, solde_is, approbation_comptes, depot_comptes, oss, cfe, das2, declaration_2777, ifu, taxe_salaires, declaration_revenus, ifi, etat_recapitulatif, enquete_statistique, e_reporting_transactions, e_reporting_paiements) | non | — | déclaration ou formalité datée |
| millesime | petit(2026,2100) | non | — | année du calendrier |
| regime | liste(reel_mensuel, reel_trimestriel, simplifie, franchise_ou_forfaitaire_agricole) | oui | — | e-reporting : régime de TVA en vigueur au premier jour de la période |
| periode_du | jour | oui | — | guichet unique et e-reporting : premier jour de la période, décade, mois, bimestre ou trimestre |
| periode_au | jour | oui | — | dernier jour de cette période |
| rang | petit(1,8) | oui | — | rang d'un acompte |
| ouvre_le | jour | oui | — | premier jour du dépôt, quand la loi le fixe (« entre le 25 et le 30 ») |
| regle | texte(1,1000) | non | — | règle légale, avec son article |
| date_legale | jour | oui | — | date que donne la règle, pour une clôture au 31 décembre ou pour la période |
| date_publiee | jour | oui | — | date du calendrier publié sur impots.gouv.fr ; vide tant qu'il ne l'est pas ; la première, quand elle change d'un département à l'autre |
| date_teleprocedure | jour | oui | — | date accordée aux téléprocédures |
| source | texte(1,300) | non | — | page ou texte lu |
| lue_le | jour | non | — | date de la lecture ; la dernière lue vaut |

- Unique : (declaration, millesime, regime, periode_du, periode_au, rang, lue_le) nuls égaux
- Contrôle : `calendrier_fiscal_periode_entiere` : `(periode_du IS NULL) = (periode_au IS NULL) AND (periode_du IS NULL OR periode_du <= periode_au) AND (periode_du IS NOT NULL) = (declaration IN ('oss', 'e_reporting_transactions', 'e_reporting_paiements'))`
- Contrôle : `calendrier_fiscal_regime_de_l_e_reporting` : `(regime IS NOT NULL) = (declaration IN ('e_reporting_transactions', 'e_reporting_paiements'))`
- Contrôle : `calendrier_fiscal_rang_d_un_acompte` : `(rang IS NOT NULL) = (declaration = 'acompte_is')`
- Contrôle : `calendrier_fiscal_ouverture_avant` : `ouvre_le IS NULL OR (date_legale IS NOT NULL AND ouvre_le <= date_legale)`
- Contrôle : `calendrier_fiscal_teleprocedure_publiee` : `date_teleprocedure IS NULL OR date_publiee IS NOT NULL`
