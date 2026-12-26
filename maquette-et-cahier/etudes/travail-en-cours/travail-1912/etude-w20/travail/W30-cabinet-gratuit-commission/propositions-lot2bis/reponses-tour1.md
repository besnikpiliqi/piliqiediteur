# W30 · lot 2 bis · réponses à la vérification du tour 1

J'ai corrigé les huit défauts, D1 à D8, comme le proposait la vérification. Aucun ne m'a semblé faux.

Chaque correction retire ou remplace des mots. S'allongent seulement deux listes de tests (D4 et D6) et la ligne de `nouveau-piliqi.md`, de 10 caractères (D7, « d'un onglet » pour lever l'ambiguïté du pronom). D8 ajoute « ni parti » mais raccourcit sa ligne. Aucune clause n'est ajoutée à une règle.

## Ce que j'ai touché

- **Copies d'avant.** Elles sont dans `avant-correction-tour1/` : `proposition.json`, `couverture-lot2.tsv`, `questions-lot2.md` et `simplification.md`.
- **Script.** Les corrections sont faites par `outils/corriger_tour1.py`.
  - Il relit `avant-correction-tour1/proposition.json` et écrit `proposition.json`.
  - Chaque texte remplacé doit se lire une seule fois, sinon le script s'arrête sans rien écrire.
  - `outils/simplifier.py` redonne, octet pour octet, `avant-correction-tour1/proposition.json`. La vérification est dans `avant-correction-tour1/chaine/`. La chaîne reste donc rejouable : d'abord `simplifier.py`, puis `corriger_tour1.py`.
- **Ce qui change dans `proposition.json`.** Numéros comptés à partir de 0, comme dans `simplification.md`.
  - Les entrées 5, 12, 22, 59 et 84 changent dans « apres » et « raison ».
  - L'entrée 88 change seulement dans « raison ».
  - Rien d'autre ne bouge : fichier, ligne, avant et questions restent les mêmes partout.
  - Dans l'entrée 12, seules les l. 50, 53, 64, 66 et 68 du fichier nouveau changent.
- **Fichiers liés.**
  - `couverture-lot2.tsv` et `questions-lot2.md` restent identiques à leurs copies d'avant. Aucune de leurs lignes ne cite un texte corrigé. La ligne 385 de la couverture dit déjà « une fois son départ terminé ».
  - `simplification.md` est mis à jour (§ 2, 3, 4, 5, 6, 7, 8, 9 et 10), avec un § 11 nouveau qui résume les corrections.

## Défaut par défaut

### D1 · La tâche reprise après une réactivation

Le défaut est juste.

- La réactivation était permise dès la fin du dernier lien, avant que la tâche soit notée finie.
- Or la tâche se reprend toujours jusqu'au bout, et son premier pas n'a pas de condition.
- Une tâche tombée en panne après son dernier lien, puis reprise après une réactivation, aurait donc repassé le cabinet « Résiliée » et fini ses liens neufs.

Ce que j'ai fait :

| Entrée | Fichier, ligne | Avant | Après |
|---|---|---|---|
| 12 | `cabinets-suite.md` l. 53 | « est refusée tant que la tâche du départ ne l'a pas passée « Résiliée » ou qu'un de ses liens est actif » | « est refusée tant que la tâche du départ n'est pas finie » |
| 12 | `cabinets-suite.md` l. 64 | « la réactivation refusée avec son message avant le passage « Résiliée » et tant qu'un de ses liens est actif, puis permise sans aucun lien retrouvé » | « la réactivation refusée avec son message tant que la tâche n'est pas finie, puis permise sans aucun lien retrouvé » |
| 12 | `cabinets-suite.md` l. 66 | « refusée tant qu'un de ses liens est actif, puis permise » | « refusée tant que la tâche n'est pas finie, puis permise » |
| 22 | `isolation-cabinets.md` l. 81 | « , et, à la réactivation d'un cabinet parti, la seule existence d'un de ses liens encore actif, pour la refuser » | retiré |

Hors règles :

- **Raison de l'entrée 12.** Le paragraphe « Simplification » dit la nouvelle condition, et un paragraphe « Lot 2 bis, tour 1 de la vérification » dit pourquoi.
- **Raison de l'entrée 22.** Elle ne nomme plus qu'une lecture. La fin de la tâche se lit dans la société du cabinet elle-même : ce n'est pas une lecture hors portée.
- **Raison de l'entrée 88** (`abonnements.md` l. 81). « n'a pas passé sa société « Résiliée » et fini tous ses liens » devient « n'est pas finie ». Le texte de la règle, « une fois son départ terminé », ne change pas : il disait déjà juste.
- **`simplification.md` § 6.** J'ai retiré la puce « Tâche reprise après une réactivation ». Je l'ai remplacée par une note pour le lot qui code le départ, pas par une règle : la fin de la tâche s'écrit sur la société du cabinet, sous son verrou en écriture, dans une transaction à part, après la fin du dernier lien, et la réactivation la lit sous le même verrou. Ainsi l'ordre des verrous de `tables-de-la-base-suite.md` (« Verrous d'un dossier ») est gardé.

**À accepter par le coordinateur.** Cette correction s'écarte de la lettre du point 2 (« vérifie qu'aucun lien actif ne reste »), mais elle en garde le but :

- elle est plus stricte : la tâche ne finit qu'après avoir fini tous les liens ;
- elle ferme le cas de la tâche reprise ;
- après une réactivation, tout lien est toujours neuf.

### D2 · « Lecture seule pour tout geste du cabinet » contre la règle de l'éditeur

Le défaut est juste.

- À 348f0bf0, `cabinets.md` l. 31 n'a pas de marque : c'est donc une décision de l'éditeur.
- Elle dit qu'un cabinet qui n'est pas actif ne lie ni ne lit aucun client, « et son propriétaire peut seulement mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes ».
- La l. 50 fermait ces gestes entre l'effet du départ et le passage de la tâche.

Ce que j'ai fait :

| Entrée | Fichier, ligne | Avant | Après |
|---|---|---|---|
| 12 | `cabinets-suite.md` l. 50 | « sa société est en lecture seule pour tout geste du cabinet, ceux que permet un lien fini compris (ci-dessus, « Seulement ses clients liés »), toute lecture chez un client lui est fermée, et toute garde » | « sa société est en lecture seule, même pour les gestes que permet un lien fini (ci-dessus, « Seulement ses clients liés »), et toute garde » |

Ce qui reste fermé et ce qui reste permis :

- Toute lecture et tout geste chez un client restent fermés, parce que le cabinet n'est plus actif. `cabinets.md` l. 35 exige un cabinet actif, et sa définition nomme maintenant le cabinet parti (D8).
- Restent permis la fin de ses liens, le retrait de ses invitations et demandes, et la liste de ses liens (`isolation-cabinets.md` l. 44).
- La paire de concurrence « tâche du départ et retrait d'une invitation ou refus d'une demande par le cabinet » (l. 66) garde son objet.

Hors règles :

- La raison de l'entrée 12 est mise en accord.
- Dans `simplification.md` :
  - le § 2 a une puce sur ce que garde le propriétaire ;
  - au § 6, les puces « Liste des liens actifs du propriétaire » et « Garde « client lié » » ne disent plus « lecture dans le cabinet, pas chez un client », ni que la l. 50 seule ferme la lecture.

**À accepter par le coordinateur.** Cette correction s'écarte de la lettre du point 1 (« tout geste et toute lecture »). Elle était nécessaire : une décision de l'éditeur prime sur une décision de Claude. La lecture chez le client reste fermée, par « n'est plus actif ».

### D3 · « Au même instant » dans « Production comptable du cabinet »

Le défaut est juste. Au départ, le lien finit dans la transaction de la tâche, alors que la lecture seule commence dès la fin du jour d'effet. La simplification exige donc de changer cette entrée.

| Entrée | Fichier, ligne | Avant | Après |
|---|---|---|---|
| 59 | `production-comptable-du-cabinet.md` l. 42 (fin) | « sa société passe au même instant en lecture seule : tant qu'elle l'est » | « sa société est en lecture seule : tant qu'elle l'est » |

La raison de l'entrée 59 a une phrase de plus qui dit pourquoi.

### D4 · Le test du lendemain du jour d'effet

Le défaut est juste. Le lien de paiement, la relance, l'avoir d'acompte, l'imputation et le remboursement noté d'un crédit manquaient, ainsi qu'un message et un dépôt chez le client.

| Entrée | Fichier, ligne | Avant | Après |
|---|---|---|---|
| 12 | `cabinets-suite.md` l. 64 | « et une facture, une lecture du cabinet chez son client, un paiement noté, un avoir et, sur un dossier au lien déjà terminé, une note de la répartition permis au dernier instant » | « et une facture, chaque geste que permet un lien fini, la note de la répartition sur un dossier au lien déjà terminé, et une lecture, un message et un dépôt du cabinet chez son client permis au dernier instant » |

Hors règles : la raison de l'entrée 12, et `simplification.md` § 5, à la ligne V7-2.

### D5 · « Après son effet, la société du cabinet est « Résiliée » »

Le défaut est juste. C'est la tâche qui écrit ce passage (l. 48).

| Entrée | Fichier, ligne | Avant | Après |
|---|---|---|---|
| 12 | `cabinets-suite.md` l. 53 | « Après son effet, la société du cabinet est « Résiliée », en lecture seule comme toute société résiliée ; » | « Après son effet, la société du cabinet est en lecture seule comme toute société résiliée ; » |

### D6 · Le test en navigateur du refus de la réactivation

Le défaut est juste. Le message est un écran nouveau, nommé dans `nouveau-piliqi.md`.

| Entrée | Fichier, ligne | Avant | Après |
|---|---|---|---|
| 12 | `cabinets-suite.md` l. 68 | « de « Quitter PILIQI », et la date d'un départ confirmé » | « de « Quitter PILIQI » et du refus de la réactivation d'un cabinet dont le départ se termine encore, et la date d'un départ confirmé » |

### D7 · « Pour les refuser » et « n'en gardant »

Le défaut est juste pour les deux tournures.

| Entrée | Fichier, ligne | Avant | Après |
|---|---|---|---|
| 22 | `isolation-cabinets.md` l. 81 | « , pour les refuser au cabinet qui n'est plus actif » | retiré |
| 84 | `nouveau-piliqi.md` l. 43 (fin) | « la maquette n'en gardant qu'une page de refus, en exemple » | « la maquette ne gardant qu'une page de refus d'un onglet, en exemple » |

Avec D1, la fin de `isolation-cabinets.md` l. 81 est exactement celle que donne la vérification : « cette date, même après l'effet du départ, à toute naissance d'un lien et à toute garde « cabinet actif » (voir `cabinets-suite.md`, « Départ d'un cabinet ») (départ et client prévenu : décision de Claude, option recommandée ; lectures après l'effet du départ : décision de Claude). »

Les raisons des entrées 22 et 84 ont une phrase de plus.

### D8 · La définition du cabinet actif

Le défaut est juste. Entre l'effet du départ et le passage de la tâche, la définition tenait encore pour actif un cabinet que `cabinets-suite.md` l. 50 dit ne plus l'être.

| Entrée | Fichier, ligne | Avant | Après |
|---|---|---|---|
| 5 | `cabinets.md` l. 35 | « ni suspendu, ni résilié, ni révoqué, ni clos, ni effacé, le seul fait qu'aucun de ses établissements n'est ouvert ne le rendant jamais inactif » | « ni suspendu, ni parti, ni résilié, ni révoqué, ni clos, ni effacé, même sans établissement ouvert » |

**Marque.** Toute la ligne porte déjà « (décision de Claude, option recommandée) », comme le départ lui-même (`cabinets.md` l. 34). Aucune marque ne s'ajoute.

**Taille.** `cabinets.md` passe de 39 989 à 39 944 caractères.

**Raison de l'entrée 5.**
- « Seul le renvoi final change » devient « Au lot 2, seul le renvoi final change ».
- Une phrase dit la correction D8.
- La raison de l'entrée 3 dit encore, pour le tour 2 du lot 2, « `cabinets.md` passe à 39 989 caractères ». C'est le journal de ce tour : je ne l'ai pas touchée, car la simplification ne l'exige pas.

## Remarques R1 à R3

Ce ne sont pas des défauts : je n'ai rien changé.

- **R1.** Les tests de la barre d'onglets selon le rôle sont déjà exigés par le protocole (n° 3 et 8), et le lot qui code les dossiers les écrira.
- **R2.** « quelques minutes » tient parce que la tâche se reprend d'elle-même.
- **R3.** Le contrôle « cabinet actif » et la date de la facture doivent venir du même instant de la transaction. C'est à écrire dans la fiche du geste.

## Un point à signaler (je n'ai rien ajouté)

Depuis D2, le propriétaire d'un cabinet parti peut mettre fin à un lien pendant que la tâche du départ tourne.

- Les deux fins prennent les verrous dans le même ordre (`tables-de-la-base-suite.md`, « Verrous d'un dossier ») : la seconde trouve le lien déjà fini.
- La liste de concurrence de la l. 66 n'a pas de paire « tâche du départ et fin d'un lien par le cabinet ». Elle a seulement « tâche du départ et retrait d'une invitation ou refus d'une demande par le cabinet ».
- Selon le point 6, je n'ai rien ajouté. Si le coordinateur veut ce test, il suffit d'écrire dans cette paire « tâche du départ et fin d'un lien, retrait d'une invitation ou refus d'une demande par le cabinet ».

## Contrôles

- **`outils/appliquer.py`** : 89 entrées, 31 fichiers touchés, **0 erreur**, aucun fichier à 40 000 caractères ou plus.
- **`outils/controle.py proposition.json`** : **AUCUNE ERREUR**.
- **Tailles** (`LC_ALL=C.UTF-8 wc -m`). Elles sont égales à celles qu'annonçait la vérification.

  | Fichier | Taille |
  |---|---|
  | `cabinets-suite.md` | 23 628 |
  | `cabinets.md` | 39 944 |
  | `isolation-cabinets.md` | 34 256 |
  | `production-comptable-du-cabinet.md` | 21 039 |
  | `nouveau-piliqi.md` | 19 169 |

  Les plus gros fichiers sont `tables-de-la-base.md` (39 991, non touché) et `administration-de-l-editeur.md` (39 989, non touché).
- **Anciennes formules.** Ces formules donnent **0** occurrence dans l'état complet (`CLAUDE.md` et `.claude/`) :
  - « pour tout geste du cabinet », « toute lecture chez un client lui est fermée » ;
  - « ne l'a pas passée « Résiliée » », « tant qu'un de ses liens est actif », « avant le passage « Résiliée » » ;
  - « est « Résiliée », en lecture seule », « au même instant en lecture seule » ;
  - « pour les refuser », « la seule existence d'un de ses liens » ;
  - « n'en gardant qu'une page », « ne le rendant jamais inactif ».
- **Comparaison avec l'état complet du tour 7.**
  - Les 7 fichiers déjà attendus diffèrent, plus `cabinets.md` (D8) et `production-comptable-du-cabinet.md` (D3).
  - `CLAUDE.md` et `feuille-de-route.md` sont identiques.
- **Interdits.**
  - Il n'y a ni adresse e-mail ni identifiant de modèle d'IA dans les fichiers du lot 2 bis.
  - `regles-w30` et le dépôt réel n'ont aucune modification (`git status` vide).
