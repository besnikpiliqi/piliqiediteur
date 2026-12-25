# Questions qui attendent l'éditeur

Liste au 14/12/2026 ; les numéros de ligne des règles sont ceux de ce jour. Toutes les autres questions des études ont leur option a, appliquée sans réponse (décision de l'éditeur du 13/12/2026). Celles-ci restent ouvertes pour l'une de deux raisons :

- elles touchent une décision de l'éditeur déjà écrite : cette décision s'applique en attendant, et aucune recommandation ne la remplace ;
- elles choisissent un service extérieur ou un paquet payant (`outillage.md`) : leur option a ne vaut que pour les images de la maquette, jamais pour le code.

Chaque lot nommé ici porte sa marque dans `cahier/5-plan-de-construction.md`. Il ne construit rien sur une option de la question, et l'étape de la feuille de route qui l'attend reste ouverte.

## 1. Services extérieurs : le code n'en écrit que l'interface et sa fausse implémentation

| Question | Ce qu'elle demande | Lots qui l'attendent | Étape de la feuille de route |
| --- | --- | --- | --- |
| Q22.1 | API publique v1 et webhooks, et si OAuth 2.0 en fait partie | L81 | 10 |
| Q23.1 | Le prestataire de paiement en ligne des établissements, avec son nom | L82 | 11 |
| Q23.6 | Agrégateur bancaire (EBICS ou DSP2) | L57 | — |
| Q23.7 | Signature électronique eIDAS | L67, L68, L69, L75 | — |
| Q23.8 | Lecture des pièces (OCR) | L56 | — |
| Q23.9 | Réception des e-mails, adresse de collecte d'un dossier | L52, L56 | — |
| Q23.10 | Authentification unique (SSO) | aucun : pas de SSO sans demande de l'éditeur | — |
| Q23.11 | Plateformes agréées autres que SUPER PDP | L56 | — |
| Q23.12 | Connecteurs vers des outils comptables, OAuth 2.0 | L82 (et L81 pour OAuth 2.0) | 11 |
| Q24.1 | La formule de l'abonnement et son prix | L83 | 12 |
| Q24.4 | Le prestataire d'encaissement des abonnements, avec son nom | L83 | 12 |
| Q24.5 | La plateforme agréée des factures de l'éditeur | L83 | 12 |
| Q25.7 | Outils extérieurs d'administration, de surveillance, de journaux ou de statistiques | L84 (tout l'espace de l'éditeur) | 13 |
| Q18.2 | Canal de dépôt des DSN (net-entreprises.fr) | L71 (le dépôt seul ; la DSN suivie et son dépôt noté se codent) | — |

Le tableau complet des services, avec ceux que les règles ont déjà choisis (Sirene, INPI, envoi recommandé, annuaire de l'Ordre, SUPER PDP, antivirus), est au § 5.9 du plan.

## 2. Questions qui touchent une décision de l'éditeur

| Question | Ce qu'elle demande | Ce qui s'applique en attendant | Lots qui l'attendent |
| --- | --- | --- | --- |
| Q16.1 | Le dossier d'un client lié dont l'exercice est « Tenue hors de PILIQI » tient-il une comptabilité dans l'espace du cabinet ? (option a : oui, comme un dossier non lié) | `comptabilite.md`, l. 17 : en « Tenue hors de PILIQI », PILIQI ne produit aucun FEC et ne saisit rien | L53 et les lots de la tenue du dossier (L54 et suivants), pour ce seul cas |
| Q16.2 | La synthèse d'un dossier garde-t-elle ses tuiles et son graphique, lus dans la comptabilité ? (option a : oui) | `cabinet-hors-des-etablissements.md`, l. 22 : le comptable ne voit ni les chiffres clés ni les graphiques du tableau de bord de son client ; la synthèse lit les soldes de la comptabilité de la société, dans l'espace comptable, à confirmer par l'éditeur | L53 (synthèses 111, 123, 135, 142, 156, 170, 184) |
| Q17.7 | Qui arrête les comptes annuels ? (option a : le comptable fige, puis le propriétaire enregistre l'arrêté par l'organe de la société) | `comptabilite.md`, l. 71 : « Arrêter les comptes », par qui tient la comptabilité (`cahier/4` · R99, R173) | L64, L72 (l'arrêté et le rappel d'approbation) |
| Q18.4 | Qui lit le foyer fiscal du dirigeant dans l'espace de la société ? (option a : le dirigeant concerné seul ; « Paie » n'ouvre que la paie) | `comptes-et-equipe.md`, l. 71 : le propriétaire et les comptes qui ont « Paie », et le dirigeant pour le sien | L74, et la garde « Paie » de L71 pour le foyer |
| C19.12 | À la cession, « rien d'autre ne suit » empêche-t-il de remettre au propriétaire l'état du stock du jour et les chiffres d'affaires mensuels depuis la dernière clôture ? (recommandation : non, ce sont des lectures pour lui seul) | `societe-et-etablissements.md`, l. 105 : seule la valeur du stock sorti est remise ; N19.10 sans ses deux documents | L11 (cession), L78 (stock à la cession) |
| Q25.10 | L'annulation d'une cession par l'éditeur | La cession est définitive ; l'écran est marqué « Question ouverte » | L84, pour l'annulation seule |
| Q26.6 | L'espace de la société garde-t-il ses deux menus ? (option a : oui, tels que la maquette les montre) | Les deux menus et leur choix dans le menu du compte restent tels quels (`ecrans.md`, décision du 13/12/2026) ; rien ne se construit sur un menu unique | L86 |
| Q26.9 | Que montre PILIQI pour un code d'activité dont le libellé officiel porte le mot que le vocabulaire écarte ? (option a : le libellé officiel tel quel, entre guillemets) | La démonstration ne montre que des codes sans ce mot ; aucun libellé n'est réécrit | L86 (et L09, L11 pour l'affichage du code lu au répertoire) |
| Q26.10 | La cloche est-elle un « menu » qui ne montre aucun nombre ? (option a : non, sa pastille dit le nombre de notifications non lues) | `tableau-de-bord.md` : aucun menu n'affiche de nombre ; le code ne montre aucun nombre sur la cloche ; l'image 075 reste telle quelle | L86 |

## 3. Ce que cela laisse au code

Les étapes 10 à 13 de la feuille de route attendent les services de la section 1. Aucune étape n'attend tout entière une question de la section 2 : un lot qui touche l'un des cas ci-dessus code tout le reste, puis s'arrête à la marque de son cas, sans rien construire sur une option.

Les écrans de ces cas sont dessinés dans la maquette :

- avec la décision de l'éditeur qui s'applique ;
- ou, pour un service extérieur, avec un prestataire fictif ;
- et, quand une page de revue le montre, marqués « Question ouverte ».
