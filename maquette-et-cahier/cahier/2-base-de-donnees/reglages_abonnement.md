# reglages_abonnement

- Niveau : Société
- Partie : societe/fonctions-et-options
- Reprend : nouvelle
- Rôle : paiement de l'abonnement, chaque mois ou à l'année, et nombre de factures en plus, en périodes datées ; un changement à venir est une ligne qui commence plus tard, et une ligne sans début est le choix fait avant la validation de la société.
- Règles : abonnements-formules.md:33-35, abonnements-formules.md:42, abonnements-formules.md:43, abonnements-formules.md:48-51, abonnements-formules.md:55, abonnements.md:30, abonnements.md:81, abonnements.md:91, administration-de-l-editeur.md:32, tables-de-la-base.md:226, demandes-repetees.md:32
- Droits : ajouter, modifier (paiement, factures_en_plus, debut, fin), supprimer
- Lecture : hors établissement
- Formulaire : paiement, factures_en_plus
- Conservation : dix ans, sans effacement ; seul un changement à venir annulé se retire

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| paiement | liste(mois, annee) | non | mois | paiement chaque mois, ou douze mois payés d'avance |
| factures_en_plus | entier(0,999950) | non | 0 | factures ajoutées par mois à celles du forfait, sans maximum pour la société, 999 950 n'étant que la borne de la colonne ; zéro avec un forfait propre, qui dit son nombre |
| debut | instant | oui | — | premier instant ; vide tant que la société n'est pas validée |
| fin | instant | oui | — | premier instant de la ligne suivante ; vide pour la dernière |
| choisi_par_id | → users | non | — | propriétaire qui choisit |

- Contrôle : `reglages_abonnement_factures_par_cinquante` : `factures_en_plus % 50 = 0` — par cinquante
- Contrôle : `reglages_abonnement_dates` : `fin IS NULL OR (debut IS NOT NULL AND fin > debut)` — la fin suit le début
- Index : (societe_id, debut) — réglage en vigueur et changement à venir : page « Abonnement », facture du mois et seuils du nombre de factures
- Index : (debut) où `paiement = 'annee'` — tâche du premier jour d'une année payée
- Sans chevauchement : (societe_id) de debut à fin — un seul réglage à la fois
- Figé : quand `debut <= now()` : paiement, factures_en_plus, debut, choisi_par_id — un réglage commencé reste écrit, un changement est une autre ligne
- Figé : quand `fin <= now()` : toute la ligne
- Déclencheur : `reglages_abonnement_20_jamais_un_cabinet` : refuse tout réglage à une société de type cabinet, qui ne paie que ses commissions
- Déclencheur : `reglages_abonnement_20_choix_payes` : refuse d'ajouter, de changer ou de retirer un choix sans début, hors ce début, quand le premier paiement de la société est en cours ou reçu
- Déclencheur : `reglages_abonnement_20_apres_validation` : refuse un début dans une société non validée, ou avant sa validation
- Déclencheur : `reglages_abonnement_20_baisse_a_son_terme` : refuse une baisse du nombre de factures, un passage à l'année ou un retour au mois qui prend effet ailleurs qu'au premier instant d'un mois ou, à l'année, d'une année payée, hors la réactivation et le début d'un forfait propre
