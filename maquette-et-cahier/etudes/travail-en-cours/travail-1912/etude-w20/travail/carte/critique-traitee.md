# Critique des propositions de la carte : ce qui est fait

Chaque défaut de la critique, dans son ordre : ce qui est corrigé, et où. Quand je ne suis pas la correction proposée, la raison et la preuve suivent.

Les numéros de ligne sont ceux des fichiers une fois les propositions appliquées (copie de travail `essai-regles/`).

Les corrections sont faites dans les sources, puis tout est refait : données, calculs, propositions, consignes. Le script `outils/critique/appliquer.py` fait presque tous les remplacements et vérifie que chaque texte est trouvé une seule fois. Quelques retouches ont suivi à la main, après relecture : dans questions.md (Q1, Q11), dans `donnees_autres.py` (la raison de la l. 32 d'administration-de-l-editeur.md) et dans `rediger_consignes.py` (E24.10, la ligne commune des annotations). Les fichiers d'avant la critique sont gardés dans `outils/critique/avant/`.

## Avant tout : la base a changé

La critique dit « 0 erreur » sur les « ancien ». C'était juste sur le commit e1a783f2. Depuis, le lot W28 a fait deux commits (0e2d87f8 et 369ce777), qui changent deux lignes des règles :

- administration-de-l-editeur.md l. 32 : W28 a déjà corrigé « 490 » en « 480 ». L'« ancien » est relu ; la proposition garde 480. Sa raison ne parle plus d'une correction en passant.
- comptabilite.md l. 15 : W28 y a ajouté la tenue de l'exercice d'un cabinet. Seuls les morceaux de la carte sont remplacés ; la partie cabinet reste telle quelle. Elle s'ajoute à « attend W28 ».

Les propositions partent maintenant du commit 369ce777.

## Défauts importants

### 1. Plafond : une fausse ligne d'un centime

**Corrigé.** Ligne « Plafond » (abonnements-formules.md l. 54) : la ligne « Plafond de 79 € HT par mois » n'existe que si, au moins un jour compté, le forfait et les fonctions de ce jour dépassent 79 €. Elle ramène alors la somme des lignes au montant plafonné, en négatif. Sinon, le total est la somme des lignes arrondies, sans ligne du plafond. La raison de la règle dit pourquoi.

Le calcul `travail-propositions/calcul_carte.py` suit la même règle. Les 31 montants d'avant la critique sont tous inchangés, l'exemple 77,50 − 2,50 = 75,00 compris. `verifier.py` le contrôle.

- questions.md, Q6 : la règle est réécrite, avec l'exemple de la critique (15,34 €, sans ligne du plafond).
- consignes-ecrans.md : la règle commune, la facture de PILIQI et la question Q5 disent « seulement quand un jour compté dépasse 79 € ».

`verifier.py` essaie 637 440 mois :

- chaque jeu de fonctions, avec une fonction ajoutée n'importe quel jour ;
- des mois de 28 à 31 jours ;
- une société comptée tout le mois, 26 jours ou 13 jours.

Résultat :

- jamais de ligne du plafond positive ;
- jamais de ligne du plafond sans un jour au-delà de 79 € ;
- avec la ligne du plafond, le total est toujours le montant plafonné ;
- un mois entier ne dépasse jamais 79 €.

L'ancienne règle aurait fait une fausse ligne dans 38 727 de ces cas.

### 2. cabinets.md l. 99 à 102

**Corrigé, mais pas tout à fait comme demandé.** Les quatre lignes sont dans « attend W28 », avec la raison « abonnement du cabinet, page dédiée ».

La critique demandait de ne pas les réécrire. Je réécris quand même les l. 99, 100 et 101, mais seulement pour effacer le nom des formules. Une fois la carte appliquée, ces lignes nommeraient des formules qui n'existent plus, et la vérification demandée (point d) l'interdit.

Le texte mis à la place n'invente rien : « selon son abonnement » renvoie à la page dédiée sans rien en décider. La l. 101 dit déjà « selon son abonnement » pour les notes de frais.

- l. 99 : « aucun choix de formule ou d'option ne montre » devient « aucun choix de son abonnement ne montre ».
- l. 100 : « dans la Complète, paiement en ligne » devient « selon son abonnement, paiement en ligne ».
- l. 101 : « paiement en ligne dans la Complète » devient « paiement en ligne selon son abonnement ».
- l. 102 : gardée telle quelle. Elle ne nomme aucune formule. « Le stock et la fidélité » y dit ce que le choix de l'abonnement d'un cabinet ne lui montre jamais ; cela se tranche avec sa page dédiée (W28).

cabinets.md fait 39 459 caractères, sous la limite de 40 000.

### 3. declaration-de-tva.md l. 52

**Corrigé.** Le texte devient « une société sans cabinet lié qui a « TVA en temps réel », ainsi qu'un cabinet d'expertise comptable pour sa propre TVA, note ».

Seule la société dépend de la fonction. Le cabinet garde la règle d'aujourd'hui, sans fonction. La raison dit que son abonnement attend sa page dédiée (W28). La l. 52, partie cabinet, est dans « attend W28 ».

**Écart avec la correction proposée :** la critique demandait de retirer la partie cabinet. Je la garde, parce que la l. 52 d'aujourd'hui la contient déjà (« un cabinet d'expertise comptable pour sa propre TVA compris »). La retirer effacerait une règle qui existe, et l'abonnement du cabinet n'en dit rien. Ce que la carte ne doit pas faire, c'est lier cette règle à une fonction : c'est corrigé.

### 4. N5.13 « formule légère »

**Corrigé.** La page est ajoutée à CARTE-7, avec la consigne « page retirée : le stock bas est dans le forfait, ce refus n'existe plus ».

La consigne liste aussi les liens à retirer :

- dans la maquette cliquable, `moteur/parties/05/decisions.json` (le lien n° 34 de la page `N5.13-proposer-depuis-le-stock-bas`, qui garde la fenêtre N5.13 ordinaire), `parties/05/sortie/N5.13-proposer-depuis-le-stock-bas.html` et `parties/05/sortie/index.html`, puis relancer l'intégration de la partie 05 ;
- dans la maquette, la vignette de `images-module-05/index.html` et la mention de `images-module-1d/LISEZMOI-ECH-W2.md`.

Rien n'est retiré ici : la maquette et la maquette cliquable sont en lecture seule pour cette étude.

### 5. Montants de facture de PILIQI que le relevé n'avait pas vus

**Corrigé.** Les 4 pages du relevé passent de « sans changement » à « à modifier », dans `releve-ecrans.json` et `releve-ecrans.md`. Les comptes deviennent 119 pages à modifier et 86 sans changement. Les deux pages E26.6, rangées parmi les écartées, portent la même note.

- N24-confirmation (CARTE-4), E24.6 « retard et suspension » et E24.6 « vue de l'administrateur » (CARTE-6) : 270,00 € devient 282,00 €, le reste dû de Mobile Express, comme pour les pages N24.9. Ce montant est juste : la facture d'octobre 000010 compte CRS deux fois, et l'avoir 000011 retire ces 24,00 € TTC ; il reste donc un mois normal.
- E26.6, les deux pages (CARTE-4) : 235,20 € devient 282,00 €, la facture de septembre 000009 de Mobile Express à la carte. Le montant vient de `calculs.json`.
- E24.10, Troc Multimédia (CARTE-6) : 50,40 € TTC devient 56,40 € TTC, soit 47,00 € HT. L'annotation se réécrit sans « la Complète », et ses renvois (abonnements-formules.md l. 49, l. 53) se refont.

**Pour E24.10, je ne garde pas 42,00 €.** La critique proposait de garder 42,00 € HT : (79 + 5) × 15/30, avec 1 compte en plus. Mais les données fixes ont une règle pour les sociétés qui avaient la Complète : à la carte, elles gardent leurs comptes. Maison Ferrand et Mobile Express la suivent déjà.

Troc Multimédia avait 4 comptes en plus du propriétaire. La Complète en comprenait 3 ; elle en payait 1. Le forfait en comprend 1 : elle en paie donc 3 à la carte. Le calcul, du 01 au 15/11, 15 jours sur 30 :

- forfait et fonctions : 79 × 15/30 = 39,50 € ;
- 3 comptes : 15 × 15/30 = 7,50 € ;
- total : 47,00 € HT, TVA 9,40 €, 56,40 € TTC.

Garder 42,00 € donnerait à Troc moins de comptes que ceux qu'elle a. Le cas est dans `calcul_carte.py` et dans la ligne Troc Multimédia des données fixes.

Les deux E24.6 et E24.10 vont dans CARTE-6 (« États de la société, résiliation et passage au régime réel »), et non dans CARTE-4 comme le proposait la critique. Ce sont des pages du retard, de la suspension et du départ : elles se dessinent avec les autres pages de ces états. CARTE-4, avec 24 pages, n'avait plus de place. Les lots restent entre 10 et 25 pages : CARTE-4 en a 24, CARTE-6 20, CARTE-7 22.

**Balayage de toute la maquette.** Le défaut vient d'un relevé qui a manqué des montants. J'ai donc cherché, dans toutes les pages, un numéro de facture de PILIQI : 94 pages en ont un. Celles que les consignes ne citent pas, et qui montrent un montant à côté du numéro, sont 21 pages :

- 11 copies « avant » (`depart-*`), qui ne se changent jamais ;
- 10 anciennes versions, que le relevé garde telles quelles (`autres_versions` de `releve-ecrans.json`).

La version courante de chacune de ces 10 pages est déjà dans les consignes, ou ne montre aucun montant (E24.11 et les deux E25.1, dans `images-module-1d`). Aucune autre page n'est donc à ajouter.

## Défauts mineurs

### 6. Annotations et index qui citent une formule

**Corrigé.** consignes-ecrans.md a une ligne commune : les annotations et les index de partie qui citent une formule se réécrivent avec la fonction, sans toucher à l'image. Une section, « Annotations et index à réécrire », liste 17 pages, chacune avec son texte. Les 12 pages des écrans :

- les deux E6.11 ;
- N11.14 et N11.15 ;
- les deux E5.9 ;
- les trois E5.4 ;
- N7.15 et E7.9 ;
- N24.11.

Et les 5 index : 05, 11, 13, 24 et 25.

L'index 08 n'y est pas : il parle de la formule à prix unique de l'hébergement, qui n'est pas un abonnement. Dans l'index 05, « les trois formules d'arrondi » (F5.6) parle du calcul d'un prix et reste.

Pour N7.15 et E7.9, le guichet unique est dans le forfait, et la page « TVA » vient avec « TVA en temps réel » : l'annotation le dit ainsi.

### 7. Ligne 670 du plan et QW27-6

**Corrigé.** Dans le relevé des règles (`releve-regles.md` et `.json`), donc dans le tableau du cahier, « fenêtre avant un ajout inutile » devient « qui ne se cochent pas ». C'est la ligne 670 de `5-plan-de-construction.md`.

questions.md, Q11 : la consigne de l'éditeur (bloquer ce qui ne sert pas, pour que la société ne le choisisse pas) tranche QW27-6. On bloque, sans fenêtre qui prévient. Elle est notée dans `decision-editeur.md` l. 10.

### 8. questions.md, Q1 : ligne 24

**Corrigé : « l. 19 ». La raison de la critique est fausse.** La page v8 (`etude-w/formules-editeur/carte-v8-texte.txt`) ne contient pas le mot « Stockage », et sa ligne 19 dit « Votre prix ».

La bonne raison : le prix de « Stockage » est écrit dans abonnements-formules.md l. 19, avec les prix de toutes les fonctions. Q1 renvoie maintenant à « l. 19 (le prix) et fin (« Stockage ») ».

### 9. Le message d'une fonction non prise et les questions QR

**Corrigé, mais ailleurs que dans le fichier cité.**

La critique cite `releve-plan-et-tables.md`. Ce fichier dit déjà le bon texte, l. 251, Q-08 : « [Fonction] n'est pas dans votre abonnement. ». Le mauvais texte était dans le relevé des règles : `releve-regles.md` et `.json`, qui donnent les lignes 663 et 2869 du plan.

Les remplacements, partout :

- « Cette fonction n'est pas dans votre forfait. » devient « [Fonction] n'est pas dans votre abonnement. » ;
- « Ajouter « [fonction] » » et « Ajouter « X » » deviennent « Ajouter cette fonction » ;
- « Hors de votre forfait » devient « Hors de votre abonnement ».

Chaque question QR1 à QR12 dit maintenant où elle est tranchée. Les renvois sont dans `releve-regles.md` et dans le tableau du cahier de `propositions-regles.md` :

| Question du relevé | Où elle est tranchée |
|---|---|
| QR1 | l'éditeur : les acomptes ne comptent pas |
| QR2 | l'éditeur : 1 compte en plus du propriétaire |
| QR3 | questions.md, Q6 |
| QR4 | questions.md, Q12 |
| QR5 | questions.md, Q13 |
| QR6 | questions.md, Q18 (nouvelle : le texte du refus) |
| QR7 | questions.md, Q8 |
| QR8 | questions.md, Q16 |
| QR9 | questions.md, Q9 |
| QR10 | questions.md, Q10 |
| QR11 | le vocabulaire de la règle |
| QR12 | l'éditeur : la caisse est dans le forfait |

### 10. Ce que tient `tarifs_abonnement`, et le forfait propre

**Corrigé.** La ligne « Fonctions prises » (abonnements-formules.md l. 55) liste ce que tient `tarifs_abonnement`, table du site écrite par l'éditeur, chaque valeur datée :

- le prix du forfait et ce qu'il comprend : 1 établissement, 1 compte en plus du propriétaire, 20 factures par mois, la place comprise ;
- le plafond de 79 € ;
- la remise de 15 % à l'année ;
- le prix d'un établissement, d'un compte et d'une facture en plus ;
- le prix d'une facture au-delà.

`tarifs_fonctions` est aussi une table du site. La nouvelle ligne de tables-de-la-base.md (l. 226) dit « tables du site », au lieu de « tables de l'éditeur ».

**Le forfait propre : une table de la société, pas une table de l'éditeur.** La critique proposait une table de l'éditeur avec `societe_id`. Le forfait propre vit plutôt dans `tarifs_propres`, une table de la société (`BelongsToSociete`). Elle a sa sécurité au niveau des lignes. Seul le geste à deux de l'éditeur l'écrit, et elle se lit par un filtre explicite et testé (voir « Administration de l'éditeur »).

Les preuves :

- `releve-plan-et-tables.md` T-07 met cette table au niveau Société, et E-14 : une table du site n'a pas de société.
- La règle d'aujourd'hui (administration-de-l-editeur.md l. 32) dit que cette donnée « porte l'identifiant de cette société » et se lit dans l'espace de sa société. Une table du niveau Éditeur ne s'ouvre que dans l'espace de l'éditeur.
- CLAUDE.md, protocole, point 2 : toute donnée propre à une société utilise `BelongsToSociete`.

### 11. La place utilisée, dite de trois façons

**Corrigé.** Une seule phrase, la même dans les trois lignes :

- abonnements-formules.md l. 55 ;
- emails-audit-fichiers.md l. 124 ;
- tables-de-la-base.md l. 226.

La phrase : « une ligne par société dans `place_documents` (`BelongsToSociete`), mise à jour dans la transaction de chaque dépôt compté et de chaque effacement qui retire un fichier compté ».

Le nom `place_documents` vient de l'étude du stockage, qui l'emploie déjà, et non de `place_societe`. Il faut un seul nom pour les deux études.

La ligne de tables-de-la-base.md ne va plus sous « Modèles ». Elle a sa section, « ## Tables de l'abonnement » (l. 225), à la fin du fichier. Elle ne peut pas aller ailleurs : une proposition ne fait qu'ajouter une ligne à la fin, jamais au milieu, et le fichier n'a pas de section de fiches. Les fiches s'écrivent dans le fichier de chaque partie (ligne 14).

### 12. Espaces en trop

**Corrigé** dans abonnements.md l. 20, l. 45 et l. 91. `verifier.py` cherche les espaces en trop dans tous les textes nouveaux : il n'en trouve aucun.

### 13. « Un cabinet n'a jamais « Votre comptable » »

**Corrigé.** La ligne abonnements-formules.md l. 27 est marquée « (décision de l'éditeur) ».

La preuve : `W27/consigne-editeur-formules-inutiles.md` l. 24 recommande « la carte v8, … et le cabinet précisé (jamais de caisse ni de « Votre comptable ») ». L'éditeur l'a accepté (« oui »).

### 14. « TVA en temps réel » qui ne sert pas

**Corrigé.** La ligne « Ce qui ne sert pas » (abonnements-formules.md l. 57) ajoute deux cas où « TVA en temps réel » se grise :

- le remboursement forfaitaire agricole ;
- l'activité exonérée de TVA sans autre régime enregistré.

Le message : « Votre régime ne vous fait déclarer aucune TVA. ». La raison cite tva-exigible-et-regimes.md l. 64. Q11 donne les quatre cas, toujours en option recommandée.

### 15. Lignes périmées

**Corrigé, sauf le nouveau nom demandé pour la famille « Stock ».**

- decision-editeur.md l. 6, l. 43 et l. 47 : chacune porte « remplacée par la l. 55 (caisse dans le forfait) ».
- releve-ecrans.md, famille « Caisse au comptoir » (titre et paragraphe) : marquée « remplacée par decision-editeur.md l. 55 ».
- releve-ecrans.md, ses lignes 17 et 19, qui parlaient de la caisse en option : marquées de même.
- releve-ecrans.json : les noms de famille sont mis à jour.

**La famille « Stock » ne devient pas « Stockage ».** Ses 316 pages montrent le stock des produits : commandes, stock bas, inventaire, casse, remise de fidélité. Ce n'est pas « Stockage », qui est la place des documents déposés. `decision-editeur.md` l. 25 à 33 remet le stock des produits dans le forfait.

La famille s'appelle donc « Stock des produits (dans le forfait ; remplace « Stock et fidélité ») ». Son paragraphe le dit, renvoie « Stockage » à Q1 et Q15, et note la seule page qui se retire : N5.13 « formule légère ».

### 16. « Que la loi fait garder »

**Corrigé.** La ligne « Place des fichiers déposés » (emails-audit-fichiers.md l. 124) et questions.md Q3 nomment chaque fichier qui ne compte pas, un à un, sans cette raison :

- les pièces du livre de police ;
- les pièces de la vérification de la société ;
- les pièces d'un chantier ;
- l'attestation d'assurance.

1 Go se compte maintenant 1 073 741 824 octets, comme le recommande l'étude du stockage (sa Q5). C'est aussi la mesure des 10 Mo par fichier, que PILIQI contrôle déjà.

### 17. Raison de comptabilite.md l. 17

**Corrigé.** La raison devient : « demande « Comptabilité » (ligne 15), et donc « Charges », ajoutée d'elle-même, et « Votre comptable » ».

### 18. Les meilleurs produits

**Corrigé.** « Chiffres clés » (abonnements-formules.md l. 24) ajoute aussi « les meilleurs produits », comme la page v8 (`carte-v8-texte.txt` l. 126 : « Votre marge brute et vos meilleurs produits, par établissement ou pour tous »). La table de correspondance de propositions-regles.md suit.

## Étude du stockage

L'étude du stockage s'applique après la carte. Elle prend pour « ancien » des lignes que la carte écrit. La critique a changé quatre de ces lignes :

- abonnements-formules.md l. 24 et l. 55 ;
- emails-audit-fichiers.md l. 124 ;
- tables-de-la-base.md l. 225, qui devient la l. 226 après le nouveau titre.

Ses objets pour ces lignes se refont avant de l'appliquer. `verification.txt` les liste ; propositions-regles.md le dit dans « À rapprocher ». Le nom de table (`place_documents`) et la taille du Go sont déjà les mêmes dans les deux études.

## Vérification

`outils/verifier.py` (lancé avec `python3 -I`) ne lit que le JSON des propositions et le dépôt. Il applique les propositions dans `essai-regles/` et écrit `verification.txt`.

Résultat : **0 erreur.**

- (a) 130 « ancien » sur 130 exacts.
- (b) 58 fichiers gardent leur nombre de lignes, plus 8 lignes « fin ».
- (c) Tous les fichiers sont sous 40 000 caractères ; le plus grand est cabinets.md, à 39 459.
- (d) Aucun des quatre noms de formule ne reste. Chaque « formule » restante a un sens permis, nommé dans le script : le nom du fichier `abonnements-formules.md`, « PILIQI n'a pas de formule », un tableur, l'hébergement, l'arrondi d'un prix, un calcul de TVA.
- Aucun nouveau renvoi « Titre », « Ancre » cassé.
- Aucune date de décision dans les textes nouveaux.
- Plafond : 637 440 cas, aucun écart.
- Les 31 montants d'avant la critique sont inchangés.
