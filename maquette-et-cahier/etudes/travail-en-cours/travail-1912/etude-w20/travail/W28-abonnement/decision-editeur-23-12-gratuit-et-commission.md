# Décision de l'éditeur du 23/12 : cabinet gratuit et commission sur les paiements par Stripe

## Texte de l'éditeur (mot pour mot)

« ecoute pour le comptable je pense laisser tout gratuite pour toujours mais au moins il doit inviter un client et ce client est abonnée, donc il peux avoir d'autres client qui sont hors piliqi et les geres dans piliqi, c'est le client (la societe) qui paye deja 15€ht. Mais peut je doit appliquer une commission de 0.20€ht ( et tous ces comission doit etre afficher dans l'escpace editeur) par transaction avec stripe à part les comission de stripe pour le comptable pour les clients qui sont dehors piliqi. Et je pense enlever les paiments par stripe de la formule dans la carte qui est 20€ht, de mettre dans le forfait inclus mais de mettre une note dans la bulle à cote pour dire que chaque transaction coute 0.20€ht, donc au niveau de paiment pas stripe c 'est 0.20€ht pour tout le monde. »

Suivi de : « fait une pause ». Rien n'est encore appliqué.

## Précision de l'éditeur (23/12, mot pour mot)

À la proposition « Si le risque est réel, je vous proposerai une condition neutre : « au moins un client lié et abonné », quel que soit celui qui a invité l'autre. », l'éditeur répond : « ouii c est ca que je voulais dire et pas conditioné ».

La condition de la gratuité est donc neutre, décision de l'éditeur :
- le cabinet a au moins un client lié et abonné à PILIQI, quel que soit celui qui a invité l'autre (le cabinet, la société, ou un lien fait autrement) ;
- la gratuité ne dépend jamais du fait que le cabinet ait amené ce client.
Elle remplace la lecture « il doit inviter un client » du point 1 ci-dessous.

## Ce que Claude en comprend

1. Cabinet d'expertise comptable : PILIQI lui est gratuit, pour toujours.
   - Condition (précisée plus haut) : au moins un client lié et abonné à PILIQI, quel que soit celui qui a invité l'autre. C'est ce client qui paie déjà la fonction « Votre comptable », 15 € HT par mois.
   - Une fois la condition remplie, le cabinet peut aussi gérer dans PILIQI ses autres clients, ceux qui ne sont pas abonnés à PILIQI.
2. Commission de PILIQI : 0,20 € HT par transaction payée par Stripe, en plus des frais de Stripe lui-même.
   - Elle vaut pour tout le monde : chaque société, et chaque cabinet pour ses clients hors de PILIQI.
   - Chaque commission s'affiche dans l'espace de l'éditeur.
3. Carte : la fonction « Paiement par lien » (20 € HT par mois) sort de la carte et entre dans le forfait de base.
   - Sa bulle d'aide dit que chaque transaction coûte 0,20 € HT.

## Ce que cela change (à faire quand l'éditeur dit de reprendre)

- **Règles :**
  - abonnements.md et abonnements-formules.md : carte sans « Paiement par lien », forfait, bulle, plafond ;
  - integrations-et-paiement-en-ligne.md : commission sur chaque paiement, prise par Stripe Connect ; facture des commissions avec sa TVA ;
  - administration-de-l-editeur.md : écran des commissions de l'éditeur ;
  - cabinets.md, equipe-du-cabinet.md et production-comptable-du-cabinet.md : gratuité du cabinet et sa condition ; clients hors de PILIQI ;
  - CLAUDE.md, s'il faut.
- **Étude W28-abonnement :** l'« Offre cabinet » proposée change. Elle prévoyait 0 € pour tout cabinet vérifié, 3 membres, 20 Go, 5 € par 100 Go, et 3 mois offerts au client invité. Il faut la reprendre :
  - la page SP17 et son simulateur ;
  - les questions QCAB1 à QCAB11, dont plusieurs tombent.
- **Écrans :**
  - la page de la carte (v9) : la case « Paiement par lien » disparaît, et la bulle du forfait parle des 0,20 € HT ;
  - les écrans d'abonnement d'une société ;
  - l'abonnement du cabinet ;
  - l'espace de l'éditeur, avec un écran des commissions : liste, totaux par mois et par société, recherche par index ;
  - l'écran « Paiement par lien » d'un établissement, qui annonce le coût.
- **Plan :**
  - une table des commissions (niveau Société, clé composée, unicité sur l'identifiant du paiement Stripe), et sa table de totaux pour l'espace de l'éditeur ;
  - la facture mensuelle des commissions ;
  - le rangement dans le découpage.

## Points à trancher ensuite

Pour chacun, l'option a sera proposée à l'éditeur au moment de reprendre. Aucun prix n'est tranché par Claude.

1. Ce qu'est une « transaction » : chaque paiement réussi par un lien. Ni un lien créé, ni un essai refusé. (Option a.)
2. Ce que devient la commission quand le paiement est remboursé ou contesté. C'est une question d'argent : l'éditeur décide.
3. La façon de prendre la commission :
   - option a : retenue par Stripe sur chaque paiement (frais de plateforme de Stripe Connect), puis facturée chaque mois par PILIQI avec sa TVA ;
   - à vérifier sur les textes : TVA de la commission, mentions de la facture, et place de PILIQI vis-à-vis de Stripe.
4. Le cabinet qui perd sa condition, parce que son seul client abonné part ou arrête « Votre comptable » : délai, puis accès réduit, sans jamais rien effacer. La durée et le sens de l'accès réduit sont à proposer.
5. Le cabinet nouveau, tant qu'aucun client invité n'est abonné : ce qu'il peut déjà faire (inscription, vérification, équipe, méthodes).
6. Ce qu'un cabinet gratuit a sans limite ou avec une limite : membres de son équipe, place de ses documents. C'est une question de prix : l'éditeur décide.
7. Le plafond de la carte : 79 € HT jusqu'ici. Sans « Paiement par lien » (20 €), la somme des fonctions fait 69 € + 13 € de forfait = 82 €. Le plafond garde-t-il 79 € ? C'est un prix : il reste à 79 € tant que l'éditeur ne dit rien d'autre.

## Question de l'éditeur (23/12) : gratuit à partir de 3 clients liés ?

L'éditeur demande, mot pour mot : « ou une formule que à partir de 3 client lie sera gratuit!! dit moi ».

Claude recommande de garder 1 client lié et abonné. Raisons :
- Déontologie. Avec un seuil de 3, la gratuité devient une récompense pour avoir amené des clients. C'est le cas que l'étude W28-abonnement juge risqué sans réponse écrite de l'Ordre (`recherche-droit-et-deontologie.md`, cas B ; ordonnance 45-2138, art. 24 ; code de déontologie, art. 145, 146 et 155). Avec 1 client, la condition est naturelle : un cabinet n'a rien à faire dans PILIQI sans au moins un client qui y est.
- Concurrence. Aucun logiciel français relevé ne rend l'accès du cabinet gratuit à partir d'un nombre de clients. La plupart le donnent sans condition (`recherche-logiciels-francais.md`).
- Simplicité. Un seuil de 3 demande un prix pour les cabinets qui ont 1 ou 2 clients, un délai de grâce sous le seuil et des contrôles contre les faux clients (`recherche-economie-et-abus.md`).
- Recette. Chaque client lié paie déjà 13 + 15 = 28 € HT par mois, plus 0,20 € HT par paiement.

En attendant sa réponse, la décision de l'éditeur reste celle de la précision plus haut : au moins 1 client lié et abonné.

## Nouvelle proposition de l'éditeur (23/12) : gratuit, mais seulement avec les clients déjà sur PILIQI

L'éditeur écrit, mot pour mot : « bon alors je pense faire autrement , donc un comptable peut utiliser gratuit piliqi mais uniqument avec les client deja sur piliqi, dit moi ? »

Ce que Claude en comprend :
- Le cabinet utilise PILIQI gratuitement, sans condition de nombre.
- Il n'y travaille qu'avec ses clients déjà sur PILIQI, c'est-à-dire les sociétés abonnées et liées à lui, qui paient la fonction « Votre comptable ».
- Il ne gère pas dans PILIQI les clients hors de PILIQI. Cela remplace le point 1 ci-dessus (« il peut avoir d'autres clients hors PILIQI ») et la précision sur la condition.

Avis de Claude : oui, c'est la meilleure solution. Raisons :
- La gratuité ne dépend plus d'aucun client amené : le risque de déontologie disparaît.
- C'est l'usage des logiciels français relevés : le comptable entre gratuitement chez ses clients.
- Il n'y a ni seuil, ni délai de grâce, ni contrôle de faux clients.
- Le cabinet sans client n'a rien à payer. Il s'inscrit, se fait vérifier, prépare son équipe et ses méthodes, et invite ses clients.
- La fin d'un lien suit les règles qui existent déjà (copie à la fin du lien, `echanges-cabinet-client.md`).

Point à trancher : la facturation des honoraires du cabinet dans son propre établissement.
- Option a (recommandée) : gratuite vers ses clients liés.
- Pour facturer un client hors de PILIQI, le cabinet prend le forfait comme toute entreprise. C'est un prix : la réponse de l'éditeur est obligatoire.
- Autre choix possible : la facturation des honoraires reste gratuite vers tout client.

En attendant sa réponse, Claude prépare l'étude W30 sur cette proposition. Aucune règle ne s'écrit sur le point du prix avant que l'éditeur réponde.

## Réponse de l'éditeur (23/12) : tout est gratuit pour le cabinet, et seulement avec les clients sur PILIQI

L'éditeur écrit, mot pour mot : « pour le comptable tout est gratuit, car de tout facon eux se font payer hors piliqi , normalemnt par prelevement de leur banque »

À la question posée par Claude (« Pour facturer un client qui n'est pas sur PILIQI, le cabinet prend-il le forfait comme une entreprise (a), ou est-ce gratuit (b) ? »), il ajoute : « mais deja le comptable peut pas utiliser piliqi avec des client hors piliqi! ». La question n'avait donc pas lieu d'être.

Décision de l'éditeur :
- tout PILIQI est gratuit pour un cabinet, sans condition de nombre ;
- le cabinet ne travaille dans PILIQI qu'avec ses clients déjà sur PILIQI, c'est-à-dire les sociétés liées à lui : ses dossiers, sa production, ses échanges ;
- il ne facture dans PILIQI ses honoraires qu'à ces clients-là, gratuitement ;
- un client hors de PILIQI n'a rien dans PILIQI : ni dossier, ni fiche client, ni facture ; le cabinet le gère et le facture ailleurs ;
- le cabinet se fait payer le plus souvent par prélèvement de sa banque, hors de PILIQI : PILIQI note seulement le paiement d'une facture, comme toujours, sans aucune opération de banque ;
- un paiement par lien Stripe, s'il en fait, porte la commission de 0,20 € HT, comme pour tout le monde.

## Réponse de l'éditeur (23/12) : membres et place du cabinet

L'éditeur écrit, mot pour mot : « tout est gratuit sans limite. c 'est le client qui paye pour le stockage. deja tous les docoments seront du client et le client peux pas mettre trop de document si la limite atteint donc 1GB »

Décision de l'éditeur :
- l'équipe du cabinet n'a pas de limite de membres, sans rien à payer ;
- la place des documents du cabinet n'a pas de limite, sans rien à payer : aucun envoi du cabinet ne se refuse faute de place, et aucune alerte de place ne part pour lui ;
- le stockage est payé par le client. Ses documents comptent dans sa place (1 Go compris, puis la fonction « Stockage ») ; à place pleine, ses propres dépôts se refusent, comme le disent déjà les règles.

Effet sur les règles (à écrire avec W30) :
- place-des-documents.md l. 25 : « tant que son abonnement ne fixe pas sa place comprise… » devient « sa place n'a pas de limite » ; la page d'abonnement du cabinet garde « [x] utilisés » sans barre ;
- ce que l'équipe du cabinet dépose chez un client COMPTE dans la place du client, mais ne se refuse jamais faute de place (décision de l'éditeur, ci-dessous) : la règle actuelle « ne compte dans aucune place » (place-des-documents.md l. 25, et la liste « Ne comptent jamais », l. 14) change.

## Précision de l'éditeur (24/12) : les dépôts du cabinet remplissent la place du client

À la phrase de Claude « Je garde aussi une règle qui existe déjà : ce que le cabinet dépose chez un client ne compte dans la place de personne. Le travail du cabinet n'est donc jamais bloqué parce que la place de son client est pleine. », l'éditeur répond, mot pour mot : « oui le comptable peut mettre autant de document mais c 'est le compte du client se remplit et donc si atteint le limite alors il doit payer afin qu'il puisse telecharcher des nouveau documemnt mais le comptable peut mettre toujours »

Décision de l'éditeur :
- chaque document que le cabinet dépose chez un client compte dans la place de ce client ;
- un dépôt du cabinet ne se refuse jamais, même place pleine ou dépassée : la place du client peut passer au-delà de 100 % ;
- place atteinte, ce sont les nouveaux dépôts du client lui-même qui se refusent, jusqu'à ce qu'il prenne de la place en plus (fonction « Stockage ») ;
- les alertes de place du client (règles existantes) comptent aussi ces dépôts.
- ce que dépose chez le client l'expert-comptable déclaré (comptable hors de PILIQI, `cabinets.md`) suit la même règle : compté, jamais refusé (décision de Claude, option recommandée) ; place-des-documents.md l. 14 les cite ensemble (« ce que déposent chez leur client le cabinet lié et l'expert-comptable déclaré »).
Effet : place-des-documents.md l. 14 (« Ne comptent jamais ») et l. 25 (cabinet) à récrire ; tests : un dépôt du cabinet accepté place pleine et compté, un dépôt du client refusé ensuite.
