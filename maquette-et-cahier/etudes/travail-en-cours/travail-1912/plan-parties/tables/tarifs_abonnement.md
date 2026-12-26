### tarifs_abonnement

- Niveau : Site (globale)
- Partie : editeur/abonnements
- Reprend : nouvelle
- Rôle : chaque prix public de PILIQI, daté : le forfait avec ce qu'il comprend, son plafond et sa remise à l'année, chaque option, chaque fonction et la commission d'un paiement en ligne ; une ligne vaut de sa date jusqu'à la suivante du même article.
- Règles : AFO19, AFO33, AFO47, AFO54, AFO55, ABO24, ABO25, ABO82, ABO95, COP22, COP27, PLD20, TAB30, TAB226
- Droits : lecture seule
- Formulaire : aucune
- Conservation : sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| article | liste(forfait, etablissement, compte, facture_en_plus, facture_au_dela, tva_en_temps_reel, charges, chiffres_cles, tresorerie, stockage, devis_en_ligne, comptabilite, votre_comptable, commission) | non | — | ce que ce prix paie : le forfait, un établissement ou un compte en plus, une facture en plus ou au-delà, une fonction, ou un paiement réussi par un lien |
| objet | calculé texte : `CASE WHEN article IN ('forfait', 'commission') THEN article WHEN article IN ('etablissement', 'compte', 'facture_en_plus', 'facture_au_dela') THEN 'option' ELSE 'fonction' END` | non | — | forfait, option, fonction ou commission |
| debut | jour | non | — | premier jour où ce prix s'applique |
| prix | centimes(0,99999999) | non | — | prix HT par mois du forfait, d'une fonction, d'un établissement ou d'un compte ; prix HT d'une facture ; prix TTC de la commission, somme que Stripe retient |
| etablissements_compris | petit(1,999) | oui | — | établissements que comprend le forfait ; rempli sur sa seule ligne, comme les cinq colonnes qui suivent |
| comptes_compris | petit(0,999) | oui | — | comptes compris, en plus de celui du propriétaire |
| factures_comprises | entier(0,999999) | oui | — | factures comprises par mois |
| place_comprise_octets | grand(0,1125899906842624) | oui | — | place comprise des documents déposés, en octets |
| plafond_ht | centimes(0,99999999) | oui | — | le plus que coûtent par mois le forfait et les fonctions |
| remise_annee | taux(0,10000) | oui | — | remise du paiement à l'année |

- Unique : (article, debut)
- Contrôle : `tarifs_abonnement_compris_du_forfait` : `num_nonnulls(etablissements_compris, comptes_compris, factures_comprises, place_comprise_octets, plafond_ht, remise_annee) = CASE WHEN article = 'forfait' THEN 6 ELSE 0 END` — le forfait seul dit ce qu'il comprend
- Contrôle : `tarifs_abonnement_plafond_au_dessus` : `plafond_ht IS NULL OR plafond_ht >= prix` — le plafond ne passe pas sous le forfait
