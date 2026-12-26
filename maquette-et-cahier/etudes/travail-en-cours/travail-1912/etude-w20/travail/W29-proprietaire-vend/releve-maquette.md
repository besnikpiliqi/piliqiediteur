# Relevé W29 : écrans de la maquette touchés par le retrait de « Je vends moi-même ici »

Dossier relevé : `maquette/maquette-et-cahier/en-cours/images-module-*/` (chemins ci-dessous relatifs à `en-cours/`). Liste page par page : `releve-maquette.tsv` (chemin, nature, changement). Aucune page modifiée.
La maquette avait des changements non commités d'autres lots pendant la lecture : relancer `outils/extraire.py`, `menus.py`, `classer.py`, `ecrire.py`, `rapport.py` avant d'appliquer.

## Nombres

| Nature | Pages à changer | Écrans distincts |
|---|---|---|
| (a) la case est dessinée | 43 | 38 |
| (b) seul un texte, une frise ou une bande en parle | 97 | 69 |
| (c) propriétaire privé de vente faute de case | 149 | 100 |
| **Total** | **289** | **207** |

- Une page a une seule nature, dans l'ordre a, c, b ; ses autres changements sont sur la même ligne.
- « Écran distinct » : les copies de `images-module-1d` et `1c` comptent avec leur écran d'origine ; les versions « remises » (`images-remises-p1-p2-…`) comptent à part. Un même écran peut figurer dans deux natures.
- En plus : 19 copies « Tel qu'il est » (`depart-…`) citent la case ou montrent un propriétaire sans « Caisse » (b 11, c 8) : état de départ, à ne pas redessiner. Le TSV a donc 308 lignes.
- Écrans à retirer (compris dans les nombres) : 12 pages. Index de module à récrire : 5.
- « Je facture moi-même ici » : 0 page. Les écrans du cabinet écrivent « Je vends moi-même ici ».
- Profil : aucune page de profil ne dessine ni ne cite la case.
- Seul autre « moi-même » : `images-module-07/N7.4-…` (déclaration de transport), sans rapport.

## Ce qui change, par famille

1. **Équipe de l'établissement** : l'interrupteur de la carte du propriétaire, sa bulle, son mot de passe et « Vous ne vendez pas ici » s'ôtent ; « Caisse » entre au menu.
2. **Création et modification d'un établissement, fiche de gestion (N9.12)** : la carte ou le bloc « Votre vente » s'ôte ; la création passe de 4 à 3 étapes.
3. **Lien d'inscription** (A1 à A3, L1 à L3, pages v2 de `2b`) : l'étape « Votre vente » s'ôte ; 6 étapes deviennent 5 ; L2 se retire.
4. **Panneau du propriétaire** : « Caisse » en tête de « Ventes » ; au tableau de bord, accès rapides « Caisse » et « Nouvelle facture » ; « Nouveau paiement » aux paiements ; « Avoir » au ticket (F6.10).
5. **Transmission de la propriété** : ôter « sauf celui de vendre », « se décoche » et la tâche « Cochez » ; l'ancien propriétaire devenu administrateur reste sans vente ; l'attente des caisses fermées reste.
6. **Cabinet** : le propriétaire facture d'office, sans caisse ni case ; N26.1 reçoit « Nouvelle facture » ; « Caisse » s'ôte des pages du cabinet (lot W28).
7. **Bandes** : toute ligne « Retiré · « Caisse » … » (correction à annuler), « Données fixes · « Caisse » en tête de Ventes » et toute citation de la règle de la case.
8. Chaque page changée demande ses quatre images WebP recapturées.

## Écrans à retirer

- `images-module-1/A-creation-etape-3.html` : l'étape « Votre vente » de la création d'un établissement disparaît ; l'ôter de l'index du module et de ses liens
- `images-module-1/B-cocher-je-vends.html` : le geste « Cocher » disparaît ; l'ôter de l'index du module et de ses liens
- `images-module-1/C1-refus-caisse-ouverte.html` : plus de décochage, donc plus ce refus ; l'ôter de l'index du module et de ses liens
- `images-module-1/C2-refus-mot-de-passe.html` : plus de case à cocher, donc plus ce refus ; l'ôter de l'index du module et de ses liens
- `images-module-1d/images-module-1-A-creation-etape-3.html` : l'étape « Votre vente » de la création d'un établissement disparaît ; l'ôter de l'index du module et de ses liens
- `images-module-1d/images-remises-p1-p2-A-creation-etape-3.html` : l'étape « Votre vente » de la création d'un établissement disparaît ; l'ôter de l'index du module et de ses liens
- `images-module-1d/images-remises-p1-p2-B-cocher-je-vends.html` : le geste « Cocher » disparaît ; l'ôter de l'index du module et de ses liens
- `images-module-1d/images-remises-p1-p2-C1-refus-caisse-ouverte.html` : plus de décochage, donc plus ce refus ; l'ôter de l'index du module et de ses liens
- `images-module-1d/images-remises-p1-p2-C2-refus-mot-de-passe.html` : plus de case à cocher, donc plus ce refus ; l'ôter de l'index du module et de ses liens
- `images-module-2/L2-lien-vente-mot-de-passe.html` : l'étape « Votre vente » du lien d'inscription disparaît ; l'ôter de l'index du module et de ses liens
- `images-module-2/L2-lien-vente.html` : l'étape « Votre vente » du lien d'inscription disparaît ; l'ôter de l'index du module et de ses liens
- `images-module-22/N22.3-creer-un-jeton-proprietaire-sans-vente.html` : cas sans objet (le propriétaire vend) et API publique refusée (api-et-webhooks.md) ; l'ôter de l'index du module et de ses liens

## À trancher ou à vérifier par Claude

- F6.10 : la correction proposée n'a plus d'objet pour le propriétaire ; la récrire pour les membres ou retirer l'écran.
- N22.2 et N22.3 (API et webhooks) : l'API est refusée ; les retirer vaut mieux que les redessiner.
- « Caisse » au menu en société suspendue ou établissement cédé (PR5, N23.1-compte-societe-suspendue) : suivre le menu d'un vendeur en lecture seule.
- Transmission : « la proposition attend que les caisses personnelles soient fermées » est gardée ici, l'ancien propriétaire perdant la vente.
- `images-module-1d` : pour les pages « Retiré · « Caisse » », la copie `depart-…` voisine montre « Caisse » au menu ; n'en reprendre que cette entrée, pas « Charges de l'établissement », retirée à dessein.

## Pages, par nature

### (a) La case est dessinée : 43 pages

**Montre** : case dessinée, texte « Vous ne vendez pas ».
**Change** : case ôtée : carte « Votre vente » (interrupteur « Je vends moi-même ici », sa bulle et son état).
- `images-module-09/N9.12-fiche-gestion-etablissement-bouton-gerer-apres.html`
- `images-module-1/A-modification-decocher-occasion.html`
- `images-module-1/A-modification-decocher-revente.html`
- `images-module-1/A-modification.html`
- `images-module-1/C3-refus-activite-utilisee.html`
- `images-module-1d/images-module-1-A-modification-decocher-occasion.html`
- `images-module-1d/images-module-1-A-modification-decocher-revente.html`
- `images-module-1d/images-module-1-A-modification.html`
- `images-module-1d/images-module-1-C3-refus-activite-utilisee.html`

**Montre** : case dessinée, texte « Vous ne vendez pas », bande qui cite la case ou la règle.
**Change** : case ôtée : carte « Votre vente » (interrupteur « Je vends moi-même ici », sa bulle et son état) ; bande : ôter ou récrire la ligne qui cite « Je vends moi-même ici ».
- `images-module-09/N9.12-fiche-gestion-etablissement-bouton-gerer.html`

**Montre** : case dessinée, frise avec l'étape « Votre vente ».
**Change** : ÉCRAN À RETIRER : l'étape « Votre vente » de la création d'un établissement disparaît ; l'ôter de l'index du module et de ses liens.
- `images-module-1/A-creation-etape-3.html`
- `images-module-1d/images-module-1-A-creation-etape-3.html`

**Montre** : case dessinée, menu du panneau du propriétaire sans « Caisse », texte « Vous ne vendez pas ».
**Change** : case ôtée : interrupteur « Je vends moi-même ici » de la carte du propriétaire, sa bulle, son mot de passe et l'état « Vous ne vendez pas ici » ; la carte garde « Tous les droits » ; propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu.
- `images-module-1/B-autorisations-observateur.html`
- `images-module-1/B-autorisations-vendeur-occasion.html`
- `images-module-1/B-autorisations-vendeur.html`
- `images-module-1/B-equipe.html`
- `images-module-1/N1-creer-compte-dans-etablissement-role-identifiant-apres.html`
- `images-module-1/N1-creer-compte-dans-etablissement-role-identifiant.html`
- `images-module-1/N1-nommer-responsable-vendeur-ou-observateur-confir-apres.html`
- `images-module-1/N1-nommer-responsable-vendeur-ou-observateur-confir.html`
- `images-module-1/N1-reactiver-compte-suspendu-confirmation-apres.html`
- `images-module-1/N1-reactiver-compte-suspendu-confirmation.html`
- `images-module-1/N1-retirer-compte-societe-confirmation-apres.html`
- `images-module-1/N1-retirer-compte-societe-confirmation.html`
- `images-module-1/N1-suspendre-compte-etablissement-confirmation-apres.html`
- `images-module-1/N1-suspendre-compte-etablissement-confirmation.html`
- `images-module-1b/N1.3-equipe-etablissement-apres-redonner-acces-vidal.html`
- `images-module-1b/N1.3-equipe-redonner-l-acces.html`

**Montre** : case dessinée, menu du panneau du propriétaire sans « Caisse », texte « Vous ne vendez pas ».
**Change** : ÉCRAN À RETIRER : le geste « Cocher » disparaît ; l'ôter de l'index du module et de ses liens.
- `images-module-1/B-cocher-je-vends.html`

**Montre** : case dessinée.
**Change** : ÉCRAN À RETIRER : plus de décochage, donc plus ce refus ; l'ôter de l'index du module et de ses liens.
- `images-module-1/C1-refus-caisse-ouverte.html`

**Montre** : case dessinée, menu du panneau du propriétaire sans « Caisse », texte « Vous ne vendez pas ».
**Change** : ÉCRAN À RETIRER : plus de case à cocher, donc plus ce refus ; l'ôter de l'index du module et de ses liens.
- `images-module-1/C2-refus-mot-de-passe.html`

**Montre** : case dessinée.
**Change** : case ôtée : bloc « Votre vente » (case « Je vends moi-même ici », explication « Sans elle, vous supervisez sans vendre », mot de passe qui ne sert qu'à la case).
- `images-module-1d/images-remises-p1-p2-A-creation-bulle.html`
- `images-module-1d/images-remises-p1-p2-A-creation-etape-1.html`
- `images-module-1d/images-remises-p1-p2-A-creation.html`

**Montre** : case dessinée.
**Change** : ÉCRAN À RETIRER : l'étape « Votre vente » de la création d'un établissement disparaît ; l'ôter de l'index du module et de ses liens.
- `images-module-1d/images-remises-p1-p2-A-creation-etape-3.html`

**Montre** : case dessinée.
**Change** : case ôtée : bloc « Votre vente » (case « Je vends moi-même ici », explication « Sans elle, vous supervisez sans vendre », mot de passe qui ne sert qu'à la case) ; cet état ne montrait que la case cochée : à retirer s'il répète « A-creation ».
- `images-module-1d/images-remises-p1-p2-A-creation-etape-4.html`

**Montre** : case dessinée, menu du panneau du propriétaire sans « Caisse ».
**Change** : ÉCRAN À RETIRER : le geste « Cocher » disparaît ; l'ôter de l'index du module et de ses liens.
- `images-module-1d/images-remises-p1-p2-B-cocher-je-vends.html`

**Montre** : case dessinée, menu du panneau du propriétaire sans « Caisse ».
**Change** : case ôtée : interrupteur « Je vends moi-même ici » de la carte du propriétaire, sa bulle, son mot de passe et l'état « Vous ne vendez pas ici » ; la carte garde « Tous les droits » ; propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu.
- `images-module-1d/images-remises-p1-p2-B-equipe.html`

**Montre** : case dessinée, menu du panneau du propriétaire sans « Caisse ».
**Change** : ÉCRAN À RETIRER : plus de décochage, donc plus ce refus ; l'ôter de l'index du module et de ses liens.
- `images-module-1d/images-remises-p1-p2-C1-refus-caisse-ouverte.html`

**Montre** : case dessinée, menu du panneau du propriétaire sans « Caisse ».
**Change** : ÉCRAN À RETIRER : plus de case à cocher, donc plus ce refus ; l'ôter de l'index du module et de ses liens.
- `images-module-1d/images-remises-p1-p2-C2-refus-mot-de-passe.html`

**Montre** : case dessinée.
**Change** : case ôtée : bloc « Votre vente » du formulaire (case « Je vends moi-même ici », explication « Sans elle, vous supervisez sans vendre », mot de passe qui ne sert qu'à la case).
- `images-module-1d/images-remises-p1-p2-C4-refus-occasion-sans-revente.html`

**Montre** : case dessinée, frise avec l'étape « Votre vente ».
**Change** : ÉCRAN À RETIRER : l'étape « Votre vente » du lien d'inscription disparaît ; l'ôter de l'index du module et de ses liens.
- `images-module-2/L2-lien-vente-mot-de-passe.html`
- `images-module-2/L2-lien-vente.html`

### (b) Seul un texte, une frise ou une bande en parle : 97 pages

**Montre** : bande qui cite la case ou la règle.
**Change** : bande et fenêtre : garder « la proposition attend que les caisses personnelles soient fermées », ôter « chaque « Je vends moi-même ici » se décoche ».
- `images-module-04/N4.13-transmission-propriete-societe-administrateur-fo.html`

**Montre** : page d'index du module : légendes ou liens qui citent la case ou ses écrans.
**Change** : index : récrire la légende F6.10 et les légendes « sans « Fermer ma caisse » » et « sans « Nouveau paiement » » du propriétaire.
- `images-module-06/index.html`

**Montre** : frise avec l'étape « Votre vente ».
**Change** : ôter l'étape « Votre vente » de la frise et renuméroter (4 étapes deviennent 3 ; « Récapitulatif » passe de 4 à 3, « Ensuite : » mis à jour).
- `images-module-08/E8.8-creation-code-68-20-logements.html`
- `images-module-08/E8.8-creation-limites-connues.html`
- `images-module-08/E8.8-creation-premier-hebergement.html`
- `images-module-08/F8.2-creation-code-55-restauration.html`
- `images-module-1/A-creation-bulle.html`
- `images-module-1/A-creation-etape-1.html`
- `images-module-1/A-creation-guyane.html`
- `images-module-1/A-creation.html`
- `images-module-1/C4-refus-occasion-sans-revente.html`
- `images-module-12/E12.6-limites-occasion.html`
- `images-module-1d/images-module-1-A-creation-bulle.html`
- `images-module-1d/images-module-1-A-creation-etape-1.html`
- `images-module-1d/images-module-1-A-creation-guyane.html`
- `images-module-1d/images-module-1-A-creation.html`
- `images-module-1d/images-module-1-C4-refus-occasion-sans-revente.html`
- `images-module-1d/images-module-12-E12.6-limites-occasion.html`

**Montre** : page d'index du module : légendes ou liens qui citent la case ou ses écrans.
**Change** : index : ôter « « Je vends moi-même ici » » de la légende de la fiche de gestion (N9.12).
- `images-module-09/index.html`

**Montre** : frise avec l'étape « Votre vente », récapitulatif « Votre vente ».
**Change** : ôter l'étape « Votre vente » de la frise et renuméroter (4 étapes deviennent 3 ; « Récapitulatif » passe de 4 à 3, « Ensuite : » mis à jour) ; ôter le bloc « Votre vente » du récapitulatif.
- `images-module-1/A-creation-etape-4.html`
- `images-module-1d/images-module-1-A-creation-etape-4.html`
- `images-module-1d/images-module-24-E24.5-creation-derniere-etape-apres-la-validation.html`
- `images-module-1d/images-module-24-E24.5-creation-derniere-etape-avant-la-validation.html`
- `images-module-24/E24.5-creation-derniere-etape-apres-la-validation.html`
- `images-module-24/E24.5-creation-derniere-etape-avant-la-validation.html`

**Montre** : page d'index du module : légendes ou liens qui citent la case ou ses écrans.
**Change** : index : retirer les fiches des écrans B-cocher-je-vends, C1, C2 (et A-creation-etape-3) ; récrire les légendes qui disent la case (« Lyon · Les Halles … (décochée) »).
- `images-module-1/index.html`

**Montre** : bande qui cite la case ou la règle.
**Change** : bande « Données fixes » à récrire : Claire D., propriétaire, facture d'office à Cabinet Exemple · Lyon 2e.
- `images-module-17/N17.5-honoraires-emettre-une-facture.html`
- `images-module-1d/images-module-17-N17.5-honoraires-emettre-une-facture.html`

**Montre** : bande qui cite la case ou la règle.
**Change** : bandes « Ajout » et « Changé » à récrire : émettent le propriétaire et les membres à qui il a coché « Facturer » ; sur l'écran (vu par Paul R.), seul le titre « lecture sans droit de vendre » devient « sans droit de facturer » (le refus affiché dit déjà « émettre une facture »).
- `images-module-17/N17.5-honoraires-lecture-sans-droit-de-vendre.html`
- `images-module-1d/images-module-17-N17.5-honoraires-lecture-sans-droit-de-vendre.html`

**Montre** : texte « sauf celui de vendre », texte « se décoche » ou « Cochez ».
**Change** : texte : « vous aurez tous les droits … sauf celui de vendre » devient tous les droits, vente comprise ; la phrase sur l'ancien propriétaire (« sauf celles de vente ») reste ; texte ôté : « Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vous vendez. ».
- `images-module-1c/images-module-2-T1-transmission-proposition.html`
- `images-module-1c/images-module-2-T2-transmission-refus.html`
- `images-module-1c/images-module-2-T5-transmission-adresse-changee.html`
- `images-module-1c/images-module-2-T5-transmission-adresse-prise.html`
- `images-module-1c/images-module-2-T5-transmission-mot-de-passe.html`
- `images-module-1c/images-module-2-T6-transmission-mot-de-passe-identifiant.html`
- `images-module-1c/images-module-2-T7-transmission-caisse-ouverte.html`
- `images-module-1d/images-module-2-T1-transmission-proposition.html`
- `images-module-1d/images-module-2-T2-transmission-refus.html`
- `images-module-1d/images-module-2-T5-transmission-adresse-changee.html`
- `images-module-1d/images-module-2-T5-transmission-adresse-prise.html`
- `images-module-1d/images-module-2-T5-transmission-mot-de-passe.html`
- `images-module-1d/images-module-2-T6-transmission-mot-de-passe-identifiant.html`
- `images-module-1d/images-module-2-T7-transmission-caisse-ouverte.html`
- `images-module-2/T1-transmission-proposition.html`
- `images-module-2/T2-transmission-refus.html`
- `images-module-2/T5-transmission-adresse-changee.html`
- `images-module-2/T5-transmission-adresse-prise.html`
- `images-module-2/T5-transmission-mot-de-passe.html`
- `images-module-2/T6-transmission-mot-de-passe-identifiant.html`
- `images-module-2/T7-transmission-caisse-ouverte.html`

**Montre** : texte qui cite la case.
**Change** : bande « Règle » à récrire : le propriétaire vend d'office dans chaque établissement de sa société.
- `images-module-1d/REF-1-menu-proprietaire-espace-de-la-societe.html`
- `images-module-1d/REF-2-menu-proprietaire-espace-client-propose.html`

**Montre** : texte qui cite la case.
**Change** : cabinet : « Caisse » ôté du menu (jamais de caisse dans un cabinet, cabinets.md, « Ce que voit un cabinet » ; lot W28) ; bandes « Règle », « Données fixes » et comparaison avec REF-6 à récrire : le propriétaire du cabinet facture d'office, sans case.
- `images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html`

**Montre** : bande qui cite la case ou la règle.
**Change** : cabinet : « Caisse » ôté du menu (jamais de caisse dans un cabinet, cabinets.md, « Ce que voit un cabinet » ; lot W28) ; bande « Données fixes · « Caisse » en tête de « Ventes » … » à supprimer.
- `images-module-1d/images-module-04-E4.3-fiche-client-reprendre-l-identite.html`
- `images-module-1d/images-module-2c-PR6-postes-reconnus-etablissement-cabinet.html`
- `images-module-2c/PR6-postes-reconnus-etablissement-cabinet.html`

**Montre** : texte « se décoche » ou « Cochez ».
**Change** : ôter de « À faire en tant que propriétaire » l'entrée « Cochez « Je vends moi-même ici » » et son lien « Voir les établissements ».
- `images-module-1d/images-module-2-T3-transmission-acceptee.html`
- `images-module-2/T3-transmission-acceptee.html`

**Montre** : frise avec l'étape « Votre vente ».
**Change** : ôter l'étape « Votre vente » de la frise et renuméroter (6 étapes deviennent 5 ; « Confirmation » passe de 6 à 5).
- `images-module-1d/images-module-2b-A3-inscription-anti-robot-en-cours.html`
- `images-module-2/A1-inscription-type-choisi.html`
- `images-module-2/A1-inscription-type-refus.html`
- `images-module-2/A1-inscription-type.html`
- `images-module-2/A2-cabinet-code.html`
- `images-module-2/A2-diffusion-partielle.html`
- `images-module-2/A2-inscription-cabinet.html`
- `images-module-2/A2-inscription-siren.html`
- `images-module-2/A2-repertoire-indisponible.html`
- `images-module-2/A2-siren-ferme.html`
- `images-module-2/A2-siren-inconnu.html`
- `images-module-2/A2-siren-invalide.html`
- `images-module-2/A2-siren-pris.html`
- `images-module-2/A3-inscription-adresse-exemple.html`
- `images-module-2/A3-inscription-champs-obligatoires.html`
- `images-module-2/A3-inscription-erreurs.html`
- `images-module-2/A3-inscription-proprietaire.html`
- `images-module-2/A3-mot-de-passe-refus.html`
- `images-module-2/L1-lien-aucun-etablissement.html`
- `images-module-2/L1-lien-avertissement.html`
- `images-module-2/L1-lien-code-refuse.html`
- `images-module-2/L1-lien-diffusion-partielle.html`
- `images-module-2/L1-lien-etablissements.html`
- `images-module-2/L1-lien-nic-refuse.html`
- `images-module-2b/A2-diffusion-partielle-v2.html`
- `images-module-2b/A3-inscription-anti-robot-echec.html`
- `images-module-2b/A3-inscription-anti-robot-en-cours.html`
- `images-module-2b/A3-inscription-proprietaire-v2.html`
- `images-module-2b/A3-mot-de-passe-refus-v2.html`
- `images-module-2b/L1-lien-avertissement-v2.html`
- `images-module-2b/L1-lien-diffusion-partielle-v2.html`

**Montre** : texte qui cite la case.
**Change** : cabinet : « Caisse » ôté du menu (jamais de caisse dans un cabinet, cabinets.md, « Ce que voit un cabinet » ; lot W28) ; bande « Données fixes · « Caisse » en tête de « Ventes » … » à supprimer.
- `images-module-1d/images-remises-p1-p2-PR6-postes-reconnus-etablissement-cabinet.html`

**Montre** : frise avec l'étape « Votre vente », récapitulatif « Votre vente ».
**Change** : ôter l'étape « Votre vente » de la frise et renuméroter (6 étapes deviennent 5 ; « Confirmation » passe de 6 à 5) ; ôter le bloc « Votre vente » du récapitulatif.
- `images-module-2/L3-lien-case-non-cochee.html`
- `images-module-2/L3-lien-confirmation.html`
- `images-module-2/L3-lien-trop-de-courriers.html`
- `images-module-2b/L3-lien-adresse-introuvable.html`

**Montre** : page d'index du module : légendes ou liens qui citent la case ou ses écrans.
**Change** : index : retirer les fiches L2 (« Le lien · étape 5 ») ; récrire la légende de la transmission acceptée (rien à cocher).
- `images-module-2/index.html`

**Montre** : page d'index du module : légendes ou liens qui citent la case ou ses écrans.
**Change** : index : ôter le lien vers ../images-remises-p1-p2/A-creation-etape-3.html (écran « Votre vente » à retirer).
- `images-module-1b/index.html`

### (c) Propriétaire privé de vente faute de case : 149 pages

**Montre** : menu du panneau du propriétaire sans « Caisse ».
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu.
- `images-module-03/F3.14-nouveau-produit-taux-des-dom.html`
- `images-module-06/N6.10-caisse-securisee-etablissement-montreuil-vu-s-ha.html`
- `images-module-06/N6.10-prix-vente-etablissement-montreuil-vu-s-haddad-p.html`
- `images-module-06/N6.10-relances-etablissement-montreuil-vu-s-haddad-pro.html`
- `images-module-09/N9.4-importer-en-charge-type.html`
- `images-module-12/E12.1-nouveau-depot-estimation.html`
- `images-module-12/E12.1-nouveau-depot.html`
- `images-module-12/N12.1-cloture-livre-police-etablissement-apres.html`
- `images-module-12/N12.1-cloture-livre-police-etablissement.html`
- `images-module-1d/images-module-12-E12.1-nouveau-depot-estimation.html`
- `images-module-1d/images-module-12-E12.1-nouveau-depot.html`
- `images-module-1d/images-remises-p1-p2-B-autorisations-observateur.html`
- `images-module-1d/images-remises-p1-p2-B-autorisations-vendeur-occasion.html`
- `images-module-1d/images-remises-p1-p2-B-autorisations-vendeur.html`
- `images-module-1d/images-remises-p1-p2-PR1-postes-reconnus-bulle.html`
- `images-module-1d/images-remises-p1-p2-PR1-postes-reconnus-vide.html`
- `images-module-1d/images-remises-p1-p2-PR4-retirer-ce-navigateur.html`
- `images-module-1d/images-remises-p1-p2-PR4-retirer-deja-retire.html`
- `images-module-1d/images-remises-p1-p2-PR4-retirer.html`
- `images-module-23/N23.1-compte-debranche.html`
- `images-module-23/N23.9-paiement-en-ligne-compte-de-la-societe.html`
- `images-module-26/N26.20-avoirs-fournisseur-panneau-etablissement-vue-s-h.html`
- `images-module-26/N26.20-avoirs-panneau-etablissement-vue-s-haddad-propri.html`
- `images-module-26/N26.20-caisse-securisee-panneau-etablissement-vue-s-had.html`
- `images-module-26/N26.20-clients-panneau-etablissement-vue-s-haddad-propr.html`
- `images-module-26/N26.20-clotures-caisse-panneau-etablissement-vue-s-hadd.html`
- `images-module-26/N26.20-coordonnees-panneau-etablissement-vue-s-haddad-p.html`
- `images-module-26/N26.20-e-reporting-panneau-etablissement-vue-s-haddad-p.html`
- `images-module-26/N26.20-inventaire-ouverture-panneau-etablissement-vue-s.html`
- `images-module-26/N26.20-livre-police-panneau-etablissement-vue-s-haddad.html`
- `images-module-26/N26.20-postes-reconnus-panneau-etablissement-vue-s-hadd.html`
- `images-module-26/N26.20-produits-panneau-etablissement-vue-s-haddad-prop.html`
- `images-module-26/N26.20-services-panneau-etablissement-vue-s-haddad-prop.html`
- `images-module-26/N26.20-societe-panneau-etablissement-vue-s-haddad-propr.html`
- `images-module-2c/PR1-postes-reconnus-bulle.html`
- `images-module-2c/PR1-postes-reconnus-proprietaire.html`

**Montre** : menu du panneau du propriétaire sans « Caisse », bande qui cite la case ou la règle.
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; bouton « Avoir » ajouté ; la correction F6.10 ne vise plus le propriétaire : la bande se récrit (le bouton suit l'autorisation « créer un avoir », que le propriétaire a toujours), ou l'écran se retire si elle n'a plus d'objet.
- `images-module-06/F6.10-fiche-ticket-sans-bouton-avoir.html`

**Montre** : menu du panneau du propriétaire sans « Caisse », bande qui cite la case ou la règle.
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; bande : il peut rembourser (il encaisse).
- `images-module-06/N6.10-avoirs-etablissement-montreuil-vu-s-haddad-propr.html`

**Montre** : menu du panneau du propriétaire sans « Caisse », bande qui cite la case ou la règle.
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; pas de « Fermer ma caisse » à ajouter (aucune caisse ouverte à son nom sur l'image) : la bande le justifie par là et non plus par la case.
- `images-module-06/N6.10-caisses-etablissement-montreuil-vu-s-haddad-prop.html`

**Montre** : menu du panneau du propriétaire sans « Caisse », bande qui cite la case ou la règle.
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; bande : ôter « sans caisse personnelle à Montreuil ».
- `images-module-06/N6.10-clotures-caisse-etablissement-montreuil-vu-s-had.html`

**Montre** : menu du panneau du propriétaire sans « Caisse », bande qui cite la case ou la règle.
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; bouton « Nouveau paiement » ajouté ; bande « pas de « Nouveau paiement » » à supprimer (contre-passation gardée).
- `images-module-06/N6.10-paiements-etablissement-montreuil-vu-s-haddad-pr.html`

**Montre** : menu du panneau du propriétaire sans « Caisse », accès rapides sans « Caisse », bande qui cite la case ou la règle.
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; accès rapides ajoutés comme au tableau de bord d'un vendeur : « Caisse » ; bande : supprimer « le propriétaire ne voit pas « Caisse » … ».
- `images-module-09-exemples/N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me.html`

**Montre** : menu du panneau du propriétaire sans « Caisse », bande qui cite la case ou la règle.
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; bande : supprimer la ligne « Retiré · « Caisse » … » (la correction n'a plus lieu).
- `images-module-09-exemples/X9.0-factures-recues-exemples.html`
- `images-module-09-exemples/X9.1-facture-recue-loyer.html`
- `images-module-09-exemples/X9.10-facture-recue-cadeaux.html`
- `images-module-09-exemples/X9.2-facture-recue-electricite-en-litige.html`
- `images-module-09-exemples/X9.2-facture-recue-electricite.html`
- `images-module-09-exemples/X9.3-facture-recue-telephone.html`
- `images-module-09-exemples/X9.4-facture-recue-honoraires.html`
- `images-module-09-exemples/X9.5-facture-recue-gazole.html`
- `images-module-09-exemples/X9.6-facture-recue-hotel.html`
- `images-module-09-exemples/X9.7-facture-recue-fournitures-doublon.html`
- `images-module-09-exemples/X9.7-facture-recue-fournitures.html`
- `images-module-09-exemples/X9.7-refuser-doublon.html`
- `images-module-09-exemples/X9.8-facture-recue-sous-traitance.html`
- `images-module-09-exemples/X9.9-achat-rattache-transport.html`
- `images-module-09-exemples/X9.9-facture-recue-transport.html`
- `images-module-09/N9.4-contester-la-facture.html`
- `images-module-09/N9.4-facture-recue-a-traiter.html`
- `images-module-09/N9.4-facture-recue-achat-valide.html`
- `images-module-09/N9.4-facture-recue-charge.html`
- `images-module-09/N9.4-facture-recue-en-litige.html`
- `images-module-09/N9.4-facture-recue-importee.html`
- `images-module-09/N9.4-facture-recue-refusee.html`
- `images-module-09/N9.4-refuser-la-facture.html`
- `images-module-09/N9.4-refuser-sans-motif.html`

**Montre** : menu du panneau du propriétaire sans « Caisse », accès rapides sans « Caisse » ni « Nouvelle facture », bande qui cite la case ou la règle.
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; accès rapides ajoutés comme au tableau de bord d'un vendeur : « Caisse » et « Nouvelle facture » ; bande : « propriétaire qui y vend lui-même » reste juste, à alléger.
- `images-module-11/E11.1-tableau-de-bord-du-proprietaire.html`
- `images-module-1d/images-module-11-E11.1-tableau-de-bord-du-proprietaire.html`

**Montre** : menu du panneau du propriétaire sans « Caisse », accès rapides sans « Caisse » ni « Nouvelle facture ».
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; accès rapides ajoutés comme au tableau de bord d'un vendeur : « Caisse » et « Nouvelle facture ».
- `images-module-12/E12.6-a-faire-depots.html`
- `images-module-1d/images-module-12-E12.6-a-faire-depots.html`
- `images-module-1d/images-module-23-E23.9-a-faire-etablissement-proprietaire.html`
- `images-module-23/E23.9-a-faire-etablissement-proprietaire.html`
- `images-module-26/F26.20-menu-du-compte-panneau-proprietaire.html`

**Montre** : menu du panneau du propriétaire sans « Caisse ».
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; bandes à récrire : règle citée et « Données fixes » (le menu du propriétaire a « Caisse » dans chaque établissement).
- `images-module-1d/REF-6-menu-proprietaire-panneau-de-montreuil.html`

**Montre** : menu du panneau du propriétaire sans « Caisse », bande qui cite la case ou la règle.
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; bande : supprimer la ligne « Retiré · « Caisse » … » (la correction n'a plus lieu) ; modèle : la copie « depart-… » voisine, pour l'entrée « Caisse » seule (ne pas reprendre son entrée « Charges de l'établissement », retirée à dessein).
- `images-module-1d/images-module-09-N9.4-contester-la-facture.html`
- `images-module-1d/images-module-09-N9.4-facture-recue-a-traiter.html`
- `images-module-1d/images-module-09-N9.4-facture-recue-achat-valide.html`
- `images-module-1d/images-module-09-N9.4-facture-recue-charge.html`
- `images-module-1d/images-module-09-N9.4-facture-recue-en-litige.html`
- `images-module-1d/images-module-09-N9.4-facture-recue-importee.html`
- `images-module-1d/images-module-09-N9.4-facture-recue-refusee.html`
- `images-module-1d/images-module-09-N9.4-refuser-la-facture.html`
- `images-module-1d/images-module-09-N9.4-refuser-sans-motif.html`
- `images-module-1d/images-module-09-exemples-X9.0-factures-recues-exemples.html`
- `images-module-1d/images-module-09-exemples-X9.1-facture-recue-loyer.html`
- `images-module-1d/images-module-09-exemples-X9.10-facture-recue-cadeaux.html`
- `images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite-en-litige.html`
- `images-module-1d/images-module-09-exemples-X9.2-facture-recue-electricite.html`
- `images-module-1d/images-module-09-exemples-X9.3-facture-recue-telephone.html`
- `images-module-1d/images-module-09-exemples-X9.4-facture-recue-honoraires.html`
- `images-module-1d/images-module-09-exemples-X9.5-facture-recue-gazole.html`
- `images-module-1d/images-module-09-exemples-X9.6-facture-recue-hotel.html`
- `images-module-1d/images-module-09-exemples-X9.7-facture-recue-fournitures-doublon.html`
- `images-module-1d/images-module-09-exemples-X9.7-facture-recue-fournitures.html`
- `images-module-1d/images-module-09-exemples-X9.7-refuser-doublon.html`
- `images-module-1d/images-module-09-exemples-X9.8-facture-recue-sous-traitance.html`
- `images-module-1d/images-module-09-exemples-X9.9-achat-rattache-transport.html`
- `images-module-1d/images-module-09-exemples-X9.9-facture-recue-transport.html`

**Montre** : menu du panneau du propriétaire sans « Caisse ».
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; bande : supprimer la ligne « Retiré · « Caisse » … » (la correction n'a plus lieu) ; modèle : la copie « depart-… » voisine, pour l'entrée « Caisse » seule (ne pas reprendre son entrée « Charges de l'établissement », retirée à dessein).
- `images-module-1d/images-module-20-E20.8-facture-recue-compte-de-paiement.html`
- `images-module-1d/images-module-20-F20.5-N9.4-facture-recue-a-traiter-document-lu.html`
- `images-module-1d/images-module-20b-F20b.3-X9.9-achat-rattache-transport-piece-ouvrable.html`
- `images-module-1d/images-module-23-E23.6-menu-etablissement-paiement-en-ligne.html`
- `images-module-1d/images-module-23-N23.1-compte-a-reconnecter.html`
- `images-module-1d/images-module-23-N23.1-compte-branche.html`
- `images-module-1d/images-module-23-N23.1-compte-coupe-d-office.html`
- `images-module-1d/images-module-23-N23.1-compte-coupe.html`
- `images-module-1d/images-module-23-N23.1-compte-en-attente-de-verification.html`
- `images-module-1d/images-module-23-N23.1-compte-en-erreur.html`
- `images-module-1d/images-module-23-N23.1-compte-non-branche.html`
- `images-module-1d/images-module-23-N23.1-compte-poste-reconnu.html`
- `images-module-1d/images-module-23-N23.1-versements.html`
- `images-module-1d/images-module-23-N23.2-notifications-vide.html`
- `images-module-1d/images-module-23-N23.2-notifications.html`
- `images-module-1d/images-module-23-N23.6-fenetre-brancher-le-compte.html`
- `images-module-1d/images-module-23-N23.6-fenetre-brancher-titulaire-refuse.html`
- `images-module-1d/images-module-23-N23.6-fenetre-changer-le-secret.html`
- `images-module-1d/images-module-23-N23.6-fenetre-couper-le-compte.html`
- `images-module-1d/images-module-23-N23.6-fenetre-double-authentification.html`
- `images-module-1d/images-module-23-N23.7-page-introuvable.html`

**Montre** : menu du panneau du propriétaire sans « Caisse ».
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; bande : supprimer la ligne « Retiré · « Caisse » … » (la correction n'a plus lieu) ; À VÉRIFIER : société suspendue ou établissement cédé, garder « Caisse » seulement si le menu d'un vendeur la garde en lecture seule ; modèle : la copie « depart-… » voisine, pour l'entrée « Caisse » seule (ne pas reprendre son entrée « Charges de l'établissement », retirée à dessein).
- `images-module-1d/images-module-23-N23.1-compte-societe-suspendue.html`

**Montre** : menu du panneau du propriétaire sans « Caisse ».
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; À VÉRIFIER : société suspendue ou établissement cédé, garder « Caisse » seulement si le menu d'un vendeur la garde en lecture seule.
- `images-module-1d/images-remises-p1-p2-PR5-lecture-seule-cede.html`
- `images-module-1d/images-remises-p1-p2-PR5-lecture-seule-suspendu.html`
- `images-module-2c/PR5-lecture-seule-cede.html`
- `images-module-2c/PR5-lecture-seule-suspendu.html`

**Montre** : menu du panneau du propriétaire sans « Caisse ».
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; bande : supprimer la ligne « Retiré · « Caisse » … » (la correction n'a plus lieu).
- `images-module-20/F20.5-N9.4-facture-recue-a-traiter-document-lu.html`
- `images-module-20b/F20b.3-X9.9-achat-rattache-transport-piece-ouvrable.html`
- `images-module-23/N23.1-compte-a-reconnecter.html`
- `images-module-23/N23.1-compte-branche.html`
- `images-module-23/N23.1-compte-coupe-d-office.html`
- `images-module-23/N23.1-compte-coupe.html`
- `images-module-23/N23.1-compte-en-attente-de-verification.html`
- `images-module-23/N23.1-compte-en-erreur.html`
- `images-module-23/N23.1-compte-non-branche.html`
- `images-module-23/N23.1-compte-poste-reconnu.html`
- `images-module-23/N23.1-versements.html`
- `images-module-23/N23.2-notifications-vide.html`
- `images-module-23/N23.2-notifications.html`
- `images-module-23/N23.6-fenetre-brancher-le-compte.html`
- `images-module-23/N23.6-fenetre-brancher-titulaire-refuse.html`
- `images-module-23/N23.6-fenetre-changer-le-secret.html`
- `images-module-23/N23.6-fenetre-couper-le-compte.html`
- `images-module-23/N23.6-fenetre-double-authentification.html`
- `images-module-23/N23.7-page-introuvable.html`

**Montre** : menu du panneau du propriétaire sans « Caisse ».
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; écran d'une API refusée (api-et-webhooks.md) : sans objet, à retirer plutôt qu'à redessiner.
- `images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html`

**Montre** : texte « Vous ne vendez pas ».
**Change** : ÉCRAN À RETIRER : cas sans objet (le propriétaire vend) et API publique refusée (api-et-webhooks.md) ; l'ôter de l'index du module et de ses liens.
- `images-module-22/N22.3-creer-un-jeton-proprietaire-sans-vente.html`

**Montre** : menu du panneau du propriétaire sans « Caisse ».
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; bande : supprimer la ligne « Retiré · « Caisse » … » (la correction n'a plus lieu) ; À VÉRIFIER : société suspendue ou établissement cédé, garder « Caisse » seulement si le menu d'un vendeur la garde en lecture seule.
- `images-module-23/N23.1-compte-societe-suspendue.html`

**Montre** : tableau de bord du cabinet sans « Nouvelle facture ».
**Change** : cabinet : ajouter le geste de facturation « Nouvelle facture » (le propriétaire facture d'office), sans « Caisse » ; « Devis », « Les caisses » et « Nouveau devis » relèvent du lot W28 (cabinets.md, « Ce que voit un cabinet »).
- `images-module-26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses.html`

**Montre** : menu du panneau du propriétaire sans « Caisse », bande qui cite la case ou la règle.
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; bande : ôter « que la case soit cochée ou non ».
- `images-module-26/N26.20-devis-panneau-etablissement-vue-s-haddad-proprie.html`

**Montre** : menu du panneau du propriétaire sans « Caisse », bande qui cite la case ou la règle.
**Change** : propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu ; bouton « Nouveau paiement » ajouté ; bande « Nouveau paiement n'est pas montré » à supprimer.
- `images-module-26/N26.20-paiements-panneau-etablissement-vue-s-haddad-pro.html`

### Copies « Tel qu'il est » (19, à ne pas redessiner)

- (b) `images-module-08/depart-E8.8-creer-un-etablissement.html`
- (c) `images-module-11/depart-E11.1-tableau-de-bord-du-proprietaire.html`
- (c) `images-module-12/depart-E12.4-livre-de-police-de-nantes.html`
- (c) `images-module-12/depart-E12.4-nouveau-depot-nantes.html`
- (b) `images-module-12/depart-E12.6-creer-un-etablissement.html`
- (c) `images-module-12/depart-E12.6-tableau-de-bord-de-nantes.html`
- (b) `images-module-1c/depart-images-module-2-T1-transmission-proposition.html`
- (b) `images-module-1c/depart-images-module-2-T2-transmission-refus.html`
- (b) `images-module-1c/depart-images-module-2-T5-transmission-adresse-changee.html`
- (b) `images-module-1c/depart-images-module-2-T5-transmission-adresse-prise.html`
- (b) `images-module-1c/depart-images-module-2-T5-transmission-mot-de-passe.html`
- (b) `images-module-1c/depart-images-module-2-T6-transmission-mot-de-passe-identifiant.html`
- (b) `images-module-1c/depart-images-module-2-T7-transmission-caisse-ouverte.html`
- (c) `images-module-1d/depart-images-module-12-E12.6-a-faire-depots.html`
- (c) `images-module-1d/depart-images-remises-p1-p2-B-autorisations-vendeur-occasion.html`
- (c) `images-module-23/depart-E23.9-a-faire-etablissement-proprietaire.html`
- (b) `images-module-24/depart-E24.5-creation-derniere-etape-apres-la-validation.html`
- (b) `images-module-24/depart-E24.5-creation-derniere-etape-avant-la-validation.html`
- (c) `images-module-26/depart-F26.20-menu-du-compte-panneau-proprietaire.html`

## Hors du relevé (non comptés)

- `images-remises-p1-p2/` : 10 pages d'origine remises citent la case (A-creation, -bulle, -etape-1, -etape-3, -etape-4, B-cocher-je-vends, B-equipe, C1, C2, C4) ; les pages corrigées à part sont dans `images-module-1d`.
- `site-public/SP2-ce-que-fait-piliqi.html` : « le propriétaire ne vend que là où il coche « Je vends moi-même ici » » : phrase à ôter ou à récrire (page publique).
- `donnees-fixes-des-images.md` l. 47 (Claire D., case cochée) ; `MODULE-1.md`.
- Textes des modules qui citent la case : `LISEZMOI` de `images-module-06`, `07`, `1`, `2`, `22`, `1d` (B, D, E, ECH-W20o) et `images-module-2/TEXTES.md` ; `images-remises-p1-p2/remise.json`.
- Pages du cabinet qui montrent « Caisse » sans citer la case (lot W28) : `images-module-1d/NC3-factures-d-achat-recues-cabinet.html`, `images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet.html` et `-apres`, `N2c-retirer-poste-etablissement-cabinet-fenetre.html` et `-apres`.
- La maquette cliquable et la maquette jouable (`maquette/demo`) n'ont pas été relevées.

## Méthode

Texte de chaque page HTML extrait et cherché (« moi-même », frise « Votre vente », « sauf celui de vendre ») ; menu de chaque page lu pour trouver le propriétaire d'une entreprise sans « Caisse » dans le panneau d'un établissement ; accès rapides comparés au tableau de bord d'un vendeur ; case repérée par son titre, sa légende ou sa case à cocher. Pages non regardées en image.
