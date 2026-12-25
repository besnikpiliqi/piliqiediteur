# travaux_inventaire

- Niveau : Société
- Partie : societe/cloture-de-l-exercice
- Reprend : nouvelle
- Rôle : les travaux d'inventaire d'un exercice, proposés par PILIQI ou saisis, puis validés par leur écriture, ou dits « Sans objet ».
- Règles : comptabilite-cloture-banque-et-tresorerie.md:30-33,40, comptabilite.md:19,21, demandes-repetees.md:20, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (objet, montant, statut, motif_sans_objet, ecriture_id, extourne_id, decide_le, decide_par_nom, lien_id, cabinet_id, decide_par_id, decide_par_cabinet_id)
- Formulaire : sorte, stock_etablissement_id, objet, montant, motif_sans_objet
- Conservation : dix ans depuis la clôture de l'exercice, sans effacement
- Lecture : comptable
- Auteurs : decide_par facultatif

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| exercice_id | → exercices | non | — | exercice à clôturer |
| sorte | liste(stock_marchandises, stock_matieres, stock_approvisionnements, amortissements, charges_constatees_avance, produits_constates_avance, factures_non_parvenues, factures_a_etablir, depreciation, provision) | non | — | nature du travail ; PILIQI ne calcule que le stock de marchandises et les amortissements |
| stock_etablissement_id | → etablissements | oui | — | établissement dont le stock de marchandises est constaté |
| objet | texte(1,255) | non | — | ce que constate le travail |
| montant | centimes(-999999999999,999999999999) | oui | — | montant proposé, puis validé ou corrigé ; stock final pour un stock |
| statut | liste(propose, valide, sans_objet) | non | propose | un travail encore proposé empêche l'arrêté des comptes et la clôture |
| motif_sans_objet | texte(1,500) | oui | — | motif écrit d'un travail sans objet |
| ecriture_id | → ecritures | oui | — | écriture au journal « IN », datée du dernier jour de l'exercice |
| extourne_id | → ecritures | oui | — | extourne de cette écriture dans l'exercice suivant |
| decide_le | instant | oui | — | validation, ou « Sans objet » |
| decide_par_nom | texte(1,500) | oui | — | nom de qui l'a décidé, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : `travaux_inventaire_un_stock_par_etablissement` : (societe_id, exercice_id, stock_etablissement_id) où `sorte = 'stock_marchandises'`
- Unique : `travaux_inventaire_une_fois_par_exercice` : (societe_id, exercice_id, sorte) où `sorte IN ('stock_matieres', 'stock_approvisionnements', 'amortissements')`
- Contrôle : `travaux_inventaire_stock_d_un_etablissement` : `(sorte = 'stock_marchandises') = (stock_etablissement_id IS NOT NULL)`
- Contrôle : `travaux_inventaire_sans_objet_permis` : `(statut = 'sans_objet') = (motif_sans_objet IS NOT NULL) AND (statut <> 'sans_objet' OR (sorte IN ('charges_constatees_avance', 'produits_constates_avance', 'factures_non_parvenues', 'factures_a_etablir', 'depreciation', 'provision') AND num_nonnulls(ecriture_id, extourne_id) = 0))` — un stock et les dotations se valident ou se corrigent, jamais « Sans objet » ; un stock nul se valide à zéro
- Contrôle : `travaux_inventaire_valide_a_son_ecriture` : `statut <> 'valide' OR (montant IS NOT NULL AND (ecriture_id IS NOT NULL OR montant = 0))`
- Contrôle : `travaux_inventaire_extourne_permise` : `extourne_id IS NULL OR (ecriture_id IS NOT NULL AND sorte IN ('charges_constatees_avance', 'produits_constates_avance', 'factures_non_parvenues', 'factures_a_etablir'))` — l'écriture du stock ne s'extourne jamais
- Contrôle : `travaux_inventaire_decision_entiere` : `(statut = 'propose') = (decide_le IS NULL) AND (decide_le IS NULL) = (decide_par_nom IS NULL) AND (decide_le IS NULL) = (num_nonnulls(decide_par_id, decide_par_cabinet_id) = 0)`
- Figé : toujours : exercice_id, sorte, stock_etablissement_id
- Déclencheur : `travaux_inventaire_20_avant_l_arrete` : refuse tout ajout et tout changement une fois les comptes de l'exercice arrêtés, hors son extourne dans l'exercice suivant ; refuse un exercice « Tenue hors de PILIQI », et une décision d'un compte qui ne valide pas les travaux d'inventaire
