# tarifs_propres

- Niveau : Société
- Partie : editeur/societes
- Reprend : nouvelle
- Rôle : forfait propre d'une société, que l'éditeur lui accorde par un accord écrit : ses prix datés, à la place des prix publics ; ses fonctions restent au prix public, sous ce plafond.
- Règles : abonnements-formules.md:34, abonnements-formules.md:55, administration-de-l-editeur.md:30, administration-de-l-editeur.md:32, administration-de-l-editeur.md:97, commission-paiement-en-ligne.md:22, commission-paiement-en-ligne.md:27, tables-de-la-base.md:226
- Droits : ajouter, modifier (fin, quitte_par_id)
- Formulaire : aucune
- Conservation : dix ans après la fin de l'exercice de l'éditeur où il prend fin, avec les factures qu'il explique

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| debut | jour | non | — | premier jour, celui que dit l'accord |
| fin | jour | oui | — | dernier jour ; vide tant que rien ne l'arrête ; un jour à venir est un retrait qui s'annule encore |
| accord_le | jour | oui | — | jour de l'accord écrit avec la société ; vide pour un prix que l'éditeur change de lui-même et annonce trois mois avant |
| prix_forfait_ht | centimes(0,99999999) | non | — | prix HT du forfait par mois |
| plafond_ht | centimes(0,99999999) | non | — | le plus que coûtent par mois le forfait et les fonctions |
| factures_comprises | entier(0,99999999) | non | — | factures comprises par mois |
| place_comprise_octets | grand(0,1125899906842624) | non | — | place comprise des documents déposés, en octets |
| prix_facture_au_dela_ht | centimes(0,99999999) | non | — | prix HT d'une facture au-delà |
| prix_etablissement_ht | centimes(0,99999999) | non | — | prix HT d'un établissement en plus par mois |
| prix_compte_ht | centimes(0,99999999) | non | — | prix HT d'un compte en plus par mois |
| prix_commission_ttc | centimes(0,99999999) | non | — | prix TTC de la commission d'un paiement en ligne, somme que Stripe retient ; zéro : aucune commission |
| quitte_par_id | → users | oui | — | propriétaire qui revient au forfait public ; vide quand l'éditeur l'arrête ou qu'un autre accord le remplace |

- Contrôle : `tarifs_propres_dates` : `fin IS NULL OR fin >= debut` — la fin suit le début
- Contrôle : `tarifs_propres_quitte_avec_sa_fin` : `quitte_par_id IS NULL OR fin IS NOT NULL` — un départ a son jour
- Contrôle : `tarifs_propres_plafond_au_dessus` : `plafond_ht >= prix_forfait_ht` — le plafond ne passe pas sous le forfait
- Index : (societe_id, debut) — prix en vigueur un jour : page « Abonnement », facture du mois, prix d'un passage et page « Paiement en ligne »
- Index : (fin) où `fin IS NOT NULL` — tâche qui annonce la fin d'un forfait propre et rend le forfait public
- Sans chevauchement : (societe_id) de debut à fin — un seul forfait propre par jour
- Figé : toujours : debut, accord_le, prix_forfait_ht, plafond_ht, factures_comprises, place_comprise_octets, prix_facture_au_dela_ht, prix_etablissement_ht, prix_compte_ht, prix_commission_ttc — un nouveau prix est une nouvelle ligne
- Figé : quand `fin < CURRENT_DATE` : fin, quitte_par_id — un forfait propre fini ne reprend pas
- Déclencheur : `tarifs_propres_20_jamais_un_cabinet` : refuse le forfait propre d'une société de type cabinet, qui n'a aucun prix
