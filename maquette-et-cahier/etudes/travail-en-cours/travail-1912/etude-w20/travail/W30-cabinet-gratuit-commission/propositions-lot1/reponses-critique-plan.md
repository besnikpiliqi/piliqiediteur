# Réponses à la critique du plan du lot 1

Fichiers corrigés :
- `plan-lot1.json`, refait par `outils-w30/corriger_plan.py`, qui repart toujours de `plan-lot1.avant-critique.json`. Il a 134 entrées, dont 2 « nouveau » et 6 points de droit. Chaque entrée a maintenant une clé `marque`.
- `couverture-lot1.tsv`, refait par `outils-w30/corriger_couverture.py`, qui repart de `couverture-lot1.avant-critique.tsv`. Il a 604 lignes, dont une ou plusieurs lignes « critique-plan-lot1 » par défaut.
- `questions-lot1.md` : QW30-1, avec l'option a et « Ce que dit la loi ».
- `outils/controle.py`, `outils/controle_plan.py` (nouveau), `outils/fabriquer_essais.py` (nouveau), `outils/essayer.py` (nouveau) et `outils/essais/faux-*.json` (nouveaux).
- `../dl/annexe7-regles-de-gestion-v2.0.xlsx` et `../dl/annexe7-extrait.txt`.

Les 26 défauts sont tous corrigés. Un seul point est refusé : le troisième de N19, un rappel facultatif dans CLAUDE.md. La preuve est donnée à N19.

## Défauts bloquants

| Défaut | Réponse | Où |
|---|---|---|
| B1 | Corrigé. Le dépôt du cabinet lié et celui de l'expert-comptable déclaré sortent de la liste des envois qui ne comptent jamais. Seules y restent les natures de la ligne 14, même déposées par le cabinet. « tant que son abonnement ne fixe pas sa place comprise » est ôté. Les tests du cabinet sont ajoutés : dépôt compté chez le client, jamais refusé, place au-delà de 100 %, seuls les dépôts de la société refusés. | pd26 |
| B2 | Corrigé. La ligne dit « … dépasse la place comprise, hors un envoi du cabinet lié ou de l'expert-comptable déclaré chez la société, compté et jamais refusé ». « les dépôts restent refusés » devient « les dépôts de la société restent refusés ». Dans les trois messages, le texte dit « vos nouveaux dépôts ». | pd23 |
| B3 | Corrigé. pd21 fait partir l'alerte quand un envoi du cabinet lié ou de l'expert-comptable déclaré porte la place à la place comprise. Le texte de cette alerte est propre à ce cas : « vos prochains dépôts seront refusés ; ceux de votre comptable continuent… ». Le texte de 80 % dit « vos nouveaux dépôts ». vt97 note chaque seuil pour un envoi du comptable. | pd21, vt97 |
| B4 | Corrigé. Le changement de contexte par `set_config(…, true)` existait déjà (tables-de-la-base, l. 133), mais il n'était pas écrit pour ce cas. C'est fait. vt97 dit que, pour un envoi du cabinet lié, la fonction se lance dans le contexte de la société du lien actif, verrouille sa ligne et ne rend rien au cabinet. L'alerte part dans le contexte de cette société. ic33 ajoute cette écriture aux écritures par le lien actif : une seule fonction `SECURITY DEFINER`, lien actif et cabinet actif, journal d'audit. tb226 refuse la lecture de `place_documents` au contexte posé par un geste du cabinet. pd13 nomme les chemins de dépôt. pd26 a les tests : sans lien, lien terminé, autre client, lecture refusée, ligne du cabinet inchangée, `app:verifier-isolation`. | vt97, ic33, tb226, pd13, pd26 |
| B5 | Corrigé, première option de la critique, donc sans QW30-2. L'éditeur veut voir chaque commission dans son espace : ce qu'il a dit prime sur la lecture « total par mois » du relevé. La règle (11) et DROIT-e listent chaque commission par page, sur les index (mois, date) et (societe_id, mois, date). Chaque ligne donne la date, la société par uuid, sa dénomination et son SIREN, l'établissement tel que la facture le nomme, la référence PILIQI, le HT, le taux, le retenu, le rendu, l'état et le numéro de facture. Les totaux par mois et par société sont lus dans `commissions_mois`. Jamais de client, jamais d'identifiant Stripe, chaque lecture au journal de l'éditeur. L'exception d'isolation est écrite. | NEW (11), DROIT-e, ad46, ad69, ad97, il81, tb146, vt96 |
| B6 | Corrigé. ab20 remplace aussi le renvoi par « (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable ») ». La nouvelle entrée cb35 ne change que ce renvoi, et la ligne raccourcit de 29 caractères. Le reste de la ligne (fin du lien) reste au lot 2. La couverture range maintenant cabinets.md l. 35 au lot 1. controle.py cherche désormais « abonnement à part » (faux-14). | ab20, cb35 |
| B7 | Corrigé. La demi-phrase sur un prix futur du cabinet est retirée. ab82 n'ajoute que la commission aux lignes de prix datées. td59 garde « changement de prix annoncé » pour le cabinet, car le prix de la commission le touche. | ab82, td59 |

## Défauts non bloquants

| Défaut | Réponse | Où |
|---|---|---|
| N1 | Corrigé, deuxième option de la critique. Toute la commission, c'est-à-dire la retenue, la facture du mois et `4711`, va dans le lot du forfait (L83, étape 12). Les sessions de L82 n'ont pas de commission. | np31, fr26, fr27 |
| N2 | Corrigé. af53 ne garde que les phrases du lot 1, sans renvoi à un fichier d'étude, et garde « sans jamais « validé par l'Ordre » ». Le reste (seuls les clients liés, fin du lien) va au lot 2. | af53 |
| N3 | Corrigé, mais dans place-des-documents.md (pd22), pas dans cabinets.md. cabinets.md n'a que 537 caractères de marge, alors que place-des-documents en a 19 699. pd22 écrit sur la page « Abonnement » et sur la page de l'invitation que les documents déposés par le cabinet comptent dans la place du client. La couverture note cabinets.md l. 52 comme « laissée », avec ce renvoi. | pd22 |
| N4 | Corrigé. Aucun prix n'est écrit en dur. in24, ec96, af26, af30 et de40 disent « au prix HT lu au moment de l'affichage », ou « lu dans les tarifs de la démonstration ». Les textes, avec [prix HT] et [retenu TTC], sont écrits une seule fois dans la règle (9) du nouveau fichier, avec leur forme à 0 €. Les tests au prix d'un forfait propre et à 0 € sont dans la règle (15). | in24, ec96, af26, af30, de40, NEW (9), (15), DROIT-d |
| N5 | Corrigé. Le prix et le taux sont lus au jour du paiement. Une session encore ouverte à la date d'un changement de prix ou de taux expire et se recrée. Le test est ajouté dans la règle (15). DROIT-a dit la même chose. | NEW (3), (15), DROIT-a |
| N6 | Corrigé. Une commission trouvée après la facture de son mois va sur une « Facture complémentaire des commissions de [mois] », émise dès qu'elle est trouvée. Elle n'entre pas dans le mois en cours, car la facture récapitulative ne couvre que les opérations exigibles dans le même mois civil (BOI-TVA-DECLA-30-20-10-40, § 80). L'uuid de la facture est gardé sur chaque commission. | NEW (4), (12), DROIT-f, ab91, ad97 |
| N7 | Corrigé. pd25 garde les trois points : la liste de ce qui compte dans la place du cabinet, « aucune alerte » et « « [x] utilisés », sans barre ». L'entrée ne remplace que les trois passages nommés par la critique. | pd25 |
| N8 | Corrigé. af56 refuse « les dépôts suivants de la société … jamais ceux de son cabinet lié ou de son expert-comptable déclaré ». af53 dit la même chose dans les conditions générales. | af56, af53 |
| N9 | Corrigé. Chaque entrée a une clé `marque`, qui suit organisation-du-travail.md : une règle sans marque se tient comme une décision de l'éditeur. La clé dit l'un de quatre cas. (1) Décision de l'éditeur seule : sans marque. (2) Décision de Claude seule : « (décision de Claude, option recommandée) ». (3) Les deux à la fois : marques séparées comme aux lignes 12 et 20 de place-des-documents.md, « ([partie de l'éditeur] : décision de l'éditeur ; le reste : décision de Claude, option recommandée) ». Une marque de Claude déjà sur la ligne se sépare de même, et la marque de Claude ne couvre jamais la partie de l'éditeur. (4) Renvoi : « marque existante gardée ». controle.py refuse une raison qui cite P1 à P8 quand le texte ajoute une marque de Claude sans « décision de l'éditeur » (faux-11). Une entrée juste, à marques séparées, est dans essai-complet.json et passe, ce qui prouve que le contrôle ne refuse pas à tort. | toutes les entrées ; outils/controle.py |
| N10 | Corrigé. La TVA ne va en `44566` que si la société la déduit. Sinon, tout le retenu est une charge : franchise en base, société sans droit à déduction, territoire sans TVA. `4711` se solde par le paiement de la facture, importée en charge avec « Charges ». Sans « Charges », son écriture et celle de son paiement se génèrent d'elles-mêmes (ab54). cc40 écrit l'exception à « Mettre en attente » pour les parts d'un versement de Stripe, et la commission du dernier mois de l'exercice (travaux d'inventaire). W30-5 garde la vérification par un expert-comptable : `627`, `6278` ou `6511`, et `4711`, `401` ou `4091`. | NEW (13), DROIT-c, ch32, cc37, cc40, ab54, W30-5 |
| N11 | Corrigé. L'entrée np-fin, à la fin de nouveau-piliqi.md, liste les écrans qui attendent leur image acceptée : onglet « Commissions », case d'acceptation, PDF de la facture des commissions et de la facture complémentaire, page « Abonnement » du cabinet, barre de la place au-delà de 100 %, nouveau texte de l'alerte « pleine ». | np-fin, NEW (16) |
| N12 | Corrigé. BOI-TVA-CHAMP-20-10, remarque 3, s'ajoute pour Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon. La mention de la facture est celle que « Documents de vente » donne déjà : « TVA non applicable, art. L. 211-92 du CIBS ». | NEW (6), DROIT-b, W30-4 |
| N13 | Corrigé. L'annexe 7 v2.0 a été prise sur impots.gouv.fr (archive des spécifications externes v3.3) et copiée dans `dl/annexe7-regles-de-gestion-v2.0.xlsx`. Son extrait, avec l'adresse, est dans `dl/annexe7-extrait.txt`. BR-CO-17 vaut pour le flux F1. G1.53 ne vaut que pour le flux F10, l'e-reporting : elle est donc retirée de l'argument. DROIT-a et QW30-1 disent maintenant que l'art. 242 nonies A, I, 11°, n'interdit pas, à lui seul, un arrondi ligne par ligne. Ce refus repose sur la seule BR-CO-17. | DROIT-a, NEW (5), W30-3, QW30-1 |
| N14 | Corrigé. Chaque article de TVA des règles (4) à (6), de DROIT-a, DROIT-b et DROIT-f, et de W30-2 à W30-4 porte « relu avec le CIBS au lot qui le code ». DROIT-f cite BOI-RES-TVA-000253 (`dl/b-cibs.txt`) : la TVA passe au CIBS le 1er janvier 2027, et les dispositions du CGI sur le format des factures et leur transmission électronique gardent leur portée tant que la partie réglementaire du CIBS ne les reprend pas. | NEW (4)–(6), DROIT-a, DROIT-b, DROIT-f, W30-2–W30-4 |
| N15 | Corrigé. Le remboursement partiel chez Stripe est réessayé chaque nuit tant que le compte reste connecté. L'éditeur prend le relais au bout de 30 jours d'échec, ou dès que le compte est déconnecté. Il voit le cas dans « À traiter » (ad91) et rend la somme par un virement fait hors de PILIQI, sur les coordonnées que le propriétaire lui donne hors de PILIQI. PILIQI ne garde jamais de coordonnées bancaires. Deux opérateurs notent le virement (ab85, ad30). Le message de la page « Abonnement » est dans pd22 et NEW (5). Les tests du compte déconnecté sont dans NEW (15). | NEW (5), (15), ab85, ad30, ad91, pd22, QW30-1 |
| N16 | Corrigé. La société se trouve par le champ `account` de la notification, l'identifiant du compte connecté, qui est déjà une unicité voulue. La commission se trouve ensuite par l'unicité (societe_id, identifiant de la commission chez Stripe), déclarée dans la règle (2) et dans la table de la règle (10). ab93 le dit. ad73 ajoute les droits de la clé restreinte sur `application_fee` : lecture, et écriture des remboursements partiels. | NEW (2), (10), ab93, ad73 |
| N17 | Corrigé. controle.py a les onze contrôles qui manquaient, plus la recherche des restes « page dédiée », « abonnement (est) à part » et « ne fixe pas sa place comprise », et celle des codes de l'étude (P1–P8, Q1–Q13, K1–K8). Chaque défaut a son faux JSON (`outils/essais/faux-01` à `faux-15`), fait par `fabriquer_essais.py` à partir de `essai-complet.json` avec un seul défaut. `essayer.py` vérifie que chacun échoue (code 1) avec son seul message attendu, sans aucune autre erreur. L'identifiant de modèle d'IA n'est écrit dans aucun fichier : il est construit au moment de l'essai, sous huit formes, et passé sur l'entrée standard. Résultat : « TOUS LES ESSAIS PASSENT (26 essais) ». | outils/ |
| N18 | Corrigé. Il n'y a plus qu'une entrée « nouveau » par fichier, avec `"ligne": "nouveau"` exactement. Les six points de droit sont dans la liste `points_de_droit` de l'entrée NEW-commission-paiement-en-ligne. `controle_plan.py` le vérifie et répond « AUCUNE ERREUR (134 entrées, 6 points de droit, 604 lignes de couverture) ». | plan-lot1.json, outils/controle_plan.py |
| N19 | Les deux premiers points sont corrigés : in16 dit « ses frais à Stripe », et td59 garde « changement de prix annoncé » pour le cabinet. Le troisième point est refusé (voir ci-dessous). | in16, td59 |

## Point refusé : N19, rappel facultatif dans CLAUDE.md

Ce rappel n'est pas ajouté, pour deux raisons.

- **Il serait un doublon.** La commission est déjà nommée trois fois dans le tableau de CLAUDE.md :
  - CL48, ligne « Cabinets » : « PILIQI gratuit, sans condition ni limite, hors la commission de chaque paiement en ligne » ;
  - CL67, ligne « Abonnements » : renvoi à `commission-paiement-en-ligne.md` ;
  - CL84, nouvelle ligne « Commission du paiement en ligne : 0,20 € HT par paiement réussi par un lien… ».
  Or CLAUDE.md dit : « Ce fichier-ci reste un sommaire », et ne met dans les rappels que ce qui « vaut partout ».
- **Elle ne touche pas tous les domaines.** La commission ne concerne que le paiement par un lien Stripe, l'abonnement et l'espace de l'éditeur. Les rappels actuels, eux, valent pour toute vente, tout montant ou toute requête.

Le point était marqué facultatif par la critique elle-même.

## Contrôles relancés

- `python3 -I outils/controle.py --partiel outils/essais/vide.json` donne le code 0 et « AUCUNE ERREUR ». Les 33 restes du dépôt sont listés à part, comme « Reste, autre groupe ».
- `python3 -I outils/controle.py outils/essais/vide.json` donne le code 1 et 33 erreurs, toutes des restes du dépôt encore à changer. C'est attendu : un JSON vide ne corrige rien.
- `python3 -I outils/controle.py outils/essais/essai-complet.json` donne le code 0 et « AUCUNE ERREUR ».
- `python3 -I outils/controle.py outils/essais/faux-08-vingt-euros.json` donne le code 1 et une seule erreur : « reste « Paiement par lien » à 20 € ou à vingt euros ».
- `python3 -I outils/essayer.py` donne « TOUS LES ESSAIS PASSENT (26 essais) » et le code 0.
- `python3 -I outils/controle_plan.py plan-lot1.json couverture-lot1.tsv` donne le code 0 et « AUCUNE ERREUR ».

Les codes sont lus sans pipe.

Les motifs du texte ajouté ont aussi été passés sur chaque « quoi » du plan et chaque point de droit : dates, codes de l'étude, « déplacé » et citations de l'éditeur.
- Dans DROIT-a, « 0,22/0,21 » sortait comme une date. C'est un faux positif : le motif ne prend plus un nombre précédé ou suivi d'une virgule ou d'un point.
- Dans af19 et af54, « P6 » apparaît. Ce sont des consignes au rédacteur (« plafond de 79 € gardé, P6 » et « à dire dans le compte rendu »), pas du texte à écrire dans la règle.
- Aucune citation de l'éditeur n'a été trouvée.
