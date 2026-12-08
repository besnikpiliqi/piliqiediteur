# Audit « aucune décision ne se perd » : notes de pilotage contre règles et cahier

Date : 08/12/2026. Lu : notes de pilotage (`decisions-editeur.md`, `decisions-maquettes-22-11.md`, `decisions/`, `a-trancher/` dont le relevé maître `onglets23/releve-voix.json`, `REPRISE-2026-11-23.md`, `nouveau-piliqi/`) contre `.claude/rules/*.md`, `CLAUDE.md`, `.claude/feuille-de-route.md` et `cahier/1` à `cahier/7` de la maquette. Aucun code PHP lu, aucun fichier modifié hors du dossier de l'audit, ni commit ni push.

## 1. Bilan chiffré

Unité de compte : les 680 décisions et réponses du relevé maître (242 décisions V1-V243, 438 questions-réponses Q1-Q438), qui reprend toutes les notes jusqu'au 12/11/2026 ; les notes postérieures sont traitées à part (section 5).

| Classement | Nombre |
|---|---|
| Décisions examinées | 680 |
| Reprises (même contenu retrouvé) | 528 |
| dont emplacement vérifié par lecture ou sondage (V) | 134 |
| dont emplacement probable, recherche automatique à forte couverture (P) | 283 |
| dont non confirmées par la recherche automatique (?), à contrôler par sondage | 111 |
| Remplacées par une décision plus récente | 117 (dont 83 déjà marquées « remplacée » au relevé, 34 vérifiées ici) |
| Absentes, métier ou produit | 17 décisions, en 10 points G1 à G10 (section 2.1) |
| Absentes, organisation du travail de Claude | 15 décisions (section 2.2) |
| Contredites | 3 décisions en 2 points (section 2.3) |

Limites : les 111 reprises « ? » n'ont pas été retrouvées mot pour mot ; ce sont surtout des questions du relevé dont la décision est une paraphrase, des décisions de méthode ou d'écran, mais elles n'ont pas toutes été relues une à une (liste en section 4). Chaque absence des sections 2.1 et 2.2 a été cherchée deux fois, avec des mots différents (synonymes, vocabulaire « magasin »). Le classement « remplacée par la maquette » pour une décision d'écran suppose la règle « écran conçu dans la maquette, image acceptée » (`CLAUDE.md` point 8, `ecrans.md:17`) ; la maquette elle-même n'a pas été relue écran par écran. Les décisions de Claude sous D76 (« tu tranches toi-même ») ne sont pas des décisions de l'éditeur.

## 2. Décisions absentes et contredites

### 2.1 Absentes : métier ou produit (perte réelle)

| Point | Décision | Source et date | Ce qui est trouvé | Texte proposé | Fichier cible |
|---|---|---|---|---|---|
| G1 | Ticket transformé en facture en un clic (avoir d'annulation automatique, facture payée par l'avoir, client comptoir sans solde) (V124, V211, Q176) | `decisions/reponses-complements-14-20.md` points 14 et 15 (11/10/2026) ; `decisions/client-comptoir-01-11.md` §4, réponse 1a (01/11/2026) ; 01/11/2026/11/10/2026 | Aucun résultat pour « transformer en facture » d'un ticket ni pour « avoir d'annulation » dans les règles ni dans `cahier/1`, `/2`, `/3`, `/4`, `/5` ; seule trace, `documents-de-vente.md:24` (« Une facture qui remplace un ticket prendra la date du ticket »). | Un ticket entièrement payé se transforme en facture en un seul geste, retrouvé par son numéro, en saisissant seulement les coordonnées du client ; PILIQI crée dans le même geste, de façon atomique et signée, l'avoir d'annulation total lié au ticket, que le client ne reçoit jamais, et la facture, payée en totalité par cet avoir (« Payé par l'avoir n° AV-… (annulation du ticket n° TK-…) »), à la date du ticket. Le client comptoir n'a jamais de solde d'avoir. | `documents-de-vente.md` (après « Transformation d'un devis accepté ») et `paiements-et-avoirs.md` ; cahier/1 et cahier/2 si la maquette garde le bouton |
| G2 | Paiement en ligne à distance : carte (Apple Pay, Google Pay), banque, PayPal ; le devis accepté se paie en ligne (V219, V220) | `releve-voix.json` V219, V220 (02/11/2026) ; 02/11/2026 | Seule trace : `.claude/feuille-de-route.md:26` (« paiement en ligne », étape 11) et `cahier/5-plan-de-construction.md:2097-2102` (couche d'intégrations), sans modes ni règles. | Pas de paiement électronique sur place. À distance, le client paie par carte bancaire (Apple Pay et Google Pay compris), par sa banque ou par PayPal, l'argent allant directement à l'établissement, jamais à l'éditeur ; il peut payer en ligne le devis qu'il accepte. Les règles (qui émet la facture, acompte, remboursements, frais) sont soumises à l'éditeur avant le code de l'étape 11. | `paiements-et-avoirs.md` ; cahier/1 (intégrations) |
| G3 | PILIQI ne vend jamais de cartes cadeaux (Q185) | `releve-voix.json` Q185 (12/10/2026, choix c) ; 12/10/2026 | Aucun résultat pour « carte cadeau » ni « bon d'achat » ; `achats-et-stock.md:103` (« ne vend jamais au nom du déposant ») est une autre règle. | PILIQI ne vend ni carte cadeau ni bon d'achat ; le seul bon est le bon d'avoir d'un retour. | `catalogue.md` |
| G4 | Preuve d'exonération erronée : annulée par une entrée tracée ; « Établie par » obligatoire ; les deux documents de transport d'une livraison intracommunautaire viennent de deux parties (Q172) | `decisions/reponses-complements-14-20.md` (11/10/2026) ; `releve-voix.json` Q172 ; 11/10/2026 | `territoires-et-ventes-hors-de-france.md:65-68` dit qui note les preuves, pas comment une preuve erronée s'annule ; aucun résultat pour « Établie par » ni pour l'annulation d'une preuve. | Une preuve d'exonération erronée s'annule par une entrée tracée (auteur, date, motif), sans rien effacer ; « Établie par » est obligatoire ; les deux documents de transport d'une livraison intracommunautaire viennent de deux parties différentes. | `territoires-et-ventes-hors-de-france.md` ; cahier/2 (table des preuves) |
| G5 | Faux ticket Z écrit directement dans la base : la procédure de l'éditeur le retire sur pièces, journalisée, puis PILIQI produit le vrai ticket Z (Q373) | `releve-voix.json` Q373 (09/11/2026) ; `audits-externes/decision-aud.md` §4 ; 09/11/2026 | `caisse-et-clotures.md:44` : un ticket Z ne se modifie ni ne se supprime, sans exception pour la procédure de l'éditeur ; aucun résultat pour « faux ticket Z ». | La procédure de l'éditeur retire, sur pièces, un faux ticket Z écrit hors de PILIQI, en l'inscrivant au journal d'audit et au journal des événements de l'établissement ; PILIQI produit ensuite le vrai ticket Z de la journée. | `caisse-et-clotures.md` ; cahier/2 (ticket Z) et cahier/6 |
| G6 | Achats hors de France : importation validée avant la déclaration en douane (coût provisoire, liste « Dédouanement à compléter »), frais de transport et de douane dans le coût du stock, taux de change saisi avec sa source, achats de marchandises de l'Union et importations d'une société en franchise (Q186, Q188, Q190, Q192) | `releve-voix.json` Q186, Q188, Q190, Q192 (12/10/2026) ; 12/10/2026 | Seules traces : `charges-et-tva.md:30,61-62` (autoliquidation d'un fournisseur hors de France) et `prix-et-tva.md:165` (achat importé d'une facture électronique) ; aucun résultat pour « Dédouanement », « taux de change », « frais de transport », « importation » (achats). | Une importation se valide avant la déclaration en douane, avec un coût provisoire et la liste « Dédouanement à compléter » ; le coût se corrige à la saisie de la déclaration, sauf après un avoir fournisseur. Les frais de transport et de douane entrent dans le coût du stock, répartis selon la valeur des articles. Le taux de change d'une facture en monnaie étrangère se saisit sur la facture avec sa source (celui de la déclaration en douane pour une importation). | `achats-et-stock.md` et `prix-et-tva.md` ; cahier/2 (tables des achats) |
| G7 | SUPER PDP : la facture est convertie en Factur-X par SUPER PDP (ni signature ni dépôt au PPF) ; un client professionnel non établi en France suit le circuit des opérations internationales (b2bint_invoices) (Q428, Q432) | `releve-voix.json` Q428, Q432 (12/11/2026) ; 12/11/2026 | `facture-electronique.md` et `.claude/feuille-de-route.md:17` décrivent la transmission, mais ni la conversion Factur-X par SUPER PDP ni le circuit b2bint (aucun résultat). | PILIQI fait convertir la facture (en_invoice) en Factur-X par SUPER PDP, envoie ce fichier puis lit le rapport de validation, sans signature ni dépôt au PPF ; pour un client professionnel non établi en France, PILIQI suit l'e-reporting des opérations internationales entre professionnels (b2bint_invoices), non la facture électronique. | `facture-electronique.md` ; cahier/2 (transmissions) |
| G8 | Aucune date passée dans les champs de date (échéance, validité…) ; la date de réception d'un paiement est la seule exception (V77) | `releve-voix.json` V77 (05/10/2026) ; la part « date de paiement » est remplacée par la décision du 28/11/2026 (`paiements-et-avoirs.md:20`) ; 05/10/2026 | Aucun résultat pour une règle de date passée dans `ecrans.md` ni ailleurs, hors la règle des paiements. | Un champ d'échéance ou de validité n'accepte aucune date passée ; seule la date de réception d'un paiement peut être passée (voir « Paiements et avoirs »). | `ecrans.md` (à confirmer par l'éditeur) |
| G9 | Avoir fournisseur rattaché à une charge : TVA recalculée par différence de cumul, compté en négatif dans son mois, charge d'origine inchangée (Q203) | `releve-voix.json` Q203 (12/10/2026) ; 12/10/2026 | Aucun résultat pour un avoir rattaché à une charge dans `charges-et-tva.md` ni dans le cahier (les avoirs fournisseur d'achat sont dans `achats-et-stock.md:24`). | Un avoir fournisseur se rattache à la charge qu'il corrige : sa TVA se recalcule par différence de cumul et il compte en négatif dans son mois de TVA, la charge d'origine ne changeant pas. | `charges-et-tva.md` |
| G10 | Retour après un bordereau de détaxe noté : l'émission de l'avoir avertit d'annuler ou de rectifier le bordereau dans PABLO, et le ticket l'indique tant que ce n'est pas noté (Q174) | `releve-voix.json` Q174 (11/10/2026) ; 11/10/2026 | `paiements-et-avoirs.md:37` traite le remboursement de la TVA au voyageur, pas cet avertissement ; aucun résultat pour « PABLO ». | À l'émission d'un avoir sur un ticket dont un bordereau de détaxe a été noté, un avertissement rappelle d'annuler ou de rectifier le bordereau dans PABLO ; le ticket l'indique jusqu'à ce que ce soit noté. | `territoires-et-ventes-hors-de-france.md` (détaxe) |

### 2.2 Absentes : organisation du travail de Claude (abandon voulu ou perte, à trancher)

Ces règles de méthode ne sont plus dans `CLAUDE.md` depuis sa réécriture du 06/12/2026 (« la décision seule, sans l'historique ») ; l'abandon peut être voulu, mais aucune décision de l'éditeur ne le dit. Fichier cible si elles sont gardées : `CLAUDE.md` (protocole de rigueur) ou `outillage.md`.

| Id | Date | Source | Décision (relevé) | Texte proposé |
|---|---|---|---|---|
| V13 | 02/10/2026 | historique/messages-editeur.md, message 1 (§ 45); historique/DIRECTIVES.md:103 | Treize questions avant de dire qu'une fonctionnalité est finie | Chaque fonctionnalité est vérifiée sur treize points (tenant, isolation, droits, données sensibles, transaction, concurrence, index, file, journal d'audit, API, tests multi-sociétés, évolution) avant d'être finie. |
| V16 | 02/10/2026 | historique/messages-editeur.md, message 1 (§ 20, 21, 23, 27, 28, 33 à 36); historique/DIRECTIVES.md:225 | Principes de sécurité du cahier de départ | Aucun secret dans le code ni dans les journaux ; l'éditeur n'accède aux données qu'explicitement et avec trace. |
| V25 | 03/10/2026 | historique/messages-editeur.md, message 8; historique/messages-editeur.md, message 11 | Faire mieux que ce que vous demandez, et parfaitement | Claude fait mieux que ce qui est demandé et dit à l'éditeur quand il se trompe (droit, technique). |
| V74 | 05/10/2026 | historique/messages-editeur.md, message 69; historique/messages-editeur.md, message 70 | Une explication ne remplace jamais un test | Une explication ne remplace jamais un test : Claude cherche le chemin testable (concurrence sous PostgreSQL, appel direct, faux service). |
| V83 | 05/10/2026 | historique/messages-editeur.md, message 80; historique/messages-editeur.md, messages 80 et 97 | Corriger à la source, pour toujours et partout | Un défaut se corrige à sa source, pour toujours et partout où il existe ; le compte rendu dit où. |
| V118 | 09/10/2026 | historique/messages-editeur.md, messages 153 et 154; historique/DIRECTIVES.md:84 | Quand vous dites d'arrêter, tout s'arrête jusqu'à votre ordre de reprise | Un ordre d'arrêt de l'éditeur tient jusqu'à son ordre de reprise ; aucune course ne se relance entre les deux. |
| V131 | 11/10/2026 | historique/messages-editeur.md, message 173; historique/DIRECTIVES.md:547 | Pas de formulation ambiguë dans mes questions | Claude n'emploie aucune formulation ambiguë dans ses questions et précise la situation visée. |
| V184 | 24/10/2026 | historique/messages-editeur.md, message 234; historique/HISTORIQUE.md:164 | Le travail d'une autre session se supprime | Le travail d'une autre session s'annule par un « git revert », jamais par une poussée forcée. |
| V189 | 26/10/2026 | historique/messages-editeur.md, message 275; historique/DIRECTIVES.md:290 | Aucune action manuelle à retenir pour la production | Tout ce qui doit être fait au déploiement est automatisé ou fait échouer le déploiement de façon visible. |
| V192 | 26/10/2026 | historique/messages-editeur.md, message 280; historique/messages-editeur.md, message 283 | La fiche relue à froid par un agent neuf après chaque lot | Après chaque lot, un agent neuf relit la fiche de reprise à froid. |
| V205 | 01/11/2026 | historique/messages-editeur.md, message 327; courriels/decision-mailtrap.md:5 | Mailtrap pour vérifier que les e-mails partent vraiment | Les e-mails se vérifient avec une vraie boîte de test (Mailtrap), sans identifiant dans le dépôt ni dans la conversation. |
| V206 | 01/11/2026 | historique/messages-editeur.md, message 327; courriels/decision-mailtrap.md:5 | Tests réels des e-mails de temps en temps, pas à chaque fois | Les tests réels d'e-mails se font de temps en temps, pas à chaque fois. |
| V224 | 03/11/2026 | pilotage-reprise/notes/historique/messages-editeur.md, message 58; historique/DIRECTIVES.md:354 | Toujours vous dire ce que vous devez faire à la main sur votre PC | Chaque compte rendu se termine par « À faire sur votre PC » : les commandes dans l'ordre et chaque réglage du fichier d'environnement à changer, jamais une valeur secrète. |
| V229 | 08/11/2026 | pilotage-reprise/notes/historique/messages-editeur.md, message 105; audits-externes/decision-aud.md:3 | Lire et traiter toutes les archives d'audit remises | Les archives d'audits externes remises sont lues en entier, chaque constat vérifié sur le code, les constats encore présents corrigés. |
| V238 | 11/11/2026 | historique/DIRECTIVES.md, § 1.4, D61; qualite/decision-statique.md, § 4.2 « Nombre de commits » | Le moins de commits possible dans chaque lot, jusqu'à la fin du logiciel | Un lot fait en général un seul commit, plus celui de la correction des relectures ; un commit de plus seulement quand une règle l'exige. |

### 2.3 Contredites

| Id | Décision de l'éditeur | Règle qui dit autre chose | Texte proposé ou question |
|---|---|---|---|
| Q187 | `releve-voix.json` Q187 (12/10/2026) : saisie à la main de la TVA d'un achat, autorisation dédiée, motif obligatoire, trace au journal d'audit | `prix-et-tva.md` et `CLAUDE.md` (rappel « un achat garde les montants qu'écrit la facture du fournisseur, seule TVA déductible ») : aucune TVA d'achat saisie ou calculée par PILIQI | À soumettre à l'éditeur : abandonner Q187, ou écrire l'exception (« Une TVA d'achat que la facture du fournisseur ne donne pas se saisit à la main avec l'autorisation « Achats : saisir la TVA », un motif obligatoire et une trace au journal d'audit. ») |
| Q191 | `releve-voix.json` Q191 (12/10/2026) : fournisseur de l'Union qui a facturé la TVA de son pays ; la facture se valide, la TVA étrangère est notée « à faire rectifier ou rembourser », la TVA française est calculée quand même, liste « à régulariser » | Même rappel : la TVA déductible d'un achat est celle que porte la facture du fournisseur, PILIQI n'en calcule pas une autre | À soumettre à l'éditeur avec Q187 ; si gardée : « Une facture d'un fournisseur de l'Union qui porte la TVA de son pays se valide, cette TVA étant notée « à faire rectifier ou rembourser » et la facture inscrite dans la liste « à régulariser ». » |
| Q202 | `releve-voix.json` Q202 (12/10/2026) : un établissement fermé par la société enregistre et valide encore ses charges, salaires et parts de charges communes (aucune vente), jamais s'il est suspendu par l'éditeur ni dans une société suspendue, résiliée ou révoquée | `societe-et-etablissements.md:18` : un établissement fermé est en lecture seule, sans aucune écriture de vente ni e-mail ; la règle ne réserve pas les charges | À soumettre à l'éditeur ; si gardée, ajouter à `societe-et-etablissements.md:18` : « Un établissement fermé par la société enregistre et valide encore ses charges, ses salaires et ses parts de charges communes. » |

Remarque (hors décisions de l'éditeur) : le bloc « Laravel Boost » de `CLAUDE.md` dit de ne pas changer les dépendances sans accord et de lancer les tests concernés ; `outillage.md:25` (V227, 07/11/2026) et le protocole point 3 disent le contraire. Le protocole se dit prioritaire ; une phrase de préséance (« Les règles de Laravel Boost cèdent au protocole et à `.claude/rules/`. ») lèverait le doute.

## 3. Décisions remplacées

| Id | Date | Décision | Remplacée par | Source du remplacement |
|---|---|---|---|---|
| V2 | 02/10/2026 | Base de données MySQL 8 pour la production | Remplacée le 10/10 par PostgreSQL (messages 157-158), puis le 08/11 par PostgreSQL seul, aussi en développement et pour les tests (D55). | a-trancher/onglets23/releve-voix.json (V2) |
| V3 | 02/10/2026 | Un utilisateur peut appartenir à plusieurs entreprises | Remplacée le 09/10 (A1) puis par l'architecture société : un compte appartient pour toujours à une seule société, et un membre à un seul magasin (CLAUDE.md, « Comptes et équipe »). | a-trancher/onglets23/releve-voix.json (V3) |
| V4 | 02/10/2026 | Rôles Owner, Admin, Accountant, Employee, Viewer | Remplacée par les rôles de CLAUDE.md (propriétaire, administrateur, responsable, vendeur, observateur) et, pour les comptables, par l'espace des cabinets d'expertise comptable (19/10, msg 230). | a-trancher/onglets23/releve-voix.json (V4) |
| V5 | 02/10/2026 | Proposer l'architecture et attendre votre validation avant le code | Remplacée le 02/10 (msg 8 : « tu fais le code comme tu penses ») puis le 08/10 par le mandat d'autonomie totale (msg 128). | a-trancher/onglets23/releve-voix.json (V5) |
| V6 | 02/10/2026 | Livraison en 17 points et ordre des phases 1 à 8 | Remplacé par la feuille de route de CLAUDE.md (étapes 1 à 15) et la chaîne de lots, chaque lot finissant par un compte rendu en français simple (D48). | a-trancher/onglets23/releve-voix.json (V6) |
| V7 | 02/10/2026 | Statut « cancelled » et action d'annulation d'une facture | Remplacée le 05/10 (msg 76) : une facture émise ne s'annule jamais, elle se corrige par un avoir (CLAUDE.md, « Documents de vente »). | a-trancher/onglets23/releve-voix.json (V7) |
| V8 | 02/10/2026 | Prix de vente saisi HT avec TTC calculé | Remplacée les 04-05/10 (msgs 57, 77 : prix de vente saisi en TTC) puis par la politique d'arrondi unique : toute vente se calcule depuis les prix TTC (CLAUDE.md, « Prix et TVA des ventes »). | a-trancher/onglets23/releve-voix.json (V8) |
| V9 | 02/10/2026 | Une entreprise est un locataire, numérotation par entreprise | Remplacée : chaque magasin est le locataire (02/10, msg 4), puis l'architecture société → magasins (11/10) ; numérotation par magasin avec son code (J1, 09/10 ; CLAUDE.md : FAC-LYON1-2026-000001). | a-trancher/onglets23/releve-voix.json (V9) |
| V19 | 02/10/2026 | Le propriétaire ou ses vendeurs créent les factures | La création des vendeurs par le propriétaire tient ; la vente par le propriétaire est remplacée le 18/10 (série 8, précision 1 : « Il ne vend jamais »). | a-trancher/onglets23/releve-voix.json (V19) |
| V24 | 03/10/2026 | Pas d'espace pour les comptables des magasins | Remplacée le 19/10 (message 230) par l'espace des cabinets d'expertise comptable (CLAUDE.md, « Cabinets d'expertise comptable »), puis complétée le 01/11 par l'expert-comptable que la société déclare elle-même (lot EC2). | a-trancher/onglets23/releve-voix.json (V24) |
| V26 | 03/10/2026 | Devis et factures avec des lignes libres sans produit | Remplacée les 07-08/10 (msgs 106, 109, 110) : une ligne vend un produit existant ou un service du catalogue (CLAUDE.md). | a-trancher/onglets23/releve-voix.json (V26) |
| V45 | 04/10/2026 | Messages d'erreur sans le mot « magasin » | Abandonnée le 26/10/2026 (« Abandonner cette règle ») : un message peut dire « ce magasin » ; la règle voisine (ne rien laisser deviner d'autres magasins ou sociétés) tient. | a-trancher/onglets23/releve-voix.json (V45) |
| V57 | 04/10/2026 | Créer à la caisse un produit sans fournisseur | Remplacée les 07-08/10 (msgs 106, 109, 110) : la main-d'œuvre est un service du catalogue ; un produit naît seulement d'un achat ou d'un inventaire d'ouverture. | a-trancher/onglets23/releve-voix.json (V57) |
| V59 | 04/10/2026 | Le logiciel est à vous seul : dépôt privé | Depot remis en public par l'editeur le 06/12/2026 ; licence proprietaire conservee | REPRISE-2026-11-23.md:229 ; .claude/rules/outillage.md:32 |
| V64 | 04/10/2026 | Écrans plus compacts : colonnes, textes et tailles réduits | Ecrans plus compacts : ecrans de la maquette acceptes | CLAUDE.md:20 ; .claude/rules/ecrans.md:17 |
| V69 | 04/10/2026 | Attendre que toutes les caisses soient fermées pour clôturer | Remplacée le 11/10 par R5 : la clôture du jour ferme d'office les caisses restées ouvertes (« fermée automatiquement ») ; CLAUDE.md, « Caisse et clôtures ». | a-trancher/onglets23/releve-voix.json (V69) |
| V76 | 05/10/2026 | Échéance préremplie à la date du jour | Remplacée le 09/10 (B7) : échéance = date d'émission + délai du client, sinon délai du magasin (30 jours, réglable) ; CLAUDE.md, « Documents de vente ». | a-trancher/onglets23/releve-voix.json (V76) |
| V81 | 05/10/2026 | Calculer HT et TTC chacun de son côté | Remplacée le 17/10 par la politique d'arrondi unique des ventes (CLAUDE.md, « Prix et TVA des ventes ») ; l'idée est revenue le 08/11 (question Q-CALC), puis vous avez gardé la règle actuelle le 09/11 (Q-CALC2, choix a). | a-trancher/onglets23/releve-voix.json (V81) |
| V87 | 06/10/2026 | Au moins mille cas pour tester les calculs | Cas de reference : la maquette ecrit un fichier de cas que les tests de PILIQI rejouent au centime (decision du 07-08/12/2026) ; aucun test ne depend du hasard | CLAUDE.md:~228 (feuille « Le nouveau PILIQI ») ; .claude/rules/outillage.md |
| V91 | 07/10/2026 | Bouton « Ajouter un service » où seul le TTC se saisit | Ecran refait comme la maquette (ecran 071 « Nouveau service ») | cahier/5-plan-de-construction.md:708 ; CLAUDE.md point 8 |
| V92 | 07/10/2026 | Services du magasin proposés en cases à cocher, créés au besoin | Idem : ecran « Nouveau service » de la maquette | cahier/5-plan-de-construction.md:708 |
| V97 | 08/10/2026 | Cases à cocher plutôt que menus déroulants | Choix des widgets d'ecran : ecrans acceptes de la maquette (point 8) | CLAUDE.md:20 ; .claude/rules/ecrans.md:17 |
| V99 | 08/10/2026 | Facture d'achat : lignes saisies dans un formulaire complet, prix HT intouché | Ecran « Nouvelle facture d'achat » de la maquette (073) | cahier/5-plan-de-construction.md:763 |
| V104 | 08/10/2026 | Barème : exemples réels par défaut, lignes libres pour le magasin | Bareme : ecrans « Prix de vente » de la maquette (026, 064) | cahier/5-plan-de-construction.md:823-829 |
| V105 | 08/10/2026 | Barème désactivé par défaut, mais visible dès le début | Ecrans « Prix de vente » / bareme de la maquette (026, 064) | cahier/5-plan-de-construction.md:823-829 |
| V114 | 09/10/2026 | Le modèle Fable pour concevoir les écrans, si nécessaire | Modeles des agents fixes au point 9 (plus de modele Fable) | CLAUDE.md:21 |
| V133 | 11/10/2026 | Administrateurs créés par le propriétaire, sans nommer de responsables | Remplacée le 11/10 (série 6) : un administrateur autorisé par le propriétaire nomme les responsables des magasins de sa portée (CLAUDE.md). | a-trancher/onglets23/releve-voix.json (V133) |
| V135 | 11/10/2026 | Un seul responsable par magasin, avec tous les droits | Remplacée le 11/10 (série 6) : un magasin peut avoir plusieurs responsables ; « tous les droits dans son magasin » tient (CLAUDE.md). | a-trancher/onglets23/releve-voix.json (V135) |
| V136 | 11/10/2026 | Expert-comptable créé et retiré par le propriétaire seul | Remplacée le 19/10 par l'espace des cabinets d'expertise comptable (le lien du cabinet, réglé par le seul propriétaire du client) ; l'idée d'un expert-comptable ajouté par la société revient le 01/11 sous une autre forme (lot EC2) | a-trancher/onglets23/releve-voix.json (V136) |
| V145 | 17/10/2026 | L'administrateur ne doit pas faire de ventes | affinée le 17/10 au soir (Q3-a, Q4-e, Q4-h) : il ne vend que si le propriétaire lui coche la vente, jamais précochée | a-trancher/onglets23/releve-voix.json (V145) |
| V170 | 17/10/2026 | Texte de loi des ventes à 0 % choisi ligne par ligne | le même jour, réponse « Sur la facture, automatique » : le motif vient de la nature de la vente, sans choix par ligne | a-trancher/onglets23/releve-voix.json (V170) |
| V173 | 17/10/2026 | L'administrateur crée l'équipe avec des autorisations toutes prêtes | le même jour, réponse « Garder la série 6 » : seuls le propriétaire et le responsable du magasin créent vendeurs et observateurs | a-trancher/onglets23/releve-voix.json (V173) |
| V185 | 25/10/2026 | Ne rien alléger : la voie la plus sûre, avec ultracode | Ultracode desactive ; plan par Opus 5.5 xhigh, code par Sonnet 5.5 high (point 9) | CLAUDE.md:21 |
| V187 | 25/10/2026 | Contre la note de calcul imprimée sur les PDF | remplacée le 25/10 vers 19 h 30 par votre réponse « tu mets la mention comme t'avais mis aux PDF » : note gardée et complétée | a-trancher/onglets23/releve-voix.json (V187) |
| V197 | 01/11/2026 | Ultracode tout le temps, sans exception | Ultracode et l'outil Workflow desactives ; modeles et efforts fixes par agent (CLAUDE.md point 9) | CLAUDE.md:21 |
| V198 | 01/11/2026 | Effort Extra avec ultracode, Max quand je le dis | Efforts par agent fixes au point 9 de CLAUDE.md (Opus 5.5 xhigh / Sonnet 5.5 high) | CLAUDE.md:21 |
| V199 | 01/11/2026 | Je règle moi-même l'effort des agents | Efforts par agent fixes au point 9 de CLAUDE.md | CLAUDE.md:21 |
| V216 | 02/11/2026 | Caisse : message du reste à répartir affiché une fois | Ecran de la caisse refait comme la maquette | CLAUDE.md:20 ; .claude/rules/ecrans.md:17 |
| V222 | 02/11/2026 | Pas de centimes d'écart sur les factures | Remplacée le 03/11 à 00 h 40 (« les C = non » : calcul gardé), puis par la règle des deux prix du 08/11, puis le 09/11 par Q-CALC2 (a) (règle actuelle gardée). | a-trancher/onglets23/releve-voix.json (V222) |
| V225 | 03/11/2026 | Produit choisi : couleur douce et texte lisible | Couleurs d'ecran : maquette et regle « chaque ecran se lit en clair et en sombre » | .claude/rules/ecrans.md |
| V234 | 10/11/2026 | Une note de tout ce qui reste à trancher | Les points a trancher / a faire verifier vivent dans l'onglet « A faire verifier par un professionnel » du document de pilotage | CLAUDE.md, « Decisions de l'editeur » ; cahier/4-a-faire-verifier-par-un-professionnel.md |
| V235 | 10/11/2026 | La note en trois parties : à trancher, décisions, questions | Meme remplacement : onglet « A faire verifier par un professionnel » | CLAUDE.md, « Decisions de l'editeur » |
| V237 | 11/11/2026 | « Le plus urgent » en tableau, prêt à recevoir votre réponse | Meme remplacement : onglet « A faire verifier par un professionnel » | CLAUDE.md, « Decisions de l'editeur » |
| V240 | 11/11/2026 | Vos propres règles pour la facture électronique et l'e-reporting, sans attendre un professionne | Remplacée le 12/11/2026 par D72 (V242) : à votre demande, vos 19 textes sont supprimés du document et remplacés par les décisions corrigées de Claude (colonne « Réponse préparée et décidée par Claude »), que le code applique sans  | a-trancher/onglets23/releve-voix.json (V240) |
| V243 | 12/11/2026 | Dans la démonstration, le propriétaire a toutes les autorisations, vente comprise ; le reste ne | Demonstration = la maquette, base dans le navigateur (decision du 08/12/2026) | .claude/rules/demonstration.md |
| Q2 | 02/10/2026 | Je résumais : le magasin doit donner un mandat pour que le logiciel envoie et reçoive ses factu | Remplacée le 08/10 (msgs 136-137) par la connexion OAuth de chaque société à son compte SUPER PDP, faite par le propriétaire (CLAUDE.md, étape 2). | a-trancher/onglets23/releve-voix.json (Q2) |
| Q6 | 04/10/2026 | Pour qu'aucun magasin ne devine qu'un compte d'employé sert aussi ailleurs, faut-il seulement m | Remplacée le 09/10 (A1 : chaque compte n'appartient qu'à un seul magasin) puis par CLAUDE.md (un compte de membre ne vaut que pour un magasin). | a-trancher/onglets23/releve-voix.json (Q6) |
| Q12 | 05/10/2026 | Pour l'écart d'un centime (2 × 40 € TTC affichant 79,99 €), je proposais d'augmenter partout la | Remplacée par la politique d'arrondi unique (17/10, msg 210 ; série 8) : PU HT à six décimales et tout calcul de vente depuis le TTC (CLAUDE.md, « Prix et TVA des ventes »). | a-trancher/onglets23/releve-voix.json (Q12) |
| Q13 | 05/10/2026 | Je vous laissais décider (« À décider de ton côté ») comment saisir le prix d'une ligne ; d'apr | Remplacée le 09/10 : ventes toujours au prix TTC, achats toujours au prix HT (refonte des prix 9eacfd9, CLAUDE.md « Prix et TVA des ventes »). | a-trancher/onglets23/releve-voix.json (Q13) |
| Q21 | 09/10/2026 | A1 – On crée un membre avec l'adresse e-mail d'un compte qui existe déjà : que faire ? Recomman | Remplacée le 10/10 (série 4, S1) puis le 17/10 (série 8, Q4) : connexion par un identifiant de 8 chiffres ; l'adresse d'un compte autre que le propriétaire n'est qu'un contact, partageable ; seule l'adresse de connexion d'un propr | a-trancher/onglets23/releve-voix.json (Q21) |
| Q59 | 09/10/2026 | E1 – Comment calculer la TVA des factures entre professionnels ? Recommandation : HT de la lign | Remplacée le 17/10 (série 8, Q1-a et Q2, lot R6) : un seul calcul pour toutes les ventes, HT de chaque taux depuis le TTC, TVA = différence ; confirmé le 09/11 (Q-CALC2 = a) | a-trancher/onglets23/releve-voix.json (Q59) |
| Q64 | 09/10/2026 | E6 – Faut-il déclarer les paiements des particuliers pour des services ? Recommandation : les d | Remplacée le 11/11/2026 par Q399 à Q402 (D67), elles-mêmes remplacées le 12/11/2026 par les décisions de Claude (D72) : les paiements de particuliers pour des services se déclarent sans attendre un expert-comptable. Avant : Étape  | a-trancher/onglets23/releve-voix.json (Q64) |
| Q68 | 09/10/2026 | E10 – Qui connecte ou déconnecte le compte SUPER PDP du magasin ? Recommandation : le propriéta | Remplacée le 10/10 (série 4, S2) : une seule connexion par société, faite par son propriétaire (CLAUDE.md, « Facture électronique ») | a-trancher/onglets23/releve-voix.json (Q68) |
| Q69 | 09/10/2026 | E11 – Plusieurs magasins d'une même société (même SIREN) peuvent-ils se connecter ? (Les option | Remplacée le 10/10 (série 4, S2, architecture société) : une société, un SIREN, plusieurs magasins ; une connexion par société et une adresse de réception SIREN_SIRET par magasin (étape 2) | a-trancher/onglets23/releve-voix.json (Q69) |
| Q89 | 09/10/2026 | J2 – Comment tenir les réglages fiscaux communs à une société ? Recommandation : contrôle bloqu | Remplacée par K5 le même jour, puis le 10/10 par l'architecture société (série 4) : les réglages fiscaux communs n'existent qu'une fois, sur la société | a-trancher/onglets23/releve-voix.json (Q89) |
| Q90 | 09/10/2026 | J3 – Comment connecter à SUPER PDP plusieurs magasins d'une même société ? Recommandation : une | Remplacée le 10/10 (série 4, S2) : une seule connexion par société, une adresse de réception par magasin ; « jamais dans deux magasins » est gardé (étape 2) | a-trancher/onglets23/releve-voix.json (Q90) |
| Q91 | 09/10/2026 | J4 – Où va une facture reçue adressée à la société sans préciser le magasin ? Recommandation :  | Remplacée le 10/10 (série 4, S2 et sa note) : attribution automatique par SIRET, adresse ou code de routage ; sinon liste « À attribuer » de la société, propriétaire et administrateurs autorisés alertés (étape 2) | a-trancher/onglets23/releve-voix.json (Q91) |
| Q100 | 09/10/2026 | K5 – Qui change un réglage commun à plusieurs magasins d'une même société ? (Les options ne son | Remplacée dès le 10/10 (série 4, architecture société) : les réglages fiscaux communs n'existent qu'une fois, sur la société ; un établissement principal n'est qu'une indication | a-trancher/onglets23/releve-voix.json (Q100) |
| Q104 | 09/10/2026 | K9 – Que devient le crédit d'avoir disponible après une contre-passation ? Recommandation : la  | Remplacée le 11/10 (compléments des lots 14 à 20, point 1) : le crédit disponible s'impute dès la contre-passation, dans la même transaction signée (CLAUDE.md, « Paiements et avoirs ») | a-trancher/onglets23/releve-voix.json (Q104) |
| Q110 | 11/10/2026 | Comment un membre arrive-t-il dans la société ? a) invitation par e-mail ; b) création directe  | Remplacée par la série 8 (17-18/10) : identifiant de 8 chiffres, premier mot de passe égal à l'identifiant, un compte par magasin, un compte n'appartient qu'à une société pour toujours. | a-trancher/onglets23/releve-voix.json (Q110) |
| Q115 | 11/10/2026 | Comment vérifier l'identité de la société ? a) contrôle Sirene, puis Kbis, pièce d'identité et  | Remplacée le 19/10 (messages 227 à 229) : la seule preuve est le code du courrier recommandé remis au dirigeant en personne ; CLAUDE.md, « Vérification de la société ». | a-trancher/onglets23/releve-voix.json (Q115) |
| Q119 | 11/10/2026 | À la fermeture d'un magasin : a) clôtures journalière, mensuelle et de l'exercice, archive sign | Précisée le 11/10 (série 5, Q7) : clôtures mensuelle et d'exercice et archive finales seulement pour une fermeture définitive ; à construire à l'étape 3. | a-trancher/onglets23/releve-voix.json (Q119) |
| Q128 | 11/10/2026 | Interprétation 9 : une personne retirée d'une société peut rejoindre une autre société avec le  | Remplacée par la série 8 (17-18/10) : un compte appartient pour toujours à une seule société ; une personne qui rejoint une autre société y reçoit un nouveau compte. | a-trancher/onglets23/releve-voix.json (Q128) |
| Q130 | 11/10/2026 | Règles déjà appliquées, point 1 : PostgreSQL en production, SQLite pour le développement et les | Remplacée le 08/11 : PostgreSQL seul, en production, en développement et pour les tests (lot PG, poussé). | a-trancher/onglets23/releve-voix.json (Q130) |
| Q147 | 11/10/2026 | Quand le SIREN se verrouille-t-il ? a) il se corrige librement avant la validation de la sociét | Remplacée le 19/10 (vérification par courrier) : le SIREN ne change jamais ; une inscription sous un SIREN erroné se clôt faute de code. | a-trancher/onglets23/releve-voix.json (Q147) |
| Q149 | 11/10/2026 | Adresse e-mail prise à l'insu de la personne : a) un compte jamais utilisé peut être refusé à l | Remplacée par la série 8 (17-18/10) : connexion par identifiant ; l'adresse d'un membre est facultative, renseignée par lui seul, et ne sert jamais à se connecter. | a-trancher/onglets23/releve-voix.json (Q149) |
| Q157 | 11/10/2026 | Jusqu'à quand une personne peut-elle refuser un compte créé par une société ? | Remplacée par la série 8 (17-18/10) : l'adresse d'un membre n'est qu'un contact et ne sert jamais à se connecter. | a-trancher/onglets23/releve-voix.json (Q157) |
| Q159 | 11/10/2026 | Que voit l'expert-comptable de la société ? | Remplacée le 19/10 par l'espace des cabinets : par défaut toutes les autorisations de consultation dans les magasins réels du client, que le client peut retirer. | a-trancher/onglets23/releve-voix.json (Q159) |
| Q160 | 11/10/2026 | Garder un rôle « comptable » dans chaque magasin ? | Le rôle de magasin a disparu (appliqué) ; le rôle de société est remplacé le 19/10 par l'espace des cabinets. | a-trancher/onglets23/releve-voix.json (Q160) |
| Q162 | 11/10/2026 | Combien d'experts-comptables par société ? | Remplacée le 19/10 par l'espace des cabinets (collaborateurs du cabinet, clients confiés). | a-trancher/onglets23/releve-voix.json (Q162) |
| Q165 | 11/10/2026 | Qui affecte une même personne à un deuxième magasin ? | Remplacée par la série 8 (17-18/10) : un compte par magasin ; la personne reçoit un compte dans chaque magasin, créé par qui peut y créer ce rôle. | a-trancher/onglets23/releve-voix.json (Q165) |
| Q178 | 12/10/2026 | Le régime de TVA s'applique-t-il seul ? a) seul quand vos réponses le justifient, avec le nouve | Geste d'ecran de la facture : refait comme la maquette ; un seul regime par facture reste dans territoires-et-ventes-hors-de-france.md:47 | CLAUDE.md:20 ; .claude/rules/territoires-et-ventes-hors-de-france.md:47 |
| Q179 | 12/10/2026 | Que demander à chaque document ? a) vente : « Les marchandises quittent-elles la France ? » pou | La nature d'operation est choisie sur la facture (decision du 08/12/2026) | .claude/rules/territoires-et-ventes-hors-de-france.md:47 |
| Q181 | 12/10/2026 | Produit à 0 % vendu en France : a) refuser 0 % sur la fiche d'un produit ou d'un service et à l | 0 % se choisit seulement avec son fondement (taux nul de la liste ou exoneration avec son article) | .claude/rules/prix-et-tva.md:37 |
| Q182 | 12/10/2026 | Une seule façon de taxer par facture ? a) un seul régime par facture, sinon un bouton « Déplace | Idem : bouton de deplacement des lignes = ecran de la maquette | CLAUDE.md:20 ; .claude/rules/territoires-et-ventes-hors-de-france.md:47 |
| Q184 | 12/10/2026 | Quand construire le guichet OSS ? a) plus tard, après SUPER PDP ; d'ici là refuser toute expédi | Seuil des ventes a distance : avertissement a 8 000 EUR, refus au-dela de 10 000 EUR, guichet OSS apres l'etape 14 (decision du 08/12/2026) | .claude/rules/territoires-et-ventes-hors-de-france.md:56-60 |
| Q198 | 12/10/2026 | Huit corrections proposées au calcul de la TVA : a) je les accepte toutes (recommandé). O6 : un | Regles des territoires du 08/12/2026 (export vers un territoire tiers, livraison vers un autre territoire francais) | .claude/rules/territoires-et-ventes-hors-de-france.md:54-55 |
| Q211 | 18/10/2026 | Le PU HT d'une facture : (a) exact, enregistré avec six décimales et imprimé avec ses décimales | remplacée le 25/10 : PU HT gardé à six décimales mais affiché au centime, note de calcul gardée (lot PU, poussé) | a-trancher/onglets23/releve-voix.json (Q211) |
| Q241 | 18/10/2026 | Une pièce est-elle exigée pour valider un achat de marchandises : (a) non, un simple rappel ; ( | remplacée le 03/11 (F1 = b) : l'achat saisi à la main se valide sans pièce mais reste marqué « pièce du fournisseur manquante » (lot EX, poussé) | a-trancher/onglets23/releve-voix.json (Q241) |
| Q242 | 18/10/2026 | La pièce jointe des factures d'achat : (a) avec le moteur de TVA (lot CH1), comme prévu ; (b) p | remplacée le 03/11 : la pièce du fournisseur est arrivée plus tôt, avec le lot EX (poussé) | a-trancher/onglets23/releve-voix.json (Q242) |
| Q262 | 19/10/2026 | Que deviennent les comptes d'expert-comptable créés par le propriétaire dans sa société ? I1 :  | affinée le 01/11 (msg 321) : une société pourra de nouveau déclarer son expert-comptable par nom et SIREN, rattaché ensuite à son cabinet ; lot EC2 à appliquer | a-trancher/onglets23/releve-voix.json (Q262) |
| Q289 | 25/10/2026 | Le prix unitaire s'affiche-t-il avec ses décimales (54,1667 €) ou arrondi au centime (54,17 €)  | Appliquée par le lot PU (CLAUDE.md, « Prix et TVA des ventes »). Remplacée en partie le 03/11 à 00 h 40 (lot TR, question T2) : le PU HT d'achat et le coût unitaire de l'inventaire d'ouverture s'affichent tels qu'enregistrés, jusq | a-trancher/onglets23/releve-voix.json (Q289) |
| Q365 | 08/11/2026 | Pour une facture à un professionnel : (1) règle actuelle, HT depuis le TTC ; (2) recommandé, PU | remplacée le 09/11 par Q-CALC2 (a) : la règle actuelle du logiciel reste (calcul depuis le TTC) | a-trancher/onglets23/releve-voix.json (Q365) |
| Q366 | 08/11/2026 | Pour les factures aux professionnels calculées depuis le PU HT : (a) TVA calculée une fois par  | Remplacée le 09/11 à 10 h 19 par Q-CALC2 (a) : la règle actuelle des ventes est gardée (CLAUDE.md, « Prix et TVA des ventes »). | a-trancher/onglets23/releve-voix.json (Q366) |
| Q367 | 08/11/2026 | Plusieurs articles sur une ligne (100 × 10,00 € TTC) : 1. calcul depuis 8,33 HT (client paie 99 | Remplacée le 09/11 à 10 h 19 par Q-CALC2 (a) : la règle actuelle des ventes est gardée (CLAUDE.md, « Prix et TVA des ventes »). L'affichage du PU HT des documents aux professionnels est ensuite passé à « exact » le 10/11 à 00 h 18 | a-trancher/onglets23/releve-voix.json (Q367) |
| Q368 | 08/11/2026 | On ne peut avoir que deux des trois : prix imprimé à 2 décimales, calcul juste à la calculatric | Remplacée le 09/11 à 10 h 19 par Q-CALC2 (a) : la règle actuelle des ventes est gardée (CLAUDE.md, « Prix et TVA des ventes »). | a-trancher/onglets23/releve-voix.json (Q368) |
| Q369 | 08/11/2026 | J'avais redit ma lecture : 2 articles = 16,66 € HT, 3,33 € de TVA, 19,99 € TTC. « Si ce n'est p | remplacée le 09/11 par Q-CALC2 (a) : la règle actuelle du logiciel reste (calcul depuis le TTC) | a-trancher/onglets23/releve-voix.json (Q369) |
| Q370 | 08/11/2026 | Avec cette règle, la TVA d'une ligne peut dépasser « HT × 20 % » de quelques centimes (à faire  | remplacée le 09/11 par Q-CALC2 (a) : la règle actuelle du logiciel reste (calcul depuis le TTC) | a-trancher/onglets23/releve-voix.json (Q370) |
| Q371 | 08/11/2026 | Comme vous avez dit « jamais », j'applique la même règle à toutes les ventes, tickets compris.  | remplacée le 09/11 par Q-CALC2 (a) : la règle actuelle du logiciel reste (calcul depuis le TTC) | a-trancher/onglets23/releve-voix.json (Q371) |
| Q385 | 10/11/2026 | PCOV ne mesure que les lignes. (A) conseillé : lignes à chaque envoi, branches de tout le logic | Couverture et mutation une seule fois a l'etape 15 (decision du 06/12/2026) | CLAUDE.md:15 |
| Q387 | 11/11/2026 | La section « Paiements reçus » de la fiche d'une facture s'affiche à qui voit la facture, même  | Ecrans de la fiche de facture : refaits comme la maquette (point 8) | CLAUDE.md:20 ; .claude/rules/ecrans.md:17 |
| Q388 | 11/11/2026 | Fiche d'un brouillon de facture sans « Modifier » ni « Émettre ». Ma proposition : ajouter ces  | Idem : fiche de facture brouillon refaite comme la maquette | CLAUDE.md:20 ; .claude/rules/ecrans.md:17 |
| Q389 | 11/11/2026 | Choix d'écran du lot NAV-2 : couleur de sélection, numéros cliquables. Ces choix d'écran vous c | Idem : choix d'ecran du lot NAV-2 remplaces par la maquette | CLAUDE.md:20 ; .claude/rules/ecrans.md:17 |
| Q390 | 11/11/2026 entre 01 h 10 et 01 h 30 | Cabinet : une seule case « voir toutes » pour factures et clôtures. Votre idée du 01/11 (le com | Cabinet : huit cases (decision du 07/12/2026), plus de case unique « voir toutes » | cabinets.md:16 (Les huit cases) |
| Q392 | 11/11/2026 | Trois lots à venir en « max ». EC2 (droits de l'expert-comptable, isolation entre sociétés), DV | Remplacée le 11/11/2026 vers 09 h 50 UTC par Q394 (D63 : effort « max » seulement pour CALC), d'après le rangement de l'onglet 3 au rev 48 noté dans a-trancher/LISEZMOI.md. Avant : Script de la chaîne modifié le 11/11 vers 04 h 32 | a-trancher/onglets23/releve-voix.json (Q392) |
| Q396 | 11/11/2026 | Qui confirme la règle. Vous n'avez pas d'expert-comptable, et la règle de déclaration de ces pa | Regles legales : decision de Claude, appliquee sans attendre l'avis d'un professionnel (decision de l'editeur du 07/12/2026) | CLAUDE.md, « Decisions de l'editeur » ; cahier/4 |
| Q397 | 11/11/2026 | Faire faire la revue indépendante. Une revue indépendante peut relire la conformité fiscale de  | Meme remplacement : decision de Claude, reponse d'un professionnel ensuite prioritaire | CLAUDE.md, « Decisions de l'editeur » |
| Q398 | 11/11/2026 | Quand faire la revue. La revue indépendante doit être faite avant la mise en production. Quand  | Meme remplacement : decision de Claude, reponse d'un professionnel ensuite prioritaire | CLAUDE.md, « Decisions de l'editeur » |
| Q399 | du 11/11/2026 | Déclarer les paiements de particuliers pour des services. Quand un particulier paie une prestat | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q399) |
| Q400 | du 11/11/2026 | Montant déclaré : TTC ou HT. Si les paiements de particuliers pour des services se déclarent da | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69). Avant : À appliq | a-trancher/onglets23/releve-voix.json (Q400) |
| Q401 | du 11/11/2026 | Paiement partiel d'une prestation. Si les paiements de particuliers pour des services se déclar | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q401) |
| Q402 | du 11/11/2026 | Vente qui mêle biens et services. Si les paiements de particuliers pour des services se déclare | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q402) |
| Q403 | du 11/11/2026 | Avoirs dans l'e-reporting du jour. Dans l'e-reporting des ventes aux particuliers, PILIQI décla | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69). Avant : Appliqué | a-trancher/onglets23/releve-voix.json (Q403) |
| Q404 | du 11/11/2026 | Export : catégorie et motif dans la facture électronique. Une vente exportée hors de l'Union se | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q404) |
| Q405 | du 11/11/2026 | Livraison vers un DOM : catégorie G ou E. Une livraison de biens vers un DOM depuis la métropol | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q405) |
| Q406 | du 11/11/2026 | Franchise en base : catégorie et motif dans la facture électronique. Une société en franchise e | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q406) |
| Q407 | du 11/11/2026 | Export à un particulier : catégorie d'e-reporting. L'e-reporting déclare aussi les ventes aux p | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q407) |
| Q408 | du 11/11/2026 | Franchise en base : catégorie d'e-reporting. Une vente en franchise en base est située en Franc | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69). Avant : À appliq | a-trancher/onglets23/releve-voix.json (Q408) |
| Q409 | du 11/11/2026 | Livraison intracommunautaire : catégorie et motif. Une livraison intracommunautaire à un profes | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q409) |
| Q410 | du 11/11/2026 | Prestation hors de l'Union : catégorie O. Une prestation à un professionnel hors de l'Union est | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q410) |
| Q411 | du 11/11/2026 | Catégorie O : où porter l'identifiant du vendeur. Sur une facture électronique en catégorie O,  | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q411) |
| Q412 | du 11/11/2026 | Vente à distance sous le guichet OSS : catégorie d'e-reporting. Une vente à distance à un parti | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69). Avant : À appliq | a-trancher/onglets23/releve-voix.json (Q412) |
| Q413 | du 11/11/2026 | Services : code de date d'exigibilité. Pour une prestation de services, la TVA devient due à l' | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q413) |
| Q414 | du 11/11/2026 | Option pour les débits : date du fait générateur. Une société qui a opté pour les débits doit l | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q414) |
| Q415 | du 11/11/2026 | Biens : code de date d'exigibilité. Pour une vente de biens à un particulier, la TVA devient du | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69). Avant : À appliq | a-trancher/onglets23/releve-voix.json (Q415) |
| Q416 | du 11/11/2026 | Envoyer ou omettre ces codes. Le plan de l'étape 2 omet ces codes d'exigibilité par défaut. Peu | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q416) |
| Q417 | du 11/11/2026 | Achat auprès de Monaco : e-reporting des achats. Un magasin peut acheter auprès de Monaco. Que  | Remplacée le 12/11/2026, à votre demande, par la décision de Claude (colonne « Réponse préparée et décidée par Claude » de l'onglet professionnel). (D72, V242). Le code applique cette décision sans attendre (D69) ; questions de su | a-trancher/onglets23/releve-voix.json (Q417) |
| (hors relevé) | 22/11/2026 | `decisions-maquettes-22-11.md` : GRAPH-AN (15 points), noms longs (7), fermeture de caisse (7), décisions de Claude sous D76 | Maquette du nouveau PILIQI : écrans refaits et acceptés (décisions des 07-08/12/2026) ; seuls la bulle du bouton grisé de la caisse (`caisse-et-clotures.md:25`) et « Voir les chiffres » (`tableau-de-bord.md:47`) sont dans les règles | `CLAUDE.md:20` ; `ecrans.md:17` |

## 4. Annexe : reprises, une ligne chacune

Confiance : V = vérifié par lecture ou sondage ; P = probable ; ? = non confirmée, à contrôler.

| Id | Date | Décision | Emplacement | Conf. |
|---|---|---|---|---|
| V1 | 02/10/2026 | Cahier initial : SaaS de facturation multi-entreprises sous Laravel | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.35) | ? |
| V10 | 02/10/2026 | Isolation absolue entre sociétés et entre magasins | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.38) | ? |
| V11 | 02/10/2026 | Ne jamais deviner une règle métier importante | CLAUDE.md:16 (couverture 0.34) | ? |
| V12 | 02/10/2026 | Du vrai code, jamais simplifié, jamais compliqué pour rien | CLAUDE.md:3 | V |
| V14 | 02/10/2026 | Ne jamais sauter les tests | .claude/rules/achats-et-stock.md:49 (fenêtre, couverture 0.34) | ? |
| V15 | 02/10/2026 | Ne pas coder les règles françaises en dur partout | .claude/rules/prix-et-tva.md:30 | V |
| V17 | 02/10/2026 | SUPER PDP, plateforme agréée pour envoyer et recevoir les factures | .claude/feuille-de-route.md:17 (couverture 0.40) | P |
| V18 | 02/10/2026 | Vous vendez le logiciel, chaque magasin a son espace | cahier/1-cahier-des-charges.md:7 (couverture 0.33) | ? |
| V20 | 02/10/2026 | Factures d'achat récupérées automatiquement par API | cahier/1-cahier-des-charges.md:583 (couverture 0.44) | P |
| V21 | 02/10/2026 | Retours fournisseur récupérés par API, stock réduit | .claude/feuille-de-route.md:9 (fenêtre, couverture 0.37) | ? |
| V22 | 03/10/2026 | Chaque facture part seule par l'API dès sa validation | .claude/feuille-de-route.md:17 (couverture 0.57) | P |
| V23 | 03/10/2026 | Clôture automatique à minuit et envoi automatique des tickets Z | .claude/rules/caisse-et-clotures.md:23 (couverture 0.43) | P |
| V27 | 03/10/2026 | Une facture ne se supprime jamais | .claude/rules/charges-et-tva.md:28 (couverture 0.86) | P |
| V28 | 03/10/2026 | Le mandat ne concerne pas les fournisseurs | .claude/rules/cabinets.md:100 | V |
| V29 | 03/10/2026 | Comptes des vendeurs créés par le propriétaire, sans e-mail | .claude/rules/comptes-et-equipe.md (premier mot de passe remis en main propre) | V |
| V30 | 03/10/2026 | Facture brouillon sans numéro, numérotée à la validation | .claude/rules/documents-de-vente.md:19 (couverture 0.50) | P |
| V31 | 03/10/2026 | Pages des factures avec statut de la plateforme et totaux | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.38) | ? |
| V32 | 03/10/2026 | Aucune modification ni suppression d'une facture | cahier/1-cahier-des-charges.md:136 (couverture 0.19) | ? |
| V33 | 03/10/2026 | Clients vus par toute l'équipe, créés sur place pendant une vente | .claude/rules/catalogue.md:45 | V |
| V34 | 03/10/2026 | Valeur et TVA du stock réservées au propriétaire | .claude/rules/achats-et-stock.md:102 | V |
| V35 | 03/10/2026 | Le propriétaire ouvre chaque page à ses salariés | .claude/rules/achats-et-stock.md:49 | V |
| V36 | 03/10/2026 | Vous êtes l'éditeur, jamais le propriétaire d'un magasin | CLAUDE.md, « Produit » | V |
| V37 | 03/10/2026 | Une facture peut venir d'un devis, sans obligation | CLAUDE.md:13 (fenêtre, couverture 0.49) | P |
| V38 | 03/10/2026 | Un devis se modifie jusqu'à sa conversion en facture | .claude/rules/achats-et-stock.md:49 (fenêtre, couverture 0.36) | ? |
| V39 | 03/10/2026 | Chercher un produit en scannant son code-barres | .claude/rules/catalogue.md:43 | V |
| V40 | 03/10/2026 | Menus de navigation vers chaque page | .claude/rules/demonstration.md:21 (fenêtre, couverture 0.46) | P |
| V41 | 04/10/2026 | Avoir fournisseur lié à sa facture d'achat, sans la modifier | cahier/5-plan-de-construction.md:1410 (couverture 0.48) | P |
| V42 | 04/10/2026 | Avoir de vente sur les seuls articles choisis | .claude/rules/societe-et-etablissements.md:49 (fenêtre, couverture 0.65) | P |
| V43 | 04/10/2026 | Brouillon modifiable et supprimable en entier | .claude/rules/documents-de-vente.md:19 (couverture 0.33) | ? |
| V44 | 04/10/2026 | Qui voit la page des clôtures de caisse | .claude/rules/caisse-et-clotures.md:61 | V |
| V46 | 04/10/2026 | Avertir que la clôture du jour est définitive | .claude/rules/caisse-et-clotures.md:28 | V |
| V47 | 04/10/2026 | E-reporting selon les données et le régime de chacun | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.32) | ? |
| V48 | 04/10/2026 | Chaque magasin croit avoir son propre logiciel | CLAUDE.md:194 (couverture 0.61) | P |
| V49 | 04/10/2026 | Le vendeur ferme sa caisse, pas la journée | .claude/rules/caisse-et-clotures.md:25 | V |
| V50 | 04/10/2026 | Un avoir peut reprendre plusieurs factures et se répéter | .claude/feuille-de-route.md:15 ; .claude/rules/paiements-et-avoirs.md (retours cumules) | V |
| V51 | 04/10/2026 | Facture d'achat modifiable si saisie à la main | .claude/rules/achats-et-stock.md:57 | V |
| V52 | 04/10/2026 | Avoirs fournisseur reçus automatiquement, saisie manuelle gardée | .claude/feuille-de-route.md:17 (couverture 0.45) | P |
| V53 | 04/10/2026 | Saisir un nouveau produit directement dans la facture d'achat | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.64) | P |
| V54 | 04/10/2026 | Champs légaux affichés pour un client professionnel | .claude/rules/catalogue.md:18 | V |
| V55 | 04/10/2026 | Pas de fournisseur à choisir dans les lignes d'achat | CLAUDE.md:206 (couverture 0.40) | P |
| V56 | 04/10/2026 | Clôture du jour sans choix de date | cahier/5-plan-de-construction.md:908 (couverture 0.48) | P |
| V58 | 04/10/2026 | Ticket pour un particulier, facture pour un professionnel | .claude/rules/documents-de-vente.md:33 (fenêtre, couverture 0.33) | ? |
| V60 | 04/10/2026 | Référence produit facultative, générée automatiquement quand elle manque | .claude/rules/catalogue.md:41 | V |
| V61 | 04/10/2026 | Deux numéros pour chaque facture d'achat | .claude/rules/achats-et-stock.md:54 | V |
| V62 | 04/10/2026 | Montants en centimes entiers, jamais en nombres à virgule flottante | CLAUDE.md (« Les montants se calculent en centimes entiers ») | V |
| V63 | 04/10/2026 | Prix de vente saisi directement en TTC | .claude/rules/charges-et-tva.md:57 (fenêtre, couverture 0.25) | ? |
| V65 | 04/10/2026 | Champs calculés en direct, pendant la frappe | .claude/rules/ecrans.md:24 | V |
| V66 | 04/10/2026 | Voir les ventes de la journée avant de clôturer | .claude/rules/caisse-et-clotures.md:59 (couverture 0.57) | P |
| V67 | 04/10/2026 | Un retour donne au client un crédit pour ses achats suivants | CLAUDE.md:201 (fenêtre, couverture 0.53) | P |
| V68 | 04/10/2026 | Un avoir de vente part à la plateforme comme un avoir | cahier/5-plan-de-construction.md:942 (couverture 0.48) | P |
| V70 | 05/10/2026 | Tout numéro de document cité s'ouvre d'un clic | .claude/rules/ecrans.md (numeros cliquables) | V |
| V71 | 05/10/2026 | Crédit disponible du client affiché en orange | .claude/rules/achats-et-stock.md:41 | V |
| V72 | 05/10/2026 | Le PDF montre le règlement par crédit d'avoir | .claude/rules/facture-electronique.md:36 (couverture 0.42) | P |
| V73 | 05/10/2026 | Jamais d'erreur technique à l'écran, une alerte claire | CLAUDE.md:212 (couverture 0.50) | P |
| V75 | 05/10/2026 | Après un enregistrement, retour à la page parente | .claude/rules/ecrans.md:28 | V |
| V78 | 05/10/2026 | Le crédit d'avoir compte dans le montant payé | cahier/5-plan-de-construction.md:1391 (couverture 0.36) ; tous les libelles cites trouves | V |
| V79 | 05/10/2026 | Une facture émise ne s'annule pas | .claude/rules/facture-electronique.md:34 (couverture 0.73) | P |
| V80 | 05/10/2026 | Le client comptoir n'a jamais de crédit | .claude/rules/charges-et-tva.md:85 (fenêtre, couverture 0.37) | ? |
| V82 | 05/10/2026 | Ne pas montrer un prix HT à quatre décimales | .claude/rules/documents-de-vente.md:44 | V |
| V84 | 05/10/2026 | Garder le prix HT visible dans le formulaire des lignes | .claude/rules/prix-et-tva.md:77 (fenêtre, couverture 0.40) | ? |
| V85 | 05/10/2026 | Même calcul pour un client professionnel ou particulier | cahier/5-plan-de-construction.md:907 (couverture 0.67) | P |
| V86 | 05/10/2026 | Ne jamais changer ce que la personne tape dans un champ | .claude/rules/ecrans.md:24 (couverture 0.57) | P |
| V88 | 06/10/2026 | Quantités affichées sans décimales, « 2 » et non « 2.000 » | .claude/rules/ecrans.md:30 (couverture 0.63) ; tous les libelles cites trouves | V |
| V89 | 06/10/2026 | Quantités toujours en nombres entiers | cahier/5-plan-de-construction.md:268 (couverture 0.48) | P |
| V90 | 06/10/2026 | Pas de comptable : chercher les règles sur les sites officiels | .claude/rules/prix-et-tva.md:17 (couverture 0.36) ; tous les libelles cites trouves | V |
| V93 | 07/10/2026 | PILIQI est un logiciel indépendant, sans magasin pour vous | .claude/rules/cabinets.md:54 | V |
| V94 | 07/10/2026 | En développement, on repart de zéro à chaque changement | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.53) | P |
| V95 | 08/10/2026 | Une ligne de vente choisit un produit existant, sans « Nature » | .claude/rules/societe-et-etablissements.md:73 (fenêtre, couverture 0.27) | ? |
| V96 | 08/10/2026 | Description et PU HT non modifiables dans une ligne de vente | .claude/rules/isolation-et-lectures.md:37 (fenêtre, couverture 0.38) | ? |
| V98 | 08/10/2026 | Aucun fournisseur créé depuis une facture d'achat | .claude/feuille-de-route.md:17 (couverture 0.88) ; tous les libelles cites trouves | V |
| V100 | 08/10/2026 | Fiche produit : son fournisseur, modifiable sauf produit reçu par API | .claude/rules/caisse-et-clotures.md:67 | V |
| V101 | 08/10/2026 | Un produit ne naît que d'une facture d'achat | .claude/rules/achats-et-stock.md:32 (couverture 0.33) ; tous les libelles cites trouves | V |
| V102 | 08/10/2026 | Achats auprès de particuliers reportés à plus tard | c/5-plan-de-construction.md:1465 (fenêtre, couverture 0.33) | ? |
| V103 | 08/10/2026 | Barème automatique des prix de vente dans les paramètres | .claude/rules/achats-et-stock.md:97 (fenêtre, couverture 0.46) | P |
| V106 | 08/10/2026 | Prix de vente proposé TTC, modifiable à la saisie de l'achat | cahier/4-a-faire-verifier-par-un-professionnel.md:393 (couverture 0.42) | P |
| V107 | 09/10/2026 | Seul le prix de vente TTC s'arrondit, une seule fois | .claude/rules/prix-et-tva.md:22 (couverture 0.89) | P |
| V108 | 09/10/2026 | Prix repris tels qu'enregistrés, jamais recalculés à l'affichage | .claude/rules/ecrans.md:17 (fenêtre, couverture 0.53) | P |
| V109 | 09/10/2026 | Réécrire le code dès qu'il devient plus simple et lisible | CLAUDE.md:189 (couverture 0.76) | P |
| V110 | 09/10/2026 | Ajouter un protocole de rigueur en tête de CLAUDE.md | CLAUDE.md:1 et :215 | V |
| V111 | 09/10/2026 | Les règles de CLAUDE.md ne changent qu'avec votre accord | c/4-a-faire-verifier-par-un-professionnel.md:1493 (fenêtre, couverture 0.18) | ? |
| V112 | 09/10/2026 | Mandat d'autonomie totale jusqu'au logiciel prêt pour la production | CLAUDE.md:215 | V |
| V113 | 09/10/2026 | Concevoir tous les écrans pour que les magasins l'utilisent | .claude/rules/demonstration.md:17 (fenêtre, couverture 0.33) | ? |
| V115 | 09/10/2026 | SUPER PDP par son API, avec l'application OAuth créée par vous | .claude/feuille-de-route.md:17 (couverture 0.76) ; tous les libelles cites trouves | V |
| V116 | 09/10/2026 | Justifier toute affirmation sur la loi ou un fournisseur | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.32) | ? |
| V117 | 09/10/2026 | Services extérieurs codés selon leur documentation, testés avec des faux | .claude/rules/cabinets.md:33 ; .claude/rules/demonstration.md:36 | V |
| V119 | 10/10/2026 | Grande campagne de tests avec des milliers de sociétés fictives | .claude/rules/outillage.md:51,65 | V |
| V120 | 10/10/2026 | Ne jamais prétendre un test lancé ni un logiciel sans erreur | CLAUDE.md:21 | V |
| V121 | 10/10/2026 | La qualité avant le temps et le coût | c/1-cahier-des-charges.md:1357 (fenêtre, couverture 0.37) | ? |
| V122 | 10/10/2026 | Dire ce qu'on fait de chaque échec | CLAUDE.md:15 (couverture 0.56) | P |
| V123 | 11/10/2026 | SUPER PDP transmet à l'État, PILIQI n'a pas de calendrier | .claude/feuille-de-route.md:17 (couverture 0.46) | P |
| V125 | 11/10/2026 | Retours et avoirs sur tickets par un vendeur autorisé | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.64) | P |
| V126 | 11/10/2026 | Moteur de TVA centralisé pour achats, ventes, stocks et déclarations | .claude/rules/cabinets.md:34 ; .claude/rules/demonstration.md:30 | V |
| V127 | 11/10/2026 | Achats : origine des marchandises et TVA calculée automatiquement | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.47) | P |
| V128 | 11/10/2026 | Ventes aux professionnels : lieu réel et régimes de TVA vérifiés | .claude/rules/territoires-et-ventes-hors-de-france.md:53 (fenêtre, couverture 0.50) | P |
| V129 | 11/10/2026 | TVA : préremplir, expliquer, bloquer si une information manque | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.39) | ? |
| V130 | 11/10/2026 | Autorisations contrôlées côté serveur, tests des élévations de privilèges | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.25) | ? |
| V132 | 11/10/2026 | Le propriétaire a tous les droits et crée les administrateurs | .claude/rules/comptes-et-equipe.md:41 (couverture 0.78) | P |
| V134 | 11/10/2026 | Le responsable crée les vendeurs et leur donne leurs autorisations | .claude/rules/cabinets.md:86 (couverture 0.83) | P |
| V137 | 11/10/2026 | Espace « Charges du magasin » avec pièces et TVA récupérable | c/2-base-de-donnees/charges.md:77 (fenêtre, couverture 0.56) | P |
| V138 | 12/10/2026 | Commencer avec le modèle Fable | c/1-cahier-des-charges.md:157 (fenêtre, couverture 0.28) | ? |
| V139 | 17/10/2026 | Tout en français, jamais en albanais | .claude/rules/ecrans.md:23 | V |
| V140 | 17/10/2026 | Mode de paiement « Avoir » à la caisse et sur les factures | .claude/rules/paiements-et-avoirs.md:16 | V |
| V141 | 17/10/2026 | Retour cherché par le numéro du ticket ou de la facture | .claude/feuille-de-route.md:15 | V |
| V142 | 17/10/2026 | Référence du produit entière sur le PDF des ventes | .claude/rules/documents-de-vente.md:36 | V |
| V143 | 17/10/2026 | Identité de la société et mentions tout en bas du PDF | .claude/rules/documents-de-vente.md:35 (couverture 0.82) | P |
| V144 | 17/10/2026 | Le rôle de la personne affiché après « Bonjour » | .claude/rules/tableau-de-bord.md:16 | V |
| V146 | 17/10/2026 | L'administrateur voit « Les caisses » de tous, pas « Ma caisse » | .claude/rules/caisse-et-clotures.md:61-62 | V |
| V147 | 17/10/2026 | Joindre la facture du fournisseur à une facture d'achat | .claude/rules/achats-et-stock.md:44 (couverture 0.31) | ? |
| V148 | 17/10/2026 | Plus tard : produits créés automatiquement depuis une facture d'achat | .claude/rules/emails-audit-fichiers.md:60 (OCR seulement une fois son service accepte) | V |
| V149 | 17/10/2026 | Texte de loi des ventes à 0 % sur la facture | CLAUDE.md:201 (fenêtre, couverture 0.70) | P |
| V150 | 17/10/2026 | Plus de total hors taxe sous chaque ligne saisie | .claude/rules/documents-de-vente.md:38 (couverture 0.43) | P |
| V151 | 17/10/2026 | Grand tableau des produits pour ajouter plusieurs produits d'un coup | .claude/rules/documents-de-vente.md:126 | V |
| V152 | 17/10/2026 | Montants par mode de paiement dans la clôture de caisse | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.41) | ? |
| V153 | 17/10/2026 | Une politique d'arrondi unique pour tout PILIQI | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.79) | P |
| V154 | 17/10/2026 | Prix d'achat et prix de vente strictement séparés | c/5-plan-de-construction.md:1413 (fenêtre, couverture 0.28) | ? |
| V155 | 17/10/2026 | Un avoir reprend les montants fiscaux de la vente d'origine | .claude/rules/prix-et-tva.md:90 (couverture 0.51) | P |
| V156 | 17/10/2026 | Cas de test obligatoire et tests variés des calculs | .claude/feuille-de-route.md:9 (fenêtre, couverture 0.36) | ? |
| V157 | 17/10/2026 | Jamais de modification rétroactive des documents fiscaux validés | .claude/rules/caisse-et-clotures.md:39,51 | V |
| V158 | 17/10/2026 | Alerte des factures à encaisser au tableau de bord | .claude/rules/isolation-et-lectures.md:40 | V |
| V159 | 17/10/2026 | Seul le propriétaire crée les administrateurs ; responsables et vendeurs | .claude/rules/comptes-et-equipe.md:75 (couverture 0.71) | P |
| V160 | 17/10/2026 | Créer un avoir fournisseur à la main, lié à l'achat | .claude/feuille-de-route.md:17 (couverture 0.53) | P |
| V161 | 17/10/2026 | Connexion des membres par un identifiant unique, plus par e-mail | .claude/rules/comptes-et-equipe.md:25 (couverture 0.69) | P |
| V162 | 17/10/2026 | Chercher le client de la caisse dans un grand tableau | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.40) | ? |
| V163 | 17/10/2026 | Payer une vente en plusieurs modes, caisse et factures | .claude/rules/paiements-et-avoirs.md:16 (couverture 0.60) ; tous les libelles cites trouves | V |
| V164 | 17/10/2026 | Numéros des tickets et avoirs cliquables dans les clôtures | .claude/rules/ecrans.md (numeros cliquables) | V |
| V165 | 17/10/2026 | Voir à quoi ressemble l'e-reporting et ce qu'il contient | .claude/rules/caisse-et-clotures.md:59 | V |
| V166 | 17/10/2026 | Supprimer pour de bon les écarts d'un centime, partout | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.39) | ? |
| V167 | 17/10/2026 | Tous les modes de paiement imprimés sur le PDF | .claude/rules/paiements-et-avoirs.md:16 | V |
| V168 | 17/10/2026 | Retirer des colonnes en trop dans le tableau du PDF | .claude/rules/prix-et-tva.md:61 (fenêtre, couverture 0.37) | ? |
| V169 | 17/10/2026 | Le PDF est toujours une vraie page A4 jamais réduite | .claude/rules/documents-de-vente.md:34 | V |
| V171 | 17/10/2026 | Aucun écran ne recalcule les montants déjà enregistrés | CLAUDE.md:206 (couverture 0.55) | P |
| V172 | 17/10/2026 | La clôture Z additionne les montants enregistrés sans recalcul | CLAUDE.md:206 (couverture 0.89) | P |
| V174 | 17/10/2026 | Alerte orange sous la ligne d'achat retournée | .claude/rules/achats-et-stock.md:41 (couverture 0.88) | P |
| V175 | 17/10/2026 | Un compte et un identifiant par magasin pour chaque personne | .claude/rules/comptes-et-equipe.md:74 (couverture 0.89) | P |
| V176 | 19/10/2026 | Un SIREN n'appartient qu'à une seule société | .claude/rules/cabinets.md:51 | V |
| V177 | 19/10/2026 | Vérifier la société par lettre recommandée envoyée par l'API | .claude/rules/societe-et-etablissements.md:98 (couverture 0.65) | P |
| V178 | 19/10/2026 | Inscription minimale et code saisi grâce au QR code | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.64) | P |
| V179 | 19/10/2026 | Aucun prestataire extérieur pour reconnaître une société | .claude/rules/societe-et-etablissements.md:105 (couverture 0.55) | P |
| V180 | 19/10/2026 | Lettre remise contre signature au dirigeant en personne | .claude/rules/societe-et-etablissements.md:98 | V |
| V181 | 19/10/2026 | Espace dédié aux experts-comptables pour suivre leurs clients | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.50) | P |
| V182 | 19/10/2026 | Le cabinet ajoute ses clients et les voit selon leurs autorisations | .claude/rules/cabinets.md:45 (fenêtre, couverture 0.52) | P |
| V183 | 19/10/2026 | Client invité par un cabinet validé sans courrier, rempli par l'INPI | .claude/rules/cabinets.md:49 (fenêtre, couverture 0.58) | P |
| V186 | 25/10/2026 | Calcul exact derrière, prix affichés au centime | c/5-plan-de-construction.md:773 (fenêtre, couverture 0.38) | ? |
| V188 | 25/10/2026 | Arrondir seulement le résultat final, jamais chaque ligne | c/2-base-de-donnees/0-index.md:49 (fenêtre, couverture 0.36) | ? |
| V190 | 26/10/2026 | Toutes les notes, pour qu'un autre compte continue à l'identique | CLAUDE.md:225 (fenêtre, couverture 0.37) | ? |
| V191 | 26/10/2026 | Notes mises à jour à chaque fois, pas à la fin | CLAUDE.md:232 (couverture 0.50) | P |
| V193 | 26/10/2026 | Un produit déjà choisi ajoute de la quantité, jamais une ligne | .claude/rules/achats-et-stock.md:34 (couverture 0.71) | P |
| V194 | 26/10/2026 | « À faire » au tableau de bord pour tout ce qui attend | cahier/4-a-faire-verifier-par-un-professionnel.md:1168 (couverture 0.27) ; tous les libelles cites trouves | V |
| V195 | 26/10/2026 | Plus aucun nombre dans les menus, tout au tableau de bord | .claude/rules/tableau-de-bord.md:29 | V |
| V196 | 31/10/2026 | Reprendre depuis la fiche comme une nouvelle session | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.36) | ? |
| V200 | 01/11/2026 | La grille faketime reportée à la fin du logiciel | .claude/rules/outillage.md:57 | V |
| V201 | 01/11/2026 | La société peut déclarer son expert-comptable sans espace cabinet | .claude/rules/cabinets.md (expert-comptable declare) | V |
| V202 | 01/11/2026 | Le client choisit ce que voit son expert-comptable déclaré | .claude/rules/cabinets.md:57 (fenêtre, couverture 0.55) | P |
| V203 | 01/11/2026 | Rattachement automatique quand le cabinet déclaré s'inscrit sur PILIQI | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.48) | P |
| V204 | 01/11/2026 | Case « TVA sur la marge » pour les produits d'occasion | cahier/5-plan-de-construction.md:1500 (couverture 0.41) | P |
| V207 | 01/11/2026 | L'étape « premier magasin » change une fois le magasin créé | .claude/rules/comptes-et-equipe.md (liste d'etapes) ; .claude/rules/cabinets.md:38 | V |
| V208 | 01/11/2026 | Un cabinet lié voit toutes les factures du magasin | .claude/rules/comptes-et-equipe.md:57 (fenêtre, couverture 0.71) | P |
| V209 | 01/11/2026 | Étapes du courrier et de la démonstration cachées après une invitation | .claude/rules/cabinets.md:38 | V |
| V210 | 01/11/2026 | Client comptoir ni consultable ni modifiable | .claude/rules/catalogue.md:25 (fenêtre, couverture 0.32) | ? |
| V212 | 01/11/2026 | Erreur 419 à corriger, pas de rechargement de page | cahier/7-tests-de-piliqi/tests-generaux.md:1227 (page francaise d'expiration de la session) | V |
| V213 | 01/11/2026 | Tester chaque action dans un vrai navigateur, pas seulement le code | CLAUDE.md:15 et :20 (points 3 et 8) | V |
| V214 | 02/11/2026 | L'audit final repasse tous les tests, navigateur compris | .claude/rules/outillage.md:57 (fenêtre, couverture 0.45) | P |
| V215 | 02/11/2026 | Tous les tests doivent passer dès maintenant et à la fin | CLAUDE.md:13 (fenêtre, couverture 0.51) | P |
| V217 | 02/11/2026 | Documents du « Crédit appliqué » cliquables | .claude/rules/ecrans.md (numeros de documents cliquables) | V |
| V218 | 02/11/2026 | Le client accepte ou refuse son devis par un lien dans l'e-mail | .claude/rules/documents-de-vente.md:94-97 | V |
| V221 | 02/11/2026 | Modes de paiement imprimés à gauche du total TTC | .claude/rules/documents-de-vente.md:75 (couverture 0.56) ; tous les libelles cites trouves | V |
| V223 | 02/11/2026 | TVA collectée et TVA payée justes pour l'État | CLAUDE.md:197 (fenêtre, couverture 0.44) | P |
| V226 | 03/11/2026 | Télécharger les documents d'une période choisie au calendrier | .claude/rules/emails-audit-fichiers.md (telechargement par periode) | V |
| V227 | 07/11/2026 | Installer sans demander les paquets utiles à la sécurité | .claude/rules/outillage.md:25 | V |
| V228 | 08/11/2026 | Contrôler chaque fichier reçu pour protéger le logiciel | .claude/rules/emails-audit-fichiers.md (fichiers recus) | V |
| V230 | 08/11/2026 | PostgreSQL seulement, partout, et plus jamais de SQLite | CLAUDE.md:213 (fenêtre, couverture 0.52) | P |
| V231 | 09/11/2026 | Continuer dans cette session, sans en changer | .claude/rules/cabinets.md:77 (fenêtre, couverture 0.23) | ? |
| V232 | 09/11/2026 | Aucun ticket avant la validation, et un message juste | .claude/rules/societe-et-etablissements.md:116 | V |
| V233 | 09/11/2026 | Total de TVA égal à la somme des TVA par taux | .claude/rules/prix-et-tva.md:68 | V |
| V236 | 11/11/2026 | Un onglet à part pour tout ce qui est à faire vérifier par un professionnel | c/4-a-faire-verifier-par-un-professionnel.md:785 (fenêtre, couverture 0.25) | ? |
| V241 | 12/11/2026 | Le code suit les réponses de l'onglet professionnel, sans attendre aucune confirmatio | CLAUDE.md:197 (fenêtre, couverture 0.43) | P |
| V242 | 12/11/2026 | Une colonne à part pour les décisions de Claude ; « Réponse du professionnel » reste  | CLAUDE.md:197 (fenêtre, couverture 0.42) | ? |
| Q1 | 02/10/2026 | Le cahier proposait Livewire + Alpine (ou Vue + Inertia) pour les écrans ; je proposa | c/5-plan-de-construction.md:349 (fenêtre, couverture 0.23) | ? |
| Q3 | 02/10/2026 | Je vous demandais de quels « produits retournés » il s'agissait : retours des clients | .claude/rules/prix-et-tva.md:169 (couverture 0.23) | ? |
| Q4 | 02/10/2026 | Je vous demandais si les vendeurs doivent voir toutes les factures du magasin ou seul | .claude/rules/tableau-de-bord.md:14 (couverture 0.40) | P |
| Q5 | 02/10/2026 | Je vous demandais les fichiers de base de données dont vous parliez. | CLAUDE.md:185 (fenêtre, couverture 0.36) | ? |
| Q7 | 04/10/2026 | Que faire de la somme d'un retour déjà payé : (1) l'imputer sur le prochain achat du  | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.45) | P |
| Q8 | 04/10/2026 | Pour créer un produit depuis une ligne de facture d'achat, je proposais un formulaire | CLAUDE.md:185 (fenêtre, couverture 0.33) | ? |
| Q9 | 04/10/2026 | Pour vendre au comptoir alors qu'aucun ticket n'existait : (1) garder les factures et | .claude/rules/comptes-et-equipe.md:45 (fenêtre, couverture 0.40) | ? |
| Q10 | 04/10/2026 | Après vérification des règles, je confirmais ticket pour le particulier et facture po | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.43) | P |
| Q11 | 05/10/2026 | Je recommandais de garder en crédit pour le client l'excédent d'un paiement supérieur | .claude/rules/prix-et-tva.md:101 (fenêtre, couverture 0.30) | ? |
| Q14 | 06/10/2026 | Je vous demandais si les magasins vendent aussi des services (réparations) et comment | c/4-a-faire-verifier-par-un-professionnel.md:437 (fenêtre, couverture 0.25) | ? |
| Q15 | 07/10/2026 | Je vous montrais 8 recommandations tirées de mes recherches (clôtures nettes des avoi | .claude/rules/societe-et-etablissements.md:49 (fenêtre, couverture 0.20) | ? |
| Q16 | 07/10/2026 | Recommandation 3 : indiquer sur chaque ligne si elle vend un bien ou un service (caté | c/1-cahier-des-charges.md:693 (fenêtre, couverture 0.54) | P |
| Q17 | 08/10/2026 | Recommandation 8 : rendre la caisse conforme à l'article 286 du CGI (données inaltéra | .claude/feuille-de-route.md:18 (couverture 0.47) | P |
| Q18 | 08/10/2026 | Pour un produit reçu par une facture d'achat API (verrouillé), que peut-on encore mod | .claude/rules/achats-et-stock.md:57 (couverture 0.55) | P |
| Q19 | 08/10/2026 | Quelle méthode de coût pour le stock : coût moyen pondéré (CMUP) ou une autre ? | cahier/5-plan-de-construction.md:780 (couverture 0.38) | ? |
| Q20 | 09/10/2026 | Avant d'écrire le protocole, je proposais deux ajustements ; d'après le texte retenu  | CLAUDE.md:13 (fenêtre, couverture 0.42) | ? |
| Q22 | 09/10/2026 | A2 – Que peut faire un magasin suspendu ou fermé ? Recommandation : lecture seule (co | .claude/rules/societe-et-etablissements.md:18 (couverture 0.42) | P |
| Q23 | 09/10/2026 | B1 – Quel taux de TVA appliquer à une ligne de produit à la vente ? (Les options de l | c/1-cahier-des-charges.md:693 (fenêtre, couverture 0.36) | ? |
| Q24 | 09/10/2026 | B2 – Quels taux de TVA autoriser ? (Les options de la page ne sont pas conservées ; v | .claude/rules/charges-et-tva.md:25 (fenêtre, couverture 0.30) | ? |
| Q25 | 09/10/2026 | B3 – Un paiement dépasse les factures qu'il règle : que faire ? Recommandation : refu | .claude/rules/paiements-et-avoirs.md:14 (couverture 0.43) | P |
| Q26 | 09/10/2026 | B4 – Comment corriger un paiement saisi par erreur ? Recommandation : une contre-pass | .claude/rules/paiements-et-avoirs.md:33 (couverture 0.51) | P |
| Q27 | 09/10/2026 | B5 – Comment rendre l'argent d'un retour ? (Les options ne sont pas conservées ; vous | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.35) | ? |
| Q28 | 09/10/2026 | B6 – Un client a un crédit d'avoir et déjà une facture impayée : que faire ? Recomman | .claude/rules/paiements-et-avoirs.md:36 (couverture 0.60) | P |
| Q29 | 09/10/2026 | B7 – Comment fixer la date d'échéance ? Recommandation : date d'émission + délai du c | .claude/rules/documents-de-vente.md:18 (couverture 0.55) | P |
| Q30 | 09/10/2026 | B8 – À quoi sert le mode de paiement préféré du client ? Recommandation : le présélec | .claude/rules/catalogue.md:19 (couverture 0.60) | P |
| Q31 | 09/10/2026 | B9 – Quelles mentions obligatoires entre professionnels ? Recommandation : pénalités  | .claude/rules/documents-de-vente.md:27 (couverture 0.29) ; tous les libelles cites trouves | V |
| Q32 | 09/10/2026 | B10 – Comment vend un magasin en franchise en base de TVA ? Recommandation : ventes à | cahier/5-plan-de-construction.md:742 (couverture 0.37) ; tous les libelles cites trouves | V |
| Q33 | 09/10/2026 | B11 – L'identité légale est incomplète : que faire ? Recommandation : bloquer l'émiss | .claude/rules/documents-de-vente.md:17 (fenêtre, couverture 0.33) | ? |
| Q34 | 09/10/2026 | B12 – Le SIREN d'un client professionnel est-il exigé ? Recommandation : obligatoire  | .claude/rules/catalogue.md:18 (couverture 0.44) | P |
| Q35 | 09/10/2026 | B13 – Le client imprimé sur une facture émise peut-il changer ? Recommandation : fige | .claude/rules/documents-de-vente.md:13 (fenêtre, couverture 0.41) | ? |
| Q36 | 09/10/2026 | B14 – Peut-on supprimer un devis ? Recommandation : seul un devis brouillon se suppri | .claude/rules/documents-de-vente.md:81 (fenêtre, couverture 0.49) | P |
| Q37 | 09/10/2026 | B15 – Que devient un devis dont la validité est dépassée ? Recommandation : passage a | .claude/rules/documents-de-vente.md:89 (couverture 0.43) ; tous les libelles cites trouves | V |
| Q38 | 09/10/2026 | B16 – Les vendeurs voient-ils les factures des autres ? Recommandation : un vendeur n | .claude/rules/tableau-de-bord.md:14 (couverture 0.51) ; tous les libelles cites trouves | V |
| Q39 | 09/10/2026 | B17 – Quel chiffre d'affaires au tableau de bord ? Recommandation : net des avoirs, e | .claude/rules/tableau-de-bord.md:14 (couverture 0.52) | P |
| Q40 | 09/10/2026 | B18 – Que montre le relevé « Fermer ma caisse » ? Recommandation : séparément le TTC  | .claude/rules/tableau-de-bord.md:15 (couverture 0.55) | P |
| Q41 | 09/10/2026 | B19 – Peut-on supprimer un client ou un produit déjà utilisé ? Recommandation : non,  | .claude/rules/catalogue.md:21 (couverture 0.38) | ? |
| Q42 | 09/10/2026 | C1 – À quel coût sort un retour de marchandise au fournisseur ? Recommandation : au p | .claude/rules/achats-et-stock.md:43 (couverture 0.64) | P |
| Q43 | 09/10/2026 | C2 – Qui peut modifier une facture d'achat déjà validée (stock déjà entré) ? Recomman | .claude/rules/achats-et-stock.md:32 (couverture 0.46) | P |
| Q44 | 09/10/2026 | C3 – Un produit reçu par facture électronique est ensuite acheté à la main : quel fou | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.56) | P |
| Q45 | 09/10/2026 | C4 – Un brouillon de facture d'achat est supprimé : que deviennent ses nouveaux produ | .claude/rules/achats-et-stock.md:21 (fenêtre, couverture 0.60) | P |
| Q46 | 09/10/2026 | D1 – Les factures aux professionnels entrent-elles dans les clôtures de caisse ? Reco | .claude/rules/caisse-et-clotures.md:29 (fenêtre, couverture 0.60) | P |
| Q47 | 09/10/2026 | D2 – Que faire d'une journée sans aucune vente ? (Les options ne sont pas conservées  | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.49) | P |
| Q48 | 09/10/2026 | D3 – Comment se clôt la journée de caisse ? (Les options ne sont pas conservées ; vou | .claude/rules/caisse-et-clotures.md:21 (fenêtre, couverture 0.57) | P |
| Q49 | 09/10/2026 | D4 – Comment régler l'exercice comptable ? Recommandation : mois de fin d'exercice ré | .claude/rules/caisse-et-clotures.md:67 (couverture 0.50) | P |
| Q50 | 09/10/2026 | D5 – Combien de temps garder les données de caisse et les factures électroniques ? Re | .claude/rules/caisse-et-clotures.md:73 (fenêtre, couverture 0.44) | P |
| Q51 | 09/10/2026 | D6 – Que se passe-t-il à la résiliation d'un magasin ? Recommandation : clôture et ar | cahier/5-plan-de-construction.md:1050 (couverture 0.42) | P |
| Q52 | 09/10/2026 | D7 – Quelle année pour le numéro de la clôture du 31 décembre ? Recommandation : numé | .claude/rules/caisse-et-clotures.md:30 (couverture 0.44) | P |
| Q53 | 09/10/2026 | D8 – Que montre le PDF d'une facture ou d'un ticket ? Recommandation : le document ex | .claude/rules/caisse-et-clotures.md:73 (couverture 0.72) ; tous les libelles cites trouves | V |
| Q54 | 09/10/2026 | D9 – Faut-il tracer les ventes abandonnées en caisse ? Recommandation : inscrire au j | .claude/rules/caisse-et-clotures.md:61 (fenêtre, couverture 0.42) | ? |
| Q55 | 09/10/2026 | D10 – Combien de postes de caisse par magasin ? Recommandation : une seule caisse par | .claude/rules/tableau-de-bord.md:25 (fenêtre, couverture 0.41) | ? |
| Q56 | 09/10/2026 | D11 – Combien d'attestations de conformité délivrez-vous ? Recommandation : une attes | .claude/rules/caisse-et-clotures.md:89 (fenêtre, couverture 0.37) | ? |
| Q57 | 09/10/2026 | D12 – Comment le magasin signe-t-il le volet 2 de l'attestation ? Recommandation : si | .claude/rules/caisse-et-clotures.md:97 (couverture 0.46) | P |
| Q58 | 09/10/2026 | D13 – Que faire des extensions PHP de signature et d'archivage ? Recommandation : les | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.44) | P |
| Q60 | 09/10/2026 | E2 – Dans quel ordre faire la feuille de route ? Recommandation : après les correctio | .claude/feuille-de-route.md:17 (couverture 0.47) | P |
| Q61 | 09/10/2026 | E3 – Que faire des factures d'achat reçues par la plateforme ? Recommandation : impor | .claude/rules/facture-electronique.md:24 (couverture 0.66) | P |
| Q62 | 09/10/2026 | E4 – Qui peut refuser ou contester une facture reçue ? Recommandation : le propriétai | .claude/rules/facture-electronique.md:22 (couverture 0.49) | P |
| Q63 | 09/10/2026 | E5 – Comment envoyer le statut « encaissée » des factures de services ? Recommandatio | .claude/rules/facture-electronique.md:28 (couverture 0.47) ; tous les libelles cites trouves | V |
| Q65 | 09/10/2026 | E7 – Que faire des factures aux clients publics (mairies…) et aux professionnels non  | .claude/rules/facture-electronique.md:39 (couverture 0.59) | P |
| Q66 | 09/10/2026 | E8 – Que faire d'une facture rejetée par la plateforme ? Recommandation : redéposer l | .claude/rules/facture-electronique.md:58 (couverture 0.40) | P |
| Q67 | 09/10/2026 | E9 – Le crédit d'avoir compte-t-il dans le « montant déjà payé » de la facture électr | .claude/rules/facture-electronique.md:40 (couverture 0.54) ; tous les libelles cites trouves | V |
| Q70 | 09/10/2026 | E12 – Que faire des documents émis avant la connexion à SUPER PDP ? Recommandation :  | .claude/rules/facture-electronique.md:57 (couverture 0.48) | P |
| Q71 | 09/10/2026 | E13 – Que faire des ventes à 0 % (export, autoliquidation…) ? Recommandation : transm | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.37) | ? |
| Q72 | 09/10/2026 | E14 – Comment déclarer les ventes aux particuliers (e-reporting) ? Recommandation : u | .claude/rules/facture-electronique.md:57 (couverture 0.56) | P |
| Q73 | 09/10/2026 | E15 – Comment vérifier dans les tests que les envois respectent la spécification SUPE | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.32) | ? |
| Q74 | 09/10/2026 | F1 – Que faire des paquets installés mais jamais utilisés ? Recommandation : les reti | c/5-plan-de-construction.md:117 (fenêtre, couverture 0.54) | P |
| Q75 | 09/10/2026 | G1 – Une facture en retard reçoit un paiement partiel : reste-t-elle en retard ? Reco | cahier/5-plan-de-construction.md:951 (couverture 0.39) ; tous les libelles cites trouves | V |
| Q76 | 09/10/2026 | G2 – Quels plafonds d'envoi d'e-mails ? Recommandation : 60 par heure et par membre,  | .claude/rules/emails-audit-fichiers.md:14 (couverture 0.47) | P |
| Q77 | 09/10/2026 | G3 – Quel rythme pour les relances automatiques ? Recommandation : toujours dans l'or | .claude/rules/emails-audit-fichiers.md:15 (couverture 0.55) | P |
| Q78 | 09/10/2026 | G4 – Qui peut envoyer les documents par e-mail ? (Les options ne sont pas conservées  | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.40) | ? |
| Q79 | 09/10/2026 | G5 – Qui reçoit les alertes de stock bas ? Recommandation : le propriétaire, l'admini | .claude/rules/emails-audit-fichiers.md:17 (couverture 0.64) | P |
| Q80 | 09/10/2026 | H1 – Qui change le nom et l'adresse e-mail de connexion d'un membre ? Recommandation  | .claude/rules/comptes-et-equipe.md:34 (couverture 0.60) | P |
| Q81 | 09/10/2026 | H2 – Le capital social doit-il figurer sur les factures ? Recommandation : l'ajouter  | .claude/rules/documents-de-vente.md:21 (fenêtre, couverture 0.51) | P |
| Q82 | 09/10/2026 | H3 – Quelle licence déclarer pour le logiciel ? Recommandation : licence propriétaire | .claude/rules/outillage.md:25 (couverture 0.42) | P |
| Q83 | 09/10/2026 | H4 – Que faire des outils d'interface inutilisés (Vite, Tailwind CSS…) ? Recommandati | .claude/rules/outillage.md:21 (fenêtre, couverture 0.44) | P |
| Q84 | 09/10/2026 | I1 – Quelles natures d'opération proposer sur une facture ? Recommandation : d'abord  | .claude/rules/territoires-et-ventes-hors-de-france.md:41 (fenêtre, couverture 0.37) | ? |
| Q85 | 09/10/2026 | I2 – Comment vérifier le n° de TVA d'un client professionnel de l'UE ? Recommandation | .claude/rules/territoires-et-ventes-hors-de-france.md:47 (couverture 0.48) | P |
| Q86 | 09/10/2026 | I3 – Comment gérer la détaxe des voyageurs hors UE ? Recommandation : le ticket reste | cahier/4-a-faire-verifier-par-un-professionnel.md:1793 (couverture 0.49) | P |
| Q87 | 09/10/2026 | I4 – Que faire des preuves d'export et de livraison intracommunautaire ? Recommandati | .claude/rules/territoires-et-ventes-hors-de-france.md:64 (couverture 0.69) | P |
| Q88 | 09/10/2026 | J1 – Comment numéroter les factures d'une société à plusieurs magasins ? Recommandati | .claude/rules/societe-et-etablissements.md:81 (couverture 0.64) | P |
| Q92 | 09/10/2026 | J5 – Peut-on transférer des marchandises entre magasins d'une même société ? Recomman | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.47) | P |
| Q93 | 09/10/2026 | J6 – Peut-on faire un retour ou un paiement dans un autre magasin de la même société  | .claude/feuille-de-route.md:17 (couverture 0.50) | P |
| Q94 | 09/10/2026 | J7 – Le SIRET d'un magasin supprimé peut-il resservir ? Recommandation : jamais réuti | .claude/rules/societe-et-etablissements.md:117 (fenêtre, couverture 0.47) | P |
| Q95 | 09/10/2026 | J8 – Quels jours produire une clôture Z à zéro ? Recommandation : chaque jour du cale | .claude/rules/caisse-et-clotures.md:30 (couverture 0.68) | P |
| Q96 | 09/10/2026 | K1 – Un retour au fournisseur ferait passer la valeur du stock sous zéro : que faire  | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.41) | ? |
| Q97 | 09/10/2026 | K2 – Comment calculer un retour partiel sur une facture à un professionnel ? Recomman | CLAUDE.md:197 (fenêtre, couverture 0.31) | ? |
| Q98 | 09/10/2026 | K3 – Quel prix paie le client d'une vente exonérée (export, DOM, livraison intracommu | .claude/rules/prix-et-tva.md:119 (couverture 0.47) | P |
| Q99 | 09/10/2026 | K4 – Peut-on vendre après la clôture manuelle de la journée ? Recommandation : la cai | .claude/rules/caisse-et-clotures.md:21 (fenêtre, couverture 0.50) | P |
| Q101 | 09/10/2026 | K6 – Que devient un avoir sur un ticket anonyme (client comptoir) ? Recommandation :  | .claude/rules/paiements-et-avoirs.md:40 (couverture 0.54) | P |
| Q102 | 09/10/2026 | K7 – La mention d'immatriculation (RCS, RM) est-elle exigée sur les factures ? (Les o | .claude/rules/documents-de-vente.md:17 (fenêtre, couverture 0.38) | ? |
| Q103 | 09/10/2026 | K8 – Peut-on modifier un devis déjà accepté par le client ? (Les options ne sont pas  | .claude/rules/documents-de-vente.md:81 (fenêtre, couverture 0.51) | P |
| Q105 | 09/10/2026 | K10 – Qu'a-t-on le droit de corriger en redéposant une facture rejetée sous le même n | .claude/rules/facture-electronique.md:58 (couverture 0.52) | P |
| Q106 | 10/10/2026 | Vous demandiez le meilleur moteur entre MariaDB, MySQL, PostgreSQL et SQLite (SUPER P | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.23) | ? |
| Q107 | 10/10/2026 | Quand un magasin indique le SIREN d'une société qui a déjà des magasins dans PILIQI,  | .claude/rules/societe-et-etablissements.md:33 (fenêtre, couverture 0.44) | P |
| Q108 | 10/10/2026 | Quel magasin est le magasin principal d'une société, celui qui fixe les réglages comm | .claude/rules/societe-et-etablissements.md:73 (fenêtre, couverture 0.51) | P |
| Q109 | 10/10/2026 | Le SIREN d'un magasin peut-il encore changer après son premier document émis ? | .claude/feuille-de-route.md:28 (couverture 0.41) | P |
| Q111 | 11/10/2026 | Comment brancher SUPER PDP ? a) une connexion par société faite par le propriétaire,  | .claude/feuille-de-route.md:17 (couverture 0.53) ; tous les libelles cites trouves | V |
| Q112 | 11/10/2026 | Où ranger l'adresse du siège social ? a) sur la société, exigée avant une facture à u | .claude/rules/documents-de-vente.md:25 (fenêtre, couverture 0.40) | ? |
| Q113 | 11/10/2026 | Le capital social sur les factures : a) exigé pour les SARL, SAS, SA, SCA et SE avant | .claude/rules/societe-et-etablissements.md:58 (couverture 0.51) | P |
| Q114 | 11/10/2026 | Gérer la forme « Entrepreneur individuel » ? a) oui : mention « EI » contrôlée dans l | .claude/rules/societe-et-etablissements.md:58 (couverture 0.36) ; tous les libelles cites trouves | V |
| Q116 | 11/10/2026 | SIREN usurpé ou SIRET saisi par erreur : a) procédure de l'éditeur sur justificatif,  | .claude/rules/societe-et-etablissements.md:124 (couverture 0.45) | P |
| Q117 | 11/10/2026 | Qui ferme et qui rouvre un magasin ? a) l'éditeur ; b) le propriétaire avec l'éditeur | .claude/rules/societe-et-etablissements.md:22 (couverture 0.88) | P |
| Q118 | 11/10/2026 | Qui ferme et qui rouvre un magasin ? (note ajoutée au choix c) | c/5-plan-de-construction.md:2109 (fenêtre, couverture 0.56) | P |
| Q120 | 11/10/2026 | Transfert d'un établissement à une autre société : a) rien ne suit, stock sorti au co | .claude/rules/societe-et-etablissements.md:90 (couverture 0.58) | P |
| Q121 | 11/10/2026 | Que faire des factures déjà émises si le SIREN est corrigé après le premier document  | .claude/rules/societe-et-etablissements.md:85 (couverture 0.40) | P |
| Q122 | 11/10/2026 | Retirer le paquet Spatie de gestion des autorisations ? a) oui : autorisations rangée | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.30) | ? |
| Q123 | 11/10/2026 | Adresses IP et navigateurs du journal d'audit : a) actions gardées 10 ans, IP et navi | .claude/rules/emails-audit-fichiers.md:21 (fenêtre, couverture 0.58) | P |
| Q124 | 11/10/2026 | Changement légal de la date de fin d'exercice : a) procédure de l'éditeur sur procès- | .claude/rules/caisse-et-clotures.md:69 (couverture 0.59) | P |
| Q125 | 11/10/2026 | Interprétations de vos réponses sur l'architecture, point 1 : un compte appartient à  | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.52) | P |
| Q126 | 11/10/2026 | Interprétations, point 2 : un administrateur habilité agit dans toute la société, ave | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.51) | P |
| Q127 | 11/10/2026 | Interprétations 3 à 8, 10 et 11 : responsable à la place de l'administrateur de magas | .claude/feuille-de-route.md:9 (fenêtre, couverture 0.57) | P |
| Q129 | 11/10/2026 | Interprétation 12 : la double authentification des propriétaires et administrateurs e | .claude/feuille-de-route.md:9 (fenêtre, couverture 0.35) | ? |
| Q131 | 11/10/2026 | Règles déjà appliquées, points 2 à 5 : e-mail comparé en minuscules ; recherche sans  | .claude/rules/catalogue.md:33 (fenêtre, couverture 0.32) | ? |
| Q132 | 11/10/2026 | Quand faire la campagne de tests ? a) juste après l'architecture société et les lots  | .claude/feuille-de-route.md:16 (couverture 0.56) | P |
| Q133 | 11/10/2026 | Quel volume de données fictives ? a) le plus grand que cette machine tient, au-delà s | .claude/feuille-de-route.md:16 (couverture 0.84) | P |
| Q134 | 11/10/2026 | Quelle configuration tester ? a) les deux : d'abord la configuration actuelle, puis R | .claude/feuille-de-route.md:16 (couverture 0.59) | P |
| Q135 | 11/10/2026 | Composition des équipes fictives : a) par société 1 propriétaire et au moins 1 admini | cahier/5-plan-de-construction.md:1250 (couverture 0.46) | P |
| Q136 | 11/10/2026 | Qui classe la gravité des anomalies ? a) je classe et corrige, le rapport montre chaq | .claude/feuille-de-route.md:16 (couverture 0.45) | P |
| Q137 | 11/10/2026 | Comment publier les preuves ? a) après chaque palier, dans une page privée, avec leur | cahier/5-plan-de-construction.md:1253 (couverture 0.67) | P |
| Q138 | 11/10/2026 | Vente au-delà du stock : a) toujours permise ; b) toujours refusée ; c) refusée, sauf | .claude/rules/achats-et-stock.md:45 (fenêtre, couverture 0.78) | P |
| Q139 | 11/10/2026 | Remises et prix des lignes de service : a) nouvelle autorisation « accorder des remis | .claude/feuille-de-route.md:15 (couverture 0.45) | P |
| Q140 | 11/10/2026 | Demande répétée après une réponse perdue : a) chaque action porte un jeton unique, la | .claude/rules/paiements-et-avoirs.md:60 (couverture 0.73) | P |
| Q141 | 11/10/2026 | Répartition de la TVA d'un taux sur ses lignes : a) garder la répartition par cumul,  | c/4-a-faire-verifier-par-un-professionnel.md:429 (fenêtre, couverture 0.50) | P |
| Q142 | 11/10/2026 | Caisse personnelle restée ouverte : a) la clôture du jour n'est jamais bloquée, elle  | .claude/rules/caisse-et-clotures.md:23 (couverture 0.56) ; tous les libelles cites trouves | V |
| Q143 | 11/10/2026 | Caisse personnelle restée ouverte (note ajoutée au choix a). | .claude/rules/caisse-et-clotures.md:23 (couverture 0.68) | P |
| Q144 | 11/10/2026 | Je proposais de retirer le paquet Spatie (gestion des autorisations) pour un système  | .claude/feuille-de-route.md:9 (fenêtre, couverture 0.22) | ? |
| Q145 | 11/10/2026 | Qui peut mettre sur une ligne de produit un prix différent de sa fiche ? a) seulement | .claude/rules/prix-et-tva.md:55 (couverture 0.54) | P |
| Q146 | 11/10/2026 | Une personne peut-elle avoir deux caisses ouvertes ? a) non : elle ferme sa caisse d' | .claude/rules/comptes-et-equipe.md:89 (fenêtre, couverture 0.51) | P |
| Q148 | 11/10/2026 | Combien de temps garder le journal d'audit ? a) opérations, réglages et procédures 10 | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.44) | P |
| Q150 | 11/10/2026 | Après une correction exceptionnelle du SIREN : a) l'avoir reprend l'émetteur figé de  | .claude/rules/societe-et-etablissements.md:86 (couverture 0.53) | P |
| Q151 | 11/10/2026 | Fermeture temporaire d'un magasin : a) clôtures mensuelle et d'exercice et archive fi | .claude/rules/caisse-et-clotures.md:77 (couverture 0.68) | P |
| Q152 | 11/10/2026 | Un administrateur peut-il créer des vendeurs ? (réponse libre) | .claude/rules/comptes-et-equipe.md:53 (fenêtre, couverture 0.72) | P |
| Q153 | 11/10/2026 | Combien de responsables par magasin, et une personne peut-elle l'être de plusieurs ma | .claude/rules/comptes-et-equipe.md:56 (couverture 0.50) | P |
| Q154 | 11/10/2026 | Quels droits pour un responsable ? Tout le magasin, ou aussi une part de la société ? | .claude/rules/comptes-et-equipe.md:58 (couverture 0.49) | P |
| Q155 | 11/10/2026 | Qui crée les comptables et les observateurs d'un magasin ? | .claude/rules/cabinets.md:86 (couverture 1.00) | P |
| Q156 | 11/10/2026 | Un administrateur autorisé peut-il seulement nommer des responsables, ou aussi les re | .claude/rules/comptes-et-equipe.md:50 (couverture 0.92) | P |
| Q158 | 11/10/2026 | Un e-mail demandé par une personne qui perd son accès avant l'envoi part-il quand mêm | .claude/rules/comptes-et-equipe.md:98 (couverture 0.76) | P |
| Q161 | 11/10/2026 | À l'étape 5, l'expert-comptable produit-il lui-même l'export comptable ? | .claude/feuille-de-route.md:20 (couverture 0.78) | P |
| Q163 | 11/10/2026 | Faut-il le premier magasin à l'inscription (nom, code, NIC), ou l'ouvrir une fois la  | .claude/rules/societe-et-etablissements.md:34 (couverture 0.43) | P |
| Q164 | 11/10/2026 | La nomination d'un responsable par un administrateur autorisé prend-elle effet tout d | .claude/rules/comptes-et-equipe.md:52 (couverture 0.83) | P |
| Q166 | 11/10/2026 | Comment gérer une charge commune à plusieurs magasins ? | c/5-plan-de-construction.md:1465 (fenêtre, couverture 0.43) | P |
| Q167 | 11/10/2026 | Comment enregistrer les salaires ? | c/1-cahier-des-charges.md:1429 (fenêtre, couverture 0.42) | P |
| Q168 | 11/10/2026 | Quand construire les charges ? | .claude/feuille-de-route.md:9 (fenêtre, couverture 0.82) | P |
| Q169 | 11/10/2026 | Contre-passation d'un paiement sur une facture qu'un avoir avait déjà reprise : que f | .claude/rules/paiements-et-avoirs.md:34 (couverture 0.51) | P |
| Q170 | 11/10/2026 | Corriger une fiche produit existante depuis une ligne d'un brouillon de facture d'ach | .claude/rules/achats-et-stock.md:29 (fenêtre, couverture 0.50) | P |
| Q171 | 11/10/2026 | Valider une facture d'achat qui crée de nouveaux produits exige-t-il aussi le droit d | .claude/rules/achats-et-stock.md:22 (couverture 0.44) | P |
| Q173 | 11/10/2026 | Brouillon d'export rouvert après le passage du magasin en franchise : quel prix pour  | .claude/rules/documents-de-vente.md:121 (fenêtre, couverture 0.44) | P |
| Q175 | 11/10/2026 | Quand un particulier demande une facture, que se passe-t-il pour l'e-reporting ? Prop | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.47) | P |
| Q177 | 12/10/2026 | Où placer le moteur de TVA dans la feuille de route ? a) avant la campagne de tests i | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.49) | P |
| Q180 | 12/10/2026 | Prix d'un service vendu sans TVA française : a) comme un produit, le prix de référenc | .claude/rules/prix-et-tva.md:149 (fenêtre, couverture 0.38) | ? |
| Q183 | 12/10/2026 | Additionner des chiffres de plusieurs magasins ? a) oui, limités à des totaux visible | .claude/rules/territoires-et-ventes-hors-de-france.md:60 (aucun montant dans un etablissement) | V |
| Q189 | 12/10/2026 | Calcul de la TVA d'un achat et de ses retours : a) sur le total de chaque taux, puis  | .claude/rules/prix-et-tva.md:89 (couverture 0.41) | P |
| Q193 | 12/10/2026 | Huit corrections proposées au calcul de la TVA : a) je les accepte toutes (recommandé | .claude/rules/charges-et-tva.md:62 (franchise : la TVA reste dans le cout ; valeur du stock non retrouvee) | V |
| Q194 | 12/10/2026 | Huit corrections proposées au calcul de la TVA : a) je les accepte toutes (recommandé | .claude/rules/facture-electronique.md:39 (couverture 0.49) | P |
| Q195 | 12/10/2026 | Huit corrections proposées au calcul de la TVA : a) je les accepte toutes (recommandé | .claude/rules/territoires-et-ventes-hors-de-france.md:47 (VIES le jour meme ; avertissement de livraison anterieure non retrouve) | V |
| Q196 | 12/10/2026 | Huit corrections proposées au calcul de la TVA : a) je les accepte toutes (recommandé | c/1-cahier-des-charges.md:1513 (fenêtre, couverture 0.40) | ? |
| Q197 | 12/10/2026 | Huit corrections proposées au calcul de la TVA : a) je les accepte toutes (recommandé | CLAUDE.md:13 (fenêtre, couverture 0.43) | P |
| Q199 | 12/10/2026 | Huit corrections proposées au calcul de la TVA : a) je les accepte toutes (recommandé | .claude/rules/tva-exigible-et-regimes.md:56 | V |
| Q200 | 12/10/2026 | Huit corrections proposées au calcul de la TVA : a) je les accepte toutes (recommandé | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.30) | ? |
| Q201 | 12/10/2026 | Comment arrondir les achats et les charges ? Comme vos ventes, partout : chaque monta | .claude/feuille-de-route.md:9 (fenêtre, couverture 0.42) | ? |
| Q204 | 12/10/2026 | Faut-il des charges récurrentes (un modèle qui crée un brouillon chaque mois) ? | .claude/feuille-de-route.md:17 (couverture 0.38) | ? |
| Q205 | 17/10/2026 | Le motif d'une vente à 0 % se choisit-il à la main sur chaque ligne, ou vient-il auto | .claude/rules/prix-et-tva.md:121 (fenêtre, couverture 0.46) | P |
| Q206 | 17/10/2026 | L'administrateur crée-t-il l'équipe avec des autorisations toutes prêtes, ou garde-t- | .claude/rules/comptes-et-equipe.md:53 (fenêtre, couverture 0.61) | P |
| Q207 | 17/10/2026 | Un produit naît-il seulement d'une facture d'achat, ou aussi d'un inventaire d'ouvert | .claude/rules/achats-et-stock.md:22 (couverture 0.78) ; tous les libelles cites trouves | V |
| Q208 | 17/10/2026 | Qui se connecte avec un identifiant plutôt qu'avec une adresse e-mail : tous les comp | .claude/rules/comptes-et-equipe.md:25 (couverture 0.59) | P |
| Q209 | 18/10/2026 | Le calcul depuis le TTC vaut-il aussi pour les professionnels ? (a) un seul calcul po | .claude/rules/prix-et-tva.md:53 (fenêtre, couverture 0.49) | P |
| Q210 | 18/10/2026 | Quand le HT tombe sur un demi-centime exact, l'arrondit-on au centime supérieur ou in | .claude/rules/prix-et-tva.md:83 (couverture 0.64) | P |
| Q212 | 18/10/2026 | Les paiements reçus après l'émission : (a) le PDF garde les règlements reçus à l'émis | .claude/rules/documents-de-vente.md:77 (couverture 0.40) | P |
| Q213 | 18/10/2026 | Quelles colonnes sur un ticket : (a) en TTC (Référence, Désignation, Qté, PU TTC, Rem | .claude/rules/documents-de-vente.md:29 (fenêtre, couverture 0.44) | P |
| Q214 | 18/10/2026 | Quels documents l'administrateur ne crée ni n'émet jamais : (1) tickets, factures et  | .claude/rules/comptes-et-equipe.md:41 (fenêtre, couverture 0.61) | P |
| Q215 | 18/10/2026 | S'il y est autorisé, l'administrateur garde-t-il la contre-passation d'un paiement er | .claude/rules/comptes-et-equipe.md:48 (couverture 0.56) | P |
| Q216 | 18/10/2026 | S'il y est autorisé, l'administrateur peut-il fixer le prix de référence d'un service | .claude/rules/prix-et-tva.md:55 (couverture 0.46) | P |
| Q217 | 18/10/2026 | Une page qui réunit les caisses de tous les magasins dans l'espace de la société : (a | .claude/rules/caisse-et-clotures.md:62 (couverture 0.77) ; tous les libelles cites trouves | V |
| Q218 | 18/10/2026 | Format de l'identifiant de connexion : 12 chiffres dont un de contrôle (recommandé),  | .claude/rules/comptes-et-equipe.md:19 (couverture 0.65) | P |
| Q219 | 18/10/2026 | À quoi sert l'adresse e-mail d'un compte autre que le propriétaire : (1) un contact ; | .claude/rules/societe-et-etablissements.md:112 (couverture 0.50) | P |
| Q220 | 18/10/2026 | Un compte autre que le propriétaire peut-il retrouver son accès par un lien envoyé pa | .claude/rules/comptes-et-equipe.md:93 (couverture 0.64) | P |
| Q221 | 18/10/2026 | La transmission de la propriété envoie-t-elle un lien à l'adresse du futur propriétai | .claude/rules/comptes-et-equipe.md (transmission de la propriete) | V |
| Q222 | 18/10/2026 | Faut-il supprimer le refus d'un compte, le rattachement d'un compte retiré à une autr | .claude/rules/comptes-et-equipe.md:13 (fenêtre, couverture 0.46) | P |
| Q223 | 18/10/2026 | Qui redonne l'accès d'un responsable : le propriétaire seul (recommandé), ou aussi un | .claude/rules/comptes-et-equipe.md:50 (couverture 0.51) | P |
| Q224 | 18/10/2026 | « Une caisse à la fois » ne vaudra plus que pour le propriétaire, seul compte qui ven | .claude/rules/comptes-et-equipe.md:97 (couverture 0.49) ; tous les libelles cites trouves | V |
| Q225 | 18/10/2026 | À la cession ou à la fermeture définitive d'un magasin, ses comptes sont-ils retirés  | .claude/rules/societe-et-etablissements.md:89 (fenêtre, couverture 0.39) | ? |
| Q226 | 18/10/2026 | Dans le magasin de démonstration, le propriétaire et un responsable peuvent-ils créer | .claude/rules/comptes-et-equipe.md:53 (fenêtre, couverture 0.40) | ? |
| Q227 | 18/10/2026 | « Se souvenir de moi » : le retirer pour tous, propriétaire compris (recommandé) ; se | .claude/rules/comptes-et-equipe.md:32 (couverture 0.44) ; tous les libelles cites trouves | V |
| Q228 | 18/10/2026 | Mots de passe définitifs : au moins 12 caractères sans l'identifiant ni le nom (recom | .claude/rules/comptes-et-equipe.md:33 (fenêtre, couverture 0.53) | P |
| Q229 | 18/10/2026 | Compte de responsable créé par un administrateur : (a) seul le propriétaire en remet  | .claude/rules/comptes-et-equipe.md:50 (couverture 0.45) | P |
| Q230 | 18/10/2026 | Un compte qui change de rôle : (a) nouveau compte et nouvel identifiant, l'ancien ret | .claude/rules/comptes-et-equipe.md:77 (couverture 0.44) | P |
| Q231 | 18/10/2026 | Un bon d'avoir : (a) seulement à la caisse et sur un ticket du client comptoir resté  | .claude/rules/paiements-et-avoirs.md:40 (couverture 0.54) ; tous les libelles cites trouves | V |
| Q232 | 18/10/2026 | Les remboursements : (a) garder « rien n'est jamais remboursé », la clôture sans lign | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.57) | P |
| Q233 | 18/10/2026 | Baisser le prix d'une ligne avant de valider : (a) l'inscrire au journal des événemen | cahier/5-plan-de-construction.md:863 (couverture 0.48) | P |
| Q234 | 18/10/2026 | Un service réglé par un crédit d'avoir : (a) encaissé à la date de l'imputation ; (b) | .claude/rules/facture-electronique.md:36 (couverture 0.53) | P |
| Q235 | 18/10/2026 | D'autres moyens de paiement : (a) chaque magasin ajoute les siens ; (b) liste élargie | .claude/rules/paiements-et-avoirs.md:16 (couverture 0.45) ; tous les libelles cites trouves | V |
| Q236 | 18/10/2026 | Le coût et le bénéfice dans le tableau des produits : (a) seulement pour qui voit la  | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.54) | P |
| Q237 | 18/10/2026 | Retour au fournisseur : (a) seulement ce qui est encore en stock ; (b) aussi un produ | c/4-a-faire-verifier-par-un-professionnel.md:1897 (fenêtre, couverture 0.37) | ? |
| Q238 | 18/10/2026 | Un avoir fournisseur sans retour de marchandise (remise après coup, erreur de prix) : | .claude/rules/societe-et-etablissements.md:81 (fenêtre, couverture 0.59) | P |
| Q239 | 18/10/2026 | Quand saisir l'inventaire d'ouverture : (a) jusqu'à la première vente du magasin ; (b | .claude/rules/achats-et-stock.md:30 (couverture 0.64) | P |
| Q240 | 18/10/2026 | Qui saisit l'inventaire d'ouverture : (a) une personne autorisée à valider les achats | .claude/rules/achats-et-stock.md:30 (couverture 0.80) | P |
| Q243 | 18/10/2026 | Un magasin déjà fermé se cède-t-il sans être rouvert ni recontrôlé au répertoire Sire | .claude/rules/societe-et-etablissements.md:23 (couverture 0.66) | P |
| Q244 | 18/10/2026 | Avant la validation de la société, un magasin fermé peut-il se rouvrir, et se céder ? | .claude/rules/societe-et-etablissements.md:23 (couverture 0.67) | P |
| Q245 | 17/10/2026 | Le propriétaire vend-il ? Options : il ne vend jamais (recommandé), ou il vend comme  | .claude/feuille-de-route.md:17 (couverture 0.43) | P |
| Q246 | 17/10/2026 | Un vendeur qui travaille dans deux magasins de la même société : un seul compte, ou u | .claude/feuille-de-route.md:15 (couverture 0.48) ; tous les libelles cites trouves | V |
| Q247 | 17/10/2026 | Le mot de passe donné à la création : un mot de passe tiré au hasard, ou égal à l'ide | .claude/rules/comptes-et-equipe.md:17 (fenêtre, couverture 0.38) | ? |
| Q248 | 17/10/2026 | Qui redonne l'accès à un vendeur ou à un observateur : le propriétaire et le responsa | .claude/rules/comptes-et-equipe.md:90 (couverture 0.59) | P |
| Q249 | 18/10/2026 | Le mot de passe égal à l'identifiant doit-il être changé obligatoirement à la premièr | .claude/rules/comptes-et-equipe.md:86 (couverture 0.45) | P |
| Q250 | 18/10/2026 | L'avoir et le devis sont-ils des ventes, interdites au propriétaire ? (a) ni l'un ni  | .claude/rules/comptes-et-equipe.md:65 (fenêtre, couverture 0.47) | P |
| Q251 | 18/10/2026 | Qui note les preuves d'exportation et le numéro du bordereau de détaxe : avec la vent | .claude/rules/territoires-et-ventes-hors-de-france.md:68 (couverture 0.35) ; tous les libelles cites trouves | V |
| Q252 | 18/10/2026 | Contre les essais à distance du mot de passe égal à l'identifiant : (b) poste reconnu | .claude/rules/comptes-et-equipe.md:88 (couverture 0.40) | P |
| Q253 | 19/10/2026 | Que demande l'inscription ? A1 : seulement le SIREN, l'adresse e-mail et le mot de pa | cahier/5-plan-de-construction.md:1676 (couverture 0.52) | P |
| Q254 | 19/10/2026 | À qui et où envoyer la lettre ? B1 : au nom du représentant légal lu à l'INPI, à l'ad | .claude/rules/societe-et-etablissements.md:98 (couverture 0.84) | P |
| Q255 | 19/10/2026 | Que devient le SIREN pendant l'attente ? C1 : gardé 30 jours au plus après le dernier | .claude/rules/societe-et-etablissements.md:105 (fenêtre, couverture 0.73) | P |
| Q256 | 19/10/2026 | Si le courrier n'arrive pas ? D1 : un seul nouveau courrier, au plus tôt 15 jours apr | .claude/rules/societe-et-etablissements.md:102 (couverture 0.84) | P |
| Q257 | 19/10/2026 | Comment se transmet la propriété ? E2 : par un lien envoyé à l'adresse de l'administr | .claude/rules/comptes-et-equipe.md:100 (couverture 0.43) | P |
| Q258 | 19/10/2026 | Je demandais votre accord pour ajouter une bibliothèque libre qui dessine le QR code  | .claude/rules/emails-audit-fichiers.md:45 (fenêtre, couverture 0.30) | ? |
| Q259 | 19/10/2026 | Qu'est-ce qu'un cabinet ? F1 : une société PILIQI de type « cabinet », validée comme  | .claude/feuille-de-route.md:15 (couverture 0.46) ; tous les libelles cites trouves | V |
| Q260 | 19/10/2026 | Un client invité par un cabinet reçoit-il aussi la lettre recommandée ? G2 : non, l'i | .claude/rules/cabinets.md:54 (couverture 0.41) | P |
| Q261 | 19/10/2026 | Quelles autorisations par défaut pour le cabinet chez un client ? H1 : toutes les con | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.70) | P |
| Q263 | 19/10/2026 | Comment s'organisent les personnes du cabinet ? J1 : le propriétaire crée ses collabo | .claude/feuille-de-route.md:15 (couverture 0.55) | P |
| Q264 | 19/10/2026 | Quand remplir les données légales d'un client invité ? K2 : depuis l'INPI au moment o | .claude/rules/cabinets.md:55 (couverture 0.70) | P |
| Q265 | 24/10/2026 | Quel nom donner au compte du propriétaire inscrit : celui du représentant légal lu à  | .claude/rules/societe-et-etablissements.md:98 (couverture 0.40) | P |
| Q266 | 24/10/2026 | Une autre personne qui saisit le code choisit son adresse : sert-elle tout de suite à | .claude/rules/societe-et-etablissements.md:112 (couverture 0.51) ; tous les libelles cites trouves | V |
| Q267 | 24/10/2026 | À la clôture d'une inscription sans code, l'adresse du propriétaire reste-t-elle une  | .claude/rules/societe-et-etablissements.md:115 (couverture 0.83) | P |
| Q268 | 24/10/2026 | Faut-il annuler le code du courrier après plusieurs saisies fausses ? | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.27) | ? |
| Q269 | 24/10/2026 | Comment un cabinet invite-t-il un client, et que voit la personne qui reçoit l'invita | .claude/rules/cabinets.md:49 (couverture 0.82) | P |
| Q270 | 24/10/2026 | Que se passe-t-il quand le SIREN invité est celui d'une société déjà inscrite ? | .claude/rules/cabinets.md:56 (couverture 0.96) | P |
| Q271 | 24/10/2026 | Faut-il vérifier l'entreprise invitée, et lui envoyer le courrier recommandé ? | .claude/rules/cabinets.md:49 (fenêtre, couverture 0.73) | P |
| Q272 | 24/10/2026 | Dans le cabinet, qui invite les clients : le propriétaire seul, ou aussi les collabor | .claude/rules/cabinets.md:48 (couverture 0.59) | P |
| Q273 | 24/10/2026 | Comment distinguer les cabinets, les services sans stock et les commerces avec stock  | .claude/rules/societe-et-etablissements.md:125 (fenêtre, couverture 0.59) | P |
| Q274 | 24/10/2026 | La propriété d'un cabinet se transmet-elle à un collaborateur ? (a) oui ; (b) non. | .claude/rules/cabinets.md:115 (couverture 0.59) | P |
| Q275 | 24/10/2026 | Un cabinet qui n'est plus vérifié garde-t-il un accès à ses clients ? (a) aucun accès | .claude/rules/cabinets.md:42 (couverture 0.51) | P |
| Q276 | 24/10/2026 | Une demande de rattachement sans réponse expire-t-elle après 7 jours, comme l'invitat | cahier/5-plan-de-construction.md:1611 (couverture 0.69) | P |
| Q277 | 24/10/2026 | Le lien et les demandes d'une société non validée prennent-ils fin quand son inscript | .claude/rules/cabinets.md:59 (couverture 0.80) | P |
| Q278 | 24/10/2026 | Faut-il une entrée à part pour les articles fabriqués (boulangeries, restaurants, cré | c/4-a-faire-verifier-par-un-professionnel.md:1905 (fenêtre, couverture 0.37) | ? |
| Q279 | 24/10/2026 | Une société de services peut-elle un jour passer au type commerce (par une procédure  | .claude/rules/societe-et-etablissements.md:131 (couverture 0.59) | P |
| Q280 | 25/10/2026 | Un magasin d'outre-mer suit-il l'heure de Paris, ou l'heure locale de son territoire  | .claude/rules/outillage.md:45 (couverture 0.94) | P |
| Q281 | 25/10/2026 | Un délai exprimé en jours (validité d'un code…) finit-il à la même heure n jours plus | .claude/rules/outillage.md:37 (fenêtre, couverture 0.40) | ? |
| Q282 | 25/10/2026 | Pendant l'heure répétée du passage à l'heure d'hiver, faut-il préciser « (heure d'été | .claude/rules/outillage.md:52 (couverture 0.41) | P |
| Q283 | 25/10/2026 | Approuvez-vous le texte proposé par le lot T2 pour la puce « Outillage » de CLAUDE.md | CLAUDE.md:213 (couverture 0.32) ; tous les libelles cites trouves | V |
| Q284 | 25/10/2026 | Un magasin peut-il déménager d'un territoire à un autre (Guadeloupe vers Martinique)  | .claude/rules/societe-et-etablissements.md:89 (couverture 0.50) | P |
| Q285 | 25/10/2026 | Pendant une panne de l'INSEE, un magasin pas encore confirmé peut-il numéroter des ac | c/5-plan-de-construction.md:2557 (fenêtre, couverture 0.40) | ? |
| Q286 | 25/10/2026 | Que faire si le territoire d'un magasin a été mal lu au répertoire ? | .claude/rules/societe-et-etablissements.md:122 (couverture 0.64) | P |
| Q287 | 25/10/2026 | Comment calculer le HT d'un prix TTC : arrondir chaque ligne, ou garder la valeur exa | c/4-a-faire-verifier-par-un-professionnel.md:869 (fenêtre, couverture 0.54) | P |
| Q288 | 25/10/2026 | Après vos exemples (54,17 € × 4 = 216,68 €), faut-il changer le calcul et l'affichage | .claude/rules/prix-et-tva.md:85 (fenêtre, couverture 0.29) | ? |
| Q290 | 26/10/2026 | Où mettre les notes pour l'autre compte ? Branche à part sur GitHub (recommandé) ou a | CLAUDE.md:232 | V |
| Q291 | 26/10/2026 | Peut-on ajouter à l'étape 15 de CLAUDE.md : « Le fuseau par défaut de la base est fix | .claude/feuille-de-route.md:30 (couverture 0.65) | P |
| Q292 | 26/10/2026 | Le 3/10 vous aviez demandé que les messages d'un magasin ne disent pas « ce magasin » | CLAUDE.md:224 (couverture 0.21) ; tous les libelles cites trouves | V |
| Q293 | 26/10/2026 | Le 4/10 vous aviez demandé qu'aucun écran d'un magasin ne laisse deviner d'autres mag | CLAUDE.md:194 (couverture 0.46) | P |
| Q294 | 26/10/2026 | Sur quel écran avez-vous vu deux lignes du même produit ? | .claude/rules/documents-de-vente.md:126 | V |
| Q295 | 26/10/2026 | On ajoute un produit déjà présent sur une ligne remisée ou à un autre prix que sa fic | .claude/rules/documents-de-vente.md:127 (couverture 0.59) | P |
| Q296 | 26/10/2026 | Les services suivent-ils la même règle d'une seule ligne ? | .claude/rules/documents-de-vente.md:128 (couverture 0.58) | P |
| Q297 | 26/10/2026 | Qui voit quoi dans « À faire » : seulement ce que la personne peut faire, ou aussi ce | .claude/rules/tableau-de-bord.md:22 (couverture 0.42) ; tous les libelles cites trouves | V |
| Q298 | 26/10/2026 | Qui voit quoi dans « À faire », y compris l'expert-comptable ? | .claude/rules/tableau-de-bord.md:30 (couverture 0.59) ; tous les libelles cites trouves | V |
| Q299 | 26/10/2026 | Une facture d'achat porte le même produit à deux prix (10 câbles à 4,00 € HT et 2 off | .claude/rules/achats-et-stock.md:35 (couverture 0.76) | P |
| Q300 | 26/10/2026 | Un vendeur qui encaisse sans pouvoir contre-passer voit-il ses factures à encaisser ? | .claude/rules/tableau-de-bord.md:33 (couverture 0.74) | P |
| Q301 | 26/10/2026 | À quel moment un brouillon ou un devis apparaît-il dans « À faire » ? | .claude/rules/tableau-de-bord.md:20 (couverture 0.56) | P |
| Q302 | 26/10/2026 | Dans l'espace de la société, que montrer de l'« À faire » des magasins ? | .claude/rules/isolation-et-lectures.md:42 (couverture 0.48) | P |
| Q303 | 01/11/2026 | Comment l'expert-comptable déclaré reçoit-il son premier mot de passe ? Recommandé :  | .claude/rules/comptes-et-equipe.md:84 (couverture 0.43) | P |
| Q304 | 01/11/2026 | Quel contrôle du SIREN du cabinet déclaré ? Recommandé : entreprise active au réperto | .claude/rules/cabinets.md:71 (couverture 0.54) | P |
| Q305 | 01/11/2026 | Que devient le compte créé par la société quand le cabinet s'inscrit et est vérifié ? | .claude/rules/cabinets.md:73 (fenêtre, couverture 0.72) | P |
| Q306 | 01/11/2026 | Combien de cabinets et de personnes une société peut-elle déclarer ? Recommandé : un  | .claude/rules/cabinets.md:69 (fenêtre, couverture 0.43) | P |
| Q307 | 01/11/2026 | Quand un cabinet invite le SIREN d'une société inscrite comme cabinet : (a) recommand | cahier/5-plan-de-construction.md:1676 (couverture 0.36) ; tous les libelles cites trouves | V |
| Q308 | 01/11/2026 | Délai d'urgence d'une vente hors UE sans preuve de douane : (a) orange jusqu'au 30e j | .claude/rules/territoires-et-ventes-hors-de-france.md:65 (couverture 0.76) | P |
| Q309 | 01/11/2026 | Une preuve d'export reçue après la fermeture du magasin : (a) la noter quand même, ma | .claude/rules/societe-et-etablissements.md:19 (couverture 0.43) | P |
| Q310 | 01/11/2026 | Comment faire sortir de l'« À faire » ce qui n'a pas de fin (nomination par un admini | .claude/rules/comptes-et-equipe.md:52 (couverture 0.35) ; tous les libelles cites trouves | V |
| Q311 | 01/11/2026 | La phrase sous le menu du type d'activité laissait croire que les micro-entrepreneurs | .claude/rules/prix-et-tva.md:113 (fenêtre, couverture 0.31) | ? |
| Q312 | 01/11/2026 | Quand faire la TVA sur la marge ? a) avec les achats auprès de particuliers, à l'étap | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.55) | P |
| Q313 | 01/11/2026 | Comment calculer la marge ? (a) article par article, chaque article avec son prix d'a | CLAUDE.md:206 (couverture 0.51) | P |
| Q314 | 01/11/2026 | Après la correction exceptionnelle d'un SIREN, qui émet la facture rectificative, pui | .claude/rules/societe-et-etablissements.md:87 (couverture 0.54) | P |
| Q315 | 01/11/2026 | La correction du SIREN d'un cabinet d'expertise comptable est-elle permise ? a) oui,  | .claude/rules/societe-et-etablissements.md:121 (fenêtre, couverture 0.55) | P |
| Q316 | 01/11/2026 | Confirmez-vous trois choix du lot A7 : cession annulée qui laisse le magasin fermé ;  | .claude/rules/societe-et-etablissements.md:23,90 | V |
| Q317 | 01/11/2026 | Le cabinet de l'expert-comptable est déjà inscrit et vérifié. (a) recommandé : déclar | .claude/rules/comptes-et-equipe.md:33 (fenêtre, couverture 0.59) | P |
| Q318 | 01/11/2026 | Une société déjà reliée à un cabinet peut-elle déclarer directement un autre expert-c | .claude/rules/cabinets.md:65 (fenêtre, couverture 0.50) | P |
| Q319 | 01/11/2026 | Comment une société change-t-elle de cabinet déclaré (changement ou SIREN mal tapé) ? | .claude/rules/cabinets.md:49 (fenêtre, couverture 0.24) | ? |
| Q320 | 01/11/2026 | Comment le propriétaire redonne-t-il l'accès à un expert-comptable déclaré qui n'est  | .claude/rules/comptes-et-equipe.md:85 (fenêtre, couverture 0.43) | P |
| Q321 | 01/11/2026 | Le propriétaire peut-il corriger l'adresse e-mail qu'il a tapée pour une personne du  | .claude/rules/cabinets.md:49 (fenêtre, couverture 0.53) | P |
| Q322 | 01/11/2026 | Le répertoire Sirene ne donne aucun code d'activité utilisable pour le cabinet. (a) r | .claude/rules/cabinets.md:29 (fenêtre, couverture 0.52) | P |
| Q323 | 01/11/2026 | Si le lien avec le cabinet rattaché prend fin sans geste de la société (radiation, ré | .claude/rules/cabinets.md:77 (fenêtre, couverture 0.63) | P |
| Q324 | 01/11/2026 | L'avis « Nouveau client relié » envoyé au propriétaire du cabinet nomme-t-il les pers | .claude/rules/comptes-et-equipe.md:97 (fenêtre, couverture 0.47) | P |
| Q325 | 01/11/2026 | PILIQI revérifie-t-il ensuite le SIREN du cabinet déclaré ? a) non, la société reste  | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.57) | P |
| Q326 | 01/11/2026 | L'expert-comptable déclaré voit-il l'identité légale et les réglages fiscaux de la so | .claude/rules/cabinets.md:75 (couverture 0.39) ; tous les libelles cites trouves | V |
| Q327 | 01/11/2026 | Que devient une déclaration dont plus aucune personne n'a de compte actif ? a) elle a | .claude/rules/cabinets.md:73 (fenêtre, couverture 0.63) | P |
| Q328 | 01/11/2026 | Une société qui attend encore le code de son courrier peut-elle déclarer son expert-c | cahier/5-plan-de-construction.md:1676 (couverture 0.40) | P |
| Q329 | 01/11/2026 | Quand l'expert-comptable déclaré change son adresse e-mail dans son profil, faut-il l | .claude/rules/comptes-et-equipe.md:33 (fenêtre, couverture 0.59) | P |
| Q330 | 01/11/2026 | Les réglages de durée de conservation sont en commentaire dans le fichier d'exemple d | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.38) | ? |
| Q331 | 01/11/2026 | Dans la transformation d'un ticket en facture, l'avoir d'annulation créé automatiquem | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.42) | P |
| Q332 | 01/11/2026 | Retours au comptoir d'un client anonyme : a) garder le bon d'avoir, sans jamais l'aff | .claude/rules/tableau-de-bord.md:29 (fenêtre, couverture 0.36) | ? |
| Q333 | 01/11/2026 | Mon choix, à confirmer : le client comptoir sort de la liste « Clients », son adresse | .claude/rules/catalogue.md:34 (couverture 0.30) ; tous les libelles cites trouves | V |
| Q334 | 01/11/2026 | Quel outil pour les tests en navigateur ? (a) recommandé : Pest 4 et son extension «  | cahier/5-plan-de-construction.md:123 (couverture 0.19) ; tous les libelles cites trouves | V |
| Q335 | 01/11/2026 | Portée : chaque action de chaque écran, pour chaque rôle, testée en navigateur ; un b | CLAUDE.md:13 (fenêtre, couverture 0.50) | P |
| Q336 | 01/11/2026 | Question 3, l'ordre : d'abord la correction de l'erreur 419 (lot SL, après A7b), puis | .claude/feuille-de-route.md:21 (fenêtre, couverture 0.46) | P |
| Q337 | 02/11/2026 | Voulez-vous que j'ajoute la mesure de la couverture du code, qui montre ce que les te | CLAUDE.md:15 ; .claude/feuille-de-route.md:18 | V |
| Q338 | 02/11/2026 | J'expliquais qu'aujourd'hui un vendeur ordinaire ne voit pas l'alerte de ses propres  | .claude/rules/tableau-de-bord.md:14 (couverture 0.28) ; tous les libelles cites trouves | V |
| Q339 | 02/11/2026 | Quand un envoi d'e-mail échoue, PILIQI réessaie aujourd'hui après 1 minute puis 10 mi | .claude/rules/emails-audit-fichiers.md:17 (fenêtre, couverture 0.29) | ? |
| Q340 | 02/11/2026 | Voulez-vous que le bouton « Accepter / Refuser » du devis arrive plus tôt, sans atten | .claude/rules/documents-de-vente.md:92-97 | V |
| Q341 | 02/11/2026 | Le client accepte un devis alors que le stock manque. a) prévenir sans bloquer : stoc | .claude/rules/documents-de-vente.md:105 (fenêtre, couverture 0.35) | ? |
| Q342 | 02/11/2026 | Proposition 1 : aucune réservation ; chaque ligne du devis montre le stock disponible | .claude/rules/documents-de-vente.md:111 (couverture 0.21) ; tous les libelles cites trouves | V |
| Q343 | 02/11/2026 | Point 2 de la proposition : le bouton « Transformer en facture » sur la fiche du devi | .claude/rules/documents-de-vente.md:108-109 | V |
| Q344 | 02/11/2026 | Proposition 3 : la fiche et le PDF de la facture portent « Établie d'après le devis n | .claude/rules/documents-de-vente.md:109 (couverture 0.32) ; tous les libelles cites trouves | V |
| Q345 | 02/11/2026 | Proposition 4 : le devis n'est jamais supprimé ; il passe « Transformé en facture »,  | .claude/rules/documents-de-vente.md:109 (couverture 0.35) ; tous les libelles cites trouves | V |
| Q346 | 02/11/2026 | Point 5 de la proposition : la facture reprend exactement les lignes, les prix et les | .claude/rules/documents-de-vente.md:127 (couverture 0.33) ; tous les libelles cites trouves | V |
| Q347 | 03/11/2026 | C1 à C9 : calcul HT pour les professionnels ; PU HT à 4 décimales ; même calcul pour  | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.55) | P |
| Q348 | 03/11/2026 | Pour chaque taux d'une facture d'achat ou d'un avoir fournisseur, PILIQI enregistre l | .claude/feuille-de-route.md:20 (couverture 0.40) ; tous les libelles cites trouves | V |
| Q349 | 03/11/2026 | Le PU HT d'achat et le coût unitaire de l'inventaire d'ouverture s'enregistrent-ils t | .claude/rules/prix-et-tva.md:163 (couverture 0.51) | P |
| Q350 | 03/11/2026 | La correction de la TVA des achats se fait maintenant, avant la grande campagne de te | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.55) | P |
| Q351 | 03/11/2026 | Un bouton « Émettre et encaisser » sur les factures, en un ou plusieurs modes, avec l | .claude/rules/documents-de-vente.md:74 (couverture 0.48) ; tous les libelles cites trouves | V |
| Q352 | 03/11/2026 | Un « Reçu de paiement » en PDF pour chaque paiement reçu après l'émission de la factu | .claude/rules/documents-de-vente.md:77 | V |
| Q353 | 03/11/2026 | Filament charge la police et l'image des initiales depuis des sites extérieurs, qui r | .claude/rules/societe-et-etablissements.md:160 | V |
| Q354 | 03/11/2026 | Q-MAJ : faille signalée par l'audit des paquets corrigée aussitôt ; mises à jour mine | .claude/rules/outillage.md:60 ; CLAUDE.md:15 | V |
| Q355 | 03/11/2026 | Quels documents ? Ventes (factures et tickets), avoirs des clients, factures d'achat  | .claude/feuille-de-route.md:17 (couverture 0.46) | P |
| Q356 | 03/11/2026 | Sous quelle forme ? Un seul ZIP rangé par type puis par mois, avec les PDF et un réca | .claude/rules/emails-audit-fichiers.md (telechargement par periode) | V |
| Q357 | 03/11/2026 | Qui peut le faire ? Nouvelle autorisation, toujours au propriétaire et aux responsabl | .claude/feuille-de-route.md:15 (couverture 0.49) | P |
| Q358 | 03/11/2026 | Les factures d'achat : PILIQI n'a pas le PDF du fournisseur ; en attendant, une fiche | .claude/rules/achats-et-stock.md:17 (fenêtre, couverture 0.41) | ? |
| Q359 | 03/11/2026 | L'écran : dans chaque magasin, dans l'espace de la société et dans l'espace du cabine | .claude/rules/emails-audit-fichiers.md:33 (fenêtre, couverture 0.45) | P |
| Q360 | 03/11/2026 | Place : un lot à part, « EX », juste après TR et avant QA, pour que les tests en navi | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.31) | ? |
| Q361 | 03/11/2026 | Marchandise livrée avant la facture : a) strict, sans la pièce la saisie ne s'enregis | .claude/rules/achats-et-stock.md:24 (couverture 0.54) ; tous les libelles cites trouves | V |
| Q362 | 03/11/2026 | Le cabinet lié n'a pas non plus cette autorisation d'office : le propriétaire de la s | .claude/feuille-de-route.md:20 (couverture 0.48) | P |
| Q363 | 08/11/2026 | PDF qui contient du code actif (JavaScript, lancement de programme, action automatiqu | .claude/rules/emails-audit-fichiers.md:53 (couverture 0.73) | P |
| Q364 | 08/11/2026 | Photos (JPEG, PNG) : a) PILIQI réenregistre l'image sans contenu ni données personnel | .claude/rules/emails-audit-fichiers.md:49 (fenêtre, couverture 0.63) | P |
| Q372 | 09/11/2026 | Écart dans le stock trouvé par la vérification de chaque nuit (écriture faite hors de | .claude/rules/achats-et-stock.md:41 (fenêtre, couverture 0.44) | P |
| Q374 | 09/11/2026 | Envoi d'une facture à la plateforme agréée qui échoue après toutes les tentatives : a | .claude/rules/facture-electronique.md:59 ; .claude/rules/outillage.md:53 | V |
| Q375 | 09/11/2026 | Ajustements du stock à la main (casse, perte, comptage), étape 7 : (a) recommandé, to | .claude/feuille-de-route.md:22 (couverture 0.82) ; tous les libelles cites trouves | V |
| Q376 | 09/11/2026 | Heure signée des ventes sur plusieurs serveurs : a) horloge de chaque serveur tenue e | .claude/rules/outillage.md:53 (fenêtre, couverture 0.38) | ? |
| Q377 | 09/11/2026 | Si l'horloge d'un serveur est partie en avance puis a été corrigée : (a) recommandé,  | .claude/rules/outillage.md:53 (fenêtre, couverture 0.48) | P |
| Q378 | 09/11/2026 | Audit quotidien des paquets et Dependabot : GitHub ne les lit que sur main. a) oui, u | .claude/rules/outillage.md:61 | V |
| Q379 | 09/11/2026 | Accord pour écrire dans CLAUDE.md les textes du § 5.2 que j'ai proposés (garanties po | .claude/rules/outillage.md:53 | V |
| Q380 | 09/11/2026 | Le PDF de 15 lignes montre que la règle des deux prix rend une TVA trop forte avec la | .claude/feuille-de-route.md:9 (fenêtre, couverture 0.35) | ? |
| Q381 | 09/11/2026 | Les tests de mutation de la caisse prennent plusieurs heures. Garder tout maintenant  | c/5-plan-de-construction.md:225 (fenêtre, couverture 0.23) | ? |
| Q382 | 09/11/2026 | L'encadré « Vos tickets de caisse restent possibles » est faux avant la validation. L | .claude/rules/societe-et-etablissements.md:116 | V |
| Q383 | 09/11/2026 | Vous aviez demandé « pourquoi le niveau est 6 et s'il peut monter au plus strict, 10  | CLAUDE.md:15 (Psalm niveau 1 ; le niveau Larastan 10 n'est pas cite) | V |
| Q384 | 10/11/2026 | Sur les factures, avoirs et devis aux professionnels et les ventes sans TVA française | .claude/rules/prix-et-tva.md:81 (fenêtre, couverture 0.57) | P |
| Q386 | 10/11/2026 | Un cabinet suspendu peut-il retirer ses invitations encore ouvertes ? Aujourd'hui non | .claude/rules/cabinets.md:33 (fenêtre, couverture 0.42) | ? |
| Q391 | 11/11/2026 | Cabinet : les mêmes cases pour tous les magasins choisis ? Suite de votre réponse à T | .claude/rules/cabinets.md:64 (couverture 0.45) ; tous les libelles cites trouves | V |
| Q393 | 11/11/2026 | Consommer moins sans toucher aux tests ni aux relectures. 1) Les sorties longues des  | .claude/feuille-de-route.md:30 (couverture 0.20) ; tous les libelles cites trouves | V |
| Q394 | 11/11/2026 | Effort des lots et relectures (ma recommandation, citée par vous) : garder « max » se | cahier/5-plan-de-construction.md:2612 (couverture 0.17) ; tous les libelles cites trouves | V |
| Q395 | 11/11/2026 | Votre oui du 09/11 laisse un cabinet suspendu retirer ses invitations ouvertes ; la s | .claude/rules/cabinets.md:33 (fenêtre, couverture 0.46) | P |
| Q418 | 12/11/2026 | Je vous avais dit, pour la colonne « Réponse du professionnel » : « Chaque case comme | CLAUDE.md:197 (fenêtre, couverture 0.38) | ? |
| Q419 | 12/11/2026 | Je vous avais dit : « Colonne « Réponse du professionnel » : la recherche et la vérif | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.29) | ? |
| Q420 | 12/11/2026 | Après votre message de 03 h 07 (D70), je vous avais dit : « Elle est réservée au prop | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.31) | ? |
| Q421 | 12/11/2026 | Votre réponse écrite dans la ligne T1.3 porte le titre « T1.2 ». Suite de vos règles  | CLAUDE.md:197 (fenêtre, couverture 0.36) | ? |
| Q422 | 12/11/2026 | Arrondi du prorata d'un paiement partiel. Suite de vos règles T1.3 et T1.4 : un paiem | .claude/rules/prix-et-tva.md:48 (couverture 0.41) | P |
| Q423 | 12/11/2026 | Base du prorata quand un avoir a corrigé le document. Suite de vos règles T1.3 et T1. | .claude/rules/facture-electronique.md:29 (fenêtre, couverture 0.39) | ? |
| Q424 | 12/11/2026 | Export à un particulier : garder la catégorie TNT1. Suite de votre règle T2.4 : vous  | .claude/rules/territoires-et-ventes-hors-de-france.md:41 (fenêtre, couverture 0.25) | ? |
| Q425 | 12/11/2026 | Livraison vers un DOM à un particulier : catégorie d'e-reporting. Suite de vos règles | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.27) | ? |
| Q426 | 12/11/2026 | Code VATEX et texte du motif : deux champs distincts. Suite de vos règles T2.1, T2.2, | c/4-a-faire-verifier-par-un-professionnel.md:789 (fenêtre, couverture 0.22) | ? |
| Q427 | 12/11/2026 | Prestation hors de l'Union : garder la catégorie E. Suite de vos règles T2.7 et T2.8  | .claude/feuille-de-route.md:13 (fenêtre, couverture 0.35) | ? |
| Q429 | 12/11/2026 | Mentions d'exonération : facture électronique seulement, ou aussi le PDF. Suite de vo | c/4-a-faire-verifier-par-un-professionnel.md:473 (fenêtre, couverture 0.35) | ? |
| Q430 | 12/11/2026 | Textes exacts et passage au CIBS le 01/01/2027. Suite de vos règles T2.1 et T2.3 : vo | c/4-a-faire-verifier-par-un-professionnel.md:249 (fenêtre, couverture 0.24) | ? |
| Q431 | 12/11/2026 | Place du SIRET, du SIREN et du n° de TVA dans la facture électronique. Suite de votre | .claude/feuille-de-route.md:17 (couverture 0.50) | P |
| Q433 | 12/11/2026 | Société qui a opté pour les débits : ventes aux particuliers. Suite de vos règles T3. | .claude/rules/facture-electronique.md:56 (couverture 0.53) ; tous les libelles cites trouves | V |
| Q434 | 12/11/2026 | E-reporting des opérations internationales entre professionnels : code exigé. Suite d | .claude/rules/facture-electronique.md:56 (couverture 0.50) | P |
| Q435 | 12/11/2026 | Option pour les débits : texte de la mention. Suite de votre règle T3.2 : vous ajoute | cahier/4-a-faire-verifier-par-un-professionnel.md:433 (couverture 0.21) ; tous les libelles cites trouves | V |
| Q436 | 12/11/2026 | Option pour les débits : facture de biens seuls. Suite de vos règles T3.2 et T3.4 : T | .claude/rules/facture-electronique.md:49 (fenêtre, couverture 0.45) | P |
| Q437 | 12/11/2026 | Achat auprès de Monaco : e-reporting des achats. Suite de votre règle T4.5 : vous tra | .claude/rules/achats-et-stock.md:53 (couverture 0.42) | P |
| Q438 | 12/11/2026 | Vos 19 règles du 11/11 et la revue fiscale d'avant la mise en production. Le 11/11, v | .claude/feuille-de-route.md:30 (couverture 0.28) | ? |

## 5. Autres sources (hors relevé)

| Source | Contenu | Classement |
|---|---|---|
| `decisions-editeur.md` (09/10/2026, A1 à K10) | arbitrages de l'éditeur, tous relevés en Q23-Q120 | reprises, hors E6/E13 (remplacées le 11/11/2026) ; D10 « une caisse par établissement » repris en `caisse-et-clotures.md:16` |
| `decisions/reponses-complements-14-20.md` (11/10/2026) | compléments 1 à 16 | repris, sauf points 14 et 15 (G1) et preuve annulée (G4) |
| `decisions/client-comptoir-01-11.md` | client comptoir, ticket transformé | repris (`catalogue.md:35`, `paiements-et-avoirs.md:40`, `tableau-de-bord.md:35`) sauf 1a (G1) |
| `decisions/reponses-regles-ecran-26-10.md` | abandon de « ne pas dire ce magasin », « ne rien laisser deviner » | repris (`CLAUDE.md`, « Produit ») |
| `a-trancher/LISEZMOI.md` (D57-D76, T105, T122-T123, 28/11) | méthode et date des paiements | date des paiements reprise (`paiements-et-avoirs.md:20-27`) ; méthode : voir 2.2 |
| `REPRISE-2026-11-23.md` (22/11 au 08/12) | décisions de l'éditeur (nouveau PILIQI, semis arrêté, fournisseurs de la société, dépôt public) | reprises dans `CLAUDE.md` et `.claude/rules/` ; dépôt public : V59 remplacée |
| `nouveau-piliqi/` | comptes rendus d'agents et à-faire | aucune décision nouvelle de l'éditeur ; « Q3 (éditeur) : ni cabinet ni expert-comptable déclaré ne voient les graphiques » repris (`comptes-et-equipe.md`, `cabinets.md`) |
