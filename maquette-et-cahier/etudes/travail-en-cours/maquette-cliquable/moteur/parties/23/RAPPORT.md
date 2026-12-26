# Rapport — partie 23 « Paiement en ligne » : reprise du 20/12/2026 (politique Autre exemple)

## 1. Durée

Début 02:44:42 UTC, fin 02:50:11 UTC : **5 min 29 s** (heure du mur, `date -u`) ; la partie 24 a été traitée juste avant, avec un petit retour dessus à 02:47. Méthode : copie de `decisions.json` en `outils/decisions.avant-reprise.json` (le fichier d'`essai-23/amorcer.py` n'a pas été relancé), script `outils/reprise.py` (repart de la copie, réécrit `decisions.json`), `construire.py`, `verifier.py`, contrôle des pixels, parcours cliqué `outils/parcours-reprise.js`.

## 2. Avant → après

| | Avant | Après |
|---|---|---|
| `verifier.py 23` | **5 erreurs** (« Fermer »/« Annuler » vers `N23.7-page-introuvable`) | **OK** (2 418 éléments, 0 « à décider », 80/80 depuis l'index) |
| Liens | 343 (330 + 13 « Autre exemple », dont 5 vers la page d'erreur d'un autre compte) | **352**, dont **9 « Autre exemple »** |
| « Hors » (autre partie) | 1 697 | 1 737 |
| « À dessiner » | **92 boutons, 27 écrans** | **43 boutons, 15 écrans** |
| dont « manque pour le code » | non classé | **13 boutons, 2 écrans** |
| dont « manque pour la maquette seulement » | non classé | 30 boutons, 13 écrans |
| « Au plus proche » | — | 30 |
| Affichage / sans effet | 279 / 7 | 279 / 7 |
| Pages atteignables depuis « Commencer » (`N23.8-compte-de-la-societe-non-branche`) | 33 / 79 (dont la page d'erreur, atteinte par les 5 liens fautifs) | **32 / 79** |

Éléments : 1 724 mécaniques (1 de moins : l'entrée de menu « PA Paris 11e · Oberkampf » passée « hors »), 381 par règle, 313 par élément (avant : 410 et 283).

## 3. Les 5 liens vers la page d'erreur

| Page | Bouton | Page choisie | Pourquoi |
|---|---|---|---|
| E23.2-modele-relance-payer-en-ligne #38, #40 | Fermer | E23.3-facture-relancer-lien | l'aperçu du message de relance s'ouvre depuis la fenêtre « Relancer » |
| E23.8-rembourser-paiement-en-ligne #36 (Fermer), #38 (Annuler) | | E23.1-fiche-facture-remboursement-a-noter | la fiche de l'avoir (AV-MTR-2027-000033) sous la fenêtre n'est dessinée dans aucune page de la partie ; la fenêtre « Rembourser » s'ouvre aussi depuis cette fiche de facture : état le plus proche |
| E23.8-rembourser-prerempli-depuis-la-facture #33 | Fermer | E23.1-fiche-facture-remboursement-a-noter | la fenêtre préremplie s'ouvre depuis « Noter le remboursement » de cette fiche (comme son « Annuler », déjà là) |

## 4. Ce qui a été relié ou reclassé (49 boutons sur 92, plus les 5 ci-dessus)

- « Fiche d'un ticket de caisse » (13 numéros TK-MTR-…) → hors, partie 06 : `06:F6.10-fiche-ticket-sans-bouton-avoir` pour S. Haddad, `06:E6.3-fiche-ticket-transformer-et-reimprimer` pour H. Perrin (même compte).
- « Lire l'annonce » / « Lire l'avis » (4) → hors, partie 21 (mêmes cibles que la partie 24).
- « Ouvrir » : Données personnelles → `21:N21.1-donnees-personnelles-demandes-ouvertes` ; Plateforme agréée → `09:N9.1-plateforme-connectee` ; relevé arrêté du dossier (cabinet) → `13:N13.4-comptabilite-tenue-par-le-cabinet-banque` ; ligne « Banque » de l'administrateur → `E23.7-banque-versements-du-prestataire` (**Autre exemple** : S. Haddad) ; « Mobile Express · Vincennes » (N23.8) → `N23.12-compte-d-un-etablissement` (autre établissement du même compte, état identique, « au plus proche »).
- « Affecter » d'un versement du compte Stripe de la société (3) → fenêtre `E23.7-affecter-versement-du-prestataire-choix` (même fenêtre, autre versement, « au plus proche »).
- « Fermer » (000415) et « Annuler » (000391, fenêtre « Relancer ») : jamais « à dessiner », reliés à la page la plus proche (comme leurs jumeaux).
- Entrées de menu (règle 7, même compte seulement) passées de « à dessiner » à « hors » avec la page d'un autre compte d'une autre partie : « Paiements » (13) → `06:E6.5-paiements-modes-et-cloture` ; « Tableau de bord » et « MO MOBILE EXPRESS » de l'administrateur → `11:F11.4-graphiques-et-tva-d-un-administrateur` ; « PA Paris 11e · Oberkampf » → `11:E11.1-tableau-de-bord-du-proprietaire`.

## 5. Écrans encore « à dessiner » (15 écrans, 43 boutons)

**C** = manque pour le code (aucune règle ni aucun écran ne dit ce que fait le geste) ; **M** = manque pour la maquette seulement.

| # | Écran à dessiner | Boutons | Pages | Classe |
|---|---|---|---|---|
| 1 | E-mail « Reçu de paiement » d'une facture payée en ligne (aperçu du message envoyé) | 12 | E23.1-fiche-facture-* (section « Envois ») | **C** : documents-de-vente.md l. 106 ne décrit que le PDF du reçu ; le texte de l'e-mail n'est dans aucune règle |
| 2 | Fiche de la facture avec le lien retiré (état « Retiré ») | 3 | E23.1-fiche-facture-fenetre-lien-cree, …nouveau-lien, …paiement-en-attente | M (integrations-et-paiement-en-ligne.md l. 36) |
| 3 | Fiche de la facture …000391 après la relance (ligne « Envois ») | 1 | E23.3-facture-relancer-lien | M |
| 4 | Banque de la société après l'affectation d'un versement de Stripe | 2 | E23.7-affecter-versement-du-prestataire-* | M (integrations-et-paiement-en-ligne.md l. 48 et 66) |
| 5 | Fiche de la facture …000388 avec trop-perçu (rembourser chez Stripe ou garder en crédit) | 2 | E23.9-a-faire-etablissement-* | M (integrations-et-paiement-en-ligne.md l. 43 ; paiements-et-avoirs.md l. 63) |
| 6 | Chiffres détaillés d'un graphique du tableau de bord | 7 | cartes « À faire » | M (tableau-de-bord.md l. 79) |
| 7 | Confirmation « Vérifié après appel » | 2 | idem | M (catalogue.md l. 105) |
| 8 | Annulation de la nomination d'un administrateur | 2 | idem | M (comptes-et-equipe.md l. 43) |
| 9 | Nomination d'un administrateur gardée | 2 | idem | M |
| 10 | Création de la démonstration | 2 | idem | M (la carte est retirée par `26:F26.17`) |
| 11 | Compte Stripe propre d'un établissement à l'état « Coupé » ou « En erreur » (modèle de N23.12) | 4 | N23.5-integrations-proprietaire, N23.8-compte-de-la-societe-branche, N23.8-fenetre-couper-… | M (integrations-et-paiement-en-ligne.md l. 27 et 28) |
| 12 | Compte Stripe de la société à l'état « Coupé » (après « Couper ») | 1 | N23.8-fenetre-couper-le-compte-de-la-societe | M |
| 13 | Fenêtre « Couper le compte » d'un compte propre d'établissement | 1 | N23.12-compte-d-un-etablissement | M (celle de N23.8 est celle de la société, texte différent) |
| 14 | Fiche de la facture …000394 après la contre-passation faite à la main | 1 | N23.13-contre-passer-un-paiement-en-ligne-fenetre | M (paiements-et-avoirs.md l. 55) |
| 15 | Notice « En savoir plus sur ces traceurs » de Stripe | 1 | N23.3-page-publique-a-payer | **C** : ni règle ni écran sur la destination du lien |

Les états d'arrivée d'un bouton de confirmation (« Retiré », « Coupé », « après la relance », « après l'affectation », « après la contre-passation ») sont gardés « à dessiner » parce qu'aucune page, pour aucun compte, ne montre cet état ; relier à la page d'avant aurait menti.

## 6. Contradictions vues entre pages

1. Les fenêtres « Rembourser » ne s'ouvrent pas depuis la même page : E23.8-rembourser-paiement-en-ligne depuis la fiche d'un avoir (AV-MTR-2027-000033, client comptoir, ticket TK-MTR-2027-007556) que la partie ne dessine pas ; la version préremplie depuis la fiche de la facture …000394.
2. E23.9 « À faire » : la carte « trop-perçu » parle de la facture …000388 ; aucune page de la partie ne montre cette facture (la seule fiche « remboursement à noter » est la …000394).
3. N23.8-compte-de-la-societe-non-branche liste Créteil · Soleil « Son propre compte · Coupé » alors que `N23.5-integrations-proprietaire` y ajoute « 0 paiement pas encore versé » : cohérent, mais aucun écran du compte coupé d'un établissement côté société.
4. Les cartes « À faire » de E23.9 et E23.10 reprennent des cartes d'autres parties (nomination, démonstration, annonce, avis) dont les résultats sont dessinés ailleurs ou nulle part ; la carte « Ma démonstration » est retirée par `26:F26.17` mais encore dessinée ici.

## 7. Contrôle visuel et parcours

Pixels : `N23.8-compte-de-la-societe-non-branche` et `N23.8-fenetre-brancher-le-compte-de-la-societe`, 390 et 1280 px, clair et sombre : 8 paires, 5 identiques, 3 différentes : en-tête (35 px, écart max 3), et la teinte du bouton principal passé en lien (« Connecter votre compte Stripe », « Continuer vers Stripe » : 7 900 à 10 900 px, écart de couleur max 47/765, bouton un peu plus clair dans la page construite). Défaut du moteur (style d'un `a.bouton--principal` face au `button` d'origine), pas des décisions. Parcours Playwright (`outils/parcours-reprise.js`, sous `flock`), 1280 et 390 px, sans erreur de script ni défilement horizontal : Commencer → « Connecter votre compte Stripe » → fenêtre → « Annuler » → retour ; de nouveau → « Continuer vers Stripe » → double authentification → « Confirmer » → « Retour de Stripe : confirmer le compte » → « Ce n'est pas le bon compte » → retour à la page ; puis `E23.2-modele-relance-payer-en-ligne` → « Fermer » → fenêtre « Relancer ». 18 étapes OK.

## 8. Vérificateur

`python3 -I verifier.py 23` → **RÉSULTAT : OK**, 2 418 éléments contrôlés, 0 « à décider », 80/80 pages atteignables depuis `index.html`, 32/79 depuis « Commencer » par les seuls liens.

## 9. Ce qui m'a gêné dans le moteur et la politique

- Même remarques que pour la partie 24 : `au_plus_proche` sur une décision `page` non documenté hors « Fermer » et sans marque visible ; `construire.py` s'arrête sur les erreurs de décisions sans reconstruire ; pas de marque pour « état d'arrivée non dessiné ».
- Les pages d'état (compte coupé, erreur, retours de Stripe refusés, pages publiques) ne s'atteignent que par l'index : pas de bouton du dessin n'y mène.
- Écart de teinte du bouton principal devenu lien (voir 7).

## 10. Fichiers (dans `parties/23/`)

`decisions.json`, `outils/decisions.avant-reprise.json`, `outils/reprise.py`, `outils/parcours-reprise.js`, `outils/etat.py` et petits outils de recherche (`ctx.py`, `texte.py`, `fen.py`, `chercher.py`, `ch.py`), `sortie/`, `ecrans-a-dessiner.json`, `liens-entre-parties.json`, `controle/*.png`.

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.
