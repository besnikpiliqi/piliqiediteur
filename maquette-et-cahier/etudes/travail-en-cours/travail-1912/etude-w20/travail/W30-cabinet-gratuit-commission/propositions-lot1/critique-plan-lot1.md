# Critique adverse du plan du lot 1 (W30 : commission du paiement en ligne, cabinet gratuit, place des dépôts du cabinet)

## Ce qui a été lu

- **Dossier des propositions** : `plan-lot1.json` (135 entrées), `couverture-lot1.tsv` (551 lignes), `questions-lot1.md` (QW30-1), `outils/controle.py` et ses essais.
- **Dossier d'étude** : `decisions-de-claude.md` (Q1–Q13, P1–P8, K1–K8, C1–C23), `decision-editeur-23-12-gratuit-et-commission.md`, `critique-cabinet.md`, `releve-regles-cabinet.md`, `deontologie-gratuite-sans-condition.md` et les copies de `dl/`.
- **Dépôt (84734c3d)** : chaque ligne visée et ses voisines dans `.claude/rules/`, `CLAUDE.md` et `.claude/feuille-de-route.md`.

Rien n'a été corrigé : le plan et l'outil restent tels quels.

**Verdict : le plan ne passe pas en l'état.** Il a 7 défauts bloquants et 19 non bloquants.

---

## Défauts bloquants

### B1. place-des-documents, ligne 26 : le plan ajoute des tests sans retirer ceux qu'il contredit

- **Fichier** : `.claude/rules/place-des-documents.md`, ligne 26 (pd26).
- **Défaut** : la ligne garde deux tests qui disent le contraire des tests que le plan ajoute :
  - dans la liste des envois qui ne comptent jamais : « dépôt du cabinet lié et de l'expert-comptable déclaré chez un client, sans un mot sur la place » ;
  - plus loin : « un cabinet d'expertise comptable au-delà de 1 Go … tant que son abonnement ne fixe pas sa place comprise ».

  Le relevé C30 demandait de retirer les deux.
- **Correction** :
  - ôter le dépôt du cabinet et de l'expert-comptable déclaré de la liste des envois qui ne comptent jamais ;
  - y garder seulement les natures de la ligne 14, même quand le cabinet les dépose (K8) ;
  - ôter « tant que son abonnement ne fixe pas sa place comprise » ;
  - puis ajouter les tests prévus. Le fichier a 19 699 caractères de marge, la place ne manque pas.

### B2. place-des-documents, ligne 23 : le texte proposé ferait refuser les dépôts du cabinet

- **Fichier** : `.claude/rules/place-des-documents.md`, ligne 23 (pd23).
- **Défaut** :
  - La ligne 23 dit que, dès la fin de « Stockage », « chaque envoi qui compte se refuse ».
  - Le plan y ajoute : « les dépôts du cabinet suivent la même règle après le retrait de « Stockage » ». Lu avec la ligne, cela veut dire qu'ils sont refusés.
  - C'est le contraire de ce qu'a dit l'éditeur : « le comptable peut mettre toujours » et « c'est le compte du client se remplit ».
  - L'expert-comptable déclaré est oublié.
  - Le message de confirmation du retrait, « aucun nouveau document ne se déposera », devient faux pour un client dont le cabinet continue de déposer.
- **Correction** :
  - écrire : « … chaque envoi qui compte se refuse …, hors un dépôt du cabinet lié ou de l'expert-comptable déclaré chez le client, compté et jamais refusé » (relevé C28) ;
  - dans les deux messages de la ligne, parler des « dépôts de la société » ou de « vos nouveaux dépôts ».

### B3. Alerte « pleine » fausse, seuils non notés pour un dépôt du cabinet

- **Fichiers** :
  - `.claude/rules/place-des-documents.md`, ligne 21 (pd21) ;
  - `.claude/rules/vitesse-et-tables-de-totaux.md`, ligne 97 (vt97).
- **Défaut** :
  - **pd21** fait partir l'alerte « pleine » « au premier dépôt du cabinet qui atteint la place comprise ». Or le seul texte de cette alerte est « La place de vos documents déposés est pleine : un envoi a été refusé ». Aucun envoi n'a été refusé : l'alerte dirait une chose fausse. L'expert-comptable déclaré est aussi oublié.
  - **vt97** dit seulement que la fonction « rend toujours oui » pour un envoi du cabinet. Il ne dit pas qu'elle note le seuil de 80 % et celui de la place pleine (relevé C31).
- **Correction** :
  - pd21 : écrire un texte propre à ce cas, par exemple « La place de vos documents déposés est pleine : vos prochains dépôts seront refusés ; ceux de votre cabinet comptable continuent. Rien ne s'efface. ». Il nomme le cabinet lié et l'expert-comptable déclaré.
  - vt97 : ajouter « … et y note chaque seuil atteint ». Le verrou et le contexte sont traités en B4.

### B4. Isolation : l'écriture du cabinet lié dans la place de son client n'est ni écrite ni possible telle que vt97 la décrit (protocole n° 2)

- **Fichiers** :
  - `.claude/rules/vitesse-et-tables-de-totaux.md`, ligne 97 (vt97) ;
  - `.claude/rules/isolation-cabinets.md` (la couverture laisse la ligne 33 « inchangée », D4) ;
  - `.claude/rules/tables-de-la-base.md`, sécurité au niveau des lignes (RLS) de `place_documents` (tb146 et tb226 n'en parlent pas).
- **Défaut** :
  - vt97 dit aujourd'hui que chaque fonction de `place_documents` « verrouille … la ligne de la société du contexte (`FOR UPDATE`) ». Il dit aussi que « l'alerte d'un seuil noté part après la transaction, dans le contexte de la société ».
  - Le cabinet lié travaille chez son client depuis son propre espace, « par le lien actif » (`isolation-cabinets.md`, lignes 29 et 30). Telle quelle, la fonction verrouillerait donc et changerait la ligne du cabinet, pas celle du client.
  - Pour l'expert-comptable déclaré, rien ne change : il dépose dans le contexte de la société (`isolation-cabinets.md`, ligne 66).
  - Pour le cabinet lié, il s'agit d'une écriture hors de sa portée. La couverture ne l'a regardée que comme une lecture. Aucune entrée ne dit :
    - par quoi passe cette écriture ;
    - à quelle condition (lien actif, cabinet actif) ;
    - ce qu'elle rend au cabinet (rien : ni la place, ni le pourcentage, ni le seuil) ;
    - dans quel contexte part l'alerte (celui du client) ;
    - comment la RLS la permet sans ouvrir la lecture ;
    - quel test la couvre.
- **Correction** :
  - **vt97** : « pour un dépôt du cabinet lié, la fonction verrouille et change la ligne de la société du lien actif, jamais celle du contexte ; l'alerte part dans le contexte de cette société ».
  - **`isolation-cabinets.md`** : une entrée qui ajoute cette écriture à la liste des écritures par le lien actif. Elle passe par la seule fonction `SECURITY DEFINER`, ne rend rien au cabinet et s'inscrit au journal d'audit.
  - **`tables-de-la-base.md`** : l'entrée qui lui répond pour la RLS de `place_documents`.
  - **Tests** : cabinet sans lien, lien terminé, autre client, lecture de la place refusée au cabinet, ligne du cabinet inchangée, `app:verifier-isolation`.

### B5. L'onglet « Commissions » de l'éditeur ne montre pas « tous ces commissions »

- **Fichiers** :
  - nouveau `commission-paiement-en-ligne.md`, règle (11) ;
  - `.claude/rules/administration-de-l-editeur.md` (ad46, ad69, ad97) ;
  - `.claude/rules/isolation-et-lectures.md`, ligne 81 ;
  - `.claude/rules/tables-de-la-base.md`, ligne 146 (tb146) ;
  - DROIT-e.
- **Défaut** :
  - L'éditeur a dit : « tous ces comission doit etre afficher dans l'escpace editeur ». La compréhension notée à côté de ses mots est « liste, totaux par mois et par société ».
  - La règle (11), tb146 et DROIT-e ne lisent que `commissions_mois`, c'est-à-dire un total par société et par mois, jamais une commission.
  - Q4 (« ne montre que la référence PILIQI, jamais un identifiant Stripe ») suppose pourtant une ligne par commission. Q3 (société, mois, nombre, montant, état) dit le contraire. Le plan tranche sans signaler ce conflit.
  - La règle (11) exclut aussi « un établissement ». Pourtant la facture du mois (règle 4) liste chaque paiement avec son établissement, et l'éditeur lit déjà les factures de PILIQI avec leurs lignes (`administration-de-l-editeur.md`, ligne 97).
- **Correction**, au choix :
  - lister chaque commission par un index (date, société, code de l'établissement tel que la facture le montre, référence PILIQI, HT, retenu, rendu, état), avec les totaux par mois et par société, et écrire l'exception d'isolation qui va avec (ligne 81) ;
  - ou soumettre le conflit à l'éditeur dans une question QW30-2.

  Dans les deux cas : jamais de client, jamais d'identifiant Stripe, et chaque lecture au journal de l'éditeur.

### B6. Renvois laissés vers une règle que le lot 1 réécrit (« Un cabinet d'expertise comptable a son abonnement à part »)

- **Fichiers** :
  - `.claude/rules/abonnements.md`, ligne 20 (ab20) ;
  - `.claude/rules/cabinets.md`, ligne 35.
- **Défaut** :
  - af27 réécrit la règle qui commence par « Un cabinet d'expertise comptable a son abonnement à part ». ab15 et cb97 corrigent leurs renvois vers elle, mais deux renvois restent :
    - ab20 change « suivant sa page dédiée » mais garde « (voir … « Un cabinet d'expertise comptable a son abonnement à part ») » ;
    - la couverture range `cabinets.md`, ligne 35, au lot 2 (A4, B28), alors que ce renvoi relève du lot 1. La ligne envoie toujours vers « son abonnement à part ».
  - Ce sont des lignes touchées que le plan oublie. L'outil de contrôle ne cherche pas cette formule (N17).
- **Correction** :
  - ab20 remplace aussi le renvoi par « (voir « Abonnements · forfait et fonctions », « Un cabinet d'expertise comptable ») » ;
  - ajouter une entrée pour `cabinets.md`, ligne 35, qui ne change que ce renvoi, à longueur égale ou plus courte (le fichier n'a que 537 caractères de marge), et laisse le reste au lot 2.

### B7. ab82 écrit un prix futur du cabinet que l'éditeur n'a pas décidé

- **Fichier** : `.claude/rules/abonnements.md`, ligne 82 (ab82).
- **Défaut** :
  - La phrase « un prix donné un jour au cabinet est un changement de prix, annoncé de même » prévoit que le cabinet paiera un jour.
  - L'éditeur a dit « laisser tout gratuite pour toujours » et « pour le comptable tout est gratuit ». Le plan fixe donc une règle de prix sans lui, contre ses mots, et sans marque.
- **Correction** :
  - retirer cette demi-phrase ;
  - ab82 n'ajoute que « commission » à la liste des lignes de prix datées ;
  - un changement du prix de la commission, qui touche aussi le cabinet, s'annonce comme tout changement de prix. `tableau-de-bord.md`, ligne 59, garde « changement de prix annoncé » pour un cabinet (relevé C34).

---

## Défauts non bloquants

### N1. La commission arrive avant la facturation de PILIQI (ordre des étapes, Q24.5)

- **Fichiers** :
  - `.claude/rules/nouveau-piliqi.md`, ligne 31 (np31) ;
  - `.claude/feuille-de-route.md`, lignes 26 et 27 (fr26, fr27) ;
  - nouveau fichier, règles (3), (4) et (13).
- **Défaut** :
  - np31 met la commission dans le lot du compte Stripe (L82, étape 11). La facture du mois, sa TVA et le solde de `4711` dépendent pourtant de la facturation de PILIQI, qui vient à l'étape 12.
  - L'étape 12 attend l'accord de l'éditeur sur sa plateforme (Q24.5, encore ouverte : `abonnements.md`, lignes 15 et 53).
  - Le lot L82 coderait donc une retenue sans la facture qui la justifie (CGI, art. 289, I, 3), et ses tests ne pourraient pas couvrir la facture.
  - Ce défaut n'est pas bloquant : la mise en production (étape 15) vient après l'étape 12, donc aucune société réelle ne serait touchée.
- **Correction** :
  - écrire dans la règle (3) que `application_fee_amount` vaut 0 tant que la facturation de PILIQI (étape 12, plateforme de Q24.5) ne marche pas ;
  - ou mettre la retenue et sa facture dans le lot du forfait (L83), et dire la même chose dans np31, fr26 et fr27.

### N2. af53 renvoie à un fichier d'étude qui contient du lot 2

- **Fichier** : `.claude/rules/abonnements-formules.md`, ligne 53 (af53).
- **Défaut** :
  - Le texte des conditions générales renvoie à `deontologie-gratuite-sans-condition.md`, § 4.2. Ce fichier d'étude n'est pas dans le dépôt.
  - Ce paragraphe contient du lot 2 : seuls les clients liés, la fin du lien, plus de nouvelle facture.
  - Une règle ne cite jamais un document de travail.
- **Correction** : écrire dans af53 seulement les phrases du lot 1, sans renvoi à l'étude, et garder « sans jamais « validé par l'Ordre » ».

### N3. Le premier point de C12 est perdu

- **Fichier** : `.claude/rules/cabinets.md`, ligne 52 (la couverture dit « sans objet »).
- **Défaut** : C12 demandait aussi que la page d'invitation dise au client que les dépôts de son cabinet comptent dans sa place (§ 4.3). Aucune entrée ne le reprend.
- **Correction** : une phrase courte sur la page d'invitation, ou sur la page « Abonnement » du client : « les documents que votre cabinet dépose comptent dans votre place ».

### N4. Prix écrits en dur dans des textes affichés

- **Entrées** :
  - in24 : la case d'acceptation dit « J'accepte que Stripe retienne pour PILIQI 0,20 € HT par paiement réussi, en plus de ses frais. » ;
  - ec96 : « 0,20 € HT, en plus des frais de Stripe » ;
  - af26, af30 et de40 : la bulle « i » de « Paiement par lien » « annonce la commission », sans texte ni source du montant.
- **Défaut** :
  - La règle (3) veut que le prix soit lu dans `tarifs_abonnement` ou `tarifs_propres`, 0 € compris, et jamais écrit dans le code.
  - Le montant retenu vaut 0,24 € ou 0,22 € selon le territoire.
- **Correction** :
  - mettre « [prix HT] » et « [retenu TTC] », lus au moment de l'affichage, dans la case et dans le texte de la bulle, avec ce texte écrit ;
  - ajouter un test au prix d'un forfait propre et un test à 0 €.

### N5. Date du prix : création de la session ou paiement ?

- **Fichiers** : nouveau fichier, règle (3), et DROIT-a.
- **Défaut** :
  - La règle (3) prend le prix et la TVA « à la date du paiement ».
  - DROIT-a dit que « le montant se fixe à la création de la session ».
  - Si le prix ou le taux change entre la session et le paiement, la somme retenue ne correspond plus au prix ni au taux du jour du paiement. P2 fixe le montant et le territoire, pas cette date.
- **Correction** :
  - garder la TVA du jour du paiement ;
  - écrire qu'une session encore ouverte à la date d'un changement de prix ou de taux expire et se recrée ;
  - ajouter le test qui va avec.

### N6. Commission trouvée la nuit pour un mois déjà facturé

- **Fichier** : nouveau fichier, règle (12).
- **Défaut** : la règle dit « une commission manquante se crée », mais pas quelle facture la porte quand son mois est déjà facturé. La TVA était pourtant exigible dès la retenue (DROIT-f).
- **Correction** : dire si elle va sur la facture du mois en cours, avec sa date de retenue, ou sur une facture complémentaire, et ajouter le test.

### N7. pd25 perd des règles du cabinet

- **Fichier** : `.claude/rules/place-des-documents.md`, ligne 25 (pd25).
- **Défaut** : la réécriture efface trois choses :
  - la liste de ce qui compte dans la place du cabinet : ses pièces, les pièces jointes de ses échanges, celles que ses clients y mettent, les dépôts de son équipe dans ses dossiers ;
  - « aucune alerte » ;
  - « « [x] utilisés », sans barre ».

  La ligne 26 garde pourtant le test « la pièce jointe d'un client dans un fil du cabinet … comptée dans la place du cabinet ».
- **Correction** : garder ces trois points et ne remplacer que :
  - « dont l'abonnement est à part » ;
  - « tant que son abonnement ne fixe pas sa place comprise » ;
  - « ne compte dans aucune place », qui devient « compte chez ce client ».

### N8. Deux autres refus de dépôt n'ont pas l'exception du cabinet

- **Fichier** : `.claude/rules/abonnements-formules.md`, ligne 56 (« Stockage », aucune entrée) et ligne 53 (« le refus d'un dépôt », dans les conditions générales).
- **Défaut** : les deux lignes laissent croire que tout dépôt au-delà de la place se refuse.
- **Correction** : écrire « les dépôts de la société », avec l'exception du cabinet lié et de l'expert-comptable déclaré.

### N9. Marques des décisions

- **Entrées** : ab82, pd21, pd23, vt97, cb101 et d'autres.
- **Défaut** :
  - P1–P8 et la décision sur la place sont des décisions de l'éditeur. Elles s'ajoutent pourtant à des lignes qui se terminent par « (décision de Claude, option recommandée) ».
  - La plupart des entrées ne disent pas comment séparer les marques. af27 le fait bien.
  - L'outil ne contrôle pas les marques (N17).
- **Correction** : chaque entrée précise la marque de la partie qu'elle ajoute :
  - une décision de l'éditeur s'écrit sans marque de Claude ;
  - la marque de Claude reste seulement sur la partie qu'elle couvre.

### N10. Comptes de la société

- **Fichiers** : nouveau fichier, règle (13) ; DROIT-c ; ch32.
- **Défaut** :
  - `44566` ne vaut pas dans plusieurs cas, où tout le montant retenu est une charge :
    - une société en franchise en base ;
    - une société en Guyane, à Mayotte ou dans une collectivité de l'article 74.
  - La règle (13) impute la facture d'office. Or les factures de PILIQI s'importent « en charge comme toute charge » (`abonnements.md`, ligne 38 ; ch21, ch32).
  - Rien ne dit ce que devient `4711` sans la fonction « Charges ». Dans ce cas, la facture reste dans les factures reçues (`abonnements.md`, ligne 54). La clôture est refusée tant que `4711` n'est pas soldé (`comptabilite-cloture-banque-et-tresorerie.md`, ligne 40).
- **Correction** :
  - écrire le cas sans TVA déductible ;
  - faire solder `4711` à l'import en charge ;
  - dire ce qui se passe sans « Charges » ;
  - garder la vérification par un expert-comptable (W30-5), en y ajoutant le choix entre `6278` et `6511` (« Abonnements et logiciels »).

### N11. Écrans nouveaux sans image acceptée (protocole n° 8)

- **Défaut** : aucune entrée ne dit que ces écrans attendent l'image acceptée par l'éditeur :
  - l'onglet « Commissions » de l'éditeur ;
  - la case d'acceptation à la connexion ;
  - le PDF de la facture des commissions ;
  - la page « Abonnement » du cabinet ;
  - la barre de la place au-delà de 100 % ;
  - le nouveau texte de l'alerte « pleine ».
- **Correction** : une entrée dans `nouveau-piliqi.md` ou dans la feuille de route qui liste ces écrans comme en attente d'image.

### N12. Source du territoire incomplète

- **Où** : règle (6) du nouveau fichier ; P2 ; DROIT-b ; W30-4.
- **Défaut** :
  - Le plan cite seulement BOI-TVA-GEO-20-40, qui ne vise que les collectivités de l'article 73.
  - Ce texte confirme bien que la TVA est due par le prestataire pour la Guadeloupe, la Martinique et La Réunion, et qu'il n'y en a pas pour la Guyane et Mayotte.
  - Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon relèvent d'un autre texte : BOI-TVA-CHAMP-20-10, remarque 3. Sa copie est dans `dl/b-champ.txt`.
- **Correction** : ajouter BOI-TVA-CHAMP-20-10 à la règle (6), à DROIT-b et à W30-4.

### N13. BR-CO-17 sans copie officielle, et l'argument de l'article 242 nonies A trop fort

- **Où** : règle (5) du nouveau fichier ; DROIT-a ; W30-3 ; QW30-1.
- **Défaut** :
  - L'annexe 7 des spécifications externes (BR-CO-17, G1.53) n'a pas de copie lisible dans `dl/` :
    - `i-fe.txt` est une page « introuvable » d'un autre site ;
    - `conc.xlsx` ne s'ouvre pas : ce n'est pas un vrai fichier xlsx.
  - Ce que publient les règles Peppol va dans le sens du plan (montant de TVA par catégorie = base × taux, arrondi à deux décimales). C'est à confirmer sur l'annexe 7.
  - L'article 242 nonies A, I, 11° impose un total par taux. Il n'interdit pas, à lui seul, un arrondi ligne par ligne. « La TVA ligne par ligne est refusée » ne peut donc s'appuyer que sur BR-CO-17.
- **Correction** : enregistrer une copie de l'annexe 7 prise sur impots.gouv.fr et reformuler DROIT-a.

### N14. Recodification de la TVA dans le CIBS non mentionnée

- **Où** : règles (5) et (6) du nouveau fichier ; DROIT-a, DROIT-b, DROIT-f ; W30-2 à W30-4.
- **Défaut** :
  - Le plan cite seulement le CGI : articles 259, 269, 283, 294 et 296.
  - Or l'ordonnance n° 2025-1247 du 17 décembre 2025 fait passer ces articles dans le code des impositions sur les biens et services à partir du 1er janvier 2027 (BOI-RES-TVA-000253, copie dans `dl/b-cibs.txt`).
  - Le même rescrit garde au CGI le format et la transmission des factures (art. 289), et laisse en vigueur l'annexe II jusqu'à ce que la partie réglementaire la reprenne.
  - Le dépôt cite déjà l'article du CIBS, ou « article du CIBS relu au lot qui le code » (par exemple `achats-et-stock.md`, ligne 99 ; `charges-et-tva.md`, ligne 95). Le plan n'en dit pas un mot.
- **Correction** : à chaque article des règles (5) et (6) et de W30-2 à W30-4, ajouter l'article du CIBS ou la mention « article du CIBS relu au lot qui le code ».

### N15. QW30-1, option a : le virement de secours n'a ni coordonnées ni cas du compte déconnecté

- **Fichier** : `questions-lot1.md` (QW30-1).
- **Défaut** :
  - Au bout de trente jours, « l'éditeur rembourse par virement ». Mais PILIQI n'a l'IBAN ni de la société ni du cabinet, et la façon de recueillir ce nouveau renseignement n'est écrite nulle part.
  - Le remboursement partiel chez Stripe échoue aussi si le compte de la société a été déconnecté entre-temps. Ce cas n'est pas écrit.
- **Correction** :
  - dire d'où viennent les coordonnées, par exemple saisies par le propriétaire au moment du virement puis effacées, ou prévoir un autre secours ;
  - écrire le cas du compte déconnecté et son test.

  Ce n'est pas un prix : la question reste juste dans sa forme.

### N16. Notifications `application_fee.*` et clé restreinte

- **Entrées** : ab93 (`abonnements.md`, ligne 93) et ad73 (`administration-de-l-editeur.md`, ligne 73).
- **Défaut** :
  - La ligne 93 lit « la seule facture ou le seul moyen de paiement que nomme la notification, par son uuid ». Une commission chez Stripe ne porte pas d'uuid de PILIQI.
  - ab93 dit de trouver la commission « sur l'unicité de son identifiant », sans dire dans quelle portée.
  - Une recherche par `fee_…` dans tout le logiciel serait une unicité qui n'est pas dans la liste fermée du protocole n° 2. Et la règle (1) ne déclare aucune unicité sur cet identifiant.
  - ad73 ne parle que du tableau de bord. Il oublie les droits de la clé restreinte sur `application_fee` : lecture, et écriture pour les remboursements partiels.
- **Correction** :
  - trouver la société par l'identifiant du compte connecté de la notification, qui est déjà une unicité voulue ;
  - puis trouver la commission par une unicité (societe_id, identifiant de la commission chez Stripe), déclarée dans la règle (1) ;
  - ajouter à ad73 les droits de la clé restreinte.

### N17. L'outil de contrôle laisse passer des erreurs (manques prouvés)

- **Fichier** : `outils/controle.py`.
- **Méthode** : chaque faux JSON a été passé avec `essais/essai-complet.json`, qui seul donne « AUCUNE ERREUR ». Le défaut planté est ainsi isolé. Chaque cas ci-dessous donne pourtant « AUCUNE ERREUR » :
  1. un nouveau fichier avec l'en-tête `---\npaths:\n---`, sans aucun chemin ;
  2. une date de décision (« du 24/12 ») et une citation de l'éditeur dans un « apres » ;
  3. une entrée « fin » dans `lois-a-relire.md`, qui ne doit plus recevoir d'entrée nouvelle (elles vont dans `lois-a-relire-suite.md`) ;
  4. le remplacement d'une autre entrée de `lois-a-relire.md` par « déplacé », donc une règle perdue ;
  5. la ligne du tableau d'un nouveau fichier ajoutée en « fin » de `CLAUDE.md`, hors du tableau : elle est acceptée comme « sa ligne dans le tableau » ;
  6. une entrée dont « apres » est identique à « avant » ;
  7. « « Paiement par lien » (vingt euros) » laissé dans `abonnements-formules.md`, ligne 19 : le motif ne voit que « « Paiement par lien », 20 € » ;
  8. « les neuf fonctions » ajoutées dans `abonnements-formules.md` : seule la ligne 68 de `CLAUDE.md` est contrôlée ;
  9. un identifiant de modèle d'IA d'une autre forme que celle que cherche le motif ;
  10. une décision P (de l'éditeur) marquée « décision de Claude, option recommandée » ;
  11. une question QW30-9 citée seulement dans la raison, alors qu'elle n'existe pas.

  L'outil ne cherche pas non plus les restes de « page dédiée » et de « abonnement à part », ce qui laisse passer B6.

  Le code de sortie n'est pas en cause : dans les premiers essais, le `code=0` affiché était celui de `tail`.
- **Correction** : ajouter ces contrôles, chacun avec un essai dans `outils/essais/` qui doit échouer.

### N18. Format du plan différent du format des propositions

- **Fichier** : `plan-lot1.json`.
- **Défaut** :
  - La clé « ligne » vaut « nouveau:commission-paiement-en-ligne.md ».
  - Six entrées visent le même nouveau fichier, alors que `controle.py` refuse deux entrées « nouveau » pour un même fichier.
- **Correction** : dans le JSON final, une seule entrée « nouveau » par fichier, avec « ligne » égale à « nouveau » exactement.

### N19. Petits points

- **`integrations-et-paiement-en-ligne.md`, ligne 16** : « elle paie elle-même ses commissions à Stripe » se confond avec la commission de PILIQI. Écrire « ses frais à Stripe ».
- **td59** (« jamais pour un cabinet ») : garder l'entrée « changement de prix annoncé » pour le cabinet (relevé C34).
- **`CLAUDE.md`** (facultatif) : ajouter le rappel « une commission par paiement en ligne, pour toute société, cabinet compris ».

---

## Vérifié et trouvé juste

- **Débuts de ligne** : pour chaque entrée numérotée, le début de la ligne correspond à la ligne du dépôt (84734c3d). Aucun écart.
- **Restes couverts** : chaque « Paiement par lien » encore présent comme fonction (af19, af26, af44, af54, al42, in34, fr26), chaque « neuf fonctions » et chaque « page dédiée » ont leur entrée. Seuls restent les renvois à « son abonnement à part » de B6.
- **Exemple d'af54** : (15 × 77 + 15 × 79) / 30 = 78,00 € ; lignes à 79,50 € ; plafond à −1,50 €.
- **Montants de P2** : 0,24 €, 0,22 € et 0,20 €. L'arrondi au centime supérieur garantit qu'avec un forfait propre, la somme retenue n'est jamais inférieure au TTC (0,15 € à 8,5 % donne 0,16275 €).
- **Droit**, d'après les copies officielles de `dl/` :
  - lieu de la prestation entre assujettis (CGI, art. 259, 1°) ;
  - TVA due par le prestataire entre la métropole et la Guadeloupe, la Martinique et La Réunion (BOI-TVA-GEO-20-40) ;
  - exigibilité à l'encaissement (art. 269, 2, c) ;
  - facture récapitulative du mois, établie quelques jours après la fin du mois (BOI-TVA-DECLA-30-20-10-40, § 97–98) ;
  - TVA par taux (BOI-TVA-DECLA-30-20-20-10, § 300–330).

  La mention du CIBS reste à ajouter (N14).
- **Lot 2** : aucune entrée ne fait entrer directement du lot 2 dans le lot 1. af28 et cb101 renvoient explicitement leur partie au lot 2. Le seul glissement est indirect : le renvoi d'af53 au § 4.2 (N2).
- **Prix** : aucune question posée à l'éditeur ne porte sur un prix, et le seul prix nouveau, 0,20 € HT, vient de lui. ab82, en revanche, fixe une règle de prix sans lui (B7).
- **Tailles** (`wc -m` sur chaque fichier visé) :
  - `cabinets.md` : 537 caractères de marge, et B6 n'y ajoute rien ;
  - `lois-a-relire.md` : 389 caractères de marge, lr203 ajoute au plus 80 ;
  - tous les autres fichiers visés gardent plus de 2 000 caractères de marge avant les ajouts. Les plus serrés sont `vitesse-et-tables-de-totaux.md` (2 190) et `tables-de-la-base.md` (2 552), dont les ajouts annoncés tiennent dans la marge.
