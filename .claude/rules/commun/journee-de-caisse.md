---
paths:
  - "**/*{JourneeDeCaisse,JourneesDeCaisse,CloturerLesJournees,GardesDesClotures,FermerSaCaisse}*"
  - "**/*{JourneeDeCaisse,JourneesDeCaisse,CloturerLesJournees,GardesDesClotures,FermerSaCaisse}*/**"
---

# Journée de caisse et clôture du jour

Journée de caisse : calendrier de l’établissement (journée de caisse, date des documents, année des numéros) et clôture du jour (« Fermer ma caisse », relevé d’une caisse personnelle, refus des ventes après la clôture, clôture automatique, ticket Z de chaque jour) ; suit les clôtures, les caisses, la caisse, les factures, les avoirs, les paiements, les devis, les contrats de location et le livre de police. Il porte aussi la ligne mère du thème, CAC16 (une seule caisse par établissement).

## Règles

### Caisse et clôtures

- [CAC16] Caisse et clôtures : une seule caisse par établissement, hors d'un établissement d'un cabinet d'expertise comptable, qui n'a pas de caisse, seulement la caisse sécurisée et ses clôtures (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de l'éditeur, précisée par Claude, option recommandée).
  - [CAC35] Calendrier :
    - [CAC36] Le calendrier d'un établissement est celui de son territoire : sa journée de caisse et ses clôtures, la date de ses documents, l'année de ses numéros, ses échéances, ses relances et ses délais en jours suivent son heure locale, et minuit est son minuit (une vente faite à 20 h en Martinique est du jour même et se clôt au minuit de la Martinique).
  - [CAC37] Clôture du jour :
    - [CAC38] L'établissement clôture sa journée par un bouton, selon les autorisations, sans jamais être bloqué par une caisse personnelle restée ouverte : la clôture du jour la ferme d'office, avec la mention « fermée automatiquement » sur son relevé, et son minuit ferme toute caisse personnelle qui ne l'a pas été ; un établissement d'un cabinet n'a pas ce bouton, sa journée se clôturant d'elle-même à son minuit (décision de Claude, option recommandée).
    - [CAC39] Le propriétaire, un responsable ou une personne autorisée à clôturer la journée peut aussi la fermer pour le vendeur.
    - [CAC40] Le bouton « Fermer ma caisse » reste toujours visible ; sans vente, encaissement ni mouvement d'espèces à fermer, il est grisé, avec la bulle « Aucune vente, aucun encaissement ni aucun mouvement d'espèces à fermer. » ; une caisse ouverte ainsi vide ne retient ni l'ouverture de la caisse de son compte ou un encaissement dans un autre établissement, ni la demande de transmission de la propriété, ni le passage de la propriété : elle se ferme alors d'elle-même, dans la même transaction, avec la mention « fermée automatiquement » sur son relevé, par une fonction de la base faite pour cela, qui verrouille la ligne de la caisse avant de la lire (voir « Tables de la base », « Verrous ») et ne ferme qu'une caisse sans aucun mouvement, de ce compte ou, au passage de la propriété, de l'ancien propriétaire ; chaque geste qui écrit dans une caisse personnelle (vente, encaissement, mouvement d'espèces) relit, sous un verrou partagé de sa ligne, qu'elle est encore ouverte (décision de Claude, option recommandée ; verrous : décision de Claude).
    - [CAC41] Le relevé d'une caisse personnelle compte à part de ses encaissements les sorties d'espèces des rachats qu'elle a payés, chacune justifiée par son rachat (voir « Achats et stock »).
      - [CAC42] Il compte de même à part le règlement en espèces d'un déposant, justifié par son dépôt ; une reprise sur une vente ne sort jamais d'espèces (voir « Livre de police et objets d'occasion ») (décision de Claude).
    - [CAC43] Il compte de même à part les dépôts de garantie qu'elle a reçus ou rendus dans un établissement « Location », chacun justifié par son dépôt : ni vente ni paiement d'une facture (voir « Hébergement, chantiers et location », « Location ») ; la part gardée qui règle une facture compte dans ses encaissements du mode « Dépôt de garantie », jamais en espèces, et une indemnité à part.
    - [CAC44] Un paiement en ligne et sa contre-passation, enregistrés sans vendeur, par PILIQI ou, pour un compte débranché chez Stripe, à la main, n'entrent dans aucune caisse personnelle : seulement dans la clôture du jour de l'établissement, dans le mode « Paiement en ligne » (voir « Paiements et avoirs, demandes répétées », « Paiement en ligne » ; décision de Claude ; compte débranché : décision de Claude, option recommandée).
    - [CAC45] La fenêtre de confirmation prévient qu'ensuite plus aucune vente n'est possible ce jour-là, et la caisse refuse toute vente jusqu'à son minuit.
    - [CAC46] Après la clôture manuelle du jour, jusqu'à son minuit, aucune caisse ne s'ouvre et sont refusés les tickets, les factures, les avoirs, les acomptes, les dépôts de garantie reçus ou rendus, les remboursements et les paiements en espèces, à la caisse comme hors d'elle : « La journée est clôturée : ce geste se fera après minuit. » ; seuls se notent encore les paiements reçus hors de la caisse en un autre mode et les paiements en ligne, qui comptent dans la clôture suivante (CAC58, « les encaissements par mode de paiement ») (décision de Claude, option recommandée).
    - [CAC47] Sans clôture manuelle, la clôture automatique le fait, passé son minuit, et les journées manquées sont rattrapées dans l'ordre.
    - [CAC48] Un ticket Z est produit chaque jour du calendrier, dimanches et jours de fermeture habituelle compris, à partir de la première vente de l'établissement, même à zéro, tant que l'établissement n'est pas fermé, et numéroté selon l'année de la journée clôturée. Rien n'est déclaré à l'administration pour un jour sans opération.
