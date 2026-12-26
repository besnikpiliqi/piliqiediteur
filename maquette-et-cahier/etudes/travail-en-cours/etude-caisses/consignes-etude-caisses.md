# Étude des caisses : le plan à part de QM96

Décision de l'éditeur du 14/12/2026 (`/home/user/piliqiediteur/.claude/rules/nouveau-piliqi.md`, lignes « zéro erreur ») : la maquette se corrige jusqu'à zéro erreur avant le code, données d'exemple comprises, avec un contrôle automatique par sorte d'erreur et une relecture à la main.

Après les plans U et V, deux contrôles restent au-dessus de zéro, tous deux sur les caisses de SAS Mobile Express :
- `compteurs` : 16 erreurs ;
- `totaux` : 28 erreurs.

La question QM96 (option a, décision de Claude, appliquée) les renvoie à un plan à part. Il fixe par script les chiffres des caisses de SAS Mobile Express depuis le 20/03/2027, avec une ligne des données fixes, ajoute les lignes qui manquent et recompte. Ton étude prépare ce plan.

## Ce que tu fais et ne fais pas

Tu fais une étude, sans dessiner aucune page. Tu écris seulement dans `/tmp/claude-0/s/776445562285/scratchpad/etude-caisses/`.

Tu ne modifies rien :
- ni page HTML, ni image de la maquette ;
- ni `m01.js`, ni `donnees-fixes-des-images.md` : tu proposes des lignes, voir plus bas ;
- ni rien sous `/home/user/piliqiediteur/` ;
- ni les fichiers de `controles/`, `etude-u/`, `etude-v/`.

Si un contrôle doit changer, tu écris ta copie dans `etude-caisses/controles/`, et elle se lance seule.

Tu ne fais aucun commit et ne lances aucun agent. Tu ne vas sur aucun site web. Tu n'écris aucune capture d'écran : le disque est presque plein. Lance Python avec `python3 -I`.

## État de la maquette

- EC = `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/`, dans le dépôt `/tmp/claude-0/s/776445562285/scratchpad/maquette`. Lis l'arbre de travail.
- La passe C du plan V (`etude-v/passe-c/`) va changer les couleurs de nombreuses pages, dont des pages de caisse. Elle ne change aucun texte. Ton plan vise le texte et les chiffres ; le dessin de ton plan viendra après elle.
- Ne comptent pas :
  - les fichiers `depart-*` ;
  - `essai-factures-recues/` ;
  - `EC/site-public/`.

## Lire d'abord

**La décision et ce qu'elle reprend :**
- `etude-u/questions.txt`, QM96 (l. 40 à 57) ;
- `etude-t/questions.txt`, QM88 et QM91 ;
- `etude-t/restes-apres-t.md`.

**Les données fixes :** `EC/donnees-fixes-des-images.md`, 194 lignes, en entier. Surtout :
- les l. 98, 109 à 112, 127, 131, 144, 149, 150 et 171 ;
- toute ligne qui donne un chiffre de caisse, de vente, de clôture, de paiement, d'avoir ou de facture de SAS Mobile Express.

**Les façons de corriger une page :**
- `etude-u/consignes-dessin-u.md` et les consignes qu'il fait lire ;
- `etude-v/consignes-dessin-v.md`.

Ce qu'elles disent :
- les originaux de la maquette unique ne changent pas : leur correction va sur une page à part de `images-module-1d/` ;
- les pages de Claude se corrigent à leur place ;
- les écrans de l'espace du cabinet se modernisent à leur place ;
- les copies se recopient ;
- les galeries et les pages retirées s'ajoutent.

Ton plan donne à chaque page sa façon, comme les plans U et V.

**Les contrôles :**
- `controles/LISEZMOI.md`, avec son journal J1 à J31 ;
- `controles/c-compteurs.py`, `controles/c-totaux.py`, `commun.py` et `exceptions.json` ;
- les résultats de la dernière porte : `controles/resultats/porte-V6/compteurs.json` (16 erreurs) et `totaux.json` (28 erreurs).

Les autres contrôles (`dates`, `dates-calculees`, `documents`, `bande-ecran`, `cellule-etat`, `filtre-couleur`, `par-page`, `stripe`, `contraste`…) sont à zéro et doivent y rester.

**Les règles :** lis en entier, avant de citer, les fichiers de `/home/user/piliqiediteur/.claude/rules/` suivants :
- `caisse-et-clotures.md` ;
- `ecrans.md` ;
- `developpement.md`, pour le nombre de lignes par page ;
- `documents-de-vente.md` ;
- `paiements-et-avoirs.md` ;
- `prix-et-tva.md` ;
- `tva-exigible-et-regimes.md` ;
- `facture-electronique.md`, pour l'e-reporting ;
- `charges-et-tva.md` ;
- `comptabilite.md`, pour les grands livres ;
- `integrations-et-paiement-en-ligne.md`, pour le paiement en ligne de F23.1 ;
- `tableau-de-bord.md`.

Une citation donne le fichier et la ligne, que tu as relue.

## Ce que ton plan contient

### 1. L'inventaire

Relève, sur toute la maquette, chaque chiffre des caisses de SAS Mobile Express : tuiles, compteurs, pieds, totaux, numéros et grands totaux des Z, tickets, relevés, clôtures, factures FAC-…, avoirs AV-…, paiements, e-reporting, fiche de l'exercice, fin anticipée.

Pour chacun, donne :
- la page ;
- l'établissement ;
- la date ou la période ;
- la valeur ;
- la ligne des données fixes qui le fixe déjà, s'il y en a une.

Dis ensuite ceux qui se contredisent. Sortie : `o-inventaire.txt` et `inventaire.json`.

### 2. Les chiffres, par un script

Écris `etude-caisses/scripts/generer_caisses.py`, déterministe (aucun hasard sans graine fixe). Il produit `donnees-caisses.json` : pour chaque établissement de SAS Mobile Express qui a une caisse, chaque jour depuis le 20/03/2027 (ou sa première vente, l. 112) jusqu'au dernier jour que la maquette montre, il donne :
- les tickets et les factures, avec leurs numéros ;
- les ventes par taux de TVA et par mode de paiement, paiement en ligne compris ;
- les avoirs, dont ceux aux professionnels (AV-MTR-2027-000037 compris) ;
- le Z, avec son numéro, son contenu et ses grands totaux réel et absolu ;
- les relevés et les clôtures, automatiques ou non ;
- l'e-reporting.

Les chiffres doivent donner exactement chaque valeur que les données fixes fixent déjà. Exemples :
- N6.5 : 398 245,60 € réel, 401 120,40 € absolu et 1 437,40 € d'avoirs à la fin de novembre 2027 ;
- les Z de E26.5 ;
- Z-MTR-2027-000254 et Z-MTR-2027-000258 (l. 150) ;
- les numéros de tickets de la l. 144.

Ils doivent aussi donner, quand c'est possible, les chiffres que les pages montrent : « 872 » ventes, « 864 » paiements, « 258 » et « 54 » clôtures, « Clôtures automatiques 11 », « 17 ventes » et 1 640,00 €, 2 834,77 € et 177,06 € de F23.1.

Quand une valeur montrée ne peut pas tenir avec les autres :
- dis laquelle change et pourquoi ;
- si aucune règle ne tranche, ouvre une question.

Le script vérifie lui-même chaque égalité et sort `o-verifications.txt`. Les montants se calculent en centimes entiers.

Ajoute les restes que la l. 171 range dans ce plan, hors des caisses :
- les six charges de novembre 2027 qui manquent à la liste, dont la somme fait les totaux du mois de la l. 149 ;
- les lignes des grands livres N11.4 (et ses variantes) et C11.1.

### 3. Les pages

Pour chaque page touchée, trouvée par une recherche sur toute la maquette et pas seulement parmi les 44 erreurs, donne :
- sa façon ;
- chaque changement, sous la forme « texte d'avant » → « texte d'après », avec les valeurs de `donnees-caisses.json` et les règles citées.

Une liste plus courte que son compteur se règle selon la règle du nombre de lignes par page :
- elle montre toutes ses lignes ;
- ou bien la page d'une liste paginée, avec sa barre et un « Affichage de … sur … » juste.

Une tuile qui compte toute la période au-dessus d'une liste filtrée se règle de la même façon :
- la tuile suit ce que la liste montre ;
- ou bien l'écran dit le filtre, et le contrôle `totaux` le lit ;
- dis lequel, avec la règle.

Chaque « texte d'avant » doit être présent tel quel sur la page aujourd'hui, et chaque « texte d'après » assez précis pour être cherché. La porte des lots les compare : vois `etude-v/verif/porte-lot-v.py`, qui lit les paires du plan.

### 4. Les contrôles

Lance `c-compteurs.py` et `c-totaux.py` sur toute la maquette. Ton plan corrige toutes leurs erreurs, sauf une exception justifiée.

Si une sorte d'erreur que tu trouves n'est attrapée par aucun contrôle (un grand total qui ne suit pas la somme des Z, un Z dont le contenu ne fait pas son total, un ticket hors de sa suite), écris le contrôle dans `etude-caisses/controles/` et donne ses nombres.

### 5. Les lots

Tu prépares des lots « K1 », « K2 »… :
- 35 pages au plus chacun ;
- une page n'est que dans un lot ;
- une page et ses copies sont dans le même lot ;
- donne leur ordre.

### 6. Les questions

Un point qu'une règle ne tranche pas devient une question numérotée à partir de QM115 (la passe C prend les numéros à partir de QM106), avec trois options au plus.

L'option a est ta recommandation. Le plan l'applique tout de suite, avec la mention « décision de Claude, option recommandée ».

Une question de droit (TVA, caisse, comptabilité) se tranche par la règle écrite ; si la règle se tait, dis-le.

### 7. Les données fixes

Écris la ligne des chiffres des caisses et les autres données nouvelles en lignes proposées dans `etude-caisses/donnees-fixes-proposees.md`, sans numéro (« K1 », « K2 »…). Claude les numérotera.

Une ligne existante ne se réécrit pas : une ligne nouvelle la précise.

## Fichiers à rendre dans `etude-caisses/`

- `plan.md` : la synthèse (le nombre de pages et de changements, les contrôles avant et après), puis le détail par lot et les questions ;
- `plan.json` : même forme que `etude-v/plan.json` (`lots` → pages avec `page`, `compte`, `facon`, `facon_texte`, `points`, `ids`, `changements` [`texte`, `regles`, `erreurs`], `lot` ; `erreurs_sans_issue` s'il en reste) ;
- `questions.txt` ;
- `donnees-fixes-proposees.md` ;
- `scripts/generer_caisses.py` et `donnees-caisses.json` ;
- `inventaire.json` et les sorties `o-*.txt`.

Rends un compte rendu court en français. Il donne :
- les nombres ;
- les lots ;
- les questions et leur option a ;
- ce que tu n'as pas pu trancher.
