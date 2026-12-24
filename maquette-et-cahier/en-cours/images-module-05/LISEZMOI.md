# Partie 5 : images des écrans, à faire accepter par l’éditeur

94 pages dessinées pour la partie 5 (produits, achats et stock) : 31 pages d’écrans nouveaux, 47 pages d’ajouts à des écrans existants et 16 pages de corrections proposées, soit 376 images. Ce sont des images : aucun code n’est écrit. Rien ne remplace les règles de `.claude/rules/` ni l’étude de la partie 5 ; en cas d’écart, elles priment. Les décisions de l’étude, D1 à D7, portent les numéros R50 à R56 du cahier 4 : les bandes d’annotation citent R50 à R56.

## Comment lire ce dossier

- `index.html` montre les images, en trois groupes : écrans nouveaux, ajouts aux écrans existants, corrections proposées. Chaque image est dans un simple `<div class="cadre">`, sans chargement différé et sans défilement de côté.
- Chaque page HTML est autonome, du même nom que ses images, sans script ni appel extérieur ; la police Inter est intégrée et les icônes sont en SVG dans la page. Les fenêtres sont dessinées ouvertes, la page derrière elles est `inert`.
- Chaque page existe en mode clair et sombre, à 1 280 et à 390 px, en WebP sans perte au facteur 2 : `<page>-<clair|sombre>-<1280|390>.webp`.
- Les écrans nouveaux sont dessinés dans le style des modules 1 à 3 (`module-5.css` n’ajoute que ce qui manquait aux feuilles de style existantes, qui restent inchangées). Les ajouts et les corrections gardent la page existante figée telle que la maquette la rend : aucun écran existant n’est redessiné. L’ajout est entouré d’un liseré en tirets avec l’étiquette « Ajout » ; la correction est encadrée avec l’étiquette « Correction proposée », et une phrase dit ce qui change (« Aujourd’hui : … Proposé : … »).
- Chaque page porte en tête une bande « Annotation de maquette · ne se code pas » qui dit ce que montre l’écran et rappelle la décision de l’étude qui s’y applique (R50 à R56, Q5.x, choix de Claude C12). Cette bande n’est pas un écran.
- Aucun écran n’appelle le serveur pour un geste qui ne change que l’affichage ; le mot « magasin » n’apparaît nulle part : PILIQI parle d’établissements. Rien dans le panneau d’un établissement ne laisse deviner un autre établissement ni une autre société ; seul l’espace de la société nomme ses établissements (N5.8 société, N5.9, E5.13, E5.14).

## Données fictives

Dates à partir du 03/12/2027. Les SIREN et SIRET qui figurent sur les pages passent la clé de Luhn (vérifié par script sur toutes les pages, formes avec espaces et chaînes de 14 chiffres comprises) ; les numéros de TVA étrangers ont le bon format et sont d’exemple. Adresses e-mail en `@exemple.fr`. Aucune vraie entreprise ni vraie personne. La société est « Mobile Express », les établissements ceux de la maquette (Montreuil · Croix-de-Chavaux, Vincennes · Château, Paris · Oberkampf) ; « Lyon · Presqu’île » (restauration) et « Nantes · Commerce » (inventaire d’ouverture) sont fictifs, comme les fournisseurs « Shenzhen Accessoires Ltd » et « Transports du Val ». Les montants, les coûts moyens, les seuils de revente à perte, les répartitions et les TVA sont calculés par script (`calculs.py`, avec des assertions) selon les règles : coût moyen au dix-millième, seuil = coût × (1 + TVA) arrondi au centime supérieur, répartition par cumul, tolérances de 0,02 € par ligne pour le HT et 1 centime par ligne du taux pour la TVA, conversion 1 800,00 USD × 0,93187450 = 1 677,37 €.

## Les pages

### Écrans nouveaux

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| N5.1 | `N5.1-article-fabrique.html` | La page « Nouvel article fabriqué » d’un établissement qui revend des articles : nom, référence et code-barres facultatifs, prix TTC et taux de TVA du territoire, contributions comprises dans le prix, et la bulle « i » qui dit qu’un article fabriqué n’a ni stock ni fournisseur. | Nouveau |
| N5.1 | `N5.1-article-fabrique-restauration.html` | Dans un établissement « Restauration » : deux taux, « Sur place » et « À emporter », proposés puis confirmés, et le menu à prix unique avec ses composants et leur prix à la carte. | Nouveau |
| N5.1 | `N5.1-menu-sans-composant.html` | Un menu à prix unique sans composant : l’alerte dit d’ajouter les composants et leur prix à la carte, sans eux le menu ne se vend pas. | Nouveau |
| N5.1 | `N5.1-reference-deja-prise.html` | Une référence qui existe déjà dans l’établissement : le message de la maquette actuelle, sous le champ, sans nommer l’autre produit. | Nouveau |
| N5.1 | `N5.1-modification-article-fabrique.html` | La fiche d’un article fabriqué en modification : les mêmes champs, « Enregistrer », « Annuler » et « Archiver » ; un article archivé se restaure. | Nouveau |
| N5.2 | `N5.2-inventaire-saisie.html` | La saisie d’un inventaire d’ouverture dans un établissement qui n’a encore rien vendu : numéro donné à la validation, date du comptage, note, une ligne par produit (quantité, coût unitaire, prix de vente proposé par le barème, valeur), le total HT, « Enregistrer le brouillon » et « Valider l’inventaire ». | Nouveau |
| N5.2 | `N5.2-inventaire-validation.html` | La fenêtre « Valider l’inventaire » : les produits entrent en stock au coût saisi, un inventaire validé ne se modifie plus ; le nombre de produits, d’unités et le total HT. | Nouveau |
| N5.2 | `N5.2-apres-premiere-vente.html` | Un établissement qui a déjà vendu un produit suivi en stock : la page dit qu’un inventaire d’ouverture n’est plus possible et que les produits entrent désormais par les factures d’achat. | Nouveau |
| N5.3 | `N5.3-avoir-recherche.html` | La fenêtre ouverte par le bouton « Nouvel avoir fournisseur » de la liste : recherche d’une facture d’achat validée de l’établissement (n° PILIQI, n° du fournisseur, fournisseur, date), puis « Continuer ». | Nouveau |
| N5.3 | `N5.3-aucune-facture.html` | Aucune facture d’achat validée ne correspond : le message de la règle, « Continuer » est grisé. | Nouveau |
| N5.3 | `N5.3-avoir-avec-retour.html` | La page de l’avoir sur une facture choisie : date du retour, quantités retournées ligne par ligne, totaux avec la TVA proposée, et la note du fournisseur facultative (n°, date, pièce) ; sans note, l’avoir reste « Note d’avoir à recevoir ». | Nouveau |
| N5.3 | `N5.3-avoir-sans-retour.html` | Un avoir sans retour (rabais, ristourne, escompte obtenu après coup) : un montant HT par ligne remplace la quantité ; la baisse de la valeur du stock est calculée au prorata de ce qui reste en stock. | Nouveau |
| N5.4 | `N5.4-douane.html` | La fenêtre « Déclaration en douane » d’un achat importé : n° et date de la déclaration, taux de change à huit décimales, droits de douane, base et TVA autoliquidée recopiées par taux, pièce, et le rappel du mois de la TVA. | Nouveau |
| N5.4 | `N5.4-douane-avoir-deja.html` | Un achat déjà visé par un avoir fournisseur : le coût ne se corrige plus, mais la TVA de la déclaration s’enregistre quand même. | Nouveau |
| N5.4 | `N5.4-douane-lecture-seule.html` | Une déclaration déjà enregistrée : les champs sont en lecture seule, « Fermer » seul. | Nouveau |
| N5.5 | `N5.5-frais.html` | La fenêtre « Rattacher une facture de frais » depuis la fiche d’un achat validé : facture du transporteur (fournisseur, n°, date, HT, TVA par taux, pièce) et l’aperçu de la répartition de son HT entre les lignes, au centime. | Nouveau |
| N5.5 | `N5.5-frais-deja-rattachee.html` | Une facture de frais déjà rattachée à un achat : refus, « Rattacher » grisé. | Nouveau |
| N5.6 | `N5.6-regulariser-choix.html` | La fenêtre « Régulariser la TVA étrangère » : le montant de TVA étrangère recopié, trois choix (facture rectificative reçue, remboursement obtenu, autre) et « Noter la régularisation » ; après la note l’achat sort de la liste. | Nouveau |
| N5.6 | `N5.6-regulariser-autre-motif.html` | Le choix « Autre » sans motif : le motif est obligatoire, l’erreur est sous le champ. | Nouveau |
| N5.7 | `N5.7-note-davoir.html` | La fenêtre « Noter la note d’avoir » sur la fiche d’un avoir « Note d’avoir à recevoir » : n°, date, pièce, HT et TVA de la note à côté des montants proposés par PILIQI, les tolérances, la case « Note nette de taxe » et la phrase sur le mois de la TVA. | Nouveau |
| N5.7 | `N5.7-note-ecart.html` | La TVA de la note (1,90 €) s’écarte de plus d’un centime de celle de PILIQI (1,72 €) : confirmation, puis la marque « TVA à vérifier ». | Nouveau |
| N5.7 | `N5.7-note-numero-deja-note.html` | Le même n° de note est déjà noté pour cette facture d’achat : refus, sous le champ. | Nouveau |
| N5.7 | `N5.7-note-mois-declare.html` | La note date d’un mois déjà déclaré : la TVA diminue au mois en cours, dit la phrase de la fenêtre. | Nouveau |
| N5.7 | `N5.7-note-nette-de-taxe.html` | Une note « nette de taxe » : aucune TVA de la note, aucune TVA déductible ne diminue. | Nouveau |
| N5.8 | `N5.8-etat-du-stock.html` | La fenêtre « État du stock à une date », ouverte depuis le menu « ⋯ » de « Produits » : la date (la fin du dernier exercice proposée), PDF ou Excel, « Seulement les produits en stock », l’aperçu (nombre de produits, valeur HT, produits en négatif) et la phrase sur le grand livre. | Nouveau |
| N5.8 | `N5.8-etat-du-stock-aucun-stock.html` | Une date avant le premier mouvement de stock de l’établissement : « Aucun stock à cette date. », « Télécharger » grisé. | Nouveau |
| N5.8 | `N5.8-etat-du-stock-date-a-venir.html` | Une date à venir : refus sous le champ, « Télécharger » grisé. | Nouveau |
| N5.8 | `N5.8-etat-du-stock-societe.html` | Dans l’espace de la société (vert), pour qui voit tous les établissements choisis : la même fenêtre, avec la valeur de chaque établissement et le total. | Nouveau |
| N5.9 | `N5.9-carte-achats-a-verifier.html` | La carte « Achats à vérifier : 4 factures semblent saisies deux fois » dans l’« À faire » de l’espace de la société, avec « Voir la liste » ; sans doublon, la carte ne se montre pas. | Nouveau |
| N5.9 | `N5.9-achats-a-verifier-liste.html` | La fenêtre de la carte : pour chaque paire, le fournisseur, le n° du fournisseur, le montant TTC, et pour chaque pièce l’établissement ou « Charge de la société », la date et « Ouvrir » ; « C’est vérifié » par paire. | Nouveau |
| N5.9 | `N5.9-achats-a-verifier-cest-verifie.html` | Le geste « C’est vérifié » : un motif facultatif, inscrit au journal d’audit ; la paire ne revient plus dans l’« À faire ». | Nouveau |

### Ajouts aux écrans existants

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| E5.1 | `E5.1-liste-produits.html` | La liste « Produits » avec ce qui lui manquait : la tuile « Archivés », les filtres « Type » et « Prix », les puces « Article fabriqué » et « Prix à revoir », la colonne « Dernière vente », « Nouvel article fabriqué » et le menu « ⋯ » (exporter, état du stock à une date). | Ajout |
| E5.1 | `E5.1-liste-produits-menu-ouvert.html` | Le menu « ⋯ » de la liste ouvert (exporter, état du stock à une date) et celui d’une ligne (archiver ; un produit archivé se restaure). | Ajout |
| E5.1 | `E5.1-liste-produits-archives.html` | La tuile « Archivés » choisie : les fiches archivées avec leur puce « Archivé » et le geste « Restaurer ». | Ajout |
| E5.1 | `E5.1-liste-produits-vide.html` | Une liste sans produit : le message dit que les produits naissent des factures d’achat, de l’inventaire d’ouverture et du livre de police ; les articles fabriqués se créent ici. | Ajout |
| E5.1 | `E5.1-liste-produits-sans-valeur.html` | Un vendeur, qui n’a pas « Produits : voir la valeur totale du stock » : ni tuile « Valeur du stock », ni colonne de marge ; les filtres et la colonne « Dernière vente » restent, et aucun bouton de création. | Ajout |
| E5.1 | `E5.1-liste-produits-lecture-seule.html` | Une société suspendue : la liste se consulte, aucun bouton ne crée ni n’archive ; le bandeau dit pourquoi. | Ajout |
| E5.2 | `E5.2-fiche-produit-mouvements.html` | La fiche d’un produit avec les onglets « Mouvements », « Achats » et « Prix » ; l’onglet « Mouvements » garde le tableau de la maquette actuelle et lui ajoute l’auteur, le coût unitaire, la quantité et la valeur après chaque mouvement. | Ajout |
| E5.2 | `E5.2-fiche-produit-achats.html` | L’onglet « Achats » : chaque ligne d’achat validée du produit (date, fournisseur, achat, quantité, PU HT net, coût d’entrée) et ce qui en a été retourné. | Ajout |
| E5.2 | `E5.2-fiche-produit-prix.html` | L’onglet « Prix » : chaque prix de vente avec sa date, son auteur et son origine, et « Prix le plus bas des 30 derniers jours ». | Ajout |
| E5.2 | `E5.2-fiche-produit-prix-a-revoir.html` | La puce « Prix à revoir » sur le prix de vente, le seuil de revente à perte (coût d’entrée × (1 + TVA), arrondi au centime supérieur) et « Appliquer le prix du barème » ; le prix ne change jamais tout seul. | Ajout |
| E5.2 | `E5.2-fiche-produit-sans-valeur.html` | Un vendeur : la fiche et ses onglets, sans coût moyen, sans seuil de revente à perte, sans valeur ; les mouvements montrent seulement l’auteur et la quantité après. | Ajout |
| E5.3 | `E5.3-modification-produit.html` | La modification d’un produit : « Éco-contribution DEEE » et « Copie privée » (comprises dans le prix), « Denrée alimentaire ou aliment pour animaux de compagnie revendu en l’état au consommateur » et « Prix imposé (livre) ». | Ajout |
| E5.3 | `E5.3-modification-produit-sous-le-seuil.html` | Un prix saisi sous le seuil : l’avertissement de la règle et le seuil ; l’enregistrement reste possible (exceptions de la loi), il s’inscrit au journal d’audit. | Ajout |
| E5.3 | `E5.3-modification-produit-denree.html` | Les deux cases cochées : la denrée alimentaire majore le seuil de 10 % jusqu’au 15/04/2028 ; un prix imposé n’est jamais proposé par le barème. | Ajout |
| E5.4 | `E5.4-liste-achats.html` | La liste « Factures d’achat » avec ce qui lui manquait : quatre tuiles (dédouanement à compléter, TVA étrangère à régulariser, TVA à vérifier, facture à recevoir), les filtres « Nature » et « Refusée ou contestée », la nature et la monnaie sous chaque numéro, et les puces d’état. | Ajout |
| E5.4 | `E5.4-liste-achats-vide.html` | Une liste sans facture d’achat : le message dit que les produits entrent en stock à la validation de la première facture. | Ajout |
| E5.4 | `E5.4-liste-achats-lecture-seule.html` | Une société suspendue : la liste se consulte et se télécharge, aucune facture ne se crée ; le bandeau dit pourquoi. | Ajout |
| E5.6 | `E5.6-fiche-achat.html` | La fiche d’un achat avec ce qui lui manquait : la nature, la date de livraison, la monnaie, l’identité figée du fournisseur, le coût d’entrée de chaque ligne, ce qui en a été retourné (en orange), « Rattacher des frais » et « Modifier » grisé avec sa raison. | Ajout |
| E5.6 | `E5.6-fiche-achat-frais.html` | Une facture d’achat avec une facture de frais rattachée : sa section, la part de chaque ligne et le coût d’entrée qui en résulte, au dix-millième d’euro ; la puce « TVA à vérifier ». | Ajout |
| E5.6 | `E5.6-fiche-achat-a-recevoir.html` | Un achat reçu avant sa facture : la fiche dit que la TVA ne compte pas encore et propose « Joindre la facture ». | Ajout |
| E5.6 | `E5.6-joindre-la-facture.html` | La fenêtre « Joindre la facture » : numéro, date, pièce et montants de la facture reçue ; la TVA compte au mois de sa date, ou au mois en cours s’il est déjà déclaré. | Ajout |
| E5.5 | `E5.5-acquisition-ue.html` | Le formulaire avec la nature de l’achat (acquisition intracommunautaire), la date de livraison, exigée pour une acquisition, et la monnaie ; la TVA française de l’acquisition est calculée et dite en phrase grise. | Ajout |
| E5.5 | `E5.5-importation-usd.html` | Une importation facturée en dollars : la nature, la monnaie, le taux de change à huit décimales avec sa source, et le total converti en euros ; sans taux, la validation est bloquée. | Ajout |
| E5.5 | `E5.5-mentions-et-refus.html` | Valider sans le numéro ni la date de la facture du fournisseur est refusé, avec le message de la règle ; la bulle « i » liste les mentions dont dépend la déduction de la TVA. | Ajout |
| E5.5 | `E5.5-doublon-refuse.html` | La même facture du fournisseur saisie deux fois dans l’établissement : le refus donne le numéro de la première ; aucun autre établissement n’est jamais nommé. | Ajout |
| E5.5 | `E5.5-doublon-averti.html` | Un numéro qui ne diffère que par un tiret, une casse ou un espace : un avertissement, jamais un refus ; la facture s’enregistre en brouillon. | Ajout |
| E5.5 | `E5.5-totaux-par-taux.html` | Les totaux par taux que PILIQI propose, à côté de ceux de la facture du fournisseur : 1 centime d’écart sur la TVA passe sans rien demander. | Ajout |
| E5.5 | `E5.5-totaux-tva-a-verifier.html` | Une TVA de la facture éloignée du calcul de PILIQI : une confirmation est demandée, inscrite au journal d’audit ; le document porte ensuite la marque « TVA à vérifier », visible de tous ceux qui voient les achats. | Ajout |
| E5.5 | `E5.5-creer-produit.html` | Un produit inconnu se crée depuis la ligne de la facture : nom, référence, code-barres, taux, et le prix de vente TTC que propose le barème, jamais sous le seuil de revente à perte ; il reste modifiable. | Ajout |
| E5.5 | `E5.5-creer-produit-prix-impose.html` | Un produit à prix imposé (un livre) : son prix de vente se saisit, le barème ne le propose pas. | Ajout |
| E5.5 | `E5.5-code-barres.html` | Le champ « Code-barres » à côté de « Ajouter un produit » : le code scanné retrouve la fiche, qui s’ajoute à la facture. | Ajout |
| E5.5 | `E5.5-escompte-franchise.html` | L’escompte que la facture a déjà déduit se saisit en montant HT, avec sa bulle « i », et baisse le coût d’entrée ; en franchise en base, une phrase dit que la TVA entre dans le coût. | Ajout |
| E5.5 | `E5.5-tva-a-la-main.html` | Une TVA autoliquidée que PILIQI ne sait pas calculer se saisit à la main, avec l’autorisation « Achats : saisir la TVA à la main » et un motif obligatoire, inscrit au journal d’audit. | Ajout |
| E5.5 | `E5.5-facture-a-recevoir.html` | La case « Facture à recevoir » : le numéro et la date deviennent ceux du bon de livraison, les prix sont ceux attendus ; la phrase grise dit que la TVA comptera à la réception de la facture. | Ajout |
| E5.7 | `E5.7-liste-avoirs-fournisseur.html` | La liste « Avoirs fournisseur » avec « Nouvel avoir fournisseur », la tuile et le filtre « Note d’avoir à recevoir », les dates du retour et de la note sous chaque numéro, et la puce « Sans retour ». | Ajout |
| E5.7 | `E5.7-fiche-avoir-a-recevoir.html` | La fiche d’un avoir dont la note n’est pas arrivée : « À recevoir » à la place du numéro et le geste « Noter la note d’avoir ». | Ajout |
| E5.8 | `E5.8-liste-inventaires.html` | La liste des inventaires avec la colonne « Date du comptage » : le jour où le stock a été compté, qui peut précéder la validation. | Ajout |
| E5.8 | `E5.8-fiche-inventaire.html` | La fiche d’un inventaire avec la date du comptage et, sur chaque ligne, le produit en lien vers sa fiche. | Ajout |
| E5.9 | `E5.9-prix-de-vente.html` | Le barème avec, dans « Essayer le barème », le seuil de revente à perte du prix d’achat essayé et le coefficient des denrées alimentaires, lu seulement. | Ajout |
| E5.9 | `E5.9-prix-de-vente-lecture-seule.html` | Un compte sans « Prix de vente : régler » consulte le barème : champs et bouton grisés, une phrase dit pourquoi. | Ajout |
| E5.9 | `E5.9-essai-arrondi-au-dessus.html` | Un bénéfice nul : le prix exact, 22,49964 €, s’arrondirait à 22 €, sous le seuil de 22,50 € ; le barème passe à 23 € et le dit dans « Essayer le barème ». | Ajout |
| E5.10 | `E5.10-caisse-contributions-et-avertissements.html` | Une vente avec trois lignes : « dont éco-contribution » et « dont copie privée » sous la ligne (comprises dans le prix, jamais réduites par une remise), l’avertissement de vente sans stock et celui d’une remise sous le prix d’achat. | Ajout |
| E5.11 | `E5.11-tableau-de-bord-stock-a-surveiller.html` | Le tableau de bord d’un établissement avec « Stock à surveiller » (les produits sous leur seuil ou négatifs), la valeur du stock lue dans les totaux gardés, et la phrase du récapitulatif quotidien des alertes. | Ajout |
| E5.12 | `E5.12-telecharger-etat-du-stock.html` | Une section « État du stock à une date » : un jour passé ou le jour même, un téléchargement en PDF ou en CSV ; aucun document n’est créé pour autant. | Ajout |
| E5.12 | `E5.12-telecharger-pieces-originales.html` | Dans « Format et téléchargement » de la société, la case « Joindre les pièces originales des fournisseurs », pour le propriétaire seul. | Ajout |
| E5.13 | `E5.13-achats-et-depenses-factures-d-achat.html` | La liste des achats de la société avec les factures d’achat de marchandises validées, leur origine « Facture d’achat » et le nom de leur établissement, chacune menant à l’achat dans son établissement, et le lien vers « Achats à vérifier ». | Ajout |
| E5.14 | `E5.14-stock-et-occasions-valeur-du-stock.html` | La page « Stock et occasions » de la société avec la valeur du stock des marchandises de chaque établissement de la portée du compte, lue dans les totaux gardés, et le lien « État du stock à une date ». | Ajout |

### Corrections proposées

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| F5.1 | `F5.1-liste-nouvel-article-fabrique.html` | Le bouton de la liste des produits. | Correction proposée |
| F5.1 | `F5.1-modification-sans-suivi-de-stock.html` | La section « Stock » de la fiche en modification. | Correction proposée |
| F5.2 | `F5.2-fournisseur-en-lecture-seule.html` | Le champ « Fournisseur » de la fiche en modification. | Correction proposée |
| F5.4 | `F5.4-code-barres-avertissement.html` | Le champ « Code-barres » de la fiche. | Correction proposée |
| F5.13 | `F5.13-stock-actuel-fiche.html` | L’aide sous « Stock actuel » de la fiche en modification. | Correction proposée |
| F5.6 | `F5.6-formules-d-arrondi.html` | Le choix « Formule d’arrondi » du barème. | Correction proposée |
| F5.7 | `F5.7-tva-par-taux.html` | Le total et la TVA de la saisie d’une facture d’achat. | Correction proposée |
| F5.17 | `F5.17-escompte-cout-d-entree.html` | Le champ « Escompte obtenu » de la saisie d’une facture d’achat. | Correction proposée |
| F5.8 | `F5.8-avoir-numero-facultatif.html` | Le numéro de l’avoir du fournisseur, dans la fenêtre de l’avoir. | Correction proposée |
| F5.9 | `F5.9-mouvements-grand-livre.html` | La liste des mouvements de stock de la fiche d’un produit. | Correction proposée |
| F5.10 | `F5.10-bouton-nouvel-avoir-fournisseur.html` | L’en-tête de la liste des avoirs fournisseur. | Correction proposée |
| F5.11 | `F5.11-inventaire-bouton-actif.html` | Le bouton « Nouvel inventaire d’ouverture » de la liste. | Correction proposée |
| F5.13 | `F5.13-bandeau-inventaire.html` | Le bandeau de la liste des inventaires. | Correction proposée |
| F5.19 | `F5.19-numero-d-inventaire.html` | Le numéro de l’inventaire dans la liste, remis comme dans la maquette (« INV-MTR-2027-0001 ») : aucune règle ne le met sur six chiffres. | Remis comme dans la maquette |
| F5.18 | `F5.18-brouillon-chez-un-grossiste.html` | Le fournisseur du brouillon de la liste des factures d’achat. | Correction proposée |
| F5.20 | `F5.20-liste-vide-des-produits.html` | Le message d’une liste de produits sans produit. | Correction proposée |

## Choix par défaut pour les questions ouvertes

Chaque question est dessinée avec la réponse « a » de l’étude, sans que l’éditeur ait encore tranché. Si l’éditeur choisit une autre réponse, les écrans concernés sont à refaire. Chaque page concernée le dit dans sa bande d’annotation (« Q5.x, choix par défaut a : … »).

| Question | Choix dessiné (a) | Où il se voit |
|---|---|---|
| Q5.1 | Quantités entières : aucun champ de poids, de volume ni de longueur ; le vrac se vend en conditionnements. | N5.1, N5.2 |
| Q5.2 | Une fiche par variante (taille, couleur), sans regroupement. | N5.1 |
| Q5.3 | Les étiquettes de prix attendent la partie 19. **N5.10 n’est donc pas dessiné.** | aucun écran |
| Q5.4 | Un achat « Facture à recevoir » se valide à la réception du bon de livraison : le stock entre au coût attendu, sa TVA ne compte pas ; elle compte quand la facture est jointe. **N5.11 n’est donc pas dessiné** ; la case et « Joindre la facture » le sont (E5.4, E5.5, E5.6). | E5.4, E5.5, E5.6 |
| Q5.5 | Stock à surveiller aussitôt dans PILIQI, un e-mail récapitulatif par jour. | E5.11 |
| Q5.6 | Puce « Prix à revoir » après un achat plus cher, sans rien changer ; « Appliquer le prix du barème » à la main. | E5.1, E5.2 |
| Q5.7 | Avertissement sans refus pour une remise sous le prix d’achat. | E5.10, E5.3 |
| Q5.8 | Onglet « Prix » de la fiche, avec le prix le plus bas des 30 derniers jours. | E5.2 |

**C12, question laissée ouverte, parce qu’un avoir fournisseur sans retour irait contre la décision de l’éditeur de `achats-et-stock.md` (un avoir fournisseur rend des marchandises) ; la page garde son dessin et sa bande le dit.** L’avoir fournisseur sans retour (rabais, ristourne, escompte obtenu après coup) élargit une règle de l’éditeur : il est permis, sur le HT restant de la ligne ; il baisse le coût de ce qui reste en stock, et le reste est un rabais sur des marchandises déjà vendues (exemple : 30,00 € HT sur une ligne dont 10 pièces sur 17 restent en stock, soit 17,65 € de baisse de valeur et 12,35 € sur des produits vendus). Il est dessiné à part, dans `N5.3-avoir-sans-retour.html`, pour qu’on le retire sans toucher au reste.

Autres choix de Claude, à confirmer : la « Note d’avoir à recevoir » se signale dans l’« À faire » comme un document du fournisseur manquant, sans délai de 30 jours (l’étude en proposait un) ; l’« À faire » lui-même n’est pas redessiné, la tuile « Note d’avoir à recevoir » de la liste des avoirs fournisseur (E5.7) en tient lieu ; l’état du stock à une date refuse une date à venir ; dans la liste des factures d’achat (E5.4), la nature, la monnaie et les puces d’état se montrent sous le numéro, et dans celle des avoirs fournisseur (E5.7) les dates du retour et de la note, pour que le tableau ne dépasse pas la largeur de l’écran.

## Ce qui n’est pas dessiné, et pourquoi

- **N5.10** (étiquettes de prix) : Q5.3, choix a, elles attendent la partie 19. **N5.11** (réception de marchandises sans facture) : Q5.4, choix a, la facture à recevoir se saisit dans la saisie d’achat et se joint sur la fiche (E5.5, E5.6) ; aucun écran de plus.
- **N5.1, page fermée** : un établissement fermé refuse la création par la page générique de refus de la maquette, qui n’est pas redessinée.
- **E4.11 / « + fournisseur »** : le module 4 a déjà dessiné E4.11 et la fenêtre de création d’un fournisseur ; les pages de saisie d’une facture d’achat (E5.5) n’en redessinent pas le « + ».
- **N5.3, état « ligne déjà retournée »** : aucune donnée figée n’a de ligne déjà retournée ; l’état n’est pas dessiné.
- **Inventaire, ligne « Objet d’occasion »** : elle relève de la partie 12 (livre de police).
- **« Opération métier (CIBS L. 233-11) »** : n’existe que pour une société en franchise en base qui a déclaré sa profession ; non dessiné ; la case est à ajouter à la fiche d’un article fabriqué quand l’éditeur aura accepté cette partie.
- **F5.3** (majuscules de la référence) : la mise en majuscules ne se voit pas sur une image, aucune page. **F5.5** (taux de TVA du territoire) : déjà couvert par F3.14 du module 3, aucune page. **F5.12** (mot « magasin ») : aucune page figée ne contient ce mot, le code de la maquette dit déjà « établissement », aucune page. **F5.14** (encadrés « Proposé » de la démonstration) : retirés de toutes les pages figées. **F5.15** (gardes par autorisation) et **F5.16** (valeurs lues dans les totaux de stock) : sans effet visible, aucune page ; les états « sans autorisation » et « sans valeur » sont dessinés en E5.1, E5.2 et E5.9.
- **Restauration** : la caisse d’un établissement « Restauration » (taux selon « Sur place » ou « À emporter » sur chaque ligne) n’est pas dessinée en caisse (partie 6) ; les deux taux sont dessinés dans la fiche d’un article fabriqué (N5.1).

## Ce qui m’a surpris

- Aucune page de la maquette figée ne contient le mot « magasin » : F5.12 n’a donc pas de page.
- Le barème de la maquette ajoute 15,00 € HT sous 50 € : la phrase « Arrondi au-dessus : le prix le plus proche serait sous votre prix d’achat. » ne peut apparaître qu’avec un bénéfice nul, ce que dessine `E5.9-essai-arrondi-au-dessus` (18,7497 € HT, 22,49964 € TTC exact, seuil 22,50 €, 23 € proposé).
- Le choix « Formule d’arrondi » de la maquette (« Finir par ,90 », « Finir par ,99 », « À l’euro supérieur ») n’a aucun rapport avec les trois formules de la règle : c’est F5.6.
- Le fournisseur de la fiche d’un produit (Caisse Pro Solutions) n’est pas celui de son dernier achat (Reconditionneur Atlantique) dans la démonstration : F5.2 les aligne.
- Un navigateur sans interface montre les champs « date » à l’américaine : sur quelques pages (saisie d’achat, téléchargements) les champs date sont montrés en texte « jj/mm/aaaa », comme le fait un navigateur en français.
- Les lignes de démonstration ajoutées aux listes (n° 090 à 093 des achats, 009 et 010 des avoirs fournisseur, l’article fabriqué) ne modifient ni les tuiles existantes ni le pied des listes (« Affichage de 1 à 5 sur 5 », totaux), laissés tels que la maquette les montre ; chaque page le rappelle.

## Contrôles faits

- Chaque page, à 1 280 et à 390 px, clair et sombre : Inter chargée, aucun appel extérieur, aucun défilement de côté, aucune classe CSS sans règle, contraste du texte d’au moins 4,5 et des bordures d’au moins 3 dans les parties que je dessine, aucune étiquette « Ajout » ni « Correction proposée » qui recouvre un texte (par script, puis à l’œil sur les pages les plus chargées). La hauteur de chaque image reste sous la limite de 16 383 px du WebP.
- Tous les SIREN et SIRET des pages passent la clé de Luhn (le script signale trois suites de chiffres qui ne sont pas des SIREN ni des SIRET : deux codes-barres EAN-13 collés au numéro de stock de la cellule voisine, et le n° de TVA allemand d’exemple DE812345674, le même qu’au module 4) ; le n° de TVA allemand d’exemple s’écrit sans espaces ; aucune page ne contient « magasin ».
- Les textes copiés d’une règle le sont mot pour mot (vérifié par script dans `.claude/rules/` : un texte introuvable est rangé parmi les textes proposés) ; les textes que je propose sont recensés plus bas.

## Textes proposés par Claude (nouveaux, à faire accepter)

Les textes ci-dessous ne figurent pas mot pour mot dans une règle : je les propose (certains reprennent l’étude de la partie 5). Chacun est suivi du nombre de pages où il figure.

| Texte | Pages |
|---|---|
| PILIQI les propose d’après le territoire de l’établissement ; la fiche les garde une fois confirmés. | N5.1-article-fabrique-restauration et 1 autre(s) |
| Il se compose d’articles vendus aussi à la carte ; son prix TTC se partage entre eux. | N5.1-article-fabrique-restauration et 1 autre(s) |
| Prix à la carte des composants : 23,00 €. | N5.1-article-fabrique-restauration |
| Aucun composant. | N5.1-menu-sans-composant |
| Le prix de vente proposé suit le barème de l’établissement, arrondi par la formule choisie ; il ne descend jamais sous le seuil de revente à perte. | N5.2-inventaire-saisie et 1 autre(s) |
| Seules les factures d’achat validées de l’établissement sont proposées. | N5.3-avoir-recherche |
| Un avoir fournisseur se fait sur une facture d’achat validée de cet établissement. | N5.3-aucune-facture |
| Un montant HT remplace la quantité : aucune marchandise ne repart. | F5.8-avoir-numero-facultatif et 2 autre(s) |
| Note d’avoir du fournisseur | F5.8-avoir-numero-facultatif et 1 autre(s) |
| La note d’avoir du fournisseur | F5.8-avoir-numero-facultatif et 6 autre(s) |
| PDF ou photo, facultative : sans elle, l’avoir reste « Note d’avoir à recevoir ». | F5.8-avoir-numero-facultatif et 1 autre(s) |
| Sans note, l’avoir s’émet « Note d’avoir à recevoir » : le stock sort, aucune TVA ne diminue. | F5.8-avoir-numero-facultatif et 1 autre(s) |
| Il ne rend jamais plus que le HT restant de la ligne ; il baisse le coût de ce qui reste en stock, le reste est un rabais sur des marchandises vendues. | N5.3-avoir-sans-retour |
| La déclaration en douane | N5.4-douane et 1 autre(s) |
| PDF de la déclaration : sa TVA est celle que PILIQI recopie. | N5.4-douane et 1 autre(s) |
| Mois de la TVA : celui de la déclaration, décembre 2027. | N5.4-douane et 2 autre(s) |
| Le coût ne se corrige plus : un avoir fournisseur vise déjà cet achat. La TVA de la déclaration s’enregistre quand même. | N5.4-douane-avoir-deja |
| Déclaration enregistrée le 02/12/2027 par H. Perrin : elle ne se modifie plus. | N5.4-douane-lecture-seule |
| La facture du transporteur | N5.5-frais et 1 autre(s) |
| PDF ou photo de la facture de frais. | N5.5-frais et 1 autre(s) |
| Répartition des frais entre les lignes | N5.5-frais et 1 autre(s) |
| Le HT des frais se partage entre les lignes de l’achat selon leur valeur, au centime : il entre dans leur coût d’entrée. | N5.5-frais et 1 autre(s) |
| Une facture de transport rattachée à aucun achat se dépose dans les charges. | N5.5-frais et 1 autre(s) |
| Cette facture de frais est déjà rattachée à un achat de l’établissement. | N5.5-frais-deja-rattachee |
| Le fournisseur a corrigé sa facture : joignez la facture rectificative. | N5.6-regulariser-autre-motif et 1 autre(s) |
| La facture rectificative | N5.6-regulariser-choix |
| PDF ou photo. | N5.6-regulariser-choix |
| L’administration du pays a remboursé la TVA : indiquez la date. | N5.6-regulariser-autre-motif et 1 autre(s) |
| Un autre moyen : le motif est obligatoire. | N5.6-regulariser-autre-motif et 1 autre(s) |
| PDF ou photo de la note. | N5.7-note-davoir et 4 autre(s) |
| Tolérances : 0,02 € par ligne pour le HT, 1 centime par ligne du taux pour la TVA. | N5.7-note-davoir et 4 autre(s) |
| Le fournisseur n’a porté aucune TVA sur sa note : aucune TVA déductible ne diminue. | N5.7-note-davoir et 4 autre(s) |
| La TVA déductible diminue au mois de la date de la note, ou au mois en cours si ce mois est déjà déclaré. | N5.7-note-davoir et 3 autre(s) |
| La TVA de la note s’écarte de plus d’un centime de celle que PILIQI propose : confirmez, l’avoir sera marqué « TVA à vérifier ». | N5.7-note-ecart |
| Le mois d’octobre 2027 est déjà déclaré : la TVA diminue au mois en cours, décembre 2027. | N5.7-note-mois-declare |
| Pour votre comptable. | N5.8-etat-du-stock et 3 autre(s) |
| Pour le retravailler. | N5.8-etat-du-stock et 3 autre(s) |
| Aucun stock à cette date. | N5.8-etat-du-stock-aucun-stock |
| Établissements | N5.8-etat-du-stock-societe |
| 4 factures semblent saisies deux fois | N5.9-achats-a-verifier-cest-verifie et 2 autre(s) |
| Même fournisseur, même numéro de facture, même montant. | N5.9-achats-a-verifier-cest-verifie et 2 autre(s) |
| Ces factures du fournisseur sont saisies deux fois. Ouvrez chaque pièce, puis marquez la paire « C’est vérifié » : rien ne se supprime. | N5.9-achats-a-verifier-liste |
| Il s’inscrit au journal d’audit avec votre nom. | N5.9-achats-a-verifier-cest-verifie |
| Vos produits naissent de vos factures d’achat, de votre inventaire d’ouverture et du livre de police. | E5.1-liste-produits-vide et 1 autre(s) |
| Vos articles fabriqués se créent ici. | E5.1-liste-produits-vide et 1 autre(s) |
| Votre société est suspendue : vous consultez et téléchargez vos documents, rien ne s’écrit. Ils se conservent dix ans. | E5.1-liste-produits-lecture-seule et 1 autre(s) |
| Prix à revoir : le barème de l’établissement proposerait aujourd’hui 21,00 € TTC pour un coût de 9,7800 € HT, au lieu de 19,90 €. | E5.2-fiche-produit-prix-a-revoir |
| Saisissez votre première facture d’achat : ses produits entrent en stock à sa validation. | E5.4-liste-achats-vide |
| Facture à recevoir : le stock est entré au coût attendu ; la TVA ne compte pas encore. Elle comptera au mois de la facture, quand elle sera jointe. | E5.6-fiche-achat-a-recevoir et 1 autre(s) |
| La facture du fournisseur | E5.6-joindre-la-facture |
| PDF ou photo : votre cabinet comptable en a besoin pour la déduction de la TVA. | E5.6-joindre-la-facture |
| Sa TVA comptera quand la facture sera jointe. | E5.5-facture-a-recevoir et 1 autre(s) |
| TVA autoliquidée : PILIQI calcule la TVA française de cette acquisition, due et déductible. | E5.5-acquisition-ue |
| Les mentions dont dépend la déduction de la TVA : nom, adresse et n° de TVA du fournisseur, SIREN de votre société, date et numéro de la facture, désignation, quantité, prix HT, taux et montant de la TVA par taux. S’il en manque une, demandez une facture rectificative au fournisseur. | E5.5-mentions-et-refus |
| Cette facture du fournisseur est déjà saisie dans cet établissement, sous le n° ACH-MTR-2027-000089. | E5.5-doublon-refuse |
| Cette facture du fournisseur ressemble à une facture déjà saisie dans cet établissement, sous le n° ACH-MTR-2027-000089 : vérifiez avant de valider. | E5.5-doublon-averti |
| La TVA de la facture s’écarte de 0,46 € du calcul de PILIQI, au-delà de la tolérance : confirmez-vous ces montants ? Le document sera marqué « TVA à vérifier ». | E5.5-totaux-tva-a-verifier |
| Un livre à prix imposé se vend à son prix : le seuil de revente à perte ne s’y applique pas. | E5.5-creer-produit-prix-impose |
| L’escompte que la facture du fournisseur a déjà déduit : il baisse le coût d’entrée des lignes. Un escompte conditionnel, accordé seulement pour un paiement rapide, ne se saisit pas ici. | E5.5-escompte-franchise |
| Vous êtes en franchise en base : la TVA de cette facture n’est pas déductible, elle entre dans le coût d’entrée de chaque produit. | E5.5-escompte-franchise |
| Vous consultez le barème : le régler demande l’autorisation « Prix de vente : régler ». | E5.9-prix-de-vente-lecture-seule |
| Le stock de ce produit est suivi : il a été créé par une facture d’achat, un inventaire d’ouverture ou le livre de police. | F5.1-modification-sans-suivi-de-stock |
| Celui de sa dernière facture d’achat validée. Il change avec un nouvel achat. | F5.2-fournisseur-en-lecture-seule |
| Ce code-barres est déjà celui de Câble USB-C 1 m : vérifiez avant d’enregistrer. | F5.4-code-barres-avertissement |
| Il ne se modifie pas ici : il bouge par vos achats, vos ventes, vos avoirs, vos avoirs fournisseur, votre inventaire d’ouverture et le livre de police. | F5.13-stock-actuel-fiche |
| Déduit sur la facture : il baisse le coût d’entrée des lignes. | F5.17-escompte-cout-d-entree |
| Sans le numéro de la note, l’avoir s’émet « Note d’avoir à recevoir » : aucune TVA ne diminue avant qu’elle soit notée. | F5.8-avoir-numero-facultatif |
| L’inventaire d’ouverture de l’établissement est validé : le stock bouge désormais par vos achats, vos ventes, vos avoirs, vos avoirs fournisseur et le livre de police. | F5.13-bandeau-inventaire |
| Carte microSD 128 Go : il en reste 1, la vente en demande 2. Vous pouvez continuer : le stock passera à −1 et un avertissement vous le rappellera. | E5.10-caisse-contributions-et-avertissements |
| Un e-mail récapitulatif des alertes du jour part chaque soir ; une alerte ne se répète pas le même jour pour le même produit. | E5.11-tableau-de-bord-stock-a-surveiller |
| Les PDF et photos des factures reçues, rangés par fournisseur. Réservé au propriétaire de la société. | E5.12-telecharger-pieces-originales |

## Remise et redessins du 13/12/2026

Décisions de l’éditeur du 13/12/2026 appliquées à ce dossier.

- **F5.19 (numéro d’inventaire)** : remis comme dans la maquette. Aucune règle de `.claude/rules/` ne numérote l’inventaire d’ouverture ; les six chiffres de `documents-de-vente.md` valent pour les documents de vente. La correction reste une question, non appliquée.
- **N5.3 (avoir sans retour, C12)** : non redessiné ; la question reste ouverte parce que la recommandation irait contre la décision de l’éditeur de `achats-et-stock.md` ; sa bande le dit.
- **Avant et après** : chaque écran de la page de revue qui touche un écran existant montre « Tel qu’il est » à côté de « Ce que je vais faire » ; chaque ligne « Changé » ou « Refait » cite sa règle, et une différence sans règle est remise comme dans la maquette (« Remis comme dans la maquette »).

## Reprise des règles

Les textes écrits mot pour mot dans les règles :

| Règle | Texte | Page |
|---|---|---|
| prix-et-tva.md | Une remise ne réduit pas l’éco-contribution ni la copie privée. | N5.1-article-fabrique |
| prix-et-tva.md | Ce prix est sous votre prix d’achat : la revente à perte est interdite, sauf exceptions (fin de série, cessation d’activité…). | E5.3-modification-produit-sous-le-seuil |
| achats-et-stock.md | Saisissez le numéro et la date de la facture du fournisseur : ils sont sur sa pièce. | E5.5-mentions-et-refus |
| prix-et-tva-des-achats.md | PILIQI accepte ces montants sans rien demander jusqu’à 0,02 € d’écart par ligne pour le HT et 1 centime par ligne du taux pour la TVA. | E5.5-totaux-par-taux |
| prix-et-tva.md | Arrondi au-dessus : le prix le plus proche serait sous votre prix d’achat. | E5.9-essai-arrondi-au-dessus |


## Balayage des données du 14/12/2026

- Données fixes · code-barres 3711884002828 → 2711884002827, préfixe 2 des usages restreints et clé recalculée (8 pages).
- Données fixes · code-barres 3711951113304 → 2711951113302, préfixe 2 des usages restreints et clé recalculée (8 pages).
- Données fixes · code-barres 3711952099042 → 2711952099049, préfixe 2 des usages restreints et clé recalculée (8 pages).
- Données fixes · code-barres 3712018223780 → 2712018223781, préfixe 2 des usages restreints et clé recalculée (8 pages).
- Données fixes · code-barres 3712019209518 → 2712019209517, préfixe 2 des usages restreints et clé recalculée (8 pages).
- Données fixes · code-barres 3712086319420 → 2712086319423, préfixe 2 des usages restreints et clé recalculée (2 pages).
- Données fixes · code-barres 3712086319581 → 2712086319584, préfixe 2 des usages restreints et clé recalculée (1 page).
- Données fixes · code-barres 3712086319703 → 2712086319706, préfixe 2 des usages restreints et clé recalculée (1 page).
- Données fixes · code-barres 3712086319987 → 2712086319980, préfixe 2 des usages restreints et clé recalculée (2 pages).
- Données fixes · code-barres 3712086319994 → 2712086319997, préfixe 2 des usages restreints et clé recalculée (8 pages).
- Données fixes · code-barres 3713831339465 → 2713831339468, préfixe 2 des usages restreints et clé recalculée (8 pages).
- Données fixes · code-barres 3713898449941 → 2713898449940, préfixe 2 des usages restreints et clé recalculée (8 pages).
- Données fixes · code-barres 3714000000015 → 2714000000011, préfixe 2 des usages restreints et clé recalculée (1 page).
- Données fixes · code-barres 3714165906107 → 2714165906104, préfixe 2 des usages restreints et clé recalculée (19 pages).
- Données fixes · code-barres 3714233016583 → 2714233016582, préfixe 2 des usages restreints et clé recalculée (9 pages).
- Images · 26 pages recapturées sur 26 modifiées (104 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : E5.1-liste-produits, E5.1-liste-produits-archives, E5.1-liste-produits-lecture-seule, E5.1-liste-produits-menu-ouvert, E5.1-liste-produits-sans-valeur, E5.2-fiche-produit-achats, E5.2-fiche-produit-mouvements, E5.2-fiche-produit-prix, E5.2-fiche-produit-prix-a-revoir, E5.2-fiche-produit-sans-valeur, E5.3-modification-produit, E5.3-modification-produit-denree, E5.3-modification-produit-sous-le-seuil, E5.5-code-barres, E5.5-creer-produit, E5.5-creer-produit-prix-impose, F5.1-liste-nouvel-article-fabrique, F5.1-modification-sans-suivi-de-stock, F5.13-stock-actuel-fiche, F5.2-fournisseur-en-lecture-seule, F5.4-code-barres-avertissement, F5.9-mouvements-grand-livre, N5.1-modification-article-fabrique, N5.8-etat-du-stock, N5.8-etat-du-stock-aucun-stock, N5.8-etat-du-stock-date-a-venir.
