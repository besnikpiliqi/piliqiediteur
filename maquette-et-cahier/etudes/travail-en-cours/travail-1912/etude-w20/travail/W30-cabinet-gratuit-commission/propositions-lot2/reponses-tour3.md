# W30 · lot 2 · réponses au tour 3 de la relecture

Les sept défauts de la relecture du tour 3 sont numérotés ici T3-1 à T3-7, dans l'ordre de sa liste ; ce sont V2-1 à V2-7 de `verification-tour2.md`. Tous sont non bloquants. Chacun est traité dans `proposition.json`, et, quand il les touche, dans `questions-lot2.md` et `proposition.md`. La copie d'avant est dans `avant-correction-tour3/`.

Un défaut est jugé faux dans sa cause : T3-7. Son effet, un interblocage entre la fin d'un lien et un envoi du cabinet, existe pourtant par un autre chemin. Sa correction est donc écrite, sous une forme exacte. La première partie en donne la preuve, la seconde dit ce qui est fait pour chaque défaut.

## Contrôle et tailles

- `python3 -I outils/controle.py proposition.json` répond « AUCUNE ERREUR » (sortie dans `travail/sortie-controle-tour3.txt`).
- La proposition garde ses 87 entrées. Chaque correction tient dans une entrée qui existait déjà, et `couverture-lot2.tsv` ne change donc pas.
- Tailles après le lot, mesurées par `len()` :

  | Fichier | Avant le tour 3 | Après le tour 3 |
  |---|---|---|
  | `cabinets-suite.md` | 20 425 | 21 193 |
  | `tables-de-la-base-suite.md` | 14 111 | 15 061 |
  | `isolation-cabinets.md` | 33 235 | 34 041 |
  | `equipe-du-cabinet.md` | 30 806 | 30 862 |
  | `nouveau-piliqi.md` | 18 844 | 18 934 |

- `cabinets.md` (39 989), `vitesse-et-tables-de-totaux.md` (39 907) et `CLAUDE.md` (24 251) ne changent pas.
- **Pour refaire les corrections**, depuis la copie d'avant :
  1. `travail/corriger_tour3.py` ;
  2. `travail/corriger_questions_tour3.py` ;
  3. `travail/corriger_textes_tour3.py` ;
  4. `travail/ecrire_proposition_md.py travail/sortie-controle-tour3.txt`, qui lit aussi `travail/textes_tour3.py`.

  Relancer un script d'un tour précédent perdrait ces corrections.

## Preuve : T3-7 est faux dans sa cause, juste dans son effet

### Ce que dit le défaut

L'envoi du cabinet lié tient le lien en partage, puis « la fonction de la place verrouille « en dernier » la société cliente (`FOR UPDATE`) ». La fin du lien tient la ligne de la société (`cabinets.md` l. 42), puis attend le lien. Le défaut demande donc que l'envoi verrouille d'abord la ligne de la société cliente, la fonction de la place la reprenant « sans attendre, puisque la transaction la tient déjà ».

### Pourquoi la cause est fausse

Les deux verrous ne visent pas la même ligne.

- **La fonction de la place.** Elle verrouille la ligne de la société dans la table `place_documents`, et non sa ligne dans `societes` :
  - `place-des-documents.md` l. 16 : « la ligne de la société dans `place_documents` […] se verrouille en dernier, après la ou les lignes de tête du journal d'audit que le geste écrit » ;
  - `vitesse-et-tables-de-totaux.md` l. 97 décrit la même table, « une ligne par société », et sa fonction « lève une erreur si elle ne touche aucune ligne », « une ligne absente étant une erreur, jamais un zéro ». Cela ne vaut que pour `place_documents`.
- **La fin d'un lien.** Elle verrouille d'abord la ligne de la société cliente dans `societes` (`cabinets.md` l. 42, « verrouille d'abord la ligne de la société et relit l'état »).

La phrase demandée, « la fonction de la place la reprend sans attendre, puisque la transaction la tient déjà », serait donc fausse : verrouiller `societes` ne fait rien tenir dans `place_documents`. Elle n'est pas écrite.

Verrouiller plutôt d'abord la ligne de `place_documents` serait pire, pour deux raisons :
- cela contredirait le lot 1, qui la veut « en dernier, après la ligne de tête du journal d'audit » ;
- un envoi d'un compte de la société prend la ligne de tête de son journal d'audit puis `place_documents` (`place-des-documents.md` l. 16), et l'envoi du cabinet s'inscrit au même journal (`isolation-cabinets.md` l. 33, « l'envoi s'inscrit au journal d'audit de la société »). Les deux envois s'interbloqueraient.

### Pourquoi l'effet est juste

L'interblocage peut exister quand même, par la vérification des clés étrangères, et l'ordre des verrous doit de toute façon être le même pour les deux gestes.

- **Le mode de verrou.** PostgreSQL vérifie une clé étrangère en prenant sur la ligne visée un verrou `KEY SHARE`. Les notes de version 9.3 de PostgreSQL disent que « foreign key checks use the new KEY SHARE lock mode ». Ce verrou est bloqué par un `SELECT FOR UPDATE`. La documentation, « Explicit Locking », section des verrous de ligne, le dit ainsi : `FOR KEY SHARE` « Behaves similarly to `FOR SHARE`, except that the lock is weaker: `SELECT FOR UPDATE` is blocked ».
- **Quand l'envoi en prend un.** Les règles ne disent pas que toute table de niveau Société a une clé vers `societes` : `tables-de-la-base.md`, « Niveaux », ne l'écrit que pour le niveau Cabinet. Le cycle naît donc dès qu'une ligne écrite par l'envoi chez la société cliente (fichier, ligne d'envoi, ligne de son journal d'audit) porte une clé vers la ligne de cette société dans `societes`, aujourd'hui ou dans un lot à venir.
- **Le cycle :**
  1. l'envoi relit le lien sous verrou partagé (`vitesse-et-tables-de-totaux.md` l. 97, « après la relecture sous verrou du lien actif et du cabinet actif »), puis écrit, et sa clé attend la ligne de `societes` ;
  2. la fin du lien tient cette ligne en `FOR UPDATE` (`cabinets.md` l. 42 ; `tables-de-la-base.md` l. 165), puis attend le lien en écriture.

  Chacun attend l'autre, et PostgreSQL en abandonne un, sur une erreur technique.
- **L'ordre commun.** Même sans une telle clé, la l. 18 fixe l'ordre de tout geste qui verrouille plusieurs lignes parmi la société cliente, la société du cabinet, le lien et le dossier. Prendre la société cliente en tête de l'envoi le met dans cet ordre et ferme le cycle dans tous les cas.

Le croisement existait au commit entre le lot 1 et `cabinets.md` l. 42. La l. 18 de `tables-de-la-base-suite.md` (« Verrous d'un dossier ») en faisait une contradiction écrite. La raison de l'entrée le dit maintenant.

### Ce qui est écrit

À la l. 18 de `tables-de-la-base-suite.md` :

- Un envoi du cabinet lié chez son client verrouille en partage, avant toute écriture, la ligne de la société cliente dans `societes`, comme une ligne d'une autre portée. Il le fait par une fonction de la base faite pour cela, que `tables-de-la-base.md` l. 167 prévoit déjà ; aucune fonction n'est nommée ni créée.
- Il relit ensuite sous verrou le cabinet actif, puis le lien actif.
- La ligne de la société dans `place_documents`, autre table, reste la dernière.

L'ordre de l'envoi devient celui de la fin du lien : société cliente, société du cabinet, lien. Le cycle disparaît.

- **Le mode partagé.** Deux envois en même temps ne s'attendent pas, et une fin du lien attend seulement l'envoi en cours, ou l'inverse.
- **`vitesse-et-tables-de-totaux.md` ne change pas.** Il dit « après la relecture sous verrou du lien actif et du cabinet actif » sans fixer d'ordre, et le verrou de `place_documents` en dernier reste vrai.
- **`isolation-cabinets.md` l. 33 nomme ce verrou.** Cette ligne du lot 1, déjà dans la proposition, décrit l'envoi du cabinet chez son client. La liste des lectures permises ne permet que ce qu'elle nomme. L'envoi s'y fait donc maintenant « après le verrou en partage de la ligne de cette société dans `societes`, dont rien ne lui est rendu, puis la relecture sous verrou du cabinet actif et du lien actif ». La raison de l'entrée dit que c'est la contradiction avec le lot 1 qui fait changer ce texte.
- **Le moyen du verrou.** `tables-de-la-base.md` l. 167 dit qu'« une ligne d'une autre portée qu'un geste doit verrouiller […] se verrouille par une fonction de la base faite pour cela ». La parenthèse qui cite la ligne du lien n'est qu'un exemple. La l. 18 renvoie à cette règle, sans nommer ni créer de fonction de plus.

Test du groupe `concurrence` (`cabinets-suite.md`, « Tests ») : fin du lien et envoi d'un document du cabinet chez son client, en même temps, sans interblocage, l'envoi accepté ou refusé selon l'ordre.

## Ce qui est fait pour chaque défaut

### T3-1 · Mise à zéro au départ et à la révocation : retirée (voie recommandée)

La voie recommandée est prise. L'autre voie aurait gelé la colonne et fait relire la société du cabinet à chaque transaction de la tâche, sans rien gagner.

- **`tables-de-la-base-suite.md`, « Lectures de la fin du lien ».**
  - La fin d'un lien causée par le départ ou la révocation tient la colonne comme toute fin d'un lien.
  - La tâche qui applique le départ ou la révocation ne touche qu'aux dossiers dont elle finit le lien.
  - Tant que la société du cabinet est en lecture seule, la colonne reste exacte, sans être lue ni comparée. La levée et la réactivation la recalculent toujours.
- **Les deux cas faux sont fermés.**
  - Une fermeture d'établissement dans une société résiliée ou révoquée, permise (`societe-et-etablissements.md` l. 21), retire d'une colonne exacte ce qui y reste, sans passer sous zéro.
  - Une réactivation pendant la tâche (`abonnements.md` l. 81) recalcule les colonnes. La tâche ne remet plus rien à zéro ensuite, et chaque lien qu'elle finit pose la colonne de son dossier depuis ses documents (T3-2).
- **Ce que cela annule.** La mise à zéro avait été demandée au tour 1 (V1 de `verification-tour1.md`) et écrite au tour 2 (T2-1). La raison des deux entrées le dit. V1 la demandait parce que la nuit attendait alors une colonne nulle en lecture seule. Depuis T2-1, ni la nuit ni l'« À faire » ne lisent la colonne tant que la société du cabinet est en lecture seule : cette demande n'a donc plus d'objet.
- **`cabinets-suite.md`.**
  - « Verrous du départ » (l. 48) : chaque fin d'un lien de la tâche tient son montant à régler, sans toucher aux autres dossiers.
  - Tests (l. 64) : fermeture d'un établissement d'un cabinet parti ou révoqué, une provision non imputée y restant, permise et sans erreur, puis, pour le cabinet parti, réactivation sans écart. Un cabinet révoqué ne se réactive pas (`abonnements.md` l. 81).
  - Concurrence (l. 66) : réactivation d'un cabinet parti pendant la tâche du départ, sans écart à la nuit.

### T3-2 · La fin du lien pose la colonne

- **`tables-de-la-base-suite.md`, « Lectures de la fin du lien ».** La fin du lien, quelle qu'en soit la cause, départ et révocation compris, pose la colonne au montant d'un dossier au lien terminé, relu dans les documents de ses fiches, sans l'ajouter à ce qu'elle porte déjà. Les autres gestes la changent par incrément.
- **L'exemple du défaut.** Une part rendue de 300 € notée avant la reliaison est déjà dans la colonne du dossier relié. À la seconde fin du lien, la colonne est posée à 300 €, jamais à 600 €.
- **`equipe-du-cabinet.md` l. 61.** La part rendue est « comptée une seule fois si le lien prend fin de nouveau ».
- **Test** (`tables-de-la-base-suite.md`, liste des tests) : reliaison avec une part rendue notée, seconde fin du lien avant l'avoir d'acompte, la part comptée une seule fois, sans écart à la nuit, puis sortie à l'avoir d'acompte.

### T3-3 · Le message du départ ne promet plus de remise

- **`cabinets-suite.md`, « Départ d'un cabinet ».** La fin du message du jour d'effet dit : « ce qu'il ne vous a pas encore remis se règle avec lui hors de PILIQI. »
- **Le droit.** L'art. 168 du décret n° 2012-432 a été relu dans le recueil de l'Ordre (`dl/oec-recueil.txt`). Il oblige à informer le président du conseil régional de l'ordre « de tout litige contractuel qui les conduit à envisager de procéder à la rétention des travaux effectués faute de paiement des honoraires ». Il ne « permet » pas la rétention : il en encadre seulement l'information. Le message ne promet donc rien au nom du cabinet, comme `cabinets.md` l. 71, qui renvoie cette rétention hors de PILIQI.
- **`questions-lot2.md`, QW30-12.**
  - Option a : le message du départ dit seulement, en plus, que ce que le cabinet n'a pas encore remis se règle avec lui hors de PILIQI, sans rien promettre en son nom.
  - Option c : « une remise que le cabinet peut retenir faute de paiement de ses honoraires, le décret n° 2012-432, art. 168, lui demandant d'en informer d'abord le président du conseil régional de l'ordre ».
- **`comptabilite.md` l. 17 (entrée de QW30-12)** dit seulement que le cabinet remet hors de PILIQI le FEC et les comptes. C'est une règle de conduite, pas un message au client au nom du cabinet. Elle ne change pas.

### T3-4 · Les lectures qui tiennent le montant à régler sont nommées

À la fin de `isolation-cabinets.md` l. 40 sont nommées :
- ce qu'on lit : les provisions non imputées, les factures d'acompte impayées et les crédits des fiches de chaque dossier ;
- les gestes qui les lisent pour tenir son montant à régler : la fin du lien (celle que décide le client comprise), la reliaison, la levée de la suspension, la réactivation de la société du cabinet et le contrôle de chaque nuit.

Chacun lit depuis le contexte de la société du cabinet, filtré par elle, établissement par établissement, sur ses index (« Tables de la base, suite », « Lectures de la fin du lien »), sans rien en montrer. C'est la forme de `isolation-espace-de-la-societe.md` l. 54. La l. 77 garde l'écriture du dossier.

### T3-5 · Le dossier avant les documents et la série

- **`tables-de-la-base-suite.md` l. 18.** Le dossier se verrouille avant toute ligne des documents (acompte, facture, crédit) que le geste verrouille, et avant la série de numérotation de l'établissement.
- **Pas de contradiction.** `documents-de-vente.md` l. 36 ne fixe que le verrou de la série à l'émission.
- **Concurrence** (`cabinets-suite.md` l. 66) : note de la répartition et avoir d'acompte du même acompte, sans interblocage.

### T3-6 · La date du départ sur la fiche du cabinet choisi (option recommandée)

L'option recommandée est prise. Elle ne touche ni à l'argent ni au droit d'un tiers : la date est déjà montrée, pour le même cabinet, sur les trois autres pages où un lien se décide.

- **`cabinets-suite.md` l. 52.** Dans la page où une société désigne elle-même un cabinet vérifié, la fiche du cabinet choisi dit « [Cabinet] quitte PILIQI le JJ/MM/AAAA : un lien avec lui prendrait fin ce jour-là. ». La liste des résultats de la recherche ne la dit pas.
- **Pourquoi ici.** `cabinets.md` (l. 55) est plein, à 39 989 caractères.
- **Lecture.** `isolation-cabinets.md` l. 81.
- **Écran en attente d'image.** `nouveau-piliqi.md`, ligne ajoutée à la fin.
- **Tests.** `cabinets-suite.md` l. 64, et le geste en navigateur, l. 68.
