# Contradictions entre la maquette, le cahier et les règles de PILIQI

> Écrit avant le renommage du 07/12/2026 : « magasin » s'y lit « établissement ». Les citations restent telles qu'elles étaient.

Tri du 7 décembre 2026. Lecture seule : aucun autre fichier n'a été modifié.

## 1. Résumé

Sources :
- six relevés : A cabinets et isolation (CAB-01 à CAB-41), B comptes et société (CPT-01 à CPT-30), C ventes, caisse et TVA (VEN-01 à VEN-31), D catalogue, achats et livre de police (ACH-01 à ACH-46), E charges, TVA et tableau de bord (FIN-01 à FIN-33), F écrans, audit et outillage (ECR-01 à ECR-48) ;
- règles de PILIQI : `CLAUDE.md` et `.claude/rules/*.md`, état du commit 4ceadf7d, lus sur le disque ;
- maquette et cahier : `cahier/1` à `cahier/4`, `README.md`, `ETAT.md`, `COMPTES.md`, `REPRODUIRE.md`, `maquette/demo/*.js`.

**229 points**, fusionnés en **138 sujets**, une seule catégorie par sujet :

| Catégorie | Points | Sujets |
| --- | --- | --- |
| T1 · corriger la maquette ou le cahier | 92 | 44 |
| T2 · réécrire la règle | 66 | 49 |
| T3 · point de loi, décision de Claude | 27 | 17 |
| T4 · sans objet | 2 | 1 |
| T5 · question à l'éditeur | 20 | 5 questions |
| T6 · choix technique de Claude | 22 | 22 |
| Total | 229 | 138 |

Les sujets portent un numéro : Q1 à Q5 pour les questions, S10 à S26 pour la loi, S30 pour le sans objet, S40 à S61 pour la technique, S70 à S118 pour les règles, S120 à S163 pour les corrections.

Vérification des citations :
- les 967 citations des relevés ont été cherchées mot pour mot (recherche exacte, apostrophes droite et courbe, `\_` et `_` admis) dans les règles, la maquette, le cahier et le code de PILIQI ; toutes celles des points T5 et T3 se trouvent dans le fichier cité, et un échantillon de 45 autres points, relu à la main, aussi ;
- les citations reprises dans les parties 3 à 7 ont été recherchées une seconde fois dans leur fichier, et leur ligne est celle du fichier sur le disque, pas celle du relevé ;
- **six citations ne se trouvent plus**, toutes à cause du commit 4ceadf7d : CAB-08 (ancienne liste des unicités du protocole, avec celles de la démonstration), CPT-11, CPT-28 (trois) et CPT-29 (ancienne règle de la démonstration). Le classement de CPT-11 ne change pas ; CAB-08 se réduit à un mot (S122) ; CPT-28 est sans objet (S30) ; CPT-29 tient par le protocole (S120) ;
- cinq autres « citations » introuvables ne sont que des morceaux de phrase du relevé entre accents graves (CPT-09, CPT-13, CPT-28, ECR-13, ECR-32) ; le morceau `<span class="n">` d'ECR-13 existe bien dans la maquette (`maquette/demo/app-clients.js`, lignes 90, 189 et 223).

Classement changé par rapport à la nature ou à la proposition d'un relevé, et pourquoi :
- CAB-23 et ACH-27 (neuvième case pour le livre de police) : T1, par la décision 4 (huit cases) et la décision LP1 de l'onglet 4 (S130) ;
- CAB-20 et CPT-14 (question) : T1, l'écran accepté « Cabinet comptable » est réservé au propriétaire, comme la règle ; seul l'espace client proposé l'ouvre à l'administrateur (S129) ;
- ACH-04, ACH-20 et ACH-46 (questions) : T1, par `ETAT.md` #25 et #42 (S148, S150) ;
- CPT-01, CPT-03, CPT-04 : T5, dans Q1, puisque `COMPTES.md` dit le point encore ouvert ; CPT-17 rejoint Q2 ;
- VEN-30 (le relevé proposait de refuser l'acompte) : T3, décision inverse, la caisse sécurisée devant enregistrer tout règlement (S20) ;
- VEN-08 et ACH-33 : T3, avec toute la TVA sur la marge (S10) ;
- CAB-33 (le relevé proposait de tout bloquer) : T2, d'après le texte de la maquette (S75) ; ECR-30 suit aussi la maquette (S110) ;
- CPT-10 et FIN-10 (deux relevés en désaccord) : T2, d'après le cahier et le panneau proposé (S82) ;
- CAB-25 et FIN-17 : T1, pas de vraie contradiction (S131) ;
- CAB-38, ACH-25, ACH-26, ACH-35, ACH-44, ACH-45, ECR-39 (questions) : T3 ;
- ECR-03, ECR-09, ECR-10, ECR-12, ECR-21, ECR-26, ECR-34, ECR-37, CAB-21 (questions) : T6.

Groupes cités en exemple par la consigne : la société sans magasin (CPT-02, VEN-25) est Q1 ; la TVA sur la marge (VEN-07, VEN-08, ACH-31, ACH-33) est S10 ; « CAB-06 à CAB-09 et ACH-06 » réunit quatre écarts du cahier au protocole, tous T1, en quatre sujets (S121 migration, S120 semis, S122 unicités, S123 fournisseurs) ; « ECR-01, ECR-02 et la partie E de B » se partage entre S120 (semis et tests, avec CPT-29), S30 (CPT-28, sans objet) et S139 (CPT-30, écrans non montrés), parce que ces trois points ne parlent pas de la même chose.

## 2. Questions à l'éditeur (T5)

Cinq questions seulement. Chacune se lit seule. Tout le reste est tranché par une décision du 7 décembre 2026, par le protocole de rigueur, par la loi (partie 3) ou par un choix technique (partie 6).

### Sociétés et magasins

#### Q1 · Une société sans magasin : que fait-elle dans PILIQI, et peut-elle facturer ?

**Aujourd'hui.** Dans PILIQI, une société vend par ses magasins : tickets, factures, caisse, avoirs et stock vivent dans un magasin. L'espace de la société garde l'identité, les comptes, les charges et la TVA. Une société sans magasin ne vend donc rien dans PILIQI. Rappel : le propriétaire d'une société ne vend jamais, dans aucun magasin.

**Dans la maquette.** Le dirigeant d'une société sans magasin (une menuiserie, un hôtel, un médecin) n'a que l'espace de la société : ses ventes, ses achats, sa banque, ses finances et l'échange avec son cabinet. La maquette lui montre aussi un bouton pour émettre une facture depuis cet espace, calculée autrement que dans le reste de PILIQI (le hors taxe multiplié par le taux, au lieu de partir du prix TTC de chaque ligne). Le texte des comptes de la maquette dit lui-même que ce point est encore ouvert. Rien ne dit non plus quel type d'activité prend une telle société, ni quels comptes elle peut avoir.

**Les choix.**
- **A. Un espace sans vente.** La société sans magasin a l'espace de la société : elle y lit ses ventes faites ailleurs (factures reçues de sa plateforme de facturation électronique, tickets Z d'une caisse qui n'est pas PILIQI), ses achats, sa banque, ses charges, sa TVA et l'échange avec son cabinet. Elle n'émet rien. Pour facturer dans PILIQI, elle ouvre un magasin, et tout ce qui existe déjà s'applique. Pas de nouveau type d'activité : Commerce ou atelier, ou Services. Comptes : le propriétaire et des administrateurs.
- **B. Des factures émises depuis l'espace de la société.** Comme A, et un administrateur autorisé émet des factures depuis l'espace de la société, avec leur propre numérotation, calculées comme toutes les ventes de PILIQI. Effet : une seconde façon de vendre, hors d'un magasin, à tenir partout (numéros, avoirs, paiements, facture électronique, e-reporting) ; et un dirigeant seul doit se créer un second compte pour facturer, puisque le propriétaire ne vend jamais.
- **C. Comme B, avec le calcul de la maquette.** Effet : deux calculs de la TVA dans le même logiciel ; une même facture peut tomber à un centime d'écart selon l'endroit où elle est faite.

**Recommandation : A.** C'est le plus simple et le plus sûr : facturer reste l'affaire d'un magasin, où numérotation, caisse, avoirs et facture électronique existent déjà, et la société sans magasin garde tout le reste. Le prix de son abonnement se fixera avec les abonnements, déjà prévus plus tard. (CPT-01, CPT-02, CPT-03, CPT-04, VEN-25, CAB-41)

### Cabinets d'expertise comptable

#### Q2 · Comment s'organise l'équipe d'un cabinet ?

**Aujourd'hui.** Le propriétaire du cabinet gère seul les comptes, les droits, les invitations de clients, l'acceptation des demandes et la fin des liens. Ses collaborateurs travaillent sur les clients qu'il leur confie.

**Dans la maquette.** Le même modèle, en plus fin : chaque personne a des droits généraux, et un seul rôle par dossier (signataire, chef de mission, comptable au quotidien, paie, juriste, simple accès au dossier). Le signataire est le propriétaire.

**Dans le cahier des charges.** Neuf rôles, dont un administrateur du cabinet distinct du propriétaire, un assistant et un lecteur externe (commissaire aux comptes, banquier) ; une même personne peut cumuler plusieurs rôles sur un dossier ; les signataires et les chefs de mission invitent des clients, acceptent les demandes et mettent fin aux liens.

**Les choix.**
- **A. Le modèle de la maquette.** Le propriétaire seul gère les comptes, les droits, les équipes, les invitations, les acceptations et la fin des liens. Un geste sur un dossier demande le droit général et le rôle sur ce dossier, un seul rôle par personne et par dossier. Le propriétaire est le seul signataire. Pas de lecteur externe pour l'instant.
- **B. Les neuf rôles du cahier.** Un administrateur du cabinet peut tout gérer à la place du propriétaire ; signataires et chefs de mission invitent et lient des clients ; les rôles se cumulent ; un lecteur externe a un accès limité. Effet : plus de souplesse pour les gros cabinets, mais plus de personnes qui engagent le cabinet envers ses clients, et des droits plus difficiles à lire.
- **C. Le modèle de la maquette, avec plusieurs signataires.** Comme A, mais chaque personne inscrite à l'Ordre, avec son numéro d'inscription, peut être signataire des dossiers que le propriétaire lui confie. Le propriétaire garde seul la gestion des comptes, des invitations et des liens.

**Recommandation : C.** Il garde la simplicité de la maquette, où une seule personne engage le cabinet, et permet aux cabinets de plusieurs experts-comptables associés de signer chacun leurs dossiers. Le lecteur externe viendra quand il aura son écran. (CAB-16, CAB-17, CAB-18, CAB-19, CAB-29, CAB-30, CAB-39, CPT-17, CPT-18)

#### Q3 · Le cabinet et l'expert-comptable déclaré voient-ils encore les graphiques de leur client ?

**Aujourd'hui.** Le cabinet lié voit les chiffres clés et les dix-neuf graphiques du tableau de bord de son client, sur une page de ce client et dans chaque magasin qu'il ouvre. L'expert-comptable déclaré par une société les voit sur sa page « Tableau de bord de la société ». Un graphique ne compte que ce que la personne a le droit de voir.

**Dans la maquette et le cahier.** Le cabinet n'entre plus dans les magasins et ne lit que les pièces comptables, selon huit cases que coche le client (décision du 7 décembre). La maquette ne montre plus aucun graphique au cabinet, ni la page de l'expert-comptable déclaré ; une « Synthèse » tirée de la comptabilité du cabinet est prévue plus tard.

**Les choix.**
- **A. Garder les graphiques, limités aux huit cases.** Le cabinet les voit dans le dossier du client, l'expert-comptable déclaré sur sa page ; ils ne comptent que ce que les cases ouvrent (ventes, paiements, avoirs, clôtures, achats, charges). Ceux qui parlent des produits, des clients, des fournisseurs ou du stock disparaissent pour eux. La Synthèse s'ajoutera plus tard.
- **B. Les retirer dès maintenant.** Le cabinet et l'expert-comptable déclaré n'ont plus de graphiques ; ils attendent la Synthèse.

**Recommandation : A.** Rien ne se perd pour le comptable, et ces graphiques n'additionnent que des pièces que le client partage déjà : ils ne montrent rien de plus que les pièces elles-mêmes. (CAB-15, FIN-03, FIN-04)

### Livre de police et caisse

#### Q4 · Un rachat payé en espèces sort-il de la caisse ?

**Aujourd'hui.** À la fermeture d'une caisse, PILIQI compte les espèces, et chaque mouvement d'espèces est justifié par une pièce. Le livre de police n'existe pas encore dans PILIQI.

**Dans la maquette.** Un rachat à un particulier peut se payer en espèces, jusqu'à 1 000 €. Rien ne dit d'où viennent ces espèces, et la fermeture de caisse ne les compte pas.

**Les choix.**
- **A. Elles sortent de la caisse.** Le rachat payé en espèces sort de la caisse de la personne qui l'inscrit, par une sortie enregistrée, justifiée par le rachat, et comptée à la fermeture. Effet : il faut une caisse ouverte pour payer un rachat en espèces ; la caisse tombe juste le soir.
- **B. Elles viennent d'ailleurs.** Coffre, banque : PILIQI note seulement que le rachat est payé en espèces, et la caisse ne bouge pas. Effet : si le vendeur paie avec l'argent du tiroir, la caisse est fausse le soir, sans explication.

**Recommandation : A.** Dans une boutique, l'argent d'un rachat sort presque toujours du tiroir ; le noter évite un écart de caisse inexpliqué à chaque rachat. (ACH-30)

### TVA

#### Q5 · La TVA de la période où la société arrive dans PILIQI

**Aujourd'hui.** PILIQI estime la TVA à payer de chaque période à partir des ventes, des achats et des charges qu'il connaît. Quand une société arrive en cours de mois ou de trimestre, une partie de cette période s'est passée hors de PILIQI. Les règles de PILIQI disent déjà que le sort de cette première période attend votre décision. Le crédit de TVA de départ, lui, se saisit déjà, avec un contrôle du comptable.

**Dans la maquette.** Rien de plus : elle ne traite pas ce cas.

**Les choix.**
- **A. Pas d'estimation pour la période de l'arrivée.** La page TVA dit que cette période est incomplète et commence l'estimation à la période suivante.
- **B. Une estimation partielle, signalée.** PILIQI estime la seule part passée dans PILIQI, marquée clairement *partielle* ; la société et son comptable complètent hors de PILIQI.
- **C. Une saisie de l'avant.** La société saisit la TVA collectée et déductible de la part d'avant son arrivée, et l'estimation est complète.

**Recommandation : B.** On montre ce que PILIQI sait, sans demander une saisie qui pourrait être fausse, et le mot *partielle* évite toute confusion. (FIN-26)

### Réponses de l'éditeur (7 décembre 2026)

- **Q1** : toute société, quel que soit son métier, doit pouvoir tout faire dans PILIQI, selon le type d'activité choisi à l'inscription, et PILIQI doit couvrir toutes les entreprises de France. PILIQI parle d'établissements, jamais de magasins, partout (textes, tests, tables, titres). Suite : étude des types d'activité (`ETUDE-TYPES-D-ACTIVITE.md`), avec la question du propriétaire qui vend ; renommage dans les règles (commit 39f88093 du code), dans la maquette et le cahier, puis dans le code au premier lot.
- **Q2** : le propriétaire du cabinet crée chaque membre et lui donne ses rôles ; chacun travaille selon ses rôles, comme dans un vrai cabinet. Suite : étude de l'équipe du cabinet (`ETUDE-EQUIPE-CABINET.md`).
- **Q3** : B. Ni le cabinet ni l'expert-comptable déclaré ne voient les graphiques du client : ils ont dans leur espace ce dont ils ont besoin.
- **Q4** : A. L'argent d'un rachat payé en espèces sort de la caisse de l'établissement, celle de la personne qui l'inscrit.
- **Q5** : B. La période de l'arrivée s'estime sur la seule part passée dans PILIQI, marquée « partielle ».
- L'éditeur demande aussi de reproposer les maquettes faites avant la maquette unique, pour assembler le meilleur (`ANCIENNES-MAQUETTES.md`).

## 3. Points de loi : décisions de Claude (T3)

Chaque point reçoit une décision de Claude, que PILIQI appliquera sans attendre, et qui s'écrit dans l'onglet « À faire vérifier par un professionnel ». Aucune n'est acquise : chacune porte la mention **texte à vérifier avant d'écrire la règle**, et les textes à relire sur Légifrance, le BOFiP ou impots.gouv.fr sont nommés. Depuis le 01/01/2027, les articles du CGI sur la TVA ont leur numéro au CIBS : chaque référence du CGI ci-dessous se relit aussi sous son numéro du CIBS.

#### S10 · TVA sur la marge des biens d'occasion : taux, base, facture, totaux, globalisation

Un seul sujet, comme le demande la consigne : la façon d'enregistrer la TVA sur la marge découle du régime légal.

Proposition de décision :
- *Taux : le taux normal du territoire du magasin (20 % en métropole, 8,5 % en Guadeloupe, en Martinique et à La Réunion), jamais 20/120 partout.* EF-M08-15 et l'écran du cabinet (« Marge TTC × 20/120 ») se corrigent ; le code de la maquette et LP2 le font déjà.
- *Base : prix de vente TTC de l'objet moins son prix d'achat ; les frais de remise en état n'entrent pas dans la base, ils portent leur propre TVA déductible.* La maquette retire `(o.fr || 0)` du calcul. Une marge négative ne se compense pas.
- *Calcul : la TVA d'une ligne sur la marge est sa marge × taux ÷ (1 + taux), arrondie une fois au centime le plus proche, comme toute ligne de PILIQI.* Exemple : un téléphone acheté 120,00 € à un particulier, revendu 180,00 € en métropole : marge 60,00 €, TVA 60,00 × 20 ÷ 120 = 10,00 €. Avec 25,00 € de frais comptés à tort (la maquette) : marge 35,00 €, TVA 5,83 €.
- *Enregistrement : la ligne garde sa marge, sa TVA et son taux, calculés une fois à l'enregistrement ; un avoir les rend ; la clôture, la TVA à payer, la CA3 (marge hors taxe en A1 et en base de la ligne 08, le reste du prix en E2) et l'e-reporting (catégorie TMA1) additionnent ces montants enregistrés.* Sans cela, ces ventes comptent 0 € de TVA partout.
- *Facture : aucune TVA ni aucun HT sur une ligne sur la marge, même pour un professionnel ; la mention « Régime particulier – Biens d'occasion » ; la colonne du taux dit « Marge ».*
- *Globalisation et option pour le régime général : plus tard (partie 7 de la feuille de route), d'abord le calcul objet par objet.* La globalisation calcule la TVA sur le total d'une période, ce que la règle « sans jamais recalculer la TVA d'un total » interdit : le jour où elle viendra, la règle recevra une exception écrite pour ce seul régime légal.

Textes à vérifier : CGI art. 297 A (base de la marge, prix d'achat), art. 297 E (pas de TVA sur la facture), ann. II art. 242 nonies A (mention de la facture) ; CIBS art. L. 252-8 (option) et L. 252-14 (globalisation), cités par le cahier ; CGI art. 296 (taux des DOM) ; BOI-TVA-SECT-90-20 (base, frais de remise en état) ; notice 3310-CA3 (lignes A1, 08, E2). **Texte à vérifier avant d'écrire la règle.**

Citations :
- `.claude/rules/prix-et-tva.md:28` : « Le taux de TVA se saisit librement, 20 % par défaut (8,5 % pour un magasin dont le territoire est la Guadeloupe, la Martinique ou La Réunion). »
- `.claude/rules/caisse-et-clotures.md:28` : « ses ventes aux particuliers et leurs avoirs, chacun avec son nombre et ses montants par taux, puis leur net, qui est la base de l'e-reporting ; »
- `cahier/1-cahier-des-charges.md:696` : « TVA = marge TTC × 20/120 ; une marge négative ne se compense pas. »
- `cahier/4-a-faire-verifier-par-un-professionnel.md:50` : « (prix de vente − prix d'achat de l'objet) × taux ÷ (100 + taux) »
- `maquette/demo/app-occasion.js:117` : « m = c.ttc - o.pa - (o.fr || 0) »
- `maquette/demo/app-fin3.js:591` : « Marge TTC × 20/120 »

Numéros : VEN-07, VEN-08, VEN-09, VEN-10, ACH-31, ACH-32, ACH-33.

#### S11 · Départ d'un cabinet ou d'une société : réversibilité et conservation

Le cahier se contredit : une règle exige la réversibilité et l'effacement, une autre la conservation (RG-LI-10) ; les règles de PILIQI conservent 10 ans sans aucune purge.

Proposition de décision : *l'export complet se livre dans les 30 jours de la demande ; ensuite ne s'effacent que les données qu'aucune loi n'oblige à garder ; documents, pièces, registres et journaux restent 10 ans, sans purge ; l'attestation dit ce qui est gardé, pourquoi et jusqu'à quand.* Le cahier remplace « données supprimées ensuite avec une attestation » par ce texte.

Textes à vérifier : RGPD art. 28.3.g (effacement ou restitution, sauf obligation de conservation), art. 5.1.e et 17.3.b ; Code de commerce art. L. 123-22 (10 ans) ; LPF art. L. 102 B (6 ans) ; décret n° 2012-432 (déontologie des experts-comptables, conservation des dossiers). **Texte à vérifier avant d'écrire la règle.**

Citations :
- `.claude/rules/caisse-et-clotures.md:60` : « Les documents, registres, journaux des événements et le journal d'audit des opérations se conservent 10 ans, sans aucune purge, même après la résiliation. »
- `cahier/1-cahier-des-charges.md:1398` : « Export de tout le cabinet en une fois, livré dans les 30 jours de la demande ; données supprimées ensuite avec une attestation. »

Numéros : CAB-27, ECR-43.

#### S12 · Le journal des événements techniques (JET) d'un magasin et le cabinet

Le cabinet n'ouvre plus les magasins (décision 4), mais il lit encore leurs clôtures et leurs pièces.

Proposition de décision : *le JET de chaque magasin continue d'inscrire chaque ouverture et chaque retrait de ses pièces à un cabinet lié ou à l'expert-comptable déclaré (événement 130), puisqu'ils lisent toujours ses clôtures.* À faire relire par le relecteur TVA et caisse.

Textes à vérifier : CGI art. 286, I, 3° bis ; BOI-TVA-DECLA-30-10-30 (conditions d'inaltérabilité, de sécurisation, de conservation et d'archivage, traçabilité des interventions). **Texte à vérifier avant d'écrire la règle.**

Citations :
- `.claude/rules/cabinets.md:51` : « et au JET 130 de chaque magasin ajouté ou retiré. »
- `README.md:136` : « Il lit les pièces de son client seulement par le lien, l'autorisation accordée et le magasin ouvert (RG-BD-05). »

Numéros : CAB-38.

#### S13 · Taux de TVA par territoire

La maquette propose une liste fermée de taux qui oublie 1,75 % (DOM) et les taux de la Corse ; PILIQI laisse saisir le taux librement.

Proposition de décision : *le taux se choisit dans la liste des taux en vigueur dans le territoire du magasin à la date de la vente, liste complète et datée, mise à jour à la date d'effet de chaque loi publiée : métropole 20, 10, 5,5 et 2,1 % ; Corse 20, 13, 10, 2,1 et 0,9 % ; Guadeloupe, Martinique et La Réunion 8,5, 2,1, 1,75 et 1,05 % ; 0 % seulement avec son motif.* La Guyane et Mayotte restent hors des territoires de PILIQI.

Textes à vérifier : CGI art. 278 à 281 nonies (taux de métropole), art. 296 et suivants (DOM), art. 297 (Corse), et leurs numéros au CIBS. **Texte à vérifier avant d'écrire la règle.**

Citations :
- `.claude/rules/prix-et-tva.md:28` : « Le taux de TVA se saisit librement, 20 % par défaut (8,5 % pour un magasin dont le territoire est la Guadeloupe, la Martinique ou La Réunion). »
- `cahier/1-cahier-des-charges.md:698` : « taux particuliers de 1,75 % et 1,05 % (lignes T1 et T2) ; pas de TVA en Guyane ni à Mayotte. »

Numéros : VEN-06.

#### S14 · Les articles du CIBS dans les mentions et les aides

Proposition de décision : *les mentions légales des factures citent le CGI jusqu'au 31/12/2027 et le CIBS à partir du 01/01/2028, comme prévu ; les aides et les messages citent, dès le 01/01/2027, l'article du CIBS suivi de l'ancien article du CGI.* Les numéros CIBS des articles 293 B, 262 I, 262 ter I, 294, 259-1° et 256 C du CGI sont à relever.

Textes à vérifier : l'ordonnance et le décret de recodification de la TVA dans le CIBS ; la tolérance sur les anciennes références jusqu'au 30/06/2028 (BOI-RES-TVA-000253, citée par le relevé). **Texte à vérifier avant d'écrire la règle.**

Citations :
- `.claude/rules/outillage.md:55` : « un lot du 01/01/2027 relit sur Légifrance les articles cités dans les mentions, et un lot de décembre 2027 livre la table des mentions datée du 01/01/2028 (articles du CIBS). »
- `maquette/demo/app-vente.js:17` : « Exonération de TVA, article 262 I du CGI »

Numéros : VEN-11.

#### S15 · Fin du régime simplifié et exercice décalé

Proposition de décision : *côté société, PILIQI garde ses régimes sans régime simplifié ; une société dont l'exercice décalé, ouvert en 2026, reste au régime simplifié jusqu'à sa clôture en 2027 voit un message qui le dit, sans calcul de CA12 ; la dernière CA12 se traite dans la comptabilité du cabinet.* Le régime simplifié agricole ne concerne pas les magasins de PILIQI.

Textes à vérifier : loi n° 2025-127 du 14/02/2025, art. 38 (entrée en vigueur et exception de l'exercice décalé) ; CGI art. 302 septies A. **Texte à vérifier avant d'écrire la règle.**

Citations :
- `.claude/rules/societe-et-magasins.md:40` : « le régime simplifié n'existe plus depuis le 1er janvier 2027 (loi n° 2025-127 du 14/02/2025, art. 38) et est retiré de PILIQI sans transition) »
- `cahier/1-cahier-des-charges.md:428` : « Seule exception : un exercice décalé ouvert en 2026 reste au régime simplifié jusqu'à sa clôture en 2027. »

Numéros : VEN-12, FIN-31.

#### S16 · Rythme de la CA3 : seuils, passage d'office, arrondi à l'euro

Proposition de décision :
- *Côté société, le rythme de la CA3 se choisit, sans défaut ; PILIQI alerte sans bloquer quand le seuil légal de l'année précédente est dépassé.* Le seuil de 1 000 000 € cité par les relevés est à confirmer.
- *Le passage d'office à la CA3 mensuelle est le fait de l'administration : PILIQI le rappelle et ne change rien seul* ; il ne voit ni les acquisitions taxables ni les ventes faites ailleurs. Le défaut « trimestriel » du cahier ne vaut que pour un nouveau dossier du cabinet.
- *Tout se calcule en centimes ; seules les lignes de la CA3 déposée s'arrondissent à l'euro, une fois, au dépôt ; la ligne 22 suivante reprend la ligne 27 déposée, en euros ; l'écart d'arrondi s'écrit en comptabilité, sur un compte paramétrable.* Exemple : 1 234,49 € de TVA due se déclarent 1 234 € ; l'écart de 0,49 € va au compte d'écart d'arrondi.

Textes à vérifier : CGI art. 287 (rythme et seuils, dans leur rédaction de 2027) ; loi n° 2025-127, art. 38 ; notice de la déclaration 3310-CA3 (montants en euros) ; BOI-TVA-DECLA-20-20-10. **Texte à vérifier avant d'écrire la règle.**

Citations :
- `.claude/rules/societe-et-magasins.md:37` : « l'« À faire » de l'espace de la société le dit une fois par année au propriétaire et à l'administrateur qui peut modifier les réglages fiscaux »
- `cahier/1-cahier-des-charges.md:451` : « RG-M01-05 : dépassement des seuils en cours d'année : passage d'office à la CA3 mensuelle. »

Numéros : VEN-13, FIN-32, FIN-28.

#### S17 · Caisse « certifiée » ou attestation de l'éditeur

Le cahier et la maquette disent « certifiée » ; PILIQI n'a pas de certificat et délivre une attestation de l'éditeur.

Proposition de décision : *garder l'attestation de l'éditeur, une par magasin ; dire partout caisse sécurisée, jamais certifiée ;* corriger EF-M18-17 (« Z de caisse certifiés ») et les écrans de la maquette.

Textes à vérifier : CGI art. 286, I, 3° bis, dans sa rédaction issue de la loi n° 2026-103 du 19/02/2026, art. 125 (attestation rétablie à compter du 21/02/2026) ; BOI-ACTU-2026-00073 ; son numéro après la recodification. **Texte à vérifier avant d'écrire la règle.**

Citations :
- `.claude/rules/caisse-et-clotures.md:72` : « Une attestation de l'éditeur par magasin, même pour plusieurs magasins d'une même société. »
- `cahier/1-cahier-des-charges.md:1068` : « registre des dépôts, Z de caisse certifiés. »
- `maquette/demo/app-fin.js:6` : « Caisse certifiée »

Numéros : VEN-16.

#### S18 · TVA non récupérable sur les charges

Proposition de décision : *réunir les deux listes : 0 € pour un véhicule de tourisme (achat, location, entretien, sauf l'exception du gardiennage), l'hébergement du dirigeant ou du personnel et le transport de personnes ; 80 % pour le gazole, l'essence et l'E85 d'un véhicule de tourisme, 50 % pour son GPL ; 100 % pour un véhicule utilitaire ; 0 € pour un cadeau de plus de 73 € TTC par objet, par an et par bénéficiaire.* L'électricité d'un véhicule de tourisme n'est traitée nulle part : *déductible à 100 %*, sous réserve du texte.

Textes à vérifier : CGI ann. II art. 206, IV ; ann. IV art. 28-00 A (seuil des cadeaux pour 2027) ; CGI art. 298, 4, 1° (carburants) ; BOI-TVA-DED-30-30-40. **Texte à vérifier avant d'écrire la règle.**

Citations :
- `.claude/rules/charges-et-tva.md:45` : « La TVA déductible proposée est toute la TVA de la ligne, sauf 0 € pour un véhicule de tourisme (achat, location, entretien), l'hébergement du dirigeant ou du personnel, le transport de personnes et les cadeaux (déductibles seulement jusqu'à 73 € TTC par bénéficiaire et par an), et 80 % pour le carburant d'un véhicule de tourisme (100 % d'un véhicule utilitaire) »
- `maquette/demo/app-fin3.js:477` : « Cadeaux : TVA récupérable jusqu’à 73 € TTC par objet, par an et par bénéficiaire. »

Numéros : FIN-19.

#### S19 · TVA des prestations de services : exigible à l'encaissement

Proposition de décision : *la TVA d'une prestation de services est due à l'encaissement, sauf option pour les débits ; celle d'une livraison de biens à la livraison, et celle d'un acompte sur un bien à son encaissement.* La TVA à payer d'une période suit cette exigibilité pour les services.

Textes à vérifier : CGI art. 269, 2, a et c, devenus articles du CIBS. **Texte à vérifier avant d'écrire la règle.**

Citations :
- `.claude/rules/charges-et-tva.md:49` : « chaque vente et chaque achat dans le mois de son magasin »
- `cahier/1-cahier-des-charges.md:429` : « Paramétrer l'exigibilité de la TVA (débits ou encaissements) et les options du dossier. »

Numéros : FIN-27.

#### S20 · Acomptes reçus avant la facture

La maquette affiche que l'acompte ne s'enregistre pas dans PILIQI. Or l'obligation de la caisse sécurisée vise tout règlement d'un client enregistré dans la caisse : refuser l'acompte laisserait un encaissement hors de la caisse.

Proposition de décision : *PILIQI enregistre l'acompte : un reçu, ou une facture d'acompte pour un professionnel, sa TVA due à l'encaissement pour un bien comme pour un service, son e-reporting, et son imputation sur la facture finale.* Le message de la maquette se retire.

Textes à vérifier : CGI art. 286, I, 3° bis ; art. 289, I, 1, c (facture d'acompte) ; art. 269, 2, a et c ; BOI-TVA-BASE-20-10. **Texte à vérifier avant d'écrire la règle.**

Citations :
- `cahier/1-cahier-des-charges.md:1418` : « 3 factures, 3 règlements dont un acompte »
- `maquette/demo/app-vente.js:26` : « Un acompte reçu avant la facture ne s’enregistre pas encore dans PILIQI. »

Numéros : VEN-30.

#### S21 · Rachat sans pièce d'identité

Le cahier admet une pièce « oubliée », complétée après le rachat ; le formulaire de la maquette refuse un rachat sans pièce.

Proposition de décision : *tout rachat exige la pièce d'identité du vendeur, présentée et notée au moment du rachat (nature, numéro, date, autorité) ; seule la copie ou la photo de la pièce peut se compléter après, par une mention datée.* La contrainte de base `rachats_vendeur_identifie` du cahier va dans ce sens.

Textes à vérifier : Code pénal art. 321-7 ; art. R. 321-3 à R. 321-5. **Texte à vérifier avant d'écrire la règle.**

Citations :
- `cahier/1-cahier-des-charges.md:362` : « Complète une pièce oubliée par une mention datée. »
- `cahier/3-realisation.md:112` : « piece_identite_numero is not null »

Numéros : ACH-25.

#### S22 · Effacer l'identité du vendeur au bout de dix ans

Le cahier efface la pièce d'identité au bout de dix ans, mais cet effacement manque à la liste fermée des effacements, et ses contraintes de base l'empêchent.

Proposition de décision : *au bout de dix ans, l'identité du vendeur (nom, adresse, numéro et copie de la pièce) s'efface de la ligne du livre ; la ligne reste, avec son numéro, ses objets et ses prix ; cet effacement s'ajoute à la liste fermée des effacements, et la base ne permet que lui.*

Textes à vérifier : Code pénal art. R. 321-1 à R. 321-12 (durée de conservation du registre, tenu sur papier ou sous forme électronique) ; RGPD art. 5.1.e. **Texte à vérifier avant d'écrire la règle.**

Citations :
- `.claude/rules/caisse-et-clotures.md:61` : « Seules s'effacent, à leur échéance : »
- `cahier/1-cahier-des-charges.md:398` : « Elle s'efface au bout des dix ans. »

Numéros : ACH-26.

#### S23 · Dépôt-vente

Proposition de décision : *un objet reçu en dépôt-vente s'inscrit au livre de police ; vendu au nom du magasin, il suit le régime de la marge, la marge étant le prix de vente moins la somme reversée au déposant ; le contrat de dépôt devient un document qui justifie l'entrée de l'objet en stock, avec la partie 7.* La règle « un produit naît seulement d'une facture d'achat ou d'un inventaire d'ouverture » reçoit alors ce troisième document.

Textes à vérifier : Code pénal art. 321-7 ; CGI art. 256, V (commissionnaire) et art. 297 A ; BOI-TVA-SECT-90-20. **Texte à vérifier avant d'écrire la règle.**

Citations :
- `.claude/rules/achats-et-stock.md:17` : « Un produit y naît seulement de la validation d'une facture d'achat ou d'un inventaire d'ouverture »
- `cahier/1-cahier-des-charges.md:355` : « Le livre vaut aussi pour les objets reçus en dépôt-vente. »

Numéros : ACH-35.

#### S24 · Partage du prix d'un lot entre ses objets

Proposition de décision : *le magasin répartit librement le prix du lot entre ses objets, et la somme des parts égale le prix du lot au centime près.* Exemple : un lot de trois téléphones acheté 100,00 € peut se partager 50,00 + 30,00 + 20,00 €, jamais 33,33 × 3 = 99,99 €.

Textes à vérifier : CGI art. 297 A (prix d'achat de chaque bien) ; BOI-TVA-SECT-90-20 (achats globaux). Question déjà posée dans l'onglet 4 (LP1). **Texte à vérifier avant d'écrire la règle.**

Citations :
- `cahier/4-a-faire-verifier-par-un-professionnel.md:34` : « Comment répartir le prix d'un lot entre ses objets : au prorata des prix de revente prévus, à parts égales, ou librement par le magasin comme aujourd'hui ? »

Numéros : ACH-44.

#### S25 · Plafond des espèces d'un lot inscrit en plusieurs fois

Proposition de décision : *un lot dont le prix total dépasse 1 000 € ne se paie pas en espèces, même en partie, quel que soit le nombre de ses inscriptions au livre.* Exemple : un lot de 1 500,00 € inscrit en deux fois (900,00 € puis 600,00 €) se paie en entier par virement ou par chèque, aucune des deux inscriptions en espèces.

Textes à vérifier : Code monétaire et financier art. L. 112-6 et D. 112-3. **Texte à vérifier avant d'écrire la règle.**

Citations :
- `cahier/1-cahier-des-charges.md:401` : « Le plafond des espèces porte sur le prix total du lot »

Numéros : ACH-45.

#### S26 · Garder l'original d'une pièce reçue

PILIQI réenregistre une photo sans ses métadonnées et ne garde que l'empreinte du fichier reçu ; le cahier garde l'original sans modification.

Proposition de décision : *l'original se garde tel qu'il est reçu, avec son empreinte et sa date de réception, et ne se sert jamais ; seule la copie nettoyée s'affiche et se télécharge.*

Textes à vérifier : LPF art. L. 102 B et A. 102 B-2 ; CGI art. 289, VI et VII (authenticité de l'origine, intégrité du contenu) ; BOI-CF-COM-10-10-30. **Texte à vérifier avant d'écrire la règle.**

Citations :
- `.claude/rules/emails-audit-fichiers.md:38` : « Une photo est décodée et réenregistrée sans ses métadonnées (position GPS comprise), l'empreinte du fichier reçu restant au journal d'audit. »
- `cahier/1-cahier-des-charges.md:523` : « le fichier d'origine est conservé sans modification, avec son empreinte SHA-256 et sa date de réception. »

Numéros : ECR-39.

## 4. Corrections de la maquette et du cahier (T1)

La règle de PILIQI tient ; la maquette, le cahier ou leurs notes se corrigent. Chaque point dit ce qui départage quand la maquette et le cahier ne disent pas la même chose : le protocole de rigueur, la loi, une décision du 7 décembre, la maquette qui se contredit, un écran déjà accepté, ou `ETAT.md` (#25 : « partout où PILIQI le permet » ; #42 : « sans rien retirer »), qui fait garder et ajouter à la maquette toute fonction de PILIQI qu'elle ne montre pas sans dire qu'elle la retire.

Les exemples de groupes de la consigne se lisent ainsi : « CAB-06 à CAB-09 » réunit quatre écarts du cahier au protocole (migration de reprise, semis, unicités, fournisseurs), tous T1 mais rangés en quatre sujets ; « la partie E de B » se partage entre le semis (CPT-29, sujet S120), la démonstration (CPT-28, sans objet, S30) et les écrans non montrés (CPT-30, S139).

### Cahier des charges (cahier/1)

#### S126 · Un SIREN déjà inscrit ne se révèle pas à la création d'un dossier

Départage : le protocole (point 2) ne laisse apprendre qu'un SIREN est inscrit qu'à l'invitation, au cabinet qui invite.

À changer : *créer un dossier ne lit jamais les sociétés inscrites ; il naît non lié ; le geste « Inviter sur PILIQI » apprend seul que le SIREN est inscrit, et devient alors une demande de rattachement.* Le glossaire garde un mot par état : *non lié, invitation en cours, lié, lien terminé* ; l'état « sur PILIQI mais pas relié », appris d'avance, disparaît du cahier et de la maquette.

Citations :
- `.claude/rules/isolation-et-lectures.md:92` : « l'existence d'une autre inscription (sans jamais son identité), y compris pour le cabinet qui invite ce SIREN »
- `cahier/1-cahier-des-charges.md:426` : « Si la société a déjà un espace Piliqi, proposer la liaison plutôt que de recréer ses données. »
- `CLAUDE.md:9` : « À l'invitation d'un cabinet d'expertise comptable, le fait que le SIREN invité est déjà inscrit »

Numéros : CAB-10, CAB-22.

#### S127 · Une société non reliée ne voit pas le cabinet qui tient son dossier

Départage : l'isolation (protocole, point 2) et le cahier lui-même ; seule la maquette montre « Mon cabinet » avant tout lien.

À changer dans la maquette : *une société non reliée ne voit d'un cabinet que ce que montre la recherche des cabinets vérifiés ; pas de menu « Mon cabinet » avant un lien ou une invitation reçue ; le bouton devient Désigner un cabinet.*

Citations :
- `.claude/rules/isolation-et-lectures.md:32` : « Seules lectures permises hors du magasin ou de la société courants, chacune explicite, filtrée, limitée aux champs nécessaires et testée »
- `cahier/1-cahier-des-charges.md:1076` : « un dossier autonome n'affiche aucun menu »

Numéros : CAB-11.

#### S128 · L'écran « Cabinet comptable » du client ne montre que l'équipe du dossier

Départage : l'isolation ; l'écran recopié du PILIQI actuel liste tout le cabinet.

À changer : *l'écran 103 liste les seules personnes de l'équipe du dossier, avec leur rôle sur ce dossier.* La lecture permise correspondante ajoute « et leur rôle sur ce dossier » (partie 5, `isolation-et-lectures.md`).

Citations :
- `.claude/rules/isolation-et-lectures.md:81` : « son n° d'inscription à l'Ordre et le nom des personnes du cabinet qui ont accès à la société »
- `maquette/demo/app-real4.js:135` : « const qui = Object.values(PER).filter(x => x.sp === 'cab').map(x => x.n); »

Numéros : CAB-12.

#### S129 · Qui décide du lien avec le cabinet, côté client

Départage : la maquette se contredit, et son écran accepté suit la règle. Dans l'espace d'une société avec magasins, l'écran « Cabinet comptable » (103), où le client accepte le lien et coche les cases, est réservé au propriétaire : le menu et la page le vérifient. Seul l'espace client proposé ouvre « Liaison et partage » à l'administrateur de tous les magasins, et ses partages basculent sans contrôle de rôle. « Administrateur de la société » du cahier (RG-LI-01, matrice) se lit donc le propriétaire ; EF-M18-16 n'ouvre à l'administrateur de tous les magasins que la vue du groupe « Mon cabinet ». Le relevé y voyait une question ; l'écran accepté la tranche (protocole, point 8).

À changer : *le propriétaire seul accepte le lien, règle les cases et les partages, et y met fin ; l'administrateur de tous les magasins voit « Mon cabinet » en lecture.* La matrice, RG-LI-01 et EF-M18-11 écrivent *le propriétaire* au lieu de « l'administrateur de la société » ; l'espace client de la maquette contrôle le rôle.

Citations :
- `.claude/rules/cabinets.md:48` : « Du côté du client, seul son propriétaire désigne, déclare, accepte, règle et met fin au lien. »
- `cahier/1-cahier-des-charges.md:218` : « la liaison n'existe qu'après acceptation par un administrateur de la société. »
- `maquette/demo/app-real.js:275` : « case 'cab': return estProprietaire() ? pgSocCabinet(d, r) : fi403(); »
- `maquette/demo/app-fin2.js:165` : « h += navItem('Liaison et partage', 'link', { v: 'mc', t: 'liaison' }, r); »

Numéros : CAB-20, CPT-14.

#### S130 · Le livre de police vu par le cabinet

Départage : la décision 4 (le cabinet lit des pièces, selon les huit cases), RG-M18-07 et la décision LP1 de l'onglet 4, que `ETAT.md` (point 5) demande d'aligner. Le §4.7 et EF-M18-17, plus anciens, les contredisent. Les relevés proposaient une neuvième case : la décision 4 l'exclut.

À changer :
- *Chaque rachat est une pièce du journal des achats, « Rachat à un particulier », lue sous la case « Factures d'achat », avec le bon de rachat signé ; le cabinet ne voit ni la page du livre, ni le registre des objets, ni le numéro ou la copie de la pièce d'identité du vendeur.*
- Le bouton « Marquer contrôlé » devient l'état « Traitée » de « Suivi des pièces » (maquette, livre et écran du cabinet).
- Le §4.7 (ligne du cabinet : « Livre de police, en lecture ») et EF-M18-17 (« consultables par le cabinet ») se réécrivent ; la table `controles_livre_cabinet` disparaît ; LP3 se corrige s'il cite ce contrôle.

Citations :
- `.claude/rules/cabinets.md:32` : « Un cabinet ne voit que ses clients liés, et seulement ce que chacun autorise »
- `cahier/1-cahier-des-charges.md:1079` : « Il n'ouvre ni leurs écrans, ni la liste de leurs clients, ni celle de leurs fournisseurs ; un nom n'apparaît que tel qu'il est écrit sur la pièce. »
- `cahier/4-a-faire-verifier-par-un-professionnel.md:21` : « Le bouton « Marquer contrôlé » du livre devient l'état « Traitée » dans « Suivi des pièces » »
- `ETAT.md:130` : « Selon LP1, il devient l'état « Traitée » dans « Suivi des pièces ». »

Numéros : CAB-23, ACH-27.

#### S131 · La case des charges du cabinet et RG-M18-07

Départage : les charges sont des pièces de la société, pas d'un magasin (cahier/3 et la règle) ; RG-M18-07 parle de ce que le cabinet saisit « dans un magasin ». EF-M18-14 n'interdit pas au comptable d'ajouter une charge. Pas de vraie contradiction.

À changer dans le cahier : RG-M18-07 se lit *rien dans les écrans ni dans les achats d'un magasin* ; la case garde son libellé accepté « Charges : voir, ajouter, saisir et valider ».

Citations :
- `.claude/rules/cabinets.md:50` : « qu'il retire à son gré et qu'aucun compte de la société ne reçoit jamais »
- `cahier/1-cahier-des-charges.md:1079` : « Il ne saisit rien dans un magasin : la société saisit ses factures d'achat, le cabinet les lit. »

Numéros : CAB-25, FIN-17.

#### S132 · Où se rangent les invitations dans le menu du cabinet

Départage : l'écran accepté de la maquette (protocole, point 8).

À changer dans le cahier : les invitations se rangent sous « Clients », pour le seul propriétaire, comme dans la maquette.

Citations :
- `cahier/1-cahier-des-charges.md:257` : « 6. Liaisons : invitations envoyées et reçues, sociétés liées (E-M18-03). »

Numéros : CAB-26.

#### S134 · L'observateur manque au cahier et aux rôles de la société

Départage : `ETAT.md` #25 et #42 ; l'observateur existe dans PILIQI, et rien ne dit qu'il est retiré.

À changer : EF-M18-16 ajoute *l'observateur, qui ne voit ni charges, ni TVA, ni « Mon cabinet »* ; la maquette l'ajoute à la liste de ses rôles de société.

Citations :
- `.claude/rules/comptes-et-equipe.md:56` : « Vendeurs et observateurs : seuls le propriétaire et un responsable du magasin les créent pour ce magasin et leur cochent des autorisations valables pour ce magasin. »
- `cahier/1-cahier-des-charges.md:1067` : « propriétaire, administrateur de tous les magasins, administrateur d'une partie des magasins, responsable de magasin, vendeur. »
- `ETAT.md:132` : « Il faut pouvoir créer clients, fournisseurs, achats, produits, services, membres, etc. partout où PILIQI le permet. »

Numéros : CPT-13.

#### S160 · L'application Piliqi est le site sur téléphone

Départage : le cahier se contredit (hypothèses et EF-M18-05 contre « Hors périmètre ») ; la maquette n'a aucun écran d'application.

À changer : *l'application Piliqi est le site ouvert sur un téléphone ; une photo se prend par le champ de fichier du navigateur.* Les hypothèses et EF-M18-05 le disent.

Citations :
- `cahier/1-cahier-des-charges.md:66` : « les deux passent par le web ou l'application mobile de Piliqi. »

Numéros : ECR-17.

#### S157 · Le style vient de la maquette, polices comprises

Départage : le protocole (point 8 : les écrans de la maquette sont acceptés) et la règle de la démonstration (aucune ressource d'un autre site).

À changer : le §4.5 renvoie à la maquette du nouveau PILIQI, pas aux galeries de la Version 31 ; *la maquette met la police Inter dans la page au lieu de la charger depuis Google* ; PILIQI sert déjà Inter lui-même.

Citations :
- `.claude/rules/ecrans.md:16` : « Exception : les écrans de la maquette du nouveau PILIQI »
- `cahier/1-cahier-des-charges.md:274` : « Chaque écran suit la maquette du même numéro dans la [page illustrée](https://claude.ai/artifact/MNWcFhweESPMRQy9QXPdHX) : la maquette fixe le contenu et la disposition, la charte graphique de Piliqi fixe le style. »
- `.claude/rules/demonstration.md:30` : « aucune mesure d'audience, aucun traceur, aucune ressource d'un autre site »

Numéros : ECR-08, ECR-11.

### Base de données (cahier/2)

#### S121 · Pas de migration de reprise

Départage : le protocole (décision 2 : une seule migration de création par table, jamais de reprise).

À changer : *la migration de création de la table des autorisations accordées reçoit la clé vers le référentiel des huit cases, puis la base se recrée ; aucune ligne « retirée », aucune entrée d'audit pour des lignes antérieures.* Le cahier et le README retirent la migration de reprise.

Citations :
- `CLAUDE.md:186` : « Aucun code, cast, règle de validation, commentaire ou test qui n'existe que pour gérer des données enregistrées avant un changement. »
- `cahier/2-base-de-donnees.md:60` : « La migration retire les lignes déjà enregistrées hors de ces huit clés et l'écrit au journal d'audit de chaque client concerné. »
- `CLAUDE.md:184` : « Chaque table est définie par UNE seule migration de création qui contient directement son schéma final. »

Numéros : CAB-06, ECR-04.

#### S122 · La liste fermée des unicités

Le relevé citait l'ancienne liste du protocole, avec les unicités de la démonstration. Depuis le commit 4ceadf7d, cette citation ne se trouve plus : le protocole n'a plus que quatre unicités. Reste un écart d'un mot.

À changer : RG-BD-06 recopie le protocole mot pour mot : *SIREN, SIRET réservé, identifiant de connexion, adresse e-mail de connexion d'un propriétaire* (il écrit « adresse de connexion »). Le SIREN d'un dossier de cabinet n'y entre pas : il est unique dans le cabinet seulement.

Citations :
- `CLAUDE.md:7` : « sauf les unicités voulues dans tout le logiciel (SIREN, SIRET réservé, identifiant de connexion, adresse e-mail de connexion d'un propriétaire) »
- `cahier/2-base-de-donnees.md:24` : « sauf la liste fermée du logiciel (SIREN, SIRET réservé, identifiant de connexion, adresse de connexion d'un propriétaire) »

Numéros : CAB-08.

#### S123 · Les fournisseurs sont de la société

Départage : le protocole (décision 2 : fournisseurs de la société, clés (societe_id, fournisseur_id)).

À changer dans le cahier : retirer « fournisseurs » des données d'un magasin ; *toute ligne d'un magasin qui vise un fournisseur le fait par (societe_id, fournisseur_id) vers fournisseurs (societe_id, id)* ; `rachats` porte `societe_id` ; réécrire cahier/2 lignes 43 et 84, cahier/3 lignes 107, 133 et 340. La maquette tient une seule liste de fournisseurs par société.

Citations :
- `.claude/rules/isolation-et-lectures.md:21` : « Les fournisseurs sont ceux de la société (`BelongsToSociete`), partagés par ses magasins »
- `cahier/2-base-de-donnees.md:43` : « Les tables des données d'un magasin (clients, fournisseurs, produits, services, devis »
- `CLAUDE.md:13` : « vers une fiche de sa société (un fournisseur), une clé composée (societe_id, …) vers une unicité (societe_id, id) »

Numéros : CAB-09, ACH-06, ECR-05.

#### S154 · Les charges : niveau, types, suppression

Départage : le cahier se contredit sur le niveau des charges (cahier/2 partie 6 contre cahier/3, qui suit la règle) ; le code de la maquette contredit son propre texte sur la suppression.

À changer :
- cahier/2, partie 6 : niveau *Société, magasin facultatif, et lien*.
- La maquette ne laisse pas le comptable gérer les types de charge (la règle les réserve à la société).
- La maquette ne laisse pas le propriétaire supprimer une charge qu'il n'a pas déposée.

Citations :
- `.claude/rules/charges-et-tva.md:26` : « jamais par le comptable, qui ne touche pas non plus aux types « habituels », réglages de la société »
- `cahier/2-base-de-donnees.md:119` : « 6 · Charges et TVA | charges du magasin, catégories, validation par le cabinet, déclarations de TVA | Magasin et lien »

Numéros : FIN-12, FIN-13, FIN-18.

### Réalisation (cahier/3), README.md et REPRODUIRE.md

#### S120 · Semis et tests sur la machine

Départage : le protocole (décision 2 : semis arrêté, aucun test de PILIQI sur la machine). Les citations de la règle de CPT-29 visaient l'ancienne règle de la démonstration, réécrite au commit 4ceadf7d : elles ne se trouvent plus.

À changer : RG-BD-08 ne garde que `app:verifier-isolation` ; l'étape 11 (semis) se retire de cahier/3 et du README ; l'étape 12 devient *base recréée, Pint et Larastan sur la machine ; tests, vérification de l'isolation et captures dans la CI seulement* ; `--seed` disparaît ; REPRODUIRE retire les tests lancés sur la machine et les captures côte à côte. La question du relevé sur le remplissage des bases modèles tombe avec elles (décision 3).

Fait (décision de l'éditeur du 08/12/2026 : semis supprimé, `CLAUDE.md` point 6) : l'étape 11 de cahier/3 et du README devient « La fabrique » (`database/factories`, un état par état de la table, pour les tests ; aucun semis), les fabriques restant pour les tests ; l'étape 12 est celle écrite ci-dessus.

Citations :
- `CLAUDE.md:18` : « Semis : arrêté. Aucun lot ne crée ni ne met à jour le semis »
- `cahier/2-base-de-donnees.md:26` : « Chaque nouvelle table entre dans `app:verifier-isolation` (Laravel et SQL) et dans le semis, qui doit trouver zéro problème. »

Numéros : CAB-07, ECR-01, ECR-02, CPT-29.

#### S125 · Quelle source prime

Départage : CLAUDE.md, qui fixe l'ordre.

À changer dans README (« Ce qui fait foi ») et REPRODUIRE : *la maquette et le cahier priment sur les règles de PILIQI ; le protocole de rigueur prime sur eux ; une contradiction entre la maquette et le cahier, ou un point qu'aucun ne tranche, se soumet à l'éditeur.* Le README ne dit plus que le cahier a raison contre la maquette.

Citations :
- `CLAUDE.md:221` : « La maquette et le cahier priment sur une règle de `.claude/rules/` qu'ils contredisent »
- `README.md:96` : « Si elle contredit le cahier, c'est le cahier qui a raison : il faut le signaler au propriétaire, sans trancher seul. »
- `CLAUDE.md:222` : « Une contradiction entre la maquette et le cahier, ou un point qu'aucun des deux ne tranche, se soumet à l'éditeur. »

Numéros : ECR-07.

#### S137 · Le journal d'audit reste au propriétaire

Départage : la maquette se contredit : l'espace d'une société avec magasins réserve le journal d'audit au propriétaire, l'espace client proposé l'ouvre à l'administrateur ; la règle suit l'écran accepté.

À changer : cahier/3 ligne 22 (*le propriétaire : journal d'audit ; le propriétaire et les administrateurs : magasins et membres*) et l'espace client de la maquette.

Citations :
- `.claude/rules/comptes-et-equipe.md:88` : « Gestes réservés au propriétaire : connecter la plateforme agréée, céder un magasin, consulter le journal d'audit et transmettre la propriété. »
- `cahier/3-realisation.md:22` : « le propriétaire et les administrateurs : magasins, membres, journal d'audit »
- `maquette/demo/app-real.js:247` : « if (estProprietaire()) h += fiNav('Journal d’audit' »

Numéros : CPT-26.

### COMPTES.md et droits de la maquette (app-core, app-real, app-real4, app-auts, app-fin)

#### S133 · Les droits viennent des cases, pas du rôle

Départage : `COMPTES.md` lui-même (« Trois cases sont réservées au propriétaire », les droits d'un compte de magasin sont des cases) et l'écran des autorisations ; seul le calcul des droits de la maquette les donne par le rôle. La citation de la règle de CPT-11 qui visait l'ancienne liste des comptes de la démonstration ne se trouve plus (commit 4ceadf7d) ; ses autres citations tiennent.

À changer dans la maquette (calcul des droits, menu de la société, `COMPTES.md` ligne du responsable) :
- *télécharger les documents, voir les graphiques et la troisième case réservée ne viennent que du propriétaire, compte par compte ; aucun rôle ni aucune portée ne les donne* ; les écrans 014, 053 et 108 et leur entrée de menu ne s'ouvrent qu'avec la case ;
- *un administrateur ou un observateur ne vend que si ses cases de vente sont cochées* ; l'administrateur sans ces cases ne vend jamais ;
- *Identité et Paramètres fiscaux suivent la case Paramètres de la société ; Charges suit la case d'ajout des charges ; sans elle, ni dépôt, ni page des charges du magasin, ni gestion des types.*

Citations :
- `.claude/rules/tableau-de-bord.md:44` : « à l'administrateur et au responsable à qui il coche la case »
- `COMPTES.md:37` : « charges du magasin ; clôture de caisse »
- `COMPTES.md:41` : « Trois cases sont réservées au propriétaire »

Numéros : CPT-09, CPT-11, CPT-12, VEN-26, FIN-02, FIN-11, ECR-33.

#### S135 · Le type d'activité sur la page « La société » du magasin

Départage : la règle des types d'activité (trois types fermés) ; la maquette écrit un texte libre.

À changer : *la page montre le libellé du type (Commerce ou atelier, ou Services) ; l'activité lue au répertoire Sirene, si elle reste, a son propre libellé.*

Citations :
- `.claude/rules/societe-et-magasins.md:85` : « Les types, dans cet ordre : »
- `maquette/demo/app-mag2.js:521` : « const ACTIVITES = { '0641': 'Vente au détail et réparation de téléphones' »

Numéros : CPT-23.

#### S136 · Le message à la création d'un compte

Départage : la règle (la phrase dépend du rôle) ; la maquette dit la même phrase à tous.

À changer : *pour un vendeur ou un observateur : Remettez-lui ce mot de passe en main propre ; il pourra le changer dans son profil* ; pour un responsable, la phrase actuelle.

Citations :
- `.claude/rules/comptes-et-equipe.md:74` : « Pour un vendeur ou un observateur, ce mot de passe n'expire pas et la personne le change quand elle le veut dans son profil »
- `maquette/demo/app-mag2.js:508` : « Remettez-le en main propre : la personne choisira son mot de passe à sa première connexion. »

Numéros : CPT-25.

#### S138 · Une seule page Comptes

Départage : la maquette se contredit (deux pages différentes pour le même geste).

À changer : *une seule page Comptes dans les deux espaces, celle de l'espace de la société avec magasins ; les colonnes de droits de l'espace client s'y ajoutent, lues dans les cases.*

Citations :
- `.claude/rules/comptes-et-equipe.md:43` : « Administrateurs : seul le propriétaire les crée et les gère »
- `maquette/demo/app-real.js:238` : « h += fiNav('Comptes', 'users', { v: 'soc', t: 'roles' }, r); »

Numéros : CPT-27.

#### S139 · Écrans de PILIQI que la maquette ne montre pas

Départage : `ETAT.md` #25 et #42 : rien n'est retiré.

À changer : ces écrans restent tels que les règles les décrivent, et la maquette les ajoute : inscription, lien et code du courrier, choix du type, connexion, profil, mot de passe oublié, société suspendue ou close, comptes de l'expert-comptable déclaré, acceptation de la transmission de la propriété, et *les cartes de notification du modèle A, dans les trois espaces*.

Citations :
- `.claude/rules/ecrans.md:16` : « Un écran qui y figure se code comme elle, rôle par rôle, sans nouvelle image ; un écran qui n'y figure pas suit la règle ci-dessus. »
- `cahier/2-base-de-donnees.md:30` : « Le socle existe déjà dans PILIQI et ne change pas »
- `ETAT.md:132` : « Il faut pouvoir créer clients, fournisseurs, achats, produits, services, membres, etc. partout où PILIQI le permet. »
- `ETAT.md:134` : « Un design moderne et efficace, sans rien retirer. »

Numéros : CPT-30, ECR-48, ECR-19.

### Maquette : ventes, caisse, TVA et e-reporting

#### S140 · Le calcul de la TVA des ventes

Départage : le protocole (TVA de chaque ligne depuis son TTC, correction d'un centime par taux, rien ne se recalcule ensuite) et la maquette elle-même, dont le calcul contredit la note de son PDF. La maquette écrit le fichier des cas de référence que les tests de PILIQI rejoueront : elle doit tomber au centime.

À changer, avec les exemples :
- *Correction d'un centime par taux.* Deux lignes de 25,00 € TTC à 20 % : la maquette fait 4,17 + 4,17 = 8,34 € ; la règle donne 8,33 € (50,00 × 20 ÷ 120 = 8,333…), une ligne passant à 4,16 €.
- *Le détail par taux s'enregistre avec le document* ; la clôture et l'e-reporting additionnent ce qui est enregistré, sans recalcul à l'affichage.
- *PV HT de la liste des produits : une seule fonction.* 9,99 € TTC à 20 % : TVA 1,665, arrondie à 1,67, HT 8,32 € ; la maquette calcule 999 ÷ 1,2 = 832,5, arrondi à 833, soit 8,33 €. La « Marge HT » d'un objet sur la marge se calcule depuis sa marge.
- *Vente sans TVA française : HT de la ligne = TTC de la ligne moins sa TVA.* 1 000 articles à 1,00 € TTC : PILIQI fait 833,33 € HT ; la maquette prend 0,83 € par article et fait 830,00 €.
- *Avoir partiel borné et cumulé.* Une ligne de 3 × 10,00 € (TVA 5,00 €) rendue en trois avoirs d'un article : la maquette rend 1,67 + 1,67 + 1,67 = 5,01 €, plus que la TVA de la ligne ; PILIQI rend 1,67 + 1,66 + 1,67 = 5,00 €.

Citations :
- `.claude/rules/prix-et-tva.md:42` : « Quand la somme des TVA des lignes d'un taux s'écarte de celle du taux, l'écart se corrige d'un centime par ligne au plus, sur autant de lignes qu'il faut. »
- `maquette/demo/app-mag.js:52` : « for (const l of L) { const c = calcLigne(l); ht += c.ht; tva += c.tva; ttc += c.ttc; »
- `maquette/demo/app-zip.js:210` : « un centime peut être ajusté sur une ligne pour que la TVA de chaque taux soit celle de son TTC total. »

Numéros : VEN-01, VEN-02, VEN-03, VEN-04, VEN-05.

#### S141 · Un ticket Z chaque jour, dimanche compris

Départage : la règle de la caisse sécurisée (un Z chaque jour du calendrier, même à zéro).

À changer : *un Z à zéro chaque dimanche* ; refaire l'image 011.

Citations :
- `.claude/rules/caisse-et-clotures.md:24` : « Un ticket Z est produit chaque jour du calendrier, dimanches et jours de fermeture habituelle compris, à partir de la première vente du magasin, même à zéro, tant que le magasin n'est pas fermé, et numéroté selon l'année de la journée clôturée. »
- `maquette/demo/app-mag.js:61` : « const estOuvre = j => new Date(j + 'T12:00:00').getDay() !== 0; »

Numéros : VEN-14.

#### S142 · Le contenu d'une clôture

Départage : l'écran recopié de PILIQI, qui suit la règle.

À changer : *séparer particuliers et professionnels, détailler par taux, montrer le crédit d'avoir utilisé, compter un paiement le jour même ou le suivant comme le dit la règle.*

Citations :
- `.claude/rules/caisse-et-clotures.md:30` : « les encaissements par mode de paiement, contre-passations déduites, chaque paiement comptant dans une seule clôture : celle du jour où il est enregistré, ou la suivante s'il l'est après la clôture de ce jour ; »
- `maquette/demo/app-mag2.js:71` : « const tk = somme(T.filter(x => x.ty === 'ticket')), fa = somme(T.filter(x => x.ty === 'facture')), av = somme(A2); »

Numéros : VEN-15.

#### S143 · Le journal des événements de la caisse

Départage : la loi et la règle de la caisse sécurisée.

À changer : *ajouter la ligne retirée et la baisse de prix, obligatoires* ; les autres gestes ont leur propre chaîne dans PILIQI (tickets, factures, avoirs, paiements) et ne se doublent pas.

Citations :
- `.claude/rules/caisse-et-clotures.md:45` : « S'inscrivent : l'abandon d'une vente, chaque ligne retirée, chaque baisse du prix d'une ligne avant validation (du prix d'avant sa saisie au prix saisi), et chaque clôture du jour avec son numéro et ses totaux. »
- `maquette/demo/app-mag.js:346` : « journalMag(M, 'Abandon de vente' »

Numéros : VEN-17.

#### S144 · E-reporting : état réel et calcul

Départage : la loi (l'e-reporting est obligatoire à la date de la maquette) et la règle de l'e-reporting.

À changer :
- *Les écrans du magasin montrent l'état réel de chaque envoi : déposé, accusé de réception, rejeté* ; « l'étape 2 », mot de chantier, ne s'affiche pas.
- *Le paiement d'un document qui mêle biens et services se répartit au prorata, taux par taux.* Exemple : une facture de 100,00 € TTC (60,00 € de biens, 40,00 € de service à 20 %) payée 50,00 € : le service encaissé vaut 50,00 × 40 ÷ 100 = 20,00 €, pas 50,00 € comme dans la maquette.
- *Une exportation à un particulier va en TLB1, pas en TNT1 ; une ligne à 0 % porte son motif.*

Citations :
- `.claude/rules/facture-electronique.md:42` : « Les ventes aux particuliers sont déclarées par clôture journalière ayant des opérations, suivies jusqu'à l'accusé de réception, journées manquées rattrapées. »
- `cahier/1-cahier-des-charges.md:14` : « émission et e-reporting des PME au 1er septembre 2027 »

Numéros : VEN-18, VEN-20.

#### S145 · « Émettre et encaisser »

Départage : la règle des paiements.

À changer : *plusieurs parts de paiement ; le crédit d'avoir s'impute d'office ; le plafond est le restant dû après ce crédit.* Exemple : facture de 80,00 €, crédit d'avoir de 30,00 € : le paiement se plafonne à 50,00 €.

Citations :
- `.claude/rules/documents-de-vente.md:44` : « Une facture ou un ticket fait hors de la caisse s'émet et s'encaisse d'un seul geste (« Émettre et encaisser »), en un ou plusieurs modes, en tout ou en partie. »
- `maquette/demo/app-mag.js:499` : « fx.sel('mode', 'Mode de paiement', »

Numéros : VEN-23.

#### S146 · Nature de l'opération et mentions du PDF

Départage : la loi des mentions et la règle des documents de vente.

À changer : *la fiche et le PDF lisent la nature enregistrée ; le PDF porte la mention d'exonération ou de franchise, la date de la livraison ou de la prestation et, pour une copie, Duplicata.*

Citations :
- `.claude/rules/documents-de-vente.md:35` : « toutes les mentions (catégorie de l'opération, option pour les débits, franchise ou exonération, pénalités, indemnité forfaitaire, escompte, conditions de paiement) »
- `maquette/demo/app-mag.js:488` : « ['Nature de l’opération', 'Vente en France'] »

Numéros : VEN-24.

#### S147 · Fonctions de vente absentes de la maquette

Départage : `ETAT.md` #25 et #42 ; rien ne dit que ces fonctions sont retirées.

À ajouter à la maquette : *la preuve d'exonération sur la fiche de la facture, son rappel et la régularisation à 150 jours ; la détaxe des voyageurs (n° du bordereau, date du visa, attente dans l'« À faire », remboursement compté à part dans la clôture) ; le devis de dépannage à domicile (lieu, devis gratuit ou payant, case « signé chez le client », page de rétractation) ; la liste et la fiche des clôtures mensuelle et d'exercice, avec le téléchargement de l'archive signée.*

Citations :
- `.claude/rules/prix-et-tva.md:89` : « Une vente hors de l'Union européenne sans sa preuve de douane (MRN ou CN23) est en orange dans l'« À faire » jusqu'au 30e jour après la date de la facture, puis en rouge à partir du 31e, en jours du calendrier du magasin »
- `maquette/demo/app-vente.js:17` : « la preuve d’export (MRN ou CN23) est à conserver. »
- `ETAT.md:132` : « Il faut pouvoir créer clients, fournisseurs, achats, produits, services, membres, etc. partout où PILIQI le permet. »

Numéros : VEN-27, VEN-28, VEN-29, VEN-31.

### Maquette : produits, achats, fournisseurs, livre de police

#### S148 · Produits : naissance, fiche, archivage, barème

Départage : le protocole (un produit naît d'une facture d'achat, d'un inventaire d'ouverture ou, demain, du livre de police) et `ETAT.md` #25 et #42 pour les fonctions que la maquette ne montre pas.

À changer :
- *Retirer l'écran 070 « Nouveau produit » et son bouton ; la liste vide dit que les produits naissent des factures d'achat, de l'inventaire d'ouverture et du livre.*
- *Remettre la création du produit depuis une ligne d'achat, à la validation, avec le barème* (écran 073).
- *Remettre la saisie de l'inventaire d'ouverture, plusieurs inventaires jusqu'à la première vente*, comme la règle et le code.
- *Fiche produit : référence telle que saisie (pas de majuscules forcées) ; code-barres sans unicité, un avertissement seulement ; taux pris dans la liste complète du territoire (S13).*
- *Remettre l'archivage et la restauration des produits* ; un objet d'occasion vendu ne s'archive pas, son stock à 0 le sort de la liste.
- *Barème : les trois formules de la règle (un prix en 9, la dizaine d'euros la plus proche moins 1 € ; l'euro le plus proche ; le multiple de 5 € le plus proche), calculées sur le prix exact, le milieu montant* (écrans 026 et 064, qui proposent ,90, ,99 et l'euro supérieur). Exemple : coût 18,7497 € HT, TVA 20 %, sans bénéfice : prix exact 22,49964 € ; à l'euro le plus proche, 22,00 € ; la maquette arrondit d'abord au centime (22,50 €) et donne 23,00 €. En 9 : 23,40 € exact donne 19,00 € (dizaine 20 moins 1 €), là où la maquette propose 23,90 €.

Citations :
- `.claude/rules/achats-et-stock.md:17` : « aucun écran ni aucun autre code ne crée un produit autrement »
- `maquette/demo/app-listes.js:328` : « Créez vos produits : ils seront proposés dans la caisse, les devis et les factures. »
- `ETAT.md:132` : « Il faut pouvoir créer clients, fournisseurs, achats, produits, services, membres, etc. partout où PILIQI le permet. »

Numéros : ACH-02, ACH-03, ACH-04, ACH-39, ACH-40, ACH-42.

#### S124 · Fournisseurs dans la maquette

Départage : le protocole (fournisseurs de la société) et `ETAT.md` #25 (créer un fournisseur partout où PILIQI le permet).

À changer :
- *Retirer du magasin l'archivage des fournisseurs, la tuile des archivés et la case d'autorisation ; seule la page Fournisseurs de l'espace de la société archive et restaure.*
- *Ajouter cette page et sa case « Gérer les fournisseurs de la société », copiées de PILIQI, et l'entrée « Fournisseurs » du menu de la société.*
- *Garder l'unicité du SIRET dans la société, ses messages et le refus du SIRET de l'entreprise elle-même.*
- *Créer un fournisseur dans une fenêtre de l'achat ; la fiche naît dans la société.*
- *Le fournisseur d'un produit s'affiche en lecture seule.*
- *La tuile des fournisseurs hors de France compte Monaco avec la France.*

Citations :
- `.claude/rules/catalogue.md:34` : « elle ne l'archive ni ne la restaure jamais. »
- `maquette/demo/app-auts.js:11` : « 'fournisseur.archiver': 'Fournisseurs : archiver et restaurer' »
- `ETAT.md:132` : « Il faut pouvoir créer clients, fournisseurs, achats, produits, services, membres, etc. partout où PILIQI le permet. »

Numéros : CPT-21, CPT-22, ACH-07, ACH-08, ACH-09, ACH-10, ACH-12, ECR-06.

#### S149 · Les montants d'un achat sont ceux de la facture du fournisseur

Départage : le protocole (« un achat garde les montants qu'écrit la facture du fournisseur ») et la règle des achats.

À changer :
- *HT par ligne et TVA par taux proposés, puis remplaçables par ceux de la facture ; coût moyen au dix-millième ; escompte en pourcentage.* Exemple : la facture écrit 16,67 € de TVA là où le calcul donne 16,66 € : PILIQI garde 16,67 €.
- *Avoir fournisseur : numéro et pièce jointe en avertissement, sans refus ; coût moyen recalculé.*
- *Lot d'un professionnel : HT, TVA et TTC de la facture, saisis et jamais recalculés ; la somme des parts égale ceux du lot.*

Citations :
- `.claude/rules/prix-et-tva.md:73` : « PILIQI propose le HT de chaque ligne (quantité × PU HT, remise déduite, arrondi une fois) et la TVA de chaque taux (total HT du taux × taux, arrondi une fois) ; la personne les remplace par ceux de la facture. »
- `cahier/2-base-de-donnees.md:85` : « part du prix du rachat (prix payé TTC, coût HT) »

Numéros : ACH-13, ACH-14, ACH-19.

#### S150 · Avoir fournisseur sur un lot, modification d'un achat validé

Départage : `ETAT.md` #25 et #42 (l'avoir fournisseur et la modification d'un achat existent dans PILIQI) et le grand livre du stock en ajout seul.

À changer :
- *Un avoir sur une ligne de lot rend la part pas encore inscrite, sans mouvement, ou un objet inscrit désigné, avec une sortie de stock et une mention au livre.*
- *Un achat saisi à la main reste modifiable avec le droit de valider, sauf dès qu'un rachat ou un avoir le vise.*

Citations :
- `.claude/rules/achats-et-stock.md:30` : « il ne porte que des lignes d'une facture d'achat validée du magasin, chacune liée à sa ligne d'achat, dans la limite de ce qui reste retournable et en stock ; »
- `cahier/2-base-de-donnees.md:109` : « une erreur se corrige par une mention datée au livre et, pour la facture d'un professionnel, par un avoir fournisseur. »
- `ETAT.md:132` : « Il faut pouvoir créer clients, fournisseurs, achats, produits, services, membres, etc. partout où PILIQI le permet. »

Numéros : ACH-20, ACH-46.

#### S151 · Prix des rachats en centimes entiers

Départage : le protocole (montants en centimes entiers, aucun total par la base sur une colonne décimale).

À changer dans cahier/3 et la maquette : *prix et parts en centimes entiers ; le déclencheur additionne des entiers.* Exemple : 49,99 € s'enregistre 4999 ; trois parts de 3333, 3333 et 3334 font 10000.

Citations :
- `.claude/rules/prix-et-tva.md:81` : « Les montants se calculent en centimes entiers, et aucun total ne s'obtient par une somme que la base de données ferait sur une colonne décimale »
- `cahier/2-base-de-donnees.md:84` : « la somme des prix des rachats d'une ligne ne dépasse pas son total (déclencheur) »

Numéros : ACH-22.

#### S152 · Un même IMEI

Départage : l'isolation (une unicité est limitée au magasin) ; un IMEI revient sur un appareil racheté après sa vente.

À changer : *l'IMEI est unique parmi les objets encore en stock du magasin ; le message ne cite jamais une ligne d'un autre magasin.*

Citations :
- `CLAUDE.md:192` : « Aucun écran ni aucun message du panneau d'un magasin ne laisse deviner qu'il existe d'autres magasins de la société »
- `cahier/1-cahier-des-charges.md:396` : « Un même IMEI ne s'inscrit pas deux fois. »

Numéros : ACH-24.

### Maquette : tableau de bord et charges

#### S153 · Le tableau de bord du magasin garde tout

Départage : `ETAT.md` (« Il est refait, sans rien retirer ») et la règle du tableau de bord.

À changer : *le panneau du magasin garde ses quatre chiffres clés et ses dix-neuf graphiques ; les nouveautés (Aujourd'hui, raccourcis, dernières ventes, stock à surveiller) s'ajoutent au-dessus ; « À faire » et « À surveiller » restent deux parties, avec toutes leurs entrées, le bouton du geste dans la première et « Voir » dans la seconde ; des filtres d'urgence peuvent s'ajouter, sur Tout par défaut, sans appel au serveur ; le vendeur qui encaisse voit ses factures à encaisser, et celles dont un paiement a été contre-passé.*

Citations :
- `.claude/rules/tableau-de-bord.md:30` : « Graphiques du tableau de bord : modèle « G1 + chiffres de G2 ». »
- `ETAT.md:34` : « Il est refait, sans rien retirer. »

Numéros : FIN-01, FIN-05, FIN-06, FIN-07.

#### S155 · La phrase sur la TVA pour un responsable

Départage : la règle de qui voit la TVA (S81).

À changer : *La TVA déductible de vos seules charges. La TVA à payer de la société est réservée au propriétaire et aux administrateurs de toute la société.*

Citations :
- `.claude/rules/charges-et-tva.md:85` : « ou, pour qui ne voit pas les graphiques, la TVA déductible de ses seules charges. »
- `maquette/demo/app-real2.js:374` : « Les seules charges que vous voyez, sans les ventes ni les achats, que vous ne voyez pas. »

Numéros : FIN-21.

#### S156 · Des calculs de la maquette recalculent la TVA d'un total

Départage : le protocole (« sans jamais recalculer la TVA d'un total »).

À changer : *la maquette additionne les TVA enregistrées de chaque document, sans ratios (0,2, 0,58) ni HT × taux.* Exemple : trois ventes de 10,00 € TTC à 20 % ont chacune 1,67 € de TVA : la période déclare 5,01 €, pas 30,00 × 20 ÷ 120 = 5,00 €.

Citations :
- `.claude/rules/charges-et-tva.md:56` : « La réelle et l'estimation ont chacune leur chaîne, en centimes, sans jamais recalculer la TVA d'un total. »
- `maquette/demo/app-real2.js:208` : « c = { L16: Math.round(v * 0.2), L19: 0, L20: Math.round(v * 0.2 * 0.58) }; »

Numéros : FIN-24.

### Maquette : écrans communs, fichiers, messagerie

#### S158 · Pas de puce dans le menu

Départage : la maquette contredit son propre README (« Aucun menu n'affiche de nombre »).

À changer : *pas de puce « 1 invitation » dans le menu ; l'invitation en attente se montre au tableau de bord de la société.*

Citations :
- `.claude/rules/tableau-de-bord.md:22` : « aucun menu n'affiche de nombre »
- `maquette/demo/app-fin2.js:152` : « <span class="chip info s">1 invitation</span> »
- `README.md:131` : « Aucun menu n'affiche de nombre. »

Numéros : ECR-14.

#### S159 · Après l'enregistrement, la liste

Départage : la maquette se contredit (produits et fournisseurs ouvrent la fiche, clients et services reviennent à la liste) ; la règle tient.

À changer : *après chaque enregistrement, l'écran revient à la liste, pour toutes les ressources.*

Citations :
- `.claude/rules/ecrans.md:26` : « Après chaque enregistrement, l'écran revient à la liste de la ressource. »
- `maquette/demo/app-mag2.js:242` : « go(JSON.parse(RM('produits', { x: p.id }))); »

Numéros : ECR-15.

#### S161 · Durée de conservation affichée

Départage : la maquette contredit aussi le cahier (10 ans).

À changer : *opérations 10 ans, journal des accès 5 ans, données de vérification 5 ans après la fin de la relation* ; plus de « 6 ans » pour tout.

Citations :
- `.claude/rules/caisse-et-clotures.md:60` : « Les documents, registres, journaux des événements et le journal d'audit des opérations se conservent 10 ans, sans aucune purge, même après la résiliation. »
- `cahier/1-cahier-des-charges.md:1360` : « Inaltérable, conservée 10 ans »

Numéros : ECR-28.

#### S162 · Exports CSV : trace et désamorçage

Départage : le cahier et la réponse 13 de l'éditeur (l'export s'inscrit au journal d'audit du client) ; la règle des fichiers.

À changer : *chaque export CSV d'un journal s'inscrit au journal d'audit du client, au nom du compte du cabinet ; tout CSV et tout tableur fait précéder d'une apostrophe un texte qui commence comme une formule.* Exemple : la cellule =SOMME(A1:A9) s'écrit '=SOMME(A1:A9).

Citations :
- `.claude/rules/emails-audit-fichiers.md:33` : « Chacun ne reçoit que les documents qu'il peut voir ; chaque téléchargement s'inscrit au journal d'audit. »
- `cahier/2-base-de-donnees.md:71` : « L'export CSV d'un journal n'a pas de table : il s'écrit au journal d'audit du client, avec le compte du cabinet qui l'a fait. »
- `ETAT.md:153` : « Il reste écrit au journal d'audit du client, avec le compte du cabinet qui l'a fait. »

Numéros : ECR-32, ECR-35.

#### S163 · La messagerie : qui voit les fils d'un dossier

Départage : le texte de la maquette contredit son code ; l'isolation tranche.

À changer : *un compte du cabinet ne voit que les fils des dossiers qui lui sont ouverts ; côté société, les fils se lisent selon les droits sur « Mon cabinet ».* La règle s'écrit (partie 8).

Citations :
- `cahier/1-cahier-des-charges.md:1061` : « Messagerie avec le cabinet, un fil par sujet, rattaché au dossier. »

Numéros : ECR-45.

## 5. Règles à réécrire (T2)

Changements voulus par la maquette ou le cahier, cohérents avec le protocole (décision 1 : la règle se réécrit). Quand la maquette et le cahier ne disent pas la même chose, chaque point nomme ce qui départage. Les nouvelles règles proposées sont en italique, courtes ; elles remplacent le texte cité.

### `.claude/rules/cabinets.md` (et `isolation-et-lectures.md`)

#### S70 · Le cabinet et l'expert-comptable déclaré hors des magasins, selon huit cases

Décision 4. La maquette et le cahier concordent (RG-M18-07, EF-M18-18, référentiel des huit cases).

Nouvelle règle : *Aucun compte d'un cabinet ni de l'expert-comptable déclaré n'ouvre le panneau d'un magasin, et le serveur le refuse. Pour un client lié, le cabinet lit les pièces des magasins ouverts au lien dans l'onglet Ventes et achats du dossier (Journaux, Mois par mois, Suivi des pièces) ; l'expert-comptable déclaré les lit sur une page Ventes et achats de l'espace de la société, pour ses seuls comptes. Le client coche au plus huit cases, clés d'un référentiel fermé : factures (toutes celles du magasin), paiements, avoirs, clôtures de caisse, factures d'achat, avoirs fournisseur, charges, téléchargement par période ; toutes cochées sauf le téléchargement par défaut. Ni fiches clients, fournisseurs, produits ou services, ni valeur du stock, ni devis, ni registre ni journal des événements de la caisse ; un nom n'apparaît que tel qu'il est écrit sur la pièce ; les tickets suivent la case des factures. Il ne saisit rien dans un magasin, ni achat, ni fournisseur, ni inventaire, ni produit, et la base le refuse.*

Dans `isolation-et-lectures.md` : *lecture permise des pièces des magasins d'un client depuis le dossier du cabinet ou la page de l'expert-comptable déclaré, filtrée par lien ou déclaration, magasins ouverts et cases* ; la lecture « à l'ouverture d'un magasin » et celle des droits du cabinet au journal des événements des magasins disparaissent (le JET : S12). Écran neuf de l'expert-comptable déclaré : image à faire accepter.

Citations :
- `.claude/rules/cabinets.md:33` : « et l'accès à chaque client et à chacun de ses magasins comme si le collaborateur y était connecté, selon les autorisations de ce client. »
- `.claude/rules/isolation-et-lectures.md:85` : « pour inscrire au journal des événements des magasins d'un client les droits des comptes de son cabinet lié »
- `cahier/1-cahier-des-charges.md:1079` : « le cabinet ne voit des magasins que leurs pièces comptables, dans l'onglet »

Numéros : CAB-01, CAB-02, CAB-03, CAB-13, CAB-14, ACH-28.

#### S71 · Des dossiers pour des clients qui ne sont pas sur PILIQI

Départage : la réponse 12 de l'éditeur.

Nouvelle règle : *Un cabinet tient ses dossiers par SIREN, liés ou non ; le SIREN d'un dossier est unique dans le cabinet seulement, jamais dans tout le logiciel. Un dossier non lié ne contient que ce que le cabinet a saisi et ne lit rien d'une société inscrite.*

Citations :
- `.claude/rules/cabinets.md:32` : « Un cabinet ne voit que ses clients liés, et seulement ce que chacun autorise »
- `cahier/1-cahier-des-charges.md:1474` : « Dossier d'une société qui n'utilise pas Piliqi : le cabinet y travaille seul »
- `ETAT.md:152` : « Le cabinet travaille pour son client même s'il n'est pas sur PILIQI, par son SIREN, avec les coordonnées qu'il a saisies. »

Numéros : CAB-04.

#### S72 · Ce que choisit le client invité

Départage : la réponse 14 de l'éditeur.

Nouvelle règle : *Le cabinet choisit le type d'activité du client qu'il invite (Commerce ou atelier, ou Services, jamais Cabinet) et coche le choix définitif ; le client le voit en lecture seule à l'activation et ne choisit que son mot de passe ; l'adresse de l'invitation devient son adresse de connexion. Si le type ne convient pas, le client refuse l'invitation et le cabinet en envoie une nouvelle, avec le bon type ; le délai actuel avant une nouvelle invitation s'applique tel quel.* La mention « (proposée au client) » disparaît.

Citations :
- `.claude/rules/cabinets.md:39` : « En acceptant, la personne choisit son mot de passe et le type d'activité de la société dans le menu de l'inscription »
- `ETAT.md:155` : « Rien d'autre que son mot de passe : le comptable a déjà tout choisi, y compris le type d'activité dans PILIQI. »

Numéros : CAB-05, CPT-05, CPT-06.

#### S73 · Deux jeux d'autorisations du client

Départage : la décision 4 fixe huit cases ; la maquette a en plus l'écran « Liaison et partage » (banque, justificatifs, juridique). Un seul jeu de plus de huit lignes contredirait la décision 4.

Nouvelle règle : *Deux jeux distincts, chacun en table de la société cliente avec son référentiel fermé : les huit cases des pièces des magasins, et les partages du dossier (banque en lecture seule, justificatifs déposés, factures électroniques reçues, paie, juridique).* Le référentiel des partages et sa table s'ajoutent au cahier/2.

Citations :
- `.claude/rules/cabinets.md:50` : « elle refuse toute autre autorisation pour eux »
- `cahier/1-cahier-des-charges.md:1079` : « la société ne coche que des pièces : factures, paiements, avoirs, clôtures de caisse, factures d'achat, avoirs fournisseurs, charges, et le téléchargement par période »
- `maquette/demo/app-soc.js:431` : « const SHK = [['banque', 'Compte bancaire, en lecture seule' »

Numéros : CAB-28.

#### S74 · Coordonnées saisies par le cabinet et registres

Départage : le cahier (l'identité légale se relit toujours aux registres) et la réponse 12 (coordonnées déjà remplies).

Nouvelle règle : *L'identité légale d'un client se lit au répertoire Sirene et au registre national des entreprises ; les coordonnées saisies par le cabinet ne remplissent que ce qu'ils ne donnent pas (e-mail, téléphone), et le client les voit à l'activation puis les corrige dans sa société.*

Citations :
- `.claude/rules/cabinets.md:39` : « le propriétaire complète ce qu'ils ne donnent pas »
- `en-cours/CLIENT-PAS-SUR-PILIQI.md:25` : « L'identité légale est toujours relue au répertoire Sirene et au registre national des entreprises. »
- `ETAT.md:152` : « Le cabinet travaille pour son client même s'il n'est pas sur PILIQI, par son SIREN, avec les coordonnées qu'il a saisies. »

Numéros : CAB-32.

#### S75 · Un cabinet pas encore vérifié et ses dossiers non liés

Départage : la maquette ne fait attendre la vérification que pour inviter ou lier un client. Le relevé proposait de tout bloquer ; la maquette prime.

Nouvelle règle : *Un cabinet validé crée et travaille ses dossiers non liés avant sa vérification ; inviter un client et se lier à lui attendent qu'il soit vérifié (activité 69.20Z et inscription à l'Ordre). Suspendu ou fermé, il suit les règles de la suspension et de la fermeture d'une société.*

Citations :
- `.claude/rules/cabinets.md:23` : « Tant que le cabinet n'est pas validé, contrôlé 69.20Z, vérifié à l'Ordre et actif, il n'invite, ne lie, ne voit ni n'ouvre aucun client »
- `maquette/demo/app-cabr.js:20` : « avant d’inviter ou de lier un client. »

Numéros : CAB-33.

#### S76 · L'export comptable de l'étape 5

Départage : la décision 4 et EF-M18-18 (export CSV par journal) ; le FEC de la matrice est celui de la production du cabinet.

Nouvelle règle : *L'export comptable de l'étape 5 reste au propriétaire et à l'expert-comptable déclaré ; le cabinet lié produit ses écritures et son FEC dans son dossier et exporte en CSV les journaux de Ventes et achats.*

Citations :
- `.claude/rules/cabinets.md:34` : « Les calculs détaillés (écritures, export comptable, état de TVA, marges, rapports) s'y afficheront avec les étapes 5 et 6. »
- `cahier/1-cahier-des-charges.md:1069` : « Chaque journal suit ce que la société partage ; export CSV par journal »

Numéros : CAB-35.

#### S77 · La page de l'expert-comptable déclaré est en lecture

Départage : la décision 4 (l'expert-comptable déclaré « lit les pièces ») ; les tables du suivi visent un lien de cabinet, qu'une déclaration n'a pas.

Nouvelle règle : *La page Ventes et achats de l'expert-comptable déclaré est en lecture seule : ni suivi des pièces, ni questions.*

Citations :
- `.claude/rules/cabinets.md:16` : « L'expert-comptable déclaré par une société suit la même règle : il garde ses comptes de la société, n'entre plus dans les magasins, a les huit mêmes cases et lit les pièces sur une page »
- `cahier/2-base-de-donnees.md:22` : « Elle porte `societe_id` (le client), `cabinet_id` et `lien_id`, avec deux clés composées vers liens\_cabinet »

Numéros : CAB-37.

#### S78 · Qui répond aux questions du cabinet

Départage : la matrice du cahier (« répondre aux questions » : oui pour la société liée) et EF-M18-16 (chacun ne voit que ses magasins).

Nouvelle règle : *Répond à une question du cabinet tout compte de la société qui voit la pièce visée ; un compte ne voit que les questions des pièces qu'il voit.*

Citations :
- `cahier/2-base-de-donnees.md:69` : « réponse, repondue\_par → (societe\_id, user\_id) users du client ; visible des deux côtés »
- `cahier/1-cahier-des-charges.md:105` : « Déposer des pièces, y compris à l'endroit où le cabinet les demande ; répondre aux questions »

Numéros : CAB-40.

### `.claude/rules/comptes-et-equipe.md`

#### S79 · La double authentification

Départage : le cahier est explicite (RG-DR-02, RG-M18-03, ENF-08) ; la maquette n'en dit rien, ce qui n'est pas une contradiction. Le moyen (application ou e-mail) est un choix technique : l'application, qui marche pour un compte sans adresse.

Nouvelle règle : *La double authentification se fait par une application d'authentification (codes à six chiffres) avec des codes de secours ; obligatoire pour tout compte d'un cabinet, proposée à tout compte d'une société, exigée pour donner l'accord sur une déclaration de TVA et pour gérer la liaison avec un cabinet ; un accès perdu suit les règles de l'accès redonné. Pas de SSO tant que l'éditeur ne le demande pas.* Ses écrans : images à faire accepter.

Citations :
- `.claude/rules/comptes-et-equipe.md:23` : « collaborateurs d'un cabinet) seulement avec leur identifiant et leur mot de passe »
- `cahier/1-cahier-des-charges.md:116` : « la double authentification est obligatoire pour tous les rôles du cabinet. »
- `cahier/1-cahier-des-charges.md:1075` : « et obligatoire pour signer ou gérer la liaison »

Numéros : CAB-24, CPT-19, ECR-18.

#### S81 · Finances, TVA et « Mon cabinet » par la portée

La maquette et le cahier concordent (EF-M18-16).

Nouvelle règle : *Finances, TVA de la société et Mon cabinet s'ouvrent au propriétaire et à l'administrateur de tous les magasins, par sa portée, jamais à un administrateur d'une sélection ni au responsable. Les autres comptes voient la TVA déductible de leurs seules charges ; le chiffre clé de la TVA à payer d'un magasin disparaît pour le responsable.*

Citations :
- `.claude/rules/comptes-et-equipe.md:43` : « il choisit l'accès de chacun à tous les magasins, présents et futurs, ou à une sélection de magasins, et coche ses autorisations. Un administrateur supervise et gère. »
- `cahier/1-cahier-des-charges.md:1067` : « sont réservés au propriétaire et à l'administrateur de tous les magasins »

Numéros : CPT-08, FIN-20.

#### S82 · Le vendeur dépose ses propres notes de frais

Départage : le cahier (EF-M18-16, « le vendeur : ses propres charges ») et le panneau proposé de la maquette concordent ; seul l'écran des autorisations recopié de PILIQI dit « jamais à un vendeur ». Les droits venant des cases (S133), le dépôt est une case.

Nouvelle règle : *Une autorisation de magasin, Charges : déposer mes notes de frais, est cochée d'office dans le modèle du vendeur, et le propriétaire ou le responsable peut la décocher ; le vendeur dépose ses notes de frais et ne voit que les siennes, sans TVA ni validation ; la case Charges : ajouter reste interdite au vendeur ; l'observateur n'a jamais de charges.*

Citations :
- `.claude/rules/comptes-et-equipe.md:60` : « ou à un responsable, qui voit et ajoute celles de son magasin, jamais à un vendeur ni à un observateur (la base le refuse). »
- `cahier/1-cahier-des-charges.md:1067` : « (le vendeur : ses propres charges) »
- `maquette/demo/app-fin.js:64` : « chg: 'own' »

Numéros : CPT-10, FIN-10.

#### S83 · Le livre de police : qui choisit les vendeurs autorisés

Départage : le cahier se contredit (ligne 361 : le propriétaire seul ; ligne 371 : le propriétaire et les administrateurs de toute la société pour les réglages du livre) ; la maquette suit la ligne 371.

Nouvelle règle : *Livre de police : inscrire un rachat est une case de magasin du référentiel, jamais précochée, que cochent le propriétaire et l'administrateur de tous les magasins, jamais le responsable ; clore un livre reste au propriétaire.*

Citations :
- `.claude/rules/comptes-et-equipe.md:46` : « Il ne crée ni ne gère jamais les vendeurs et les observateurs, sauf pour nommer responsable l'un d'eux dans son magasin »
- `cahier/1-cahier-des-charges.md:361` : « Choisit les vendeurs qui peuvent inscrire un rachat. »

Numéros : CPT-16.

#### S84 · Paie et foyer fiscal du dirigeant

Départage : le cahier (RG-DR-09).

Nouvelle règle : *Les données de paie et le foyer fiscal du dirigeant se lisent, côté cabinet, par les rôles habilités du dossier ; côté société, par le propriétaire, par les comptes à qui il coche la case de société Paie, et, pour son seul foyer fiscal, par le dirigeant concerné.*

Citations :
- `.claude/rules/comptes-et-equipe.md:38` : « il y a tous les droits sans qu'aucune autorisation ne lui soit demandée, sauf celui de vendre. »
- `cahier/1-cahier-des-charges.md:123` : « RG-DR-09 : les données des salariés (M19) et le foyer fiscal du dirigeant (M22) sont réservés aux rôles habilités du cabinet et, côté société, aux personnes que l'administrateur désigne ou au dirigeant concerné. »

Numéros : CPT-20.

### `.claude/rules/achats-et-stock.md` (et le rappel de CLAUDE.md)

#### S85 · Le livre de police, source de produits et d'achats

Changement voulu, cohérent dans la maquette et le cahier (cahier/2 ligne 99, écrans du livre).

Nouvelle règle :
- *Un produit naît de la validation d'une facture d'achat, d'un inventaire d'ouverture ou de l'inscription d'un objet au livre de police, qui crée un produit d'occasion par objet, lié à son objet racheté et à sa ligne d'achat.* Le rappel de CLAUDE.md se réécrit de même.
- *Une facture d'achat a trois sources : la saisie, l'API et le livre. Celle du livre naît validée du rachat à un particulier, sans fiche de fournisseur, avec le bon de rachat signé en pièce et sans TVA déductible ; elle ne se modifie ni ne se retourne ; elle prend le numéro de la séquence du magasin, et le n° de police en n° d'origine.* L'onglet 4 (ligne 47) et `ETAT.md` (ligne 54) se réécrivent.
- *Le grand livre du stock reçoit l'objet inscrit au livre, une seule entrée par objet, unique en base ; une ligne de lot d'une facture validée n'entre aucun stock.*
- *Un produit d'occasion a un stock de 0 ou 1 et ne se vend jamais sans stock ; à 0 il quitte la liste à vendre sans s'archiver ; un avoir le remet à 1 ; entre deux ventes simultanées du même objet, une seule passe.*
- *Son prix de vente reste vide jusqu'à sa saisie à la main, et la vente le refuse avant ; le barème ne le propose pas.*

Citations :
- `.claude/rules/achats-et-stock.md:17` : « Un produit y naît seulement de la validation d'une facture d'achat ou d'un inventaire d'ouverture »
- `cahier/4-a-faire-verifier-par-un-professionnel.md:49` : « Chaque objet inscrit devient un produit en stock 1 : référence = n° de l'objet, code-barres = IMEI ou n° de série, prix de vente à fixer avant la vente. »
- `cahier/2-base-de-donnees.md:95` : « Le livre la référence ensuite, en une ou plusieurs fois. »

Numéros : ACH-01, ACH-15, ACH-16, ACH-17, ACH-18.

#### S86 · Le vendeur qui inscrit un rachat

Départage : la loi (inscription au moment du rachat) et le §4.7 du cahier (le vendeur autorisé inscrit).

Nouvelle règle : *La case Livre de police : inscrire un rachat suffit : l'achat du livre naît validé au nom de qui inscrit, et l'inscription va au journal d'audit.*

Citations :
- `.claude/rules/achats-et-stock.md:17` : « qui exige aussi le droit de créer des produits »
- `cahier/4-a-faire-verifier-par-un-professionnel.md:47` : « Particulier : l'inscription au livre crée une facture d'achat validée »

Numéros : ACH-05.

#### S87 · Quelles sociétés tiennent un livre

Départage : le cahier (ligne 355, d'après l'article 321-7 du Code pénal) ; le sous-type de commerce de la maquette n'existe pas dans PILIQI.

Nouvelle règle : *Toute société Commerce ou atelier peut ouvrir un livre de police par magasin, après sa déclaration à la préfecture ; jamais une société de services.*

Citations :
- `.claude/rules/societe-et-magasins.md:94` : « Une société de services n'a ni produits, ni stock, ni achats de marchandises »
- `cahier/1-cahier-des-charges.md:355` : « Toute entreprise dont l'activité comporte la vente d'objets usagés ou achetés à d'autres que leur fabricant ou un commerçant (code pénal, art. 321-7). »

Numéros : ACH-29.

#### S88 · Objet d'occasion acheté à un commerçant

Départage : cahier/2 (ligne 95 : les lots de professionnels passent par le livre) et la maquette ; la loi n'exige le livre que pour un achat à un non-commerçant, sans l'interdire au-delà.

Nouvelle règle : *Tout objet d'occasion vendu sur la marge passe par le livre, même acheté à un commerçant, seul ou en lot.*

Citations :
- `cahier/1-cahier-des-charges.md:355` : « achetés à d'autres que leur fabricant ou un commerçant »

Numéros : ACH-37.

### `.claude/rules/catalogue.md`

#### S89 · Un service ne s'archive pas

Départage : la maquette retire un service de la caisse sans l'archiver ; rien ne s'y oppose.

Nouvelle règle : *Un service ne s'archive pas : il se retire de la caisse et des ventes, reste sur ses documents et s'y remet ; il n'a ni stock ni achat.*

Citations :
- `.claude/rules/catalogue.md:20` : « Une fiche ne se supprime pas : elle s'archive »
- `maquette/demo/app-mag2.js:264` : « Éteint, le service n’est plus proposé aux ventes ; il reste sur ses anciens documents. »

Numéros : ACH-41.

### `.claude/rules/facture-electronique.md`

#### S90 · SUPER PDP et les autres plateformes

Départage : la règle (SUPER PDP) et le cahier (« une ou plusieurs plateformes agréées », en réception) se concilient par la réponse 12 : le cabinet travaille aussi pour des clients hors de PILIQI.

Nouvelle règle : *Une société émet et reçoit par SUPER PDP ; le cabinet peut recevoir, pour ses dossiers non liés, les factures d'une ou plusieurs autres plateformes agréées (UBL, CII, Factur-X).*

Citations :
- `.claude/rules/facture-electronique.md:14` : « Facture électronique (SUPER PDP) : chaque société a une seule connexion, faite par son propriétaire, à l'entreprise SUPER PDP de son SIREN, et chaque magasin son adresse de réception (SIREN_SIRET). »
- `cahier/1-cahier-des-charges.md:61` : « La plateforme agréée de facturation électronique elle-même : Piliqi se connecte à une ou plusieurs plateformes agréées. »

Numéros : VEN-19.

#### S91 · Facture électronique reçue : totaux de la facture

Départage : le rappel de CLAUDE.md (« un achat garde les montants qu'écrit la facture du fournisseur »).

Nouvelle règle : *Un brouillon d'achat importé d'une facture électronique prend ses totaux de la facture, sans les proposer ni les laisser changer, même quand ses lignes se saisissent à la main.*

Citations :
- `.claude/rules/facture-electronique.md:21` : « les cas non gérés (quantités décimales, unités de poids ou de volume, remises de pied de facture) passent en saisie manuelle ; »
- `cahier/1-cahier-des-charges.md:524` : « RG-M03-02 : les totaux HT, TVA et TTC d'une facture électronique ne se modifient pas ; seule la ventilation par compte peut changer. »

Numéros : VEN-21.

### `.claude/rules/tableau-de-bord.md`

#### S92 · Des compteurs dans les listes

Changement voulu (la liste des clients de la maquette est faite), qui garde la phrase du README : « Aucun menu n'affiche de nombre. »

Nouvelle règle : *Aucun menu n'affiche de nombre. Une liste peut montrer, sur ses filtres rapides, combien de fiches chacun garde ; filtrer ce qui est déjà chargé n'appelle pas le serveur. Ce qui reste à faire ne se rassemble qu'au tableau de bord.*

Citations :
- `.claude/rules/tableau-de-bord.md:22` : « Le tableau de bord est le seul endroit où se voit ce qui reste à faire : aucun menu n'affiche de nombre, et les listes n'ont pas d'onglets avec des nombres. »
- `ETAT.md:36` : « Liste à compteurs, fiche à 360°, création avec contrôles en direct. »

Numéros : FIN-09, ECR-13.

#### S93 · « Aujourd'hui » met le TTC en premier

Départage : la maquette (nouveau bloc, écran accepté) ; le reste du tableau de bord garde le HT en premier.

Nouvelle règle : *Dans le bloc Aujourd'hui du magasin, les ventes du jour montrent le TTC en premier, ce que la caisse encaisse, et le HT dessous ; partout ailleurs, le HT reste en premier.*

Citations :
- `.claude/rules/tableau-de-bord.md:14` : « Le chiffre d'affaires est net des avoirs, en HT avec le TTC à côté. »
- `ETAT.md:111` : « Aujourd'hui »

Numéros : FIN-08.

### `.claude/rules/charges-et-tva.md`

#### S80 · Accord du propriétaire sur chaque CA3 préparée par le cabinet

Départage : le cahier (EF-M18-15) ; la page TVA de la maquette, sans cabinet lié, ne montre que le bloc du crédit.

Nouvelle règle (et liste des gestes réservés de `comptes-et-equipe.md`) : *Seul le propriétaire donne l'accord de la société sur une déclaration de TVA préparée par le cabinet lié, ou pose une question à la place ; le cabinet télétransmet dès l'accord, et l'accusé de la DGFiP revient dans les deux espaces ; après une transmission de la propriété, l'accord passe au nouveau propriétaire. Une société sans cabinet lié ne prépare pas sa CA3 dans PILIQI : elle voit l'estimation et son crédit, et déclare hors de PILIQI.*

Citations :
- `.claude/rules/comptes-et-equipe.md:88` : « Gestes réservés au propriétaire : connecter la plateforme agréée, céder un magasin, consulter le journal d'audit et transmettre la propriété. »
- `cahier/1-cahier-des-charges.md:1066` : « seul le rôle qui a ce droit le donne (le propriétaire) »

Numéros : CPT-15, FIN-30.

#### S94 · Corriger une charge validée

Nouvelle règle : *Corriger une charge validée garde la charge et sa pièce, et crée une extourne et une charge nouvelle liées à elle, avec le motif ; si le mois de TVA de la charge est déjà déclaré (S98), les deux prennent le mois en cours, sinon le mois de la charge.*

Citations :
- `.claude/rules/charges-et-tva.md:36` : « Validée, elle ne s'efface jamais, ni sa pièce, et ne change que par « Corriger », avec un motif, par qui valide (la base le garantit) ; »
- `cahier/1-cahier-des-charges.md:1065` : « Une charge validée ne se modifie plus : elle se corrige par une extourne, visible par la société. »

Numéros : FIN-14.

#### S95 · La page des charges

Nouvelle règle : *En tête, les totaux de l'année ; puis le tableau type × mois, où un clic sur une case ouvre ses charges et un clic sur une case vide ajoute une charge de ce type et de ce mois ; puis la liste des charges du mois choisi, paginée par 50.*

Citations :
- `.claude/rules/charges-et-tva.md:23` : « Puis la liste, triée par mois puis par type, 50 par page. »
- `ETAT.md:24` : « une case du tableau ouvre une grande fenêtre compacte, avec plusieurs charges sur une ligne chacune ; »

Numéros : FIN-15.

#### S96 · Activité exonérée de TVA, dossier en BNC

Départage : la maquette (texte des paramètres fiscaux, page des charges réservée aux dossiers à l'impôt sur les sociétés).

Nouvelle règle : *PILIQI ajoute le régime activité exonérée de TVA (par exemple les soins médicaux), traité comme la franchise en base : aucune TVA affichée, ni crédit de TVA. Un dossier en BNC n'a pas de page Charges.*

Citations :
- `.claude/rules/charges-et-tva.md:12` : « dans les sociétés « Commerce ou atelier » et « Services, sans vente d'articles », jamais un cabinet. »
- `maquette/demo/app-core.js:46` : « TVA : exonération des soins médicaux (CIBS, art. L. 213-98 ; ancien art. 261, 4, 1° du CGI) »

Numéros : FIN-16.

#### S97 · Le bloc du crédit de TVA sur la page TVA

Nouvelle règle : *Le bloc du crédit de TVA est sur la page TVA, qui existe même sans cabinet lié, visible du propriétaire, de l'administrateur de tous les magasins et du comptable ; la page des charges n'a plus le message de la TVA, seulement un lien vers la page TVA.*

Citations :
- `.claude/rules/charges-et-tva.md:79` : « Le bloc du crédit, avec ses déclarations, leurs gestes, leurs auteurs et leurs dates, est sur la page des charges, jamais dans un magasin. »
- `ETAT.md:29` : « le crédit de TVA a une seule place, dans TVA, sur toute la largeur ; »

Numéros : FIN-22.

#### S98 · Une seule source pour la TVA d'une période

Nouvelle règle : *Une seule fonction donne la TVA d'une période à tous les écrans : l'estimation tant que la période n'est pas déclarée, puis le montant de la déclaration déposée ; un écart entre les deux s'affiche. Une période est déclarée quand sa déclaration est déposée.*

Citations :
- `.claude/rules/charges-et-tva.md:49` : « `TvaDeLaPeriode` : chaque vente et chaque achat dans le mois de son magasin, chaque charge dans son mois de TVA, en centimes additionnés dans le code. »
- `cahier/1-cahier-des-charges.md:682` : « calcul des cases depuis les comptes et codes TVA »

Numéros : FIN-23.

#### S99 · Ligne 22 de la CA3 et crédit de départ

Nouvelle règle : *La ligne 22 d'une CA3 reprend la ligne 27 de la déclaration déposée juste avant, ou le crédit de départ ; la chaîne calculée ne sert que tant qu'aucune déclaration n'est déposée, et un écart entre les deux s'affiche. Quand la comptabilité a la déclaration d'avant l'arrivée, PILIQI compare le crédit de départ saisi à sa ligne 27 et montre l'écart au comptable.* Cette dernière phrase vient de FIN-26, dont la période de l'arrivée est la question Q5 (EF-M08-19).

Citations :
- `.claude/rules/charges-et-tva.md:58` : « La chaîne part de la période de l'arrivée de la société dans PILIQI (le jour de sa création), quelle que soit la période affichée, et se calcule à chaque affichage, rien n'étant gardé d'autre que les déclarations. »
- `cahier/1-cahier-des-charges.md:687` : « crédit reporté égal à la ligne 27 précédente »

Numéros : FIN-25.

#### S100 · Remboursement d'un crédit de TVA

La règle actuelle tient jusqu'à la page TVA révisée (`ETAT.md` point 4). Ensuite : *une demande de remboursement notée (ligne 26) sort son montant de la chaîne du report, avec ses états : demandée, accordée, refusée.*

Citations :
- `.claude/rules/charges-et-tva.md:61` : « Les remboursements de crédit demandés n'y sont pas, ce que dit une phrase grise. »
- `cahier/1-cahier-des-charges.md:695` : « Demande de remboursement de crédit de TVA (3519). »

Numéros : FIN-29.

#### S101 · Un régime de TVA daté

Nouvelle règle : *Le régime de TVA, sa cadence et l'option pour les débits s'enregistrent avec une date d'effet, en ajout seul ; l'estimation, la chaîne du report et le crédit de départ lisent le régime en vigueur pour chaque période.*

Citations :
- `.claude/rules/societe-et-magasins.md:36` : « Une fois choisi, il ne redevient jamais vide. »
- `cahier/1-cahier-des-charges.md:437` : « Historiser chaque paramètre fiscal avec sa date d'effet, pour appliquer le bon régime à chaque période. »

Numéros : FIN-33.

### `.claude/rules/ecrans.md`

#### S102 · Sur téléphone, des cartes

Nouvelle règle : *Sur téléphone, les listes du magasin s'affichent en cartes ; les autres tableaux défilent dans leur cadre.* Les images « téléphone » de la maquette (1960 px de large, sans balise viewport) montrent sans doute la mise en page d'ordinateur : à refaire, et à ajouter pour l'espace de la société.

Citations :
- `.claude/rules/ecrans.md:29` : « sur un téléphone, le tableau défile de côté dans son cadre. »
- `cahier/1-cahier-des-charges.md:286` : « Sur mobile : l'espace société et la consultation ; la production se fait sur ordinateur. »

Numéros : ECR-16.

#### S103 · La cloche marque lue la notification ouverte

Départage : la maquette (écran accepté).

Nouvelle règle : *Ouvrir une notification dans la cloche la marque lue ; une carte de notification du modèle A ne se marque lue que par son bouton.*

Citations :
- `.claude/rules/ecrans.md:36` : « la carte n'écrit rien sur la notification, que la cloche garde telle quelle, et seul son bouton la marque comme lue, comme dans la cloche ; »
- `maquette/demo/app-ui.js:324` : « (S.rd[S.per] = S.rd[S.per] || []).push(ds.id); if (n && n.r) go(n.r); »

Numéros : ECR-20.

#### S104 · Les bulles d'information

Nouvelle règle : *Une longue explication sous un champ devient une bulle i, qui s'ouvre au toucher, au clic et au clavier, sans appel au serveur.*

Citations :
- `CLAUDE.md:20` : « Un geste qui ne change que l'affichage de données déjà présentes dans la page (choisir un mois, déplier, replier, ouvrir « Voir les chiffres ») n'appelle jamais le serveur »
- `README.md:138` : « Une longue explication sous un champ devient une bulle d'information (« i ») qu'on ouvre en appuyant. »

Numéros : ECR-22.

#### S105 · La page Accès refusé

Nouvelle règle : *Un écran de l'espace courant que le compte n'a pas ouvre une page en français : Cette page n'est pas ouverte à votre compte. Une fiche d'un autre magasin ou d'une autre société reste Page introuvable. Un geste refusé dit quelle autorisation manque.*

Citations :
- `.claude/rules/ecrans.md:21` : « Écrans : une erreur métier s'affiche partout en alerte claire, en français, qui dit pourquoi le geste est refusé, jamais en erreur technique. »
- `REPRODUIRE.md:40` : « la policy refuse, et l'entrée n'est pas dans le menu »

Numéros : ECR-23.

#### S106 · La version des règles affichée

Départage : le cahier (§4.6, « affichée en permanence ») ; dans la maquette, elle n'est que dans le bandeau de démonstration, que PILIQI ne reproduit pas.

Nouvelle règle : *La version des règles fiscales s'affiche en bas du menu, dans l'espace du cabinet comme dans celui de la société, avec un lien vers Veille et mises à jour.*

Citations :
- `.claude/rules/ecrans.md:17` : « Ce qui n'est que de la démonstration dans la maquette ne se reproduit pas »
- `cahier/1-cahier-des-charges.md:337` : « Version des règles affichée en permanence (2027.4, du 1er décembre 2027) et appliquée sans action du cabinet »

Numéros : ECR-24.

#### S107 · Clavier, chiffres alignés, états, confirmations

Nouvelle règle : *Tout se fait au clavier ; les montants s'alignent à droite, en chiffres de largeur fixe ; chaque état a une couleur et un mot ; tout geste irréversible se confirme ; les écrans visent le niveau AA du WCAG 2.1.* Un outil de contrôle automatique en Node se soumet d'abord à l'éditeur, comme tout paquet.

Citations :
- `.claude/rules/ecrans.md:41` : « contraste AA (4,5:1 pour le texte, 3:1 pour les grands textes et les bordures utiles) »
- `cahier/1-cahier-des-charges.md:281` : « Production entièrement utilisable au clavier ; tableaux denses ; montants alignés à droite, en chiffres de largeur fixe. »

Numéros : ECR-25.

#### S108 · La palette Ctrl K

Départage : la maquette (les écrans seuls).

Nouvelle règle : *Ctrl K ouvre une palette des écrans permis au compte, sans appel au serveur ; elle ne cherche pas de fiches.*

Citations :
- `cahier/1-cahier-des-charges.md:330` : « Menus de Piliqi, société en vert et cabinet en bleu, police Inter, mode sombre, téléphone, recherche au clavier (Ctrl K) »

Numéros : ECR-27.

### `.claude/rules/emails-audit-fichiers.md`

#### S109 · L'adresse IP des actions sensibles

Nouvelle règle : *L'adresse IP des actions sensibles du cabinet se note à part, sans autre donnée, et s'efface au bout d'un an.*

Citations :
- `.claude/rules/emails-audit-fichiers.md:23` : « L'adresse IP et le navigateur, du journal d'audit comme du journal des événements de la caisse, sont rangés à part, jamais dans un contenu signé, et effacés après 1 an. »
- `cahier/1-cahier-des-charges.md:117` : « les actions sensibles (validation, clôture, télétransmission, export du FEC, changement de droits, liaison) sont tracées : qui, quand, quoi, depuis quelle adresse. »

Numéros : ECR-29.

#### S110 · Qui lit quel journal d'audit

Départage : la maquette (le « Journal des dossiers » montre ce qui est fait sur un dossier, par le cabinet comme par le client) et RG-LI-11 (liaison visible des deux côtés).

Nouvelle règle : *Le journal d'audit de la société reste au propriétaire ; celui du cabinet entier, au propriétaire du cabinet ; un Journal des dossiers montre à chaque compte du cabinet ce qui a été fait sur les dossiers qui lui sont ouverts, par le cabinet comme par le client, et les événements de liaison.*

Citations :
- `.claude/rules/emails-audit-fichiers.md:21` : « Il est en ajout seul, chaîné par magasin et par société et protégé contre toute modification, consultable par le propriétaire seul. »
- `cahier/1-cahier-des-charges.md:228` : « chaque événement de liaison (invitation, acceptation, changement de partage, fin) est tracé et visible des deux côtés. »

Numéros : ECR-30.

#### S111 · De nouvelles entrées d'audit

Nouvelle règle : *Le journal d'audit inscrit aussi les écritures comptables, le livre de police, les consultations des données des salariés et des foyers fiscaux, et la valeur avant et après d'un paramètre ; les échanges des interfaces vont dans un journal à part ; jamais de donnée personnelle inutile.*

Citations :
- `.claude/rules/emails-audit-fichiers.md:20` : « Journal d'audit : les opérations importantes (factures, paiements, autorisations, liens avec un cabinet, procédures, réglages de la société et paramètres des magasins) s'inscrivent au journal d'audit de la société. »
- `cahier/1-cahier-des-charges.md:1369` : « Accès limité aux rôles habilités ; chaque consultation tracée »

Numéros : ECR-31.

#### S112 · Des exports XLSX

Nouvelle règle : *Les éditions et les listes s'exportent aussi en XLSX, avec le même outil que l'état des charges et le même désamorçage des formules.*

Citations :
- `.claude/rules/emails-audit-fichiers.md:25` : « puis qu'on télécharge en PDF dans un ZIP ou en récapitulatif CSV. »
- `cahier/1-cahier-des-charges.md:1328` : « Exports d'éditions et de listes »

Numéros : ECR-36.

#### S113 · Une pièce reçue affichée dans la page

Nouvelle règle : *Une photo reçue, déjà réenregistrée sans métadonnées, peut s'afficher dans l'écran de lecture des pièces, servie par PILIQI avec un type fixe et l'en-tête nosniff ; ailleurs, une pièce ne s'affiche pas dans la page.*

Citations :
- `.claude/rules/emails-audit-fichiers.md:40` : « Une pièce reçue se télécharge toujours en pièce jointe, jamais affichée dans une page de PILIQI. »
- `cahier/1-cahier-des-charges.md:502` : « la pièce à gauche avec les zones lues, la proposition d'écriture à droite. »

Numéros : ECR-38.

#### S114 · De nouvelles sortes de pièces reçues

Nouvelle règle : *La règle des fichiers reçus vaut pour toute pièce : livre de police (pièce d'identité, photos, bon signé, récépissé), pièces du cabinet et de la société, pièces jointes des messages, e-mails reçus ; même contrôle et même antivirus.* La conservation de la copie de la pièce d'identité suit S22 ; l'OCR se soumet à l'éditeur avec son lot.

Citations :
- `.claude/rules/emails-audit-fichiers.md:35` : « Fichiers reçus : toute pièce déposée (pièce du fournisseur, à l'écran ou par l'API, pièce de la vérification de la société) est contrôlée avant d'être enregistrée. »
- `cahier/1-cahier-des-charges.md:1056` : « Déposer une pièce depuis l'application Piliqi (photo recadrée, PDF, plusieurs pages) »

Numéros : ECR-40.

#### S115 · E-mails du cabinet et adresse de collecte

Nouvelle règle : *Au plus 60 e-mails par heure et par compte du cabinet, 200 par heure et par cabinet, une relance par jour et par question ; l'adresse de collecte d'un dossier et la réception des e-mails viennent dans un lot à part, leur service soumis à l'éditeur.*

Citations :
- `.claude/rules/emails-audit-fichiers.md:14` : « E-mails : au plus 60 e-mails par heure et par membre et 200 par heure et par magasin, une relance par jour et par facture. »
- `cahier/1-cahier-des-charges.md:1327` : « Adresse de collecte par dossier, notifications »

Numéros : ECR-41.

### `.claude/rules/outillage.md`

#### S116 · Les services extérieurs du cahier

Nouvelle règle : *Chaque service extérieur du cahier (signature eIDAS, agrégateur bancaire, OCR, réception d'e-mails, plateformes agréées, SSO) se soumet à l'éditeur, un par un, avant son lot ; la règle des formulaires qui partent vers un autre site liste les sites permis.*

Citations :
- `.claude/rules/outillage.md:27` : « restent soumis à l'éditeur un paquet ou un service payant et un service extérieur qui recevrait des données de PILIQI. »
- `cahier/1-cahier-des-charges.md:1330` : « Prestataire conforme au règlement eIDAS »

Numéros : ECR-42.

#### S117 · Hébergement, chiffrement, sauvegardes

Nouvelle règle : *Avant la mise en production : hébergement en France ou dans l'Union, chiffrement, sauvegardes et objectifs de reprise, repris du cahier ; le choix de l'hébergeur, payant, se soumet à l'éditeur.*

Citations :
- `cahier/1-cahier-des-charges.md:1355` : « TLS 1.2 minimum en transit, AES-256 au repos »

Numéros : ECR-44.

#### S118 · Les outils de la maquette

Nouvelle règle : *La règle du poste Windows et l'interdiction des outils Node visent PILIQI, pas la maquette, qui se construit et se teste sur la machine de Claude.*

Citations :
- `.claude/rules/outillage.md:32` : « Poste de l'éditeur sous Windows (XAMPP) : aucun code ni aucune commande n'y exige un programme Unix »
- `CLAUDE.md:218` : « passe les tests de la maquette (`maquette/run-all.sh`, qui se lancent sur la machine, à la différence de ceux de PILIQI) »

Numéros : ECR-46.

## 6. Choix techniques de Claude (T6)

Choix d'architecture, de table, de clé ou de calcul, quand une seule réponse respecte le protocole ou quand le choix ne change rien de ce que voit l'éditeur. Chaque choix dit pourquoi.

#### S40 · Où vit la production du cabinet, et ce qui reste à la fin du lien

Choix : *la production du cabinet (dossiers, exercices, écritures, rapprochements, révision, livrables, équipe du dossier) est une donnée de la société du cabinet ; le client la lit par le lien, comme une vue miroir (RG-M18-01), par une nouvelle lecture permise filtrée par le lien ; un livrable remis au client se copie dans la société du client au moment de la remise, et lui reste à la fin du lien.*

Pourquoi : c'est la seule forme où chaque ligne appartient à une seule société (protocole, point 2) ; le cabinet garde ses dossiers de travail, le client garde ce qu'on lui a remis.

Citations :
- `.claude/rules/cabinets.md:32` : « aucune donnée d'un client n'est jamais visible d'un autre client »
- `cahier/2-base-de-donnees.md:118` : « | 5 · Dossiers du cabinet et production comptable | dossiers et exercices du client, écritures préparées, rapprochements, questions au client | Lien | »

Numéros : CAB-21.

#### S41 · Portée des tables « Lien et magasin »

Choix : *portée de la société cliente (BelongsToSociete), toute lecture filtrée en plus par les magasins ouverts au lien ; clés composées (societe_id, magasin_id) vers les magasins, (magasin_id, x_id) vers la pièce, (cabinet_id, user_id) vers les comptes du cabinet (societe_id, id), cabinet_id étant la société du cabinet.* RG-BD-01 le dit pour chaque table.

Pourquoi : les clés composées du protocole ; une ligne ne peut viser qu'un magasin de sa société.

Citations :
- `CLAUDE.md:13` : « vers une fiche de sa société (un fournisseur), une clé composée (societe_id, …) vers une unicité (societe_id, id) »
- `cahier/2-base-de-donnees.md:19` : « Jamais de deux niveaux à la fois. »

Numéros : CAB-36.

#### S42 · Une invitation ouverte par cabinet et par SIREN

Choix : *une invitation ouverte au plus par cabinet et par SIREN, jamais dans tout le logiciel.*

Pourquoi : une unicité globale apprendrait à un cabinet qu'un autre invite ce SIREN, hors de la liste fermée des unicités.

Citations :
- `.claude/rules/isolation-et-lectures.md:87` : « pour les rendre caduques, les invitations ouvertes d'autres cabinets pour un SIREN désormais inscrit (identifiant et cabinet seulement) »
- `cahier/2-base-de-donnees.md:58` : « (societe\_id, invitee\_par) → users ; une invitation ouverte par SIREN »

Numéros : CAB-31.

#### S43 · Un dossier au SIREN d'un cabinet

Choix : *le dossier se crée sans rien lire de PILIQI (S126) ; l'invitation reçoit le refus prévu par le protocole, et le dossier reste non lié.*

Pourquoi : c'est la seule exception que le protocole permet à cet endroit.

Citations :
- `.claude/rules/cabinets.md:35` : « Un cabinet n'est jamais le client d'un autre cabinet. »
- `cahier/1-cahier-des-charges.md:426` : « Créer un dossier depuis le SIREN : raison sociale, adresse, forme juridique, code APE et date de création récupérés par l'API Sirene de l'INSEE. »
- `CLAUDE.md:10` : « Ce SIREN ne peut pas être invité par votre cabinet. »

Numéros : CAB-34.

#### S44 · L'adresse de l'invitation est déjà celle d'un propriétaire

Choix : *l'activation est refusée, sans rien dire d'autre que de demander au cabinet une invitation à une autre adresse ; le cabinet voit seulement que l'invitation n'est pas activée.*

Pourquoi : l'adresse de connexion d'un propriétaire est unique dans tout le logiciel, et aucun message ne la révèle à un tiers ; la personne qui lit le message est celle qui reçoit les e-mails de cette adresse.

Citations :
- `.claude/rules/comptes-et-equipe.md:24` : « L'adresse e-mail du propriétaire est son adresse de connexion : aucun autre propriétaire ne l'utilise, et elle ne sert qu'une fois confirmée par un lien envoyé à cette adresse »
- `ETAT.md:155` : « Le client ouvre son compte avec son adresse e-mail (celle de l'invitation) et son mot de passe. »

Numéros : CPT-07.

#### S45 · TVA sur les encaissements : une seule base

Choix : *pour les ventes d'un magasin PILIQI, la CA3 du cabinet reprend la répartition des encaissements de PILIQI, celle de l'e-reporting ; le lettrage du cabinet ne sert qu'aux ventes faites hors de PILIQI.*

Pourquoi : deux calculs donneraient deux bases pour la même vente.

Citations :
- `.claude/rules/facture-electronique.md:25` : « les paiements de particuliers pour des services, sans option pour les débits, se déclarent dans l'e-reporting des paiements, agrégés par jour d'encaissement : le montant encaissé TTC, ventilé par taux de TVA »
- `cahier/1-cahier-des-charges.md:683` : « TVA sur les encaissements : base calculée depuis les règlements lettrés des prestations, ventilée par taux. »

Numéros : VEN-22.

#### S46 · Le droit de voir avec celui de modifier ou de créer

Choix : *cocher le droit de modifier un fournisseur ou de créer un achat coche aussi celui de les voir ; l'enregistrement refuse en plus la case seule.*

Pourquoi : la règle exige déjà le droit de voir ; seule la manière de l'obtenir change.

Citations :
- `.claude/rules/catalogue.md:35` : « Dans un magasin, modifier une fiche de fournisseur exige aussi »
- `maquette/demo/app-auts.js:11` : « 'fournisseur.view': 'Fournisseurs : voir', 'fournisseur.create': 'Fournisseurs : créer', 'fournisseur.update': 'Fournisseurs : modifier' »

Numéros : ACH-11.

#### S47 · Corriger le prix ou l'objet d'un rachat

Choix : *une facture visée par un rachat ne se modifie plus ; la mention de correction au livre crée une pièce de correction liée, qui corrige le coût et justifie le mouvement de stock.*

Pourquoi : le grand livre du stock est en ajout seul et chaque mouvement désigne le document qui le justifie ; LP1 prévoit déjà l'alerte au cabinet sur une telle mention.

Citations :
- `.claude/rules/achats-et-stock.md:23` : « Modifier une facture d'achat validée exige l'autorisation de valider. »
- `cahier/2-base-de-donnees.md:109` : « La facture créée par le livre suit le rachat (RG-BD-07) ; »

Numéros : ACH-21.

#### S48 · Le lien entre rachat et achat

Choix : *le schéma de cahier/2 : le rachat d'un professionnel vise (magasin_id, ligne_achat_id) ; la facture du livre vise (magasin_id, rachat_id), unique ; la colonne rachats.facture_achat_id de cahier/3 disparaît.*

Pourquoi : un seul lien par sens, en clés composées.

Citations :
- `CLAUDE.md:13` : « Clés : en base, toute référence d'une table d'un magasin vers une autre table d'un magasin est une clé composée (magasin_id, …) vers une unicité (magasin_id, id) »
- `cahier/2-base-de-donnees.md:84` : « (magasin\_id, ligne\_achat\_id) → lignes\_achat »

Numéros : ACH-23.

#### S49 · Le registre des objets

Choix : *le registre est une vue des produits d'occasion, de leurs lignes du livre et de leurs mouvements, pas un second stock ; les statuts En atelier et Réservé ne bougent pas le stock.*

Pourquoi : un seul grand livre du stock.

Citations :
- `.claude/rules/achats-et-stock.md:34` : « Le grand livre du stock est en ajout seul et le stock d'un produit en est la somme, tenue par la base »
- `cahier/2-base-de-donnees.md:120` : « 7 · Registre des objets, dépôt-vente, TVA sur la marge »

Numéros : ACH-34.

#### S50 · Objets d'occasion déjà en stock à l'ouverture

Choix : *une ligne d'inventaire d'ouverture peut être un objet d'occasion au régime de la marge, avec son prix d'achat et son numéro dans l'ancien livre, en stock 1.*

Pourquoi : le protocole ne fait naître un produit que d'un achat, d'un inventaire d'ouverture ou du livre.

Citations :
- `.claude/rules/achats-et-stock.md:22` : « sa validation crée ses produits, entre leur stock au coût saisi, sans TVA ni fournisseur, et s'inscrit au journal d'audit. »
- `maquette/demo/app-livre.js:376` : « Il n’entre pas dans PILIQI »

Numéros : ACH-36.

#### S51 · La référence d'un objet d'occasion

Choix : *une forme de référence réservée aux objets, refusée à la saisie manuelle.*

Pourquoi : aucune collision possible entre une référence saisie et le numéro d'un objet.

Citations :
- `.claude/rules/catalogue.md:30` : « Une référence produit est unique dans le magasin sans tenir compte de la casse »
- `cahier/2-base-de-donnees.md:101` : « reference = n° de l'objet, déjà unique dans le magasin »

Numéros : ACH-38.

#### S52 · L'étape 14 se partage

Choix : *avec la partie 4 : le livre de police, les objets d'occasion et la vente sur la marge objet par objet ; avec la partie 7 : le registre, le dépôt-vente, la globalisation et l'option.*

Pourquoi : la vente sur la marge objet par objet suffit pour ouvrir le livre ; le reste dépend des points de loi S10 et S23.

Citations :
- `.claude/feuille-de-route.md:29` : « 14. [ ] Achats auprès de particuliers, pour les sociétés qui ont des articles (registre des objets achetés, régime de TVA sur marge). »
- `cahier/2-base-de-donnees.md:75` : « ## Partie 4 · Livre de police »

Numéros : ACH-43.

#### S53 · PHPUnit ou Pest

Choix : *PHPUnit pour les tests Feature et Unit, Pest seulement pour les tests en navigateur*, comme aujourd'hui.

Pourquoi : la convention du projet et de ses consignes Laravel.

Citations :
- `CLAUDE.md:143` : « This project uses PHPUnit. Create tests with `php artisan make:test --phpunit {name}`. »
- `cahier/3-realisation.md:11` : « tests Pest 4, dont des tests en navigateur »

Numéros : ECR-03.

#### S54 · Quelle version des écrans coder

Choix : *le code ne commence que quand l'éditeur le dit, et suit le plan noté lot par lot ; chaque lot code ses écrans tels qu'ils sont dans la maquette à ce moment ; un écran dont la refonte n'est pas finie se code quand elle l'est.*

Pourquoi : c'est l'ordre que fixe CLAUDE.md.

Citations :
- `.claude/rules/ecrans.md:16` : « Exception : les écrans de la maquette du nouveau PILIQI »
- `ETAT.md:134` : « **Refonte de tous les écrans (#42, commencé).** »
- `CLAUDE.md:220` : « Aucun code de PILIQI ne s'écrit avant que l'éditeur dise « commence à créer le code » »

Numéros : ECR-09.

#### S55 · Le gris des écrans

Choix : *passer au gris Gray de la maquette, en gardant le contrôle du contraste AA.*

Pourquoi : la maquette est la référence des écrans (protocole, point 8) ; l'écart ne se voit qu'à peine.

Citations :
- `app/Filament/CouleursLisibles.php:58` : « 'gray' => Color::Zinc, »
- `REPRODUIRE.md:21` : « **La maquette a déjà l'apparence de Filament** : police Inter, gris de Tailwind, texte de 14 px. »

Numéros : ECR-10.

#### S56 · Les feuilles de style

Choix : *des feuilles CSS écrites à la main, enregistrées comme ressources de Filament, sans Node.*

Pourquoi : la règle d'outillage n'admet pas d'outil Node pour PILIQI.

Citations :
- `.claude/rules/ecrans.md:40` : « Aucun écran n'utilise une classe de style absente de la feuille de Filament ou de nos feuilles de public/css/app (un test le contrôle) : un écran se dessine comme son modèle choisi. »
- `REPRODUIRE.md:29` : « Le reste passe par des vues Blade et des feuilles CSS enregistrées par `FilamentAsset` »

Numéros : ECR-12.

#### S57 · Filtrer, trier, chercher, paginer

Choix : *dans une liste paginée par le serveur, filtrer, trier, chercher et changer de page appellent le serveur sans rien enregistrer ; les filtres rapides sur ce qui est déjà chargé (S92) n'appellent pas le serveur.*

Pourquoi : les listes de PILIQI filtrent et paginent déjà sur le serveur ; ces gestes changent les lignes montrées, pas seulement leur affichage. Le point 8 du protocole vise les gestes sur des données déjà dans la page : il ne change pas.

Citations :
- `CLAUDE.md:20` : « tout geste qui appelle le serveur change des données retenues, et le compte rendu du lot le dit. »
- `maquette/demo/app-listes.js:3` : « des compteurs qui filtrent, la recherche, le tri d'un clic sur l'en-tête, les colonnes au choix, une vraie »

Numéros : ECR-21.

#### S58 · Les navigateurs des tests

Choix : *tous les tests en navigateur sous Chromium, plus un petit groupe sous Firefox et WebKit, dans la CI.*

Pourquoi : la CI seule passe les tests ; un petit groupe suffit à voir un écart de moteur.

Citations :
- `.claude/rules/outillage.md:28` : « Aucun outil Node (Vite, Tailwind) tant qu'aucun thème d'écran personnalisé n'existe, sauf Playwright, qui ne sert qu'aux tests en navigateur. »
- `cahier/1-cahier-des-charges.md:1366` : « Chrome, Edge, Firefox, Safari (deux dernières versions) ; iOS et Android »

Numéros : ECR-26.

#### S59 · Le ZIP du mois depuis « Ventes et achats »

Choix : *le bouton du journal passe par la même préparation que le téléchargement des documents : en arrière-plan, lien valable 7 jours, même récapitulatif.*

Pourquoi : un seul chemin pour les archives, déjà tenu et testé.

Citations :
- `.claude/rules/emails-audit-fichiers.md:31` : « La liste de ses téléchargements se relit d'elle-même tant que l'un d'eux est en préparation, et dit, au bout de deux minutes, que le service des tâches en arrière-plan doit tourner. »
- `maquette/demo/app-zip.js:4` : « enregistre en un seul fichier ZIP les documents du mois »

Numéros : ECR-34.

#### S60 · Le format HEIC

Choix : *accepter le HEIC et le convertir en JPEG à la réception ; la bibliothèque, sur le serveur et sur le poste Windows, se soumet à l'éditeur avec son lot.*

Pourquoi : c'est le format des photos d'iPhone ; un ajout de paquet passe toujours par l'éditeur.

Citations :
- `.claude/rules/emails-audit-fichiers.md:36` : « Type lu dans son contenu (PDF, JPEG ou PNG), nom réécrit avec l'extension de ce type, sans caractère invisible. »
- `maquette/demo/app-livre.js:270` : « La copie de la pièce d’identité se joint en PDF ou en photo (JPG, PNG, HEIC). »

Numéros : ECR-37.

#### S61 · Quantités entières et heures

Choix : *la règle des quantités entières vise les quantités de produits ; une durée se saisit en heures et minutes (7 h 30), jamais en décimales.*

Pourquoi : rien ne change aux produits ; une heure en décimales se lit mal.

Citations :
- `.claude/rules/ecrans.md:27` : « Les quantités s'affichent et se saisissent entières (« 2 », jamais « 2.000 »). »
- `cahier/1-cahier-des-charges.md:314` : « absences, heures et primes par salarié »

Numéros : ECR-47.

## 7. Sans objet (T4)

Rendus caducs par une décision du 7 décembre 2026.

#### S30 · Les étapes, les comptes et les bases modèles de l'ancienne démonstration

Caducs par la **décision 3** : la maquette devient la démonstration publique ; l'ancien site (copies, bases modèles, lien de chaque société, registre) n'existe plus. CPT-24 demandait de garder l'étape « Ouvrir ma démonstration » pour une société ; CPT-28 demandait quoi faire des comptes et des bases modèles de la démonstration. Les trois citations de la règle de CPT-28 visaient l'ancienne règle de la démonstration, réécrite au commit 4ceadf7d : elles ne se trouvent plus.

Conséquence pour la maquette (à faire avec les corrections de la partie 4) : la carte « Ma démonstration », l'étape « Ouvrir ma démonstration », « Renouveler le lien » et « Recommencer à zéro », dans l'espace du cabinet et dans celui de la société, appartiennent à l'ancien site et sortent de la maquette ; *un simple lien vers la démonstration publique* les remplace, comme le dit la règle.

Citations :
- `.claude/rules/demonstration.md:20` : « un simple lien y mène, depuis les pages publiques du site de PILIQI comme depuis l'espace d'une société »
- `.claude/rules/demonstration.md:18` : « elle remplace le site de démonstration (copies, bases modèles, lien de chaque société, registre, messages signés, mode d'entraînement de la caisse), qui n'existe plus »
- `maquette/demo/app-real3.js:184` : « Ouvrir ma démonstration »
- `maquette/demo/app-cabr.js:241` : « Recommencer à zéro »

Numéros : CPT-24, CPT-28.

## 8. Nouveautés sans règle

Les listes des six relevés, fusionnées sans doublon et rangées par fichier de règles où chacune devra s'écrire. Entre crochets, le relevé d'origine (A à F) ; « voir Sxx » renvoie au sujet de ce fichier qui en donne déjà la règle. Une nouveauté sans renvoi attend son lot : sa règle s'écrit avec lui, d'après la maquette et le cahier.

### `.claude/rules/cabinets.md`

- Dossiers par SIREN, uniques dans le cabinet seulement [A] (voir S71).
- Suivi des pièces : à traiter, question, traitée [A, C] ; questions du cabinet sur une pièce, réponse de la société, notification et relance (EF-M18-04) [A, F] (voir S78, S130).
- Partages du dossier : banque en lecture seule (DSP2), justificatifs déposés, factures électroniques reçues, paie, juridique [A] (voir S73).
- Vue miroir : la société lit le travail du cabinet (RG-M18-01) [A] (voir S40).
- Messagerie et demandes de documents entre cabinet et société, un fil par sujet (EF-M18-10) [A, F] (voir S163).
- Rôles par dossier, droits généraux par personne, numéro d'inscription à l'Ordre de chaque signataire, lecteur externe [A, B] (question Q2).
- Signature électronique de la lettre de mission, par un prestataire eIDAS [A, F] (voir S116).
- Vigilance LCB-FT, privée au cabinet [A].
- Échéancier du cabinet [F].
- Export CSV d'un journal, inscrit au journal d'audit du client (décidé) [A] (voir S162).
- Contrôles automatiques du livre pour le cabinet : bon de rachat manquant, mention sur une ligne déjà traitée ; bon signé dans le ZIP des achats [D] (voir S130).
- ZIP du mois depuis Ventes et achats, avec son sommaire ; archive ZIP des PDF émis ; Z de caisse envoyé chaque soir au cabinet, en données [C, F] (voir S59).
- Accord de la société sur la TVA préparée par le cabinet [A, C] (voir S80).
- Double authentification [A, B, F] (voir S79).
- Données de paie et du foyer fiscal (RG-DR-09) [A, B] (voir S84).

### `.claude/rules/isolation-et-lectures.md`

- Lecture des pièces de plusieurs magasins d'un client depuis le dossier du cabinet, et depuis la page de l'expert-comptable déclaré [A] (voir S70).
- Lecture de la production du cabinet par le client lié [A] (voir S40).
- Page Stock et occasions de la société : ses lectures entre magasins [D].

### `.claude/rules/comptes-et-equipe.md`

- Droits de la société sur Mon cabinet : qui voit, répond, signe, gère la liaison (EF-M18-11) [B] (voir S81, S129, S78).
- Autorisation Livre de police : inscrire un rachat, au référentiel, cochée par affectation [B, D] (voir S83).
- Clôture d'un livre de police réservée au propriétaire [B] (voir S83).
- Récépissé de la préfecture et ancien livre papier, saisis par le propriétaire et les administrateurs de toute la société [B].
- Type d'activité choisi par le cabinet et activation du compte du client invité [B] (voir S72, S44).

### `.claude/rules/societe-et-magasins.md`

- Espace d'une société sans magasin, Z d'une caisse hors de PILIQI, facture émise depuis l'espace de la société [B, C] (question Q1).

### `.claude/rules/prix-et-tva.md` et `documents-de-vente.md`

- Vente d'objets d'occasion sur la marge, mention « Régime particulier – Biens d'occasion » et colonne de taux « Marge » sur la facture et le ticket [C, D] (voir S10).
- Taux des DOM de 1,75 % et 1,05 % (EF-M08-17) [C] (voir S13).
- Recharges vendues au nom de l'opérateur : débours, compte 467 (EF-M08-16) [C].
- Dépôt-vente : commission ou marge (EF-M08-16) [C] (voir S23).
- Ventes à distance dans l'Union : seuil de 10 000 €, guichet unique OSS, TVA du pays de l'acheteur (EF-M08-18) [C].
- Bonus réparation à recevoir de l'éco-organisme [C].
- Boutique en ligne [C].

### `.claude/rules/achats-et-stock.md`

- Un livre de police par magasin : déclaration préalable, récépissé, ouverture et clôture, ancien livre papier noté [D] (voir S87).
- Rachat à un particulier ou à un professionnel, en lot de vingt objets au plus ; bon de rachat imprimé et signé [D] (voir S85).
- Mentions datées au livre ; copie de la pièce pour une pièce complétée après coup [D] (voir S21).
- PDF Présenter le livre, noté au journal d'audit [D, F].
- Contrôle de l'IMEI (15 chiffres, clé de Luhn) ; état Hors service sans numéro [D] (voir S152).
- Plafond de 1 000 € en espèces sur un rachat [D] (voir S25 ; sortie de caisse : question Q4).
- Ligne Lot d'occasion d'une facture d'achat et reste à inscrire ; tableau des objets inscrits au livre sur la facture d'achat [D] (voir S85).
- Produit d'occasion : stock 1, régime normal ou marge, tuile Prix à fixer [C, D] (voir S85).
- Effacement de l'identité du vendeur au bout de dix ans [D] (voir S22).

### `.claude/rules/catalogue.md`

- Clients : alerte de doublon et compteurs qui filtrent [D] (voir S92).
- Produits : colonnes PV HT, Marge HT et Valeur du stock ; total de la sélection ; colonnes au choix [C, D, F] (voir S140).
- Fournisseurs : achats de l'année et date du dernier achat [D].

### `.claude/rules/facture-electronique.md`

- Rapprochement de l'e-reporting et de la CA3 (EF-M08-12) [C].

### `.claude/rules/charges-et-tva.md`

- Page TVA : CA3 du mois, étapes du circuit, accord, EDI-TVA, accusé de la DGFiP (EF-M08-01, EF-M08-07, EF-M18-15) ; historique des déclarations de l'année [E] (voir S80, S97).
- TVA sur la marge, recharges, dépôt-vente, DOM et ventes à distance dans la CA3 (EF-M08-15 à EF-M08-18) [E] (voir S10).
- Écriture de liquidation de la TVA (EF-M08-05) ; contrôles avant l'envoi de la CA3 (EF-M08-06) ; déclaration rectificative tracée (RG-M08-02) ; échéancier fiscal, échéance entre le 15 et le 24 (RG-M08-03) [E].
- Carte Règles appliquées, avec la version des règles fiscales [E] (voir S106).
- Totaux de l'année en tête de la page des charges [E] (voir S95).
- Trésorerie de la société : banque, caisses, cartes, sorties prévues [E].
- Impôts et taxes : IS estimé, acomptes, CFE, CVAE (EF-M08-08, EF-M08-10, EF-M08-13) [E].
- Rémunérations : brut, cotisations, coût ; associés et dividendes ; prévisionnel et simulations (M21) [B, E].
- Accès aux finances réservé au propriétaire et à l'administrateur de tous les magasins [E] (voir S81).

### `.claude/rules/tableau-de-bord.md`

- Aujourd'hui du magasin : ventes, encaissé par mode, panier moyen, état des caisses [E] (voir S93).
- Écart avec la période précédente sur le chiffre d'affaires ; dernières ventes ; stock à surveiller ; raccourcis selon les droits [E] (voir S153).
- Filtres d'urgence de l'À faire : Tout, Urgent, En attente, Pour information [E] (voir S153).
- Graphique du magasin en barres ou en lignes [E].
- Tableau de bord comptable de la société : trésorerie, créances, dettes, chiffre d'affaires et année précédente (E-M18-04, EF-M18-08) [E].

### `.claude/rules/ecrans.md`

- Palette Ctrl K [F] (voir S108) ; bulles d'information [F] (voir S104) ; version des règles et écran Veille et mises à jour [E, F] (voir S106).
- Listes du magasin en cartes sur téléphone [F] (voir S102) ; utilisation complète au clavier, WCAG 2.1 AA [F] (voir S107).
- Photo d'une pièce depuis le téléphone, recadrée, sur plusieurs pages [F] (voir S160).

### `.claude/rules/emails-audit-fichiers.md`

- Adresse e-mail de collecte par dossier [F] (voir S115).
- Lecture des pièces par OCR, la pièce et la proposition côte à côte [F] (voir S113, S116).
- Exports XLSX des éditions et des listes [F] (voir S112).
- Journal des échanges de chaque interface, rejoué sans doublon ; consultations tracées des données des salariés et des foyers fiscaux [F] (voir S111).
- Journal des dossiers pour les comptes du cabinet [F] (voir S110).

### `.claude/rules/outillage.md`

- API publique REST, webhooks, OAuth 2.0 [F] (voir S116).
- Hébergement en France ou dans l'Union, chiffrement, sauvegardes, objectifs de reprise [F] (voir S117).
- Réversibilité du cabinet : export complet en 30 jours et attestation [F] (voir S11).

## 9. Tableau de contrôle

| Numéro | Catégorie | Sujet |
| --- | --- | --- |
| CAB-01 | T2 | S70 · Le cabinet et l'expert-comptable déclaré hors des magasins, selon huit cases |
| CAB-02 | T2 | S70 · Le cabinet et l'expert-comptable déclaré hors des magasins, selon huit cases |
| CAB-03 | T2 | S70 · Le cabinet et l'expert-comptable déclaré hors des magasins, selon huit cases |
| CAB-04 | T2 | S71 · Des dossiers pour des clients qui ne sont pas sur PILIQI |
| CAB-05 | T2 | S72 · Ce que choisit le client invité |
| CAB-06 | T1 | S121 · Pas de migration de reprise |
| CAB-07 | T1 | S120 · Semis et tests sur la machine |
| CAB-08 | T1 | S122 · La liste fermée des unicités |
| CAB-09 | T1 | S123 · Les fournisseurs sont de la société |
| CAB-10 | T1 | S126 · Un SIREN déjà inscrit ne se révèle pas à la création d'un dossier |
| CAB-11 | T1 | S127 · Une société non reliée ne voit pas le cabinet qui tient son dossier |
| CAB-12 | T1 | S128 · L'écran « Cabinet comptable » du client ne montre que l'équipe du dossier |
| CAB-13 | T2 | S70 · Le cabinet et l'expert-comptable déclaré hors des magasins, selon huit cases |
| CAB-14 | T2 | S70 · Le cabinet et l'expert-comptable déclaré hors des magasins, selon huit cases |
| CAB-15 | T5 | Q3 · Le cabinet et l'expert-comptable déclaré voient-ils encore les graphiques de leur client ? |
| CAB-16 | T5 | Q2 · Comment s'organise l'équipe d'un cabinet ? |
| CAB-17 | T5 | Q2 · Comment s'organise l'équipe d'un cabinet ? |
| CAB-18 | T5 | Q2 · Comment s'organise l'équipe d'un cabinet ? |
| CAB-19 | T5 | Q2 · Comment s'organise l'équipe d'un cabinet ? |
| CAB-20 | T1 | S129 · Qui décide du lien avec le cabinet, côté client |
| CAB-21 | T6 | S40 · Où vit la production du cabinet, et ce qui reste à la fin du lien |
| CAB-22 | T1 | S126 · Un SIREN déjà inscrit ne se révèle pas à la création d'un dossier |
| CAB-23 | T1 | S130 · Le livre de police vu par le cabinet |
| CAB-24 | T2 | S79 · La double authentification |
| CAB-25 | T1 | S131 · La case des charges du cabinet et RG-M18-07 |
| CAB-26 | T1 | S132 · Où se rangent les invitations dans le menu du cabinet |
| CAB-27 | T3 | S11 · Départ d'un cabinet ou d'une société : réversibilité et conservation |
| CAB-28 | T2 | S73 · Deux jeux d'autorisations du client |
| CAB-29 | T5 | Q2 · Comment s'organise l'équipe d'un cabinet ? |
| CAB-30 | T5 | Q2 · Comment s'organise l'équipe d'un cabinet ? |
| CAB-31 | T6 | S42 · Une invitation ouverte par cabinet et par SIREN |
| CAB-32 | T2 | S74 · Coordonnées saisies par le cabinet et registres |
| CAB-33 | T2 | S75 · Un cabinet pas encore vérifié et ses dossiers non liés |
| CAB-34 | T6 | S43 · Un dossier au SIREN d'un cabinet |
| CAB-35 | T2 | S76 · L'export comptable de l'étape 5 |
| CAB-36 | T6 | S41 · Portée des tables « Lien et magasin » |
| CAB-37 | T2 | S77 · La page de l'expert-comptable déclaré est en lecture |
| CAB-38 | T3 | S12 · Le journal des événements techniques (JET) d'un magasin et le cabinet |
| CAB-39 | T5 | Q2 · Comment s'organise l'équipe d'un cabinet ? |
| CAB-40 | T2 | S78 · Qui répond aux questions du cabinet |
| CAB-41 | T5 | Q1 · Une société sans magasin : que fait-elle dans PILIQI, et peut-elle facturer ? |
| CPT-01 | T5 | Q1 · Une société sans magasin : que fait-elle dans PILIQI, et peut-elle facturer ? |
| CPT-02 | T5 | Q1 · Une société sans magasin : que fait-elle dans PILIQI, et peut-elle facturer ? |
| CPT-03 | T5 | Q1 · Une société sans magasin : que fait-elle dans PILIQI, et peut-elle facturer ? |
| CPT-04 | T5 | Q1 · Une société sans magasin : que fait-elle dans PILIQI, et peut-elle facturer ? |
| CPT-05 | T2 | S72 · Ce que choisit le client invité |
| CPT-06 | T2 | S72 · Ce que choisit le client invité |
| CPT-07 | T6 | S44 · L'adresse de l'invitation est déjà celle d'un propriétaire |
| CPT-08 | T2 | S81 · Finances, TVA et « Mon cabinet » par la portée |
| CPT-09 | T1 | S133 · Les droits viennent des cases, pas du rôle |
| CPT-10 | T2 | S82 · Le vendeur dépose ses propres notes de frais |
| CPT-11 | T1 | S133 · Les droits viennent des cases, pas du rôle |
| CPT-12 | T1 | S133 · Les droits viennent des cases, pas du rôle |
| CPT-13 | T1 | S134 · L'observateur manque au cahier et aux rôles de la société |
| CPT-14 | T1 | S129 · Qui décide du lien avec le cabinet, côté client |
| CPT-15 | T2 | S80 · Accord du propriétaire sur chaque CA3 préparée par le cabinet |
| CPT-16 | T2 | S83 · Le livre de police : qui choisit les vendeurs autorisés |
| CPT-17 | T5 | Q2 · Comment s'organise l'équipe d'un cabinet ? |
| CPT-18 | T5 | Q2 · Comment s'organise l'équipe d'un cabinet ? |
| CPT-19 | T2 | S79 · La double authentification |
| CPT-20 | T2 | S84 · Paie et foyer fiscal du dirigeant |
| CPT-21 | T1 | S124 · Fournisseurs dans la maquette |
| CPT-22 | T1 | S124 · Fournisseurs dans la maquette |
| CPT-23 | T1 | S135 · Le type d'activité sur la page « La société » du magasin |
| CPT-24 | T4 | S30 · Les étapes, les comptes et les bases modèles de l'ancienne démonstration |
| CPT-25 | T1 | S136 · Le message à la création d'un compte |
| CPT-26 | T1 | S137 · Le journal d'audit reste au propriétaire |
| CPT-27 | T1 | S138 · Une seule page Comptes |
| CPT-28 | T4 | S30 · Les étapes, les comptes et les bases modèles de l'ancienne démonstration |
| CPT-29 | T1 | S120 · Semis et tests sur la machine |
| CPT-30 | T1 | S139 · Écrans de PILIQI que la maquette ne montre pas |
| VEN-01 | T1 | S140 · Le calcul de la TVA des ventes |
| VEN-02 | T1 | S140 · Le calcul de la TVA des ventes |
| VEN-03 | T1 | S140 · Le calcul de la TVA des ventes |
| VEN-04 | T1 | S140 · Le calcul de la TVA des ventes |
| VEN-05 | T1 | S140 · Le calcul de la TVA des ventes |
| VEN-06 | T3 | S13 · Taux de TVA par territoire |
| VEN-07 | T3 | S10 · TVA sur la marge des biens d'occasion : taux, base, facture, totaux, globalisation |
| VEN-08 | T3 | S10 · TVA sur la marge des biens d'occasion : taux, base, facture, totaux, globalisation |
| VEN-09 | T3 | S10 · TVA sur la marge des biens d'occasion : taux, base, facture, totaux, globalisation |
| VEN-10 | T3 | S10 · TVA sur la marge des biens d'occasion : taux, base, facture, totaux, globalisation |
| VEN-11 | T3 | S14 · Les articles du CIBS dans les mentions et les aides |
| VEN-12 | T3 | S15 · Fin du régime simplifié et exercice décalé |
| VEN-13 | T3 | S16 · Rythme de la CA3 : seuils, passage d'office, arrondi à l'euro |
| VEN-14 | T1 | S141 · Un ticket Z chaque jour, dimanche compris |
| VEN-15 | T1 | S142 · Le contenu d'une clôture |
| VEN-16 | T3 | S17 · Caisse « certifiée » ou attestation de l'éditeur |
| VEN-17 | T1 | S143 · Le journal des événements de la caisse |
| VEN-18 | T1 | S144 · E-reporting : état réel et calcul |
| VEN-19 | T2 | S90 · SUPER PDP et les autres plateformes |
| VEN-20 | T1 | S144 · E-reporting : état réel et calcul |
| VEN-21 | T2 | S91 · Facture électronique reçue : totaux de la facture |
| VEN-22 | T6 | S45 · TVA sur les encaissements : une seule base |
| VEN-23 | T1 | S145 · « Émettre et encaisser » |
| VEN-24 | T1 | S146 · Nature de l'opération et mentions du PDF |
| VEN-25 | T5 | Q1 · Une société sans magasin : que fait-elle dans PILIQI, et peut-elle facturer ? |
| VEN-26 | T1 | S133 · Les droits viennent des cases, pas du rôle |
| VEN-27 | T1 | S147 · Fonctions de vente absentes de la maquette |
| VEN-28 | T1 | S147 · Fonctions de vente absentes de la maquette |
| VEN-29 | T1 | S147 · Fonctions de vente absentes de la maquette |
| VEN-30 | T3 | S20 · Acomptes reçus avant la facture |
| VEN-31 | T1 | S147 · Fonctions de vente absentes de la maquette |
| ACH-01 | T2 | S85 · Le livre de police, source de produits et d'achats |
| ACH-02 | T1 | S148 · Produits : naissance, fiche, archivage, barème |
| ACH-03 | T1 | S148 · Produits : naissance, fiche, archivage, barème |
| ACH-04 | T1 | S148 · Produits : naissance, fiche, archivage, barème |
| ACH-05 | T2 | S86 · Le vendeur qui inscrit un rachat |
| ACH-06 | T1 | S123 · Les fournisseurs sont de la société |
| ACH-07 | T1 | S124 · Fournisseurs dans la maquette |
| ACH-08 | T1 | S124 · Fournisseurs dans la maquette |
| ACH-09 | T1 | S124 · Fournisseurs dans la maquette |
| ACH-10 | T1 | S124 · Fournisseurs dans la maquette |
| ACH-11 | T6 | S46 · Le droit de voir avec celui de modifier ou de créer |
| ACH-12 | T1 | S124 · Fournisseurs dans la maquette |
| ACH-13 | T1 | S149 · Les montants d'un achat sont ceux de la facture du fournisseur |
| ACH-14 | T1 | S149 · Les montants d'un achat sont ceux de la facture du fournisseur |
| ACH-15 | T2 | S85 · Le livre de police, source de produits et d'achats |
| ACH-16 | T2 | S85 · Le livre de police, source de produits et d'achats |
| ACH-17 | T2 | S85 · Le livre de police, source de produits et d'achats |
| ACH-18 | T2 | S85 · Le livre de police, source de produits et d'achats |
| ACH-19 | T1 | S149 · Les montants d'un achat sont ceux de la facture du fournisseur |
| ACH-20 | T1 | S150 · Avoir fournisseur sur un lot, modification d'un achat validé |
| ACH-21 | T6 | S47 · Corriger le prix ou l'objet d'un rachat |
| ACH-22 | T1 | S151 · Prix des rachats en centimes entiers |
| ACH-23 | T6 | S48 · Le lien entre rachat et achat |
| ACH-24 | T1 | S152 · Un même IMEI |
| ACH-25 | T3 | S21 · Rachat sans pièce d'identité |
| ACH-26 | T3 | S22 · Effacer l'identité du vendeur au bout de dix ans |
| ACH-27 | T1 | S130 · Le livre de police vu par le cabinet |
| ACH-28 | T2 | S70 · Le cabinet et l'expert-comptable déclaré hors des magasins, selon huit cases |
| ACH-29 | T2 | S87 · Quelles sociétés tiennent un livre |
| ACH-30 | T5 | Q4 · Un rachat payé en espèces sort-il de la caisse ? |
| ACH-31 | T3 | S10 · TVA sur la marge des biens d'occasion : taux, base, facture, totaux, globalisation |
| ACH-32 | T3 | S10 · TVA sur la marge des biens d'occasion : taux, base, facture, totaux, globalisation |
| ACH-33 | T3 | S10 · TVA sur la marge des biens d'occasion : taux, base, facture, totaux, globalisation |
| ACH-34 | T6 | S49 · Le registre des objets |
| ACH-35 | T3 | S23 · Dépôt-vente |
| ACH-36 | T6 | S50 · Objets d'occasion déjà en stock à l'ouverture |
| ACH-37 | T2 | S88 · Objet d'occasion acheté à un commerçant |
| ACH-38 | T6 | S51 · La référence d'un objet d'occasion |
| ACH-39 | T1 | S148 · Produits : naissance, fiche, archivage, barème |
| ACH-40 | T1 | S148 · Produits : naissance, fiche, archivage, barème |
| ACH-41 | T2 | S89 · Un service ne s'archive pas |
| ACH-42 | T1 | S148 · Produits : naissance, fiche, archivage, barème |
| ACH-43 | T6 | S52 · L'étape 14 se partage |
| ACH-44 | T3 | S24 · Partage du prix d'un lot entre ses objets |
| ACH-45 | T3 | S25 · Plafond des espèces d'un lot inscrit en plusieurs fois |
| ACH-46 | T1 | S150 · Avoir fournisseur sur un lot, modification d'un achat validé |
| FIN-01 | T1 | S153 · Le tableau de bord du magasin garde tout |
| FIN-02 | T1 | S133 · Les droits viennent des cases, pas du rôle |
| FIN-03 | T5 | Q3 · Le cabinet et l'expert-comptable déclaré voient-ils encore les graphiques de leur client ? |
| FIN-04 | T5 | Q3 · Le cabinet et l'expert-comptable déclaré voient-ils encore les graphiques de leur client ? |
| FIN-05 | T1 | S153 · Le tableau de bord du magasin garde tout |
| FIN-06 | T1 | S153 · Le tableau de bord du magasin garde tout |
| FIN-07 | T1 | S153 · Le tableau de bord du magasin garde tout |
| FIN-08 | T2 | S93 · « Aujourd'hui » met le TTC en premier |
| FIN-09 | T2 | S92 · Des compteurs dans les listes |
| FIN-10 | T2 | S82 · Le vendeur dépose ses propres notes de frais |
| FIN-11 | T1 | S133 · Les droits viennent des cases, pas du rôle |
| FIN-12 | T1 | S154 · Les charges : niveau, types, suppression |
| FIN-13 | T1 | S154 · Les charges : niveau, types, suppression |
| FIN-14 | T2 | S94 · Corriger une charge validée |
| FIN-15 | T2 | S95 · La page des charges |
| FIN-16 | T2 | S96 · Activité exonérée de TVA, dossier en BNC |
| FIN-17 | T1 | S131 · La case des charges du cabinet et RG-M18-07 |
| FIN-18 | T1 | S154 · Les charges : niveau, types, suppression |
| FIN-19 | T3 | S18 · TVA non récupérable sur les charges |
| FIN-20 | T2 | S81 · Finances, TVA et « Mon cabinet » par la portée |
| FIN-21 | T1 | S155 · La phrase sur la TVA pour un responsable |
| FIN-22 | T2 | S97 · Le bloc du crédit de TVA sur la page TVA |
| FIN-23 | T2 | S98 · Une seule source pour la TVA d'une période |
| FIN-24 | T1 | S156 · Des calculs de la maquette recalculent la TVA d'un total |
| FIN-25 | T2 | S99 · Ligne 22 de la CA3 et crédit de départ |
| FIN-26 | T5 | Q5 · La TVA de la période où la société arrive dans PILIQI |
| FIN-27 | T3 | S19 · TVA des prestations de services : exigible à l'encaissement |
| FIN-28 | T3 | S16 · Rythme de la CA3 : seuils, passage d'office, arrondi à l'euro |
| FIN-29 | T2 | S100 · Remboursement d'un crédit de TVA |
| FIN-30 | T2 | S80 · Accord du propriétaire sur chaque CA3 préparée par le cabinet |
| FIN-31 | T3 | S15 · Fin du régime simplifié et exercice décalé |
| FIN-32 | T3 | S16 · Rythme de la CA3 : seuils, passage d'office, arrondi à l'euro |
| FIN-33 | T2 | S101 · Un régime de TVA daté |
| ECR-01 | T1 | S120 · Semis et tests sur la machine |
| ECR-02 | T1 | S120 · Semis et tests sur la machine |
| ECR-03 | T6 | S53 · PHPUnit ou Pest |
| ECR-04 | T1 | S121 · Pas de migration de reprise |
| ECR-05 | T1 | S123 · Les fournisseurs sont de la société |
| ECR-06 | T1 | S124 · Fournisseurs dans la maquette |
| ECR-07 | T1 | S125 · Quelle source prime |
| ECR-08 | T1 | S157 · Le style vient de la maquette, polices comprises |
| ECR-09 | T6 | S54 · Quelle version des écrans coder |
| ECR-10 | T6 | S55 · Le gris des écrans |
| ECR-11 | T1 | S157 · Le style vient de la maquette, polices comprises |
| ECR-12 | T6 | S56 · Les feuilles de style |
| ECR-13 | T2 | S92 · Des compteurs dans les listes |
| ECR-14 | T1 | S158 · Pas de puce dans le menu |
| ECR-15 | T1 | S159 · Après l'enregistrement, la liste |
| ECR-16 | T2 | S102 · Sur téléphone, des cartes |
| ECR-17 | T1 | S160 · L'application Piliqi est le site sur téléphone |
| ECR-18 | T2 | S79 · La double authentification |
| ECR-19 | T1 | S139 · Écrans de PILIQI que la maquette ne montre pas |
| ECR-20 | T2 | S103 · La cloche marque lue la notification ouverte |
| ECR-21 | T6 | S57 · Filtrer, trier, chercher, paginer |
| ECR-22 | T2 | S104 · Les bulles d'information |
| ECR-23 | T2 | S105 · La page Accès refusé |
| ECR-24 | T2 | S106 · La version des règles affichée |
| ECR-25 | T2 | S107 · Clavier, chiffres alignés, états, confirmations |
| ECR-26 | T6 | S58 · Les navigateurs des tests |
| ECR-27 | T2 | S108 · La palette Ctrl K |
| ECR-28 | T1 | S161 · Durée de conservation affichée |
| ECR-29 | T2 | S109 · L'adresse IP des actions sensibles |
| ECR-30 | T2 | S110 · Qui lit quel journal d'audit |
| ECR-31 | T2 | S111 · De nouvelles entrées d'audit |
| ECR-32 | T1 | S162 · Exports CSV : trace et désamorçage |
| ECR-33 | T1 | S133 · Les droits viennent des cases, pas du rôle |
| ECR-34 | T6 | S59 · Le ZIP du mois depuis « Ventes et achats » |
| ECR-35 | T1 | S162 · Exports CSV : trace et désamorçage |
| ECR-36 | T2 | S112 · Des exports XLSX |
| ECR-37 | T6 | S60 · Le format HEIC |
| ECR-38 | T2 | S113 · Une pièce reçue affichée dans la page |
| ECR-39 | T3 | S26 · Garder l'original d'une pièce reçue |
| ECR-40 | T2 | S114 · De nouvelles sortes de pièces reçues |
| ECR-41 | T2 | S115 · E-mails du cabinet et adresse de collecte |
| ECR-42 | T2 | S116 · Les services extérieurs du cahier |
| ECR-43 | T3 | S11 · Départ d'un cabinet ou d'une société : réversibilité et conservation |
| ECR-44 | T2 | S117 · Hébergement, chiffrement, sauvegardes |
| ECR-45 | T1 | S163 · La messagerie : qui voit les fils d'un dossier |
| ECR-46 | T2 | S118 · Les outils de la maquette |
| ECR-47 | T6 | S61 · Quantités entières et heures |
| ECR-48 | T1 | S139 · Écrans de PILIQI que la maquette ne montre pas |
