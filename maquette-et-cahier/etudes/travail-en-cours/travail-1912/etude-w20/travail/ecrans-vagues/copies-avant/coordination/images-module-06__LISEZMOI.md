# Partie 6 : images des écrans, à faire accepter par l’éditeur

126 pages dessinées pour la partie 6 (ventes, paiements, avoirs, caisse sécurisée et clôtures) : 48 pages d’écrans nouveaux, 61 pages d’ajouts à des écrans existants et 17 pages de corrections proposées, soit 504 images, plus 18 images de départ en deux tailles (36 images). Ce sont des images : aucun code n’est écrit. Rien ne remplace les règles de `.claude/rules/` ni l’étude de la partie 6 ; en cas d’écart, elles priment.

## Comment lire ce dossier

- `index.html` montre les images, en trois groupes : écrans nouveaux, ajouts aux écrans existants, corrections proposées ; les images de départ viennent après, dans leur propre section. Chaque image est dans un simple `<div class="cadre">`, sans chargement différé et sans défilement de côté.
- Chaque page HTML est autonome, du même nom que ses images, sans script ni appel extérieur ; la police Inter est intégrée et les icônes sont en SVG dans la page. Les fenêtres sont dessinées ouvertes, la page derrière elles est `inert`.
- Chaque page existe en mode clair et sombre, à 1 280 et à 390 px, en WebP sans perte au facteur 2 : `<page>-<clair|sombre>-<1280|390>.webp`.
- Chaque page porte en tête une bande « Annotation de maquette · ne se code pas » : une ligne par point, qui commence par « Nouveau · », « Ajout · » ou « Correction proposée · » puis le repère, par la décision de l’étude qui s’y applique (« R57 · » à « R62 · », « D1 » à « D6 » de l’étude), par « C1 » (contradiction) ou par « Q6.n, choix par défaut a : … » quand la page dépend d’une question ouverte. Cette bande n’est pas un écran.
- **Dit une fois ici, pas sur chaque page** : les écrans nouveaux sont dessinés dans le style des modules 1 à 3 (`module-6.css` n’ajoute que ce qui manquait) ; les ajouts et les corrections gardent l’écran existant figé tel que la maquette le rend, et seule la partie encadrée est nouvelle : l’ajout est entouré d’un liseré en tirets avec l’étiquette « Ajout », la correction est encadrée avec l’étiquette « Correction proposée » et la bande dit « Aujourd’hui : … Proposé : … ». Aucun écran existant n’est redessiné.
- Aucun écran n’appelle le serveur pour un geste qui ne change que l’affichage ; le mot « magasin » n’apparaît nulle part : PILIQI parle d’établissements. Rien dans le panneau d’un établissement ne laisse deviner un autre établissement ni une autre société.

## Images de départ (convention nouvelle de la partie 6)

La partie 4 n’en avait pas. Pour chaque écran existant touché par un ajout, `depart-<repère>-<écran>-clair-<1280|390>.webp` montre l’écran tel que la maquette actuelle le rend, sans bande, sans ajout et sans correction, en mode clair seulement. Chacun a sa page HTML du même nom. Les listes longues sont coupées à huit lignes (comme dans les pages d’ajout) pour que l’image à 390 px reste sous la limite du WebP ; la maquette en montre vingt-cinq.

| Image de départ | Écran existant |
|---|---|
| `depart-E6.1-caisse-clair-<1280|390>.webp` | Caisse |
| `depart-E6.2-factures-clair-<1280|390>.webp` | Factures |
| `depart-E6.3-fiche-d-un-ticket-clair-<1280|390>.webp` | Fiche d’un ticket |
| `depart-E6.3-fiche-d-une-facture-clair-<1280|390>.webp` | Fiche d’une facture |
| `depart-E6.4-avoirs-clair-<1280|390>.webp` | Avoirs |
| `depart-E6.4-fiche-d-un-avoir-clair-<1280|390>.webp` | Fiche d’un avoir |
| `depart-E6.5-paiements-clair-<1280|390>.webp` | Paiements |
| `depart-E6.5-fiche-d-un-paiement-clair-<1280|390>.webp` | Fiche d’un paiement |
| `depart-E6.6-les-caisses-clair-<1280|390>.webp` | Les caisses |
| `depart-E6.6-ma-caisse-clair-<1280|390>.webp` | Ma caisse |
| `depart-E6.7-clotures-de-caisse-clair-<1280|390>.webp` | Clôtures de caisse |
| `depart-E6.7-fiche-d-une-cloture-clair-<1280|390>.webp` | Fiche d’une clôture |
| `depart-E6.8-caisse-securisee-clair-<1280|390>.webp` | Caisse sécurisée |
| `depart-E6.9-creer-facture-clair-<1280|390>.webp` | Créer une facture |
| `depart-E6.10-nouvel-avoir-clair-<1280|390>.webp` | Nouvel avoir |
| `depart-E6.11-nouveau-paiement-clair-<1280|390>.webp` | Nouveau paiement |
| `depart-E6.12-ventes-de-la-societe-clair-<1280|390>.webp` | Ventes de la société |
| `depart-E6.13-caisses-de-la-societe-clair-<1280|390>.webp` | Les caisses de la société |

## Données fictives

Dates ancrées au 03/12/2027 (un vendredi) ; la société est « Mobile Express » (SIREN 005 569 900), l’établissement « Montreuil · Croix-de-Chavaux » (MTR) comme à la partie 4, avec ses vendeurs de la maquette. Chaque SIREN et chaque SIRET dessiné passe la clé de Luhn (vérifié par script sur toutes les pages). Les montants sont exacts au centime, ligne par ligne (TTC = HT + TVA) ; les numéros suivent les séries de la règle (`TK-MTR-2027-000123`, `FAC-…`, `AV-…`, `RP-…`, `CLM-…`, `CLE-…`, `Z-MTR-2027-000258` sur six chiffres). Tout ce qui est repris de la maquette actuelle (le ticket TK-MTR-2027-008192, la facture FAC-MTR-2027-000394, l’avoir AV-MTR-2027-000033, les clients) garde ses montants ; ce que j’ai inventé pour l’exemple est dit plus bas. Adresses e-mail en `@exemple.fr`. Aucune vraie entreprise ni vraie personne. Les captures sont faites avec un navigateur réglé en français : les champs de date suivent l’ordre jour, mois, année.

## Les pages

### Écrans nouveaux

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| N6.1 | `N6.1-transformer-en-facture.html` | La fenêtre ouverte depuis la fiche d’un ticket entièrement payé : le ticket en lecture seule, le client cherché parmi ceux de l’établissement, « Votre référence (n° de commande) » facultative, la bulle « i » qui dit ce que fait le geste, « Transformer en facture » et « Annuler ». | Nouveau |
| N6.1 | `N6.1-transformer-en-facture-adresse-manquante.html` | Le client choisi n’a pas d’adresse : le refus de la règle, sous le champ, et le bouton grisé ; il se corrige sur la fiche du client. | Nouveau |
| N6.1 | `N6.1-transformer-en-facture-ticket-du.html` | Un ticket qui n’est pas entièrement payé ne se transforme pas : l’alerte de la règle, le bouton grisé. | Nouveau |
| N6.1 | `N6.1-transformer-en-facture-deja-transformee.html` | Un ticket déjà transformé : l’alerte donne le numéro de la facture née du geste, la puce « Transformé » ; le geste ne se rejoue pas. | Nouveau |
| N6.1 | `N6.1-transformer-en-facture-repris-par-un-avoir.html` | Un ticket que reprend déjà un avoir, en tout ou en partie, ne se transforme plus : l’alerte de la règle, la puce « Repris par un avoir ». | Nouveau |
| N6.1 | `N6.1-transformer-en-facture-detaxe.html` | Un ticket qui porte un bordereau de détaxe ne se transforme pas : l’alerte de la règle, le bouton grisé. | Nouveau |
| N6.1 | `N6.1-transformer-en-facture-client-professionnel.html` | Le client choisi est un professionnel : la facture née du geste suit le circuit de ses factures (facture électronique), « Votre référence » est remplie ; l’adresse du client est exigée comme pour tout client. | Nouveau |
| N6.2 | `N6.2-retrouver-un-ticket.html` | La fenêtre de la caisse, à la place de « Retour d’un ticket » : le n° du ticket saisi ou lu à la douchette, ou le jour et le montant d’un ticket perdu ; rien n’est cherché avant la saisie. | Nouveau |
| N6.2 | `N6.2-retrouver-un-ticket-trouve.html` | Le ticket trouvé : numéro, date, vendeur, état « Payé », lignes, et les gestes « Retour d’articles », « Transformer en facture », « Réimprimer » (qui imprime « Duplicata ») et « Envoyer par e-mail ». | Nouveau |
| N6.2 | `N6.2-retrouver-un-ticket-plusieurs.html` | Un ticket perdu, cherché par jour et par montant : la liste des tickets du même jour et du même montant, dix au plus, chacun s’ouvre. | Nouveau |
| N6.2 | `N6.2-retrouver-un-ticket-aucun.html` | Aucun ticket de l’établissement ne porte ce numéro : le message ne dit rien d’un autre établissement. | Nouveau |
| N6.2 | `N6.2-retrouver-un-ticket-transforme.html` | Un ticket déjà transformé : la puce « Transformé » et les gestes grisés, avec la phrase qui dit pourquoi. | Nouveau |
| N6.3 | `N6.3-ticket.html` | La fenêtre qui s’ouvre après « Encaisser » : la vente encaissée en grand, la monnaie à rendre, puis « Imprimer », « Envoyer par e-mail » ou « Pas de ticket », choisi par défaut : le ticket n’est remis que si le client le demande. | Nouveau |
| N6.3 | `N6.3-ticket-garantie-legale.html` | Une vente à un particulier qui porte un bien coché « Garantie légale de conformité à mentionner » : « Pas de ticket » disparaît, « Imprimer » est choisi, la phrase de la règle dit pourquoi. | Nouveau |
| N6.3 | `N6.3-ticket-prestation.html` | Une prestation de 69,00 € TTC à un particulier : le ticket vaut la note de la prestation, il est remis d’office, et le champ facultatif « Nom du client sur la note » apparaît. | Nouveau |
| N6.3 | `N6.3-ticket-envoi-par-e-mail.html` | « Envoyer par e-mail » choisi : l’adresse est vide pour le client comptoir (préremplie pour un client qui a une fiche) ; un ticket demandé s’imprime toujours, même après un envoi. | Nouveau |
| N6.3 | `N6.3-ticket-adresse-invalide.html` | L’adresse saisie n’est pas une adresse e-mail : l’erreur est sous le champ, « Valider » reste possible avec « Imprimer » ou « Pas de ticket ». | Nouveau |
| N6.3 | `N6.3-ticket-e-mail-non-parti.html` | Le serveur de messagerie n’a pas pris l’e-mail : l’alerte invite à imprimer le ticket ou à réessayer ; la vente, elle, est enregistrée. | Nouveau |
| N6.4 | `N6.4-reglages-de-la-caisse.html` | Une section des paramètres de l’établissement : les moyens de paiement acceptés (espèces toujours actifs, interrupteur grisé et bulle), les titres-restaurant avec leur plafond et leur aide datés, le format du ticket, le fond de caisse et le comptage à la fermeture, « Enregistrer ». | Nouveau |
| N6.4 | `N6.4-reglages-de-la-caisse-lecture-seule.html` | La même section vue par un compte qui voit les paramètres sans pouvoir les modifier : les interrupteurs et les champs sont grisés, aucun bouton « Enregistrer ». | Nouveau |
| N6.4 | `N6.4-reglages-de-la-caisse-especes.html` | Une demande qui retire les espèces des moyens acceptés est refusée : l’alerte de la règle ; les autres moyens, ici les chèques-vacances, se retirent. | Nouveau |
| N6.5 | `N6.5-clotures-du-mois.html` | L’onglet « Mois » des clôtures de caisse : une ligne par mois avec son numéro CLM, la période, la première et la dernière clôture du jour, le nombre de tickets Z, le TTC net et la puce « Signée » ; le mois en cours est annoncé, il se clôt le lendemain de sa dernière clôture du jour. | Nouveau |
| N6.5 | `N6.5-clotures-de-l-exercice.html` | L’onglet « Exercices », montré au 02/01/2028 : l’exercice du 15/01/2027 au 31/12/2027, son numéro CLE, ses douze clôtures du mois, la puce « Signée » ; l’exercice qui se termine se clôt au lendemain de sa dernière clôture du jour. | Nouveau |
| N6.5 | `N6.5-fiche-d-un-mois.html` | La fiche de la clôture du mois de novembre : les totaux de la période par taux, avoirs déduits, les factures aux professionnels pour information, les encaissements par mode, les grands totaux à sa fin, ses tickets Z (chacun ouvre sa fiche), la clôture précédente, l’empreinte et la signature, « Télécharger le PDF » et « Vérifier la signature ». | Nouveau |
| N6.5 | `N6.5-fiche-d-un-exercice.html` | La fiche de la clôture de l’exercice 2027, montrée au 02/01/2028 : mêmes totaux que le mois, ses douze clôtures du mois, l’empreinte et la signature ; l’exercice clos donne une archive signée, conservée dix ans. | Nouveau |
| N6.5 | `N6.5-mois-en-cours.html` | Décembre 2027 n’a pas encore sa clôture : la ligne « En cours » et la phrase de la règle ; le mois se clôt au lendemain de sa dernière clôture du jour, et son numéro CLM-MTR-2027-000012 n’existe pas encore. | Nouveau |
| N6.5 | `N6.5-fin-anticipee.html` | Un exercice clos par anticipation, par la cession de l’établissement : la puce « Fin anticipée », la bannière de lecture seule ; la clôture finale, signée, garde les grands totaux et l’archive. | Nouveau |
| N6.6 | `N6.6-archives-de-la-caisse.html` | Une ligne par exercice clos, montrée au 02/01/2028 : la période, l’archive signée et sa taille, sa date, la puce « Intègre » après vérification, la durée de conservation (dix ans) ; « Télécharger », « Vérifier l’archive » et « Restituer au format de l’administration », grisé tant que ce format n’est pas publié. | Nouveau |
| N6.6 | `N6.6-archives-vide.html` | Aucun exercice clos : la phrase de la règle dit quand la première archive se produit. | Nouveau |
| N6.6 | `N6.6-archives-echec.html` | Une archive dont la vérification échoue : l’alerte dit que l’éditeur est prévenu, la puce « Vérification échouée ». | Nouveau |
| N6.7 | `N6.7-attestation-a-signer.html` | L’attestation individuelle de l’éditeur pour l’établissement (SIRET, version de PILIQI, date) et le volet 2 « À signer » : le propriétaire qui a validé la société par le code du courrier le signe avec son mot de passe ; une ligne de son « À faire » le lui rappelle (« Volet 2 de l’attestation à signer »). | Nouveau |
| N6.7 | `N6.7-attestation-signee.html` | Le volet 2 signé dans l’application : la date, le signataire, « Télécharger le volet 2 signé ». | Nouveau |
| N6.7 | `N6.7-attestation-signee-a-la-main.html` | Le volet 2 signé à la main (propriétaire devenu propriétaire par transmission) : la zone « Déposer le volet 2 signé », le fichier reçu garde sa place dans les fichiers reçus. | Nouveau |
| N6.8 | `N6.8-acompte-professionnel.html` | La fenêtre depuis la fiche d’un devis envoyé ou accepté : le devis et ses acomptes déjà reçus, le montant, le mode, « Reçu le » avec la bulle de son mode, et le document qui naîtra, dit d’avance : « Facture d’acompte » pour un professionnel. | Nouveau |
| N6.8 | `N6.8-acompte-particulier.html` | Le même geste pour un particulier : « Reçu d’acompte », et la clause « Les sommes versées d’avance sont des acomptes » : PILIQI n’offre pas les arrhes. | Nouveau |
| N6.8 | `N6.8-acompte-refus-especes.html` | Un acompte de 300,00 € en espèces sur un devis de 1 249,00 € TTC : le plafond se compare au TTC du devis, donc refus, avec le message exact de la règle. | Nouveau |
| N6.8 | `N6.8-acompte-depasse-le-devis.html` | Un acompte qui dépasserait le TTC du devis (moins les acomptes déjà reçus) est refusé ; un acompte en trop se constaterait par un avoir d’acompte. | Nouveau |
| N6.8 | `N6.8-acompte-devis-expire.html` | Un devis expiré ou refusé ne reçoit plus d’acompte : l’alerte le dit, le bouton est grisé. | Nouveau |
| N6.8 | `N6.8-acompte-sans-devis.html` | Un paiement reçu avant tout devis : « Créez d’abord le devis qu’il paie, daté d’aujourd’hui. » ; la date de réception reste celle du paiement et n’est jamais antidatée. | Nouveau |
| N6.9 | `N6.9-rembourser.html` | La fenêtre depuis la fiche d’un avoir dont le crédit reste au client : le crédit, le motif (liste fermée), le montant (au plus le crédit), le moyen du paiement d’origine proposé, « Remboursé le ». Une ligne du registre signé, un total à part dans le relevé de caisse et la clôture, une autorisation « Rembourser un client ». | Nouveau |
| N6.9 | `N6.9-rembourser-refus-montant.html` | Un montant au-delà du crédit qui reste : refus, sous le champ ; jamais plus que le crédit. | Nouveau |
| N6.9 | `N6.9-rembourser-especes.html` | Un remboursement en espèces sans caisse ouverte : la caisse personnelle s’ouvre avec lui, et ses espèces sortent du tiroir, comptées à part dans le relevé ; le moyen n’est pas celui d’origine, la case est cochée. | Nouveau |
| N6.10 | `N6.10-compter-la-caisse.html` | La fenêtre ouverte depuis « Fermer ma caisse » : le fond de caisse, les espèces encaissées et payées, les espèces attendues, « Espèces comptées », l’écart en couleur et une note ; l’écart est gardé et inscrit au journal des événements, sans rien changer à une vente. | Nouveau |
| N6.10 | `N6.10-compter-la-caisse-sans-ecart.html` | Les espèces comptées égalent les espèces attendues : la puce verte « Caisse juste ». | Nouveau |
| N6.11 | `N6.11-ventes-en-attente.html` | Le panneau ouvert par la pastille « En attente (2) » de la caisse : pour chaque panier son nom, son vendeur, l’heure, le nombre d’articles et le total TTC ; « Reprendre » et « Abandonner ». | Nouveau |
| N6.11 | `N6.11-ventes-en-attente-repris-ailleurs.html` | Un panier repris au même moment sur un autre poste : « Ce panier vient d’être repris sur un autre poste. » ; un seul poste le garde, jamais de doublon. | Nouveau |
| N6.12 | `N6.12-ticket-80-mm.html` | Le modèle d’impression du ticket, en plus du PDF A4 : l’en-tête de l’établissement, le numéro, la date, l’heure et le vendeur, les lignes, le récapitulatif par taux, les règlements et la monnaie rendue, la mention de la garantie légale au pied, le numéro en code-barres pour le retrouver. | Nouveau |
| N6.12 | `N6.12-ticket-80-mm-duplicata-saint-martin.html` | Une réimpression : « DUPLICATA » en tête ; à Saint-Martin, la colonne et le récapitulatif portent la TGCA au lieu de la TVA (taux d’exemple, à vérifier avec les lois de Saint-Martin). | Nouveau |

### Ajouts aux écrans existants

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| E6.1 | `E6.1-caisse-retrouver-un-ticket.html` | Sur la caisse, « Retrouver un ticket » prend la place de « Retour d’un ticket » : il ouvre la recherche d’un ticket par son numéro, lu à la douchette, ou par son jour et son montant (voir N6.2). | Ajout |
| E6.1 | `E6.1-caisse-titres-restaurant.html` | Les modes « Titres-restaurant » et « Chèques-vacances » rejoignent la liste des modes ; un titre-restaurant un dimanche (ici le dimanche 05/12/2027) avertit sans bloquer, et l’aide du mode dit, datée, quels produits ils paient. | Ajout |
| E6.1 | `E6.1-caisse-refus-especes.html` | Une vente de 1 145,00 € TTC dont une part est en espèces : refus dès la saisie, avec le message exact de la règle ; « Encaisser » est grisé ; le serveur refuse aussi à l’encaissement. | Ajout |
| E6.1 | `E6.1-caisse-client-non-resident.html` | La case « Client sans domicile fiscal en France… » : cochée par celui qui encaisse, pour un particulier ou le client comptoir (jamais pour un professionnel), elle porte le plafond à 10 000 € ; elle se garde avec le paiement et s’inscrit au journal des événements ; PILIQI ne garde ni copie ni numéro de la pièce. | Ajout |
| E6.1 | `E6.1-caisse-garantie-legale.html` | Sous une ligne dont le produit est coché « Garantie légale de conformité à mentionner », un repère : le ticket portera l’astérisque et la phrase du pied ; « dont » montre l’éco-contribution comprise dans le prix, qu’une remise ne réduit pas. | Ajout |
| E6.1 | `E6.1-caisse-remise-et-attente.html` | Une ligne « Remise sur le total » sous les totaux (en % ou en €, répartie sur les lignes au centime, même autorisation que la remise d’une ligne) et, en haut, « Mettre en attente » avec la pastille « En attente (2) ». | Ajout |
| E6.1 | `E6.1-caisse-connexion-perdue.html` | La connexion est perdue : la vente n’est pas enregistrée, le panier reste à l’écran, « Encaisser » se rejoue avec le même jeton, sans doublon ; la caisse n’a pas de mode hors ligne. | Ajout |
| E6.1 | `E6.1-caisse-societe-non-validee.html` | Avant la validation de la société, aucune vente n’est possible : le bandeau le dit, « Encaisser » est grisé ; le texte est proposé. | Ajout |
| E6.1 | `E6.1-caisse-regime-de-tva-a-choisir.html` | Tant que le régime de TVA de la société n’est pas choisi, la caisse refuse toute vente : le message est celui de la règle (pour le propriétaire et l’administrateur qui peut le choisir ; les autres lisent « Le régime de TVA de la société n’est pas encore choisi : demandez-le au propriétaire. »). | Ajout |
| E6.1 | `E6.1-caisse-numero-tgca-a-saisir.html` | Dans un établissement de Saint-Martin, la caisse refuse toute vente tant que le numéro d’identification TGCA de la société n’est pas saisi. | Ajout |
| E6.1 | `E6.1-caisse-journee-cloturee.html` | Après la clôture du jour, la caisse refuse toute vente jusqu’à minuit : le bandeau dit quand elle rouvre, « Encaisser » est grisé. | Ajout |
| E6.1 | `E6.1-caisse-ouverte-ailleurs.html` | Une caisse personnelle ne s’ouvre que dans un seul établissement à la fois : le message ne nomme aucun autre établissement. | Ajout |
| E6.1 | `E6.1-caisse-lecture-seule.html` | Un établissement fermé ou cédé : la bannière de lecture seule déjà dans la maquette, plus aucune vente, « Encaisser » grisé. | Ajout |
| E6.2 | `E6.2-factures-nature-et-recherche.html` | Un filtre « Nature » (tickets, factures, factures d’acompte, reçus d’acompte) et la recherche par numéro, qui retrouve un ticket : « TK-MTR-2027-008192 ». | Ajout |
| E6.2 | `E6.2-factures-puces-transforme-et-cheque-impaye.html` | La puce « Transformé » sur un ticket devenu facture (il ne se transforme ni ne se reprend plus), et la puce « Chèque impayé » sur un document dont un paiement a été contre-passé pour ce motif. | Ajout |
| E6.2 | `E6.2-factures-liste-vide.html` | Un filtre qui ne trouve rien (ici « Reçus d’acompte ») : l’état vide dit pourquoi, au lieu d’un tableau sans ligne. | Ajout |
| E6.2 | `E6.2-factures-lecture-seule.html` | Un établissement fermé ou cédé : la liste se lit sans rien écrire, le bouton « Nouvelle facture » disparaît, la bannière de lecture seule le dit ; les téléchargements restent possibles. | Ajout |
| E6.3 | `E6.3-fiche-ticket-transformer-et-reimprimer.html` | Sur la fiche d’un ticket entièrement payé : « Transformer en facture » (voir N6.1) et « Réimprimer », qui imprime « Duplicata » ; « Envoyer par e-mail » ne part qu’à la demande du client. | Ajout |
| E6.3 | `E6.3-encaisser-titres-restaurant-et-date.html` | La fenêtre « Encaisser » d’une facture : « Titres-restaurant » et « Chèques-vacances » parmi les modes, et « Reçu le » proposé au jour de la saisie, avec la bulle du mode (ici le titre-restaurant) ; la date fixe le mois de la TVA. | Ajout |
| E6.3 | `E6.3-encaisser-refus-especes.html` | Une part en espèces sur une dette de plus de 1 000 € TTC (ici la facture FAC-MTR-2027-000391, 1 353,20 €) est refusée même pour 500,00 € : le plafond s’apprécie sur le montant global de la dette, paiements partiels additionnés ; le refus est celui de la règle, sur « Encaisser » comme à la caisse. | Ajout |
| E6.3 | `E6.3-contre-passer-motif.html` | La fenêtre « Contre-passer » : le motif se choisit dans une liste (« Chèque impayé », « Paiement par carte contesté », « Virement rejeté », « Erreur de saisie », « Autre » qui exige un texte) et la date du rejet ; le motif s’imprime sur le reçu et s’inscrit au journal d’audit. | Ajout |
| E6.3 | `E6.3-fiche-garantie-legale.html` | L’aperçu de la fiche porte, comme le PDF, l’astérisque sur la ligne et la phrase du pied pour un bien sous garantie légale de conformité (jamais sur un avoir ni sur une vente à un professionnel). | Ajout |
| E6.3 | `E6.3-fiche-facture-acomptes-deduits.html` | Une facture finale déduit chacun de ses acomptes (numéro de sa facture ou de son reçu, date, TTC) et la TVA par taux de leur répartition sur elle ; son net à payer est son TTC moins ses acomptes, jamais négatif, et son reste dû part de ce net. | Ajout |
| E6.4 | `E6.4-avoirs-nature.html` | Un filtre « Nature » : sur ticket, sur facture, avoir d’acompte, avoir d’annulation d’un ticket transformé ; ce dernier n’est jamais remis au client. | Ajout |
| E6.4 | `E6.4-fiche-avoir-d-annulation.html` | L’avoir d’annulation d’un ticket transformé en facture ne montre ni « Reste à utiliser » ni « Bon d’avoir » : il n’est jamais remis au client, son crédit s’impute en entier sur la facture née de la transformation. | Ajout |
| E6.4 | `E6.4-avoirs-colonne-rembourse.html` | Une colonne « Remboursé » : la part du crédit rendue au client dans les cas de la loi ; « — » quand rien n’a été remboursé. | Ajout |
| E6.4 | `E6.4-fiche-avoir-rembourser.html` | Sur la fiche d’un avoir dont le crédit reste au client : le bouton « Rembourser » (autorisation « Rembourser un client ») ; il ouvre l’écran N6.9. | Ajout |
| E6.5 | `E6.5-paiements-modes-et-cloture.html` | Les modes « Titres-restaurant » et « Chèques-vacances » dans le filtre « Mode », et une colonne « Clôture » : le ticket Z qui compte chaque paiement (celui du jour où il est enregistré, ou du suivant). | Ajout |
| E6.5 | `E6.5-paiements-motif-de-la-contre-passation.html` | La colonne « Correction » dit le motif d’une contre-passation (« Chèque impayé », daté du rejet) ; la ligne du paiement corrigé la renvoie. | Ajout |
| E6.5 | `E6.5-fiche-paiement-recu.html` | Chaque encaissement et chaque contre-passation faits après l’émission du document donnent un reçu de paiement en PDF, numéroté sur la série « RP » ; il n’est pas une facture et ne modifie jamais le document. | Ajout |
| E6.5 | `E6.5-paiements-encaisser-un-acompte.html` | Depuis la liste des paiements, « Encaisser un acompte » ouvre la fenêtre N6.8 : un acompte désigne toujours le devis qu’il paie. | Ajout |
| E6.6 | `E6.6-releves-especes-a-part.html` | Le relevé sépare ce que la règle sépare : les espèces payées pour les rachats et les dépôts de garantie se comptent à part, sous la caisse de chaque vendeur, et la phrase de la bulle dit que les paiements en ligne n’entrent dans aucune caisse. | Ajout |
| E6.6 | `E6.6-releves-compter-et-ecart.html` | Sur chaque caisse ouverte, « Compter » ouvre l’écran N6.10 ; une colonne « Écart » garde la différence entre les espèces comptées et celles que le ticket Z attend, sans rien changer aux ventes. | Ajout |
| E6.6 | `E6.6-releves-aucune-caisse.html` | Une journée où personne n’a vendu : l’état vide le dit, au lieu d’un tableau sans ligne. | Ajout |
| E6.6 | `E6.6-releves-journee-cloturee.html` | Une journée clôturée : chaque caisse est fermée automatiquement à la clôture, avec le ticket Z qui la compte ; plus aucun bouton de fermeture. | Ajout |
| E6.6 | `E6.6-releves-lecture-seule.html` | Un établissement fermé ou cédé : le relevé se lit, rien ne se ferme ni ne se compte ; la bannière le dit. | Ajout |
| E6.6 | `E6.6-ma-caisse-especes-a-part.html` | Le relevé d’un vendeur (« Ma caisse ») sépare, comme celui de l’établissement, les espèces des rachats et des dépôts de garantie et dit que les paiements en ligne n’entrent dans aucune caisse. | Ajout |
| E6.7 | `E6.7-clotures-onglets-et-archives.html` | Les onglets « Journées », « Mois » et « Exercices » au-dessus de la liste des clôtures, et le lien « Archives » (N6.6) à côté de « Clôturer la journée ». | Ajout |
| E6.7 | `E6.7-fiche-cloture-contenu.html` | La fiche montre ce que la règle y met : les ventes aux particuliers par taux avec leur net, les lignes sur la marge à part, les acomptes, les débours, la taxe de séjour et les dépôts, et les factures aux professionnels pour information, hors du net des particuliers. | Ajout |
| E6.7 | `E6.7-fiche-cloture-documents-et-ereporting.html` | La liste des documents de la journée, chacun ouvrant sa fiche, la clôture précédente, l’empreinte et la signature, et l’aperçu de l’e-reporting de la journée. | Ajout |
| E6.7 | `E6.7-fiche-cloture-dimanche-a-zero.html` | Un dimanche sans vente : le ticket Z est produit à zéro, comme chaque jour du calendrier ; les grands totaux ne bougent pas. | Ajout |
| E6.8 | `E6.8-registre-attestation-et-archives.html` | Les liens « Attestation » (N6.7) et « Archives » (N6.6) à côté de « Vérifier l’intégrité » ; les nouveaux codes d’événements entrent dans la liste du filtre. | Ajout |
| E6.8 | `E6.8-registre-nouveaux-evenements.html` | La chaîne « Événements » filtrée : les événements que la règle enregistre en plus, remise du ticket, réimpression « Duplicata », réglages de la caisse, déclaration de non-résident, signature du volet 2, chacun avec son rang dans la chaîne. | Ajout |
| E6.8 | `E6.8-registre-chaine-rompue.html` | Quand un maillon est rompu, la vérification le dit sans détour : le numéro de l’enregistrement et la mention que l’éditeur est prévenu ; une chaîne intacte garde son message actuel. | Ajout |
| E6.9 | `E6.9-facture-reference-et-adresses.html` | Trois champs en plus, modifiables jusqu’à l’émission : « Votre référence (n° de commande) » du client, l’adresse de livraison et l’adresse de facturation ; l’adresse de facturation reprend celle de la fiche du client, la facture la porte toujours. | Ajout |
| E6.9 | `E6.9-facture-acomptes-a-deduire.html` | Une facture créée depuis un devis déduit chacun de ses acomptes (numéro de sa facture ou de son reçu, date, TTC) ; son net à payer est son TTC moins ses acomptes, jamais négatif. | Ajout |
| E6.9 | `E6.9-facture-remise-sur-le-total.html` | Une remise sur le total, en pourcentage ou en euros, répartie sur les lignes au centime par cumul ; chaque ligne garde son taux de TVA. | Ajout |
| E6.10 | `E6.10-avoir-motif-en-liste.html` | Le motif de l’avoir se choisit dans une liste : « Retour d’articles », « Erreur de prix », « Geste commercial », « Annulation » et « Autre », qui exige un texte ; le motif s’imprime sur l’avoir et s’inscrit au journal d’audit. | Ajout |
| E6.10 | `E6.10-avoir-apercu-de-l-imputation.html` | Avant l’émission, l’aperçu dit où le crédit ira : ici sur la facture FAC-MTR-2027-000394, dont il solde le reste dû ; ce qui a déjà été payé devient un bon d’avoir, jamais un remboursement. | Ajout |
| E6.10 | `E6.10-avoir-refus-ticket-transforme.html` | Un ticket déjà transformé en facture ne se crédite plus : l’alerte renvoie à la facture ; l’avoir d’annulation de la transformation, lui, naît de la transformation et jamais de cet écran. | Ajout |
| E6.10 | `E6.10-avoir-refus-deja-credite.html` | Un document dont toutes les lignes sont déjà créditées ne se crédite plus : l’alerte nomme l’avoir qui le reprend. | Ajout |
| E6.10 | `E6.10-avoir-detaxe.html` | Un ticket qui porte un bordereau de détaxe se crédite, mais l’émission avertit d’annuler ce bordereau dans PABLO, puis d’en émettre un nouveau s’il reste des articles ; le ticket l’indique jusqu’à l’annulation. | Ajout |
| E6.10 | `E6.10-avoir-d-acompte.html` | Un acompte en trop, devis réduit ou annulé : l’avoir d’acompte le constate et donne un crédit au client ; rien n’est remboursé, et la TVA se minore quand ce crédit est utilisé. | Ajout |
| E6.11 | `E6.11-paiement-titres-restaurant-et-bulle.html` | Les modes « Titres-restaurant » et « Chèques-vacances » dans la liste, la bulle de « Reçu le » selon le mode (ici le chèque : le jour où il est remis ou arrive par la poste), et le lien « Encaisser un acompte » (N6.8). | Ajout |
| E6.11 | `E6.11-paiement-refus-especes.html` | Une part en espèces sur une dette de plus de 1 000 € TTC (ici 1 353,20 € et 1 572,80 € dus) est refusée, paiements partiels additionnés, sur cet écran comme à la caisse. | Ajout |
| E6.11 | `E6.11-paiement-aucun-document-du.html` | Un client sans document dû : l’imputation le dit, au lieu de rester muette ; le client comptoir se règle depuis la fiche du document. | Ajout |
| E6.11 | `E6.11-paiement-lecture-seule.html` | Un établissement fermé ou cédé : le formulaire se lit, « Créer » est grisé et la bannière dit pourquoi. | Ajout |
| E6.12 | `E6.12-ventes-de-la-societe-par-etablissement.html` | Une liste des dernières ventes avec la colonne « Établissement » et son filtre ; chaque numéro ouvre le document dans son établissement. Les totaux se lisent dans la table des totaux du jour, jamais dans tous les documents. | Ajout |
| E6.13 | `E6.13-caisses-de-la-societe-derniere-cloture.html` | Pour chaque établissement : la dernière clôture du jour et sa date, avec le lien qui l’ouvre dans son établissement. | Ajout |
| E6.13 | `E6.13-caisses-de-la-societe-z-manquant.html` | Un jour passé sans ticket Z pour un établissement : l’alerte le dit, avec le jour manquant ; chaque jour se clôture, même sans vente. | Ajout |
| E6.13 | `E6.13-caisses-de-la-societe-ecarts-du-jour.html` | Les écarts de caisse du jour, par établissement : le comptage des caisses fermées, gardé sans rien changer aux ventes. | Ajout |

### Corrections proposées

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| F6.1 | `F6.1-clotures-chaque-jour.html` | Un ticket Z par jour du calendrier dès la première vente, dimanches compris : celui du dimanche 28/11/2027 est à zéro, et les numéros se suivent sans trou. | Correction proposée |
| F6.1 | `F6.1-clotures-liste-vide.html` | La liste vide dit la règle : chaque jour se clôture, même sans vente. | Correction proposée |
| F6.3 | `F6.3-ventes-de-la-societe.html` | L’espace de la société ne facture plus : le bouton « Facture à un professionnel » disparaît, le texte dit ce que l’écran montre, et l’encadré du bas parle de « caisse sécurisée » (F6.5). | Correction proposée |
| F6.6 | `F6.6-paiement-tous-les-clients.html` | Tout client non archivé qui a un document dû se choisit, particulier ou professionnel ; le client comptoir se règle depuis la fiche du document. | Correction proposée |
| F6.7 | `F6.7-facture-phrase-sur-l-acompte.html` | Un acompte reçu avant la facture s’enregistre : la phrase fausse disparaît des conditions de paiement, et « Encaisser un acompte » se trouve sur le devis (N6.8). | Correction proposée |
| F6.8 | `F6.8-ma-caisse-fermer-ma-caisse.html` | Le bouton « Fermer ma caisse » reste visible : grisé, avec sa bulle, quand rien n’est à fermer. | Correction proposée |
| F6.14 | `F6.14-ma-caisse-fermee-automatiquement.html` | Une caisse fermée par la clôture de la journée le dit comme la règle : « Fermée automatiquement à la clôture de la journée ». | Correction proposée |
| F6.9 | `F6.9-fiche-cloture-pour-information.html` | Le total des ventes de la journée ne compte que les particuliers, par taux ; les factures aux professionnels vont dans un bloc « Pour information ». | Correction proposée |
| F6.16 | `F6.16-fiche-cloture-numero-sur-six-chiffres.html` | Le ticket Z se numérote sur six chiffres, comme les tickets : « Z-MTR-2027-000258 ». | Correction proposée |
| F6.16 | `F6.16-fiche-facture-numero-du-recu.html` | Le reçu de paiement se numérote sur la série « RP » avec l’année et six chiffres : « RP-MTR-2027-000001 ». | Correction proposée |
| F6.10 | `F6.10-fiche-ticket-sans-bouton-avoir.html` | Le propriétaire qui n’a pas coché « Je vends moi-même ici » ne voit pas « Avoir » : le bouton suit l’autorisation de créer un avoir, non le rôle. | Correction proposée |
| F6.12 | `F6.12-factures-sans-encadre-propose.html` | L’encadré « Proposé » surmonte la liste dans la maquette ; il disparaît de l’écran codé, et les compteurs, les filtres et les colonnes restent. | Correction proposée |
| F6.12 | `F6.12-avoirs-sans-encadre-propose.html` | L’encadré « Proposé » surmonte la liste dans la maquette ; il disparaît de l’écran codé, et les compteurs, les filtres et les colonnes restent. | Correction proposée |
| F6.12 | `F6.12-paiements-sans-encadre-propose.html` | L’encadré « Proposé » surmonte la liste dans la maquette ; il disparaît de l’écran codé, et les compteurs, les filtres et les colonnes restent. | Correction proposée |
| F6.12 | `F6.12-clotures-sans-encadre-propose.html` | L’encadré « Proposé » surmonte la liste dans la maquette ; il disparaît de l’écran codé, et les compteurs, les filtres et les colonnes restent. | Correction proposée |
| F6.13 | `F6.13-caisses-de-la-societe-heure.html` | Chaque heure est celle de l’établissement, y compris outre-mer. | Correction proposée |
| F6.15 | `F6.15-cloturer-la-journee-confirmation.html` | La confirmation compte ce que la clôture compte : les ventes aux particuliers et, pour information, les factures aux professionnels. | Correction proposée |

## Choix par défaut pour les questions ouvertes

Chaque question est dessinée avec la réponse « a » de l’étude, sans que l’éditeur ait encore tranché. Si l’éditeur choisit une autre réponse, les écrans concernés sont à refaire. Chaque page concernée le dit dans sa bande (« Q6.n, recommandation appliquée (a) : … » ou « décision de l’éditeur du JJ/MM/AAAA »), sans condition : la recommandation (a) s’applique sans réponse, sauf quand elle irait contre une décision de l’éditeur (question laissée ouverte).

| Question | Choix dessiné (a) | Où il se voit |
|---|---|---|
| Q6.1 | Décision de l’éditeur du 12/12/2026 : un avoir reste en crédit ou se rembourse dans le mode choisi, PILIQI notant le remboursement sans faire d’opération de banque ; le geste « Noter le remboursement » est signé et compté à part. Règle : `paiements-et-avoirs.md`. | N6.9, E6.4, E6.10 |
| Q6.2 | Une remise sur le total du panier, en % ou en €, répartie au centime sur les lignes. | E6.1 (remise et attente), E6.9 |
| Q6.3 | Un panier mis en attente avec un nom libre, repris d’un clic, abandonné à la clôture. | N6.11, E6.1 (remise et attente) |
| Q6.4 | Un comptage facultatif à la fermeture d’une caisse, un fond de caisse dans les réglages, un écart gardé sans rien changer aux ventes. | N6.4, N6.10, E6.6, E6.13 |
| Q6.5 | Pas d’échéancier ; les paiements partiels sont permis. Rien à dessiner. | aucun écran |
| Q6.6 | Pas de mode hors ligne : « Connexion perdue : la vente n’est pas encore enregistrée… », « Encaisser » se rejoue avec le même jeton. | E6.1 (connexion perdue) |
| Q6.7 | Un ticket de 80 mm imprimé par le navigateur, en plus du PDF A4. | N6.3, N6.4, N6.12 |
| Q6.8 | Pas de pourboire dans PILIQI. Rien à dessiner. | aucun écran |

## Ce qui n’est pas dessiné, et pourquoi

- **F6.2** (mot « magasin ») : déjà corrigé dans la maquette actuelle utilisée ici ; rien à proposer.
- **F6.5** : même écran que F6.3 (« caisse sécurisée » et bouton retiré) ; elle est dessinée dans la page F6.3, dont la bande la cite.
- **F6.4** : non dessiné. Les numéros « F2027-0208 » de l’étude ne se voient pas dans la maquette actuelle ; les « Z-11-5-MTR » du tableau de l’écran 086 sont des totaux de semaine, non des tickets Z du jour, et les renuméroter en « Z-MTR-2027-… » ferait dire à l’écran autre chose que ce qu’il montre. À traiter au codage de l’écran 086, selon D6.
- **F6.11** (dates au format américain) : pas dessiné. Vérifié : le champ de date suit la langue du navigateur qui capture ; réglé en français, il s’affiche jour, mois, année. C’est un artefact de capture, non un défaut de l’écran ; à coder avec `lang="fr"` et à tester en navigateur réglé en français.
- **Q6.5 et Q6.8** : choix a, rien à dessiner.
- **E6.14** (écrans d’autres parties qui montrent une vente, un paiement ou une clôture) : l’étude dit « rien à y ajouter ici », donc aucune page.
- **E6.12, « ligne sans lien »** : une ligne d’un établissement hors de la portée de la personne se lit sans lien ; aucune personne de la démonstration n’a une portée partielle dans l’espace de la société, donc aucune image cohérente. La règle est dans la bande de E6.12.
- **« Annuler le bordereau » de détaxe**, l’écran 403 du propriétaire qui n’a pas coché « Je vends moi-même ici » et la fiche d’un enregistrement du registre sont déjà existants ou d’une autre partie : rien de nouveau n’est dessiné.
- **E6.10, ticket avec bordereau de détaxe** : l’étude parle d’un refus ; la règle de `territoires-et-ventes-hors-de-france.md` dit que l’émission de l’avoir avertit d’annuler le bordereau dans PABLO. J’ai dessiné l’avertissement de la règle ; à confirmer.

## Contrôles faits

- Chaque page, à 1 280 et à 390 px, clair et sombre : Inter chargée, aucun appel extérieur, aucune classe CSS sans règle, aucun défilement de côté, contraste du texte d’au moins 4,5 et des bordures d’au moins 3 dans les parties dessinées (par script, y compris avec `data-theme="dark"`), aucune étiquette « Ajout » ni « Correction proposée » qui recouvre un texte (par script, puis à l’œil sur les pages les plus chargées).
- Tous les SIREN et SIRET des pages passent la clé de Luhn ; aucune page ne contient « magasin », de script ni d’adresse extérieure.
- Les textes copiés d’une règle le sont mot pour mot ; les textes que j’ai écrits sont recensés plus bas.
- Les images de départ montrent la maquette actuelle sans la corriger : leurs défauts de contraste y sont donc laissés (pastille verte « Payée » ou « Ouverte » à 3,15, bouton de tri en sombre à 2,82, étoile des champs obligatoires en sombre à 3,67, bouton « Encaisser » en sombre à 3,3). Il en va de même pour le mot « Proposé » de l’encadré que F6.12 propose de retirer (2,43 en sombre).

## Exemples et chiffres inventés pour les images (à vérifier)

- Dimanche 05/12/2027 pour la règle des titres-restaurant (D5), le dimanche 28/11/2027 à zéro (F6.1), le dimanche 05/12/2027 sans caisse (E6.6).
- Plafond des titres-restaurant de 25,00 € dans les exemples du ticket remis d’office ; Saint-Martin avec une TGCA à 4 % dans le ticket de 80 mm ; une éco-contribution de 0,50 € ; un client non résident ; les chiffres du mois de novembre 2027 (4 128 000 c de ventes, 42 990 c d’avoirs) et de l’exercice 2027 (287 tickets Z) : sommes et totaux cohérents au centime, mais inventés.
- Les factures ouvertes d’E6.11 et de E6.3 sont celles de la maquette (FAC-MTR-2027-000391 et 000395 de l’Opérateur Mobile Exemple, FAC-MTR-2027-000394 de SAS Nettoyage Pro Est, reste dû 177,06 €) ; n’existent pas dans la maquette actuelle : TK-MTR-2027-008141, TK-MTR-2027-008104, TK-MTR-2027-008186, RAC-MTR-2027-000009 et 000010, DEV-MTR-2027-000079 et 000081, FAC-MTR-2027-000397 (facture née de la transformation du ticket TK-MTR-2027-008192), le reçu RP-MTR-2027-000001 (le reçu de la maquette se nomme REC-MTR-00665) et un acompte de 100,00 € sur FAC-MTR-2027-000394 (E6.3), qui ramène son reste dû à 77,06 €.

## Textes proposés par Claude (nouveaux, à faire accepter)

Les textes ci-dessous ne sont pas écrits mot pour mot dans une règle ; ils sont de moi. Chacun est suivi de la première page où il figure.

Sont aussi de moi, sans figurer dans ce tableau : les phrases des bandes (résumé de chaque page, lignes R57 à R62, C1, C2, « Q6.n, choix par défaut a » et « Aujourd’hui : … Proposé : … » des corrections), les libellés ajoutés aux écrans existants (« Nature », « Compter », « Écart », « Archives », « Attestation », « Rembourser », les puces « Transformé » et « Chèque impayé », les titres de blocs), les messages des refus de E6.10 (« Ce ticket est déjà transformé en facture n° … : créditez la facture. », « Ce document est déjà entièrement crédité par l’avoir … ») et son avertissement de détaxe tiré de la règle, « Ce client n’a aucun document dû : il n’y a rien à imputer. », « Ticket Z manquant. », la phrase de journée clôturée de E6.6, les motifs de l’avoir (« Retour d’articles », « Erreur de prix », « Geste commercial », « Annulation », « Autre », repris de l’étude), la mise en page du ticket de 80 mm et les textes d’attestation de N6.7.

| Texte | Pages |
|---|---|
| Votre société n’est pas encore validée : aucune vente n’est possible avant sa validation. | E6.1-caisse-societe-non-validee |
| L’acompte dépasse ce qui reste à payer sur le devis : 1 249,00 €. | N6.8-acompte-depasse-le-devis |
| Ce devis est expiré : il ne reçoit plus d’acompte. Prolongez-le ou faites-en un nouveau. | N6.8-acompte-devis-expire |
| Le remboursement ne dépasse pas le crédit qui reste : 199,00 €. | N6.9-rembourser-refus-montant |
| Aucune caisse n’est ouverte à votre nom : elle s’ouvre avec ce remboursement. | N6.9-rembourser-especes |

## Remise et redessins du 13/12/2026

Décisions de l’éditeur du 13/12/2026 appliquées à ce dossier.

- **Remboursement (Q6.1, C1)** : suit la décision de l’éditeur du 12/12/2026 (`paiements-et-avoirs.md`, « Retours et remboursements »). N6.9 est refaite en « Noter le remboursement » (modes de remboursement, accord exprès du client, règles des espèces) ; la liste des avoirs (colonne « Remboursé »), la fiche d’un avoir et E6.10 (motif, aperçu de l’imputation, détaxe, avoir d’acompte) montrent le bloc « Avoir » et « Remboursement ». N6.10 compte aussi les remboursements en espèces.
- **N6.1, C2** : non redessinée ; la question reste ouverte parce que la recommandation (a) irait contre la décision de l’éditeur « Les tickets restent possibles » (`documents-de-vente.md`, « Facture à un professionnel ») ; la bande le dit.
- **Écrans « Correction proposée » triés** : gardés avec leur règle, F6.1 (`caisse-et-clotures.md` : un ticket Z chaque jour, même à zéro ; comparée à « Clôtures de caisse »), F6.3 (`societe-et-etablissements.md`, `caisse-et-clotures.md`), F6.7 (`documents-de-vente.md`), F6.9 et F6.13 (`caisse-et-clotures.md`), F6.10 (`comptes-et-equipe.md`, `ecrans.md`), E6.4 avoir d’annulation (`paiements-et-avoirs.md`).
- **Avant et après** : chaque écran de la page de revue qui touche un écran existant montre « Tel qu’il est » à côté de « Ce que je vais faire » ; chaque ligne « Changé » ou « Refait » cite sa règle, et une différence sans règle est remise comme dans la maquette (« Remis comme dans la maquette »).

## Reprise des règles

Les textes écrits mot pour mot dans les règles :

| Règle | Texte | Page |
|---|---|---|
| paiements-et-avoirs.md | Ce ticket reste dû : encaissez-le d’abord. | N6.1-transformer-en-facture-ticket-du |
| documents-de-vente.md | Ce ticket est déjà transformé en facture n° FAC-MTR-2027-000397. | N6.1-transformer-en-facture-deja-transformee |
| documents-de-vente.md | Un avoir reprend déjà ce ticket : il ne se transforme plus. | N6.1-transformer-en-facture-repris-par-un-avoir |
| documents-de-vente.md | Ce ticket porte un bordereau de détaxe : il ne se transforme pas. | N6.1-transformer-en-facture-detaxe |
| documents-de-vente.md | Ajoutez l’adresse du client sur sa fiche : une facture la porte toujours. | N6.1-transformer-en-facture-adresse-manquante |
| documents-de-vente.md | PILIQI émet un avoir d’annulation du ticket, jamais remis au client, puis une facture aux mêmes lignes, payée par cet avoir. La facture porte la date du ticket comme date de la livraison ou de la prestation. | N6.1-transformer-en-facture et 6 autre(s) |
| ecrans.md | Aucun ticket de cet établissement ne porte ce numéro. | N6.2-retrouver-un-ticket-aucun |
| caisse-et-clotures.md | Ticket remis d’office : il porte la garantie légale de conformité. | N6.3-ticket-garantie-legale |
| caisse-et-clotures.md | Ticket remis d’office : il vaut la note d’une prestation de 25 € ou plus. | N6.3-ticket-prestation |
| caisse-et-clotures.md | L’e-mail n’est pas parti : imprimez le ticket ou réessayez. | N6.3-ticket-e-mail-non-parti |
| caisse-et-clotures.md | Le ticket n’est remis que si le client le demande, sauf exception légale : affichez-le dans l’établissement. | N6.3-ticket et 3 autre(s) |
| caisse-et-clotures.md | Les espèces ont cours légal : elles ne se refusent pas, sauf billets abîmés, plus de cinquante pièces ou faux suspecté. | N6.4-reglages-de-la-caisse et 2 autre(s) |
| caisse-et-clotures.md | Affichez dans votre établissement les moyens de paiement que vous n’acceptez pas. | N6.4-reglages-de-la-caisse et 2 autre(s) |
| caisse-et-clotures.md | Les titres-restaurant ne paient que des repas, des préparations alimentaires directement consommables, des fruits et des légumes, directement consommables ou non. Vous en répondez. | E6.1-caisse-titres-restaurant et 4 autre(s) |
| caisse-et-clotures.md | Les espèces ne se retirent pas : elles ont cours légal. | N6.4-reglages-de-la-caisse-especes |
| caisse-et-clotures.md | Le format de l’administration n’est pas encore publié : PILIQI vous remet son archive signée, dans son format. | N6.6-archives-de-la-caisse et 1 autre(s) |
| caisse-et-clotures.md | Cette archive ne se vérifie pas : l’éditeur est prévenu. | N6.6-archives-echec |
| caisse-et-clotures.md | La première archive se produit à la clôture de votre premier exercice. | N6.6-archives-vide |
| documents-de-vente.md | Les sommes versées d’avance sont des acomptes (code de la consommation, L. 214-1). | N6.8-acompte-depasse-le-devis et 3 autre(s) |
| paiements-et-avoirs.md | Au-delà de 1 000 € TTC, une vente ne se paie pas en espèces, même en partie (code monétaire et financier, L. 112-6). Choisissez un autre moyen de paiement. | E6.1-caisse-refus-especes et 3 autre(s) |
| paiements-et-avoirs.md | Créez d’abord le devis qu’il paie, daté d’aujourd’hui. | N6.8-acompte-sans-devis |
| caisse-et-clotures.md | Les titres-restaurant ne s’utilisent pas le dimanche ni un jour férié, sauf si l’employeur l’a permis à ses salariés qui travaillent ce jour-là. | E6.1-caisse-titres-restaurant |
| paiements-et-avoirs.md | Client sans domicile fiscal en France, qui n’achète pas pour son activité professionnelle (justificatif vu) | E6.1-caisse-client-non-resident |
| societe-et-etablissements.md | Choisissez d’abord le régime de TVA de la société dans ses paramètres fiscaux. | E6.1-caisse-regime-de-tva-a-choisir |
| societe-et-etablissements.md | Saisissez d’abord le numéro d’identification TGCA de la société dans ses paramètres fiscaux. | E6.1-caisse-numero-tgca-a-saisir |
| caisse-et-clotures.md | La journée est clôturée : la caisse rouvre demain. | E6.1-caisse-journee-cloturee |
| comptes-et-equipe.md | Fermez d’abord votre caisse ouverte sur un autre poste. | E6.1-caisse-ouverte-ailleurs |
| caisse-et-clotures.md | Connexion perdue : la vente n’est pas encore enregistrée. Elle le sera dès le retour de la connexion. | E6.1-caisse-connexion-perdue |
| caisse-et-clotures.md | Les paiements en ligne n’entrent dans aucune caisse. | E6.6-ma-caisse-especes-a-part et 1 autre(s) |
| caisse-et-clotures.md | Aucune vente ni encaissement à fermer. | F6.8-ma-caisse-fermer-ma-caisse |
| caisse-et-clotures.md | Chaque jour se clôture, même sans vente : par une personne autorisée, ou automatiquement après minuit. | F6.1-clotures-liste-vide |
| ecrans.md | Saisissez une adresse e-mail valide, par exemple client@exemple.fr. | N6.3-ticket-adresse-invalide |
| paiements-et-avoirs.md | Ce panier vient d’être repris sur un autre poste. | N6.11-ventes-en-attente-repris-ailleurs |

