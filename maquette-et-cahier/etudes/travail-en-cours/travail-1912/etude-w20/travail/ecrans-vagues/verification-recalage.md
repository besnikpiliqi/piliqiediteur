# Vérification du recalage de la vague B sur les règles a38cd995

J'ai relu une fois, de façon indépendante, le plan recalé : `recalage-a38cd995.md`, les lots `lots/WB*.json`, `consignes-vague-b.md`, `ecrans-nouveaux.tsv` et `verif/porte-vague-b.py`. Je les ai comparés aux règles de `regles-w30-fusion` (commit a38cd995). Je n'ai rien changé dans ces fichiers.

**Verdict : un défaut bloquant (ok = false).**

## Ce qui est juste

- **Montants de la commission.** Je les ai recalculés à la main avec la règle de `commission-paiement-en-ligne.md` l. 24 (le plus haut HT B tel que B + arrondi(B × taux) ne dépasse pas la somme retenue) :

| Cas | Calcul | HT | TVA | TTC |
|---|---|---|---|---|
| ME-COM-NOV | 42 × 0,22 = 9,24 € à 20 % | 7,70 € | 1,54 € | 9,24 € |
| ME-COM-NOV | 10 × 0,22 = 2,20 € à 8,5 % | 2,03 € | 0,17 € | 2,20 € |
| ME-COM-NOV | 5 × 0,22 = 1,10 € sans TVA | 1,10 € | 0 € | 1,10 € |
| ME-COM-NOV, total | | 10,83 € | 1,71 € | 12,54 € |
| MF-COM-NOV | 25 × 0,22 à 20 % | 4,58 € | 0,92 € | 5,50 € |
| COM-NOV-TOUTES | 82 paiements | 15,41 € | 2,63 € | 18,04 € |
| ME-COM-COMPL | 1 paiement à 20 % | 0,18 € | 0,04 € | 0,22 € |
| ME-AVOIR-COM | tiré du cumul (l. 30) | −0,18 € | −0,04 € | −0,22 € |

  - Prix unitaires HT : 0,183333 €, 0,202765 € et 0,220000 €.
  - Montants HT des lignes : 0,18 € ou 0,19 € à 20 %, 0,20 € ou 0,21 € à 8,5 %.
  - Commissions des cinq versements : 1,32 €, 0,44 €, 0,66 €, 0,88 € et 0,44 €.
  - Frais de Stripe des versements : 27,28 €, 14,96 €, 22,87 €, 18,42 € et 11,36 €.
- **Textes de la commission.** Ils reprennent mot pour mot `commission-paiement-en-ligne.md` l. 28 :
  - la bulle « i » ;
  - la case de la connexion ;
  - la page « Paiement en ligne », avec TVA, sans TVA et à 0 € ;
  - la bulle à 0 € de Logistique Rivage.
- **Où la commission se montre.** Dans un établissement, elle ne se montre que sur « Paiement en ligne », au propriétaire et au responsable (WBf, 38 pages et 3 écrans).
- **Anciens textes.** Il ne reste aucun « trop retenu », « 0,24 € », « 0,20 € HT pour PILIQI », « plus la TVA du territoire » ni « remise d'une hausse du taux ». Ces textes ne figurent que dans la liste de ce que la porte refuse (`consignes-vague-b.md` l. 139). Les « 0,20 € HT » de WBb sont le prix des factures en plus (`abonnements-formules.md` l. 33).
- **Écrans retirés.** Aucun lot, aucune consigne et aucune ligne de la porte ne renvoie plus aux trois écrans ni au cas retirés : W30-TROP-RETENU, W30-NOTE-A-DEUX, W30-PDF-HAUSSE-TAUX et ME-COM-HAUSSE.
- **Pages en double.** Aucune page n'est dans deux lots : les chemins des dix lots n'ont aucun doublon.
- **Cabinet et expert-comptable déclaré.** Aucun écran de la vague B n'est vu par un cabinet ni par un expert-comptable déclaré. Les pages qui nomment un cabinet sont vues :
  - par la société, Boulangerie des Quais ou Mobile Express ;
  - ou par le public (SP13).

  La page de l'invitation (C14) et C16 restent en vague C.
- **Avoir et « À traiter ».** Les données de Q73 suivent `commission-paiement-en-ligne.md` l. 30 et `administration-de-l-editeur.md` l. 30, l. 31 et l. 91 :
  - l'entrée du remboursement montre la société, la référence PILIQI, la date et le montant, jamais le `fr_` ;
  - l'avoir est fait par deux opérateurs, après la facture du 01/12/2027 ;
  - « Déjà remboursé par Stripe ».

  La référence PS-7Q2F-0A27 ne sert à aucune page des modules 1d, 23, 24 et 25.
- **Renvois aux règles.** J'en ai contrôlé quinze, dont `commission-paiement-en-ligne.md` l. 23, 24, 28, 29, 30 et 32, `abonnements.md` l. 37 et l. 50, `abonnements-formules.md` l. 19, 26, 27 et 54, et `cabinets.md` l. 52. Chacun dit bien ce que le lot lui fait dire.

## Défaut bloquant

### B1. Page résiliée d'Atelier Morel : la phrase des dépôts du comptable reste exigée alors que le lien a pris fin

- **Fichiers.**
  - `lots/WBa.json`, entrée WBa-C18 (`images-module-24/N24.1-abonnement-resiliee.html`, propriétaire de SAS Atelier Morel) ;
  - `travail/ecrans-vagues/vague-b-outils/specs_vague_b.py` l. 215 à 229 ;
  - `travail/ecrans-vagues/questions.md`, Q54.
- **Ce que dit le plan.** Le `doit_apparaitre` de WBa-C18 exige « Les documents que votre comptable dépose chez vous comptent dans cette place ; ses dépôts ne sont jamais refusés. »
  - Q54 dit qu'Atelier Morel a un **cabinet lié** et que « le lien de son cabinet continue en lecture » après la résiliation.
  - La raison écrite dans le lot (« résiliée, le lien a pris fin le jour où la résiliation a pris effet, une déclaration continuant en lecture ») ne justifie pas la phrase : Atelier Morel n'a pas de déclaration, mais un cabinet lié.
- **Ce que disent les règles a38cd995.**
  - `abonnements-formules.md` l. 29 : « la résiliation, le jour où elle prend effet, met fin au lien, la déclaration continuant en lecture ».
  - `cabinets-suite.md`, « Causes de la fin d'un lien » (l. 35) : la résiliation de la société cliente met fin au lien le jour de son effet.
  - `place-des-documents.md` l. 22 : la phrase ne se montre que « quand la société a un cabinet lié ou un expert-comptable déclaré ».

  Sur la page résiliée, Atelier Morel n'a donc plus de cabinet lié, et la phrase ne doit pas y être. La porte (section C) exigerait pourtant un texte contraire aux règles.
- **Correction.**
  1. Dans `specs_vague_b.py`, séparer `N24.1-abonnement-resiliee` des deux pages suspendues (motif de la l. 215).
  2. Pour la page résiliée : ôter `PLACE_COMPTABLE` de `doit_apparaitre` et le mettre dans ce qui doit manquer (`doit_disparaitre`). Raison à écrire : « le lien a pris fin le jour où la résiliation a pris effet (abonnements-formules.md l. 29 ; cabinets-suite.md, « Causes de la fin d'un lien ») ».
  3. Garder la phrase sur les deux pages suspendues, WBa-C19 et WBa-C20 : elles sont justes, car le lien dure dans une société suspendue.
  4. Refaire Q54 : la phrase reste sur les pages suspendues et ne va pas sur la page résiliée.
  5. Régénérer les lots, puis relancer la porte et `essai-porte-b/essai.py`.

## Défauts non bloquants (au plus dix)

1. **Numéros des nouvelles pièces non fixés.** Ni les lots ni `questions.md` ne donnent le numéro :
   - de la facture des commissions de novembre de Mobile Express et de celle de Maison Ferrand ;
   - de la facture complémentaire ;
   - de l'avoir de la commission remboursée.

   Ces numéros se montrent sur sept écrans de deux lots : WBc-C8, W30-PDF-COMMISSIONS, W30-PDF-COMPLEMENTAIRE et W30-PDF-AVOIR-COMMISSION (WBc) ; WBh-C4, W30-COMMISSIONS-LISTE et W30-AVOIR-A-DEUX (WBh). Deux dessinateurs en inventeraient deux suites différentes.

   À fixer dans Q73, à la suite de la série de chaque société. La dernière pièce de Mobile Express est K7Q2XD9M4PTH8WRC-000012.
2. **Date de la facture complémentaire non fixée.** La commission trouvée après la facture du mois est de novembre, et `commissions_mois` la compte dès sa naissance (l. 29). Les chiffres suivants ne sont justes que si la complémentaire est trouvée après le jour de ces pages :
   - totaux de W30-COMMISSIONS-TOTAUX (57 paiements, 12,54 €) ;
   - statistiques de WBh-C5 (82 paiements, 18,04 €) ;
   - listes de WBc-C8 et de WBh-C4, qui ne portent pas la complémentaire.

   De plus, aucune ligne de liste n'ouvre W30-PDF-COMPLEMENTAIRE (son départ est un autre PDF). À fixer dans Q73 : sa date, et la liste qui la montre.
3. **`ecrans-nouveaux.tsv` ne suit pas `vague-b-ecarts.md` (Q43).**
   - C19, M2, M4, M7 et M20 y sont encore « à dessiner », alors que les écarts disent qu'ils ne se dessinent pas.
   - M17 n'y précise pas que l'export ne se dessine pas.
   - M1, C01, C06 et C13 ne nomment pas la page du lot qui les porte.
   - Le texte de M7 (« refus de Stripe de prélever ») et la colonne `ecran` de M16 (« état … rendue ») sont ceux de l'ancien relevé : ils contredisent les règles (`commission-paiement-en-ligne.md` l. 22 : « jamais un prélèvement » ; l. 24 : rien n'est rendu).

   Aucun lot ne les porte, donc rien de faux ne se dessine. La colonne `dessin` est à aligner sur les écarts.
4. **W30-A-TRAITER : l'entrée « écart du rapprochement » n'a aucune donnée.** `administration-de-l-editeur.md` l. 91 demande pour elle : la société, la référence PILIQI, le `fee_`, la date du paiement et les deux sommes retenues (par PILIQI et par Stripe). Sans données fixes, le dessinateur inventerait des sommes. Deux choix : donner ses données dans Q69 ou Q73, ou l'ôter de l'état « rempli ».
5. **W30-A-TRAITER : chaque société est nommée par sa dénomination.** Le lot écrit « SAS Mobile Express (SIREN 005 569 900) ». Or `administration-de-l-editeur.md` l. 91 dit « chaque société par uuid et SIREN ». Ce défaut était déjà là avant le recalage, pour les « Commissions possibles », et le recalage le reprend pour l'entrée du remboursement. À vérifier : passer à uuid et SIREN, sans la dénomination.
6. **WBh-C8 (fiche de l'abonnement sans forfait propre).** Son premier `ce_qui_change` est recopié de WBh-C7 : « la fiche le nomme, avec les fonctions qu'il garde, … une ligne « Commission » ». Il ne convient pas à une société qui n'a pas de forfait propre. Son `doit_apparaitre` ne l'exige pas, donc la page reste dessinable. Il vaut mieux écrire « Forfait propre : aucun », sans ligne « Commission ».
7. **Prix fictif de 84 € HT pour le plafond.** Il sert au cas ME-PRIX-FICTIF, aux pages WBd-C1, C2, C5 et C16, et à N24.1-abonnement-prix-annonce. Ce prix n'est pas dans les règles et aucune question de `questions.md` ne le nomme. Il était déjà dans la maquette, avec l'étiquette « Prix fictif » (N24.8), et il n'a pas été créé par le recalage. Selon la consigne des prix, il faut soit le noter comme question, soit écrire [prix].
8. **Index du module 13 (WBb-C1).** Module 13 est celui de l'invitation du cabinet, et sa page C14 est en vague C. Si la vague C retouche cet index, il sera redessiné deux fois, contre la règle des vagues. À vérifier dans le plan de la vague C, ou bien laisser l'index à la vague C.

## Fichiers relus

- `travail/ecrans-vagues/recalage-a38cd995.md`
- `lots/WBa.json` à `lots/WBj.json`, `lots/WB-liens.json`
- `consignes-vague-b.md`, `travail/ecrans-vagues/ecrans-nouveaux.tsv`, `travail/ecrans-vagues/vague-b-ecarts.md`
- `travail/ecrans-vagues/questions.md` (Q54, Q73)
- `travail/ecrans-vagues/vague-b-outils/calcul_vague_b.py`
- `travail/ecrans-vagues/o-porte-vague-b.txt`
- Règles a38cd995 : `commission-paiement-en-ligne.md`, `abonnements-formules.md`, `abonnements.md`, `administration-de-l-editeur.md`, `place-des-documents.md`, `cabinets-suite.md` et `integrations-et-paiement-en-ligne.md`
