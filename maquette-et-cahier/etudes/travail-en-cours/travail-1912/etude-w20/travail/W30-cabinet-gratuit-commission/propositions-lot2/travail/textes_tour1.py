"""Section « Corrections du tour 1 » de proposition.md, lue par ecrire_proposition_md.py."""

CORRECTIONS_TOUR1 = """La relecture du tour 1 a relevé 31 défauts, numérotés ici T1-1 à T1-31 dans l'ordre de sa liste. Chacun est corrigé ; aucun n'est jugé faux. `reponses-tour1.md` dit, pour chacun, ce qui est fait, et la preuve des trois points où la correction ne prend pas la forme proposée (lignes vides avant les titres, invitation d'un SIREN qui s'inscrit, choix entre deux options). La copie d'avant est dans `avant-correction-tour1/`.

| Défaut | Correction | Entrées |
|---|---|---|
| T1-1 (bloquant) | Le cabinet qui n'est pas vérifié ou pas actif garde, « hors ses factures », les gestes permis le lien fini. | `cabinets.md` l. 31 et 35 |
| T1-2 | La page de l'invitation retrouve « Votre abonnement permet à [Cabinet] de suivre votre dossier dans PILIQI sans frais pour lui. » | `cabinets-suite.md` |
| T1-3 | Marque bornée au départ, forme courte qui rend 16 caractères ; `cabinets.md` passe à 39 969. | `cabinets.md` l. 34 |
| T1-4 | La vigilance de l'ancienne relation garde son propre délai. | `equipe-du-cabinet.md` l. 61 |
| T1-5 | Gestes permis tant que la société et l'établissement de la facture ne sont pas en lecture seule ; dans un établissement fermé, le reste se règle hors de PILIQI et sort de l'« À faire ». | `cabinets-suite.md`, `equipe-du-cabinet.md` l. 72, « Fin du lien et honoraires », `tables-de-la-base-suite.md` |
| T1-6 | Chiffre de la raison corrigé ; lignes vides refusées par l'outil, laissées. | raisons |
| T1-7 (bloquant) | La garde vise aussi l'émission ; un brouillon se supprime seulement ; tests. | `cabinets-suite.md`, `tables-de-la-base-suite.md`, `equipe-du-cabinet.md` l. 72, « Fin du lien et honoraires » |
| T1-8 (bloquant) | Identité de la fiche jamais saisie, `dossier_id` immuable, déclencheur, recopie du SIREN corrigé dans les fiches ; tests. | `cabinets-suite.md`, `tables-de-la-base-suite.md`, `catalogue.md` l. 75, `isolation-cabinets.md` l. 77 |
| T1-9 (bloquant) | Caducité gardée, « Close » sans la raison ; la conversion devient l'option b de QW30-11. | `cabinets-suite.md`, `questions-lot2.md` |
| T1-10 (bloquant) | Vigilance rangée par relation, une par lien ; seule s'efface celle d'une relation finie depuis cinq ans ; table des relations, une relation sans fin notée devenant « reprise » à la reliaison ; tests. | `equipe-du-cabinet.md` l. 76, `conservation-et-effacements.md` l. 34, `tables-de-la-base-suite.md`, `cabinets-suite.md` |
| T1-11 | Garde écrite en positif, fonction de verrou du lien nommée ; test sans la politique. | `tables-de-la-base-suite.md` |
| T1-12 | Le serveur exige aussi un cabinet actif et vérifié ; test après la correction du SIREN du cabinet. | `cabinets-suite.md` |
| T1-13 | Pas de client comptoir dans un établissement d'un cabinet ; test de sa création. | `tables-de-la-base-suite.md` |
| T1-14 | Montant à régler changé par incrément ; la fin du lien, la reliaison et chaque geste sur une fiche du dossier verrouillent le dossier en écriture avant d'en lire l'état ; contrôle de nuit nommé, limité aux dossiers au lien terminé d'un cabinet qui n'est pas en lecture seule ; tests de concurrence. | `tables-de-la-base-suite.md`, `vitesse-et-tables-de-totaux.md` l. 19, `cabinets-suite.md` |
| T1-15 | Table de la répartition en ajout seul, `BelongsToEtablissement`, RLS ; facture d'acompte impayée annulée par un avoir d'acompte ; tests. | `tables-de-la-base-suite.md`, « Fin du lien et honoraires », `cabinets-suite.md` |
| T1-16 | « Effacer maintenant » excepté du déclencheur du dossier au lien terminé ; test. | `tables-de-la-base-suite.md` |
| T1-17 | Sans établissement ouvert, le rattachement prend le dernier fermé ; test. | `equipe-du-cabinet.md` l. 63 |
| T1-18 | À la reliaison, la provision s'impute ou se constate par un avoir d'acompte, le montant revient à zéro ; tests. | `equipe-du-cabinet.md` l. 61, `tables-de-la-base-suite.md` |
| T1-19 | La correction du SIREN passe par le lien actif de la société ; l'index (client_societe_id) disparaît. | `tables-de-la-base-suite.md`, `isolation-cabinets.md` l. 77 |
| T1-20 | L'index des acomptes exclut la part gardée notée ; la part rendue reste comptée jusqu'à son avoir d'acompte. | `tables-de-la-base-suite.md` |
| T1-21 | Index partiel de l'« À faire » de la fin de la relation, sur la table des relations. | `tables-de-la-base-suite.md` |
| T1-22 | Notes de la fin de la relation, du choix et du refus avec leur jeton, au seul journal du cabinet ; motif jamais montré ; CMF, L. 561-18 à W30-9 ; test. | `demandes-repetees.md` l. 23, `cabinets-suite.md`, W30-9 |
| T1-23 | Verrous du départ ; paires de concurrence et gestes en navigateur ajoutés. | `cabinets-suite.md` |
| T1-24 | L'e-mail de l'invitation, ou sa page d'information, donne toutes les informations de l'art. 14, § 1 et 2 ; citations complétées. | `donnees-personnelles.md`, W30-12 |
| T1-25 | Chaque client prévenu dès la confirmation, à l'annulation et au jour d'effet. | `cabinets-suite.md`, `isolation-cabinets.md` l. 81, `nouveau-piliqi.md` |
| T1-26 | L'art. 163 quitte la règle d'« Effacer maintenant » et W30-12. | `cabinets-suite.md`, W30-12 |
| T1-27 | Art. 151 ajouté à W30-9 ; QW30-10 cite l'art. 151 et L. 561-5, dit ce que permet l'option a et propose une option b qui exige l'identification. | W30-9, `questions-lot2.md` |
| T1-28 | Rappel de chaque année de la relation qui continue hors de PILIQI ; `conservation-et-effacements.md` l. 34 mise en accord. | `equipe-du-cabinet.md` l. 72 et 76, `conservation-et-effacements.md` l. 34, `tables-de-la-base-suite.md` |
| T1-29 | La liste et l'e-mail du départ disent que l'encaissement d'une facture encore due après la date d'effet se déclare hors de PILIQI. | `cabinets-suite.md` |
| T1-30 | Libellés des crédits masqués, dès l'import pour un relevé importé et à l'affichage pour le partage (QW30-13) ; le relevé ne compte pas dans la place. | `production-comptable-du-cabinet.md` l. 27 |
| T1-31 | Exercice clos non remis à la fin du lien : remis hors de PILIQI (QW30-12) ; message du départ ajusté ; art. 163 à W30-10. | `comptabilite.md` l. 17, `cabinets-suite.md`, W30-10 |"""
