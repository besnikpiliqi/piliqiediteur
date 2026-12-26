# W30 · lot 2 · réponses au tour 4 de la relecture

Les trois défauts de la relecture du tour 4 sont numérotés ici T4-1 à T4-3, dans l'ordre de sa liste ; ce sont V3-1 à V3-3 de `verification-tour3.md`. Tous sont non bloquants, et aucun n'est jugé faux. Chacun est corrigé par sa voie recommandée dans `proposition.json`, puis repris dans `proposition.md`. La copie d'avant est dans `avant-correction-tour4/`.

## Contrôle et tailles

- `python3 -I outils/controle.py proposition.json` répond « AUCUNE ERREUR » (sortie dans `travail/sortie-controle-tour4.txt`).
- La proposition garde ses 87 entrées. Seules deux entrées changent, toutes deux des fichiers nouveaux, et seulement dans leur `apres` et leur `raison` : chaque « avant » est identique. `couverture-lot2.tsv` ne change donc pas.
- `questions-lot2.md` ne change pas : aucune question nouvelle (voir plus bas).
- Tailles après le lot, mesurées par `len()` :

  | Fichier | Avant le tour 4 | Après le tour 4 |
  |---|---|---|
  | `cabinets-suite.md` | 21 193 | 21 752 |
  | `tables-de-la-base-suite.md` | 15 061 | 15 838 |

  Aucun autre fichier ne change.
- **Pour refaire les corrections**, depuis la copie d'avant :
  1. `travail/corriger_tour4.py` ;
  2. `travail/corriger_textes_tour4.py` ;
  3. `travail/ecrire_proposition_md.py travail/sortie-controle-tour4.txt`, qui lit aussi `travail/textes_tour4.py`.

  Relancer un script d'un tour précédent perdrait ces corrections.

## T4-1 · Les gestes d'un lien prennent la ligne de la société cliente en `FOR NO KEY UPDATE` (voie recommandée)

### Ce qui est vrai dans le défaut

- `isolation-et-lectures.md` l. 51 dit que « tout geste d'un compte du cabinet ou de l'expert-comptable déclaré qui lit ou écrit chez le client relit, dans sa transaction, la ligne du lien, verrouillée en partage ». Cela vaut pour un message, une demande de documents, la remise d'un livrable ou d'un FEC, une CA3 déposée et le dépôt de l'expert-comptable déclaré.
- La preuve de `reponses-tour3.md` vaut pour chacun d'eux. Une ligne qu'il écrit dont la clé étrangère vise la société cliente dans `societes` y prend `FOR KEY SHARE`, que bloque un `FOR UPDATE`. Pendant ce temps, la fin du lien ou de la déclaration tient d'abord cette ligne (`cabinets.md` l. 42), puis attend le lien. Le cycle reste donc ouvert hors de l'envoi.
- La fonction qui verrouille en partage la ligne de la société cliente pour l'envoi n'avait pas de test du refus, alors que celle du verrou du lien en a un.

### Le mode de verrou

Documentation de PostgreSQL, « Explicit Locking », table « Conflicting Row-Level Locks », relue :

- `FOR KEY SHARE` n'entre en conflit qu'avec `FOR UPDATE`.
- `FOR NO KEY UPDATE` entre en conflit avec `FOR SHARE`, `FOR NO KEY UPDATE` et `FOR UPDATE`.
- Un `UPDATE` qui ne change aucune colonne d'une unicité utilisable par une clé étrangère prend `FOR NO KEY UPDATE`.

Avec `FOR NO KEY UPDATE` :
- la vérification d'une clé étrangère de tout geste du cabinet ou de l'expert-comptable déclaré passe sans attendre, et le cycle se ferme sans verrou de plus ;
- les gestes qui créent, rattachent ou terminent un lien ou une déclaration s'excluent encore entre eux, si bien que la sérialisation de `cabinets.md` l. 42 reste ;
- ils excluent encore le `FOR SHARE` de l'envoi, si bien que l'ordre de l'envoi fixé au tour 3 reste.

### Ce qui est écrit

- **`tables-de-la-base-suite.md`, « Verrous d'un dossier » (l. 18).**
  - La phrase est ajoutée après la clause de l'envoi, qui reste telle quelle, « la ligne de la société dans `place_documents`, autre table, restant la dernière » comprise.
  - Elle reprend le texte du défaut, avec ses deux renvois. Le premier, « verrouille d'abord la ligne de la société », se lit à `cabinets.md` l. 42. Le second, « relit, dans sa transaction, la ligne du lien », se lit à `isolation-et-lectures.md` l. 51. La proposition ne touche ni l'une ni l'autre de ces lignes.
- **Liste des tests (l. 26).** Après « la garde sans la politique de la fonction de verrou du lien, qui refuse », un test de la fonction qui verrouille en partage la ligne de la société cliente pour l'envoi du cabinet lié : permise, refusée à un compte sans lien actif avec cette société, et refusée sans sa politique.
- **`cabinets-suite.md`, concurrence (l. 66).** Deux paires, sans interblocage :
  - la fin du lien et un message, une demande de documents, la remise d'un livrable ou d'un FEC ou une CA3 déposée par le cabinet pour son client ;
  - la fin d'une déclaration et un dépôt de l'expert-comptable déclaré.
- **Raison des deux entrées.** Elle dit que c'est la contradiction avec le lot 1 (T3-7), étendue à tous les gestes du cabinet.
- **Ce qui ne change pas.** `isolation-cabinets.md` reste tel quel, puisque le mode d'un verrou n'ajoute aucune lecture. `vitesse-et-tables-de-totaux.md` et `tables-de-la-base.md` restent aussi tels quels : l. 165 de ce dernier ne cite `FOR UPDATE` et `FOR SHARE` qu'en exemples, et `FOR NO KEY UPDATE` demande, comme eux, le droit de modifier la ligne.

### L'autre voie

Elle étendrait la clause de l'envoi à tout geste du cabinet lié : un verrou en partage de la société cliente d'abord, une mention dans `isolation-cabinets.md`, et un traitement à part de l'expert-comptable déclaré. Elle n'est pas prise :
- elle demande plus de texte et un verrou de plus par geste ;
- elle ne couvre pas d'elle-même l'expert-comptable déclaré.

Elle est purement technique et ne touche ni à l'argent ni au droit d'un tiers : aucune question n'est posée.

## T4-2 · La tâche du départ ne finit que les liens du départ (voie recommandée)

- **`cabinets-suite.md`, « Verrous du départ » (l. 48).** La tâche « met fin aux seuls liens nés avant que la société du cabinet passe « Résiliée », chacun dans sa propre transaction, qui verrouille la société cliente, puis le lien, puis le dossier, et tient son montant à régler […] ; un lien né après une réactivation n'est jamais touché ».
  - **Pourquoi la phrase est coupée.** Le texte du défaut est coupé en deux pour que « qui verrouille la société cliente » reste attaché à « sa propre transaction ». Mis tel quel avant ce « qui », le texte l'aurait rattaché au lien né après une réactivation.
- **Pourquoi c'est juste.**
  - K5 et E4 ne visent que les liens qui existent au jour d'effet.
  - La l. 53 (« un cabinet réactivé ne retrouve aucun lien ») veut que ceux-là finissent tous, même après une réactivation le jour même (`abonnements.md` l. 81).
  - Aucun lien ne naît tant que la société est « Résiliée », puisque la naissance relit que le cabinet est actif (l. 48). Le critère se recalcule donc si la tâche s'arrête puis reprend.
- **L'avis du départ.** La l. 52 fait finir « chaque lien » « avec les effets d'une fin décidée du côté du cabinet (ci-dessus, « Verrous du départ ») ». Elle suit donc la l. 48, et le client d'un lien né après la réactivation ne reçoit aucun avis du départ. Les l. 52 et 53 et `abonnements.md` l. 78 et 81 ne changent pas.
- **Test (groupe `concurrence`, l. 66).** Le cas du tour 3 est complété plutôt que doublé : réactivation d'un cabinet parti pendant la tâche du départ, puis naissance d'un lien, le lien neuf gardé sans aucun avis du départ et les liens du départ tous finis, sans écart à la nuit.
- **L'autre voie : non prise.** Elle refuserait la réactivation d'un cabinet parti tant qu'un lien du départ reste à finir, ce qui pose deux problèmes :
  - elle changerait la réactivation le jour même de `abonnements.md` l. 81, décision de l'éditeur ;
  - elle demanderait une alerte nouvelle et son image.

  La voie prise ne change aucune décision de l'éditeur. L'autre voie ne touche ni à l'argent, puisque le cabinet n'a ni prix ni moyen de paiement, ni au droit d'un client. Aucune question n'est donc posée.

## T4-3 · Fin du lien et fermeture d'un établissement en concurrence

- **`cabinets-suite.md`, concurrence (l. 66).** Ajout, avant « fermeture d'un établissement et avoir sur une facture de cet établissement » : « fin du lien et fermeture, puis fin du lien et réouverture, d'un établissement où le dossier a une fiche, sans écart à la nuit ».
- **Pourquoi.** Depuis T3-2, la fin du lien pose la colonne du montant à régler selon l'état des établissements qu'elle lit, et la fermeture en retire ce qui reste dans l'établissement fermé.
- **La règle reste.** Chacune verrouille le dossier, puis relit l'état du dossier et de l'établissement (`tables-de-la-base-suite.md` l. 24). Seul le test manquait.

## `proposition.md`

- Une section « Corrections du tour 4 » est ajoutée.
- La partie « Tables et base » est reprise : verrous du départ, verrous d'un dossier, et le blanc de trop dans « le dossier , et tient » retiré.
- La partie « Tests » est reprise : place des documents et concurrence.
- Les tailles et les lignes changées sont recalculées par `travail/ecrire_proposition_md.py`.
