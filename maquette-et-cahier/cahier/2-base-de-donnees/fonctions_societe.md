# fonctions_societe

- Niveau : Société
- Partie : societe/fonctions-et-options
- Reprend : nouvelle
- Rôle : chaque fonction prise par une société, en périodes datées, que lit la garde commune de chaque page, geste et tâche ; une ligne sans début est un choix fait avant la validation de la société.
- Règles : abonnements-formules.md:28, abonnements-formules.md:29, abonnements-formules.md:31, abonnements-formules.md:32, abonnements-formules.md:42-46, abonnements-formules.md:55, abonnements-formules.md:57, abonnements.md:81, isolation-cabinets.md:33, tables-de-la-base.md:226, vitesse-et-tables-de-totaux.md:91, vitesse-et-tables-de-totaux.md:96, demandes-repetees.md:32
- Droits : ajouter, modifier (pour_elle_meme, debut, retrait_prevu_le, retrait_demande_le, retiree_par_id, fin), supprimer
- Formulaire : fonction
- Conservation : dix ans, sans effacement ; seul un choix d'avant la validation se retire

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| fonction | liste(tva_en_temps_reel, charges, chiffres_cles, tresorerie, stockage, devis_en_ligne, comptabilite, votre_comptable) | non | — | fonction prise ; le paiement par lien, compris dans le forfait, n'en est pas une |
| pour_elle_meme | booléen | non | true | prise pour elle-même ; faux pour « Charges » ajoutée d'elle-même avec « TVA en temps réel » ou « Comptabilité », qui part avec la dernière |
| debut | instant | oui | — | premier instant de la fonction ; vide tant que la société n'est pas validée |
| ajoutee_par_id | → users | non | — | propriétaire qui l'ajoute |
| retrait_prevu_le | instant | oui | — | retrait à venir, au premier instant du mois suivant ou de l'année suivante ; la fonction n'est plus prise dès cet instant ; vidé quand le propriétaire l'annule |
| retrait_demande_le | instant | oui | — | instant de la demande de retrait |
| retiree_par_id | → users | oui | — | propriétaire qui la retire |
| fin | instant | oui | — | fin de la période, à l'instant prévu, posée par la tâche qui applique le retrait et tous ses effets |

- Contrôle : `fonctions_societe_seule_charges_suit` : `pour_elle_meme OR fonction = 'charges'` — « Charges » seule s'ajoute d'elle-même
- Contrôle : `fonctions_societe_retrait_entier` : `num_nonnulls(retrait_prevu_le, retrait_demande_le, retiree_par_id) IN (0, 3)` — un retrait a son auteur et ses deux instants
- Contrôle : `fonctions_societe_retrait_apres_debut` : `retrait_prevu_le IS NULL OR (debut IS NOT NULL AND retrait_prevu_le > debut)` — seule une période commencée se retire
- Contrôle : `fonctions_societe_fin_du_retrait` : `fin IS NULL OR (retrait_prevu_le IS NOT NULL AND fin = retrait_prevu_le)` — une période finit au retrait prévu
- Index : (societe_id, debut) — fonctions prises un jour : garde commune, menus, page « Abonnement » et facture du mois
- Index : (fonction, debut) — nombre de sociétés par fonction, statistiques de l'éditeur
- Index : (retrait_prevu_le) où `retrait_prevu_le IS NOT NULL AND fin IS NULL` — tâche qui applique les retraits
- Sans chevauchement : (societe_id, fonction) de debut à fin — une seule période à la fois par fonction
- Figé : quand `debut IS NOT NULL` : fonction, pour_elle_meme, debut, ajoutee_par_id — une période commencée ne change que par son retrait
- Figé : quand `retrait_prevu_le <= now()` : retrait_prevu_le, retrait_demande_le, retiree_par_id — un retrait arrivé ne s'annule plus
- Figé : quand `fin IS NOT NULL` : toute la ligne
- Déclencheur : `fonctions_societe_20_jamais_un_cabinet` : refuse toute fonction à une société de type cabinet
- Déclencheur : `fonctions_societe_20_choix_payes` : refuse d'ajouter, de changer ou de retirer un choix sans début, hors ce début, quand le premier paiement de la société est en cours ou reçu
- Déclencheur : `fonctions_societe_20_apres_validation` : refuse un début dans une société non validée, ou avant sa validation
- Déclencheur : `fonctions_societe_20_sert_a_la_societe` : refuse le choix ou le début d'une fonction qui ne sert pas à la société ce jour-là : « Comptabilité » d'une entreprise individuelle au régime micro, « TVA en temps réel » sans TVA à déclarer ou sans établissement dans un territoire de la TVA
- Déclencheur : `fonctions_societe_20_charges_avec_ses_liees` : différé à la fin de la transaction, refuse « TVA en temps réel » ou « Comptabilité » prise sans « Charges », et « Charges » retirée avant elles
