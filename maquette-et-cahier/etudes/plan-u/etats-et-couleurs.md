# États et couleurs de PILIQI (étude U)

Source des contrôles : `controles/c-etats.py` et `controles/registre.py` lisent ce tableau. Chaque mot d'état a une seule couleur dans tout PILIQI (`ecrans.md` l. 65 : « chaque état a une couleur et un mot »).

Critère : un mot qui veut dire la même chose pour l'utilisateur dans deux parties est le même état, d'une seule couleur ; un mot qui veut dire autre chose dans une partie y change de mot (colonne « Nouveau mot »).

Familles de couleur : vert = fait, en règle ; orange = à faire, à surveiller ; rouge = refus, échec, retard, blocage ; bleu = en cours, parti, attente d'un tiers, à venir ; neutre = brouillon, fini sans suite, ne s'applique pas. Pas de couleur « accent » pour un état.

Question : QM94 (option a = ce tableau, décision de Claude, option recommandée).

Lecture par les contrôles : la première colonne est le mot (clé), la troisième la couleur ; la cinquième, quand elle n'est pas « — », donne le nouveau mot, et les parties où l'ancien mot change sont entre parenthèses (« parties 10 et 20 »).

| Mot | Ce qu'il veut dire | Couleur | Parties où il paraît | Nouveau mot là où le sens diffère | Couleurs lues à l'étude (pages) |
|---|---|---|---|---|---|
| Abandonné | abandonné en cours de route | rouge | 22 | — | — |
| Accepté | accepté par le client | vert | 7, 20, 26 | — | — |
| Acceptée | acceptée | vert | 9 | — | — |
| Actif | en service | vert | 1, 2, 8, 9, 13, 21, 22, 24, 25 | — | — |
| Active | en service | vert | 13, 18, 19, 21, 22, 24, 25, 26 | — | — |
| Affectée | rattachée à son document | vert | 11, 16, 23 | — | — |
| Annoncée | annoncée, pas encore faite | bleu | 26 | — | — |
| Annulé | annulé, ne compte plus | neutre | 10 | — | — |
| Archivée | rangée, ne sert plus | neutre | 19 | — | — |
| Attestation attendue | une attestation reste à recevoir | orange | 19 | — | — |
| Attribuée à l’établissement | rattachée à son établissement : fait, comme « Affectée » | vert | 9, 20 | — | lu sans pastille seulement |
| Avoir | corrigée par un avoir | neutre | 16, 24 | — | — |
| Brouillon | pas encore émis ni validé : rien ne compte encore (documents-de-vente.md l. 25) | neutre | 5, 6, 7, 8, 9, 15, 17, 19, 22, 26 | — | aujourd’hui : neutre 32, orange 3 |
| Cachée à la société | pas montrée à la société | orange | 25 | — | — |
| Caution | la caution bancaire remplace la retenue : rien à encaisser | neutre | 8 | — | aujourd’hui : neutre 4, bleu 3 |
| Chèque impayé | chèque revenu impayé | rouge | 6 | — | — |
| Clos | fini et fermé | neutre | 8, 11 | — | — |
| Close | finie et fermée | neutre | 13, 24, 25 | — | — |
| Confirmée | confirmée | vert | 8 | — | — |
| Consignée | consignée chez un tiers jusqu’à l’échéance | bleu | 8 | — | — |
| Contesté | contesté | rouge | 23 | — | — |
| Contestée | contestée, à régler | orange | 5 | — | — |
| Courrier envoyé | courrier parti, réponse à venir | bleu | 25 | — | — |
| Dans le barème | prix dans le barème | vert | 8 | — | — |
| Demandée | demandée, réponse à venir | bleu | 15, 20, 25 | — | — |
| Due | à payer | orange | 8 | — | — |
| Dédouanement à compléter | dédouanement à compléter | orange | 5 | — | — |
| Départ passé | le séjour reste à facturer | orange | 8 | — | aujourd’hui : orange 3, neutre 2 |
| Déposée | déposée auprès de l’administration ou de la plateforme : fait (comptabilite.md l. 80, facture-electronique.md l. 108 et l. 114) | vert | 9, 10, 17, 18, 20, 21 | « À valider » pour une note de frais déposée par un salarié et pas encore validée (parties 10 et 20) : là, « Déposée » ne dit pas « fait » mais « à valider » | aujourd’hui : vert 38, bleu 22, neutre 2, orange 1 |
| Dépôt à rendre | le dépôt de garantie reste à rendre | orange | 8 | — | aujourd’hui : orange 13, bleu 1, neutre 1 |
| Désactivé | coupé, comme « Révoqué » et « Désactivée » | rouge | 22, 25 | — | aujourd’hui : rouge 1, neutre 1 |
| Désactivée | coupée | rouge | 22 | — | — |
| En attente de 15: | en attente d’une heure donnée | orange | 7 | — | — |
| En attente de code | en attente du code | orange | 25 | — | — |
| En attente de confirmation | en attente d’une confirmation | orange | 23 | — | — |
| En cours | commencé, pas fini, rien à faire tout de suite | bleu | 2, 6, 8, 9, 11, 17, 18, 25, 26 | — | aujourd’hui : bleu 14, orange 9, neutre 5, vert 1 |
| En cours de traitement | en cours de traitement | bleu | 5, 9, 10 | — | — |
| En dépôt | objet en dépôt-vente | bleu | 12 | — | — |
| En litige | en litige, à régler | orange | 9, 22 | — | — |
| En préparation | en cours de préparation, comme « En cours » | bleu | 9 | — | lu sans pastille seulement |
| En retard | échéance passée : en rouge dès le lendemain (tableau-de-bord.md l. 55 et l. 64) | rouge | 6, 8, 9, 15, 18, 20, 23, 24, 25 | — | aujourd’hui : rouge 27, orange 11 |
| En stock | en stock, prêt à la vente, comme « Actif » | vert | 5, 12, 22 | — | lu sans pastille seulement |
| En vigueur | valable aujourd’hui | vert | 2, 3, 8, 17, 21, 24, 25 | — | — |
| En échec | l’envoi ou l’appel a échoué | rouge | 7, 22 | — | aujourd’hui : orange 8, rouge 5, neutre 3, bleu 1 |
| Encaissé | encaissé | vert | 10 | — | — |
| Envoyé | parti, la réponse du destinataire reste à venir | bleu | 4, 7, 8, 21, 23, 26 | — | aujourd’hui : bleu 29, neutre 9 |
| Envoyé · code valable 30 jours | code envoyé, réponse à venir | bleu | 25 | — | — |
| Envoyée | partie, réponse à venir | bleu | 9, 10, 12, 13, 24 | — | — |
| Expire | expire bientôt | orange | 2, 7, 22, 26 | — | — |
| Expiré | n’est plus valable | neutre | 14, 22 | — | — |
| Expirée | n’est plus valable, comme « Expiré » | neutre | 8, 13, 24 | — | aujourd’hui : rouge 5, neutre 2 |
| Extournée | annulée par une écriture inverse | neutre | 11, 13, 16, 17 | — | — |
| Facture à recevoir | facture du fournisseur attendue | orange | 5 | — | — |
| Faite | faite | vert | 2, 17, 18, 21 | — | — |
| Faite en partie | faite en partie | orange | 21 | — | — |
| Fermée par le propriétaire | fermée | neutre | 25 | — | — |
| Finit dans 30 jours | finit bientôt | orange | 8 | — | — |
| Hors barème, confirmé | hors barème, à surveiller | orange | 8 | — | — |
| Importée | entrée dans PILIQI : fait | vert | 9, 10, 22 | — | aujourd’hui : neutre 7, vert 5 |
| Importée en charge | entrée en charge | vert | 9 | — | — |
| Indisponible | indisponible | orange | 4 | — | — |
| Inscrite | inscrite | vert | 9, 19 | — | — |
| Invité | invitation partie, réponse à venir | bleu | 25 | — | — |
| Lu | lu | vert | 21 | — | — |
| Marquée · dans « Recettes » | marquée | vert | 10 | — | — |
| Non lu | pas encore lu | orange | 21 | — | — |
| Non transmise | pas transmise, à reprendre | orange | 9 | — | — |
| Non valide | refusée au contrôle | rouge | 4 | — | — |
| Nouveau | déposé, pas encore utilisé par le comptable : à traiter, comme « Non lu » | orange | 15, 16, 20 | — | — |
| Nouvel essai à 04/12 06:50 (essai 7 sur | nouvel essai prévu | orange | 22 | — | — |
| Nouvel essai à 07:50 (essai 6 sur | nouvel essai prévu | orange | 22 | — | — |
| Opposition | le paiement est bloqué par une opposition | rouge | 8 | — | aujourd’hui : rouge 6, neutre 6 |
| Opposition en cours | opposition à traiter | orange | 25 | — | — |
| Ouvert | pas encore clos | bleu | 8, 9, 11, 13, 15, 19, 20, 23, 24, 25 | — | aujourd’hui : bleu 29, vert 17 |
| Ouverte | pas encore close | bleu | 6, 8, 9, 25, 26 | — | aujourd’hui : vert 11, bleu 6, orange 2 |
| Partiellement payée | payée en partie | orange | 4, 6, 7, 8, 9, 21, 23 | — | — |
| Pas encore due | échéance pas encore arrivée | neutre | 8 | — | — |
| Pas encore transmise | pas encore partie à la plateforme agréée : se transmet d’elle-même, rien à faire (facture-electronique.md l. 107, QW18-1) | bleu | 9, 14 | — | — |
| Pas encore transmise · échéance le 10/ | pas encore partie, avec son échéance : se transmet d’elle-même, rien à faire (facture-electronique.md l. 107, QW18-1) | bleu | 14 | — | — |
| Payée | payée | vert | 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 17, 18, 19, 21, 22, 23, 24, 25, 26 | — | — |
| Pièce manquante | une pièce reste à déposer | orange | 5, 8, 9, 11, 14, 15, 19, 20, 21, 22, 26 | — | aujourd’hui : orange 37, rouge 1 |
| Prix à fixer | prix à fixer | orange | 12 | — | — |
| Prolongée | délai prolongé | orange | 21 | — | — |
| Proposée pour le Morbihan | proposée, à confirmer | orange | 8 | — | — |
| Prélèvement prévu | prélèvement à venir | bleu | 24, 25 | — | — |
| Préparée | prête, la validation ou le dépôt reste à venir | bleu | 11, 17 | — | aujourd’hui : orange 4, bleu 2, vert 1 |
| Question du comptable | question à laquelle répondre | orange | 15 | — | — |
| Rectifiée | rectifiée | vert | 9 | — | — |
| Refusé | refusé | rouge | 2, 7, 23, 25, 26 | — | — |
| Refusé : adresse inconnue | refusé | rouge | 7 | — | — |
| Refusée | refusée : un refus, comme « Refusé » | rouge | 9, 13, 21, 22, 24, 25 | — | aujourd’hui : neutre 11, rouge 8 |
| Rejetée | rejetée par l’administration ou la plateforme (declaration-de-tva.md, facture-electronique.md l. 114) | rouge | 9, 17, 18, 25 | — | aujourd’hui : rouge 8, orange 2 |
| Relance automatique | nouvel envoi prévu par PILIQI, comme « Nouvel essai à … » | orange | 9 | — | lu sans pastille seulement |
| Remis au serveur du destinataire | remis | vert | 7, 23 | — | — |
| Remplacé | remplacé par un autre | neutre | 7, 17, 26 | — | — |
| Rendu le 02/ | rendu | neutre | 12 | — | — |
| Renvoyée | renvoyée pour être refaite | orange | 10, 20 | — | aujourd’hui : orange 7, rouge 2 |
| Retiré | retiré : n’a plus d’accès, rien à faire | neutre | 2, 9, 13, 15, 20, 21 | — | aujourd’hui : neutre 22, rouge 5 |
| Retirée | retirée | neutre | 9 | — | — |
| Reçu | reçu (somme ou objet) | vert | 4, 8, 21, 23 | — | — |
| Reçue | arrivée, pas encore traitée (echanges-cabinet-client.md l. 17, donnees-personnelles.md l. 22) | bleu | 15, 20, 21, 25 | — | aujourd’hui : bleu 24, vert 13 |
| Réceptionné | travaux reçus | vert | 8 | — | — |
| Réglé le 02/ | réglé | vert | 12 | — | — |
| Réservé | mis de côté pour un client : la vente reste à venir | bleu | 5, 12 | — | lu sans pastille seulement |
| Résiliée | résiliée, finie | neutre | 2, 24, 25 | — | — |
| Rétracté | le client s’est rétracté | rouge | 7 | — | — |
| Réussi | réussi | vert | 22 | — | — |
| Révoqué | coupé | rouge | 2, 22 | — | — |
| Sans objet | ne s’applique pas | neutre | 1, 11, 17 | — | — |
| Signé | signé | vert | 6, 8 | — | — |
| Signée | signée | vert | 6, 17 | — | — |
| Sociétés prévenues | prévenues, suite à venir | bleu | 25 | — | — |
| Soldé | payé en entier, fini | neutre | 8 | — | — |
| Suspendu | arrêté pour un temps | orange | 1, 2, 9, 13, 21 | — | aujourd’hui : orange 6, neutre 1, rouge 1 |
| Suspendu avec la société | arrêté avec la société | orange | 22 | — | — |
| Suspendue par l’éditeur | arrêtée par l’éditeur | rouge | 24, 25 | — | — |
| Terminée | finie, rien à faire | neutre | 11, 16, 25, 26 | — | aujourd’hui : neutre 6, vert 2 |
| Traitée par la société | traitée | vert | 25 | — | — |
| Transformé | devenu un autre document | bleu | 6 | — | — |
| Transformé en facture | devenu une facture | bleu | 4, 7, 8, 21, 26 | — | — |
| Transmis | transmis | vert | 6, 9, 14, 17 | — | — |
| Transmise | transmise : fait de notre côté | vert | 9, 25 | — | aujourd’hui : vert 1, bleu 1 |
| TVA à vérifier | TVA à vérifier | orange | 5, 20 | — | — |
| TVA étrangère à régulariser | TVA à régulariser | orange | 5 | — | — |
| Utilisé | déposé et utilisé par le comptable : fait | vert | 16 | — | — |
| Valide | valable | vert | 4 | — | — |
| Validé | validé | vert | 2, 5, 11, 19, 26 | — | — |
| Validé par Paul R. | validé | vert | 10 | — | — |
| Validée | validée : fait | vert | 2, 4, 5, 9, 11, 13, 14, 15, 16, 17, 18, 19, 20, 22, 24, 25, 26 | — | aujourd’hui : vert 111, orange 2 |
| Validée par Paul R. | validée | vert | 10 | — | — |
| Vendu | vendu, fini, rien à faire, comme « Soldé » | neutre | 5, 12, 22 | — | lu sans pastille seulement |
| Vendu, à régler | vendu, à régler au déposant | orange | 12 | — | — |
| Vérifié par le comptable | vérifié | vert | 7, 10 | — | — |
| À affecter | reste à affecter | orange | 11, 16, 23 | — | aujourd’hui : orange 12, neutre 11 |
| À classer | reste à classer | orange | 11, 16, 23 | — | aujourd’hui : orange 11, neutre 9, bleu 2 |
| À faire | reste à faire | orange | 2, 3, 5, 10, 11, 13, 17, 18, 20, 21, 22, 23, 24, 25 | — | aujourd’hui : orange 52, neutre 24, rouge 1 |
| À l’échéance | payé à l’échéance | orange | 12 | — | — |
| À marquer | à marquer | orange | 10 | — | — |
| À revoir | à revoir | orange | 25 | — | — |
| À saisir | à saisir | orange | 11, 17 | — | — |
| À traiter | à traiter | orange | 1, 9, 14, 20 | — | — |
| À transmettre | à transmettre | orange | 9 | — | — |
| À transmettre avant le 10/ | à transmettre | orange | 14 | — | — |
| À valider | à valider | orange | 10, 14, 17 | — | — |
| À venir | prévu, pas encore commencé | bleu | 3, 8, 11, 16 | — | aujourd’hui : bleu 4, neutre 3 |
| À vérifier par votre comptable | chez le comptable, réponse à venir | bleu | 14, 17 | — | — |
| À émettre | à émettre | orange | 6, 8, 9, 26 | — | — |
| Échue | l’échéance est arrivée : reste à encaisser (« Retenue de garantie échue : à encaisser. », tableau-de-bord.md l. 39) | orange | 8, 25 | « Expirée » pour une ouverture de l’éditeur arrivée à son terme ou une demande d’assistance pas prise dans les sept jours (partie 25) : là, « Échue » ne dit pas « reste à encaisser » mais « n’est plus valable », comme « Expirée » ; administration-de-l-editeur.md l. 39 dit « sinon échue » dans sa phrase, sans mot d’écran entre guillemets | aujourd’hui : orange 10, neutre 4 |
| Émis | émis | neutre | 10 | — | — |
