---
paths:
  - "app/Domain/Achats/**"
  - "tests/Feature/Achats/**"
  - "**/*{Achat,AvoirFournisseur,Escompte}*"
  - "**/*{Achat,AvoirFournisseur,Escompte}*/**"
---
# Prix et TVA des achats

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. La façon de travailler et les sommes enregistrées sont celles de « Prix et TVA des ventes » ; le stock, le coût d'entrée, le coût moyen et le circuit de l'avoir fournisseur sont dans « Achats et stock ».

## Décisions de l'éditeur

- Achats
  - Un achat garde les montants qu'écrit la facture du fournisseur, seule TVA facturée déductible : son PU HT s'enregistre avec au plus six décimales et s'affiche tel qu'il est enregistré, comme le coût unitaire d'un inventaire d'ouverture ; la TVA autoliquidée d'une acquisition intracommunautaire, que la facture n'écrit pas, PILIQI la calcule, et celle d'une importation se recopie de la déclaration en douane (voir « Achats et stock », « Achats hors de France »).
  - PILIQI propose le HT de chaque ligne (quantité × PU HT, remise déduite, arrondi une fois) et la TVA de chaque taux (total HT du taux × taux, arrondi une fois) ; la personne les remplace par ceux de la facture.
  - Un achat importé d'une facture électronique prend ses totaux de la facture, sans les proposer ni les laisser changer, même quand ses lignes se saisissent à la main (voir « Facture électronique (SUPER PDP) »).
  - PILIQI accepte ces montants sans rien demander jusqu'à 0,02 € d'écart par ligne pour le HT et 1 centime par ligne du taux pour la TVA.
  - Au-delà, une confirmation, inscrite au journal d'audit, marque le document « TVA à vérifier », marque visible de tous ceux qui voient les achats.
  - La TVA du taux se répartit sur ses lignes par cumul, l'écart avec le calcul de PILIQI au prorata de leur HT.
  - « Escompte déduit sur la facture » : un escompte que la facture du fournisseur a déjà déduit se saisit sur l'achat en un montant HT ; il se répartit entre les lignes selon leur HT, par cumul, au centime, et baisse leur coût d'entrée (voir « Achats et stock ») ; PILIQI propose la TVA de chaque taux sur le HT net de l'escompte, et la TVA retenue reste celle qu'écrit la facture. Un escompte conditionnel, accordé seulement pour un paiement rapide, ne se saisit pas sur l'achat et ne baisse pas le coût (décision de Claude du 10/12/2026).
  - En franchise en base, au remboursement forfaitaire agricole et en activité exonérée de TVA, aucune TVA d'un achat n'est déductible : la TVA de chaque ligne, répartie comme ci-dessus, entre dans son coût d'entrée (voir « Achats et stock ») (décision de Claude du 10/12/2026).
  - Un avoir fournisseur garde de même les montants de la note d'avoir du fournisseur, qui prime : PILIQI propose, pour tous les articles d'une ligne retournés jusqu'ici, la TVA de leur HT moins ce que les retours précédents ont rendu, avec les mêmes tolérances, sans jamais rendre plus que la TVA restante du taux sur la facture d'achat.
    - Il diminue la TVA déductible au mois de la date de la note d'avoir, ou au mois en cours quand ce mois est déjà déclaré (voir « TVA exigible et régimes de TVA ») ; un avoir « Note d'avoir à recevoir » (voir « Achats et stock ») ne diminue encore aucune TVA et garde les montants que PILIQI propose, jusqu'à ce que ceux de la note, notée, les remplacent, avec les mêmes tolérances (décision de Claude du 10/12/2026).
  - Une TVA autoliquidée que PILIQI ne sait pas calculer se saisit à la main, avec l'autorisation « Achats : saisir la TVA à la main », qu'ont d'office le propriétaire et les responsables de l'établissement, précochée pour personne d'autre et jamais donnée à un compte d'un cabinet ni à l'expert-comptable déclaré, avec un motif obligatoire, inscrite au journal d'audit (décision du 12/10/2026).
  - Une facture d'un fournisseur d'un autre État membre de l'Union qui porte la TVA de son pays se valide : cette TVA, recopiée de la facture, n'est ni déductible ni dans le coût du stock, et la facture entre dans la liste « TVA étrangère à régulariser », dont elle sort quand la régularisation est notée (facture rectificative reçue, remboursement obtenu, ou autre avec un motif) ; la TVA française de l'acquisition est due et déductible comme pour toute acquisition intracommunautaire (décision du 12/10/2026).
