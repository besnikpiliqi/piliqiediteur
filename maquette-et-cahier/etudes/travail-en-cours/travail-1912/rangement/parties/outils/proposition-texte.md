## 4. Un écran dans le fichier de sa partie

Chaque fichier de partie a deux moitiés : ses règles, puis ses écrans. Un écran y est un code de la maquette (un écran de galerie) ; ses pages sont ses états ; une fenêtre qui s’ouvre sur lui et la page qui suit un geste sans quitter la partie restent sous lui. Pour chaque écran :

- la ligne de titre : code, nom, partie du menu ou onglet qui l’ouvre ;
- « Pages » : chaque page (ses quatre images vont avec elle), copies rattachées entre parenthèses ;
- « Sur place » : chaque geste qui ne change que l’affichage (filtre, onglet, tri, « Afficher N de plus », menu « ⋯ », fenêtre), avec ce qu’il montre ;
- « Suites dans la partie » : chaque bouton qui mène à un autre écran de la même partie, avec la page visée ;
- « Vers une autre partie » : le bouton, l’écran visé et le fichier de sa partie ;
- « Hors » : bouton désactivé dans le dessin, écran à dessiner, ou dessiné ailleurs sans lien.

Le menu et l’en-tête (recherche Ctrl K, cloche, menu du compte) ne se répètent pas : ils s’écrivent une fois par espace dans `commun/ecrans-et-gestes.md`, avec les menus de référence.

Exemple, `cabinet/suivi-des-pieces.md`, onglet « Pièces » d’un dossier (données de `boutons-par-ecran.tsv`) :

> **R16.3 · Pièces** — onglet « Pièces » d’un dossier.
> - Pages : `images-module-16/R16.3-pieces-tenue-par-mon-cabinet`, `-tenue-dans-piliqi`, `-assistante`, `-sans-signataire` ; et ses fenêtres et suites `N16.3-…` (9 pages : choix de l’écriture ou de l’opération bancaire, avant et après ; pièce classée sans écriture, avant et après ; pièce rejetée ; frais importés en charge ; liste après la validation du lot).
> - Sur place : « À traiter », « Comptabilisées », « Rejetées », « Classées », « Toutes » filtrent la liste ; « Joindre à une écriture », « Joindre à une opération bancaire », « Classer sans écriture » ouvrent leur fenêtre N16.3 sur la pièce ; dans la fenêtre, « Annuler » la ferme (R16.3) et le bouton qui confirme montre la liste après le geste (N16.3).
> - Suites dans la partie : « Rejeter » → N16.3, pièce rejetée (filtre « Rejetées ») ; « Importer en charge » → N16.3, frais importés en charge ; « Valider les 12 propositions prêtes » → N16.3, liste après la validation du lot.
> - Vers une autre partie : « Valider l’écriture » → N16.6, fiche d’une écriture (`cabinet/ecritures-et-comptes.md`) ; « Rapprocher aussi l’opération bancaire » → R16.4, banque (`cabinet/banque.md`) ; « Poser une question » → N15.2, nouvelle demande au client (`cabinet/echanges.md`) ; onglets du dossier : Synthèse → R16.1 (`cabinet/synthese.md`), Fiche → R16.2 (`cabinet/dossiers.md`), Ventes et achats → R14.1 (`cabinet/ventes-et-achats.md`), Charges → R14.2 et TVA → R17.1 (`cabinet/charges-et-tva.md`), Banque → R16.4, Écritures → R16.5 et Comptes → R16.6, Contrôles → R17.2, Paie et DSN → R18.2, Conseil et IS → R18.1, Mission → R17.4, Échanges → R15.1, chacun dans le fichier de sa partie.
> - Hors : aucun.

Sur la page « tenue dans PILIQI », la maquette cliquable n’a pas relié les onglets du dossier (geste d’affichage, aucune page pour cet état) : le fichier les écrit une fois, avec l’écran visé, pour tous les états.

Taille (estimée sur `boutons-par-ecran.tsv`) : les règles et les écrans d’une même partie dépassent 40 000 caractères dans 11 fichiers (`societe/charges`, `commun/ecrans-et-gestes`, `etablissement/factures-d-achat`, `etablissement/livre-de-police`, `societe/abonnement`, `etablissement/factures`, `societe/parametres-fiscaux`, `societe/tableau-de-bord`, `etablissement/produits`, `societe/etablissements`, `etablissement/tableau-de-bord`). Leurs écrans vont alors dans un second fichier, `<partie>-ecrans.md`, qui se partage encore par groupe d’écrans s’il dépasse lui-même 40 000 caractères (`societe/charges`, environ 47 000).

## 5. Cas difficiles

1. **Une fonction montrée dans plusieurs espaces.** Ses règles et ses écrans vont dans le fichier de l’espace qui tient sa donnée, celui de son premier lot ; les autres menus nomment ce fichier.
   - « Fournisseurs » du panneau : `societe/fournisseurs` (16 écrans).
   - « Charges de l’établissement », « Mes notes de frais », véhicules du profil : `societe/charges` (38 écrans).
   - « Les caisses » de la société : `etablissement/caisses-et-clotures` (4 écrans).
   - « Télécharger les documents » des quatre espaces : `etablissement/telecharger-les-documents` (30 écrans, règles de `emails-audit-fichiers` 55-76, L28).
   - « Données personnelles » et « Abonnement » du panneau et du cabinet : `societe/donnees-personnelles`, `societe/abonnement`.
   - « Coordonnées » du panneau : `societe/etablissements`.
   - « Veille et mises à jour » : `commun/versions-des-regles-fiscales` (même écran partout).
2. **La vue de l’expert-comptable déclaré** (115 écrans). Ses entrées propres (Bonjour, Ventes et achats, Échanges, Pièces, Justificatifs, La société : 39 écrans) vont dans `societe/expert-comptable-declare`. Ses 76 autres écrans vont dans la partie de leur fonction (Charges 15, TVA et CA3 15, Associés 8, Banque 6, écritures 6, Rémunérations 4, Impôts 2, Contrôles 1, profil 13, téléchargement 3, cadre 3) : c’est le même écran, vu par un autre compte.
3. **Le côté client du cabinet.** Le sous-menu « Cabinet comptable » de la société (Messages, Documents, Déclarations, Paie, Juridique, Mission et honoraires, Le dossier vu par le cabinet, Liaison et partage) a 145 écrans, avec l’invitation du cabinet, dans `societe/mon-cabinet`. Les règles de la paie, du juridique et de la mission restent dans `cabinet/paie-et-dsn`, `cabinet/juridique`, `cabinet/mission` ; `mon-cabinet` y renvoie.
4. **« Charges et TVA » du cabinet** a 50 écrans mais aucune ligne de règle propre : ses règles sont celles des charges et de la TVA de la société (`societe/charges`, `societe/tva`, `societe/declaration-ca3`, qui porte déjà le lot L60 « TVA du dossier »). Le fichier tient ses écrans et ses renvois.
5. **Règles qui servent plusieurs parties d’un même espace.**
   - Le calcul des ventes (`prix-et-tva`) sert la caisse, les devis, les factures et les avoirs : `etablissement/calcul-des-ventes`, partie sans écran ni menu, à laquelle les parties de vente renvoient.
   - De même `etablissement/ventes-hors-de-france` (`territoires` 46 et suivantes).
   - Le reste de `prix-et-tva` (centimes, calcul unique) va dans `commun/calculs`.
6. **Listes de lectures permises** (`isolation-*`) : chaque ligne concerne une partie, mais la liste se relit à chaque requête qui contourne une portée. Elles restent communes, entières.
7. **Effacements** : la liste fermée des effacements reste une seule liste, dans `commun/conservation` ; une partie ne crée pas d’effacement hors de cette liste.
8. **Pages des dossiers de copies sans originale** (80) : `1b` (18), `1d` (50, dont les menus REF et NC1 à NC3) et `26b` (12) sont gardées comme écrans et marquées. Les versions `2c` et `2d` de même nom gardent `2d` ; les 44 pages `-v2` de `2b` se rattachent à leur originale de `images-module-2`.
9. **Écrans à dessiner** : `etablissement/restauration`, `site-public/presentation` et `site-public/demonstration` ont des règles mais aucun écran dans la maquette.

## 6. Points à soumettre à l’éditeur

Pour chaque point, l’option a est la recommandation.

1. **Noms de l’espace du cabinet** (« Dossiers, Suivi des pièces, Ventes et achats, Charges et TVA, Paie et DSN, Juridique, Clôture, Échanges, Équipe, Honoraires »).
   - a) Correspondance avec le menu et les onglets :
     - Dossiers = Dossiers, Portefeuille, Nouveau dossier et l’onglet Fiche ;
     - Suivi des pièces = l’onglet « Pièces » ; la vue « Suivi des pièces » de « Ventes et achats » reste dans Ventes et achats, dont elle est une vue (`cabinet-hors-des-etablissements` 23) ;
     - Charges et TVA = les onglets Charges et TVA ;
     - Clôture, qui n’a pas d’onglet = les écrans de clôture, FEC, liasse et livrables, pris des onglets Contrôles, Écritures, Synthèse et Mission ;
     - Équipe = Membres et équipes ;
     - Honoraires = Honoraires à facturer et Mon temps ;
     - en plus : Synthèse, Banque, Écritures et comptes, Contrôles et révision, Conseil et IS, Mission, Échéancier, Accueil, Identité, Vérification, Journaux d’audit, Méthodes du cabinet.
   - b) Suivi des pièces prend aussi la vue « Suivi des pièces » de Ventes et achats.
2. **Fonction montrée dans plusieurs espaces** (cas 1).
   - a) Un fichier, dans l’espace qui tient la donnée.
   - b) Un fichier par espace qui la montre.
3. **Expert-comptable déclaré** (cas 2).
   - a) Ses écrans d’une fonction de la société vont dans la partie de cette fonction.
   - b) Tous ses écrans vont dans `societe/expert-comptable-declare`.
4. **Côté client du cabinet** (cas 3).
   - a) `societe/mon-cabinet`, avec renvois aux règles du cabinet.
   - b) Ses écrans vont dans les parties du cabinet (Paie avec `cabinet/paie-et-dsn`…).
5. **Fichiers communs.**
   - a) Les 13 du tableau 3, dont `vitesse-et-tables-de-totaux` et `demandes-repetees`, qui valent pour chaque lot.
   - b) Les sections par module de `vitesse-et-tables-de-totaux` vont dans la partie de leur module.
6. **Parties sans entrée de menu** (calcul des ventes, ventes hors de France, restauration, transmission de la propriété, formules et fonctions).
   - a) Ce sont des parties.
   - b) Chacune se fond dans la partie du menu qui l’ouvre (restauration dans la caisse, transmission dans les comptes, formules dans l’abonnement).
7. **Limite de 40 000 caractères.**
   - a) Une partie trop grosse se partage :
     - `societe/abonnement` (41 571 caractères) en « abonnement et factures de PILIQI » et « paiement, impayé, suspension, résiliation, réactivation » ;
     - `societe/parametres-fiscaux` (40 754 caractères) en « régime et exigibilité de la TVA » (`tva-exigible-et-regimes`) et « territoires et réglages communs » (`territoires` 15-45, `societe-et-etablissements`) ;
     - les écrans d’une partie qui ne tiennent pas avec ses règles vont dans `<partie>-ecrans.md`.
   - b) Un dossier par partie (`regles.md`, `ecrans.md`).
8. **Pages hors du compte.**
   - a) Les 83 pages retirées de leur galerie (68 de la partie 22, API refusée ; 10 de la partie 23 ; 5 de la partie 19, transferts entre établissements) ne se rangent pas.
   - b) Elles se rangent marquées « retirée ».
9. **Pages sans originale et versions** (cas 8).
   - a) Elles restent comme dit au cas 8.
   - b) L’éditeur désigne pour chaque `-v2` de `2b` la version acceptée.
10. **Écrans de refus et d’erreur.**
    - a) La page de refus propre à un écran (« page introuvable hors de l’équipe ») reste avec son écran.
    - b) Toutes les pages de refus vont dans `commun/ecrans-et-gestes`.
11. **En-têtes des fichiers actuels** (624 lignes : `paths`, introductions, « X est dans Y »).
    - a) Ils disparaissent ; chaque nouveau fichier a ses `paths` et une ligne qui dit sa partie, ses lots et ses écrans.
    - b) Ils se gardent en renvois.
12. **Lots qui servent plusieurs parties** (L04, L21, L48…).
    - a) Chaque lot nomme le fichier de sa partie principale et les autres fichiers qu’il applique (tableau 4.2 du plan).
    - b) Un lot qui touche deux parties se coupe en deux.
13. **Écran accepté sans page retrouvée** : 078 « Stock et occasions · Dépôt-vente » (route `{"v":"fin","t":"stock","x":"dep"}`).
    - a) Il se range dans `societe/stock-et-occasions`, à dessiner avant son lot (L78).
    - b) L’éditeur indique la page de la maquette en cours qui le remplace.
