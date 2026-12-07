# Les anciennes maquettes de PILIQI et leur place dans la maquette unique

Proposition du 7 décembre 2026, à faire valider par l'éditeur. Ce fichier ne change rien au code, à la maquette ni aux règles.

## Ce qui a été lu

**Les anciennes maquettes.**
- 32 pages publiées sur claude.ai avant la maquette unique, lues une à une.
- Écartées sans être lues, comme demandé :
  - « Ma démonstration PILIQI » et « Site de démonstration PILIQI » ;
  - les deux calculateurs de prix ;
  - les deux documents Docs.

**La maquette unique.** C'est https://claude.ai/artifact/QB4Ew4Rron4w9cC8zYrnvQ, avec ses sources (`maquette/demo/*.js`), `ECRANS.md`, `COMPTES.md` et `ETAT.md`.

**Les états.**
- Ils viennent des notes de pilotage, de `.claude/rules/` et de l'historique de git.
- « Codée » veut dire qu'un code existe dans PILIQI, même sur une branche pas encore fusionnée (cela est précisé).

**Les écrans.**
- Les numéros et les routes sont ceux d'`ECRANS.md`.
- « Accès » donne les comptes de la colonne « Qui y a accès » d'`ECRANS.md`, avec leur rôle (`COMPTES.md`).
- « Magasin » et « établissement » désignent la même chose.

**Les critères du jugement.**
- Un logiciel rapide, moderne et lisible.
- Le moins de clics possible.
- L'information utile d'abord.
- Une lecture aussi bonne sur téléphone qu'en mode sombre.

**Les recommandations.** Chaque maquette en reçoit une seule :
- **Intégrer telle quelle** ;
- **Intégrer en partie** (les parties à reprendre sont nommées) ;
- **Déjà couverte** ;
- **Dépassée**.

## Tableau

| N° | Maquette | Ce qu'elle montre | État | Place dans la maquette unique | Recommandation |
|---|---|---|---|---|---|
| 1 | [Page TVA révisée](https://claude.ai/artifact/Sw31LoB1YVsw5dYxW6oHF9) (P3) | Coefficient de déduction, remboursement du crédit de TVA, arrondi de la CA3 | Proposée ; conseils appliqués par défaut | 081 TVA, 118 TVA du dossier, 106 Paramètres fiscaux | Intégrer en partie |
| 2 | [Premiers choix des finances](https://claude.ai/artifact/E9YRAoNBJCGww11Jp1eGz3) (P1) | Paramètres fiscaux, doublon d'une facture d'achat, carburant | Proposée ; conseils appliqués par défaut | 073 Nouvelle facture d'achat, 106, 080 Charges | Intégrer en partie |
| 3 | [Trésorerie et menus](https://claude.ai/artifact/2wGG9ioAc5E5d2Pk3kNmYv) | Argent disponible, à encaisser, à payer, mois par mois | Proposée | 082 Trésorerie | Intégrer en partie |
| 4 | [Charges et dépenses avancées](https://claude.ai/artifact/QGNpQ3BUsnwzxiJ9vFbAHa) (P2) | Deux marques par charge, notes de frais, « À rembourser » | Proposée ; conseils appliqués par défaut | 080 Charges, 002 et 041 Charges du magasin | Intégrer en partie |
| 5 | [TVA sur la marge](https://claude.ai/artifact/VTgCnEFshB8KnbJjhqKh5K) (05) | De l'achat d'occasion à la déclaration (ligne E2) | Proposée | 076 à 079 Stock et occasions, 073, 004 Caisse | Déjà couverte |
| 6 | [Espace du cabinet](https://claude.ai/artifact/5vF2pGjfLDN3Afsq3gxfG5) | Portefeuille de clients en tuiles, « À faire », échéances | Proposée | 110, 209, 213, 216, 217 | Dépassée |
| 7 | [Charge autoliquidée](https://claude.ai/artifact/Amf4YnqVY93qGLoqVo2GJY) | Mention « TVA autoliquidée » sur la charge | Codée (`PageDesCharges.php`) | 080 Charges, 002 Charges du magasin | Déjà couverte |
| 8 | [Comptabilité de la société](https://claude.ai/artifact/7ELENi28MNBVtNpXULfuNH) | Poste de travail, immobilisations, clôture de l'exercice en 6 étapes, CA3 expliquée | Proposée | 116, 117, 119, 120 (dossier), 093 Comptabilité | Intégrer en partie |
| 9 | [Rémunérations et dividendes](https://claude.ai/artifact/19GoU1y4VTW2nMxnFMUvtn) | Dirigeant TNS, Urssaf, associés, dividendes, 2777 et IFU | Proposée | 084 Rémunérations, 085 Associés et dividendes, 222 Paie | Intégrer en partie |
| 10 | [Fiscalité et impôts](https://claude.ai/artifact/TYanukBsM7YRiDHRKv8kfv) | Échéancier, IS par exercice, CFE | Proposée | 083 Impôts et taxes, 120 Conseil et IS, 217 Échéancier | Déjà couverte |
| 11 | [TVA de la société](https://claude.ai/artifact/X3wwZVRirpVt4RYVTkK58K) (04) | Première page TVA | Proposée, remplacée par la n° 1 | 081 TVA | Dépassée |
| 12 | [À payer et tableau de bord](https://claude.ai/artifact/87KtfR8VvuwTLNSjsVzaAG) | Liste « À payer » par échéance, six chiffres clés | Proposée | 087 Achats et dépenses, 080, 075 | Intégrer en partie |
| 13 | [Charges et TVA réelle](https://claude.ai/artifact/Miq5xopm1Fx1KwPnFcuVzj) | Tableau des charges par type et par mois, saisie, validation | Acceptée et codée (lot CHARGES) | 080 Charges, 114 Charges du dossier | Déjà couverte |
| 14 | [Encaissements de la clôture](https://claude.ai/artifact/5hANusG3Xj7Xuy7Mp7L56C) | Modèle D : un tiret au lieu de 0, total dans le tableau | Acceptée (D) et codée | 011 et 050 Clôtures de caisse | Déjà couverte |
| 15 | [Graphiques par période](https://claude.ai/artifact/8zfBXCHPqbEnSMxt1C4VXq) | Découpage, 10 ans, cumul, écart en %, vendeurs, tendance | Acceptée ; code sur une branche non fusionnée | 001 et 040 Tableaux de bord, 075 | Intégrer en partie |
| 16 | [Noms longs des graphiques](https://claude.ai/artifact/3eNuhRxjpnyD8swnHrpkPc) | Nom coupé par « … », bulle au survol et au toucher | Proposée (décidée par Claude le 22/11) ; code sur une branche non fusionnée | 001, 040, 075 | Intégrer telle quelle |
| 17 | [Fermer la caisse](https://claude.ai/artifact/9qKXkASJeXjQtxTofAk2pJ) | Bouton grisé avec sa bulle, seules les caisses ouvertes | Proposée (décidée par Claude le 22/11) ; code sur une branche non fusionnée | 036 Ma caisse, 010 et 049 Les caisses | Intégrer en partie |
| 18 | [Arrondi du prix de vente](https://claude.ai/artifact/FjHm8SQJDujJT1wdrxbbP2) | Trois formules d'arrondi, « Essayer le barème » | Acceptée et codée | 026 et 064 Prix de vente | Intégrer en partie |
| 19 | [Écart des prix d'achat](https://claude.ai/artifact/4mAYp9cWfYLTRkEauxTGBC) | Carte du tableau de bord | Acceptée et codée | 001, 040, 075 | Déjà couverte |
| 20 | [Message TVA avant PILIQI](https://claude.ai/artifact/NTHpC8aDNs4RLVnooijaGB) | Message selon le régime et l'état du crédit de départ | Acceptée et codée | 075, 081, 080 | Déjà couverte |
| 21 | [Options des graphiques](https://claude.ai/artifact/NVzV8KP4ijbLoaK4bvEWgW) | 15 options de graphiques | Acceptée en partie, reprise par la n° 15 | 001, 040, 075 | Dépassée |
| 22 | [Formes de graphiques](https://claude.ai/artifact/3os8hxHuRKPhPPGWrdr4KE) | Catalogue des formes, barres empilées | Proposée (catalogue) | 001, 040, 075 | Intégrer en partie |
| 23 | [Crédit de TVA de départ](https://claude.ai/artifact/G1iRHvTj49FLoEZ5qT5rhe) | « Votre TVA avant PILIQI », confirmé par le comptable | Acceptée et codée (TVA27, TVA27-bis) | 075, 081, 118 | Déjà couverte |
| 24 | [Crédit de TVA reporté](https://claude.ai/artifact/8UtWBkePzdZVWC6eo33nuo) | Crédit sous le zéro, « Voir les chiffres » | Acceptée (K2) et codée | 080, 081 | Déjà couverte |
| 25 | [Export des charges](https://claude.ai/artifact/78uCLUaFBxtthMWN8hA2Nx) | État des charges en PDF et en Excel | Codée | 080, 108 Télécharger les documents | Déjà couverte |
| 26 | [Encaissé par mode](https://claude.ai/artifact/BMhrMZZ11svtAfv52y2W5P) | Abréviations ESP, CB, CHQ, VIR et PRLV avec leur bulle | Codée | 010 et 049 Les caisses, 107 | Déjà couverte |
| 27 | [Graphiques du tableau de bord](https://claude.ai/artifact/QKjb5QLCV8dbvA1AmcKc5C) | Chiffres clés et graphiques, « Voir les graphiques » | Acceptée et codée (lot GRAPH) | 001, 040, 075 | Déjà couverte |
| 28 | [Signature du devis accepté](https://claude.ai/artifact/Y8hGptGyzZqH76miqD7N9q) | Cadre « Bon pour accord » | Codée (DEVIS-RET) | Devis (`t: devis`), PDF | Déjà couverte |
| 29 | [Notification qui s'affiche](https://claude.ai/artifact/HPKDFk5V2QdVKLFkMaRGWr) | Modèle A : carte de 8 s avec barre de temps et « Voir » | Acceptée (A) et codée | Tous les écrans (cloche) | Intégrer en partie |
| 30 | [Facture professionnelle](https://claude.ai/artifact/QwUP3rwrUKX3BQmjB1y52v) | PU HT et ligne « PU HT exact » | Acceptée (M6-b) et codée | Factures, PDF | Déjà couverte |
| 31 | [Arbitrages PILIQI](https://claude.ai/artifact/9zANxxhjsVNAzVmwFQPETJ) | 25 décisions de la série 8 (pas un écran) | Codée (lots S8) | Ventes, caisse, connexion | Déjà couverte |
| 32 | [Lot T2 des horodatages](https://claude.ai/artifact/WD7DfYQiX8EpFp6XgACxY8) | Compte rendu des heures en UTC, heure d'été et d'hiver | Codée | 102 et 221 Journal d'audit | Intégrer en partie |

## Total par recommandation

| Recommandation | Nombre | Maquettes |
|---|---|---|
| Intégrer telle quelle | 1 | 16 |
| Intégrer en partie | 13 | 1, 2, 3, 4, 8, 9, 12, 15, 17, 18, 22, 29, 32 |
| Déjà couverte | 15 | 5, 7, 10, 13, 14, 19, 20, 23, 24, 25, 26, 27, 28, 30, 31 |
| Dépassée | 3 | 6, 11, 21 |

## À trancher par l'éditeur

Trois choix faits avant la maquette unique ne sont pas les siens :
- deux que l'éditeur avait acceptés et qui sont codés (points 1 et 2) ;
- un que Claude a décidé le 22/11, dont le code attend sur une branche non fusionnée (point 3).

Selon CLAUDE.md, la maquette prime sur une règle qu'elle contredit, et la règle se réécrit. Ces choix venant de l'éditeur ou d'une décision déjà notée, on lui pose la question au lieu de choisir à sa place.

1. **Les formules d'arrondi du prix de vente** (n° 18).
   - La règle acceptée le 22/11 propose trois formules : un prix en 9 (la dizaine d'euros la plus proche, moins 1 €), l'euro le plus proche, et le multiple de 5 € le plus proche. Chacune se calcule sur le prix exact, et un prix au milieu passe à la valeur supérieure. Sources : `prix-et-tva.md`, lignes 24 et 25, et `ArrondiDuPrixDeVente`.
   - La maquette propose « Finir par ,90 », « Finir par ,99 » et « À l'euro supérieur » (`app-mag2.js`, ligne 433).
2. **La notification** (n° 29).
   - Le modèle A, choisi le 14/11, garde la carte 8 secondes, avec une barre de temps et un lien « Voir ».
   - La maquette n'affiche aucune carte quand une notification arrive : `notify()` (`app-core.js`, ligne 304) la range seulement sous la cloche. Sa seule carte est la confirmation d'un geste, qui reste 3,6 secondes, sans barre ni lien (`toast()`, `app-ui.js`, ligne 206).
3. **« Fermer ma caisse »** (n° 17).
   - La décision du 22/11 laisse le bouton visible mais grisé, avec la bulle « Aucune vente ni encaissement à fermer. ».
   - La maquette ne montre le bouton que si la caisse est ouverte (`app-mag2.js`, ligne 53).

## Fiches

### 1. Page TVA révisée (maquette P3)

**Ce qu'elle montre.**
- La page TVA de la société, en deux variantes : A, avec la TVA déclarée à côté de la TVA calculée ; B.
- L'écran du coefficient de déduction de la société, et la TVA récupérée sur chaque charge.
- Le crédit de TVA traité comme une créance, et le remboursement du crédit avec ses états : demandé, retiré, « Supprimer (notée par erreur) », « Redéclarer la TVA refusée (ligne 21) », délais de contestation.
- L'arrondi de la CA3 à l'euro, et les services comptés à l'encaissement.

**État.** Proposée le 28/11.
- Faute de réponse, la chaîne financière a appliqué les conseils.
- ETAT.md, point 4, demande d'en reprendre les éléments dans la maquette.

**Place.**
- 081 TVA (`{"v":"fin","t":"tva"}`), pour jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson et cferrand : les propriétaires et les administrateurs de toute la société.
- 118 « Atelier Morel · TVA » (`{"v":"dos","d":"0427","t":"tva"}`), pour claire, paul, ines et sarah.
- 106 Paramètres fiscaux (`{"v":"s","t":"fisc"}`), pour nlebrun, shaddad, lfontaine, jmasson et cferrand.

**Comparaison.**
- La maquette fait mieux sur le parcours de la déclaration :
  - le cabinet prépare la CA3 et la société donne son accord ;
  - les étapes sont visibles ;
  - le bloc « Comment ce montant est calculé » se trouve à côté de la CA3 ;
  - un avertissement apparaît quand le montant a changé.
- Elle fait moins bien sur le fond fiscal :
  - aucun coefficient de déduction (0 occurrence) ;
  - aucune demande de remboursement du crédit de TVA ni aucun de ses états ;
  - aucune ligne 21 pour la TVA refusée ;
  - aucun arrondi de la CA3 à l'euro ;
  - le crédit de TVA n'apparaît pas comme une somme due à la société.
- Ce sont des informations utiles que l'éditeur n'a aujourd'hui nulle part.

**Recommandation : Intégrer en partie.**
- **Dans 106 :** le coefficient de déduction.
- **Dans 081 et 118 :** le bloc « Remboursement du crédit de TVA », avec ses états et les trois gestes :
  - demander ;
  - supprimer une demande notée par erreur ;
  - redéclarer la TVA refusée en ligne 21.
- **Dans la CA3 de 081 et 118 :** l'arrondi à l'euro, avec une bulle « i ».
- **À ne pas reprendre :** la variante B et les questions Q1 à Q13, déjà tranchées.

### 2. Premiers choix des finances (maquette P1)

**Ce qu'elle montre.**
- Les paramètres fiscaux M11 (variante B, deux questions) et leur effet sur la TVA.
- Le contrôle du doublon d'une facture d'achat (M12, variante A) :
  - même fournisseur et même numéro : refus ;
  - même date et même TTC : confirmation demandée ;
  - avertissement croisé avec les charges.
- Les phrases de droit des charges (lot L4), dont le carburant.

**État.** Proposée ; conseils appliqués par défaut.

**Place.**
- 073 Nouvelle facture d'achat (`{"v":"m","g":"MTR","t":"achats","x":"new"}`), pour hperrin (responsable du magasin de Montreuil).
- 106 Paramètres fiscaux, pour nlebrun, shaddad, lfontaine, jmasson et cferrand.
- La fenêtre « Ajouter une charge » de 080, pour jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand et lferrand.

**Comparaison.**
- La maquette fait aussi bien sur le carburant (« Récupérable à 80 % : carburant d'un véhicule de tourisme », `app-fin3.js`).
- Elle fait moins bien sur le doublon :
  - la nouvelle facture d'achat n'a aucun contrôle ;
  - elle ne détecte un doublon que sur les pièces du cabinet (`app-cab.js`) ;
  - elle en détecte aussi sur les clients.
- Une facture d'achat saisie deux fois double la TVA déductible et le stock : c'est l'erreur la plus coûteuse qu'un écran peut empêcher.
- La question du régime simplifié pour un exercice décalé est dépassée d'après les données de la maquette elle-même : « trimestrielle par défaut jusqu'à 1 M€ de chiffre d'affaires depuis 2027 » (`app-core.js`, ligne 34).

**Recommandation : Intégrer en partie.**
- **Dans 073 :** le contrôle du doublon, avec ses trois cas : refus, confirmation et avertissement croisé.
- **Dans la fenêtre de 080 :** le même avertissement croisé.
- **À ne pas reprendre :** la question du régime simplifié.

### 3. Trésorerie et menus

**Ce qu'elle montre.**
- Trois blocs : « Argent disponible », « Ce qu'on doit à la société » (crédit de TVA compris) et « Ce que la société doit ».
- Un tableau des entrées et des sorties mois par mois, et les mouvements sans document.
- Le menu Finances (M0, variante A).

**État.** Proposée (maquette rapide du 28/11).

**Place.** 082 Trésorerie (`{"v":"fin","t":"treso"}`), pour jmorel, srenaud, drak, nlebrun, shaddad, lfontaine, jmasson et cferrand.

**Comparaison.**
- La maquette fait aussi bien sur l'essentiel :
  - les tuiles Banque, Caisses, Cartes en cours et Sorties sous 45 jours ;
  - la carte « À encaisser et à payer » ;
  - les grosses sorties à venir.
- Elle fait moins bien sur deux points :
  - la TVA n'est comptée que si elle est à payer (`Math.max(0, est.v)`), donc un crédit de TVA disparaît au lieu de s'afficher comme une somme à recevoir ;
  - il n'y a pas de vue mois par mois.
- Le menu est déjà couvert.

**Recommandation : Intégrer en partie.**
- **Dans 082 :**
  - le crédit de TVA en ligne « À encaisser » ;
  - le tableau des entrées et sorties par mois, replié par défaut (le déplier n'appelle pas le serveur).

### 4. Charges et dépenses avancées (maquette P2)

**Ce qu'elle montre.**
- Deux marques sur chaque case du tableau des charges :
  - l'état chez le comptable : ✓ ! ◦ ↩ ;
  - l'état du paiement : ○ ▲ ½ ● ◇ ◆.
- « Payée par une personne », la vue « À rembourser » et la page « Mes notes de frais ».
- Les familles A à H des types de charge, et un tableau « Qui voit et qui fait quoi ».

**État.** Proposée ; conseils appliqués par défaut.

**Place.**
- 080 Charges, pour jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson, cferrand et lferrand.
- 002 et 041 Charges du magasin, pour hperrin et mjoseph (responsables).
- « Mes notes de frais » serait un nouvel écran, propre à chaque compte, dans son menu personnel.

**Comparaison.**
- La maquette fait aussi bien sur l'état chez le comptable : son circuit de validation, de renvoi et de correction (`app-fin3.js`) en tient lieu.
- Elle fait moins bien sur le paiement :
  - aucune marque de paiement ;
  - aucune charge « payée par une personne » ;
  - aucune vue « À rembourser » (0 occurrence) ;
  - aucune page de notes de frais.
- Le propriétaire ne voit donc ni ce qui reste à payer ni ce qu'il doit à un salarié.

**Recommandation : Intégrer en partie.**
- **Dans 080, 002 et 041 :**
  - la marque de l'état du paiement ;
  - le champ « Payée par » ;
  - la vue « À rembourser ».
- **Pour chaque compte :** l'écran « Mes notes de frais ».
- **À ne pas reprendre :** les marques de l'état chez le comptable, que le circuit de validation remplace.

### 5. TVA sur la marge (maquette 05)

**Ce qu'elle montre.** Cinq écrans, de la facture d'achat d'un bien d'occasion à la déclaration :
- le menu « Régime de TVA du produit » ;
- les lots, sortis du plus ancien au plus récent ;
- la pastille « Marge » à la vente ;
- la mention « Régime particulier – Biens d'occasion » ;
- la ligne E2.

**État.** Proposée.

**Place.**
- 076 à 079 Stock et occasions, surtout 079 TVA sur marge (`{"v":"fin","t":"stock","x":"marge"}`), pour les douze comptes des sociétés.
- 073 Nouvelle facture d'achat et 004 Caisse.

**Comparaison.**
- La maquette fait mieux :
  - le livre de police est relié à l'achat ;
  - le registre des objets existe ;
  - la marge apparaît par vente ;
  - la mention figure sur les documents (« Régime particulier » dans `app-fin3.js` et `app-zip.js`) ;
  - 79 occurrences de « marge ».
- Un seul point reste à vérifier à la relecture de 079 : la vente à perte, déclarée avec une TVA de 0 €.

**Recommandation : Déjà couverte.**

### 6. Espace du cabinet

**Ce qu'elle montre.** Le portefeuille des clients :
- les tuiles « charges à valider », « écritures », « périodes » et « échéance » ;
- un tableau par client, un « À faire » par tâche ;
- les liens et les accès, les échéances et les derniers gestes.

**État.** Proposée (maquette rapide).

**Place.**
- 110 Bonjour et 209 Cabinet Exemple, pour claire, paul, ines, sarah et marc.
- 213 Clients et 217 Échéancier, pour les mêmes.
- 216 À traiter, pour claire, paul et ines.

**Comparaison.** La maquette fait mieux sur tous les points :
- 120 écrans pour le cabinet ;
- des droits par rôle (associée, chef de mission, collaboratrice, paie, juriste) ;
- une file « À traiter » qui donne le prochain geste.

**Recommandation : Dépassée.**

### 7. Charge autoliquidée

**Ce qu'elle montre.** La mention orange « TVA autoliquidée » sous la TVA, à trois endroits : la fenêtre de la charge, la liste et l'état téléchargé.

**État.** Codée (`PageDesCharges.php`, version 5).

**Place.** 080 Charges et 002 Charges du magasin (mêmes accès que la n° 4).

**Comparaison.** La maquette fait aussi bien : l'autoliquidation y apparaît 11 fois.

**Recommandation : Déjà couverte.**

### 8. Comptabilité de la société

**Ce qu'elle montre.**
- Le poste de travail : écritures à valider, lettrage, rapprochement, périodes, FEC.
- La reprise de l'existant, et le registre des immobilisations et des amortissements.
- La clôture de l'exercice en 6 étapes.
- La CA3 ligne par ligne, avec « d'où vient le montant ».

**État.** Proposée (maquette rapide).

**Place.**
- 116 Écritures, 117 Comptes, 119 Contrôles et 120 Conseil et IS, dans le dossier du client, pour claire, paul, ines et sarah.
- 093 Comptabilité, pour jmorel, srenaud, nlebrun, shaddad, lfontaine, jmasson et cferrand.

**Comparaison.**
- La maquette fait aussi bien sur :
  - la reprise (FEC du confrère, bilan d'ouverture) ;
  - le lettrage et le rapprochement ;
  - le tableau des immobilisations ;
  - la CA3 avec « Comment ce montant est calculé ».
- Elle fait moins bien sur la clôture de l'exercice : elle ne l'a pas (« Comptes annuels et liasse » n'est qu'une ligne de mission), alors que c'est le travail le plus long du cabinet.

**Recommandation : Intégrer en partie.**
- **Dans 119 et 120 :** la clôture de l'exercice en 6 étapes, avec l'étape en cours et ce qui la bloque.

### 9. Rémunérations et dividendes (maquettes M6 et M7)

**Ce qu'elle montre.**
- Le dirigeant TNS, ses bulletins et ses échéances Urssaf.
- Le registre des associés et la décision d'assemblée.
- Les dividendes par associé, avec le prélèvement (formulaire 2777) et l'IFU.
- Le registre des décisions.

**État.** Proposée (maquette rapide).

**Place.**
- 084 Rémunérations et 085 Associés et dividendes, pour jmorel et srenaud (dirigeants).
- 222 Paie et DSN du dossier, pour paul, ines, sarah et marc.

**Comparaison.**
- La maquette fait aussi bien sur le capital, les comptes courants et le texte sur le prélèvement forfaitaire unique.
- Elle fait moins bien sur le reste :
  - 085 ne donne ni dividende par associé, ni 2777, ni IFU (0 occurrence), ni date de paiement ;
  - le dirigeant TNS n'apparaît pas (0 occurrence).

**Recommandation : Intégrer en partie.**
- **Dans 085 :** le tableau des dividendes par associé, avec les échéances du 2777 et de l'IFU.
- **Dans 084 :** la carte « Dirigeant non salarié », avec ses échéances Urssaf.

### 10. Fiscalité et impôts

**Ce qu'elle montre.**
- L'échéancier fiscal.
- L'impôt sur les sociétés par exercice, avec le taux réduit au prorata d'un exercice court.
- La CFE comme une charge.

**État.** Proposée (maquette rapide).

**Place.**
- 083 Impôts et taxes, pour jmorel, srenaud et drak.
- 120 Conseil et IS, pour claire, paul, ines et sarah.
- 217 Échéancier, pour claire, paul, ines, sarah et marc.

**Comparaison.**
- La maquette fait mieux :
  - estimation de l'IS ;
  - acomptes versés et dispense du 4e acompte ;
  - taux réduit dans une bulle ;
  - CFE par commune ;
  - échéancier du cabinet.
- Le prorata du taux réduit pour un exercice court manque, mais aucun dossier de la maquette n'a d'exercice court.

**Recommandation : Déjà couverte.**

### 11. TVA de la société (maquette 04)

**Ce qu'elle montre.** La première page TVA : l'origine de chaque euro, le crédit, les remboursements et un pupitre.

**État.** Proposée, puis remplacée par la n° 1.

**Place.** 081 TVA (mêmes accès que la n° 1).

**Comparaison.** La maquette fait mieux sur le parcours de la déclaration. Ce qui manque encore vient de la n° 1, plus récente.

**Recommandation : Dépassée.**

### 12. À payer et tableau de bord

**Ce qu'elle montre.**
- La liste M3 « À payer » : factures d'achat et charges, rangées par échéance, avec les filtres En retard, En partie et À rembourser.
- La sélection de plusieurs lignes et « Noter un règlement », l'escompte.
- Le tableau de bord à six chiffres clés (M10).

**État.** Proposée (maquette rapide).

**Place.**
- 087 Achats et dépenses (`{"v":"achats"}`), pour jmorel, srenaud et drak.
- 080 Charges.
- 075 Bonjour, pour tous les comptes des sociétés.

**Comparaison.**
- La maquette fait aussi bien :
  - les chiffres clés sont dans 001, 040 et 075 ;
  - l'escompte est dans la facture d'achat (`app-mag2.js`, ligne 308).
- Elle fait moins bien sur la liste « À payer » : aucune liste commune aux achats et aux charges, rangée par échéance. Le propriétaire doit ouvrir deux écrans pour savoir ce qu'il doit payer cette semaine.

**Recommandation : Intégrer en partie.**
- **Dans 087 :** la liste « À payer », ses trois filtres et « Noter un règlement » pour plusieurs lignes à la fois.
- **Dans 080 :** les mêmes marques de paiement que la n° 4.

### 13. Charges et TVA réelle (14/11)

**Ce qu'elle montre.**
- Le tableau des charges, par type et par mois, puis la liste.
- La fenêtre « Ajouter une charge » et le circuit de validation.
- Les tuiles de TVA réelle et de TVA estimée.

**État.** Acceptée et codée (lot CHARGES, 68531b28).

**Place.**
- 080 Charges.
- 114 Charges du dossier, pour claire, paul, ines et sarah.

**Comparaison.** La maquette fait aussi bien. Le tableau par type et par mois, la fenêtre et le circuit y sont.

**Recommandation : Déjà couverte.**

### 14. Encaissements de la clôture

**Ce qu'elle montre.** Quatre modèles (A à D) de tableaux de clôture. Le modèle D met un tiret à la place de 0 et le total dans le tableau.

**État.** Acceptée : l'éditeur a choisi D le 13/11, pour tous les tableaux. Codée (DEMO-V, 0b89116f).

**Place.** 011 et 050 Clôtures de caisse, pour hperrin et mjoseph.

**Comparaison.** La maquette fait aussi bien : le tiret apparaît 102 fois dans les sources.

**Recommandation : Déjà couverte.**

### 15. Graphiques par période (GRAPH-AN)

**Ce qu'elle montre.**
- « Découper par » : mois, trimestre ou année, sur 10 ans au plus.
- Le cumul, l'écart en %, « Ventes par vendeur ».
- « Cliquer pour voir le détail », et une tendance lissée.
- Une barre de filtres sur une ligne, et la couleur sous les chiffres clés.

**État.** Acceptée (décisions des 16 et 17/11). Le code est sur `claude/sauvegarde-graph-an`, branche non fusionnée.

**Place.**
- 001 et 040 Tableaux de bord, pour hperrin et mjoseph. Les graphiques ne sont visibles que du propriétaire, d'un administrateur ou d'un responsable autorisé.
- 075 Bonjour.

**Comparaison.**
- La maquette fait aussi bien sur plusieurs points :
  - trois périodes au choix : « 12 derniers mois », « Année 2027 », « Année 2026 » ;
  - « Comparer avec l'année précédente » ;
  - les graphiques « Chiffre d'affaires HT par an » et « par magasin » ;
  - dans les chiffres clés, l'écart en % avec sa flèche (`dbEcart`) et le « Cumul de l'année, avoirs déduits » (`app-dash.js`).
- Elle fait moins bien dans les graphiques :
  - aucun découpage par trimestre ;
  - rien au-delà de deux années, alors que GRAPH-AN montrait jusqu'à 10 ans ;
  - pas de courbe cumulée depuis le début de l'année, ni d'écart en % sous les barres ;
  - aucun graphique des ventes par vendeur ;
  - pas de tendance lissée sur 3 mois ;
  - aucun passage du graphique au détail.
- Ces choix sont déjà acceptés.

**Recommandation : Intégrer en partie.**
- **Dans 001, 040 et 075 :**
  - le menu « Découper par » (mois, trimestre, année) ;
  - l'année sur 10 ans ;
  - la case « Cumul depuis le début de l'année » ;
  - l'écart en % sous chaque barre quand « Comparer » est cochée ;
  - le graphique « Ventes par vendeur » ;
  - « Ajouter la tendance » ;
  - le clic vers le détail.
- Changer le découpage ou la période n'appelle pas le serveur.

### 16. Noms longs des graphiques

**Ce qu'elle montre.** Un nom trop long, par exemple celui d'un produit ou d'un client, se coupe par « … ». Le nom entier s'affiche dans une bulle au survol ou au toucher. Réalisation B : les noms sont écrits en texte, pas dessinés.

**État.** Proposée : décidée par Claude le 22/11 (décisions-maquettes), sans acceptation de l'éditeur trouvée dans les notes. Le code est dans le lot écrans (f6c2e768), non fusionné.

**Place.** Les graphiques « Meilleurs produits », « Meilleurs clients » et « Achats par fournisseur » de 001, 040 et 075 (mêmes accès que la n° 15).

**Comparaison.**
- La maquette fait moins bien :
  - `barresSvg` écrit chaque nom sous sa barre tel quel (`esc(l)`), sans le couper ;
  - un texte SVG ne réagit pas à `text-overflow`, et aucune bulle ne donne le nom entier ;
  - sur téléphone, un nom long de produit ou de client déborde sur ses voisins.

**Recommandation : Intégrer telle quelle.**

### 17. Fermer la caisse

**Ce qu'elle montre.**
- Le bouton « Fermer ma caisse » grisé, avec la bulle « Aucune vente ni encaissement à fermer. ».
- La liste des seuls vendeurs dont la caisse est ouverte.
- Une demande forgée refusée, et un double clic sans effet.

**État.** Proposée : décidée par Claude le 22/11, sans acceptation de l'éditeur trouvée dans les notes. Le code est dans le même lot non fusionné.

**Place.**
- 036 Ma caisse (`{"v":"m","g":"VIN","t":"releves"}`), pour tgirard (vendeur).
- 010 et 049 Les caisses, pour hperrin et mjoseph.

**Comparaison.**
- La maquette fait aussi bien sur la liste : seules les caisses ouvertes y figurent (`caissesOuvertes`).
- Elle fait moins bien sur le bouton : il disparaît quand la caisse est fermée. Le vendeur ne sait alors pas s'il l'a déjà fermée ou si le bouton manque.

**Recommandation : Intégrer en partie.**
- **Dans 036 :** le bouton grisé et sa bulle, sous réserve de la décision de l'éditeur (point 3 de « À trancher »).

### 18. Arrondi du prix de vente

**Ce qu'elle montre.**
- Trois formules : un prix en 9, l'euro le plus proche, le multiple de 5 €.
- Le bouton « Essayer le barème », qui montre le prix obtenu avant de l'enregistrer.

**État.** Acceptée le 22/11 et codée (db5ae583, `ArrondiDuPrixDeVente`). La règle est dans `prix-et-tva.md`.

**Place.** 026 et 064 Prix de vente, pour hperrin et mjoseph.

**Comparaison.**
- La maquette fait aussi bien sur la case « Arrondir le prix de vente ».
- Elle fait moins bien sur deux points :
  - ses formules sont d'autres formules (,90 / ,99 / euro supérieur) ;
  - « Essayer le barème » n'existe pas.

**Recommandation : Intégrer en partie.**
- **Dans 026 et 064 :**
  - les trois formules acceptées, ou celles de la maquette si l'éditeur les préfère (point 1 de « À trancher ») ;
  - « Essayer le barème ».

### 19. Écart des prix d'achat

**Ce qu'elle montre.** La carte « Écart des prix d'achat » du tableau de bord (version 36 validée).

**État.** Acceptée et codée (`TextesDeLEcartDesPrixDAchat`).

**Place.** 001, 040 et 075 (mêmes accès que la n° 15).

**Comparaison.**
- La maquette fait aussi bien : le graphique « Écart des prix d'achat » figure dans la liste des graphiques (`app-real3.js`, ligne 218).
- Ses textes restent à comparer à ceux de la version 36.

**Recommandation : Déjà couverte.**

### 20. Message TVA avant PILIQI

**Ce qu'elle montre.** Le message sur le crédit de TVA d'avant PILIQI, selon le régime et l'état, à cinq endroits : le tableau de bord, « À faire », la saisie, les charges et le recalcul (version 3).

**État.** Acceptée et codée (TVA27, puis TVA27-bis).

**Place.**
- 075 Bonjour.
- 081 TVA et 080 Charges.

**Comparaison.** La maquette fait aussi bien :
- l'étape « Votre TVA avant PILIQI : avez-vous un crédit de TVA ? » existe ;
- les messages du crédit de départ en attente sont là (`messageCreditTva`).

**Recommandation : Déjà couverte.**

### 21. Options des graphiques

**Ce qu'elle montre.** Un catalogue de 15 options de graphiques.

**État.** Acceptée en partie le 16/11. Les options retenues sont passées dans la n° 15.

**Place.** 001, 040 et 075.

**Comparaison.** Ce qui reste utile est dans la n° 15.

**Recommandation : Dépassée.**

### 22. Formes de graphiques

**Ce qu'elle montre.** Un catalogue des formes Chart.js. Quatre sont conseillées : barres empilées, aires empilées, graphique mixte et ligne lissée.

**État.** Proposée (catalogue).

**Place.** 001, 040 et 075.

**Comparaison.**
- La maquette fait aussi bien sur les barres groupées, dessinées en SVG léger sans bibliothèque (`barresSvg`). C'est plus rapide que Chart.js et suit le mode sombre.
- Elle fait moins bien sur le chiffre d'affaires par établissement : faute de barres empilées, on ne lit pas le total et la part de chacun en même temps.

**Recommandation : Intégrer en partie.**
- **Dans 075 :** les barres empilées, pour « Chiffre d'affaires par magasin » seulement, dessinées en SVG comme les autres.

### 23. Crédit de TVA de départ

**Ce qu'elle montre.**
- L'étape « Votre TVA avant PILIQI ».
- La vérification par le comptable (Confirmer ou Corriger), et trois états.

**État.** Acceptée le 15/11 et codée (TVA27). TVA27-bis l'a changée : une seule déclaration, celle de la période d'arrivée.

**Place.**
- 075 et 081.
- 118 TVA du dossier.

**Comparaison.** La maquette fait aussi bien. Le crédit de départ attend la vérification du cabinet, et la ligne 22 de la première déclaration est là (`app-fin4.js`).

**Recommandation : Déjà couverte.**

### 24. Crédit de TVA reporté

**Ce qu'elle montre.** Le graphique avec le crédit sous le zéro, et « Voir les chiffres » avec les colonnes du report.

**État.** Acceptée (K2, 15/11) et codée (TVA27, a61007e5).

**Place.** 080 Charges et 081 TVA.

**Comparaison.** La maquette fait aussi bien : le crédit de départ et le report sont présents, et « Voir les chiffres » apparaît 3 fois.

**Recommandation : Déjà couverte.**

### 25. Export des charges

**Ce qu'elle montre.** L'état des charges, téléchargeable en PDF et en Excel (E3).

**État.** Codée (a9bb1a78 ; les pièces dans « Télécharger les documents », 90f7ab33).

**Place.**
- 080 Charges.
- 108 Télécharger les documents, pour nlebrun, shaddad, lfontaine, jmasson, cferrand et lferrand.

**Comparaison.** La maquette fait aussi bien : les formats PDF et Excel sont proposés (`app-real2.js`).

**Recommandation : Déjà couverte.**

### 26. Encaissé par mode

**Ce qu'elle montre.**
- La colonne « Encaissé » de « Les caisses », avec les abréviations ESP, CB, CHQ, VIR et PRLV.
- Une bulle donne le nom entier, et un total clôt la colonne.

**État.** Codée (`encaisse-par-mode.blade.php`).

**Place.**
- 010 et 049 Les caisses.
- 107 Les caisses de la société, pour nlebrun, shaddad, lfontaine, jmasson, cferrand et lferrand.

**Comparaison.** La maquette fait aussi bien : les abréviations y sont (ESP apparaît 16 fois).

**Recommandation : Déjà couverte.**

### 27. Graphiques du tableau de bord

**Ce qu'elle montre.**
- Le graphique G1, avec les chiffres clés de G2.
- La case « Voir les graphiques ».
- Un catalogue de 18 graphiques.

**État.** Acceptée le 14/11 et codée (lot GRAPH, b0d52373).

**Place.** 001, 040 et 075.

**Comparaison.**
- La maquette fait aussi bien, et même mieux sur l'organisation : on ajoute, on monte, on descend et on retire chaque graphique.
- La règle de visibilité est la même : propriétaire, administrateur ou responsable autorisé.

**Recommandation : Déjà couverte.**

### 28. Signature du devis accepté

**Ce qu'elle montre.** Les modèles D1 et D2 du cadre « Bon pour accord » sur un devis accepté.

**État.** Codée (DEVIS-RET, 1e7e0f12).

**Place.** Les devis (`t: devis`, par exemple 045 Devis LYO, pour mjoseph) et leur PDF.

**Comparaison.** La maquette fait aussi bien : on y trouve « Bon pour accord » et « Accepté en ligne » (`app-mag.js`).

**Recommandation : Déjà couverte.**

### 29. Notification qui s'affiche

**Ce qu'elle montre.** Le modèle A : la carte glisse depuis la droite, sous la cloche, et reste 8 secondes. Une barre montre le temps restant, et le lien « Voir » mène à l'objet.

**État.** Acceptée (A, 14/11) et codée (DEMO-V).

**Place.** Tous les écrans de tous les comptes (la cloche du haut).

**Comparaison.**
- La maquette fait aussi bien sur la cloche et sur son compteur.
- Elle fait moins bien sur l'arrivée :
  - aucune carte ne s'affiche quand une notification arrive (`notify()` la range seulement sous la cloche) ;
  - sa seule carte est la confirmation d'un geste, 3,6 secondes, sans barre de temps ni lien « Voir ».
- On ne voit donc une notification qu'en ouvrant la cloche. C'est un clic de plus, et l'information utile n'arrive pas d'elle-même.

**Recommandation : Intégrer en partie.**
- **Pour l'arrivée d'une notification :** la durée de 8 secondes, la barre de temps et le lien « Voir ».
- **Pour les confirmations brèves** (« Enregistré ») : la carte courte actuelle reste.
- Sous réserve de la décision de l'éditeur (point 2 de « À trancher »).

### 30. Facture professionnelle

**Ce qu'elle montre.**
- La facture P1, pour les particuliers.
- La facture M6-b, pour les professionnels, avec une colonne PU HT et une petite ligne « PU HT exact ».

**État.** Acceptée (14/11) et codée (REGLE-B, DEMO-V).

**Place.** Les factures (`t: factures`, par exemple 046 Factures LYO, pour mjoseph) et leur PDF.

**Comparaison.** La maquette fait aussi bien : « PU HT exact » est dans `app-zip.js`.

**Recommandation : Déjà couverte.**

### 31. Arbitrages PILIQI (série 8)

**Ce qu'elle montre.** Une page de décisions, pas un écran. Elle répond aux 25 retours du 17/10 :
- le mode « Avoir » ;
- le retour retrouvé par son numéro ;
- le PDF ;
- l'administrateur qui ne vend pas ;
- la connexion par identifiant ;
- d'autres points encore.

**État.** Codée (lots S8).

**Place.** Les ventes, la caisse 004, les avoirs 008 et la connexion.

**Comparaison.**
- La maquette fait aussi bien : ces règles y sont appliquées.
- Le propriétaire ne vend jamais, et la connexion se fait par identifiant.

**Recommandation : Déjà couverte.**

### 32. Lot T2 des horodatages

**Ce qu'elle montre.** Le compte rendu du lot T2 : les heures sont enregistrées en UTC, et l'heure d'été et d'hiver est gérée.

**État.** Codée. La règle se trouve dans `outillage.md`, ligne 44.

**Place.**
- 102 Journal d'audit de la société, pour jmorel, srenaud, drak, nlebrun, shaddad, jmasson et cferrand.
- 221 Journal d'audit du cabinet, pour claire, paul et ines.

**Comparaison.**
- La règle impose un affichage précis : une heure répétée au passage à l'heure d'hiver porte « (heure d'été) » ou « (heure d'hiver) ».
- La maquette ne le montre jamais (0 occurrence), car aucun de ses événements ne tombe dans cette heure.

**Recommandation : Intégrer en partie.**
- **Dans 102 :** deux lignes du 31/10/2027 à 02:30, l'une « (heure d'été) », l'autre « (heure d'hiver) ».

## Intégrations recommandées, de la plus utile à la moins utile

1. **Le remboursement du crédit de TVA, le coefficient de déduction et l'arrondi de la CA3** (n° 1).
   - Écrans : 081 TVA, 118 TVA du dossier, 106 Paramètres fiscaux.
2. **Les graphiques par période** (n° 15) : découpage par trimestre, 10 ans, courbe cumulée, écart en % sous les barres, ventes par vendeur, tendance et clic vers le détail.
   - Écrans : 001 et 040 Tableaux de bord, 075 Bonjour.
3. **Le paiement des charges et des achats** (n° 4 et 12) : marque de paiement, « Payée par », « À rembourser », liste commune « À payer » et règlement de plusieurs lignes.
   - Écrans : 080 Charges, 002 et 041 Charges du magasin, 087 Achats et dépenses, nouvel écran « Mes notes de frais ».
4. **Le contrôle du doublon d'une facture d'achat** (n° 2) : refus, confirmation et avertissement croisé avec les charges.
   - Écrans : 073 Nouvelle facture d'achat, fenêtre de 080 Charges.
5. **Les formules d'arrondi acceptées et « Essayer le barème »** (n° 18), après décision de l'éditeur.
   - Écrans : 026 et 064 Prix de vente.
6. **La carte d'arrivée d'une notification, 8 secondes, avec sa barre de temps et « Voir »** (n° 29), après décision de l'éditeur.
   - Écrans : tous (cloche du haut).
7. **La clôture de l'exercice en 6 étapes** (n° 8).
   - Écrans : 119 Contrôles et 120 Conseil et IS du dossier.
8. **Le bouton « Fermer ma caisse » grisé avec sa bulle** (n° 17), après décision de l'éditeur.
   - Écrans : 036 Ma caisse.
9. **Le crédit de TVA comme somme à encaisser et le tableau mois par mois** (n° 3).
   - Écrans : 082 Trésorerie.
10. **Les noms longs coupés par « … » avec leur bulle** (n° 16).
    - Écrans : graphiques de 001, 040 et 075.
11. **Les dividendes par associé (2777, IFU) et le dirigeant non salarié** (n° 9).
    - Écrans : 085 Associés et dividendes, 084 Rémunérations.
12. **Les barres empilées du chiffre d'affaires par établissement** (n° 22).
    - Écrans : 075 Bonjour.
13. **Les mentions « (heure d'été) » et « (heure d'hiver) » dans le journal** (n° 32).
    - Écrans : 102 Journal d'audit.
