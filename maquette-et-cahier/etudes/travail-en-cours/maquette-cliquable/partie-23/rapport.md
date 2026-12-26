# Rapport · maquette cliquable d'essai · partie 23 (paiement d'une facture par un lien Stripe)

## 1. Durée

- Début : `Sat Dec 19 22:08:04 UTC 2026`
- Fin : `Sat Dec 19 22:34:49 UTC 2026` (relevée en fin de rédaction du rapport, après les corrections demandées par la relecture)
- Durée : environ 27 minutes d'agent, dont environ 7 minutes de relecture critique et de corrections. Répartition mesurée : lecture et inventaire des 89 pages, des LISEZMOI W7/W8/W9 et de la galerie, environ 10 min (22:08 à 22:18) ; écriture de l'outil de conversion et des règles de liens, 1ʳᵉ conversion des 79 pages à 22:18 ; corrections, index, vérificateur et comparaison au pixel près de toutes les pages, environ 8 min ; rapport, environ 3 min.

## 2. Ce qui a été fait

Dossier : `/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23/` (point d'entrée `index.html`, contrôle `verifier.py`). Les outils de fabrication (non livrés dans le dossier) sont dans `/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/outils/` (`build.py`, `index_build.py`, `shots.js`, `cmp.py`).

**Pages : 79, pas 89.** Le dossier `images-module-23` compte 89 pages dessinées (hors `depart-*` et galerie). Dix sont les « Pages retirées » du lot W7 (« restent dans le dossier, ne se suivent plus et ne se redessinent pas ») et ne figurent plus dans la galerie (qui annonce 79 pages) : `N23.1-compte-poste-reconnu`, `N23.1-compte-societe-suspendue`, `N23.1-versements`, `N23.2-notifications`, `N23.2-notifications-vide`, `N23.6-fenetre-brancher-le-compte`, `N23.6-fenetre-brancher-titulaire-refuse`, `N23.6-fenetre-changer-le-secret`, `N23.6-fenetre-couper-le-compte`, `N23.6-fenetre-double-authentification`. Elles ne sont pas copiées et aucun lien n'y mène. Sur les 79 pages copiées : 35 sont des pages à part (`images-module-1d/images-module-23-…`, qui remplacent l'original), 44 sont les originales. 26 écrans (codes E23.1, E23.2, E23.3, E23.6, E23.7, E23.8, E23.9, E23.10, E23.11, F23.1, R23.1, R23.2, N23.1, N23.3, N23.4, N23.5, N23.7, N23.8, N23.9, N23.10, N23.11, N23.12, N23.13, EM23.1, EM23.2, EM23.3).

**Transformation de chaque page.**
- Un `<button>` qui doit mener quelque part devient un `<a href="….html">` (mêmes attributs et classes, plus `essai-b`). Comme la feuille de style de la page vise souvent l'élément `button` (`.fi-bc button`, `.cx-tabs button`…), chaque règle qui contient `button` est recopiée pour `a:where(.essai-b)` (même poids de sélecteur) ; l'apparence reste identique (voir § 6).
- Un `<a href="#">` reçoit le vrai `href`. Les liens qui existaient déjà (`../images-module-23/N23.5-….html`, `N23.12-….html`) sont réécrits vers le dossier de l'essai.
- Les pages ne contiennent aucun JavaScript d'action. Un seul petit script (ouvrir/fermer le menu latéral du bouton hamburger à 390 px, sans lui l'écran n'a aucun menu) ; aucun réseau, aucune base. Les trois `<form>` d'origine (E23.2 relance, E23.3 envoyer, E23.3 relancer) sont devenus des `<div role="form">` pour qu'aucune touche Entrée n'envoie rien.
- La bande « Annotation de maquette » est conservée dans un `<details>` fermé « Notes du dessin » en bas de page. Un bloc de pied de page, dans le flux (il ne recouvre rien), porte le bouton « ← Index de l'essai » et le bloc « Notes du dessin ».
- Le `<title>` des pages est remplacé par le titre de la galerie (voir § 5, contradiction 1).

**Les trois classes d'un geste sans écran de destination dans la partie** (règle appliquée partout) :
- **Lien** : l'écran du résultat est dessiné dans la partie 23.
- **Hors de l'essai** (grisé, `title="Hors de l'essai"`) : le résultat est un écran d'une autre partie de la maquette (Encaisser, Télécharger le PDF, Avoir, Voir le message envoyé, liste des factures, fiche d'un devis, écrans « Banque » ou « Relances » des autres parties, menus, en-tête) ou une page légale. Ce n'est pas un écran manquant de la partie.
- **Écran à dessiner** (contour orange en tirets, `title="Écran à dessiner"`) : le résultat appartient au parcours de la partie 23 mais n'est dessiné nulle part (§ 4).
- **Geste d'affichage** (onglet courant, filtre, tri, pagination, « Copier le lien », « Ajouter une part », bulles, menu hamburger) : aucun écran à prévoir (règle 8) ; laissé sans marque visible, avec un `title`.

**Boutons désactivés dans le dessin.** Un bouton qui est désactivé dans le dessin (`disabled` ou `aria-disabled`) ne devient pas un lien : « Créer le lien » des quatre fenêtres de refus (devis signé hors établissement, compte non connecté, devis, rien à payer) et « Suivant » de la liste des paiements restent sans effet (`title` « Bouton désactivé dans le dessin »). Seule exception, choisie : « Confirmer » de `N23.11-confirmer-le-compte-stripe` et de `…-nom-different` est désactivé (case non cochée) mais reste un lien, sinon le parcours de connexion s'arrête (aucun JavaScript pour cocher la case).

**Sauts de facture (au jugement, listés ici).** La fenêtre d'envoi dessinée est celle de FAC-MTR-2027-000394 ; « Envoyer par e-mail » mène à elle aussi depuis `E23.1-…-lien-devis-signe-hors-etablissement` (facture FAC-…-000415) et depuis `E23.3-facture-relancer-lien` (FAC-…-000391). Sur la page du refus des sept jours, « Lien de paiement » renvoie à la page elle-même (cette page est le résultat du clic).

**Comptes** (menu et en-tête). Le menu et l'en-tête suivent le compte de la page : « Paiement en ligne » mène à `N23.1-compte-vue-du-responsable` depuis H. Perrin et à `N23.1-compte-branche` depuis S. Haddad ; « Intégrations » à la vue administrateur depuis A. Bernard ; « Tableau de bord » à la variante E23.9 du compte. Sauts de compte inévitables, tous en jugement : de l'« À faire » d'un établissement (S. Haddad) vers les fiches de facture qui sont des pages de H. Perrin (`E23.1-fiche-facture-contestation`, `…-remboursement-a-noter`) ; du menu de la société (S. Haddad) vers Montreuil · Croix-de-Chavaux (« Établissements », dont la liste n'est pas dessinée dans la partie).

**Parcours.** « Commencer » mène à `N23.8-compte-de-la-societe-non-branche` : Connecter votre compte Stripe → fenêtre de connexion → « Continuer vers Stripe » → double authentification → retour de Stripe (confirmer) → compte connecté → « Couper le compte » → fenêtre de coupure. La page d'autorisation de Stripe elle-même n'est pas un écran de PILIQI : le lien passe directement de la fenêtre de double authentification à la page de retour `N23.11-confirmer-le-compte-stripe` (ordre choisi : fenêtre de connexion, puis double authentification, puis Stripe ; la note de la page de double authentification dit seulement « redemandée avant d'aller chez Stripe »). Autres parcours : fiche de facture → lien de paiement → fenêtre « Nouveau lien » → lien créé ; fiche → envoyer par e-mail → aperçu → « Payer en ligne » → page publique du lien → traceurs → page de Stripe → retour de Stripe ; « À faire » → paiement contesté / remboursement à noter / compte à reconnecter. Les variantes (états du compte, pages publiques expirée/payée/…, e-mails, cabinet) sont des sous-liens de l'index ; 32 des 79 pages sont atteignables depuis « Commencer » par les seuls liens des pages, les 47 autres seulement depuis l'index (variantes d'état, e-mails, espace du cabinet : aucun bouton ne les ouvre dans le dessin).

## 3. Nombres

Éléments cliquables (`<a>` et `<button>`, menus compris) : **2 362**, tous classés (le vérificateur le contrôle).

| | Menu latéral | En-tête | Contenu des pages (menus exclus) | Total |
|---|---|---|---|---|
| Lien (dont renvoi à la page elle-même) | 228 | 0 | 127 (111 + 16) | 355 |
| Hors de l'essai | 1 188 | 184 | 477 | 1 849 |
| Écran à dessiner | 0 | 0 | 43 | 43 |
| Geste d'affichage (dont 5 boutons désactivés dans le dessin) | 0 | 56 | 59 | 115 |
| Total | 1 416 | 240 | 706 | 2 362 |

Dans le contenu : 561 paires distinctes « page × bouton » (351 hors de l'essai, 103 liens, 16 renvois, 51 gestes d'affichage, 40 écrans à dessiner), le chiffre à comparer aux 10 900 paires « écran + bouton hors menus » de la maquette entière.
- **Liens posés automatiquement (règle sûre : le libellé ou le dessin nomme le résultat)** : 85 éléments du contenu (69 liens + 16 renvois à la page) : « Fermer » / « Annuler » vers la page d'où l'on vient, « Ouvrir Intégrations » et autres liens qui existaient déjà, « Aperçu », « Envoyer par e-mail », « Couper le compte », « Accepter » / « Refuser » des traceurs, « Payer … » de la page publique, etc.
- **Liens posés au jugement** : 42 éléments du contenu et les 228 entrées de menu (menu : toujours un choix de page selon le compte). Un lien « au jugement » est un lien dont le résultat dessiné n'est qu'une approximation (« Envoyer » → fiche à lien ouvert, « Ce n'est pas le bon compte » → compte non connecté, saut de facture de « Envoyer par e-mail »…) ou dont la cible est choisie par le contexte.
- **Écrans à dessiner : 43 éléments, 15 écrans distincts** (§ 4).
- **Hors de l'essai : 477 éléments du contenu** (351 paires distinctes), soit 63 % des paires : l'essentiel du travail à venir d'un lien entre parties.

## 4. Boutons dont l'écran manque (15 écrans à dessiner, 43 boutons)

| Écran à dessiner | Boutons | Page → bouton |
|---|---|---|
| Fiche de la facture avec le lien retiré (section « Paiement en ligne » sans lien, état « Retiré ») | 3 | `E23.1-fiche-facture-fenetre-lien-cree` → « Retirer le lien »; `E23.1-fiche-facture-fenetre-nouveau-lien` → « Retirer le lien »; `E23.1-fiche-facture-paiement-en-attente` → « Retirer le lien » |
| Fiche de la facture FAC-MTR-2027-000415 sans fenêtre (devis signé hors de l’établissement) | 2 | `E23.1-fiche-facture-lien-devis-signe-hors-etablissement` → « Fermer » ×2 |
| Fiche de la facture FAC-MTR-2027-000391 (en retard) sans fenêtre | 2 | `E23.3-facture-relancer-lien` → « Fermer »; `E23.3-facture-relancer-lien` → « Annuler » |
| Fiche de la facture FAC-MTR-2027-000391 après la relance (confirmation, ligne « Envois ») | 1 | `E23.3-facture-relancer-lien` → « Relancer » |
| Banque de la société après l’affectation du versement de Stripe (ligne affectée, « Contre-passer l’affectation ») | 2 | `E23.7-affecter-versement-du-prestataire-attente` → « Affecter »; `E23.7-affecter-versement-du-prestataire-charge` → « Affecter » |
| Fiche de la facture FAC-MTR-2027-000388 avec trop-perçu (à rembourser chez Stripe ou garder en crédit) | 2 | `E23.9-a-faire-etablissement-proprietaire` → « Voir »; `E23.9-a-faire-etablissement-responsable` → « Voir » |
| Onglet « Notifications » du compte Stripe (société / établissement) : aucun écran, l’ancien écran d’établissement N23.2 est retiré (W7) | 9 | `N23.8-compte-de-la-societe-non-branche` → « Notifications »; `N23.8-fenetre-brancher-le-compte-de-la-societe` → « Notifications »; `N23.8-compte-de-la-societe-branche` → « Notifications »; `N23.8-fenetre-couper-le-compte-de-la-societe` → « Notifications »; `N23.8-fenetre-double-authentification` → « Notifications »; `N23.8-compte-de-la-societe-poste-reconnu` → « Notifications »; `N23.11-compte-stripe-refuse` → « Notifications »; `N23.11-connexion-n-a-pas-abouti` → « Notifications »; `N23.12-compte-d-un-etablissement` → « Notifications » |
| Onglet « Versements » du compte Stripe (société / établissement) : aucun écran, l’ancien écran d’établissement N23.1-versements est retiré (W7) | 9 | `N23.8-compte-de-la-societe-non-branche` → « Versements »; `N23.8-fenetre-brancher-le-compte-de-la-societe` → « Versements »; `N23.8-compte-de-la-societe-branche` → « Versements »; `N23.8-fenetre-couper-le-compte-de-la-societe` → « Versements »; `N23.8-fenetre-double-authentification` → « Versements »; `N23.8-compte-de-la-societe-poste-reconnu` → « Versements »; `N23.11-compte-stripe-refuse` → « Versements »; `N23.11-connexion-n-a-pas-abouti` → « Versements »; `N23.12-compte-d-un-etablissement` → « Versements » |
| Compte Stripe propre de Vincennes (état « En erreur »), sur le modèle de N23.12 | 3 | `N23.8-compte-de-la-societe-branche` → « Ouvrir »; `N23.8-fenetre-couper-le-compte-de-la-societe` → « Ouvrir »; `N23.5-integrations-proprietaire` → « Ouvrir » |
| Compte Stripe propre de Créteil · Soleil (état « Coupé »), sur le modèle de N23.12 | 3 | `N23.8-compte-de-la-societe-branche` → « Ouvrir »; `N23.8-fenetre-couper-le-compte-de-la-societe` → « Ouvrir »; `N23.5-integrations-proprietaire` → « Ouvrir » |
| Compte Stripe de la société : état « Coupé » (page N23.8 après « Couper ») | 1 | `N23.8-fenetre-couper-le-compte-de-la-societe` → « Couper » |
| Affecter une opération : versement du compte Stripe de la société (fenêtre, comme E23.7 mais pour le compte de la société) | 3 | `N23.10-banque-versement-du-compte-de-la-societe` → « Affecter » ×3 |
| Fenêtre « Couper le compte » du compte propre d’un établissement (celle de N23.8 est celle de la société) | 1 | `N23.12-compte-d-un-etablissement` → « Couper le compte » |
| Fiche de la facture FAC-MTR-2027-000394 après la contre-passation faite à la main (compte débranché) | 1 | `N23.13-contre-passer-un-paiement-en-ligne-fenetre` → « Contre-passer » |
| Notice « En savoir plus sur ces traceurs » de Stripe (texte ou page) | 1 | `N23.3-page-publique-a-payer` → « En savoir plus sur ces traceurs » |

Remarque : les onglets « Notifications » et « Versements » existent sur les pages N23.8, N23.11 et N23.12 (compte de la société) mais leurs écrans n'existent pas ; les anciens écrans d'établissement qui les portaient (`N23.2-notifications`, `N23.1-versements`) sont retirés par W7 et ne sont pas utilisés comme cibles.

## 5. Contradictions relevées

1. **`<title>` des pages et galerie.** Quatorze pages gardent dans leur `<title>` l'ancien vocabulaire ou un autre titre que la galerie du dossier : p. ex. `N23.1-compte-branche` (page « compte branché », galerie « compte connecté »), `N23.1-compte-non-branche`, `N23.1-compte-coupe-d-office` (« coupé d'office » / « coupé à la fermeture »), `N23.1-compte-en-attente-de-verification` (« en attente de vérification » / « à compléter chez Stripe »), `N23.8-compte-de-la-societe-branche` et `-non-branche`, `N23.8-fenetre-brancher-le-compte-de-la-societe` (« Brancher le compte : fenêtre » / « Connecter votre compte Stripe : fenêtre »), `EM23.3-email-alerte-de-securite-branche`, `N23.11-confirmer-le-compte-stripe-nom-different`, `N23.11-connexion-n-a-pas-abouti`, `N23.12`, `N23.13` (×2), `N23.3-page-du-prestataire` (« Page de paiement de Stripe (fictive) »). Le corps visible de ces pages dit « connecté ». Les copies de l'essai reçoivent le titre de la galerie (qui suit W7).
2. **W7 contre les pages.** La table de W7 écrit que les pages N23.1 (compte connecté, non connecté, coupé, coupé à la fermeture, en erreur, à reconnecter, en attente de vérification, vue du responsable) reçoivent « les onglets Compte, Notifications et Versements au-dessus de la carte ». Aucune de ces pages n'a d'onglet (`Notifications` et `Versements` n'y apparaissent pas) ; les onglets sont seulement sur N23.8, N23.11 et N23.12 et ils mènent à des écrans retirés ou jamais dessinés (voir § 4).
3. **Vocabulaire « branché » ou « compte de paiement en ligne » encore visible** sur des pages qui n'ont pas été redessinées : `E23.9-a-faire-etablissement-proprietaire` (« Compte de paiement en ligne de Mobile Express · Montreuil… à reconnecter », alors que `E23.9-a-faire-societe` dit « Compte Stripe de… »), `E23.11-journal-d-audit-paiement-en-ligne` (« Compte de paiement en ligne coupé · coupé d'office à la fermeture… », alors que W7 dit que « coupé d'office » n'est pas un état du compte), `N23.5-integrations-*` (« 1 compte de paiement en ligne à reconnecter ou en erreur »), `N23.8-compte-de-la-societe-poste-reconnu`, `EM23.2-email-compte-a-reconnecter` (« compte de paiement en ligne »), `R23.2-…-affecte` (« frais du prestataire de paiement »).
4. **Fonds de fenêtre approximatifs.** Les fenêtres de `E23.1-…-lien-cree` et `-nouveau-lien` sont posées sur une fiche à lien ouvert sans le bandeau d'attente, que ne montre aucune page ; `E23.3-…-envoyer-par-e-mail-lien` et `E23.1-lien-de-paiement-refus-compte-non-branche` sur la fiche de `E23.6` (même fond que cette page) ; `E23.1-lien-de-paiement-refus-rien-a-payer` sur une fiche soldée proche de `…-paiement-en-ligne-recu`. Les « Fermer » y mènent à la page la plus proche, notée « au jugement ».
5. Pas une contradiction mais à trancher : l'aperçu de l'e-mail de `E23.2-modele-envoi-payer-en-ligne` dit « Payer 295,10 € en ligne », la page publique du lien « Payer 177,06 € » (restant dû après 118,04 € payés). Cohérent si l'aperçu est celui du premier envoi, pas dit à l'écran.
6. Les pages de la partie 23 que le LISEZMOI W8 n'annonce pas comme à part (N23.8 à N23.13, EM23.1/2, R23.*, F23.1, N23.4…) sont les originales du dossier `images-module-23` ; aucune version à part concurrente n'existe pour elles.

### Comparaison original contre page à part (35 pages, texte visible de la page entière, hors bande des notes)

Dates des fichiers : originaux du 13/12 21:25 à 21:35 (N23.5 administrateur : 19/12 19:17) ; pages à part du 19/12 12:37 à 19:19. Les pages à part gagnent ; la copie `images-module-1c/images-module-23-N23.5-integrations-administrateur.html` (seule page de la partie 23 hors `1d`) a le même texte que l'original `images-module-23/N23.5-integrations-administrateur.html` (les 8 pages N23.1 aussi : pages à part et originales ont le même texte visible, y compris l'absence d'onglets). 12 paires sont identiques ; **23 diffèrent** :
- Vocabulaire : « Prestataire de paiement (fictif) » / « le prestataire » → « Stripe » dans 17 pages (E23.1 ×6, E23.2 ×2, E23.3 envoyer, E23.7 ×4, E23.8 ×2, E23.9 établissement ×2) et dans les titres de trois pages E23.7 ; « Branchez d'abord le compte de paiement en ligne… » → « Le compte Stripe de l'établissement n'est pas connecté : seul le propriétaire le connecte. » (`E23.1-lien-de-paiement-refus-compte-non-branche`).
- Données qui ont changé entre les deux versions : `E23.1-…-lien-devis-signe-hors-etablissement` passe de FAC-MTR-2027-000413 (devis DEV-…-000072, émise 02/12, échéance 01/01/2028) à FAC-MTR-2027-000415 (devis DEV-…-000077, émise 03/12, échéance 02/01/2028) ; `E23.8-rembourser-prerempli…` passe de l'avoir AV-MTR-2027-000036 à AV-MTR-2027-000041 ; SIRET du pied des aperçus d'e-mail `005 569 900 67341` → `005 569 900 00029` (E23.2 ×2) ; relance : facture FAC-…-000391 « du 22/10/2027 » → « du 23/10/2027 » ; période de relevé 01/11–30/11 → 01/11–02/12 (E23.7 ×4).
- Structure : `E23.6-menu-etablissement-paiement-en-ligne` perd deux entrées de menu (« Charges de l'établissement » et « Caisse ») dans la page à part ; `E23.9-a-faire-societe`, `E23.10` et `E23.11` : le menu « Avec votre cabinet · proposé » (À faire, Banque, Registres et occasions, Trésorerie) devient « Mon cabinet » sans ces entrées ; `E23.9-a-faire-societe` gagne la carte « Compte Stripe de Mobile Express · Montreuil… n'est plus connecté à PILIQI » et reformule la carte de Vincennes ; `E23.11-journal-d-audit` passe de 23 à 33 entrées (pagination 1 · 2 · Suivant) avec deux lignes réécrites (« Connexion d'un compte Stripe abandonnée, pas le bon compte », « Compte Stripe connecté et confirmé, nom lu SAS Mobile Express »).
- À vérifier : « Charges de l'établissement » et « Caisse » ne figurent que dans 22 et 23 des 35 pages de l'espace d'un établissement (menu qui varie sans doute avec le rôle) ; `E23.6` page à part fait partie de celles qui les ont perdues, sans que le dessin dise pourquoi.

## 6. Vérifications

**`verifier.py`** (lancé avec `python3 -I verifier.py`) :

```
pages html (index compris) : 80
éléments cliquables classés : 2362 = 115 affichage + 1849 hors + 355 lien + 43 manque
atteignables depuis index.html : 80 / 80
atteignables depuis « Commencer » (N23.8-compte-de-la-societe-non-branche.html) par les seuls liens des pages : 32 / 79
pages que seul l'index mène à (information) : 47

RÉSULTAT : OK — tous les href/src/url() locaux existent, aucune adresse extérieure, aucune page hors de l'index, tous les éléments cliquables sont classés.
```

Contrôles du script : chaque `href`, `src` et `url()` local existe ; aucune adresse extérieure, aucun `<form>`, aucun attribut `on…`, aucun script externe ; chaque page est atteignable depuis `index.html` ; chaque `<a>` ou `<button>` de la page (menu, en-tête, contenu, fenêtres) a une classe (lien, hors, manque, affichage), aucun `href="#"` nu. Un essai négatif (un `href` cassé sur une copie) fait bien échouer le script. Les 47 pages que seul l'index ouvre sont listées à titre d'information.

**Comparaison au pixel près (en plus des trois pages demandées).** Toutes les 79 pages, originale contre copie, à 1 280 et 390 px, en clair et en sombre (316 paires de captures, facteur 1, bande des notes, bouton de retour et marques masqués) : 316 captures de même taille, 270 identiques au pixel, 46 avec 1 à 42 pixels différents sur plus de 400 000, tous aux coins arrondis (bouton du compte dans l'en-tête, coins des fenêtres et de leurs champs, quelques pixels isolés en bas de page) ; écart de couleur au plus 60 sur 765 (somme des trois canaux). Aucun n'est sur un bouton converti. Les écarts de l'en-tête sont non reproductibles : une capture recadrée de la même zone, faite séparément, donne 0 pixel de différence. Aucune différence de mise en page, aucune de taille. Seul le repos a été comparé (pas le survol ni le focus).

**Trois pages vues avec Playwright (Chromium), à 390 et 1 280 px** : `index.html`, `E23.1-fiche-facture-paiement-en-attente` et `N23.8-compte-de-la-societe-branche`. Pas de défilement horizontal, pas d'erreur de script, marques visibles (contour orange sur « Retirer le lien », « Notifications » et « Versements », entrées de menu grisées). Chaîne cliquée dans le navigateur aux deux largeurs : « Nouveau lien » → fenêtre « Nouveau lien » → « Créer un nouveau lien » → lien créé → « Fermer » → fiche. Menu hamburger à 390 px : s'ouvre.

Rien n'a été modifié sous `maquette/` ni dans les dépôts git, aucun commit, rien envoyé sur le réseau, `CLAUDE.md` et `.claude/` non touchés.

## 6 bis. Limites connues de l'essai

- Dans `E23.7-…-choix` (propositions de versement) les lignes de proposition ne sont pas des boutons dans le dessin : aucun lien n'y a été ajouté, donc `…-charge` et `…-attente` (deux états du même formulaire) ne s'ouvrent que depuis l'index.
- Les gestes « Hors de l'essai » n'ont pas de page : cliquer ne fait rien (le lien `#sans-effet` ne déplace pas la page).
- Les états au survol et au focus des boutons devenus liens n'ont pas été comparés (seules les captures au repos l'ont été).
- Le pied de page (« ← Index de l'essai » et « Notes du dessin ») est le seul ajout visible hors marques ; il est dans le flux, à la fin de chaque page, donc loin du haut des longues pages.

## 7. Estimation pour le reste de la maquette (3 900 pages, 815 écrans, 10 900 paires hors menus, 36 dossiers)

Mesures de la partie 23 : 79 pages, 26 écrans, 561 paires hors menus, 2 362 éléments cliquables ; environ 20 min d'agent en tout, dont environ 10 min de lecture et d'inventaire (propres à la partie : retraits, pages à part, LISEZMOI), 2 à 3 min d'écriture des règles (jugement) et 8 min de mise au point de l'outil, de l'index et des contrôles (réutilisables).

- **Rapport au reste.** 3 900 pages = 49 × la partie 23 ; 815 écrans = 31 × ; 10 900 paires = 19 × ; 36 dossiers = 36 × les tâches propres à un dossier (inventaire des pages retirées et des pages à part, comptes, menus).
- **Travail réutilisable, une fois.** Conversion bouton → lien avec recopie de la feuille de style, contrôle au pixel, vérificateur, index : déjà écrits, paramétrés par dossier. Reste à adapter par dossier (page à part, retraits, structure particulière des pages, comptes) : 5 à 10 min × 36 ≈ 3 à 6 h d'agent cumulées.
- **Jugement.** Partie 23 : environ 200 des 561 paires demandent un choix (liens au jugement, écrans manquants, gestes d'affichage), le reste est « Hors de l'essai » posé par règle (gestes communs, menus). Si les autres parties ont la même part (37 %), cela fait environ 4 000 choix sur 10 900 paires ; pour la même cadence que la partie 23 (quelques minutes pour 200 choix) ce serait ≈ 5 à 8 h cumulées ; les parties à formulaires et à nombreux états (comptabilité, caisse, cabinet) demanderont 2 à 3 fois plus par paire : ordre de grandeur **10 à 20 h** d'agent cumulées.
- **Reliure entre parties.** 63 % des paires de la partie 23 sont « Hors de l'essai » ; à l'échelle (≈ 6 900 paires) ce sont les liens vers les écrans des autres parties. Mesuré sur la partie 23 : seuls 108 des 477 éléments « Hors de l'essai » du contenu (23 %) ; 91 des 351 paires (26 %), portent un identifiant de route (`data-r` : vue, page cible : `factures`, `avoirs`, `devis`…) ; les 74 % restants n'ont aucune cible dans la page (`Télécharger le PDF`, `Encaisser`, `Contre-passer`, `Voir le message envoyé`, `Affecter`, `Afficher`, pages légales…). Les 15 libellés les plus fréquents couvrent 59 % de ces gestes sans route, donc une table libellé → écran, construite une fois par partie cible, règle l'essentiel : environ 2 à 4 h pour la table des routes (≈ 1 800 paires à l'échelle) et 5 à 10 h cumulées pour le reste (≈ 5 100 paires, en grande partie répétitives).
- **Contrôle et relecture.** Le contrôle au pixel de 79 pages × 4 variantes a pris 1 min 40 s ; pour 3 900 pages, ≈ 1 h 30 de machine, ≈ 20 min en parallèle.
- **Total.** ≈ **25 à 45 h d'agent cumulées**, soit, avec 6 à 8 dossiers traités en parallèle, **4 à 8 h de durée réelle** pour une première maquette cliquable complète, plus 3 à 6 h de durée réelle de reliure entre parties. Pas des jours de travail d'agent ; le temps qui restera est celui de la relecture par l'éditeur (815 écrans, 49 × cette partie) et de la décision sur les écrans à dessiner (≈ 15 ici, soit une cinquantaine en proportion des pages, plus ceux qui apparaîtront dans les parties à parcours longs).
- **Incertitude.** Une seule partie mesurée, de bonne qualité (écrans propres, retraits bien documentés) : multiplier de 1,5 à 2 est prudent. Le principal aléa est la présence, dans les autres dossiers, de pages dont la structure n'est pas celle des écrans « fiche / liste / fenêtre » (éditeur de comptes, cabinet, graphiques) ; la conversion de chaque geste y demandera une lecture à la main.
