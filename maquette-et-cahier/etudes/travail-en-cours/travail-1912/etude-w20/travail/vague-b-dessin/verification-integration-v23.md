# Vérification indépendante de l'intégration de la vague B, version 23

Verdict : **pas ok**, pour un seul bloquant : la porte de la vague B n'est pas à 0 (section G à 23). Rien n'est à corriger
dans la maquette cliquable ni dans les listes de publication et de commit. Rien n'a été corrigé, commité ni publié par
cette vérification. Essais, scripts et captures : `scratchpad/verif-v23/`.

## Bloquant

1. **Porte à 23, code de sortie 1.** Relancée : A, B, C, D, E et F à 0, « Reste à dessiner » à 0, G à 23 ; sha256
   36e6954ce06626e7a349bd02479cd1b2bec9c1b499d45bbedf7552f9f007885c, inchangé.
   - Les 23 lignes de G sont toutes « WB-liens : … » ; aucune ne signale un lien du moteur vers la page retirée.
   - La porte inscrit dans G chaque entrée de `lots/WB-liens.json` (lignes 1543 et 1548) sans lire si le lien est posé : les 5
     liens posés y figurent aussi. Sa section B exige ces entrées. G ne peut donc pas descendre à 0 par un travail sur le
     moteur.
   - Correction : une décision du coordinateur, accepter G à 23 (chaque cible est contrôlée au point 4) ou faire évoluer la
     porte, à laquelle ni l'intégration ni cette vérification n'ont le droit de toucher.

## Points vérifiés

1. **Porte** : voir le bloquant.
2. **`controle-restauration.py`**, relancé : 13 035 entrées contrôlées, 0 écart, code 0.
3. **Essais.**
   - Relancés sur l'assemblage actuel : `essai-tout.js` code 0, « erreurs aucune » ; `essai-menu.js` code 0, « erreurs JS 0 »,
     avec 8 clics expirés sur les 8 mêmes pages qu'en version 22. `essai-menu.js` a tourné sur une copie dont seul le dossier
     des captures change.
   - Sorties de `essai-v23/` : toutes à 0 erreur. Le critère de date n'est tenu que par les essais des liens dans le voile
     (21 h 16 à 21 h 24). `tout`, `menu`, `fenetres`, `gestes` et `entete` (20 h 50 à 21 h 02) datent d'avant l'assemblage de
     21 h 15.
   - Écart entre les deux assemblages, relu après décompression : un seul bouton d'une seule page (« Revenir au modèle » de
     `24:C12-autorisations-hors-abonnement`). `fenetres`, `gestes` et `entete` n'ont pas été relancés.
4. **Liens**, relus dans `publie-tout` décompressé, sans passer par le relevé de l'intégration.
   - 36 parties, 3 711 pages, comme au manifeste. 0 occurrence de la page retirée ni de ses 4 images ; elle est aussi absente du
     manifeste et de la maquette.
   - 132 235 liens « .html » : aucun ne vise une page absente. Seul `index.html`, le lien « Index de la partie » du pied de
     chaque page, n'est pas une page du manifeste ; la page d'entrée le traite.
   - Les 23 entrées de `WB-liens.json` : 5 portées par un bouton de leur page de départ, qui mène à la bonne cible ; les 18
     autres sont des écrans d'état, tous au manifeste et dans « Tous les écrans ». Les boutons des 17 pages de départ ont été
     lus : aucun n'a le sens de l'écran visé en menant ailleurs. « Joindre la pièce » de la fiche d'achat garde sa cible : le
     refus faute de place est un autre état.
   - Liens changés depuis la version 22 (relevé de l'intégration, contenu et menus, relu) : aucun lien faux.
5. **Publication.** Empreintes recalculées contre l'état publié : 15 fichiers servis changent, les 15 de
   `a-publier-v23.json`. Moitié 1 : 8 fichiers, 15,7 Mo ; moitié 2 : 8 fichiers, 14,2 Mo ; ni doublon ni oubli. `index.html`
   est en plus dans la moitié 2, identique à `page.html`.
6. **Commit.** `git status` (fichiers suivis) : un seul fichier modifié, `maquette-et-cahier/en-cours/images-module-24/index.html`,
   le seul de `a-commiter-integration.txt`. Le changement n'ajoute que des lignes (193) ; ses 80 liens et images existent.
   Aucun fichier interdit.

## Parcours en navigateur

44 parcours joués (30, puis 12, puis 2), sur `essai.html` et sur `index.html`, depuis « Qui regarde », 0 erreur JavaScript.
39 vont à leur bout ; 2 d'entre eux avaient cliqué un bouton au libellé voisin et ont été rejoués sur le bon. Un seul geste répond
« Cet écran n'est pas encore dessiné » : l'onglet « Factures de PILIQI » de l'administratrice (non bloquant 8). Les 5 autres
parcours cherchaient une entrée ou un bouton que l'écran n'a pas, sans lien faux :
« Abonnement » au menu de l'administrateur d'une sélection, « Ouvrir » dans la liste des sociétés, « Commandes » au menu du
propriétaire et du responsable à Montreuil, un lien vers l'écran du virement dans « Régler maintenant ».

- Propriétaire : « Abonnement » (255,00 € HT, huit fonctions, plafond de 79 €, place des documents) ; « Changer vos fonctions et
  vos options » ouvre la fenêtre, « Enregistrer » mène à la baisse à venir, « Annuler » à l'abonnement ; passer à l'année, moyen
  de paiement, résilier.
- Factures de PILIQI : reste dû de 282,00 € et « Régler maintenant » (282,00 €, carte, prélèvement ou virement) ; les deux
  premières lignes, avoir d'une commission (−0,22 € TTC) et commissions de novembre 2027 (12,54 € TTC, « Payée »), ouvrent chacune
  leur propre PDF.
- Administratrice : même abonnement en lecture, « Seul le propriétaire change les fonctions et les options ».
- Éditeur : « Abonnements », onglet « Commissions » (novembre 2027, 82 paiements, 18,04 €), « Voir la liste », avoir d'une commission
  remboursée, « À traiter » des commissions ; fiche d'une société, onglet « Abonnement » (forfait et fonctions, plafond atteint) ;
  écrire un forfait propre.
- Place des documents : pièce refusée dans un établissement (message en rouge, rien ne s'efface) et dans l'espace de la société ;
  « Ajouter « Stockage » » mène à la page « Abonnement » au-delà de la place, ou à 80 % depuis « À faire ».
- E-mails : « votre facture » s'ouvre ; ceux de la place à 80 % et de la place pleine mènent par leur bouton à la bonne page.
- « Proposer depuis le stock bas », depuis « Nouvelle commande » : la proposition s'ouvre, jamais la page retirée.

## Non bloquants

1. `fenetres`, `gestes` et `entete` ont tourné avant le dernier assemblage (un seul bouton de C12 diffère).
2. 29 des 42 écrans nouveaux ne s'atteignent que par « Tous les écrans » (déclaré par l'intégration).
3. 20 boutons « à dessiner » et 2 « sans cible » de plus qu'en version 22 (déclarés par l'intégration).
4. `a-publier-v23.json` ne contient pas `index.html`, que porte la moitié 2 : publier par les deux moitiés.
5. `index.html` ne déclare pas son encodage : servi tel quel en local, les accents de la barre « Qui regarde » et des titres
   s'affichent mal ; `essai.html`, qui le déclare, est juste. L'assembleur est le même qu'en version 22. À regarder en ligne.
6. `05:N5.13-proposer-depuis-le-stock-bas` garde des cibles étranges, déjà là en version 22 : « Ajouter à la commande » mène au code-barres,
   « Enregistrer le brouillon » à un inventaire, « Annuler » (page) à la fiche d'un article.
7. `24:N24.11-premieres-etapes-micro-entrepreneur` : « Enregistrer » mène aux premières étapes d'une autre société, marqué « Autre
   exemple ».
8. Sur « Abonnement » de l'administratrice, l'onglet « Factures de PILIQI » répond « Cet écran n'est pas encore dessiné » ; ce lien
   n'est pas au relevé des changements depuis la version 22.
9. La liste des sociétés de l'éditeur n'a aucun lien vers une fiche : la fiche et son onglet « Abonnement » s'ouvrent par
   « Tous les écrans ».
10. `plan-parties/CONSIGNES.md` (20 h 56) et la note de reprise (21 h 02) ont changé pendant l'intégration ; aucun script de
    `integration/` n'écrit dans ces dossiers.
