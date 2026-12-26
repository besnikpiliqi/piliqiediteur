# W30 · lot 2 · vérification du tour 2

Vérificateur indépendant. Rien n'est corrigé ici. Objet : `proposition.json` (87 entrées), `proposition.md`, `questions-lot2.md` et `reponses-tour2.md`, relus sur la copie des règles au commit 348f0bf0.

**Verdict : ok.** Aucun défaut bloquant.

- Les huit défauts du tour 2 (T2-1 à T2-8, qui sont V1 à V8 du tour 1) sont fermés. Aucun refus n'est à juger.
- Sept défauts nouveaux, tous non bloquants, sont nés des corrections ou restent à préciser (V2-1 à V2-7, § 3). Les deux premiers touchent le calcul du montant à régler, le dernier l'ordre des verrous fixé au tour 2.
- Une remarque vise un autre lot (§ 4). Les mots de l'éditeur sont relus au § 5, le droit au § 6.

## 1. Contrôles mécaniques refaits par mes propres scripts

Les scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-lot2-t2/outils/` : `appliquer.py`, `diffmots.py` et `renvois.py`. Aucun n'écrit dans `regles-w30`.

- **Application.**
  - Les 87 entrées s'appliquent sur une copie (`etat-final/`), et celles d'avant le tour 2 sur une autre (`etat-avant/`).
  - Chaque « avant » est la ligne du commit, mot pour mot.
  - Il n'y a aucun doublon (fichier, ligne), aucune ligne vidée ni aucune ligne vide remplie.
  - Aucun « apres » n'a de saut de ligne, hors les entrées « nouveau » et le tableau de `CLAUDE.md`.
- **Nombre de lignes.** Chaque fichier touché garde son nombre de lignes, plus ses seules entrées « fin » :
  - `donnees-personnelles.md` : +2 ;
  - `lois-a-relire-suite.md` : +5 ;
  - `nouveau-piliqi.md` : +1 ;
  - `production-comptable-du-cabinet.md` : +1 ;
  - `CLAUDE.md` : +2 lignes de tableau.

  La puce nouvelle « Verrous d'un dossier » est la l. 18 d'un fichier nouveau (`tables-de-la-base-suite.md`), ce qui est permis. Une recherche de « `tables-de-la-base-suite.md` l. » et de « Tables de la base, suite … l. n » sur l'état final ne trouve aucun renvoi par numéro de ligne vers ce fichier.
- **Tailles** (`len()`). Les chiffres de `reponses-tour2.md` sont exacts :
  - `cabinets.md` : 39 989 ;
  - `vitesse-et-tables-de-totaux.md` : 39 907, inchangé ;
  - `cabinets-suite.md` : 20 425 ;
  - `tables-de-la-base-suite.md` : 14 111 ;
  - `isolation-cabinets.md` : 33 235 ;
  - `equipe-du-cabinet.md` : 30 806 ;
  - `production-comptable-du-cabinet.md` : 21 057 ;
  - `catalogue.md` : 32 458 ;
  - `nouveau-piliqi.md` : 18 844 ;
  - `CLAUDE.md` : 24 251.

  Aucun fichier n'atteint 40 000 caractères.
- **Ce que change le tour 2.** Le diff mot à mot entre `etat-avant` et `etat-final` ne touche que neuf fichiers : `cabinets.md`, `cabinets-suite.md`, `catalogue.md`, `equipe-du-cabinet.md`, `isolation-cabinets.md`, `nouveau-piliqi.md`, `production-comptable-du-cabinet.md`, `tables-de-la-base-suite.md` et `CLAUDE.md`. Chaque changement répond à l'un des huit défauts. Les champs `raison` changés le disent, et aucun champ `questions` ne change.
- **Restes.** Un `grep -rniE` sans contexte, sur l'état final, ne trouve aucune de ces formes : dossier non lié, « non lié(s) », « Inviter sur PILIQI », « Je vends moi-même », « Je facture moi-même », « trois mois offerts », « crée et travaille », « liés ou non », « sa résiliation suspend ».
  - « Nouveau dossier » ne sort qu'en `-i`, dans `equipe-du-cabinet.md` l. 66 (« La lettre de mission d'un nouveau dossier »). Ce n'est pas un bouton.
  - Aucune caducité ne se dit plus « à la validation » : `cabinets-suite.md` l. 30 et 62, et QW30-11, disent tous « à la création » (recherche bornée par `.{0,160}`).
  - Aucune ligne ne dit plus que la colonne est « nulle tant que le dossier est lié », qu'elle se compare dans les « établissements ouverts du cabinet » ni que la nuit « l'attend nulle » (recherche bornée par `.{0,100}`). Le seul « nulle tant que » restant vise la part gardée notée (`tables-de-la-base-suite.md` l. 24).
- **Renvois.** Sur toutes les lignes de l'état final, chaque `x.md`, « phrase », chaque « Titre », « phrase » et chaque « ci-dessus » ou « ci-dessous », « phrase » se lit dans le fichier nommé ou dans sa suite. Les neuf avertissements qui restent sont les mêmes au commit, avant le tour 2 et après : aucun renvoi n'est cassé par le lot.
  - « Tables de la base », « Niveaux » existe (titre de section, l. 27).
  - « une ligne de sa propre portée » est à la l. 166.
  - « depuis le contexte du cabinet » est dans `isolation-cabinets.md` l. 77.
  - « Verrous d'un dossier » est au-dessus de la l. 24 et au-dessous de la l. 15, comme le disent leurs « ci-dessus » et « ci-dessous ».
- **Fichiers de la proposition.**
  - Chaque ligne de chaque « apres », et chaque « avant », se lit dans `proposition.md`.
  - Aucun « apres » ne contient d'adresse e-mail ni d'identifiant de modèle d'IA.
  - Les seuls codes d'étude dans les « apres » sont les QW30-n et W30-n que l'usage du lot 1 admet déjà au commit (QW30-1 à QW30-5).
- **Contrôle de l'étude.** En simple recoupement, `outils/controle.py` répond « AUCUNE ERREUR ».

## 2. Les huit corrections, une par une

- **T2-1 · Contrôle de nuit du montant à régler : fait.** Il reste deux trous, nés de la mise à zéro et de l'incrément (V2-1 et V2-2).
  - La colonne se compte dans les seuls établissements qui ne sont pas fermés, temporairement, pour cessation ou pour cession, et la suspension seule d'un établissement n'en retire rien.
    - J'ai vérifié que l'établissement suspendu par l'éditeur se ferme encore, mais ne se rouvre pas avant la levée (`administration-de-l-editeur.md` l. 57 et 58).
    - Le test « fermeture pendant sa suspension par l'éditeur, puis réouverture après la levée » s'accorde avec ces deux lignes.
  - La réouverture, la levée et la réactivation tiennent la colonne.
  - Le contrôle de nuit et l'« À faire » ne la lisent pas tant que la société du cabinet est en lecture seule.
  - Rien n'est jamais noté réglé dans un établissement fermé (`cabinets-suite.md` l. 23, `production-comptable-du-cabinet.md` l. 42, `tables-de-la-base-suite.md` l. 24).
  - Les tests demandés sont écrits : `tables-de-la-base-suite.md` l. 26 et `cabinets-suite.md` l. 61, 64 et 66.
- **T2-2 · Ordre et contexte des verrous : fait, par la première voie offerte.** J'ai vérifié chaque appui de la preuve :
  - le niveau Cabinet est une « table de société dont la société est le cabinet » (`tables-de-la-base.md` l. 39) ;
  - les politiques visent « la société, où écrire » (l. 120 et 121) ;
  - le contexte porte la société active (l. 125) ;
  - la l. 166 couvre une ligne de sa propre portée, et la l. 167 une ligne d'une autre portée ;
  - `isolation-cabinets.md` l. 77 écrivait déjà le dossier « depuis le contexte du cabinet ».

  Le reste est fait :
  - l'ordre est écrit une fois (société cliente, société du cabinet, lien, dossier, plusieurs dossiers par `id` croissant), et `verrouiller_lien_actif` vient avant le verrou du dossier ;
  - « aucune ligne rendue vaut refus » ;
  - « son établissement de facturation ne limitant ni sa lecture ni son verrou » ;
  - les tests (la paire sans interblocage, le compte sans rôle, l'ancien établissement de facturation, le refus sans la politique).

  Dans `tables-de-la-base.md`, `developpement.md` et les `isolation-*.md`, aucune règle ne retire à la base le droit d'écrire dans une société en lecture seule : la fin du lien d'un cabinet suspendu reste donc possible. L'ordre entre le dossier et les documents reste implicite (V2-5). L'ordre écrit contredit celui de l'envoi du cabinet lié, écrit au lot 1 (V2-7).
- **T2-3 · Client lié après la confirmation du départ : fait, option recommandée, réversible.** Le fonctionnement est sain :
  - la naissance d'un lien relit la date sous le verrou partagé de la société du cabinet, que la confirmation prend en écriture : le client n'est prévenu qu'une fois ;
  - la confirmation ne ferme rien ;
  - la lecture de la date est permise (`isolation-cabinets.md` l. 81) ;
  - les écrans attendent leur image (`nouveau-piliqi.md` l. 43) ;
  - les tests sont écrits.

  La « page de rattachement » existe (`cabinets.md` l. 53), de même que la fenêtre où la société ajoute « Votre comptable » (l. 52). Il manque une page, celle où la société désigne elle-même un cabinet (V2-6).
- **T2-4 · Part rendue après la reliaison : fait.** La forme retenue est bien argumentée : le dossier lié garde dans sa colonne ses seules parts rendues notées, lues à la reliaison sur l'index partiel des acomptes. Elle évite de lire toutes les provisions des clients liés et un index de plus.
  - J'ai vérifié qu'une part rendue notée reste sur l'index partiel jusqu'à son avoir d'acompte. Le reste non imputé, part rendue plus part gardée, dépasse la part gardée tant que la part rendue est positive.
  - `equipe-du-cabinet.md` l. 61, `production-comptable-du-cabinet.md` l. 42 et `tables-de-la-base-suite.md` l. 24 s'accordent.
  - Il en naît un défaut à la seconde fin d'un lien (V2-2).
- **T2-5 · QW30-12 : fait, par la question récrite.** L'option a décrit maintenant exactement les règles, et l'option c porte l'autre voie.
  - J'ai relu l'art. 168 du décret n° 2012-432 dans le recueil de l'Ordre (`dl/oec-recueil.txt`).
  - La raison de l'option c vaut aussi contre le message du jour d'effet du départ, qui reste écrit (V2-3).
- **T2-6 · Recopie du SIREN corrigé : fait.** `catalogue.md` l. 75 dit « …ou la recopie du SIREN corrigé de la société ».
- **T2-7 · Moment de la caducité : fait.**
  - La caducité vient à la création de la société qui prend le SIREN, dans sa transaction, avant sa validation, comme le disent `inscription-et-verification.md` l. 40 et `isolation-cabinets.md` l. 65.
  - Le test est changé (`cabinets-suite.md` l. 62), et QW30-11 est mise en accord.
- **T2-8 · Marque : fait.** `cabinets.md` l. 31 dit « (voir plus bas, décision de Claude) ». Le fichier fait 39 989 caractères.

## 3. Défauts nouveaux, tous non bloquants

### V2-1 · La mise à zéro au départ et à la révocation casse la fermeture d'un établissement et la réactivation

**Où.** `tables-de-la-base-suite.md` l. 24 ; `cabinets-suite.md` l. 48 et 64.

**Le défaut.** La l. 24 met à zéro, au départ et à la révocation, la colonne de chaque dossier du cabinet. La colonne reste pourtant tenue « par incrément » par la fermeture d'un établissement, et rien ne garde la société du cabinet pendant la tâche. Deux cas en sortent.

- **Fermeture d'un établissement après la mise à zéro.** Dans une société résiliée ou révoquée, fermer un établissement reste permis (`societe-et-etablissements.md` l. 21). La fermeture « en retire ce qui y reste », mais la colonne est déjà à zéro.
  - Si une provision ou un crédit reste dans cet établissement, la colonne passe sous zéro.
  - La contrainte « positive ou nulle » refuse alors la transaction : un geste permis échoue sur une erreur technique, contre `ecrans.md`.
  - La règle fait relire au geste l'état de l'établissement et du dossier, jamais celui de la société du cabinet.
- **Réactivation pendant la tâche du départ.** La tâche met fin aux liens puis met les dossiers à zéro, un dossier par transaction. Aucune de ces transactions ne reverrouille ni ne relit la société du cabinet.
  - Une société résiliée se réactive, et seule une société révoquée ne le peut pas (`abonnements.md` l. 81).
  - Si la réactivation tombe entre deux transactions de la tâche, elle recalcule toutes les colonnes. La tâche remet ensuite à zéro les dossiers qu'il lui reste, dans une société redevenue active.
  - La nuit trouve alors un faux écart, et l'« À faire » perd des sommes dues.

**Correction.**

- **Recommandée.** Retirer la mise à zéro.
  - La fin d'un lien par le départ ou par la révocation tient la colonne comme toute fin d'un lien.
  - La tâche ne touche plus aux autres dossiers.
  - Tant que la société du cabinet est en lecture seule, la colonne reste exacte (la fermeture en retire ce qui y reste, sans passer sous zéro), sans être ni lue ni comparée.
  - La levée et la réactivation la recalculent comme aujourd'hui, ce qui ne coûte rien.
  - Cette voie annule la mise à zéro que demandait V1 au tour 1 (« le départ et la révocation remettent à zéro la colonne de tous les dossiers »). Elle n'a plus d'objet : V1 la demandait parce que la nuit attendait alors une colonne nulle en lecture seule. Depuis T2-1, ni la nuit ni l'« À faire » ne lisent la colonne tant que la société du cabinet est en lecture seule.
- **Autre voie.** Garder la mise à zéro, mais :
  - tant que la société du cabinet est en lecture seule, aucun geste ne change la colonne, la fermeture d'un établissement comprise ;
  - chaque transaction de la tâche verrouille en partage la société du cabinet, après la société cliente et avant le lien (ordre de la l. 18), relit qu'elle est encore « Résiliée » ou « Révoquée », et s'arrête sinon.
- Mettre en accord `cabinets-suite.md` l. 48 et 64.
- Tests :
  - fermeture d'un établissement d'un cabinet parti ou révoqué, une provision non imputée y restant, permise et sans erreur, puis réactivation (pour le cabinet parti) sans écart ;
  - réactivation pendant la tâche du départ, sans écart (groupe `concurrence`).

### V2-2 · Une seconde fin du lien après une reliaison compte deux fois la part rendue

**Où.** `tables-de-la-base-suite.md` l. 24 ; `equipe-du-cabinet.md` l. 61.

**Le défaut.** C'est une ambiguïté de la règle, née de T2-4. Depuis T2-4, la colonne d'un dossier relié n'est plus nulle : elle porte ses parts rendues notées qui attendent leur avoir d'acompte. Or la fin du lien change encore la colonne « par incrément », et la règle ne dit pas ce qu'elle ajoute. Le montant d'un dossier au lien terminé compte déjà la même part, « part rendue comprise jusqu'à son avoir d'acompte ». Un incrément calculé comme la cible moins la valeur actuelle donne le bon montant. Un incrément qui ajoute ce montant entier la compte deux fois.

Exemple : un lien prend fin, la répartition d'un acompte est notée (part rendue 300 €), puis le dossier est relié avant l'avoir d'acompte, et ce nouveau lien prend fin à son tour. La colonne peut alors valoir 600 € pour une dette de 300 €. La nuit trouve un faux écart et l'« À faire » montre le double. C'est ce que la raison de l'entrée dit éviter (« sans […] compter deux fois une part rendue »).

**Correction.**

- La fin du lien pose la colonne au montant d'un dossier au lien terminé, relu dans les documents de ses fiches, au lieu de l'y ajouter.
- Ou bien elle n'y ajoute que ce qui n'y est pas déjà, c'est-à-dire tout hors les parts rendues notées.
- Test : reliaison avec une part rendue notée, puis seconde fin du lien avant l'avoir d'acompte. La part est comptée une seule fois, sans écart à la nuit, puis sort à l'avoir d'acompte.

### V2-3 · Le message du jour d'effet du départ promet ce que QW30-12 refuse de promettre

**Où.** `cabinets-suite.md` l. 52 ; `questions-lot2.md`, QW30-12, options a et c.

**Le défaut.**

- L'option c n'est pas écrite parce que PILIQI promettrait, au nom du cabinet, une remise que le cabinet peut retenir faute de paiement (décret n° 2012-432, art. 168).
- Or le message du jour d'effet du départ, écrit, fait cette même promesse : « votre cabinet vous transmet hors de PILIQI ce qu'il ne vous a pas encore remis ».
- L'option a le décrit sans le juger.
- `reponses-tour2.md` le relève sans rien changer.

La proposition tient donc deux positions contraires sur le même risque.

**Correction.**

- Récrire la fin du message : « ce qu'il ne vous a pas encore remis se règle avec lui hors de PILIQI. » (`cabinets-suite.md` a la place.)
- Mettre en accord l'option a de QW30-12.
- Dans l'option c, l'art. 168 ne « permet » pas la rétention. Il oblige seulement le professionnel à informer le président du conseil régional de l'ordre de tout litige qui le conduit à l'envisager. Écrire par exemple : « une remise que le cabinet peut retenir faute de paiement de ses honoraires, le décret n° 2012-432, art. 168, lui demandant d'en informer d'abord le président du conseil régional de l'ordre ».

### V2-4 · Les recalculs qui lisent tous les établissements du cabinet ne sont nommés nulle part

**Où.** `tables-de-la-base-suite.md` l. 24 ; `isolation-cabinets.md` l. 40.

**Le défaut.** Plusieurs gestes lisent, pour chaque dossier, les acomptes, factures et crédits de tous les établissements du cabinet, hors de l'`EtablissementScope` :

- la levée de la suspension et la réactivation, nouvelles au tour 2, « depuis le contexte du cabinet » ;
- la reliaison, « fiche par fiche » ;
- la fin du lien elle-même, celle que décide le client comprise. Elle doit relire ces documents pour poser le montant. Or `isolation-cabinets.md` l. 77 ne nomme que l'écriture du montant (« son montant à régler tenu depuis le contexte du cabinet »).

`isolation-cabinets.md` l. 40 ne nomme que l'« À faire » et la liste de « Quitter PILIQI ». Pour les tâches de la comptabilité, `isolation-espace-de-la-societe.md` l. 54 écrit au contraire leur lecture (« depuis le contexte de chaque société, filtrées par elle »). Une recherche de « recalcul », « réactivation », « levée », « chaque nuit » et « montant à régler » dans les `isolation-*.md` et dans `vitesse-et-tables-de-totaux.md` ne trouve aucune autre ligne qui nomme ces lectures.

**Correction.** À la fin de `isolation-cabinets.md` l. 40, nommer ces lectures (fin du lien, reliaison, levée, réactivation) et le contrôle de nuit de la colonne. Chacune lit depuis le contexte de la société du cabinet, filtrée par elle, établissement par établissement, sur les index de la l. 24, sans rien montrer.

### V2-5 · L'ordre entre le dossier et les documents qu'un geste verrouille n'est qu'implicite

**Où.** `tables-de-la-base-suite.md` l. 18, 23 et 24.

**Le défaut.**

- « Verrous d'un dossier » fixe l'ordre de quatre lignes.
- La note de la répartition relit pourtant l'acompte « sous verrou » (l. 23). L'avoir, l'imputation et le remboursement noté verrouillent aussi une facture, un acompte ou un crédit.
- La l. 24 dit que chaque geste verrouille le dossier « puis relit », sans dire que ce verrou vient avant celui des documents.
- Un geste qui verrouillerait l'acompte avant le dossier, face à un autre qui ferait l'inverse, s'interbloquerait.

**Correction.** Ajouter à la l. 18 : « …puis le dossier, avant toute ligne des documents (acompte, facture, crédit) que le geste verrouille, et avant la série de numérotation de l'établissement ».

- Aucune règle n'écrit déjà un ordre entre les documents et un dossier. `documents-de-vente.md` l. 36 ne fixe que le verrou de la série au moment de l'émission, ce que cet ajout respecte.
- La paire « deux notes de la même répartition » existe déjà. Ajouter la paire « note de la répartition et avoir d'acompte du même acompte ».

### V2-6 · La société qui désigne elle-même un cabinet qui part n'en est prévenue qu'après

**Où.** `cabinets-suite.md` l. 52 ; `cabinets.md` l. 55 ; `isolation-cabinets.md` l. 81.

**Le défaut.**

- La date du départ s'affiche sur la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute « Votre comptable » et celle où le cabinet accepte une demande.
- Elle ne s'affiche pas sur la page où une société désigne elle-même un cabinet vérifié, cherché par SIREN ou par nom (`cabinets.md` l. 55).
- Cette société n'apprend le départ que par l'avis reçu à la naissance du lien, après l'acceptation du cabinet.

**Correction.** Option recommandée : dire la date sur la fiche du cabinet choisi, dans cette page. Ajouter cette lecture à `isolation-cabinets.md` l. 81, l'écran à `nouveau-piliqi.md` l. 43, et le geste en navigateur. À défaut, accepter l'écart et le dire dans la raison de l'entrée.

### V2-7 · L'ordre des verrous du tour 2 contredit celui de l'envoi du cabinet lié, écrit au lot 1

**Où.** `tables-de-la-base-suite.md` l. 18 ; `vitesse-et-tables-de-totaux.md` l. 97 (lot 1, au commit) ; `cabinets.md` l. 42.

**Le défaut.**

- La l. 18 veut qu'un geste qui verrouille plusieurs lignes parmi la société cliente, la société du cabinet, le lien et le dossier les prenne dans cet ordre. La société cliente vient donc avant le lien.
- Un envoi du cabinet lié (`vitesse-et-tables-de-totaux.md` l. 97) fait l'inverse : il relit d'abord « sous verrou » le lien actif et le cabinet actif, puis la fonction de la place verrouille « en dernier » la ligne de la société cliente (`FOR UPDATE`).
- La fin d'un lien, elle, verrouille d'abord la société (`cabinets.md` l. 42), puis le lien en écriture.

Les deux gestes peuvent donc s'interbloquer :

1. l'envoi tient le lien en partage ;
2. la fin du lien tient la société ;
3. chacun attend l'autre.

PostgreSQL en abandonne alors un, sur une erreur technique.

Le croisement existait déjà au commit, entre le lot 1 et `cabinets.md` l. 42. La l. 18 en fait une contradiction écrite. La tâche du lot 2 permet de la régler, à condition de le dire dans la raison.

**Correction.**

- Ajouter à la l. 18 qu'un envoi du cabinet lié verrouille la ligne de la société cliente avant de relire sous verrou le cabinet actif et le lien actif. La fonction de la place la reprend « en dernier » sans attendre, puisque la transaction la tient déjà.
- `tables-de-la-base-suite.md` a la place, et `vitesse-et-tables-de-totaux.md` (39 907 caractères) n'a pas à changer.
- Le dire dans la raison, comme une contradiction avec le lot 1.
- Test (groupe `concurrence`) : fin du lien et envoi d'un document par le cabinet en même temps, sans interblocage, l'envoi refusé ou accepté selon l'ordre.

## 4. Remarque hors du lot 2

- **Le prix « HT » de la page de l'invitation et le lot 1 bis.**
  - `cabinets-suite.md` l. 31 (lot 2, inchangé au tour 2) dit « hors une commission de [prix] HT » et renvoie à « Commission du paiement en ligne », « Annonce ». C'est juste au commit 348f0bf0.
  - Le lot 1 bis (0,22 € TTC partout) récrit « Annonce » : « chaque texte prend le prix TTC ».
  - Sa propre application avec le lot 2 (`propositions-lot1bis/sortie-avec-lot2/.claude/rules/cabinets-suite.md` l. 31) garde « [prix] HT ». Les deux lots n'ont aucune ligne commune : le premier ne voit pas ce fichier nouveau, que le second crée.
  - Le lot qui se commite le second doit écrire « [prix] TTC » à cette ligne. Au commit 348f0bf0, le lot 2 ne doit pas l'écrire, car ce serait contredire « Annonce ».

## 5. Mots de l'éditeur

Relu : dernières sections de `decision-editeur-23-12-gratuit-et-commission.md` et `decisions-de-claude.md`.

- **Gratuit, sans condition ni limite.** Aucune correction du tour 2 n'ajoute de prix, de seuil ni de condition au cabinet. Les seuls prix restent lus au moment de l'affichage.
- **Ni dossier, ni fiche, ni facture hors des clients liés.**
  - Le tour 2 n'ouvre aucune facture après la fin d'un lien : la part rendue se constate encore par un avoir d'acompte (K7).
  - La reliaison ne fait que rendre le client lié de nouveau.
  - La confirmation du départ ne crée ni ne ferme rien hors des liens.
- **Paiement noté, sans opération de banque.** « Remboursement noté » reste la seule forme. Ce qui reste dans un établissement fermé n'est jamais noté réglé, ce qui ne fait rien passer pour payé.
- **Le propriétaire et qui a « Facturer » facturent d'office (W29).** La l. 18 laisse verrouiller le dossier par tout compte qui fait le geste, « rôle dans le dossier ou non », ce qui s'accorde avec W29.
- **Marques.**
  - Les décisions de Claude du tour 2 portent leur marque : l. 18 « (décision de Claude) », sans question ; T2-3 « (décision de Claude, option recommandée) » ; T2-8.
  - « Aucune facture après la fin du lien : décision de l'éditeur » (`production-comptable-du-cabinet.md` l. 42) vient du tour 1 et reste défendable : l'éditeur a décidé que le cabinet « ne facture dans PILIQI ses honoraires qu'à ces clients-là », et un ancien client n'est plus lié.
- **Commission.** Aucune contradiction avec le lot 2, hors la remarque du § 4, qui vient du lot 1 bis, plus récent.

## 6. Droit

- **Décret n° 2012-432, art. 168.** Je l'ai relu dans le recueil de l'Ordre (`dl/oec-recueil.txt`, mars 2024). Le professionnel « inform[e] le président du conseil régional de l'ordre […] de tout litige contractuel qui [le] conduit à envisager de procéder à la rétention des travaux effectués faute de paiement des honoraires ».
  - Le texte suppose la rétention, sans la créer.
  - La règle déjà en vigueur (`cabinets.md` l. 71) la renvoie hors de PILIQI, ce qui est juste.
  - Voir V2-3 pour le mot « permet ».
- **Décret n° 2012-432, art. 156.** Le message de la confirmation du départ, comme son avis donné à la naissance d'un lien après la confirmation, sert l'obligation de ne pas porter préjudice au client qui fonde T1-25. La forme du tour 2 est conforme.
- **Sources.** Aucune règle nouvelle du tour 2 ne repose sur une source non officielle seule. Aucun prix n'est écrit : chaque prix est lu au moment de l'affichage.
