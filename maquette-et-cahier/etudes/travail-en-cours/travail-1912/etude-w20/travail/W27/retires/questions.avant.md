# Lot W27 · questions à l'éditeur (caisse au comptoir en option)

Chaque question a trois options. L'option a est recommandée : elle est écrite dans les règles proposées (`travail/W27/propositions-regles.md`) et dessinée dans les lots W27a à W27i ; elle s'applique si l'éditeur ne répond pas. Les écrans cités sont ceux des lots (`lots/W27x.json`).

## QW27-1 · Ce que coûtent 20 € HT par mois

« Peut-être mettre 20 € HT par caisse » : une caisse, c'est quoi ?

- **a (recommandée)** : 20 € HT par mois par établissement dont la caisse au comptoir est active. Un établissement a une seule caisse au comptoir (règle déjà en place) ; tous les vendeurs y ouvrent leur caisse personnelle sans rien payer de plus. Comptée au jour près, TVA du territoire, à l'année moins 15 %.
- **b** : 20 € HT par mois par caisse personnelle (chaque vendeur qui encaisse) ; un établissement de quatre vendeurs paie 80 €.
- **c** : 20 € HT par établissement, mais dégressif (par exemple 20 € la première, 15 € les suivantes).

Raison de a : c'est la lecture la plus simple de « 20 € par caisse » avec la règle d'une caisse par établissement ; b ferait payer chaque vendeur de l'équipe et pousserait à partager un même compte pour payer moins.
Écrans : SP8-abonnements (W27a-C1), N24.1-abonnement-actif (W27d-C1), N24.10-changer-votre-formule-fenetre (W27d-C25), N24.15-activer-la-caisse-a-la-validation (W27b-1).

## QW27-2 · Une formule comprend-elle une caisse ?

- **a (recommandée)** : aucune ; chaque caisse au comptoir se paie 20 € HT, l'établissement compris dans la formule comme les autres.
- **b** : la Complète comprend la caisse de son établissement compris.
- **c** : chaque formule comprend la caisse de son établissement compris.

Raison de a : beaucoup d'établissements ne vendent qu'en factures ; une caisse comprise ferait payer à tous ce qui ne sert qu'à ceux qui vendent au comptoir, ce que l'éditeur a voulu éviter.
Écrans : SP8-abonnements (W27a-C1), N24.15-activer-la-caisse-a-la-validation (W27b-1), N24.1-abonnement-actif (W27d-C1).

## QW27-3 · Où et quand la caisse se propose

- **a (recommandée)** : à la validation, sur « Votre abonnement commence », une case non cochée par établissement et « Activer la caisse » ; pour une société invitée par son cabinet, les mêmes cases sur la page de l'invitation ; pour un établissement créé ou rouvert plus tard, une ligne de l'« À faire » (« … vend-il au comptoir ? », « Activer la caisse », « Pas de caisse ici ») ; rien ne bloque.
- **b** : une étape à part, obligatoire, avant « Votre abonnement commence », qu'il faut répondre pour continuer.
- **c** : une case à l'étape « Votre vente » de la création de chaque établissement, cochée ou non dès la création.

Raison de a : l'éditeur veut proposer la caisse « quand la société valide son établissement », sans l'attribuer d'office ; a la propose au bon moment sans rien bloquer, et c ferait payer avant la validation.
Écrans : images-module-24-E24.1-verification-validee-abonnement-proprietaire (W27b-C3), N24.15-activer-la-caisse-a-la-validation (W27b-1), N13.5-invitation-du-cabinet (W27b-C6), N24.16-a-faire-cave-ferrand-vend-il-au-comptoir (W27c-1), N24.17-activer-la-caisse-cave-ferrand-fenetre (W27c-3).

## QW27-4 · Quand la désactivation prend effet

- **a (recommandée)** : ce soir à minuit, après la clôture du jour, qui ferme les caisses personnelles encore ouvertes ; jamais refusée ; annulable jusque-là ; le jour compte.
- **b** : tout de suite, mais refusée tant qu'une caisse personnelle est ouverte.
- **c** : au 1er du mois suivant.

Raison de a : la journée en cours se clôt normalement, sans ticket coupé en deux, et le propriétaire n'est jamais bloqué par un vendeur absent.
Écrans : N24.18-desactiver-la-caisse-vincennes-fenetre (W27d-1), N24.18-desactiver-la-caisse-vincennes-apres (W27d-2).

## QW27-5 · Noms des menus d'un établissement sans caisse au comptoir

- **a (recommandée)** : « Registre sécurisé », « Clôtures », « Moyens de paiement ».
- **b** : un seul menu « Registre et clôtures », les moyens de paiement dans les paramètres de l'établissement.
- **c** : les noms d'aujourd'hui (« Caisse sécurisée », « Clôtures de caisse », « Réglages de la caisse »).

Raison de a : sans caisse au comptoir, « caisse » dans un menu ferait croire qu'il y en a une ; les trois noms disent ce qui reste vraiment.
Écrans : E11.7-tableau-de-bord-lyon-vaise-sans-caisse (W27h-1), N6.17-menu-responsable-sans-caisse (W27h-2), N6.18-moyens-de-paiement-sans-caisse (W27h-3), N6.21-clotures-sans-caisse (W27h-6).

## QW27-6 · Les fonctions qui ne servent pas à une société

« Les formules qui ne lui servent à rien, il faut les bloquer ? »

- **a (recommandée)** : ne bloquer aucune formule ; bloquer seulement ce qui ne sert jamais (pas de caisse au comptoir pour un cabinet) ; griser chaque ligne qui ne sert pas ce jour-là, avec sa raison (régime micro sans régime réel à venir, franchise en base sans sortie à venir, aucun établissement en « Revente d'articles ») ; proposer la formule la moins chère qui a tout ce qui sert ; une fenêtre prévient quand on choisit plus haut, sans bloquer.
- **b** : bloquer la formule dont une fonction ne sert pas (par exemple la Complète au régime micro).
- **c** : cacher les lignes qui ne servent pas, sans les griser ni prévenir.

Raison de a : une société peut avoir besoin demain de ce qui ne lui sert pas aujourd'hui (passage au réel, sortie de la franchise) et le blocage l'empêcherait de s'y préparer ; griser explique, la fenêtre évite de payer pour rien.
Écrans : N24.20-premieres-etapes-lignes-grisees (W27f-1), N24.20-changer-votre-formule-lignes-grisees (W27f-2), N24.20-choisir-la-complete-avertissement (W27f-3).

## QW27-7 · Une formule « à la carte »

« La formule avec la carte, c'est mieux. »

- **a (recommandée, dessinée)** : les quatre formules restent ; les quantités se prennent à la carte en options (établissements, comptes, factures, caisses au comptoir), chacune avec son prix ; les lignes qui ne servent pas sont grisées ; la formule proposée est la moins chère.
- **b** : comme a, plus le lien avec un cabinet et le paiement par un lien Stripe en options ajoutables à toute formule (prix à fixer ; change la règle qui réserve le cabinet lié à la Complète).
- **c** : une formule entièrement à la carte, chaque fonction cochée et payée à part (tous les écrans des formules à redessiner).

Raison de a : elle donne la carte là où elle a du sens (les quantités) sans défaire les formules déjà acceptées ni la règle du cabinet lié.
Écrans : N24.10-changer-votre-formule-fenetre (W27d-C25), N24.20-changer-votre-formule-lignes-grisees (W27f-2), SP8-abonnements (W27a-C1).

## QW27-8 · Sans caisse au comptoir, toute vente est-elle une facture comptée ?

- **a (recommandée)** : oui ; sans caisse au comptoir, aucun ticket : chaque vente, « Sur place » et « À emporter » compris, est une facture comptée dans le forfait de factures ; le registre sécurisé et la clôture du jour restent.
- **b** : un ticket simple reste possible sans caisse, non compté dans le forfait.
- **c** : les factures d'un établissement sans caisse ne comptent pas dans le forfait.

Raison de a : un ticket suppose la caisse (série, ticket Z, comptage) ; garder un ticket sans caisse rouvrirait une caisse sans la payer. Les paiements de particuliers, même sur factures, passent par le registre sécurisé et les clôtures, comme la loi le demande.
Écrans : E11.7-tableau-de-bord-lyon-vaise-sans-caisse (W27h-1), N6.19-encaisser-en-especes-sans-caisse (W27h-4), N6.20-cloture-du-jour-hors-des-caisses (W27h-5).
