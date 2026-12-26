# W30 · lot 2 · vérification du tour 4

Vérificateur indépendant : rien n'est corrigé ici. Ma portée, sur la copie des règles au commit 348f0bf0, restée propre (`git status` vide, HEAD 348f0bf043a5) :

- `reponses-tour4.md` : lu en entier.
- `proposition.json` (87 entrées) : toutes les entrées contrôlées par script (§ 1). J'ai lu en entier les quatre lignes que change le tour 4, leurs voisines (`tables-de-la-base-suite.md` l. 24, `cabinets-suite.md` l. 44 à 53 et 64 à 68) et les raisons des entrées 12 et 26.
- `proposition.md` : contrôlé par script (chaque ligne de chaque entrée s'y lit). J'ai lu la partie de tête, « Corrections du tour 4 », le tableau des tailles et les parties « Tables et base » et « Tests ».
- `questions-lot2.md` : seulement comparé à sa copie d'avant le tour 4, avec laquelle il est identique ; je ne l'ai pas relu.

**Verdict : ok.** Aucun défaut bloquant.

- Les trois défauts du tour 4 (T4-1 à T4-3, qui sont V3-1 à V3-3 du tour 3) sont fermés, chacun par sa voie recommandée (§ 2).
- J'ai relevé trois défauts nouveaux, tous non bloquants (§ 3) :
  - V4-1 : le mode du verrou « en écriture » de la ligne de la société du cabinet n'est pas dit. C'est le même mécanisme que T4-1, de l'autre côté.
  - V4-2 : le critère de T4-2 n'a ni donnée durable ni instant fixé.
  - V4-3 : l'avis de la naissance d'un lien reste dû, à la lettre, au client lié après une réactivation.
- La remarque hors du lot sur `cabinets-suite.md` l. 31 reste vraie (§ 4). Les mots de l'éditeur sont relus au § 5, le droit et PostgreSQL au § 6.

## 1. Contrôles mécaniques refaits par mes propres scripts

Mes scripts sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-lot2-t4/outils/` : `appliquer4.py`, `diffmots4.py`, `tailles4.py` et `renvois4.py`. Je les ai écrits pour ce tour. Aucun n'écrit dans `regles-w30`.

- **Application des entrées.**
  - Les 87 entrées s'appliquent sur une copie des règles (`etat-final/`). Celles d'avant le tour 4 (`avant-correction-tour4/proposition.json`) s'appliquent sur une autre copie (`etat-avant/`). Les deux applications rendent 0 erreur.
  - Chaque entrée a les six clés.
  - Chaque « avant » d'une ligne numérotée est la ligne du commit, mot pour mot. Chaque « avant » d'une entrée « fin » ou « nouveau » est vide.
  - Il n'y a aucun doublon (fichier, ligne), aucune ligne vidée ni aucune ligne vide remplie.
  - Aucun « apres » ne contient de saut de ligne, hors « nouveau », « fin » et le tableau de `CLAUDE.md`.
  - Chaque ligne remplacée garde son retrait et sa marque de liste, sans espace final.
- **Nombre de lignes.** Chaque fichier touché garde son nombre de lignes. Seules s'y ajoutent ses entrées « fin » :
  - `donnees-personnelles.md` : +2 ;
  - `lois-a-relire-suite.md` : +5 ;
  - `nouveau-piliqi.md` : +1 ;
  - `production-comptable-du-cabinet.md` : +1 ;
  - `CLAUDE.md` : +2 lignes de tableau.

  `lois-a-relire.md` ne change pas.
- **Tailles** (`len()` du texte). Les chiffres de `reponses-tour4.md` et le tableau de `proposition.md` sont exacts, fichier par fichier :
  - `cabinets-suite.md` passe de 21 193 à 21 752 ;
  - `tables-de-la-base-suite.md` passe de 15 061 à 15 838 ;
  - les autres fichiers ne bougent pas, dont `cabinets.md` à 39 989 et `vitesse-et-tables-de-totaux.md` à 39 907.

  Le plus grand fichier reste `tables-de-la-base.md`, inchangé à 39 991 : aucun fichier n'atteint 40 000.
- **Ce que change le tour 4.** Le diff entre `etat-avant` et `etat-final` ne touche que deux fichiers et quatre lignes :
  - `tables-de-la-base-suite.md` l. 18 et 26 ;
  - `cabinets-suite.md` l. 48 et 66.

  Dans le JSON, seuls changent les champs `apres` et `raison` des entrées 12 et 26. `couverture-lot2.tsv` et `questions-lot2.md` sont identiques à leur copie d'avant.
- **Typographie des quatre lignes.** Elles n'ont ni double espace (hors le retrait), ni guillemet, accent grave ou parenthèse orphelin.
- **Restes.** Un `grep -rniE` sur l'état final ne trouve aucune de ces formes :
  - dossier non lié, « non lié(s) », « non liée » ;
  - « Inviter sur PILIQI », « Je vends moi-même », « Je facture moi-même » ;
  - « trois mois offerts », « crée et travaille », « liés ou non » ;
  - « sa résiliation suspend », « transmet hors de PILIQI », « vous transmet ».

  Aucune « mise à zéro » ne revient dans les deux fichiers nouveaux.
- **Renvois.** Seuls deux fichiers changent : je n'ai donc vérifié les renvois que sur les lignes changées et leurs voisines. Ce sont `tables-de-la-base-suite.md` l. 18, 24 et 26, et `cabinets-suite.md` l. 48, 52, 53 et 66. Chaque renvoi s'y lit dans le fichier nommé ou dans sa suite, en particulier :
  - `cabinets.md`, « verrouille d'abord la ligne de la société » : l. 42 ;
  - « Isolation des sociétés et des établissements, lectures permises hors portée » : c'est bien le titre de `isolation-et-lectures.md`, et « relit, dans sa transaction, la ligne du lien » s'y lit l. 51 ;
  - « Tables de la base, suite », « Verrous d'un dossier » : renvoi lu depuis la l. 48 ;
  - « ci-dessus, « Verrous du départ » » : renvoi lu depuis la l. 52.
- **Fichiers de la proposition.**
  - Chaque ligne de chaque « avant », de chaque « apres » et de chaque raison se lit dans `proposition.md`.
  - La section « Corrections du tour 4 » et les parties « Tables et base » (verrous du départ, verrous d'un dossier) et « Tests » (place des documents, concurrence) reprennent bien les trois corrections.
  - Aucun « apres » ne contient d'adresse e-mail, d'identifiant de modèle d'IA, de prix chiffré ni de code de tour (T4-n, V3-n).
- **Contrôle de l'étude.** En simple recoupement, `outils/controle.py` rend « AUCUNE ERREUR ».

## 2. Les trois corrections, une par une

### T4-1 · Les gestes d'un lien prennent la ligne de la société cliente en `FOR NO KEY UPDATE` : fait

- **Ce qui est écrit.** La phrase est ajoutée à la l. 18, après la clause de l'envoi, qui reste mot pour mot, « la ligne de la société dans `place_documents`, autre table, restant la dernière » comprise. C'est le texte recommandé, avec ses deux renvois.
- **Le cycle se ferme.** J'ai rejoué les courses sur la table « Conflicting Row-Level Locks » de la documentation de PostgreSQL (§ 6).
  - La fin du lien tient la société cliente en `FOR NO KEY UPDATE`, puis attend le lien.
  - Le geste du cabinet tient le lien en `FOR SHARE`, puis vérifie sa clé étrangère en `FOR KEY SHARE`. Cette vérification passe, puis le geste valide.
  - Il ne reste donc plus de cycle, pour un message, une demande de documents, une remise, une CA3 déposée comme pour le dépôt de l'expert-comptable déclaré.
- **Ce qui reste exclu.**
  - Les gestes d'un lien s'excluent toujours entre eux : `FOR NO KEY UPDATE` contre `FOR NO KEY UPDATE`.
  - Ils excluent toujours le `FOR SHARE` de l'envoi, et le verrou partagé que prend la vente du propriétaire (`comptes-et-equipe.md` l. 103).
  - La sérialisation de `cabinets.md` l. 42 et l'ordre de l'envoi fixé au tour 3 tiennent.
- **Correction du SIREN.** Elle ne fait pas de nouveau cycle avec ces gestes.
  - L'unicité du SIREN est un index unique partiel (`inscription-et-verification.md` l. 18). PostgreSQL ne le compte pas pour prendre `FOR UPDATE`.
  - Un `UPDATE` du SIREN prend donc `FOR NO KEY UPDATE`, sauf si la procédure prend elle-même un `FOR UPDATE` explicite : voir V4-1, autre voie.
  - L'unicité (id, type) ne bouge jamais : un déclencheur refuse tout changement de `type` (`tables-de-la-base.md` l. 39).
- **Tests.**
  - L. 26 : la fonction qui verrouille en partage la ligne de la société cliente pour l'envoi est testée permise, refusée à un compte sans lien actif avec cette société, et refusée sans sa politique.
  - L. 66 : deux paires sont ajoutées, sans interblocage. La première est la fin du lien face à un message, une demande de documents, la remise d'un livrable ou d'un FEC, ou une CA3 déposée. La seconde est la fin d'une déclaration face à un dépôt de l'expert-comptable déclaré.
- **Le reste ne change pas, à bon droit.**
  - La raison des entrées 12 et 26 dit « contradiction avec le lot 1 (T3-7), étendue à tous les gestes du cabinet ».
  - `cabinets.md` (39 989) n'a pas de place pour un renvoi. Rien n'en manque : `tables-de-la-base-suite.md` a la clé `paths` `app/**`, et se charge donc pour tout code de ces gestes.
  - `isolation-cabinets.md` reste juste : un mode de verrou n'ajoute aucune lecture.
  - `tables-de-la-base.md` l. 165 ne cite `FOR UPDATE` et `FOR SHARE` qu'en exemples. `FOR NO KEY UPDATE` demande lui aussi le droit de modifier la ligne.

### T4-2 · La tâche du départ ne finit que les liens du départ : fait

- **L. 48.**
  - La tâche « met fin aux seuls liens nés avant que la société du cabinet passe « Résiliée », chacun dans sa propre transaction, qui verrouille la société cliente, puis le lien, puis le dossier […] ; un lien né après une réactivation n'est jamais touché ».
  - La coupe de la phrase est juste : « qui verrouille la société cliente » reste rattaché à la transaction.
  - La marque « (décision de Claude, option recommandée) » est déjà en place.
- **Fidélité à K5.** La voie suit K5 : « au départ, tous ses liens finissent […] le jour où le départ prend effet ». Elle ne vise que les liens de ce jour-là, et la l. 53 (« un cabinet réactivé ne retrouve aucun lien ») est tenue.
- **L'autre voie.** Elle n'est pas prise, à juste titre : elle changeait la réactivation le jour même (`abonnements.md` l. 81, décision de l'éditeur, précisée par Claude).
- **Test (l. 66).** Il est complété comme demandé : réactivation pendant la tâche, puis naissance d'un lien ; le lien neuf est gardé sans aucun avis du départ, et les liens du départ sont tous finis, sans écart à la nuit.
- **Ce qui reste.** La donnée et l'instant qui portent le critère ne sont pas dits (V4-2). L'avis à la naissance d'un lien, à la l. 52, n'est pas accordé au nouveau test (V4-3).

### T4-3 · Fin du lien et fermeture d'un établissement en concurrence : fait

- **L. 66.** La paire est ajoutée, mot pour mot : « fin du lien et fermeture, puis fin du lien et réouverture, d'un établissement où le dossier a une fiche, sans écart à la nuit ».
- **La règle.** Elle était déjà juste et ne change pas (`tables-de-la-base-suite.md` l. 24 : chacune verrouille le dossier, puis relit l'état de l'établissement et du dossier).

## 3. Défauts nouveaux (tous non bloquants)

### V4-1 · Le verrou « en écriture » de la ligne de la société du cabinet n'a pas de mode

**Où.**
- `cabinets-suite.md` l. 48 : « « Quitter PILIQI », son annulation et la tâche qui applique le départ la verrouillent en écriture ».
- `tables-de-la-base-suite.md` l. 24 : la levée de la suspension et la réactivation de la société du cabinet recalculent le montant à régler « dans leur transaction » et verrouillent en écriture chaque dossier.
- `tables-de-la-base-suite.md` l. 18 : la phrase de T4-1 ne vise que la société cliente.

**Le défaut.** C'est le mécanisme de T4-1, de l'autre côté du lien.

- Une table de niveau Cabinet porte la clé (societe_id, type_societe) vers `societes` (id, type) (`tables-de-la-base.md` l. 39). Le journal d'audit de la société est une table de la société (`emails-audit-fichiers.md` l. 38, `vitesse-et-tables-de-totaux.md` l. 41).
- Une ligne écrite dans l'une de ces tables vérifie sa clé en `FOR KEY SHARE` sur la ligne de la société du cabinet. Seul un `FOR UPDATE` la bloque.
- Si le geste qui verrouille « en écriture » la ligne de la société du cabinet prend `FOR UPDATE`, deux courses peuvent s'interbloquer. Dans les deux cas, PostgreSQL rend une erreur technique.
  1. **Réactivation pendant la tâche du départ.** C'est le cas même du test de T4-2.
     - La réactivation tient la ligne de la société du cabinet, puis attend chaque dossier pour le recalcul (l. 24, dans l'ordre de la l. 18).
     - Une transaction de la tâche tient la société cliente, le lien et le dossier, puis écrit au journal d'audit du cabinet, ou une ligne de niveau Cabinet. Sa clé attend alors la ligne de la société du cabinet.
     - La même course existe entre la levée de la suspension du cabinet et une fin de lien décidée du côté du client.
  2. **Tâche du départ et geste du cabinet sur une invitation ou une demande.**
     - La première transaction de la tâche tient la ligne de la société du cabinet, puis attend chaque invitation et demande ouverte pour la passer « Close ».
     - Un retrait d'invitation ou un refus de demande par le cabinet (`cabinets.md` l. 43) tient l'invitation ou la demande, puis écrit une ligne qui vise la société du cabinet.
- **Rien ne fixe le mode.** Ce texte n'en dit aucun. La phrase de T4-1, qui ne vise que la société cliente, invite même à lire « en écriture » comme `FOR UPDATE` pour le cabinet.
- **Les tests.** Le test de la réactivation pendant la tâche (l. 66) ne dit pas « sans interblocage ». La paire de la tâche du départ et d'un retrait d'invitation ou d'un refus de demande manque.
- **La certitude.** Cet interblocage n'est que plausible : il dépend des lignes qu'écrit chaque geste après ses verrous. Mais le correctif ne coûte rien. `FOR NO KEY UPDATE` exclut toujours le `FOR SHARE` de la naissance d'un lien (l. 48), celui de l'envoi, qui relit le cabinet actif sous verrou (l. 18), et le verrou partagé de la vente du propriétaire du cabinet.

**Correction recommandée.**

- À `tables-de-la-base-suite.md` l. 18, à la suite de la phrase de T4-1, ajouter : « de même, la ligne de la société du cabinet que verrouillent en écriture « Quitter PILIQI », son annulation, la tâche qui applique le départ ou la révocation, la levée de la suspension et la réactivation (voir `cabinets-suite.md`, « Verrous du départ ») se prend en `FOR NO KEY UPDATE`, aucun de ces gestes ne changeant `id` ni `type` ».
- À `cabinets-suite.md` l. 66 :
  - ajouter « sans interblocage » au test de la réactivation pendant la tâche du départ ;
  - ajouter la paire « tâche du départ et retrait d'une invitation ou refus d'une demande par le cabinet, sans interblocage ».
- Raison : T4-1 étendu à la société du cabinet. C'est une décision de Claude, purement technique : aucune question.

**Autre voie, plus générale.** Écrire une seule règle : « toute ligne de `societes` qu'un geste verrouille en écriture, sans changer son `id` ni son `type`, se prend en `FOR NO KEY UPDATE` ».
- Cette règle couvre aussi la transmission de la propriété (`comptes-et-equipe.md` l. 103 : elle « verrouille d'abord la ligne de la société ») et une procédure de correction du SIREN qui prendrait un `FOR UPDATE` explicite.
- Elle déborde le lot 2. `tables-de-la-base.md` est plein : elle irait dans `tables-de-la-base-suite.md`.

### V4-2 · T4-2 : le critère « nés avant que la société du cabinet passe « Résiliée » » n'a ni donnée durable ni instant fixé

**Où.** `cabinets-suite.md` l. 48 ; la raison de l'entrée 12 (« ce critère se recalcule si la tâche s'arrête puis reprend »).

**Le défaut.**
- **La donnée.** Pour se recalculer à la reprise de la tâche, même après une réactivation, le critère doit lire deux données durables et comparables : l'instant de la naissance de chaque lien et l'instant du passage « Résiliée ». Ce second instant doit être gardé après la réactivation.
- **Aucune règle ne les fixe.** J'ai cherché « date d'effet », « prend effet », « né le », « instant », `now()` et `clock_timestamp()` dans `abonnements.md`, `cabinets.md`, `cabinets-suite.md` et `tables-de-la-base-suite.md`. Je n'ai trouvé aucune règle qui dise quels instants se gardent, ni où. On n'y lit que des dates d'effet au jour, et les limites du jour d'effet de la l. 63.
- **Course la plus grave : un lien du départ jamais fini.** Elle se produit si les instants sont pris à `now()`, l'heure du début de la transaction, et elle n'a besoin d'aucune réactivation.
  - La transaction de la tâche commence à T0, puis demande le verrou en écriture de la société du cabinet.
  - Une naissance de lien, commencée à T1 > T0, tient déjà ce verrou en partage (l. 48). Elle relit le cabinet actif, puis valide.
  - La tâche obtient alors le verrou et passe la société « Résiliée » avec l'instant T0.
  - Le lien porte T1 > T0 : il paraît né après le passage, et la tâche ne le finit jamais. C'est contraire à K5 (« au départ, tous ses liens finissent ») et à la l. 53.
- **Course inverse, plus rare : un lien neuf fini.**
  - Une naissance commence avant le passage « Résiliée ».
  - Elle n'obtient le verrou partagé de la société du cabinet qu'après une réactivation, par exemple parce qu'elle attendait d'abord la ligne de la société cliente.
  - Elle porte alors une heure antérieure au passage. Si la tâche tourne encore, elle finit ce lien neuf, contre la dernière phrase de la l. 48 et contre le test de la l. 66.

**Correction recommandée.** Elle ferme les deux courses avec une seule donnée par lien et une seule par départ.
- Compléter ainsi la l. 48, après « aux seuls liens nés avant que la société du cabinet passe « Résiliée » » : « , l'instant de la naissance d'un lien et celui du passage « Résiliée » se prenant à l'horloge (`clock_timestamp()`), chacun après le verrou de la ligne de la société du cabinet, et l'instant du passage restant gardé après une réactivation ».
- L'ordre des deux verrous, qui s'excluent, donne alors l'ordre des deux instants.
- La colonne de l'instant du passage, qui se garde après une réactivation, se déclare dans `tables-de-la-base-suite.md`.
- Tests :
  - en concurrence (l. 66) : la tâche du départ et une naissance de lien qui tient déjà le verrou partagé de la société du cabinet, ce lien fini par la tâche ;
  - la tâche arrêtée puis reprise après une réactivation, qui ne finit que les liens nés avant le passage.

**Autre voie.** La transaction qui passe la société du cabinet « Résiliée » note elle-même, sous son verrou, les liens actifs comme liens du départ, et cette note reste après une réactivation. Elle évite toute comparaison d'heures. Mais elle ajoute, dans cette transaction, une écriture sur chaque lien. Il faudrait la rejouer avec l'ordre des verrous de la l. 18 (société cliente, société du cabinet, lien), que cette transaction prendrait à rebours.

### V4-3 · L'avis de la naissance d'un lien reste dû, à la lettre, après une réactivation

**Où.** `cabinets-suite.md` l. 48 (« la naissance d'un lien […] relit qu'il est actif et la date de son départ s'il est confirmé ») et l. 52 (« le propriétaire de tout client lié après la confirmation lit le premier de ces avis à la naissance du lien »).

**Le défaut.**
- Le test ajouté au tour 4 (l. 66) veut que le client d'un lien né après une réactivation n'ait « aucun avis du départ ». `reponses-tour4.md` l'affirme aussi, parce que la l. 52 « suit la l. 48 ».
- Ce renvoi ne vaut que pour l'avis du jour d'effet (« a quitté PILIQI »), dont la l. 52 renvoie à « Verrous du départ ».
- L'avis à la naissance n'a, lui, aucune borne :
  - le départ d'un cabinet réactivé a bien été confirmé ;
  - un client lié après la réactivation est bien « lié après la confirmation » ;
  - à la lettre, il lit donc « Votre cabinet [dénomination] quitte PILIQI le JJ/MM/AAAA : votre lien avec lui prendra fin ce jour-là. », avec une date passée.
- Seules les pages qui disent la date (« jusqu'au jour d'effet ») ont une borne.

**Correction recommandée.**
- À la l. 48, écrire « la date de son départ s'il est confirmé et n'a pas encore pris effet ».
- À la l. 52, écrire « le propriétaire de tout client lié après la confirmation et avant le jour d'effet ».
- Raison : T4-2, et l'accord avec le test de la l. 66.

## 4. Remarque hors du lot 2 (reprise des tours 2 et 3, toujours vraie)

- `cabinets-suite.md` l. 31 dit encore « hors une commission de [prix] HT ». C'est juste au commit 348f0bf0.
- Le lot 1 bis (commission de 0,22 € TTC partout) récrit l'annonce de la commission, et chaque texte de la commission y prend le prix TTC. Ce lot ne voit pas ce fichier nouveau.
- Le lot qui se commite le second doit écrire « [prix] TTC » dans cette seule mention de la commission. Ce n'est pas un défaut du lot 2. Les autres prix de la ligne ne sont pas visés par le lot 1 bis.

## 5. Mots de l'éditeur

J'ai relu les dernières sections de `decision-editeur-23-12-gratuit-et-commission.md` : nouvelle proposition, réponse « tout est gratuit », membres et place, dépôts du cabinet. J'ai relu aussi, dans `decisions-de-claude.md`, la section « Après la critique de la partie cabinet » en entier : option A, K1 à K8, E3, E4, C1 à C23, PO, ordre des lots.

- **Le cabinet a tout gratuit, sans condition ni limite.** Le tour 4 n'ajoute aucun prix, aucun seuil, aucune condition et aucun moyen de paiement (C13).
- **Le cabinet ne travaille qu'avec ses clients liés : ni dossier, ni fiche, ni facture hors d'eux.**
  - Le tour 4 n'ouvre aucune écriture hors d'un lien actif ou d'une déclaration.
  - Le mode d'un verrou ne change aucun droit.
  - Le lien neuf qu'une réactivation laisse naître est un lien comme un autre.
- **E1 et K7, version stricte.** Rien ne change : aucune facture après la fin du lien.
- **K5 et E4 (« Quitter PILIQI »).** « Au départ, tous ses liens finissent, clients prévenus, le jour où le départ prend effet. » T4-2 ne finit que ces liens-là. Après une réactivation, le cabinet ne retrouve aucun d'eux (l. 53).
- **Paiement noté, sans opération de banque.** Le tour 4 n'y touche pas.
- **Marques.** Les ajouts du tour 4 sont sous des marques déjà en place :
  - « (décision de Claude) » à la fin de la l. 18 ;
  - « (décision de Claude, option recommandée) » à la fin des l. 26 et 48 ;
  - la liste des tests de la l. 66, qui suit le protocole n° 3.

## 6. Droit, base et isolation

- **PostgreSQL.** J'ai relu la documentation officielle, chapitre « Explicit Locking ».
  - **Table « Conflicting Row-Level Locks ».** `FOR KEY SHARE` n'entre en conflit qu'avec `FOR UPDATE`. `FOR SHARE` entre en conflit avec `FOR NO KEY UPDATE` et `FOR UPDATE`. `FOR NO KEY UPDATE` entre en conflit avec `FOR SHARE`, `FOR NO KEY UPDATE` et `FOR UPDATE`.
  - **`FOR NO KEY UPDATE`.** Il « will not block `SELECT FOR KEY SHARE` », et tout `UPDATE` qui ne prend pas `FOR UPDATE` le prend.
  - **`FOR UPDATE`.** Un `UPDATE` le prend quand il change une colonne qui porte un index unique utilisable par une clé étrangère, « so partial indexes and expressional indexes are not considered ».
  - **Conclusion.** `reponses-tour4.md` cite ces règles exactement. La correction de T4-1 est juste, et V4-1 s'appuie sur la même page.
- **Isolation.**
  - Le tour 4 n'ajoute aucune lecture hors portée.
  - La fonction qui verrouille en partage la ligne de la société cliente reste une fonction de la base faite pour cela, qui vérifie le droit du compte (`tables-de-la-base.md` l. 167). Son refus est maintenant testé, sans sa politique compris.
  - Le verrou de la société cliente pris par un geste du cabinet reste celui d'une ligne d'une autre portée, comme au tour 3.
- **Droit.**
  - Aucune règle nouvelle du tour 4 ne touche au droit de la profession ni aux données personnelles.
  - Les citations du décret n° 2012-432 (art. 156 et 168) et du RGPD (art. 28, § 3, g) ne changent pas.
  - Aucune règle ne repose sur une source non officielle seule. Aucun prix n'est écrit.
