# Textes des règles G1 à G10, Q187, Q191, Q202 et réponses de l'éditeur du 09/12/2026

Préparé le 09/12/2026 pour le coordinateur, qui relit puis écrit lui-même dans `.claude/rules/`. Rien n'a été écrit dans le dépôt, ni dans `.claude/`, ni dans la maquette.

Lire ce fichier :
- Les numéros de ligne sont ceux des fichiers de `/home/user/piliqiediteur/.claude/rules/` le 09/12/2026 à 17 h 20 (UTC ; derniers changements des règles à 17 h 01), avant tout ajout. Le coordinateur applique les blocs d'un fichier du bas vers le haut, ou par la puce citée, pour que les numéros restent justes.
- « Après `fichier:n` » : le bloc s'insère juste après cette ligne. Quand plusieurs blocs suivent la même ligne, ils s'insèrent dans l'ordre de ce fichier.
- « Réécrire `fichier:n` » : la ligne actuelle, citée mot pour mot, est remplacée par le nouveau texte.
- Les textes cités et les tailles sont tirés des fichiers eux-mêmes par `outils/construire.py`, qui a appliqué chaque bloc à une copie (`simulation/`, diff complet dans `simulation/diff.txt`) : chaque citation est exacte et chaque bloc s'applique. Les fichiers de règles changent pendant la journée (`societe-et-etablissements.md` a grandi pendant ce travail) : si l'un d'eux change avant l'écriture, relancer `python3 -I outils/construire.py` (depuis `regles-g/`) redit chaque citation et chaque taille, et s'arrête sur un numéro de ligne devenu faux.
- Marques : G1 à G10 portent « (décision de Claude) », comme `paiements-et-avoirs.md:25` et `tva-exigible-et-regimes.md:23`, comme le demande la consigne. Les décisions de l'éditeur portent « (décision du JJ/MM/AAAA) ». Sous chaque point, « Origine » donne la décision de l'éditeur dont le point vient : le coordinateur peut préférer sa date quand la règle ne change rien au choix de l'éditeur (G2, G3, G8 surtout).
- Sources : « lu le 09/12/2026 » veut dire relu en ligne ou dans le texte publié au Journal officiel pendant ce travail. Le CIBS est lu dans l'annexe de l'ordonnance n° 2026-671 du 27/07/2026 (JO du 28/07/2026), qui donne le livre II du CIBS en vigueur au 01/01/2027 avec sa numérotation finale ; BOI-RES-TVA-000253 du 07/10/2026 (lu le 09/12/2026) confirme que la TVA reste au CGI jusqu'au 31/12/2026 et passe au CIBS le 01/01/2027. Légifrance a refusé toute lecture automatique ce jour (erreur 403) : un article du CGI, du code monétaire et financier ou du code des douanes qui n'a pu être lu qu'à travers le BOFiP le dit ; un texte que rien n'a permis de relire est marqué « à vérifier ».

## Tailles des fichiers de règles après les ajouts (`wc -m`)

| Fichier | Caractères aujourd'hui | Caractères après | Octets aujourd'hui | Octets après | Reste sous 40 000 (octets) |
|---|---:|---:|---:|---:|---:|
| `achats-et-stock.md` | 22 345 | 25 513 | 22 980 | 26 232 | 13 768 |
| `caisse-et-clotures.md` | 15 358 | 16 112 | 15 897 | 16 681 | 23 319 |
| `catalogue.md` | 8 081 | 8 628 | 8 375 | 8 941 | 31 059 |
| `charges-et-tva.md` | 28 899 | 30 725 | 30 077 | 31 982 | 8 018 |
| `documents-de-vente.md` | 22 485 | 24 352 | 23 258 | 25 191 | 14 809 |
| `facture-electronique.md` | 12 662 | 13 669 | 13 084 | 14 121 | 25 879 |
| `paiements-et-avoirs.md` | 9 988 | 12 977 | 10 355 | 13 417 | 26 583 |
| `prix-et-tva.md` | 35 118 | 36 267 | 36 414 | 37 602 | 2 398 |
| `societe-et-etablissements.md` | 29 763 | 29 972 | 30 930 | 31 150 | 8 850 |
| `territoires-et-ventes-hors-de-france.md` | 17 804 | 19 826 | 18 445 | 20 535 | 19 465 |
| `tva-exigible-et-regimes.md` | 15 602 | 15 966 | 16 228 | 16 600 | 23 400 |

`wc -m` compte les octets sur cette machine, dont la langue est POSIX, et les caractères sous une langue UTF-8 : le tableau donne les deux, et la marge se mesure sur les octets, le plus strict. Aucun fichier ne dépasse 40 000 : aucun partage n'est nécessaire. `prix-et-tva.md` est le plus près de la limite ; ses ajouts sont tenus courts et renvoient à `achats-et-stock.md` pour les achats hors de France. S'il fallait un jour le partager, la partie « Achats » formerait un fichier « Prix et TVA des achats », avec ses chemins (`paths`) et sa ligne du tableau de `CLAUDE.md`.

## G1 · Transformer un ticket en facture

Origine : V124 et Q176 (11/10/2026), V211 (01/11/2026), décisions de l'éditeur ; ajustements de droit de Claude (date, client professionnel, crédit, stock).

**1 et 2. Où écrire, et le texte.**

Règle principale, dans « Documents de vente », à la suite de « Transformation d'un devis accepté » :

Après `documents-de-vente.md:111`, la puce « Un devis ne réserve aucun stock : ses lignes et l'avis de son acceptation signalent un sto… » :

```md
  - Transformer un ticket en facture (décision de Claude) :
    - Un ticket entièrement payé, retrouvé par son numéro, se transforme en facture d'un seul geste, où l'on ne saisit que le client, sans rien changer à ses lignes : dans la même transaction signée, PILIQI émet un avoir d'annulation total du ticket, jamais remis au client, puis une facture aux mêmes lignes, prix, taux et totaux, payée en entier par le crédit de cet avoir (« Payée par l'avoir n° … (annulation du ticket n° …) ») ; le ticket reste tel qu'il a été signé.
    - La facture est émise le jour du geste et porte la date du ticket comme date de la livraison ou de la prestation.
    - L'avoir d'annulation et la facture comptent pour la TVA dans la même période, où ils s'annulent : leurs biens à la date du ticket, leur part de services le jour du geste, par la répartition des encaissements ; la transformation ne change la TVA d'aucune période.
    - Le geste est refusé pour un ticket qui reste dû, déjà transformé, repris en tout ou en partie par un avoir, ou qui porte un bordereau de détaxe ; il exige les autorisations de créer un avoir et d'émettre une facture, et porte son jeton.
    - Pour un client professionnel, à qui la société doit une facture, la facture suit le circuit de tout client professionnel (voir « Facture électronique (SUPER PDP) »).
```

La phrase de la date prévue, que la règle précise :

Réécrire `documents-de-vente.md:24`. Texte actuel, mot pour mot :

```text
    - Un devis peut noter une date prévue, qu'il imprime et que la facture tirée du devis reprend. Une facture qui remplace un ticket prendra la date du ticket.
```

Nouveau texte :

```md
    - Un devis peut noter une date prévue, qu'il imprime et que la facture tirée du devis reprend. Une facture née d'un ticket porte la date du ticket (voir « Transformer un ticket en facture »).
```

Le crédit de l'avoir d'annulation, dans « Paiements et avoirs » (l'ordre d'imputation, puis le bon d'avoir) :

Réécrire `paiements-et-avoirs.md:38`. Texte actuel, mot pour mot :

```text
    - Seule exception à cet ordre d'imputation : le crédit d'un avoir de régularisation (procédure exceptionnelle de l'éditeur) s'impute d'abord sur la facture qu'il régularise, puis sur sa facture rectificative ; cette imputation n'est jamais déclarée comme un encaissement.
```

Nouveau texte :

```md
    - Exceptions à cet ordre d'imputation : le crédit d'un avoir de régularisation (procédure exceptionnelle de l'éditeur) s'impute d'abord sur la facture qu'il régularise, puis sur sa facture rectificative, et cette imputation n'est jamais déclarée comme un encaissement ; le crédit de l'avoir d'annulation d'un ticket transformé en facture s'impute en entier sur cette facture, quel que soit son client (voir « Documents de vente »).
```

Après `paiements-et-avoirs.md:41`, la puce « Son crédit ne s'impute jamais sur une autre facture ; plusieurs bons peuvent régler une mê… » :

```md
    - L'avoir d'annulation d'un ticket transformé en facture n'est pas un bon d'avoir : son crédit ne s'impute que sur la facture née de la transformation, et le client comptoir n'en garde jamais de solde (décision de Claude).
```

Le stock, dans « Le grand livre du stock » :

Après `achats-et-stock.md:46`, la puce « Un objet racheté entre au grand livre une seule fois, par son inscription au livre de poli… » :

```md
    - L'avoir d'annulation et la facture d'un ticket transformé en facture ne font aucun mouvement de stock, la marchandise n'étant pas revenue ; la base refuse tout mouvement pour eux (décision de Claude).
```

Le client comptoir, dans « Clients, produits, fournisseurs » :

Réécrire `catalogue.md:35`. Texte actuel, mot pour mot :

```text
    - reste « Client comptoir » sur ses tickets et ses avoirs, et ses avoirs sont des bons d'avoir, jamais un crédit du client ;
```

Nouveau texte :

```md
    - reste « Client comptoir » sur ses tickets et ses avoirs, et ses avoirs sont des bons d'avoir, jamais un crédit du client, sauf l'avoir d'annulation d'un ticket transformé en facture, dont le crédit règle cette seule facture (voir « Documents de vente », « Transformer un ticket en facture ») ;
```

La caisse, dans « Contenu d'une clôture » :

Après `caisse-et-clotures.md:42`, la puce « Ventes et encaissements diffèrent quand un client garde un crédit d'avoir, verse un acompt… » :

```md
    - L'avoir d'annulation et la facture d'un ticket transformé en facture entrent dans la clôture du jour du geste, le ticket restant dans celle de sa journée ; l'imputation de l'avoir sur la facture compte en crédit d'avoir utilisé, jamais en encaissement (décision de Claude).
```

La liste des jetons (`paiements-et-avoirs.md:58`) reçoit « transformation d'un ticket en facture » : son texte complet est dans la partie « Réponses de l'éditeur du 09/12/2026 », qui réécrit la même ligne.

**3. Sources relues.**
- Obligation de facturer un client assujetti ou une personne morale :
  - jusqu'au 31/12/2026, CGI art. 289, I-1-a, lu le 09/12/2026 à travers BOI-TVA-DECLA-30-20-10-10 § 10 (« Donnent obligatoirement lieu à facturation les livraisons de biens et les prestations de services qu'un assujetti réalise au profit d'un autre assujetti ou d'une personne morale non assujettie ») ; le texte de l'article sur Légifrance : à vérifier mot pour mot ;
  - dès le 01/01/2027, CIBS L. 216-30, 1° (le fournisseur assujetti « s'assure de l'émission d'une facture » quand le destinataire est un assujetti ou une personne morale non assujettie), avec les exceptions de L. 216-31 ; L. 216-25 et L. 216-26 (facture, facture rectificative) : lus le 09/12/2026.
- Date de la facture et date de l'opération : CGI, ann. II, art. 242 nonies A, I-6° et I-10° (BOI-TVA-DECLA-30-20-20-10 § 140 et § 160), lus le 08/12/2026 pour le rapport, non relus ce jour ; ces règles de forme restent à l'annexe II du CGI jusqu'à la partie réglementaire du CIBS, comme le dit déjà `documents-de-vente.md:22`.

**4. Règles existantes touchées.**
- `documents-de-vente.md:24` (« Une facture qui remplace un ticket prendra la date du ticket ») : précisée ci-dessus ; la date du ticket est la date de l'opération, jamais celle de la facture, qui serait antidatée. Pas de contradiction.
- Ordre d'imputation, contradiction tranchée par Claude (question de droit et de mécanique : la loi exige la facture, et le crédit de l'avoir ne peut aller qu'à elle), à noter dans cahier/4 (R10) :

  `paiements-et-avoirs.md:36`, mot pour mot :

  ```text
      - Rien n'est jamais remboursé : un retour donne un crédit, imputé automatiquement d'abord sur ce qui reste dû des factures qu'il corrige, puis sur les autres factures impayées du client, de la plus ancienne à la plus récente (pour le client comptoir, seulement sur les tickets qu'il corrige).
  ```

  Elle reste telle quelle ; `:38` (« Seule exception à cet ordre d'imputation »), réécrite ci-dessus, devient la liste de ses deux exceptions.
- Bon d'avoir, même contradiction, même décision :

  `paiements-et-avoirs.md:40`, mot pour mot :

  ```text
      - Un avoir fait au client comptoir sert de bon d'avoir : son numéro permet d'imputer son crédit sur une prochaine vente à la caisse, quel qu'en soit le client, ou sur un ticket du client comptoir resté dû, avec au moins une part payée, qui signe l'imputation et dont la contre-passation la rend au bon (les bons n'y règlent donc jamais seuls tout ce qui reste dû).
  ```

  `paiements-et-avoirs.md:41`, mot pour mot :

  ```text
      - Son crédit ne s'impute jamais sur une autre facture ; plusieurs bons peuvent régler une même vente.
  ```

  Elles restent telles quelles ; la puce ajoutée après `:41` exclut l'avoir d'annulation des bons d'avoir.
- Client comptoir, même contradiction, même décision : `catalogue.md:35` (« ses avoirs sont des bons d'avoir, jamais un crédit du client »), réécrite ci-dessus.
- Grand livre du stock, contradiction de mécanique tranchée par Claude (une seule marchandise, un seul mouvement) :

  `achats-et-stock.md:44`, mot pour mot :

  ```text
    - Le grand livre du stock est en ajout seul et le stock d'un produit en est la somme, tenue par la base : chaque mouvement désigne le document de son établissement qui le justifie (vente émise, avoir émis, facture d'achat ou inventaire d'ouverture validé, avoir fournisseur émis, cession, objet inscrit au livre de police, pièce de correction d'un rachat et, avec la partie 7 de la base de données, contrat de dépôt et restitution d'un invendu), dans la limite de ses lignes, au nom de qui a fait ce document ; la base refuse tout autre mouvement et toute autre écriture du stock.
  ```

  Elle reste telle quelle pour G1 (G6 la réécrit pour une autre raison) ; la sous-puce ajoutée après `:46` en est l'exception.
- `facture-electronique.md:32`, `:34` et `:36` et la répartition des encaissements (`tva-exigible-et-regimes.md`) : aucune retouche. Le même jour, le crédit utilisé minore les parts de services du ticket (`facture-electronique.md:34`) et règle celles de la facture (`:36`) : la TVA exigible et l'e-reporting des paiements s'annulent ce jour-là, et rien ne compte deux fois ; aucune exception comme celle de l'avoir de régularisation n'est donc nécessaire.
- `tva-exigible-et-regimes.md:17` (une livraison de biens au mois de sa date de livraison, « celle du document quand il n'en porte pas d'autre ») : sans la sous-puce de la TVA, la facture compterait ses biens au mois du ticket et l'avoir au mois du geste ; d'un mois à l'autre, la TVA serait payée deux fois un mois et rendue le suivant. La sous-puce les met dans la même période ; décision de Claude, de droit (une seule opération, à la date du ticket), notée dans R10. Pour un client professionnel, la vente passe ainsi des paiements des particuliers au statut « encaissée » de sa facture électronique, à la date du geste ; cette date est une question au professionnel (R10).
- `caisse-et-clotures.md:40` (le crédit d'avoir utilisé, à part des encaissements) : appliqué tel quel.
- `CLAUDE.md` : « Une facture émise ne change plus jamais et se corrige par un avoir ; rien n'est remboursé » est respecté : le ticket reste intact et aucun argent ne bouge.
- Choix de produit à soumettre à l'éditeur : le refus pour un ticket qui porte un bordereau de détaxe est une décision de Claude sans source de l'éditeur (le bordereau désigne le ticket, et l'avoir défairait la détaxe, voir G10). Écrit en attendant la réponse de l'éditeur (`rapport.md`, question 1) ; à changer selon elle.

**5. Rappel de `CLAUDE.md`.** Aucun.

## G2 · Paiement en ligne

Origine : V219 et V220 (02/11/2026), décisions de l'éditeur, complétées par ses réponses du 09/12/2026 (partie « Réponses de l'éditeur du 09/12/2026 »). La phrase du rapport (« le devis qu'il accepte ») est remplacée : depuis le 09/12, le lien ne paie qu'une facture.

**1 et 2. Où écrire, et le texte.** Dans « Paiements et avoirs », après « Qui encaisse » ; les sous-puces de l'éditeur du 09/12/2026 suivent, dans la dernière partie :

Après `paiements-et-avoirs.md:22`, la puce « Un compte autorisé à vendre dans l'établissement, le propriétaire seulement dans un établi… » :

```md
  - Paiement en ligne (étape 11) :
    - PILIQI ne pilote aucun terminal de paiement sur place : la carte bancaire au comptoir reste un mode noté, encaissé par le terminal de l'établissement (décision de Claude).
    - À distance, le client paie une facture émise, par un lien, par carte bancaire (Apple Pay et Google Pay compris), depuis sa banque ou par PayPal, sur le compte de l'établissement chez son prestataire de paiement : l'argent va directement à l'établissement, jamais à l'éditeur ; le lien ne propose que le restant dû et cesse quand la facture est soldée (décision de Claude).
    - La contestation d'un paiement en ligne par la banque du client s'enregistre comme une contre-passation de ce paiement, faite par PILIQI quand le prestataire retire la somme, et la facture redevient due ; un litige gagné par l'établissement s'enregistre comme un nouveau paiement ; rien n'est remboursé : une facture payée en ligne puis corrigée donne un crédit d'avoir (décision de Claude, confirmée le 09/12/2026).
```

**3. Sources relues.**
- Code monétaire et financier, art. L. 314-1 (services de paiement) et L. 521-1 (prestataires) : non relus (Légifrance refuse la lecture automatique), à vérifier. Lus le 09/12/2026 : des documents de l'ACPR (Forum Fintech, 2025) qui disent qu'encaisser des fonds pour le compte d'un tiers est en principe un service de paiement réservé aux prestataires agréés. La règle ne repose pas sur ces textes : elle suit le choix de l'éditeur (« l'argent va directement à l'établissement »), qui est aussi le choix prudent.

**4. Règles existantes touchées.**
- `paiements-et-avoirs.md:16` (la carte bancaire parmi les modes) : la première sous-puce dit que PILIQI ne pilote aucun terminal, sans retirer la carte au comptoir. Le mode « Paiement en ligne » s'ajoute à `:16` dans la dernière partie.
- `paiements-et-avoirs.md:22` (« Qui encaisse ») : contradiction réelle avec l'enregistrement « au nom de l'établissement, sans vendeur » ; tranchée par l'éditeur le 09/12/2026, réécrite dans la dernière partie.
- `paiements-et-avoirs.md:33` (contre-passation) : appliqué à la contestation, sans retouche.
- « le lien cesse quand la facture est soldée » et « le litige gagné » sont des décisions de Claude, de mécanique, sans effet sur le droit.
- Le paiement qui arriverait quand même après que la facture est soldée (paiement au comptoir le même jour, test de concurrence prévu en L82) heurte deux règles et « rien n'est remboursé » ; choix de produit, sans règle écrite d'ici la réponse (`rapport.md`, question 3) :

  `paiements-et-avoirs.md:14`, mot pour mot :

  ```text
  - Paiements et avoirs : le montant d'un paiement est égal au total imputé sur les factures, ou sur le reçu d'un acompte.
  ```

  `paiements-et-avoirs.md:19`, mot pour mot :

  ```text
      - Sur une facture, leur somme ne dépasse jamais le restant dû.
  ```

**5. Rappel de `CLAUDE.md`.** Aucun, sauf si l'éditeur choisit de rendre un trop-perçu : la ligne « rien n'est remboursé » de `CLAUDE.md` prendrait alors son exception.

## G3 · Cartes cadeaux et bons d'achat

Origine : Q185, choix c (12/10/2026), décision de l'éditeur, contre la recommandation.

**1 et 2. Où écrire, et le texte.** Dans « Clients, produits, fournisseurs », après la fiche de service d'un établissement « Chantiers » :

Après `catalogue.md:31`, la puce « Dans un établissement qui a coché « Chantiers », la fiche d'un service porte la case « Tra… » :

```md
  - PILIQI ne vend ni carte cadeau ni bon d'achat, pas même comme un produit ordinaire : aucun produit, aucun mode de paiement ni aucun écran ne sert à en vendre ou à en encaisser, et la maquette, la démonstration et les données d'exemple n'en montrent aucun ; le seul bon est le bon d'avoir d'un retour (voir « Paiements et avoirs, demandes répétées ») (décision de Claude).
```

**3. Sources relues.** CIBS L. 211-103 à L. 211-106 (bon, bon à usage unique taxé à chaque transfert, bon à usages multiples taxé seulement à l'opération sous-jacente), lus le 09/12/2026 : une carte de jeux vendue comme un produit à 20 % serait fausse pour un bon à usages multiples. CGI art. 256 ter (jusqu'au 31/12/2026) : non relu ; BOI-TVA-CHAMP-10-10-40-50, vu seulement dans sa version de 2019 par une recherche : version en vigueur à vérifier. La règle n'en dépend pas : c'est un choix de produit.

**4. Règles existantes touchées.** Aucune ne la contredit. `paiements-et-avoirs.md:16` n'a aucun mode « carte cadeau ». La maquette la contredit (`app-etab.js:25`) : voir `corrections.md`.

**5. Rappel de `CLAUDE.md`.** Aucun.

## G4 · Preuves d'exonération et livraison intracommunautaire

Origine : Q172 (11/10/2026), décision de l'éditeur ; la loi exige davantage que « deux parties différentes » : décision de Claude.

**1 et 2. Où écrire, et le texte.** Dans « Preuves d'export et de livraison » :

Après `territoires-et-ventes-hors-de-france.md:64`, la puce « Les références des preuves d'export et de livraison sont enregistrées sur la facture, et c… » :

```md
    - Chaque preuve porte « Établie par » (qui l'a délivrée), obligatoire (décision de Claude).
    - Une preuve notée par erreur s'annule par une annulation tracée (auteur, instant, motif obligatoire), en ajout seul, par qui a l'autorisation de noter les preuves : rien ne s'efface, et la preuve annulée ne compte plus (décision de Claude).
    - Une livraison intracommunautaire est présumée prouvée par deux éléments non contradictoires, délivrés par deux parties indépendantes l'une de l'autre, de la société et du client : deux documents de transport, ou un document de transport et un autre élément (assurance ou paiement du transport, document officiel, récépissé d'entreposage), avec la déclaration écrite du client quand c'est lui qui transporte ou fait transporter ; PILIQI vérifie que les deux « Établie par » diffèrent entre eux et ne sont ni la société ni le client ; sinon, la preuve reste incomplète et rappelée dans l'« À faire », sans jamais bloquer la vente, la société pouvant prouver la livraison autrement (décision de Claude).
```

**3. Sources relues.**
- BOI-TVA-CHAMP-30-20-10 (version du 01/07/2026), lu le 09/12/2026 : § 40 (« deux présomptions réfragables »), § 50 (preuve par tout moyen), § 90 (« deux éléments de preuve non contradictoires » « délivrés par deux parties différentes qui sont indépendantes l'une de l'autre », « la déclaration écrite de l'acquéreur »), § 150.
- Règlement d'exécution (UE) n° 282/2011, art. 45 bis (parties indépendantes du vendeur et de l'acquéreur) : lu le 08/12/2026 pour le rapport ; EUR-Lex n'a rien rendu ce jour. Le délai de la déclaration écrite de l'acquéreur (le dixième jour du mois qui suit la livraison, de mémoire) : à vérifier, d'où son absence de la règle.
- CIBS L. 213-12, 1° et L. 213-13 (exonération et identification du destinataire), L. 216-8 (pas d'exonération sans état récapitulatif ou quand le destinataire n'a pas d'activité réelle), lus le 09/12/2026. CGI art. 262 ter, I-1° (jusqu'au 31/12/2026) : non relu mot pour mot, à vérifier.

**4. Règles existantes touchées.** `territoires-et-ventes-hors-de-france.md:64` (« celles qui manquent sont rappelées ») : complétée, pas contredite. `:68-69` (l'autorisation de noter les preuves) : sert aussi à les annuler. `societe-et-etablissements.md:19` : les preuves continuent jusqu'au bout, annulations comprises. Aucune contradiction ; décision de droit à noter dans cahier/4 (R11).

**5. Rappel de `CLAUDE.md`.** Aucun.

## G5 · Faux ticket Z

Origine : Q373 (09/11/2026), décision de l'éditeur, déjà écrite à `caisse-et-clotures.md:56`.

**1 et 2. Où écrire, et le texte.** La règle existe ; il manque sa ligne dans la liste fermée des effacements :

Après `caisse-et-clotures.md:90`, la puce « l'identité du vendeur d'une ligne du livre de police (nom, prénoms, domicile, nature, numé… » :

```md
      - un ticket Z qui n'a pas été produit par la clôture de sa journée, retiré par la procédure de l'éditeur (voir « Ticket Z ») ;
```

Pas de marque : la ligne ne décide rien de nouveau, elle range dans la liste une règle déjà écrite, qui n'en porte pas.

**3. Sources relues.** CIBS L. 216-40 (systèmes de caisse, inaltérabilité, dès le 01/01/2027), lu le 09/12/2026 ; c'est bien le successeur de l'art. 286, I-3° bis du CGI (L. 216-48 dans l'ordonnance n° 2025-1247, renuméroté par l'ordonnance n° 2026-671) : la citation de `caisse-et-clotures.md:96` est juste. CGI art. 286, I-3° bis : non relu mot pour mot (Légifrance).

**4. Règles existantes touchées.** `caisse-et-clotures.md:54` (« ne se modifie ni ne se supprime ») et `:56` : aucune contradiction, `:56` étant l'exception déjà décidée. `:81` (« Seules s'effacent ») : la liste devient complète.

**5. Rappel de `CLAUDE.md`.** Aucun.

## G6 · Achats hors de France

Origine : Q186, Q188, Q190 et Q192 (12/10/2026), décisions de l'éditeur ; ajustements de droit de Claude (taux de change, frais d'approche, autoliquidation).

**1 et 2. Où écrire, et le texte.** Dans « Achats et stock », après l'achat à Monaco :

Après `achats-et-stock.md:53`, la puce « Un achat auprès d'un fournisseur établi à Monaco suit la TVA française, sans autoliquidati… » :

```md
  - Achats hors de France (décision de Claude) :
    - Acquisition intracommunautaire : la facture d'un fournisseur établi dans un autre État membre de l'Union, qui livre des biens transportés vers la France et facture la société sous son n° de TVA, se saisit hors taxe, avec la date de la livraison ; PILIQI calcule la TVA française de chaque taux (total HT du taux × taux, arrondi une fois), autoliquidée, due et déductible sur la même déclaration, sans effet sur le coût du stock, exigible à la date de la facture, au plus tard le 15 du mois qui suit la livraison (CGI, art. 269, 2, d, jusqu'au 31/12/2026 ; CIBS, art. L. 214-3, 2°, dès le 01/01/2027).
    - Importation : l'achat porte la TVA et les droits de sa déclaration en douane, recopiés de la déclaration et gardés, jamais recalculés ; la TVA est autoliquidée, due et déductible au mois de la déclaration (CGI, art. 1695, II, jusqu'au 31/12/2026 ; CIBS, art. L. 218-2, dès le 01/01/2027) ; les droits entrent dans le coût du stock. L'achat se valide avant la déclaration, avec un coût provisoire, et entre dans la liste « Dédouanement à compléter » ; la saisie de la déclaration corrige le coût, sauf après un avoir fournisseur sur cet achat.
    - Frais d'approche : les frais de transport et de douane d'un achat de marchandises ne sont pas des frais de la société ; ils entrent dans le coût du stock, répartis entre ses lignes selon leur valeur, par cumul, au centime ; la facture d'un transporteur ou d'un transitaire rattachée à la facture des marchandises est un achat de l'établissement, dont la TVA se déduit comme celle d'un achat et dont le HT va au coût du stock, jamais saisie aussi en charge ; une facture de transport rattachée à aucun achat de marchandises est une charge.
    - Monnaie : une facture en monnaie étrangère se saisit dans sa monnaie, avec un taux de change à huit décimales et sa source, jamais libre : pour une acquisition, jusqu'au 31/12/2026, le dernier taux publié par la Banque centrale européenne au jour où la TVA devient exigible (CGI, art. 266, 1 bis), et dès le 01/01/2027, le taux public que fixe l'arrêté prévu par l'art. L. 213-77 du CIBS, relu avant le lot qui le code ; pour une importation, le taux de la déclaration en douane. Ses montants se convertissent une fois en centimes d'euro à la validation et se gardent ; une monnaie sans taux bloque la validation.
    - En franchise en base, un achat de marchandises à un fournisseur d'un autre État membre de l'Union et une importation sont refusés, avec un message qui dit de les traiter hors de PILIQI ; au remboursement forfaitaire agricole et en activité exonérée de TVA, la TVA de l'acquisition ou de l'importation n'est ni calculée ni déclarée par PILIQI, et une phrase grise dit à la société de la déclarer elle-même, comme pour une charge (voir « Charges et TVA »).
```

La déclaration en douane et la facture de frais entrent dans la liste fermée du grand livre du stock :

Réécrire `achats-et-stock.md:44`. Texte actuel, mot pour mot :

```text
  - Le grand livre du stock est en ajout seul et le stock d'un produit en est la somme, tenue par la base : chaque mouvement désigne le document de son établissement qui le justifie (vente émise, avoir émis, facture d'achat ou inventaire d'ouverture validé, avoir fournisseur émis, cession, objet inscrit au livre de police, pièce de correction d'un rachat et, avec la partie 7 de la base de données, contrat de dépôt et restitution d'un invendu), dans la limite de ses lignes, au nom de qui a fait ce document ; la base refuse tout autre mouvement et toute autre écriture du stock.
```

Nouveau texte :

```md
  - Le grand livre du stock est en ajout seul et le stock d'un produit en est la somme, tenue par la base : chaque mouvement désigne le document de son établissement qui le justifie (vente émise, avoir émis, facture d'achat ou inventaire d'ouverture validé, avoir fournisseur émis, cession, objet inscrit au livre de police, pièce de correction d'un rachat, déclaration en douane d'une importation et facture de frais rattachée à un achat, pour la seule correction du coût de cet achat, et, avec la partie 7 de la base de données, contrat de dépôt et restitution d'un invendu), dans la limite de ses lignes, au nom de qui a fait ce document ; la base refuse tout autre mouvement et toute autre écriture du stock.
```

Dans « TVA exigible et régimes de TVA » (« TVA d'une période ») :

Réécrire `tva-exigible-et-regimes.md:21`. Texte actuel, mot pour mot :

```text
    - chaque achat au mois de la date de sa facture ; chaque charge dans son mois de TVA ; chaque régularisation du prorata sur sa déclaration.
```

Nouveau texte :

```md
    - chaque achat au mois de la date de sa facture, la TVA autoliquidée d'une acquisition intracommunautaire au mois où elle devient exigible et celle d'une importation au mois de sa déclaration en douane (voir « Achats et stock », « Achats hors de France ») ; chaque charge dans son mois de TVA ; chaque régularisation du prorata sur sa déclaration.
```

Réécrire `tva-exigible-et-regimes.md:28`. Texte actuel, mot pour mot :

```text
  - Réelle : TVA collectée des ventes nettes des avoirs (la TVA sur la marge telle qu'enregistrée, ou, en globalisation, celle du relevé de la marge globale de la période), de l'autoliquidation des charges validées et des cadeaux déjà déduits, moins la TVA déductible des achats de marchandises et des charges validées, régularisations du prorata comprises.
```

Nouveau texte :

```md
  - Réelle : TVA collectée des ventes nettes des avoirs (la TVA sur la marge telle qu'enregistrée, ou, en globalisation, celle du relevé de la marge globale de la période), de l'autoliquidation des achats de marchandises validés (acquisitions intracommunautaires, importations) et des charges validées, et des cadeaux déjà déduits, moins la TVA déductible des achats de marchandises et des charges validées, nette de leurs avoirs fournisseur, régularisations du prorata comprises.
```

Dans « Rythme de la CA3 » :

Réécrire `tva-exigible-et-regimes.md:69`. Texte actuel, mot pour mot :

```text
  - Quand les ventes que PILIQI voit franchissent un seuil, l'« À faire » le dit aussitôt au propriétaire et à l'administrateur qui peut modifier les réglages fiscaux, en nommant le mois du dépassement et ce que la déclaration doit reprendre ; le changement de rythme se valide d'un geste, avec effet au mois du dépassement ; sans ce geste, PILIQI ne change rien et ne bloque rien, puisqu'il ne voit ni les acquisitions taxables ni les ventes faites ailleurs.
```

Nouveau texte :

```md
  - Quand les ventes que PILIQI voit franchissent un seuil, l'« À faire » le dit aussitôt au propriétaire et à l'administrateur qui peut modifier les réglages fiscaux, en nommant le mois du dépassement et ce que la déclaration doit reprendre ; le changement de rythme se valide d'un geste, avec effet au mois du dépassement ; sans ce geste, PILIQI ne change rien et ne bloque rien, puisqu'il ne voit ni les acquisitions taxables qui n'entrent pas par ses achats ni les ventes faites ailleurs.
```

La phrase de « Prix et TVA » qui dit que la TVA autoliquidée se calcule ou se recopie est dans la partie Q187, qui réécrit la même ligne (`prix-et-tva.md:163`).

**3. Sources relues.**
- Exigibilité de l'acquisition : CGI art. 269, 2-d, lu le 09/12/2026 à travers BOI-TVA-BASE-20-30 § 20 à § 40 (exigible le 15 du mois qui suit le fait générateur, ou à la facture délivrée avant) ; CIBS L. 214-3, 2° (exigible à l'émission de la facture, au 15 du mois suivant pour ce qui n'est pas facturé avant cette date), L. 211-52 (définition) et L. 211-68 (lieu), lus le 09/12/2026.
- Importation : CGI art. 1695, II (autoliquidation) et art. 292 (base), lus le 08/12/2026 pour le rapport (douane.gouv.fr), non relus ce jour ; CIBS L. 218-2 (seul le particulier redevable passe par le code des douanes, sauf les cas de L. 218-3), L. 215-15 (redevable), L. 213-64, L. 213-67 et L. 213-69 (base : valeur en douane, droits et taxes, frais jusqu'au premier lieu de destination), L. 216-3 (base constatée d'après les éléments de la déclaration), lus le 09/12/2026. L'article du CIBS qui fixe le moment de l'exigibilité à l'importation : à vérifier ; la règle garde le mois de la déclaration en douane, comme le dit le BOFiP pour 2026.
- Taux de change : CGI art. 266, 1 bis (taux de la BCE au jour de l'exigibilité), lu le 08/12/2026 pour le rapport à travers BOI-TVA-DECLA-30-20-20-10 § 390 ; CIBS L. 213-77 (« taux de change public dans des conditions déterminées par arrêté du ministre chargé de l'économie »), lu le 09/12/2026 ; l'arrêté lui-même : introuvable ce jour, à vérifier. Code des douanes de l'Union, art. 53 (taux de la douane) : lu le 08/12/2026 pour le rapport.
- Frais d'approche : BOI-BIC-PDSTK-20-20-10-10 § 30, lu le 09/12/2026 (prix d'achat, droits de douane, transport et frais directement attribuables ; il cite « l'article 321-20 du PCG ») ; plan comptable général, art. 213-31 : non relu, numéro à vérifier.

**4. Règles existantes touchées.**
- `achats-et-stock.md:23` (« les frais de la société … ne touchent jamais le stock ») : pas de contradiction ; les frais d'approche ne sont pas des frais de la société, ce que la règle dit.
- `achats-et-stock.md:44` (liste fermée) : contradiction de mécanique, tranchée par Claude ; réécrite ci-dessus. `cahier/6` cite cette phrase mot pour mot : sa ligne suit (voir `corrections.md`).
- `achats-et-stock.md:53` (Monaco) : inchangée.
- `tva-exigible-et-regimes.md:21`, `:28`, `:69` : complétées ; `:69` disait que PILIQI « ne voit ni les acquisitions taxables », ce qui devient faux pour celles qui entrent par ses achats.
- `charges-et-tva.md:61` (autoliquidation des charges) : inchangée ; même calcul.
- `charges-et-tva.md:62` (franchise, forfait agricole, activité exonérée : TVA autoliquidée ni calculée ni déclarée) : le refus en franchise suit Q186 ; le traitement du forfait agricole et de l'activité exonérée suit `:62` par analogie, décision de Claude sur un choix de produit : écrit en attendant la réponse de l'éditeur (`rapport.md`, question 7) ; à changer selon elle.
- `prix-et-tva.md:163` : voir Q187.
- Un seul taux de change sert à la TVA et au coût du stock : décision de Claude, question au professionnel (R12).
- Décisions de droit à noter dans cahier/4 (R12).

**5. Rappel de `CLAUDE.md`.** Aucun : « Un produit suivi en stock naît seulement de la validation d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police » reste vrai, la déclaration en douane et la facture de frais ne créant aucun produit.

## G7 · Facture électronique par SUPER PDP et e-reporting international

Origine : Q428 et Q432 (12/11/2026), décisions de l'éditeur ; le contenu du sens « in » suit le BOFiP : décision de Claude.

**1 et 2. Où écrire, et le texte.** Dans « Facture électronique (SUPER PDP) », après les clients publics et les professionnels non assujettis :

Après `facture-electronique.md:39`, la puce « Les factures aux clients publics et aux professionnels non assujettis restent hors platefo… » :

```md
  - Émission (décision de Claude) : PILIQI envoie la facture en données (en_invoice) à SUPER PDP, la fait convertir en Factur-X, envoie ce fichier, puis lit le rapport de validation ; il ne signe rien et ne dépose rien au PPF : la facture va à la plateforme du client.
  - E-reporting des opérations internationales entre professionnels (`b2bint_invoices`, décision de Claude) :
    - un client professionnel non établi en France (export, livraison intracommunautaire, prestation à un professionnel établi hors de France) ne reçoit pas de facture électronique : sa facture se remet en PDF, et ses données entrent, facture par facture, dans le sens « out » ;
    - dans le sens « in » entrent seulement une acquisition intracommunautaire et un service acheté à un fournisseur non établi en France dont la TVA est autoliquidée, en facture d'achat ou en charge ; une importation, déclarée en douane, n'y entre jamais ; l'achat auprès d'un fournisseur établi à Monaco garde sa règle (voir « Achats et stock »).
```

**3. Sources relues.**
- BOI-TVA-DECLA-20-30-50-10 (publié le 30/09/2026), lu le 09/12/2026 : § 50 (sens « out » : livraisons exonérées au titre de l'art. 262 I à un autre assujetti, export et intracommunautaire, et services à un assujetti) ; § 60 (sens « in » : acquisitions intracommunautaires et services acquis au titre de l'art. 259, 1° auprès d'un prestataire non établi ; « Les importations, définies à l'article 291 du CGI, sont exclues »).
- CGI art. 290, version du 21/02/2026 : lu par l'éditeur (`notes/decisions/reponses-complements-14-20.md`, point 10), non relu ce jour. CGI art. 289 bis : non relu.
- CIBS L. 216-47, 1°, a (opérations en lien avec un autre État membre, Monaco ou un territoire tiers), L. 216-48 (paiements), L. 216-36 (formats), lus le 09/12/2026 ; le décret qui fixe les catégories d'opérations de L. 216-47 : à vérifier avant L41.
- La conversion en Factur-X et le rapport de validation sont des faits de l'API de SUPER PDP (Q432), que le bac à sable vérifiera.

**4. Règles existantes touchées.**
- `facture-electronique.md:45` et `:56` nomment l'« e-reporting international » sans le décrire : complétés, pas contredits.
- La catégorie de la prestation à un professionnel établi dans un territoire tiers (E selon Q427 du 12/11, O selon `facture-electronique.md:45` du 13/11) est un choix de produit : le bloc ci-dessus n'en dit rien, sans règle écrite d'ici la réponse (`rapport.md`, question 2) ; les corrections qui en dépendent sont dans `corrections.md`, point 8.
- Le rapport proposait « un achat autoliquidé auprès d'un fournisseur non établi » dans le sens « in » ; le § 60 lu ce jour ne vise que les acquisitions intracommunautaires et les services : la règle est restreinte à ce qui est lu. Une livraison de biens autoliquidée d'un fournisseur non établi (biens déjà en France) : à vérifier dans le décret et les spécifications externes.
- `achats-et-stock.md:53` (Monaco) : inchangée.
- Le code existant (`Facture::relevantDeLeInvoicing()`, qui envoie tout professionnel en facture électronique) suivra ce circuit en L39 ; voir `corrections.md`.
- Décision de droit à noter dans cahier/4 (R13).

**5. Rappel de `CLAUDE.md`.** Aucun.

## G8 · Aucune date passée dans un devis

Origine : V77 (05/10/2026), décision de l'éditeur, restreinte : l'échéance se calcule (`documents-de-vente.md:18`) et la date de réception d'un paiement a sa règle du 28/11/2026 (`paiements-et-avoirs.md:20`).

**1 et 2. Où écrire, et le texte.** Dans « Devis, états » :

Après `documents-de-vente.md:86`, la puce « Un devis brouillon dont la validité est déjà dépassée ne s'envoie pas. » :

```md
    - Un devis n'accepte ni une date de validité ni une date prévue de la livraison ou de la prestation antérieure au jour de sa saisie, au calendrier de l'établissement, avec un message clair (décision de Claude).
```

**3. Sources relues.** Aucune : choix de produit (V77).

**4. Règles existantes touchées.** `documents-de-vente.md:86` (un brouillon dont la validité est dépassée ne s'envoie pas) : complétée. `paiements-et-avoirs.md:20` : inchangée. Aucune contradiction.

**5. Rappel de `CLAUDE.md`.** Aucun.

## G9 · Avoir d'un fournisseur sur une charge

Origine : Q203 (12/10/2026), décision de l'éditeur ; la primauté de la note d'avoir, la note « nette de taxe » et le mois sont des décisions de droit de Claude.

**1 et 2. Où écrire, et le texte.** Dans « Circuit d'une charge », après « Corriger » :

Après `charges-et-tva.md:38`, la puce « Validée, elle ne se modifie ni ne s'efface jamais, ni sa pièce (la base le garantit) ; « C… » :

```md
    - Avoir d'un fournisseur sur une charge validée (décision de Claude) : il se dépose et se valide comme une charge, rattaché à elle, sans jamais la modifier ; il garde les montants de sa note d'avoir, qui prime : PILIQI propose pour chaque taux la TVA du HT cumulé des avoirs de la charge, moins ce que ses avoirs précédents ont déjà rendu, avec les tolérances des charges, et une note « nette de taxe » n'a pas de TVA ; sa TVA déductible se réduit dans la même proportion que celle de la charge (nature, prorata) ; il compte en moins au mois de la date de sa note, ou au mois en cours quand celui-ci est déjà déclaré, et ne rend jamais plus que ce qui reste de la charge.
```

La TVA réelle le compte par la réécriture de `tva-exigible-et-regimes.md:28` (G6 : « nette de leurs avoirs fournisseur »).

**3. Sources relues.**
- BOI-TVA-DECLA-30-20-20-20 § 260 (le client réduit sa déduction de la taxe portée sur la note d'avoir) et § 270 (note « nette de taxe ») : lus le 08/12/2026 pour le rapport, non relus ce jour.
- Directive 2006/112/CE, art. 185, 1 (« La régularisation a lieu notamment lorsque des modifications … entre autres en cas d'achats annulés ou en cas de rabais obtenus ») : lu le 09/12/2026 dans la version consolidée d'EUR-Lex du 14/04/2025.
- CIBS L. 224-7, 1° (la minoration du droit à déduction devient exigible, après la régularisation de la taxe supportée, quand l'un des critères de L. 224-2, 2° est rempli), L. 224-2 et L. 224-3 (détention du document) : lus le 09/12/2026. Ils fondent « au mois de la note » ; pour une charge de services, la minoration pourrait attendre le remboursement du fournisseur : question au professionnel (R14).

**4. Règles existantes touchées.**
- `charges-et-tva.md:38` (« Validée, elle ne se modifie ni ne s'efface jamais » ; « Corriger » crée une extourne) : pas de contradiction ; l'avoir est un document nouveau du fournisseur, distinct de « Corriger », qui répare une erreur de saisie.
- `prix-et-tva.md:169` (avoir fournisseur d'un achat, même calcul par cumul) : même logique.
- `cahier/2` (`charges_montants_positifs`, `charges_nature_de_correction_connue`) interdit aujourd'hui un avoir : voir `corrections.md`.
- Décision de droit à noter dans cahier/4 (R14).

**5. Rappel de `CLAUDE.md`.** Aucun.

## G10 · Détaxe, avoir et PABLO

Origine : Q174 (11/10/2026), décision de l'éditeur ; « annuler puis refaire » et l'avoir sans TVA après le visa sont des décisions de droit de Claude.

**1 et 2. Où écrire, et le texte.** Dans « Détaxe », après l'exemple :

Après `territoires-et-ventes-hors-de-france.md:76`, la puce « Exemple : un ticket de 1 200,00 € TTC à 20 % du 10/03 (TVA 200,00 €, HT 1 000,00 €), visa… » :

```md
    - Avoir sur un ticket qui porte un bordereau de détaxe (décision de Claude) : son émission avertit d'annuler ce bordereau dans PABLO, puis d'en émettre un nouveau s'il reste des articles, un bordereau ne se modifiant pas ; le ticket l'indique jusqu'à ce que l'annulation soit notée sur sa fiche (date, auteur, n° du nouveau bordereau s'il y en a un), en ajout seul, par qui note les bordereaux.
    - Un bordereau annulé par l'établissement ne reçoit plus de visa ; un visa manuel de la douane sur le formulaire papier se note même quand PABLO montre le bordereau annulé par la douane.
    - Après le visa noté, l'avoir rend le prix sans TVA et retire sa base de la ligne des exportations.
```

**3. Sources relues.**
- CIBS L. 213-12, 2° et L. 213-15 (biens emportés par un voyageur établi hors de l'Union, visa du bureau de douane de sortie), lus le 09/12/2026. CGI art. 262, I-2° (jusqu'au 31/12/2026) : non relu mot pour mot, à vérifier.
- FAQ PABLO-I de la douane (décembre 2021 : « Vous pouvez annuler un bordereau émis au sein de l'application » ; « Les montants par marchandise ne sont pas modifiables ») : lue le 08/12/2026 pour le rapport ; douane.gouv.fr était en maintenance ce jour. Une « circulaire détaxe du 24 avril 2026 », annoncée sur douane.gouv.fr, n'a pas pu être lue : à vérifier avant le lot du module 7.

**4. Règles existantes touchées.**
- `territoires-et-ventes-hors-de-france.md:74` (régularisation au visa, R2) : un avoir qui rendrait encore la TVA la déduirait deux fois ; la troisième sous-puce l'empêche. Complète R2, sans la contredire.
- `paiements-et-avoirs.md:37` (remboursement au voyageur, opération à part) : inchangé.
- `societe-et-etablissements.md:19` (n° du bordereau et date du visa notés jusqu'au bout) : l'annulation suit la même règle.
- G1 refuse la transformation d'un ticket qui porte un bordereau.
- Décision de droit à noter dans cahier/4 (R15, qui complète R2).

**5. Rappel de `CLAUDE.md`.** Aucun.

## Q187 · Saisir à la main la TVA d'un achat

Origine : Q187 (12/10/2026), décision de l'éditeur. Elle ne contredit pas la règle du 02-03/11/2026 (`prix-et-tva.md:163-169`, T1, V223) : la TVA que la facture écrit se recopie déjà, et Q187 garde la TVA que la facture n'écrit pas, autoliquidée.

**1 et 2. Où écrire, et le texte.** La phrase d'ouverture des achats, réécrite :

Réécrire `prix-et-tva.md:163`. Texte actuel, mot pour mot :

```text
    - Un achat garde les montants qu'écrit la facture du fournisseur, seule TVA déductible : son PU HT s'enregistre avec au plus six décimales et s'affiche tel qu'il est enregistré, comme le coût unitaire d'un inventaire d'ouverture.
```

Nouveau texte :

```md
    - Un achat garde les montants qu'écrit la facture du fournisseur, seule TVA facturée déductible : son PU HT s'enregistre avec au plus six décimales et s'affiche tel qu'il est enregistré, comme le coût unitaire d'un inventaire d'ouverture ; la TVA autoliquidée d'une acquisition intracommunautaire, que la facture n'écrit pas, PILIQI la calcule, et celle d'une importation se recopie de la déclaration en douane (voir « Achats et stock », « Achats hors de France »).
```

Puis, après l'avoir fournisseur :

Après `prix-et-tva.md:169`, la puce « Un avoir fournisseur garde de même les montants de la note d'avoir du fournisseur, qui pri… » :

```md
    - Une TVA autoliquidée que PILIQI ne sait pas calculer se saisit à la main, avec l'autorisation « Achats : saisir la TVA à la main », qu'ont d'office le propriétaire et les responsables de l'établissement, précochée pour personne d'autre et jamais donnée à un compte d'un cabinet ni à l'expert-comptable déclaré, avec un motif obligatoire, inscrite au journal d'audit (décision du 12/10/2026).
```

**3. Sources relues.** CIBS L. 215-4 et L. 215-5 (le destinataire assujetti est redevable de la taxe d'une opération fournie depuis l'étranger), L. 221-2 et L. 221-11 (la taxe déductible est celle qui est exigible sur l'opération d'amont, quel qu'en soit le redevable), lus le 09/12/2026.

**4. Règles existantes touchées.**
- `prix-et-tva.md:163` (« seule TVA déductible ») : la lettre de la phrase excluait la TVA autoliquidée, qui est due et déductible ; réécrite. Question de droit tranchée par la loi (L. 221-11), sans choix de produit.
- `prix-et-tva.md:164-167` (propositions et tolérances) : inchangées ; la TVA écrite par la facture se recopie toujours, et l'autorisation ne vaut que pour la TVA autoliquidée.
- `prix-et-tva.md:165` (achat importé d'une facture électronique) : inchangé.

**5. Rappel de `CLAUDE.md`.** Aucun : le rappel « un achat garde les montants qu'écrit la facture du fournisseur, seule TVA déductible » n'est plus dans `CLAUDE.md` depuis sa réorganisation (il n'est qu'à `prix-et-tva.md:163`), et le rappel voisin (« rien d'enregistré ne se recalcule, hors les exceptions de leur thème ») reste vrai.

## Q191 · TVA d'un autre pays de l'Union portée sur une facture d'achat

Origine : Q191 (12/10/2026), décision de l'éditeur. Pas de contradiction : la TVA étrangère n'est pas une TVA française déductible, et la TVA française de l'acquisition est autoliquidée (G6).

**1 et 2. Où écrire, et le texte.** Dans « Achats », après le bloc de Q187 :

Après `prix-et-tva.md:169`, la puce « Un avoir fournisseur garde de même les montants de la note d'avoir du fournisseur, qui pri… » :

```md
    - Une facture d'un fournisseur d'un autre État membre de l'Union qui porte la TVA de son pays se valide : cette TVA, recopiée de la facture, n'est ni déductible ni dans le coût du stock, et la facture entre dans la liste « TVA étrangère à régulariser », dont elle sort quand la régularisation est notée (facture rectificative reçue, remboursement obtenu, ou autre avec un motif) ; la TVA française de l'acquisition est due et déductible comme pour toute acquisition intracommunautaire (décision du 12/10/2026).
```

**3. Sources relues.**
- CIBS L. 221-2, 1° et L. 221-11 (seule la taxe exigible sur l'opération d'amont se déduit), L. 212-9 (taxe due du seul fait de sa mention sur une facture), lus le 09/12/2026.
- BOI-TVA-DECLA-30-20-20-30 § 370 (pas de déduction d'une TVA facturée à tort) : lu le 08/12/2026 pour le rapport, non relu ce jour.
- CJCE, 15/03/2007, Reemtsma, C-35/05 (la TVA d'un autre État facturée à tort se réclame au fournisseur) : dispositif non relu, à vérifier.

**4. Règles existantes touchées.** `prix-et-tva.md:163` : la TVA étrangère est écrite sur la facture mais n'est pas une TVA française ; la réécriture de Q187 (« seule TVA facturée déductible ») se lit avec cette phrase, qui l'exclut nommément. Une TVA étrangère jamais récupérée (régularisation « autre ») n'entre pas dans le coût du stock, par la décision de l'éditeur ; son traitement comptable est une question au professionnel (R16). Décision de droit à noter dans cahier/4 (R16).

**5. Rappel de `CLAUDE.md`.** Aucun (voir Q187).

## Q202 · Charges d'un établissement fermé ; société suspendue ou résiliée

Origine : Q202 (12/10/2026), décision de l'éditeur ; seconde moitié confirmée par l'éditeur le 09/12/2026 (« Non, tout s'arrête »), qui remplace la décision de Claude D76 du 14/11/2026.

**1 et 2. Où écrire, et le texte.**

Première moitié, dans « Données et droits » :

Après `charges-et-tva.md:14`, la puce « Les charges sont des données de la société (`BelongsToSociete`), de « Toute la société » o… » :

```md
    - Une charge peut désigner un établissement fermé ou cédé pour ce qui se rapporte encore à lui (pièce d'avant sa fermeture ou sa cession, ou dépense qui en découle encore, comme le loyer jusqu'à la fin du bail) : elle se dépose et se valide dans l'espace de la société, jamais dans le panneau de l'établissement, qui reste en lecture seule (décision du 09/12/2026).
```

Seconde moitié, dans « Circuit d'une charge » :

Réécrire `charges-et-tva.md:40`. Texte actuel, mot pour mot :

```text
    - Une société révoquée ou close ne fait plus que les consulter ; une société suspendue ou résiliée les dépose et les fait valider encore.
```

Nouveau texte :

```md
    - Une société suspendue, résiliée, révoquée ou close ne fait plus que consulter ses charges : plus aucune ne se dépose, ne se valide ni ne se corrige, et sa déclaration de TVA s'arrête avec elles (voir « Déclaration de TVA (CA3) ») ; un établissement fermé ou cédé reçoit encore les siennes (voir « Données et droits ») (décision du 09/12/2026).
```

**3. Sources relues.** CIBS L. 221-2 (droit à déduction), lu le 09/12/2026 ; CGI art. 271 (jusqu'au 31/12/2026) : non relu (Légifrance). CJCE, 03/03/2005, Fini H, C-32/03 (une dépense qui découle encore d'une activité arrêtée garde son droit à déduction) : non relu, à vérifier.

**4. Règles existantes touchées.**
- `charges-et-tva.md:40` : contradiction réelle avec Q202 ; cette phrase était une décision de Claude (D76, 14/11/2026), prise sans l'éditeur ; l'éditeur a tranché le 09/12/2026 (choix de produit) : réécrite ci-dessus. La seule borne de droit (une CA3 que PILIQI prépare compte les charges de sa période) est respectée, la CA3 s'arrêtant avec les charges (dernière partie).
- `charges-et-tva.md:14` (charges, données de la société) et `societe-et-etablissements.md:18` (établissement fermé en lecture seule) : accordés par la première moitié ; pas de contradiction.
- `charges-et-tva.md:96` (crédit de départ) et `societe-et-etablissements.md:19` : réécrits dans la dernière partie.
- Établissement suspendu par l'éditeur dans une société qui ne l'est pas : le texte de Q202 refuse ses charges (« jamais dans un magasin suspendu par l'éditeur »), mais PILIQI prépare encore la CA3 de la société, qui doit les compter. Les deux ne tiennent pas ensemble (borne de droit) ; choisir entre accepter ces charges, les ranger en « Toute la société » ou arrêter la CA3 de toute la société est un choix de produit : sans règle écrite d'ici la réponse (`rapport.md`, question 6).

**5. Rappel de `CLAUDE.md`.** Aucun.

## Réponses de l'éditeur du 09/12/2026

Origine : `notes/decisions/reponses-09-12-paiement-en-ligne-et-suspension.md`. Elles tranchent les questions 3.1 et 3.2 du rapport.

### A. Paiement en ligne

**1 et 2. Où écrire, et le texte.**

Sous-puces du « Paiement en ligne » de G2, à la suite de ses trois sous-puces :

Après `paiements-et-avoirs.md:22`, la puce « Un compte autorisé à vendre dans l'établissement, le propriétaire seulement dans un établi… » :

```md
    - PILIQI enregistre seul le paiement en ligne, dès que le prestataire de paiement le confirme, au nom de l'établissement, sans vendeur, en mode « Paiement en ligne » ; la facture est payée aussitôt, et la clôture du jour le compte dans ce mode (décision du 09/12/2026).
    - Un devis ne se paie pas en ligne : le client l'accepte, l'établissement le transforme lui-même en facture, puis le client reçoit le lien qui paie cette facture ; rien ne part sans l'établissement (décision du 09/12/2026).
    - L'établissement paie les frais du prestataire sur son propre compte chez lui ; PILIQI ne prend rien sur les paiements (décision du 09/12/2026). Le paiement s'enregistre pour la somme entière payée par le client ; les frais que retient le prestataire sont une charge de la société, jamais déduits du paiement (décision de Claude).
    - Sa date de réception est le jour, au calendrier de l'établissement, où le prestataire confirme le paiement ; son jeton de demande répétée est l'identifiant de l'événement du prestataire (décision de Claude).
```

Les modes :

Réécrire `paiements-et-avoirs.md:16`. Texte actuel, mot pour mot :

```text
    - Une vente se règle en un ou plusieurs modes (espèces, carte bancaire, chèque, virement, prélèvement, titre-restaurant, chèque-vacances ; le prélèvement n'est pas proposé à la caisse), d'un seul geste, à la caisse comme sur une facture, chaque part étant un paiement.
```

Nouveau texte :

```md
    - Une vente se règle en un ou plusieurs modes (espèces, carte bancaire, chèque, virement, prélèvement, titre-restaurant, chèque-vacances ; le prélèvement n'est pas proposé à la caisse), d'un seul geste, à la caisse comme sur une facture, chaque part étant un paiement. Le mode « Paiement en ligne » ne se saisit jamais : seul PILIQI l'enregistre (voir « Paiement en ligne », décision du 09/12/2026).
```

Qui encaisse :

Réécrire `paiements-et-avoirs.md:22`. Texte actuel, mot pour mot :

```text
    - Un compte autorisé à vendre dans l'établissement, le propriétaire seulement dans un établissement où il a coché « Je vends moi-même ici », ses paiements étant alors à son nom, comme ceux de tout vendeur ; ailleurs, il n'encaisse pas (voir « Comptes et équipe »).
```

Nouveau texte :

```md
    - Un compte autorisé à vendre dans l'établissement, le propriétaire seulement dans un établissement où il a coché « Je vends moi-même ici », ses paiements étant alors à son nom, comme ceux de tout vendeur ; ailleurs, il n'encaisse pas (voir « Comptes et équipe »). Seule exception : un paiement en ligne, et la contre-passation que PILIQI en fait quand le prestataire retire la somme, s'enregistrent au nom de l'établissement, sans vendeur (voir « Paiement en ligne » ; décision du 09/12/2026, et pour la contre-passation décision de Claude).
```

Les demandes répétées (avec l'ajout de G1) :

Réécrire `paiements-et-avoirs.md:58`. Texte actuel, mot pour mot :

```text
- Demandes répétées : chaque émission, vente à la caisse, émission de devis, paiement, contre-passation, avoir, dépôt de garantie reçu, rendu ou gardé (reçu d'indemnité compris), visa d'un bordereau de détaxe, remboursement de la détaxe, envoi, fermeture de caisse, clôture du jour, validation d'achat, prorata prévisionnel et CA3 notée porte un jeton unique, lié au contenu de la demande (celui de la caisse est celui de son panier).
```

Nouveau texte :

```md
- Demandes répétées : chaque émission, vente à la caisse, émission de devis, transformation d'un ticket en facture, paiement, contre-passation, avoir, dépôt de garantie reçu, rendu ou gardé (reçu d'indemnité compris), visa d'un bordereau de détaxe, remboursement de la détaxe, envoi, fermeture de caisse, clôture du jour, validation d'achat, prorata prévisionnel et CA3 notée porte un jeton unique, lié au contenu de la demande (celui de la caisse est celui de son panier ; celui d'un paiement en ligne, l'identifiant de l'événement du prestataire de paiement).
```

Le devis, dans « Réponse du client à un devis envoyé » :

Après `documents-de-vente.md:100`, la puce « La conversion en facture reste un geste de l'établissement. » :

```md
    - Le client ne paie jamais un devis en ligne : une fois le devis accepté, l'établissement le transforme lui-même en facture, puis le client reçoit le lien qui paie cette facture (décision du 09/12/2026 ; voir « Paiements et avoirs, demandes répétées », « Paiement en ligne »).
```

La clôture :

Réécrire `caisse-et-clotures.md:39`. Texte actuel, mot pour mot :

```text
      - les encaissements par mode de paiement, contre-passations déduites, mode « Dépôt de garantie » compris, chaque paiement comptant dans une seule clôture : celle du jour où il est enregistré, ou la suivante s'il l'est après la clôture de ce jour, sa date de réception ne fixant que le mois de sa TVA (voir « Paiements et avoirs, demandes répétées ») ;
```

Nouveau texte :

```md
      - les encaissements par mode de paiement, contre-passations déduites, modes « Dépôt de garantie » et « Paiement en ligne » compris, chaque paiement comptant dans une seule clôture : celle du jour où il est enregistré, ou la suivante s'il l'est après la clôture de ce jour, sa date de réception ne fixant que le mois de sa TVA (voir « Paiements et avoirs, demandes répétées ») ;
```

Les caisses personnelles, dans « Clôture du jour », après le relevé d'une caisse personnelle :

Après `caisse-et-clotures.md:27`, la puce « Il compte de même à part les dépôts de garantie qu'elle a reçus ou rendus dans un établiss… » :

```md
    - Un paiement en ligne et sa contre-passation, enregistrés par PILIQI sans vendeur, n'entrent dans aucune caisse personnelle : seulement dans la clôture du jour de l'établissement, dans le mode « Paiement en ligne » (voir « Paiements et avoirs, demandes répétées », « Paiement en ligne » ; décision de Claude).
```

**3. Sources relues.** Les réponses de l'éditeur. Pour la date de réception d'un paiement par carte, le moment de l'encaissement au sens de la TVA (confirmation du prestataire ou crédit du compte de l'établissement) n'a pas pu être relu au BOFiP ce jour : à vérifier, question au professionnel (R17), comme `paiements-et-avoirs.md:20` le fait déjà pour le chèque.

**4. Règles existantes touchées.**
- `paiements-et-avoirs.md:22` et `comptes-et-equipe.md:105` (chaque vente enregistre le compte qui l'a faite) : `:22` prend l'exception ; `comptes-et-equipe.md:105` parle des ventes, pas des paiements, et reste vrai. La base de L82 (`cahier/5`, « Entrée ») doit accepter un paiement sans auteur pour ce seul mode : voir `corrections.md`.
- `paiements-et-avoirs.md:14` (« le montant d'un paiement est égal au total imputé ») : respecté, le paiement s'enregistrant pour son montant entier, frais non déduits.
- `documents-de-vente.md:100` (« La conversion en facture reste un geste de l'établissement ») : confirmé par l'éditeur.
- `caisse-et-clotures.md:39`, `:51` (encaissements par mode dans les grands totaux) : le nouveau mode y entre ; `:51` n'a pas à changer.
- `comptabilite.md` : aucune retouche ; les frais du prestataire entrent par la page des charges.
- `CLAUDE.md`, « rien n'est remboursé » : inchangé (voir G2 pour le trop-perçu).

**5. Rappel de `CLAUDE.md`.** Aucun : « Chaque émission, vente à la caisse, émission de devis et autre geste de la liste de `paiements-et-avoirs.md` porte un jeton unique » couvre la liste réécrite.

### B. Société suspendue ou résiliée : tout s'arrête

La phrase des charges (`charges-et-tva.md:40`) est dans la partie Q202. Le reste :

**1 et 2. Où écrire, et le texte.**

La déclaration de TVA, dans « Déclaration de TVA (CA3) », après la CA3 notée :

Après `charges-et-tva.md:119`, la puce « La période est alors déclarée, et sa ligne 27 ancre la chaîne du crédit. » :

```md
    - Société suspendue, résiliée, révoquée ou close (décision du 09/12/2026) : dès la suspension ou la résiliation, aucune CA3 de la société ne se prépare plus dans PILIQI, ne s'y accepte, ne s'y télétransmet ni ne s'y note, même pour une période antérieure ; la page TVA, en lecture seule, dit que la société déclare sa TVA elle-même hors de PILIQI ; les clôtures de caisse et l'e-reporting de ses établissements continuent (voir « Société et établissements ») ; si la suspension est levée, PILIQI reprend au mois en cours.
```

Le crédit de départ :

Réécrire `charges-et-tva.md:96`. Texte actuel, mot pour mot :

```text
    - Une société révoquée ou close ne fait plus que les consulter, et rien ne lui demande plus d'en indiquer une.
```

Nouveau texte :

```md
    - Une société suspendue, résiliée, révoquée ou close ne fait plus que les consulter, et rien ne lui demande plus d'en indiquer une (décision du 09/12/2026).
```

Ce qui continue jusqu'au bout :

Réécrire `societe-et-etablissements.md:19`. Texte actuel, mot pour mot :

```text
  - Clôtures, statuts, déclarations et preuves d'exonération (preuves d'export ou de livraison, n° du bordereau de détaxe et date de son visa, notés par qui a l'autorisation de les noter) continuent jusqu'au bout : ces obligations survivent à la suspension, à la fermeture et à la résiliation.
```

Nouveau texte :

```md
  - Clôtures, statuts, e-reporting des établissements et preuves d'exonération (preuves d'export ou de livraison, n° du bordereau de détaxe et date de son visa, notés par qui a l'autorisation de les noter) continuent jusqu'au bout : ces obligations survivent à la suspension, à la fermeture et à la résiliation ; la déclaration de TVA (CA3) et les charges d'une société suspendue ou résiliée s'arrêtent, et elle déclare sa TVA elle-même hors de PILIQI (voir « Charges et TVA », décision du 09/12/2026).
```

Le visa d'un bordereau noté pendant la suspension, dans « Détaxe », après les phrases de G10 :

Après `territoires-et-ventes-hors-de-france.md:76`, la puce « Exemple : un ticket de 1 200,00 € TTC à 20 % du 10/03 (TVA 200,00 €, HT 1 000,00 €), visa… » :

```md
    - Dans une société suspendue ou résiliée, le visa se note encore ; sa régularisation compte dans `TvaDeLaPeriode` au mois où il est noté, et la fiche du ticket et la page TVA disent de la reporter sur la déclaration que la société dépose hors de PILIQI (décision de Claude).
```

**3. Sources relues.** Les réponses de l'éditeur. Pour le visa : CIBS L. 213-12, 2° et L. 213-15, lus le 09/12/2026 (l'exonération reste acquise au visa, quelle que soit la situation de la société dans PILIQI).

**4. Règles existantes touchées.**
- `charges-et-tva.md:40` : voir Q202.
- `charges-et-tva.md:96` : la même règle que `:40`, choix de l'éditeur ; réécrite.
- `charges-et-tva.md:111` à `:119` (circuit de la CA3, CA3 notée) : s'arrêtent pour une telle société ; la nouvelle sous-puce le dit. « Même pour une période antérieure » lit « tout s'arrête » à la lettre : une CA3 commencée et pas encore télétransmise à la suspension ne part plus de PILIQI ; c'est plus que les mots de l'éditeur : écrit en attendant sa réponse (`rapport.md`, question 8) ; à changer selon elle.
- La règle de la CA3 nomme aussi la société révoquée ou close : ses charges ne se déposaient déjà plus (`:40`), et la borne de droit (pas de CA3 sans les charges de sa période) interdit d'en préparer la CA3 ; extension de Claude, sans choix nouveau.
- `societe-et-etablissements.md:19` (« déclarations … continuent jusqu'au bout ») : contradiction réelle avec la réponse de l'éditeur ; les « déclarations » qui survivent sont l'e-reporting et les clôtures des établissements (Q22 parlait d'un magasin) ; réécrite.
- Le visa pendant la suspension, contradiction de droit tranchée par Claude (R18) : pendant la suspension, PILIQI ne prépare plus la déclaration où cette phrase porte la régularisation.

  `territoires-et-ventes-hors-de-france.md:74`, mot pour mot :

  ```text
      - Au visa noté, la vente devient une exportation exonérée (CIBS L. 213-12, 2° et L. 213-15) : une régularisation qui désigne le ticket et le bordereau retire sa base HT et sa TVA de la ligne de leur taux et porte la base à la ligne des exportations hors de l'Union, sur la déclaration de la période où le visa est noté, où `TvaDeLaPeriode` la compte (voir « TVA exigible et régimes de TVA ») ; son effet dans l'e-reporting se relit dans les spécifications externes.
  ```

  Elle reste telle quelle ; la puce ajoutée après `:76` dit où va la régularisation pendant la suspension.
- « Si la suspension est levée, PILIQI reprend au mois en cours » laisse un trou dans la chaîne du crédit (`charges-et-tva.md`, « Report du crédit de TVA » : le crédit reporté est la ligne 27 de la CA3 de la période d'avant, déposée hors de PILIQI et jamais notée). Choix de produit : sans règle écrite d'ici la réponse (`rapport.md`, question 4).
- Les liens de paiement d'une société suspendue ou résiliée, ou d'un établissement fermé : `societe-et-etablissements.md:18` arrête les ventes et les e-mails aux clients, sans parler des paiements. Choix de produit : sans règle écrite d'ici la réponse (`rapport.md`, question 5).

**5. Rappel de `CLAUDE.md`.** Aucun.
