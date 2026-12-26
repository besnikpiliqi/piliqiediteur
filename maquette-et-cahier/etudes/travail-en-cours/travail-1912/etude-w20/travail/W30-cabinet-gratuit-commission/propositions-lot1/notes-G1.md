# W30 · lot 1 · notes du groupe G1

Fichier : `proposition-G1.json`, 102 entrées, qui couvrent les 102 points G1 du lot 1 du plan :
- 100 remplacements sur place ;
- 2 fichiers nouveaux : `commission-paiement-en-ligne.md` (20 084 caractères) et `lois-a-relire-suite.md` (3 789).

af28 relève du lot 2 et reste hors de G1.

Chaque « avant » est la ligne du dépôt au commit 84734c3d. Chaque « apres » vient de cette ligne par des remplacements exacts, comptés une fois chacun. Le script est hors du dossier : `scratchpad/g1/build.py`. Un diff mot à mot, `scratchpad/g1/diff.txt`, montre que rien n'est perdu.

## Contrôles

- `controle.py --partiel proposition-G1.json` : « AUCUNE ERREUR ». Les restes listés (« page dédiée », « abonnement à part », « Paiement par lien » comme fonction) sont tous dans des fichiers de G2.
- `controle.py proposition-G1.json proposition-G2.json`, sans `--partiel` : « AUCUNE ERREUR ».
- Ajouts nets de G1, tous sous les plafonds du plan, et tailles finales, toutes sous 40 000 :

| Fichier | Ajout net | Taille finale |
|---|---|---|
| abonnements.md | 4 490 | 37 666 |
| abonnements-formules.md | 2 595 | 37 070 |
| integrations-et-paiement-en-ligne.md | 3 385 | 38 150 |
| vitesse-et-tables-de-totaux.md | 1 527 | 39 337 |
| tables-de-la-base.md | 859 | 38 307 |
| lois-a-relire.md | 46 | 39 657 |
| CLAUDE.md | 856 | 23 286 |

Tailles finales comptées avec les entrées de G2 sur les mêmes fichiers.

- Aucun fichier de G1 n'est touché par G2.
- Le dépôt n'est pas touché.

## Écarts au plan, voulus

1. **`paths` du nouveau fichier.** Ils prennent `app/Domain/Abonnements/**` et `tests/Feature/Abonnements/**`, au pluriel, comme dans abonnements.md. Le plan écrivait le singulier.
2. **Place de l'onglet « Commissions ».** L'écran « Abonnements et factures » n'existe pas dans l'espace de l'éditeur. L'onglet est donc dans « Factures de PILIQI », lu par tout opérateur, jamais par un compte limité à l'approbation, comme les factures de PILIQI. Lignes : règle « Lecture de l'éditeur », ad46, ad69, ad97, il81, tb146, vt96.
3. **Mêmes colonnes partout.** La règle « Lecture de l'éditeur », ad46 et il81 donnent les mêmes colonnes, mot pour mot : date, société (uuid, dénomination, SIREN), établissement tel que la facture le nomme, référence PILIQI du paiement, prix HT, taux, somme retenue, somme rendue, état, numéro de facture.
4. **Lien vers la facture.** La commission vise sa facture par une clé composée (societe_id, facture_editeur_id) vers `factures_editeur` (protocole n° 2), et non par l'uuid de la facture.
5. **`commissions_mois`.** Sa fiche est complète : unicité (societe_id, mois), index (mois, societe_id), sécurité au niveau des lignes, droits du rôle de PILIQI (sans suppression), contrôle par `app:verifier-isolation`.
6. **Conservation des notifications.** La règle « Tables » renvoie aux durées d'in42 et de « Conservation et effacements » : dix ans pour une notification qui a fait ou changé un paiement, un an sinon. Le plan disait « un an » pour toutes.
7. **Annonce.** Le plan nommait « les pages d'un établissement qui montrent le forfait ». Je les retire, car abonnements.md l. 37 dit qu'aucun écran d'un établissement ne montre l'abonnement. Seule exception : la page « Paiement en ligne », écrite à ab37. La commission ne se montre jamais non plus dans la fenêtre du lien, ce qui s'ajoute à la page du lien et à l'e-mail.
8. **Date et mois d'une commission.** Ils suivent le calendrier du territoire de l'établissement du paiement (règle « Naissance »).
9. **Passages ouverts.** in39 et in64 disent qu'ils expirent à la date d'un nouveau prix de la commission ou d'un nouveau taux de TVA. La règle « Montant et retenue » dit pourquoi.
10. **vt97.** Pour un envoi du cabinet lié ou de l'expert-comptable déclaré, le seuil noté est « place comprise atteinte », jamais « premier refus », puisque cet envoi n'est jamais refusé. C'est cohérent avec pd21 de G2.
11. **« Comptes de la société » (règle 13) et ab54.** `4711` ne vaut qu'avec « Comptabilité », qui ajoute « Charges » d'elle-même. Sans « Charges », la facture des commissions se lit dans les factures reçues, comme toute facture de PILIQI, et aucune écriture ne se génère d'elle-même. Le plan prévoyait l'inverse, mais il n'y a ni compte d'attente ni écriture sans « Comptabilité ».
12. **Renvois et titres.** Les renvois « (4) », « (5) », « (12) » deviennent des titres de règle : « Facture du mois », « Arrondi et trop retenu », « Rapprochement de chaque nuit ». Les titres que G2 attend sont là : « Commission du paiement en ligne », « Annonce », « Cabinet », « Comptes de la société ». Une règle de plus, « Lectures hors portée », nomme chaque lecture de la commission qui contourne un scope (protocole n° 2) ; il78 y renvoie.
13. **Lot du code.** La commission se code au lot L83, avec les factures de PILIQI. Les sessions de l'étape 11 restent sans commission, comme dans fr26 de G2. La section de `lois-a-relire-suite.md` porte « (lot L83) ».
14. **« Gratuit » et commission au même endroit.** Partout où « gratuit » s'écrit, la commission s'écrit à côté : CL48, CL68, af27, af31, af53, ab15, ab38, et règle « Cabinet ».
15. **Marques.** P1 à P8 sont écrits comme décisions de l'éditeur. Là où une ligne porte déjà une marque de Claude, elle se sépare : « ([partie] : décision de l'éditeur ; le reste : décision de Claude[, option recommandée]) ». Les marques « (décision de Claude) » sans « option recommandée » restent telles quelles (ab50, ab58, ab63, ab85, ab93, ab94, ab96, cc40, il42, il79, il81, in52, in64), et la partie ajoutée porte sa propre marque. Les lignes du tableau de CLAUDE.md n'ont aucune marque.
16. **ab93.** La façon dont une notification `application_fee.*` trouve sa société et sa commission est écrite en entier dans la règle « Naissance » du nouveau fichier. ab93 y renvoie, pour tenir abonnements.md sous le plafond de 4 500 caractères d'ajout.
17. **États d'une commission.** Le plan donnait « retenue », « facturée », « rendue en partie ». Un trop retenu réparti peut rendre une commission en entier (exemple de QW30-1 : 0,30 € rendus sur des commissions de 0,22 €). L'état « rendue » s'ajoute donc, avec son test dans « Tests ». `commissions_mois` n'a pas de colonne d'état : ses totaux suffisent, et l'état se lit commission par commission.
18. **ab91.** La tâche du mois émet chaque facture des commissions, complémentaire comprise, comme le plan le demande ; la façon dont elle lit est écrite plus courte.
19. **lr203.** W28-1 vise désormais « la gratuité des cabinets (`abonnements-formules.md`, aussi W30-8 de `lois-a-relire-suite.md`) ». Ajout net : 46 caractères. Aucune autre ligne de lois-a-relire.md ne change.

## À signaler à l'éditeur, ou à régler hors de G1

- **Plafond de 79 €.** Depuis que « Paiement par lien » est au forfait, les huit fonctions coûtent avec le forfait 82 € (13 + 8 + 8 + 5 + 5 + 5 + 8 + 15 + 15). Le plafond ne joue plus qu'avec les huit fonctions toutes prises (sans une seule d'entre elles, le total est d'au plus 77 €), donc jamais sans « Stockage », dont le prix de 5 € est proposé par Claude et attend l'accord de l'éditeur. Sans « Stockage », le maximum est 77 €, sous le plafond.
  - Le nouvel exemple d'af54 le dit : le forfait et toutes les fonctions sauf « Trésorerie » (77 €) tout le mois, puis « Trésorerie » ajoutée le 16 ; lignes 77,00 + 2,50 = 79,50 €, plafond − 1,50 €, total 78,00 € HT.
  - Le plafond de 79 € reste une décision de l'éditeur.
- **facture-electronique.md l. 45.** Cette ligne propose « Abonnements et logiciels » pour toute facture de PILIQI. Pour la facture des commissions, ab54, ch32 (G2) et la règle « Comptes de la société » proposent « Frais bancaires » (`627`). ab54 écrit l'exception (« à la place de « Abonnements et logiciels » »), mais facture-electronique.md n'est dans aucun groupe du lot 1. Il faut lui ajouter la même exception à la fusion, ou dans un lot suivant.
- **Comptes de la commission.** `627`, `6278` ou `6511`, `4711`, date de l'écriture, rattachement du dernier mois : à vérifier par un expert-comptable (W30-5, aussi dans l'onglet « À faire vérifier par un professionnel »).
- **Manque sur un passage payé après un changement de prix.** Un passage créé avant la date d'effet d'un nouveau prix, mais payé après et avant son expiration, se facture au prix du jour du paiement. Le manque n'est jamais réclamé (QW30-1, option a, et plan). Ce cas devient très rare, puisque les passages ouverts expirent à la date d'effet. Il reste toutefois une facture « payée » dont le TTC dépasse la retenue : à confirmer avec la réponse à QW30-1.
