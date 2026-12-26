# Recalage de la vague B sur les règles a38cd995

Le plan de la vague B suivait les règles 348f0bf0. Il suit maintenant les règles a38cd995 (W30 lots 1, 1 bis et 2 bis) :

- la commission est de 0,22 € TTC, retenue par Stripe sur chaque paiement réussi par un lien, la même somme dans tous les territoires ;
- rien n'est jamais rendu ;
- la facture du mois tire son HT et sa TVA de ce que Stripe a retenu (« Retenu par Stripe », déjà payée) ;
- un remboursement que l'éditeur fait lui-même chez Stripe va dans « À traiter », et deux opérateurs en font l'avoir.

Les factures en plus restent à 0,20 € HT chacune. Aucun prix n'a été inventé : tous viennent des règles.

Avant tout changement, chaque fichier a été copié dans `travail/ecrans-vagues/copies-avant-recalage/`. Les scripts qui ont fait les changements sont dans `travail/ecrans-vagues/recalage-outils/` (r1 à r9).

## Ce qui a changé, fichier par fichier

### Outils (`travail/ecrans-vagues/vague-b-outils/`)

**`calcul_vague_b.py`**
- Le prix passe à 0,22 € TTC, le même partout.
- Pour chaque taux, le HT est le plus haut montant B tel que B + arrondi(B × taux) ne dépasse pas la retenue ; la TVA est le reste.
- Chaque ligne a son prix unitaire HT : 0,183333 € à 20 %, 0,202765 € à 8,5 %, 0,220000 € sans TVA.
- Le montant HT d'une ligne vient de la différence de deux cumuls.
- Le cas ME-COM-HAUSSE et le trop retenu sont retirés.
- Deux cas sont ajoutés :
  - ME-COM-COMPL (0,18 + 0,04 = 0,22 €) ;
  - ME-AVOIR-COM (−0,18 − 0,04 = −0,22 €).
- Nouveaux montants des commissions :

| Cas | HT | TVA | TTC, égal à la retenue |
|---|---|---|---|
| ME-COM-NOV | 10,83 € | 1,71 € | 12,54 € |
| MF-COM-NOV | 4,58 € | 0,92 € | 5,50 € |
| COM-NOV-TOUTES (82 paiements) | 15,41 € | 2,63 € | 18,04 € |

- Commission de chaque versement, nombre de paiements × 0,22 € :

| Versement | Commission | Frais de Stripe |
|---|---|---|
| VERS-7Q2F-1202 | 1,32 € | 27,28 € |
| VERS-9K4D-1130 | 0,44 € | 14,96 € |
| VERS-4K9D-1206 | 0,66 € | 22,87 € |
| VERS-7Q2F-1125 | 0,88 € | 18,42 € |
| VERS-7Q2F-1118 | 0,44 € | 11,36 € |

**`specs_vague_b.py`**
- La bulle, la case et les pages « Paiement en ligne » (avec et sans TVA) reprennent mot pour mot les textes de `commission-paiement-en-ligne.md` l. 28.
- La bulle dit : « Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. »
- La ligne des statistiques dit : « Commissions de novembre 2027, toutes les sociétés : 82 paiements, 18,04 € retenus par Stripe ».
- Les citations de la commission pointent maintenant vers l. 24, l. 29 et l. 30.
- La phrase d'Atelier Morel suit la résiliation : le lien prend fin, et une déclaration continue en lecture seule.

**`ecrans_vague_b.py`** : trois écrans sont retirés, deux sont ajoutés, cinq sont réécrits.
- Écrans retirés :
  - W30-TROP-RETENU (WBa) ;
  - W30-PDF-HAUSSE-TAUX (WBc) ;
  - W30-NOTE-A-DEUX (WBh).
- Écrans ajoutés :
  - W30-PDF-AVOIR-COMMISSION (WBc) ;
  - W30-AVOIR-A-DEUX (WBh).
- Écrans réécrits :
  - W30-PDF-COMMISSIONS : « Retenu par Stripe : 12,54 € », 10,83 €, 1,71 €, 0,183333 €, mention de TVA non applicable ;
  - W30-PDF-COMPLEMENTAIRE : « Retenu par Stripe : 0,22 € » ;
  - W30-COMMISSIONS-TOTAUX : nombre et somme retenue, lus dans `commissions_mois` ;
  - W30-COMMISSIONS-LISTE : colonnes de l. 32, sans prix HT ni somme rendue ;
  - W30-A-TRAITER : entrée du remboursement de PS-7Q2F-0A27, sans `fr_`, avec des sommes de 0,22 €.
- M6 garde sa raison de ne pas se dessiner, mise à jour. M19 n'est plus parmi les écrans non dessinés : la facture vue par l'éditeur et l'avoir d'une commission remboursée se dessinent.

**Autres outils**
- `generer_vague_b.py`, `citations_mortes.py`, `residus_vague_b.py`, `carte_vague_b.py`, `consignes_vague_b.py` et `bilan_vague_b.py` passent au commit a38cd995. Ceux qui portaient la bulle ou le texte de la commission les reprennent aussi.
- `ecarts_vague_b.py` : le paragraphe « lot 1 bis, pas encore dans les règles » est remplacé par le recalage fait.
- `specs_vague_b.py` donne aussi leurs consignes aux deux pages de départ des écrans de l'avoir, pour que le dessinateur les dessine :
  - WBc-C8 (N24.2, factures avec avoir et reste dû) reçoit la ligne « Avoir d'une commission remboursée » du 03/12/2027, −0,22 €, « Déjà remboursé par Stripe », qui ouvre son PDF ;
  - WBh-C1 (N25.16, avoir de PILIQI) reçoit le choix « Avoir d'une commission remboursée », qui ouvre le geste à deux opérateurs.

### Fichiers produits par les outils

- `lots/WB*.json`, `WB-liens.json`, `vague-b-table.tsv`, `vague-b-ecarts.md`, `consignes-vague-b.md` et `vague-b.md` sont régénérés par les outils. Aucun n'a été corrigé à la main.
- Nombre d'écrans nouveaux par lot :

| Lot | Avant | Après |
|---|---|---|
| WBa | 5 | 4 |
| WBc | 3 | 3 |
| WBh | 5 | 5 |

### Porte (`verif/porte-vague-b.py`)

- Elle suit le commit a38cd995.
- Elle exige une bulle à 0,22 € TTC.
- Elle refuse les anciens textes de la commission, dans les consignes (section B) et sur les pages dessinées (section C) :
  - « 0,20 € HT pour PILIQI » ;
  - « 0,24 € retenus » ;
  - « (0,20 € HT et TVA) » ;
  - « plus la TVA du territoire » ;
  - trop retenu, somme rendue, remise d'une hausse du taux.
- Les gabarits de l. 28 sont mis à jour.
- Elle a son propre recalcul de l. 24, qui vérifie pour chaque taux le HT, la TVA, la retenue et les montants HT des lignes.
- ME-COM-COMPL et ME-AVOIR-COM sont recalculés.
- Elle refuse un cas de commission qu'elle ne recalcule pas, et tout champ de remise ou de trop retenu.

### Fichiers corrigés à la main

**`ecrans-nouveaux.tsv`**
- C01 a la bulle de la règle.
- M2 passe à 0,22 € TTC.
- M6 ne se dessine toujours pas : la commission est gardée quand le paiement est remboursé ou contesté. Seul l'avoir d'une commission que l'éditeur rembourse chez Stripe se dessine.
- M16 suit les colonnes de l. 32, sans état « rendue ».
- M18 renvoie à W30-A-TRAITER, qui montre le remboursement.
- M19 renvoie à W30-PDF-COMMISSIONS, avec un avoir seulement pour un remboursement fait par l'éditeur.
- Deux lignes sont ajoutées : W30-PDF-AVOIR-COMMISSION et W30-AVOIR-A-DEUX.
- Les lignes de la vague C ne changent pas.

**`questions.md`**
- Q37, Q38, Q39, Q56, Q64 et Q69 sont refaites sur 0,22 € TTC.
- Q43 est mise à jour : M19 se dessine. Q55 est mise à jour : 12,54 € et 5,50 €.
- Q68 devient « sans objet ».
- Q73 est ajoutée (voir plus bas).

**`essai-porte-b/essai.py`**
- Les cas de la commission sont repris sur les nouveaux textes et montants.
- Le cas de la remise est remplacé par « b-trop-retenu ».
- Trois cas sont ajoutés : « b-ancienne-bulle », « a-recalcul-com-nov » et « a-recalcul-avoir ».

## Défauts de `verification-vague-b-2.md`

- **Défaut bloquant 1** (refus faute de place dans le panneau, C23) : déjà fermé par `reponses-vague-b-2.md`. Les lots régénérés le gardent : C23 a sa liste de ce qui doit manquer (« Il reste », « utilisés sur », …).
- **Défaut bloquant 2** (statistiques de l'éditeur) : déjà fermé. WBh-C5 montre la place de toutes les sociétés et, aux nouveaux montants, la ligne des commissions : « 82 paiements, 18,04 € retenus par Stripe ».
- **Défaut bloquant 3** (remise d'une hausse du taux) : fermé en retirant. La règle l. 24 interdit toute remise ; l'écran W30-PDF-HAUSSE-TAUX, le cas ME-COM-HAUSSE et leurs contrôles dans la porte sont retirés.
- **Défaut non bloquant 10** (lot 1 bis) : c'est ce recalage.

## Porte

Commande lancée :

```
flock verif/porte.lock python3 -I verif/porte-vague-b.py
```

La sortie est dans `travail/ecrans-vagues/o-porte-vague-b.txt`.

Avant le dessin, deux sections contrôlent les consignes, et elles passent :

- **A. Montants : 0 problème.** Chaque montant des consignes vient d'un cas, et chaque cas est recalculé depuis les règles.
- **B. Consignes justes avant le dessin : 0 problème.**

Les sections C, D et E sont à 0 parce que rien n'est encore dessiné. Il reste à faire :

- 247 pages et écrans à dessiner ;
- F : 1 page à retirer ;
- G : 34 liens à relier.

Le code de sortie 1 est normal avant le dessin.

Pour vérifier la porte, j'ai faussé des copies des lots et des calculs, jamais les fichiers eux-mêmes. Elle a trouvé chaque faute :

- ancienne bulle à 0,20 € HT ;
- texte « 0,24 € retenus » ;
- « Trop retenu à rendre » à montrer ;
- remise d'une hausse du taux dans une consigne ;
- 1,44 € sur un versement ;
- HT de ME-COM-NOV à 11,40 €.

L'essai complet de la porte (`essai-porte-b/essai.py`, cas repris sur les règles a38cd995) a été relancé sur les lots finaux : 68 cas sur 68 donnent ce qu'ils doivent, 0 échec (`essai-porte-b/o-essai.txt`). Le cas juste ne sort aucune ligne, et les copies telles quelles des lots et des calculs non plus. Les nouveaux cas « b-trop-retenu », « b-ancienne-bulle », « a-recalcul-com-nov » et « a-recalcul-avoir » sont trouvés. `vague-b.md` est refait par `bilan_vague_b.py` avec ce résultat.

## Questions

**Q73. Données fixes du remboursement d'une commission, de son avoir et de la facture complémentaire.** (décision de Claude, option recommandée)

- a) (recommandée) Les données sont :
  - le 02/12/2027, l'éditeur rembourse chez Stripe la commission du paiement PS-7Q2F-0A27 de Montreuil, 0,22 € ;
  - le 03/12/2027, deux opérateurs font l'avoir : −0,18 € HT, −0,04 € de TVA, −0,22 € TTC, « Déjà remboursé par Stripe » ;
  - ces dates tombent après la facture du 01/12/2027 et avant le jour montré par la page « À traiter » (04/12/2027) ; la référence PS-7Q2F-0A27 ne sert à aucune autre page des modules 1d, 23, 24 et 25 ;
  - la facture complémentaire de novembre porte une seule commission de Montreuil : 0,18 € + 0,04 € = 0,22 €, « Retenu par Stripe : 0,22 € ».
- b) Prendre un autre paiement ou d'autres dates.

Rien d'autre n'est à trancher : les montants viennent des règles.
