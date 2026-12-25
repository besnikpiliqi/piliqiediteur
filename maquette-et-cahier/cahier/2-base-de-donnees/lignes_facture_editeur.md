# lignes_facture_editeur

- Niveau : Société et établissement
- Partie : editeur/abonnements
- Reprend : nouvelle
- Rôle : lignes d'une facture ou d'un avoir de PILIQI, calculées une seule fois ; la TVA d'un taux est la somme de celles de ses lignes.
- Règles : abonnements.md:30, abonnements.md:45, abonnements.md:46, abonnements.md:51, abonnements.md:55, abonnements-formules.md:36, abonnements-formules.md:48, abonnements-formules.md:51, abonnements-formules.md:54, commission-paiement-en-ligne.md:23-25, commission-paiement-en-ligne.md:30, tables-de-la-base.md:91-93, isolation-et-lectures.md:42
- Droits : ajout seul
- Formulaire : aucune
- Conservation : avec sa facture

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| facture_editeur_id | → factures_editeur | non | — | facture ou avoir de la ligne |
| rang | entier(1,999999) | non | — | place de la ligne |
| objet | liste(forfait, fonction, plafond, etablissement, comptes, factures_en_plus, factures_au_dela, remise_annee, commission) | non | — | ce que la ligne facture ; le plafond et la remise de l'année se déduisent |
| fonction | liste(tva_en_temps_reel, charges, chiffres_cles, tresorerie, stockage, devis_en_ligne, comptabilite, votre_comptable) | oui | — | fonction d'une ligne « fonction » |
| etablissement_nom | texte(1,150) | oui | — | nom, à l'émission, de l'établissement en plus, ou de l'établissement compris pour le forfait |
| etablissement_code | texte(2,10) | oui | — | son code à l'émission |
| commission_id | → commissions_paiement_en_ligne | oui | — | commission de la ligne, qui en garde la date, l'établissement, la référence du paiement et la somme retenue |
| du | jour | oui | — | premier jour compté |
| au | jour | oui | — | dernier jour compté |
| jours_comptes | entier(1,999999999) | oui | — | jours comptés ; pour les comptes, les jours de tous les comptes en plus |
| jours_periode | petit(28,366) | oui | — | jours du mois, ou de l'année payée |
| quantite | entier(1,999999999) | non | 1 | nombre de comptes ou de factures ; un pour toute autre ligne |
| prix_unitaire_ht | grand(0,999999999990000) | non | — | prix unitaire HT en millionièmes d'euro, sans signe ; pour une commission, la somme retenue ÷ (1 + taux) |
| montant_ht | centimes(-99999999999,99999999999) | non | — | HT de la ligne, arrondi une fois ; négatif pour le plafond et la remise, et de signe opposé sur un avoir ; pour une commission, différence de deux cumuls du HT de son taux, que le calcul tire de la somme retenue de toutes ses lignes |
| territoire | liste(metropole, corse, guadeloupe, martinique, reunion, guyane, mayotte, saint_martin, saint_barthelemy, saint_pierre_et_miquelon) | non | — | territoire de l'établissement en plus ou de celui du paiement ; du siège pour toute autre ligne |
| taux | taux(0,2000) | non | — | taux de TVA de ce territoire |
| montant_tva | centimes(-99999999999,99999999999) | non | — | TVA de la ligne, arrondie une fois ; pour une commission, la somme retenue, ou remboursée, moins son HT, de sorte que les lignes d'un taux font ensemble sa TVA |
| mention_sans_tva | texte(1,500) | oui | — | mention imprimée d'une ligne sans TVA |

- Unique : (societe_id, facture_editeur_id, rang)
- Unique : (societe_id, facture_editeur_id, commission_id)
- Contrôle : `lignes_facture_editeur_fonction_nommee` : `(objet = 'fonction') = (fonction IS NOT NULL)`
- Contrôle : `lignes_facture_editeur_etablissement` : `(objet IN ('forfait', 'etablissement', 'commission')) = (etablissement_id IS NOT NULL) AND (objet IN ('forfait', 'etablissement')) = (etablissement_nom IS NOT NULL) AND (etablissement_nom IS NULL) = (etablissement_code IS NULL)` — l'établissement est nommé tel qu'à l'émission
- Contrôle : `lignes_facture_editeur_commission` : `(objet = 'commission') = (commission_id IS NOT NULL)`
- Contrôle : `lignes_facture_editeur_jours` : `num_nonnulls(du, au, jours_comptes, jours_periode) IN (0, 4) AND (du IS NULL OR (du <= au AND (jours_comptes <= jours_periode OR objet = 'comptes'))) AND (du IS NOT NULL OR objet NOT IN ('forfait', 'fonction', 'etablissement', 'comptes')) AND (du IS NULL OR objet <> 'commission')` — un prix par mois se paie par jours comptés
- Contrôle : `lignes_facture_editeur_quantite` : `quantite = 1 OR objet IN ('comptes', 'factures_en_plus', 'factures_au_dela')`
- Contrôle : `lignes_facture_editeur_tva` : `(taux = 0) = (mention_sans_tva IS NOT NULL) AND (taux > 0 OR montant_tva = 0) AND sign(montant_ht) * sign(montant_tva) >= 0` — une ligne sans TVA dit pourquoi, et la TVA a le signe du HT
- Déclencheur : `lignes_facture_editeur_20_avec_sa_facture` : refuse une ligne ajoutée après la transaction qui émet sa facture, sur une facture, un montant négatif hors du plafond et de la remise de l'année, qui ne sont jamais positifs, et sur un avoir l'inverse, et une ligne de commission hors d'une facture de commissions, d'une autre facture que celle que porte la commission, ou, sur un avoir, d'une commission absente de la facture corrigée
