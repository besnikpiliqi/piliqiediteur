# W30 · lot 2 · vérification du tour 3

Vérificateur indépendant. Rien n'est corrigé ici. Objet : `proposition.json` (87 entrées), `proposition.md`, `questions-lot2.md` et `reponses-tour3.md`, relus sur la copie des règles au commit 348f0bf0 (`git status` propre, HEAD 348f0bf043a5).

**Verdict : ok.** Aucun défaut bloquant.

- Les sept défauts du tour 3 (T3-1 à T3-7, qui sont V2-1 à V2-7 du tour 2) sont fermés.
- T3-7 est en partie refusé : sa cause est jugée fausse. Le refus est fondé, et la correction écrite à la place est juste (§ 2).
- Trois défauts nouveaux, tous non bloquants, sont nés des corrections (V3-1 à V3-3, § 3) :
  - le premier : la correction de T3-7 est plus étroite que sa propre preuve ;
  - le deuxième : la tâche du départ face à une réactivation ;
  - le troisième : un test de concurrence manque.
- Une remarque du tour 2 vise un autre lot et reste vraie (§ 4). Les mots de l'éditeur sont relus au § 5, le droit au § 6.

## 1. Contrôles mécaniques refaits par mes propres scripts

Les scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-lot2-t3/outils/` : `appliquer.py`, `tailles.py`, `diffmots.py` et `renvois.py`. Aucun n'écrit dans `regles-w30`.

- **Application.**
  - Les 87 entrées s'appliquent sur une copie (`etat-final/`), et celles d'avant le tour 3 (`avant-correction-tour3/proposition.json`) sur une autre (`etat-avant/`). Les deux applications répondent « AUCUNE ERREUR ».
  - Chaque entrée a les six clés.
  - Chaque « avant » d'une ligne numérotée est la ligne du commit, mot pour mot. Chaque « avant » d'une entrée « fin » ou « nouveau » est vide.
  - Il n'y a aucun doublon (fichier, ligne), aucune ligne vidée ni aucune ligne vide remplie.
  - Aucun « apres » n'a de saut de ligne, hors « nouveau », « fin » et le tableau de `CLAUDE.md`.
  - Chaque ligne remplacée garde son retrait et sa marque de liste, sans espace final.
- **Nombre de lignes.** Chaque fichier touché garde son nombre de lignes, plus ses seules entrées « fin » :
  - `donnees-personnelles.md` : +2 ;
  - `lois-a-relire-suite.md` : +5 ;
  - `nouveau-piliqi.md` : +1 ;
  - `production-comptable-du-cabinet.md` : +1 ;
  - `CLAUDE.md` : +2 lignes de tableau, hors de `.claude/rules`.

  Les deux fichiers nouveaux ont leur clé `paths` et leur ligne au tableau de `CLAUDE.md`. Leur en-tête ne change pas au tour 3. `lois-a-relire.md` ne change pas.
- **Tailles** (`len()`). Les chiffres de `reponses-tour3.md` sont exacts :
  - `cabinets-suite.md` : 21 193 ;
  - `tables-de-la-base-suite.md` : 15 061 ;
  - `isolation-cabinets.md` : 34 041 ;
  - `equipe-du-cabinet.md` : 30 862 ;
  - `nouveau-piliqi.md` : 18 934.

  `cabinets.md` (39 989), `vitesse-et-tables-de-totaux.md` (39 907) et `CLAUDE.md` (24 251) ne changent pas. Le plus grand fichier de l'état final est `tables-de-la-base.md`, inchangé à 39 991 : aucun fichier n'atteint 40 000.
- **Ce que change le tour 3.** Le diff mot à mot entre `etat-avant` et `etat-final` ne touche que cinq fichiers et treize lignes :
  - `cabinets-suite.md` l. 48, 52, 64, 66 et 68 ;
  - `equipe-du-cabinet.md` l. 61 ;
  - `isolation-cabinets.md` l. 33, 40 et 81 ;
  - `nouveau-piliqi.md` l. 43 (entrée « fin ») ;
  - `tables-de-la-base-suite.md` l. 18, 24 et 26.

  Dans le JSON, seuls les champs `apres` et `raison` de sept entrées changent (indices 12, 15, 17, 22, 26, 46 et 84). Aucun champ `questions` ne change. Chaque changement répond à l'un des sept défauts, et la raison le dit. `couverture-lot2.tsv` est identique à sa copie d'avant.
- **Restes.**
  - Un `grep -rniE` sur l'état final ne trouve aucune de ces formes : dossier non lié, « non lié(s) », « non liée », « Inviter sur PILIQI », « Je vends moi-même », « Je facture moi-même », « trois mois offerts », « crée et travaille », « liés ou non », « sa résiliation suspend », « transmet hors de PILIQI », « vous transmet ».
  - Aucune ligne ne parle plus de mettre à zéro le montant à régler (recherche de « à zéro » croisée avec régler, colonne, dossier, départ et révocation).
- **Renvois.** Sur toutes les lignes de l'état final, chaque `x.md`, « phrase », chaque « Titre », « phrase » et chaque « ci-dessus » ou « ci-dessous », « phrase » se lit dans le fichier nommé ou dans sa suite.
  - Les six avertissements qui restent sont les mêmes au commit, avant le tour 3 et après. Ce sont de fausses alertes : des listes de titres et un renvoi vers `CLAUDE.md`.
  - Les renvois nouveaux se lisent :
    - « se verrouille par une fonction de la base faite pour cela » : `tables-de-la-base.md` l. 167 ;
    - « se verrouille en dernier » : `place-des-documents.md` l. 16 ;
    - « Lectures de la fin du lien » et « Verrous d'un dossier » : `tables-de-la-base-suite.md` ;
    - « Verrous du départ » : au-dessus de la l. 52 de `cabinets-suite.md`.
  - Aucun « apres » ne renvoie par numéro de ligne.
- **Fichiers de la proposition.**
  - Chaque ligne de chaque « avant » et de chaque « apres », et chaque raison, se lit dans `proposition.md`.
  - Les codes de questions des entrées (E1, E3, E4, QW30-6 à QW30-13) ont chacun leur section dans `questions-lot2.md`, et chaque section a au moins une entrée.
  - Aucun « apres » ne contient d'adresse e-mail, d'identifiant de modèle d'IA, de prix chiffré ni de code d'étude de tour (T3-n, V2-n). Seuls y figurent les QW30-n que l'usage du lot 1 admet déjà.
- **Contrôle de l'étude.** En simple recoupement, `outils/controle.py` répond « AUCUNE ERREUR ».
- **Recoupement avec le lot 1 bis.** Il n'a aucune ligne numérotée commune avec le lot 2, ni aucune entrée « fin » dans le même fichier. Il ne change aucune des phrases visées par les renvois nouveaux du tour 3.

## 2. Les sept corrections, une par une

- **T3-1 · Mise à zéro au départ et à la révocation : fait (voie recommandée).**
  - `tables-de-la-base-suite.md` l. 24 : la tâche « ne touche qu'aux dossiers dont elle finit le lien, la colonne restant exacte, sans être lue ni comparée, tant que la société du cabinet est en lecture seule ». La levée et la réactivation la recalculent toujours.
  - `cabinets-suite.md` l. 48 : « tient son montant à régler, comme toute fin d'un lien, sans toucher aux autres dossiers ».
  - Les deux cas faux sont fermés.
    - J'ai vérifié que la fermeture reste permise dans une société résiliée ou révoquée, et que la réouverture y est refusée (`societe-et-etablissements.md` l. 21). La colonne étant exacte, la fermeture n'en retire que ce qui y est.
    - Une réactivation pendant la tâche recalcule, puis chaque lien que la tâche finit pose sa colonne (T3-2) : il n'y a plus d'écart. Le cas des liens nés après cette réactivation reste à préciser (V3-2).
  - Tests : l. 64 (fermeture d'un établissement d'un cabinet parti ou révoqué, une provision y restant, puis réactivation pour le cabinet parti seul) et l. 66 (réactivation pendant la tâche). « Un cabinet révoqué ne se réactive pas » est exact (`abonnements.md` l. 81).
  - Les raisons des entrées 12 et 26 disent que cela annule la mise à zéro demandée au tour 1.
- **T3-2 · La fin du lien pose la colonne : fait.**
  - L. 24 : « la fin du lien, quelle qu'en soit la cause, départ et révocation du cabinet compris, la pose au montant d'un dossier au lien terminé, relu dans les documents de ses fiches, sans l'ajouter à ce qu'elle porte déjà ; les autres gestes la changent par incrément ».
  - Le montant d'un dossier au lien terminé compte déjà la part rendue « jusqu'à son avoir d'acompte ». L'exemple du défaut donne donc 300 €, jamais 600 €.
  - J'ai rejoué les courses avec l'avoir d'acompte et avec la fermeture d'un établissement. Chaque geste verrouille le dossier, puis relit son état et celui de l'établissement : aucune n'ouvre d'écart (voir V3-3 pour le test).
  - `equipe-du-cabinet.md` l. 61 : « comptée une seule fois si le lien prend fin de nouveau ». Le test est à la l. 26.
- **T3-3 · Message du départ : fait.**
  - `cabinets-suite.md` l. 52 finit par « ce qu'il ne vous a pas encore remis se règle avec lui hors de PILIQI. » : ce sont les mots demandés.
  - Dans QW30-12, l'option a et l'option c sont récrites comme demandé.
  - Plus rien ne dit que l'art. 168 « permet » la rétention (§ 6).
- **T3-4 · Lectures du montant à régler : fait.**
  - `isolation-cabinets.md` l. 40 nomme les provisions non imputées, les factures d'acompte impayées et les crédits des fiches de chaque dossier. Les lisent la fin du lien (celle que décide le client comprise), la reliaison, la levée, la réactivation et le contrôle de chaque nuit : depuis le contexte de la société du cabinet, filtrés par elle, établissement par établissement, sur leurs index, sans rien montrer.
  - La fermeture et la réouverture se font dans l'espace de la société, par le propriétaire ou un administrateur autorisé (`societe-et-etablissements.md` l. 22). Elles ne lisent que les documents de l'établissement fermé ou rouvert, qui est lisible pour le compte. C'est une requête ordinaire, filtrée par la société (`tables-de-la-base.md` l. 137) : il n'y a rien à nommer pour elles.
  - Si l'une de ces lectures sort des établissements lisibles du contexte, la règle générale de `tables-de-la-base.md` l. 137 (fonction de la base faite pour elle et testée) s'applique d'elle-même.
- **T3-5 · Le dossier avant les documents et la série : fait.**
  - L. 18 : « le dossier avant toute ligne des documents (acompte, facture, crédit) que le geste verrouille et avant la série de numérotation de l'établissement ».
  - Aucune règle ne fixe un autre ordre :
    - `documents-de-vente.md` l. 36 ne dit que « sous le verrou de la série » ;
    - `abonnements-formules.md` l. 40 écrit le compte des factures sous ce même verrou ;
    - le déclencheur de la répartition (l. 23) relit l'acompte sous verrou, après le dossier, que le geste de la note verrouille d'abord.
  - La paire de concurrence est à la l. 66.
- **T3-6 · Date du départ sur la fiche du cabinet choisi : fait (option recommandée).**
  - On la lit à quatre endroits : `cabinets-suite.md` l. 52, `isolation-cabinets.md` l. 81, `nouveau-piliqi.md` l. 43 et les tests l. 64 et 68 (navigateur).
  - La recherche des cabinets vérifiés par une société est déjà permise (`isolation-cabinets.md` l. 46 : dénomination, SIREN, code postal et ville du siège). La date de son départ s'y ajoute par la l. 81, pour la seule fiche du cabinet choisi, sans contradiction.
- **T3-7 · Envoi du cabinet et fin du lien : refus de la cause fondé, correction juste.**
  - **La cause est fausse.** `place-des-documents.md` l. 16 dit en clair que le dernier verrou est « la ligne de la société dans `place_documents` ». La l. 97 de `vitesse-et-tables-de-totaux.md`, qui décrit cette table (« une ligne absente étant une erreur »), dit la même chose. Écrire que verrouiller `societes` fait tenir cette ligne aurait été faux.
  - **L'effet existe.**
    - Une clé étrangère se vérifie par un verrou `FOR KEY SHARE` sur la ligne visée, que bloque un `FOR UPDATE`. C'est exact : documentation de PostgreSQL, « Explicit Locking », et notes de version 9.3.
    - La fin d'un lien tient la ligne de la société cliente (`cabinets.md` l. 42), puis attend le lien. Un envoi qui tient le lien en partage puis écrit une ligne dont la clé vise cette société attend la société : les deux gestes s'interbloquent.
  - **La correction.**
    - La l. 18 fait verrouiller la société cliente en partage, avant toute écriture, puis le cabinet, puis le lien, la ligne de `place_documents` restant la dernière.
    - `isolation-cabinets.md` l. 33 nomme ce verrou.
    - Les raisons des entrées 15 et 26 disent la contradiction avec le lot 1.
    - Ces textes sont justes, mais ne couvrent que l'envoi de fichiers (V3-1).
  - `vitesse-et-tables-de-totaux.md` l. 97 garde « du lien actif et du cabinet actif ». Ce n'est qu'une énumération : la l. 18 fixe l'ordre, et `isolation-cabinets.md` l. 33 le suit. Il n'y a rien à changer.

## 3. Défauts nouveaux (tous non bloquants)

### V3-1 · La correction de T3-7 est plus étroite que sa propre preuve

**Où.** `tables-de-la-base-suite.md` l. 18 (« un envoi du cabinet lié chez son client verrouille en partage […] la ligne de la société cliente »), et ses tests à `cabinets-suite.md` l. 66.

**Le défaut.**

- La preuve de `reponses-tour3.md` vaut pour tout geste qui tient le lien en partage puis écrit chez la société cliente une ligne dont la clé vise sa ligne dans `societes`.
- Or `isolation-et-lectures.md` l. 51, déjà en vigueur, dit que « tout geste d'un compte du cabinet ou de l'expert-comptable déclaré qui lit ou écrit chez le client relit, dans sa transaction, la ligne du lien, verrouillée en partage ». Par exemple :
  - un message ou une demande de documents d'un échange ;
  - la remise d'un livrable ou d'un FEC ;
  - une CA3 déposée ;
  - un dépôt de l'expert-comptable déclaré, dont la déclaration tient lieu de lien et dont la fin verrouille aussi d'abord la ligne de la société (`cabinets.md` l. 42).
- Pour tous ces gestes, la même course qu'à T3-7 reste ouverte. La fin du lien tient la société, puis attend le lien. Le geste du cabinet tient le lien, puis sa clé étrangère attend la société. PostgreSQL rend alors une erreur technique.
- De plus, la fonction qui prend ce verrou (`tables-de-la-base.md` l. 167 : elle « vérifie l'état et le droit du compte ») passe avant la relecture du lien sous verrou. Rien ne dit ce qu'elle vérifie à ce moment-là, et elle n'a pas de test du refus. La fonction du verrou du lien en a un, à la l. 26 (« sans la politique […], qui refuse »).

**Correction recommandée.** Ajouter une phrase à la l. 18, après la clause de l'envoi, qui reste telle quelle, « la ligne de la société dans `place_documents`, autre table, restant la dernière » comprise. `tables-de-la-base-suite.md` a la place. La raison doit dire que c'est encore la contradiction avec le lot 1, étendue à tous les gestes du cabinet. Texte proposé :

> « la ligne de la société cliente que verrouillent d'abord les gestes qui créent, rattachent ou terminent un lien ou une déclaration (voir `cabinets.md`, « verrouille d'abord la ligne de la société ») se prend en `FOR NO KEY UPDATE`, qui laisse passer la vérification d'une clé étrangère (`FOR KEY SHARE`) de tout geste du cabinet lié ou de l'expert-comptable déclaré qui écrit chez le client sous le lien ou la déclaration verrouillés en partage (voir « Isolation des sociétés et des établissements, lectures permises hors portée », « relit, dans sa transaction, la ligne du lien ») ».

- Pourquoi cette voie :
  - ces gestes s'excluent toujours entre eux, et excluent toujours le `FOR SHARE` de l'envoi : la sérialisation de `cabinets.md` l. 42 et la correction de T3-7 restent ;
  - le cycle se ferme pour tout geste, sans verrou de plus ;
  - elle vaut aussi pour l'expert-comptable déclaré. Celui-ci dépose « dans l'espace de la société » (`isolation-cabinets.md` l. 33) : la ligne de `societes` n'y est pas d'une autre portée, et il n'a pas toujours de cabinet sur PILIQI à relire.
- Tests :
  - la fonction qui verrouille en partage la ligne de la société cliente pour l'envoi : permise, refusée à un compte sans lien actif, refusée sans sa politique ;
  - en concurrence (`cabinets-suite.md` l. 66) : la fin du lien et un message, une demande de documents ou une remise du cabinet, en même temps, sans interblocage ; la fin d'une déclaration et un dépôt de l'expert-comptable déclaré, en même temps, sans interblocage.

**Autre voie.** Étendre la clause de l'envoi à tout geste du cabinet lié qui écrit chez son client : il verrouille d'abord en partage la ligne de la société cliente, par une fonction qui vérifie que le compte a avec elle un lien actif, puis relit sous verrou le cabinet actif, puis le lien, la ligne de `place_documents` restant la dernière. Il faut alors ajouter la même mention à `isolation-cabinets.md`, sur la ligne qui permet ces écritures, et traiter à part l'expert-comptable déclaré. Les tests sont les mêmes.

### V3-2 · La tâche du départ face à une réactivation pendant son passage

**Où.** `cabinets-suite.md` l. 48 (« puis met fin à chaque lien dans sa propre transaction »), et le test ajouté à la l. 66 (« réactivation d'un cabinet parti pendant la tâche du départ, sans écart à la nuit »).

**Le défaut.**

- Une société résiliée se réactive « le jour même » (`abonnements.md` l. 81). Les transactions de la tâche, une par lien, ne relisent plus la société du cabinet (T3-1).
- Après une réactivation au milieu de la tâche, le cabinet est actif. Une demande qu'il accepte fait alors naître un lien (l. 48 : la naissance relit seulement qu'il est actif).
- Rien ne dit que la tâche ne finit que les liens du départ. Si elle cherche à chaque tour « le prochain lien actif du cabinet », elle finit aussi ce lien neuf, contre le choix du client. Ce client reçoit en plus l'avis de la l. 52, « Votre cabinet [dénomination] a quitté PILIQI », faux pour lui.
- Le test du tour 3 ne vérifie que l'écart de la nuit, et ne fixe pas ce que la tâche fait des liens.
- K5 (« au départ, tous ses liens finissent ») ne vise que les liens qui existaient le jour où le départ prend effet. La l. 53 (« un cabinet réactivé ne retrouve aucun lien ») demande, elle, que tous ces liens-là finissent, même après une réactivation.

**Correction recommandée.** À la l. 48, après « rend « Close » ses invitations et demandes ouvertes », écrire :

> « puis met fin aux seuls liens nés avant que la société du cabinet passe « Résiliée », chacun dans sa propre transaction ; un lien né après une réactivation n'est jamais touché ».

Ce critère se recalcule si la tâche s'arrête puis reprend. Aucun lien ne naît pendant que la société est « Résiliée », puisque la naissance relit que le cabinet est actif.

Test (groupe `concurrence`, l. 66) : réactivation pendant la tâche, puis naissance d'un lien. Le lien neuf est gardé, les liens du départ sont tous finis, sans écart à la nuit.

**Autre voie.** La réactivation d'un cabinet parti se refuse tant qu'un lien du départ reste à finir. Elle demande une alerte nouvelle, donc son image.

### V3-3 · La paire « fin du lien et fermeture d'un établissement » manque aux tests de concurrence

**Où.** `cabinets-suite.md` l. 66, et `tables-de-la-base-suite.md` l. 24 et 26.

**Le défaut.**

- Depuis T3-2, la fin du lien pose la colonne sur l'état des établissements qu'elle lit (« dans les seuls établissements du cabinet qui ne sont pas fermés »).
- La fermeture, elle, retire de la colonne ce qui reste dans l'établissement fermé.
- La règle est juste, puisque chacune verrouille le dossier puis relit l'état du dossier et de l'établissement. Mais cette course, aujourd'hui la plus sensible pour la colonne, n'a pas son test. La liste n'a que « fermeture d'un établissement et avoir sur une facture de cet établissement », et des cas qui se suivent à la l. 26.

**Correction.** Ajouter à la l. 66 : « fin du lien et fermeture, puis fin du lien et réouverture, d'un établissement où le dossier a une fiche, sans écart à la nuit ».

## 4. Remarque hors du lot 2 (reprise du tour 2, toujours vraie)

- `cabinets-suite.md` l. 31 dit encore « hors une commission de [prix] HT ». C'est juste au commit 348f0bf0.
- Le lot 1 bis (0,22 € TTC partout) récrit « Annonce », et chaque texte y prend le prix TTC. Les deux lots n'ont aucune ligne commune, et le lot 1 bis ne voit pas ce fichier nouveau.
- Le lot qui se commite le second doit écrire « [prix] TTC » à cette ligne. Le lot 2 ne doit pas l'écrire au commit 348f0bf0.

## 5. Mots de l'éditeur

Relu : les dernières sections de `decision-editeur-23-12-gratuit-et-commission.md`, et `decisions-de-claude.md` en entier.

- **Gratuit, sans condition ni limite.** Le tour 3 n'ajoute ni prix, ni seuil, ni condition au cabinet, ni moyen de paiement (C13).
- **Seulement avec les clients liés : ni dossier, ni fiche, ni facture hors d'eux.**
  - Le tour 3 n'ouvre aucune écriture hors d'un lien actif.
  - La date du départ montrée sur la fiche du cabinet choisi ne crée rien.
  - La version stricte de E1 et K7 reste : aucune facture après la fin du lien, la part rendue se constatant par un avoir d'acompte.
- **K5 et E4.**
  - « Quitter PILIQI » finit tous les liens le jour où le départ prend effet, clients prévenus. Les avis sont à la l. 52.
  - V3-2 précise seulement que la tâche ne finit que ces liens-là.
- **Paiement noté, sans opération de banque.** Le message du départ renvoie ce qui reste à régler hors de PILIQI, et ne fait rien passer pour payé.
- **Marques.**
  - Les ajouts du tour 3 sont sous des marques déjà en place : « (décision de Claude) » à la l. 18, et « (décision de Claude, option recommandée) » aux l. 24, 48 et 52 de leurs fichiers et aux l. 40 et 81 d'`isolation-cabinets.md`.
  - Le verrou ajouté à `isolation-cabinets.md` l. 33, simple décision de Claude, tombe sous la marque « le reste : décision de Claude, option recommandée » de cette ligne du lot 1. C'est acceptable.

## 6. Droit

- **Décret n° 2012-432, art. 168**, relu dans le recueil de l'Ordre (`dl/oec-recueil.txt`). Le professionnel informe le président du conseil régional de l'ordre « de tout litige contractuel qui les conduit à envisager de procéder à la rétention des travaux effectués faute de paiement des honoraires ».
  - L'option c de QW30-12 dit maintenant que le décret « lui demand[e] d'en informer d'abord » ce président, ce qui est exact.
  - Le message du départ ne promet plus rien au nom du cabinet, comme `cabinets.md` l. 71.
- **Art. 156** (interrompre sa mission en s'efforçant de ne pas porter préjudice au client). Il fonde toujours le message de la l. 52.
- **Art. 163**, cité par `comptabilite.md` l. 17, que le tour 3 ne change pas. Son dernier alinéa dit que « le prédécesseur favorise, avec l'accord du client ou adhérent, la transmission du dossier ». La citation tient. La l. 17, règle de conduite et non message au client, n'a pas à suivre le texte du message de la l. 52.
- **PostgreSQL.**
  - Les vérifications de clé étrangère prennent `FOR KEY SHARE` (notes de version 9.3).
  - `FOR KEY SHARE` est bloqué par `FOR UPDATE`, mais pas par `FOR NO KEY UPDATE` (« Explicit Locking »).
  - La preuve de `reponses-tour3.md` est donc exacte, et la correction recommandée de V3-1 s'appuie sur la même page.
- **Sources.** Aucune règle nouvelle du tour 3 ne repose sur une source non officielle seule. Aucun prix n'est écrit.
