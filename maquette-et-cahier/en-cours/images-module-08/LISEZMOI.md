# Partie 8 : images des écrans, à faire accepter par l’éditeur

161 pages dessinées pour la partie 8 (activités des établissements : restauration, hébergement et taxe de séjour, chantiers, location) : 109 pages d’écrans nouveaux, 41 pages d’ajouts à des écrans existants, 2 pages de corrections proposées et 9 pages de contradiction, soit 644 images, plus 15 images de départ en deux tailles (30 images). Ce sont des images : aucun code n’est écrit. Rien ne remplace les règles de `.claude/rules/` ni l’étude de la partie 8 ; en cas d’écart, elles priment.

## Comment lire ce dossier

- `index.html` montre les images, en quatre groupes : « Écrans nouveaux », « Ajouts aux écrans existants », « Corrections proposées » et « Contradictions » ; les images de départ viennent après, dans leur propre section. Chaque image est dans un simple `<div class="cadre">`, sans chargement différé et sans défilement de côté.
- Chaque page HTML est autonome, du même nom que ses images, sans script ni appel extérieur ; la police Inter est intégrée et les icônes sont en SVG dans la page. Les fenêtres sont dessinées ouvertes, la page derrière elles est `inert`.
- Chaque page existe en mode clair et sombre, à 1 280 et à 390 px, en WebP sans perte au facteur 2 : `<page>-<clair|sombre>-<1280|390>.webp`. Noms des pages : `N8.n-…` (nouveau), `E8.n-…` (ajout), `F8.n-…` (correction), `C8.n-…` (contradiction).
- Chaque page porte en tête une bande « Annotation de maquette · ne se code pas » : une ligne par point, qui commence par « Nouveau · », « Ajout · » ou « Correction proposée · » puis le repère, par la décision de l’étude qui s’y applique (« D1 · » à « D8 · »), par la règle du cahier 4 (« R74 · » à « R81 · »), par « F8.n · », par « C8.n, proposition a : … » (contradiction) ou par « Q8.n, choix par défaut a : … » quand la page dépend d’une question ouverte. **D1 à D8 de l’étude sont les entrées R74 à R81 du cahier 4** (D1 = R74, D2 = R75, …, D8 = R81). Cette bande n’est pas un écran.
- **Dit une fois ici, pas sur chaque page** : les écrans nouveaux sont dessinés dans le style des modules 1 à 3 (`module-8.css` n’ajoute que ce qui manquait) ; les ajouts et les corrections gardent l’écran existant tel que la maquette le rend, avec son aspect, et seule la partie encadrée est nouvelle : l’ajout est entouré d’un liseré en tirets avec l’étiquette « Ajout », la correction est encadrée avec l’étiquette « Correction proposée » et la bande dit ce qui change. Aucun écran existant n’est redessiné. Pour montrer l’activité, les lignes de vente de la maquette (téléphones de Montreuil) sont remplacées par des lignes d’un établissement de l’activité, dans la même mise en page ; c’est une donnée, non un changement de l’écran.
- Aucun écran n’appelle le serveur pour un geste qui ne change que l’affichage ; le mot « magasin » n’apparaît nulle part : PILIQI parle d’établissements. Rien dans le panneau d’un établissement ne laisse deviner un autre établissement ni une autre société.
- **La règle installée d’abord.** Les écrans nouveaux, les ajouts et les corrections suivent les règles de `.claude/rules/` telles qu’elles sont aujourd’hui (par exemple : la certification du client est exigée sans exception sur les travaux dans un logement ; la nuitée d’un hébergement est au taux de l’hébergement). Ce que l’étude propose contre une règle n’est dessiné que sur les pages `C8.n`, qui le disent en première ligne de leur bande. La restauration reste dans PILIQI : aucune page n’en retire rien ; la carte « Limites connues » d’E8.8 ne liste que ce qui reste hors de PILIQI (envoi en cuisine, planning des chambres, location de logements).

## Images de départ

Pour chaque écran existant touché par un ajout, `depart-<repère>-<écran>-clair-<1280|390>.webp` montre l’écran tel que la maquette actuelle le rend, sans bande, sans ajout et sans correction, en mode clair seulement. Chacun a sa page HTML du même nom. Les listes longues sont coupées à huit lignes (comme dans les pages d’ajout) pour que l’image à 390 px reste sous la limite du WebP ; la maquette en montre vingt-cinq. Les corrections F8.1 et F8.2 portent sur les mêmes écrans que E8.7 et E8.8 : leurs images de départ sont celles-là.

| Image de départ | Écran existant |
|---|---|
| `depart-E8.1-caisse-clair-<1280|390>.webp` | Caisse |
| `depart-E8.2-creer-devis-clair-<1280|390>.webp` | Créer un devis |
| `depart-E8.3-creer-facture-clair-<1280|390>.webp` | Créer une facture |
| `depart-E8.4-fiche-d-une-facture-clair-<1280|390>.webp` | Fiche d’une facture |
| `depart-E8.4-fiche-d-un-ticket-clair-<1280|390>.webp` | Fiche d’un ticket |
| `depart-E8.4-fiche-d-un-avoir-clair-<1280|390>.webp` | Fiche d’un avoir |
| `depart-E8.5-nouveau-produit-clair-<1280|390>.webp` | Nouveau produit |
| `depart-E8.6-nouveau-service-clair-<1280|390>.webp` | Nouveau service |
| `depart-E8.7-identite-de-la-societe-clair-<1280|390>.webp` | Identité de la société |
| `depart-E8.8-creer-un-etablissement-clair-<1280|390>.webp` | Créer un établissement |
| `depart-E8.9-clotures-de-caisse-clair-<1280|390>.webp` | Clôtures de caisse |
| `depart-E8.9-les-caisses-clair-<1280|390>.webp` | Les caisses |
| `depart-E8.10-tableau-de-bord-clair-<1280|390>.webp` | Tableau de bord |
| `depart-E8.11-telecharger-les-documents-clair-<1280|390>.webp` | Télécharger les documents |
| `depart-E8.12-factures-et-devis-clair-<1280|390>.webp` | Factures et devis |

## Données fictives

Dates ancrées au 03/12/2027 (un vendredi) ; la société est « Mobile Express » (SIREN 005 569 900) avec ses établissements « Lyon · Presqu’île » (restauration, LYP), « Vannes · Hôtel du Golfe » (hébergement, VGO), « Rennes · Rénovation » (chantiers, RRN) et « Lorient · Location » (location, LOR). Chaque SIREN et chaque SIRET dessiné passe la clé de Luhn (vérifié par script sur toutes les pages). Les montants sont exacts au centime, ligne par ligne (TTC = HT + TVA) ; les calculs des exemples des règles (situations, retenue de garantie, taxe de séjour, dépôts) sont refaits par script et recoupés. Les numéros suivent les séries de la règle (`TK-VGO-2027-005198`, `FAC-RRN-2027-000131`, `AV-RRN-2027-000007`, `DEV-…`, `ACC-…`, `CTR-LOR-2027-…`). Chantiers cohérents d’un écran à l’autre : retenues en cours 4 870,00 €, dont échues 1 940,00 € ; séjours en cours de l’hôtel 407,94 €, 299,97 € et 484,42 € (total provisoire 1 192,33 €) ; taxe de séjour de l’Hôtel du Golfe 0,90 € + 0,09 € de taxe additionnelle, soit 0,99 € par personne et par nuit. Adresses e-mail en `@exemple.fr`. Aucune vraie entreprise ni vraie personne.

## Les pages

### Écrans nouveaux

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| N8.7 | `N8.7-contrats-de-location.html` | La page de l’établissement « Location » : une ligne par contrat avec son numéro de la série « CTR », le client, l’objet, la période, la prochaine échéance, le dépôt reçu, rendu et gardé, et la puce d’état (« Brouillon », « Signé », « En cours », « Clos », « Dépôt à rendre ») ; « Nouveau contrat » et « À émettre ». | Nouveau |
| N8.7 | `N8.7-contrats-de-location-depot-a-rendre.html` | Le filtre « Dépôt à rendre » : un contrat clos dont le dépôt n’est pas soldé garde la puce orange et son rappel dans l’« À faire ». | Nouveau |
| N8.7 | `N8.7-contrats-de-location-vide.html` | L’établissement n’a encore aucun contrat : l’état vide invite à créer le premier. | Nouveau |
| N8.7 | `N8.7-contrats-de-location-lecture-seule.html` | Un établissement fermé ou suspendu consulte ses contrats et exporte la liste : ni « Nouveau contrat » ni « À émettre » ; le bandeau dit ce qui continue (le rendu d’un dépôt). | Nouveau |
| N8.8 | `N8.8-contrat-de-location.html` | La fiche d’un contrat en cours : le client, l’objet, les dates, le prix et la périodicité, la case « Moyen de transport », le dépôt (prévu, reçu, rendu, gardé, reste), ses mouvements, les factures de loyer émises et à émettre, « Contrat (PDF) » et « Clore le contrat ». Le contrat porte son mode de signature (papier ou lien d’un devis) ; les loyers se préparent seuls en brouillon à chaque échéance et s’émettent d’un geste par la liste « À émettre ». | Nouveau |
| N8.8 | `N8.8-contrat-de-location-depot-a-rendre.html` | Un contrat clos le 15/11/2027 dont le dépôt de 500,00 € n’est pas rendu : la puce orange « Dépôt à rendre », le reste à rendre en orange, les gestes « Rendre » et « Garder une part ». | Nouveau |
| N8.8 | `N8.8-contrat-de-location-lecture-seule.html` | La fiche d’un contrat clos dans un établissement fermé : tout se lit, « Contrat (PDF) » se télécharge, « Rendre » reste (le rendu d’un dépôt continue) ; ni « Recevoir », ni « Garder », ni loyers, ni e-mail. | Nouveau |
| N8.8 | `N8.8-nouveau-contrat.html` | Le formulaire d’un contrat : client, objet, dates, prix et périodicité, la case « Moyen de transport », le dépôt prévu ; le numéro de la série « CTR » n’est attribué qu’à la signature. | Nouveau |
| N8.8 | `N8.8-nouveau-contrat-moyen-de-transport-refus.html` | Une camionnette louée quarante-cinq jours à un client établi aux Pays-Bas : la location se taxe hors de France, PILIQI la refuse et le dit en haut du formulaire ; le bouton « Enregistrer le brouillon » reste utilisable, la signature est refusée. | Nouveau |
| N8.9 | `N8.9-recevoir-un-depot.html` | La fenêtre ouverte depuis la fiche d’un contrat signé : le dépôt prévu est proposé (200,00 €), le mode, la part « taxable dès l’encaissement » nulle d’office avec sa bulle « i », ce que produit le geste, et le rappel qu’une empreinte de carte n’encaisse rien. | Nouveau |
| N8.9 | `N8.9-recevoir-un-depot-au-dela-du-prix.html` | Un dépôt de 200,00 € pour une location de 90,00 € TTC : l’avertissement de la règle, sans refus ; la part au-delà de ce que couvrent les risques se reçoit comme un acompte, avec sa TVA. | Nouveau |
| N8.9 | `N8.9-recevoir-un-depot-caisse-fermee.html` | Aucune caisse n’est ouverte au nom de celui qui reçoit : le message de la règle, et « Recevoir » reste grisé ; un dépôt se reçoit dans une caisse ouverte. | Nouveau |
| N8.9 | `N8.9-rendre-le-depot.html` | La fenêtre « Rendre » : le montant à rendre (au plus ce qui reste du dépôt) et le mode ; le rendu solde le contrat. | Nouveau |
| N8.9 | `N8.9-rendre-le-depot-au-dela-du-reste.html` | Un montant supérieur à ce qui reste du dépôt est refusé sous le champ ; « Rendre » est grisé. | Nouveau |
| N8.9 | `N8.9-rendre-le-depot-lecture-seule.html` | Dans un établissement fermé, le rendu d’un dépôt continue : la caisse étant fermée, seuls le virement et le chèque sont proposés, et un bandeau le dit. | Nouveau |
| N8.9 | `N8.9-garder-une-part-facture-due.html` | Le motif « Régler une facture restée due » : la liste des factures dues du même client ; ce que produit le geste est dit avant la validation : un paiement du mode « Dépôt de garantie » (jamais en espèces), la TVA de 20,00 € exigible ce jour. | Nouveau |
| N8.9 | `N8.9-garder-une-part-dommage.html` | Le motif « Dommage au bien loué » : une indemnité de 80,00 €, hors du champ de la TVA, avec son reçu d’indemnité numéroté ; ni facture ni paiement ; 420,00 € restent à rendre. | Nouveau |
| N8.9 | `N8.9-garder-une-part-au-dela-du-reste.html` | Un montant gardé supérieur à ce qui reste du dépôt est refusé sous le champ. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-hebergements.html` | La page de l’établissement « Hébergement » : les chiffres (taxe collectée dans la période en cours, à reverser, dernier reversement), puis l’onglet « Hébergements » : une carte par hébergement avec sa nature, sa catégorie, son adresse et, pour un meublé de tourisme, son numéro de déclaration ; la puce « Numéro manquant » et l’avertissement de la règle pour un meublé sans numéro ; pour chacun, les prestations offertes à tout client et ce que donne sa nuitée (taux de l’hébergement à trois prestations ou plus, exonérée sinon). | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-aucun-hebergement.html` | Un établissement « Hébergement » en a au moins un : l’état vide invite à ajouter le premier ; les chiffres restent à zéro. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-ajouter-un-hebergement.html` | La fenêtre « Ajouter un hébergement » : libellé, nature (liste fermée des dix natures de R. 2333-44), catégorie, adresse et, pour un meublé de tourisme, le numéro de déclaration ; les quatre prestations offertes à tout client et ce qu’elles donnent à la nuitée ; l’aide rappelle qu’un hébergement qui porte un séjour ne change plus de nature, de catégorie ni de prestations. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-ajouter-un-meuble-sans-numero.html` | Un meublé de tourisme ajouté sans numéro de déclaration : l’avertissement de la règle, sans refus ; la carte portera la puce « Numéro manquant », le ticket, la facture et l’état signaleront le défaut. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-tarifs.html` | L’onglet « Tarifs » : une pastille par année, pour chaque nature et catégorie le tarif ou le taux et son plafond, le barème de l’année, la source (« Catalogue de la DGFiP, confirmé le … » ou « Saisi ») et la puce de contrôle ; « Proposer les tarifs du catalogue » remplit puis demande la confirmation de chacun. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-tarif-hors-bareme-confirme.html` | Un tarif voté de 1,80 € pour un hôtel 3 étoiles, au-delà du plafond de 1,70 € du barème 2027 : la ligne garde la puce « Hors barème, confirmé » ; la loi applique le plafond. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-ajouter-un-tarif-au-dessus-du-plafond.html` | La fenêtre « Ajouter un tarif » avec 1,80 € pour un hôtel 3 étoiles : l’avertissement de la règle, la limite proposée (1,70 €) et la confirmation gardée ; rien n’est refusé. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-ajouter-un-tarif-sous-le-plancher.html` | La fenêtre « Ajouter un tarif » avec 0,40 € pour un hôtel 3 étoiles, sous le plancher de 0,50 € du barème 2027 : le même avertissement, avec la limite basse proposée. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-ajouter-un-tarif-refuse.html` | Un tarif de 1,20 € pour un hôtel 2 étoiles, plus haut que celui des 3 étoiles de la même commune (0,90 €), est refusé sous le champ ; « Ajouter le tarif » est grisé. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-ajouter-un-taux-refuse.html` | Un taux de 7 % pour un meublé non classé est refusé sous le champ (aussi par la base) : le taux voté va de 1 % à 5 %. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-tarifs-2028-a-saisir.html` | Au 1er décembre, aucun tarif n’existe pour l’année qui vient : un bandeau orange invite à les saisir ou à proposer ceux du catalogue ; la pastille « 2028 » est vide. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-catalogue-non-publie.html` | « Proposer les tarifs du catalogue » quand le catalogue de la DGFiP de l’année n’est pas encore publié : le message le dit, sans rien proposer ; la saisie à la main reste possible. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-proposer-les-tarifs-du-catalogue.html` | La fenêtre « Proposer les tarifs du catalogue » : les tarifs votés par la commune de chaque hébergement, avec le barème, à confirmer un à un ; un tarif confirmé se copie et se fige. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-taxes-additionnelles.html` | L’onglet « Taxes additionnelles » : la taxe du département confirmée avec son pourcentage et sa date de début ; elle se calcule sur la part communale, par personne et par nuit, chaque arrondi au centime. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-taxes-additionnelles-a-confirmer.html` | La taxe proposée pour le département de l’hébergement, pas encore confirmée : sa date de début se saisit à la confirmation ; tant qu’elle n’est pas confirmée, aucune ligne ne la calcule. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-etats-et-reversements.html` | L’onglet « États et reversements » : une ligne par période de la délibération (ici mensuelle) avec le collecté, la date de l’état établi, la date limite de reversement, la date du reversement et la puce (« Reversé », « En retard », « À établir », « Période en cours ») ; « Établir l’état », « Noter le reversement » et « Télécharger » (PDF ou tableur). | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-etat-a-etablir.html` | L’état d’une période avant son établissement : pour chaque séjour la date de début, la date de perception, l’adresse et le numéro de déclaration de l’hébergement, les personnes, les nuitées, le prix de la nuitée d’un hébergement non classé, la taxe communale et la taxe additionnelle, les motifs d’exonération ; la plateforme et la personne domiciliée dans la commune à part ; le départ sans paiement signalé ; les totaux par taxe ; « Établir l’état ». | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-etat-etabli.html` | L’état d’octobre 2027, établi le 02/11/2027 : ses lignes ne changent plus ; « Noter le reversement » reste proposé, le reversement dû le 10/11/2027 n’étant pas noté. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-noter-le-reversement.html` | La fenêtre « Noter le reversement » : la période, le montant, la date, la référence et le bénéficiaire (commune ou intercommunalité) ; l’intérêt de retard se saisit à part. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-noter-le-reversement-en-retard.html` | Après la date de la délibération, la fenêtre rappelle l’intérêt de retard de 0,20 % par mois (CGCT, L. 2333-38) avec le message de la règle. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-reglages.html` | L’onglet « Réglages » : taxe au réel ou au forfait, « Commune sans taxe de séjour », la période de perception et la date de reversement de la délibération, le bénéficiaire, la plateforme utilisée et son habilitation. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-forfait.html` | Une taxe au forfait : rien ne s’ajoute aux factures, la taxe est une charge de l’établissement ; seuls les réglages restent, les autres onglets disparaissent. | Nouveau |
| N8.1 | `N8.1-taxe-de-sejour-lecture-seule.html` | Dans un établissement fermé : les hébergements, les tarifs et les états se lisent et se téléchargent ; l’état et le reversement continuent (« Établir l’état », « Noter le reversement ») ; ni « Ajouter un hébergement » ni « Ajouter un tarif » ; un bandeau le dit. | Nouveau |
| N8.2 | `N8.2-sejour.html` | La fenêtre « Séjour » ouverte à l’ajout d’une nuitée : l’hébergement, l’arrivée et le départ (les nuits se calculent), les personnes, le prix de la nuitée, les exonérés par motif, la case « Taxe collectée par la plateforme », le calcul nuit par nuit et le total ; deux adultes et un enfant, trois nuits à 80,00 € TTC : 240,00 € TTC, taxe de séjour 2 × 3 × 0,99 € = 5,94 €, total 245,94 €. | Nouveau |
| N8.2 | `N8.2-sejour-non-classe.html` | Un meublé non classé au taux de 5 % : trois nuits à 110,00 € TTC (HT 100,00 € chacune) pour trois personnes dont un mineur : chaque nuit 5 % × 100,00 € ÷ 3 = 1,67 € et 0,17 € de départementale, soit 1,84 € par personne taxée ; taxe de séjour 2 × 3 × 1,84 € = 11,04 €. | Nouveau |
| N8.2 | `N8.2-sejour-plafond.html` | Deux adultes, deux nuits de prix différents (110,00 € puis 220,00 € TTC), plafond de 4,00 € : la première nuit 2 × 2,75 € = 5,50 € ; la seconde, 5,00 € ramenés au plafond de 4,00 € et 0,40 €, 2 × 4,40 € = 8,80 € ; taxe de séjour 14,30 € (une moyenne du séjour donnerait à tort 16,52 €). | Nouveau |
| N8.2 | `N8.2-sejour-formule-petit-dejeuner.html` | Une formule à prix unique de 120,00 € TTC (chambre 100,00 €, petit-déjeuner 20,00 €), une nuit, deux personnes, 5 % : la base de la taxe est la seule part d’hébergement, 90,91 € HT, soit 2,27 € par personne, 2,50 € avec la départementale. | Nouveau |
| N8.2 | `N8.2-sejour-exoneres-et-domicilie.html` | Quatre personnes, deux nuits : un mineur, un saisonnier employé dans la commune et une personne domiciliée dans la commune (le motif « Domicilié dans la commune » se note comme celui d’un exonéré, l’état la compte à part comme non assujettie) ; une seule personne est taxée : 2 × 0,99 € = 1,98 €. | Nouveau |
| N8.2 | `N8.2-sejour-plateforme.html` | La case « Taxe collectée par la plateforme » cochée, avec le nom de la plateforme : le message « La plateforme collecte la taxe : aucune ligne « Taxe de séjour » », la taxe à zéro ; l’état liste ce séjour à part, hors du montant à reverser. | Nouveau |
| N8.2 | `N8.2-sejour-refus-aucun-tarif.html` | Un séjour du 30/12/2027 au 02/01/2028 : aucun tarif n’est saisi pour 2028, la nuit du 01/01 n’a pas de tarif ; la vente est refusée (« Valider le séjour » grisé), sauf pour une commune cochée « Commune sans taxe de séjour ». | Nouveau |
| N8.2 | `N8.2-sejour-refus-exoneres.html` | Trois exonérés pour deux personnes : refusé sous la liste des motifs ; « Valider le séjour » est grisé. | Nouveau |
| N8.2 | `N8.2-sejour-refus-depart-avant-arrivee.html` | Un départ au 02/12/2027 pour une arrivée au 03/12/2027 : refusé sous le champ ; aucune nuit ne se calcule. | Nouveau |
| N8.2 | `N8.2-sejour-meuble-sans-numero.html` | Un séjour dans un meublé de tourisme qui n’a pas de numéro de déclaration : l’avertissement de la règle, sans refuser ; le ticket, la facture et l’état signaleront le défaut. | Nouveau |
| N8.3 | `N8.3-chantiers.html` | La page de l’établissement « Chantiers » : les chiffres (chantiers ouverts, reste à facturer, retenues à encaisser, retenues échues), puis une ligne par chantier : client, adresse, devis, avancement, facturé, payé, retenue, réception et puce (« Ouvert », « Réceptionné », « Opposition », « Soldé ») ; « Ouvrir un chantier » part d’un devis accepté. | Nouveau |
| N8.3 | `N8.3-chantiers-receptionnes.html` | Le filtre « Réceptionnés » : les chantiers dont la réception est notée, avec leur retenue ; la date de réception fixe l’échéance, un an plus tard. | Nouveau |
| N8.3 | `N8.3-chantiers-vide.html` | Aucun chantier : l’état vide dit comment en ouvrir un, depuis un devis accepté ; le bouton « Ouvrir un chantier » le dit aussi quand aucun devis n’est accepté. | Nouveau |
| N8.3 | `N8.3-chantiers-sans-attestation.html` | Aucune attestation d’assurance décennale n’est en vigueur : le bandeau rouge dit qu’aucun devis ni aucune facture de travaux ne s’émet sans elle ; « Ouvrir un chantier » reste grisé. | Nouveau |
| N8.3 | `N8.3-chantiers-lecture-seule.html` | Dans un établissement fermé : la liste se lit et s’exporte ; « Ouvrir un chantier » disparaît ; les retenues échues restent encaissables et les réceptions et oppositions se notent encore ; un bandeau le dit. | Nouveau |
| N8.4 | `N8.4-chantier.html` | La fiche d’un chantier ouvert : le client, l’adresse, le devis initial, l’ouverture, la retenue (5 % déduits de chaque situation), l’attestation d’assurance de l’ouverture ; la grille des lignes du devis avec leur avancement cumulé et ce qui est facturé ; la situation n° 1 à 60 % (12 000,00 € TTC, retenue 600,00 €, acompte de 3 000,00 € imputé, net 8 400,00 €) ; les avenants ; la réception et la retenue ; « Nouvelle situation », « Facture de solde », « Ajouter un avenant », « Noter la réception ». | Nouveau |
| N8.4 | `N8.4-chantier-ajouter-un-avenant.html` | La fenêtre « Ajouter un avenant » : l’objet et le montant (2 000,00 € TTC à 10 %) créent un devis rattaché au chantier ; accepté, ses lignes rejoignent la grille des situations ; le devis initial ne change jamais. | Nouveau |
| N8.4 | `N8.4-chantier-noter-la-reception.html` | La fenêtre « Noter la réception » : la date, sans ou avec réserves ; l’échéance de la retenue, un an plus tard, est annoncée (le 03/12/2028 pour une réception du 03/12/2027) ; elle se fixe à la validation. | Nouveau |
| N8.4 | `N8.4-chantier-noter-la-reception-avec-reserves.html` | Une réception avec réserves : les réserves en clair et le procès-verbal en fichier ; « Réserves levées le … » se note plus tard sans changer l’échéance. | Nouveau |
| N8.4 | `N8.4-chantier-receptionne.html` | Le chantier après la réception du 03/12/2027 avec réserves : « Réception » avec les réserves et le procès-verbal, « Réserves levées », l’échéance de la retenue au 03/12/2028 ; « Nouvelle situation » reste proposée tant que le chantier n’est pas soldé. | Nouveau |
| N8.4 | `N8.4-chantier-noter-une-opposition.html` | La fenêtre « Noter une opposition » : la date de sa notification (avant l’échéance), le motif (inexécution des obligations de l’entreprise) et la lettre en fichier ; la retenue n’est plus « à encaisser ». | Nouveau |
| N8.4 | `N8.4-chantier-noter-une-opposition-apres-l-echeance.html` | Une opposition datée du 15/09/2027, après l’échéance de la retenue (10/09/2027) : refusée sous le champ. | Nouveau |
| N8.4 | `N8.4-chantier-sous-opposition.html` | Un chantier dont la retenue est sous opposition : la puce « Opposition », la date et le motif ; « Encaisser la retenue » disparaît, « Lever l’opposition » la rend due le jour même. | Nouveau |
| N8.4 | `N8.4-chantier-retenue-echue.html` | Un chantier réceptionné le 12/11/2026 : sa retenue de 1 240,00 € est échue depuis le 12/11/2027 ; le bandeau de la règle, « Encaisser la retenue » et « Noter une opposition ». | Nouveau |
| N8.4 | `N8.4-chantier-caution-bancaire.html` | Une retenue remplacée par une caution bancaire : rien ne se déduit des situations, la facture imprime « Retenue de garantie remplacée par une caution bancaire » avec la banque et sa référence ; la puce « Caution ». | Nouveau |
| N8.4 | `N8.4-chantier-consignation.html` | Une retenue consignée : la facture imprime « Retenue de garantie consignée auprès de … » ; son encaissement se note avec le payeur « Consignataire ». | Nouveau |
| N8.4 | `N8.4-chantier-solde.html` | Un chantier soldé : la retenue encaissée le 16/03/2027, plus aucun geste ; la fiche se lit et se télécharge. | Nouveau |
| N8.4 | `N8.4-chantier-sans-attestation.html` | Sans attestation d’assurance décennale en vigueur à l’ouverture, « Nouvelle situation » est grisé et le bandeau donne le message de la règle ; aucune situation ne s’émet. | Nouveau |
| N8.4 | `N8.4-chantier-lecture-seule.html` | Dans un établissement fermé, la fiche d’un chantier réceptionné se lit ; « Encaisser la retenue » et « Noter une opposition » restent (l’encaissement d’une retenue échue et la note d’une opposition continuent) ; ni situation, ni avenant, ni e-mail ; un bandeau le dit. | Nouveau |
| N8.5 | `N8.5-nouvelle-situation.html` | La situation n° 2 du chantier Le Bihan : pour chaque ligne, le TTC au devis, l’avancement du dernier document (60 %), le nouvel avancement saisi (85 %) et le TTC de la situation, calculé dans le navigateur (3 400,00 + 1 700,00 − 3 600,00 et suivantes) ; puis le TTC (5 000,00 €), la TVA à 10 % (454,55 €), la retenue (250,00 €), le net à payer (4 750,00 €) ; la mention de certification et l’attestation jointe ; « Aperçu » ne change que l’affichage. | Nouveau |
| N8.5 | `N8.5-nouvelle-situation-refus-avancement.html` | Un avancement de 50 % sur la ligne « Salle de bains » alors que son dernier document est à 60 % : refusé avec le message de la règle ; le calcul de la ligne attend et « Émettre la situation » est grisé ; la correction passe par un avoir. | Nouveau |
| N8.5 | `N8.5-nouvelle-situation-refus-plus-de-100.html` | Un avancement de 110 % sur la ligne « Peinture des pièces » : refusé ; une ligne ne dépasse jamais son devis ; un devis qui grandit passe par un avenant. | Nouveau |
| N8.5 | `N8.5-nouvelle-situation-aucune-ligne-avancee.html` | Toutes les lignes gardent leur avancement du dernier document : aucune ligne n’avance, la situation ne s’émet pas. | Nouveau |
| N8.5 | `N8.5-facture-de-solde.html` | La facture de solde : chaque ligne passe à 100 % et prend le reste (4 800,00 + 2 400,00 + 800,00 = 8 000,00 € TTC), TVA 727,27 €, retenue 400,00 €, net 7 600,00 € ; c’est la dernière facture du chantier. | Nouveau |
| N8.5 | `N8.5-situation-en-autoliquidation.html` | La situation n° 1 d’un lot sous-traité pour une entreprise principale : aucune TVA, la mention « Autoliquidation » (art. 242 nonies A de l’annexe II au CGI) ; pas de mention de certification (travaux hors logement) ; 5 000,00 € HT à 40 %, retenue 250,00 €, net 4 750,00 €. | Nouveau |
| N8.5 | `N8.5-nouvelle-situation-sans-attestation.html` | Sans attestation décennale en vigueur, la situation ne s’émet pas : le message de la règle, « Émettre la situation » grisé ; « Aperçu » reste possible. | Nouveau |
| N8.5 | `N8.5-nouvelle-situation-certification-manquante.html` | Un chantier dont le devis ne porte pas la certification du client alors que les travaux sont au taux de 10 % : refusé avec le message de la règle, sans exception ; la mention se porte par un devis certifié ou une facture au taux normal. | Nouveau |
| N8.6 | `N8.6-retenues-a-encaisser.html` | Les retenues de garantie des chantiers : le chantier, la facture qui la porte, le montant, l’échéance (un an après la réception), le payeur prévu (client ou consignataire) et la puce (« Échue », « Pas encore due », « Opposition », « Caution ») ; « Encaisser » seulement quand elle est échue et sans opposition ; les chiffres lisent les totaux du jour. | Nouveau |
| N8.6 | `N8.6-retenues-a-encaisser-echues.html` | Le filtre « Échues » : les deux retenues dont l’échéance est passée, 1 240,00 € et 700,00 €, avec « Encaisser » ; le bandeau reprend le texte de l’« À faire ». | Nouveau |
| N8.6 | `N8.6-retenues-a-encaisser-vide.html` | Aucune retenue en cours : le message de la règle. | Nouveau |
| N8.6 | `N8.6-encaisser-la-retenue.html` | La fenêtre « Encaisser la retenue » : le chantier, la facture, le montant échu (1 240,00 €), le payeur « Client », la date, le mode de paiement ; la TVA exigible à l’encaissement (112,73 € sur 1 240,00 € à 10 %, HT 1 127,27 €) s’affiche ; la fenêtre ne s’ouvre que pour une retenue échue sans opposition. | Nouveau |
| N8.6 | `N8.6-encaisser-la-retenue-consignataire.html` | Une retenue consignée : le payeur choisi est « Consignataire » (Étude notariale Prigent, Rennes) ; l’encaissement se note avec lui. | Nouveau |
| N8.6 | `N8.6-retenues-a-encaisser-lecture-seule.html` | Dans un établissement fermé, l’encaissement d’une retenue échue continue ; rien d’autre ne se saisit ; un bandeau le dit. | Nouveau |
| N8.10 | `N8.10-attestations-d-assurance.html` | La section « Attestations d’assurance » de l’espace de la société : une ligne par attestation déposée (assureur, contrat, période, activités couvertes, couverture géographique, établissements couverts, PDF) avec sa puce (« En vigueur », « Finit dans 30 jours », « À venir », « Expirée ») ; « Déposer une attestation », « Voir », « Établissements couverts » ; le rappel de l’« À faire » au-dessus. | Nouveau |
| N8.10 | `N8.10-attestations-d-assurance-aucune.html` | Une société qui a un établissement « Chantiers » et aucune attestation : le bandeau rouge de l’« À faire » nomme l’établissement qui ne peut rien émettre ; l’état vide invite à déposer la première. | Nouveau |
| N8.10 | `N8.10-attestations-d-assurance-expiree.html` | Seule l’attestation de 2026 est déposée : sa puce « Expirée » est rouge, les devis et les factures de travaux sont bloqués (D6) ; le bandeau le dit. | Nouveau |
| N8.10 | `N8.10-deposer-une-attestation.html` | La fenêtre « Déposer une attestation » : assureur, numéro du contrat, période, activités couvertes, couverture géographique, le PDF et les établissements « Chantiers » qu’elle couvre ; une attestation déposée ne se modifie plus, la suivante la remplace. | Nouveau |
| N8.10 | `N8.10-deposer-une-attestation-fichier-refuse.html` | Un PDF qui contient un contenu actif est refusé : le message dit comment obtenir une copie propre, et le refus s’inscrit au journal d’audit ; « Déposer l’attestation » reste grisé. | Nouveau |
| N8.10 | `N8.10-etablissements-couverts.html` | La fenêtre « Établissements couverts » : les établissements « Chantiers » de la société que l’attestation couvre, cochés un à un ; chaque établissement ne voit ensuite que l’attestation qui le couvre. | Nouveau |
| N8.10 | `N8.10-attestation-de-l-etablissement.html` | Dans le panneau d’un établissement « Chantiers » : seulement l’attestation qui le couvre (assureur, contrat, période, activités, PDF, puce), jamais la liste des établissements couverts ni leur nombre ; le rappel de l’« À faire » dans les 30 jours avant la fin ; un seul geste, « Voir ». | Nouveau |
| N8.10 | `N8.10-attestation-de-l-etablissement-aucune.html` | Aucune attestation en vigueur ne couvre l’établissement : le message de la règle ; il ne dit rien des autres établissements ni de la société ; « Ouvrir un chantier » et les situations restent refusés. | Nouveau |
| N8.11 | `N8.11-sejours-en-cours.html` | La page « Séjours en cours » de l’établissement « Hébergement » : un séjour est ouvert à l’arrivée et grandit des consommations mises sur la chambre ; la liste montre l’hébergement, le client, l’arrivée, le départ prévu, les personnes et le total provisoire ; sans valeur fiscale, hors chiffre d’affaires. | Nouveau |
| N8.11 | `N8.11-sejours-en-cours-vide.html` | Aucun séjour ouvert : l’état vide invite à ouvrir un séjour à l’arrivée du client. | Nouveau |
| N8.11 | `N8.11-sejour-en-cours.html` | La fiche d’un séjour ouvert le 01/12/2027 : trois nuitées de 110,00 € (330,00 €), les consommations avec leur origine (caisse, vendeur, instant), la ligne annulée barrée avec qui et quand, la taxe de séjour de 5,94 € (deux personnes, trois nuits) ; total provisoire 407,94 € ; « Facturer le séjour », « Ajouter », « Annuler une ligne », « Imprimer la note provisoire ». | Nouveau |
| N8.11 | `N8.11-ouvrir-un-sejour.html` | La fenêtre « Ouvrir un séjour » à l’arrivée : l’hébergement, le client, la chambre, l’arrivée, le départ prévu, les personnes ; rien ne s’émet. | Nouveau |
| N8.11 | `N8.11-ajouter-a-la-note.html` | La fenêtre « Ajouter » : un produit ou un service, la quantité, le prix, la TVA et le mode « Sur place » ; la ligne se garde avec son origine et ne s’efface plus. | Nouveau |
| N8.11 | `N8.11-annuler-une-ligne.html` | La fenêtre « Annuler une ligne » : la ligne à annuler et son motif ; elle ne s’efface jamais, une ligne négative tracée l’annule ; les nuitées ne s’annulent pas, le départ prévu se change. | Nouveau |
| N8.11 | `N8.11-annuler-une-ligne-sans-motif.html` | Une annulation sans motif est refusée sous le champ. | Nouveau |
| N8.11 | `N8.11-facturer-le-sejour.html` | La fenêtre « Facturer le séjour » : un seul ticket ou une seule facture, avec les nuitées, les consommations et la taxe de séjour ; total 407,94 € ; le séjour passe ensuite en lecture seule. | Nouveau |
| N8.11 | `N8.11-facturer-le-sejour-en-facture.html` | Le même geste en facture, au nom d’un client enregistré. | Nouveau |
| N8.11 | `N8.11-sejour-depart-passe.html` | Un séjour dont le départ prévu (02/12/2027) est passé : puce orange « Départ passé » ; il passe dans l’« À faire » le lendemain du départ prévu, jusqu’à sa facturation. | Nouveau |
| N8.11 | `N8.11-sejour-facture.html` | Un séjour facturé le 30/11/2027 : la fiche se lit seulement, avec le lien vers le ticket TK-VGO-2027-005198 ; aucune ligne ne s’ajoute plus. | Nouveau |
| N8.12 | `N8.12-tables.html` | La fenêtre « Tables » ouverte depuis la caisse d’un restaurant : les tables ouvertes (numéro, couverts, total, ouverte depuis, vendeur) ; « Nouvelle table », « Reprendre », « Imprimer l’addition », « Encaisser » ; une table est un panier mis en attente, nommé par son numéro, repris par tout vendeur de l’établissement. | Nouveau |
| N8.12 | `N8.12-tables-aucune.html` | Aucune table ouverte : l’état vide dit comment procéder. | Nouveau |
| N8.12 | `N8.12-nouvelle-table.html` | La fenêtre « Nouvelle table » : le numéro et les couverts ; la table s’ouvre vide et se remplit comme une vente de la caisse. | Nouveau |
| N8.12 | `N8.12-nouvelle-table-numero-deja-ouvert.html` | Un numéro de table déjà ouvert est refusé sous le champ. | Nouveau |
| N8.12 | `N8.12-addition-provisoire.html` | L’aperçu de l’addition de la table 4 (86,50 € TTC, TVA à 10 % de 7,86 €) : le titre « Addition provisoire, ne vaut pas ticket » ; l’impression s’inscrit au journal ; l’encaissement émet le ticket. | Nouveau |
| N8.12 | `N8.12-table-modifiee.html` | Deux vendeurs sur la même table : le second voit « Cette table vient d’être modifiée : rechargez-la. » et la reprise est bloquée jusqu’au rechargement. | Nouveau |

### Ajouts aux écrans existants

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| E8.1 | `E8.1-caisse-restauration-sur-place.html` | Sur la caisse d’un établissement « Restauration », le champ « Mode de la vente » (« Sur place » ou « À emporter ») apparaît au-dessus des lignes ; chaque ligne garde le mode et le taux qu’il lui donne : ici « Sur place », tout à 10 % (un menu, deux cafés, une eau). | Ajout |
| E8.1 | `E8.1-caisse-restauration-a-emporter.html` | Le mode « À emporter » : un sandwich à consommer tout de suite à 10 %, des biscuits qui se conservent à 5,5 %, une bière à 20 % ; chaque ligne affiche son taux avant l’encaissement. | Ajout |
| E8.1 | `E8.1-caisse-restauration-tables.html` | Le bouton « Tables (3) » dans l’en-tête de la caisse d’un restaurant ouvre la fenêtre des tables ouvertes (N8.12) ; la vente en cours se met alors en attente sous son numéro de table. | Ajout |
| E8.1 | `E8.1-caisse-hebergement-nuitee.html` | Sur la caisse d’un établissement « Hébergement » : « Ajouter une nuitée » ouvre la fenêtre « Séjour » (N8.2) ; la nuitée de 110,00 € TTC trois nuits à 10 % et la ligne « Taxe de séjour » de 5,94 € (hors TVA, hors chiffre d’affaires) s’ajoutent ; total à payer 335,94 € ; « Mettre sur la chambre » ajoute les lignes à la note du séjour (Q8.3). | Ajout |
| E8.1 | `E8.1-caisse-hebergement-mettre-sur-la-chambre.html` | La fenêtre « Mettre sur la chambre » d’une vente du bar ou du restaurant : le séjour en cours à choisir et le total ajouté à sa note ; rien ne s’encaisse, rien ne s’émet. | Ajout |
| E8.1 | `E8.1-caisse-location-depots.html` | Sur la caisse ouverte d’un établissement « Location », « Recevoir un dépôt » et « Rendre un dépôt » ouvrent les fenêtres de N8.9 : un dépôt ne passe jamais par une vente, il est hors chiffre d’affaires et hors TVA. | Ajout |
| E8.2 | `E8.2-devis-chantier.html` | Sur « Créer Devis » d’un établissement « Chantiers » : la section « Chantier » (adresse, travaux dans un logement, retenue de garantie prévue : taux, caution ou consignation), la mention de certification du modèle du BOFiP en vigueur, pour le taux de 10 %, et l’attestation d’assurance décennale jointe d’office ; devis de 20 000,00 € TTC à 10 %. | Ajout |
| E8.2 | `E8.2-devis-deux-taux.html` | Un devis dont les lignes portent 10 % et 5,5 % imprime les deux mentions de certification, ses lignes rangées par taux, la part de chaque taux distincte. | Ajout |
| E8.2 | `E8.2-devis-sans-attestation.html` | Sans attestation d’assurance décennale en vigueur au jour du devis, l’émission est refusée : le message de la règle, « Créer » grisé. | Ajout |
| E8.2 | `E8.2-devis-avenant.html` | Le champ « Avenant au chantier » désigne le chantier auquel le devis se rattache ; accepté, ses lignes rejoignent la grille des situations ; avenant de 2 000,00 € TTC à 10 %. | Ajout |
| E8.3 | `E8.3-facture-sejour.html` | Sur « Créer Facture » d’un établissement « Hébergement » : « Ajouter une nuitée » ouvre la fenêtre « Séjour » (N8.2), la section « Séjour » reprend l’hébergement, les dates, les personnes et les exonérés, la ligne « Taxe de séjour » (5,94 €, hors TVA) s’ajoute aux lignes ; nuitée de 330,00 € TTC à 10 %. | Ajout |
| E8.3 | `E8.3-facture-meuble.html` | Un meublé de tourisme : le numéro de déclaration M5600417 se saisit sur la section « Séjour » et s’imprime sur la facture et sur l’état ; trois nuits de 110,00 € TTC, trois personnes dont un mineur, taxe de 11,04 € (5 % de 100,00 € ÷ 3 = 1,67 € et 0,17 € de départementale, 1,84 € par personne taxée et par nuit). | Ajout |
| E8.3 | `E8.3-facture-reservation-non-honoree.html` | La nature « Réservation non honorée » : le prix de la prestation réservée, au taux de l’hébergement (10 %), sans ligne « Taxe de séjour » ; la ligne dit « Réservation du … au … non honorée » ; PILIQI ne reçoit pas d’arrhes. | Ajout |
| E8.3 | `E8.3-facture-chantier-situation.html` | Sur « Créer Facture » d’un établissement « Chantiers » : la nature « Facture de situation » ouvre N8.5 pour l’avancement ; la section « Chantier » porte le chantier, la situation et la retenue (5 % déduits, caution ou consignation) ; la mention de certification et l’attestation jointe sont reprises. | Ajout |
| E8.3 | `E8.3-facture-certification-manquante.html` | Des travaux à 10 % sans certification du client : l’émission est refusée avec le message de la règle, sans exception ; « Créer » grisé. | Ajout |
| E8.3 | `E8.3-facture-sans-attestation.html` | Sans attestation d’assurance décennale en vigueur, la facture de travaux ne s’émet pas : le message de la règle, « Créer » grisé. | Ajout |
| E8.3 | `E8.3-facture-restauration.html` | Sur « Créer Facture » d’un établissement « Restauration », une section « Restauration » choisit « Sur place » ou « À emporter » ; chaque ligne affiche son mode et son taux. | Ajout |
| E8.4 | `E8.4-fiche-facture-sejour.html` | Sur la fiche d’une facture de séjour impayée : la section « Séjour » relit l’hébergement, les dates, les personnes et la taxe de 5,94 € (hors TVA) ; « Signaler un départ sans paiement » prépare l’avis au maire et la demande d’exonération adressée au juge, avec le message de la règle (huit jours après le départ du 02/12/2027, soit avant le 10/12/2027). | Ajout |
| E8.4 | `E8.4-fiche-facture-sejour-signale.html` | Après le geste : « Départ sans paiement signalé le 03/12/2027 » sur la fiche, et sur l’état de la taxe ; le bouton disparaît. | Ajout |
| E8.4 | `E8.4-fiche-ticket-sejour.html` | Sur la fiche d’un ticket d’hôtel payé : la section « Séjour » relit l’hébergement, les dates, les personnes et la taxe de séjour payée avec le ticket (2,97 €, hors TVA) ; 297,00 € TTC de nuitée et de petit-déjeuner à 10 %. | Ajout |
| E8.4 | `E8.4-fiche-facture-chantier.html` | Sur la fiche de la situation n° 1 du chantier Le Bihan (12 000,00 € TTC, HT 10 909,09 €, TVA 1 090,91 €) : la section « Chantier et situation » (avancement par ligne, retenue de 600,00 € payable un an après la réception, échéance à fixer), la copie de la mention de certification et l’attestation d’assurance jointe ; acompte de 3 000,00 € imputé, 8 400,00 € payés. | Ajout |
| E8.4 | `E8.4-fiche-facture-retenue-echue.html` | Sur la fiche de la facture d’un chantier réceptionné le 12/11/2026 : la retenue de 1 240,00 € est échue depuis le 12/11/2027 ; le message de la règle et « Encaisser la retenue » (N8.6) apparaissent ; jamais avant l’échéance, jamais sous une opposition. | Ajout |
| E8.4 | `E8.4-fiche-avoir-situation.html` | Sur l’avoir d’une situation, l’avancement ramené imprimé pour chaque ligne qu’il corrige : une ligne de 20 000,00 € TTC à 10 %, situation n° 1 facturée à 80 % (16 000,00 €) au lieu de 60 % ; l’avoir de 4 000,00 € la ramène à 60 % ; la situation n° 2 à 70 % facturera 2 000,00 €. | Ajout |
| E8.5 | `E8.5-produit-formule-hebergement.html` | Sur « Nouveau produit » d’un établissement « Hébergement » : une formule à prix unique (chambre 100,00 € et petit-déjeuner 20,00 € à la carte, 120,00 € TTC) garde ses composants comme un menu ; la part d’hébergement, 90,91 € HT, sert de base à la taxe de séjour proportionnelle. | Ajout |
| E8.6 | `E8.6-service-travaux-decennale.html` | Sur « Nouveau service » d’un établissement « Chantiers », la case « Travaux soumis à l’assurance décennale », cochée d’office ; elle se recopie sur chaque ligne qui vend le service et fait joindre l’attestation d’assurance aux devis et aux factures. | Ajout |
| E8.6 | `E8.6-service-nuitee.html` | Pour une nuitée, le champ « Hébergement vendu » relie le service à l’un des hébergements de l’établissement : sa nature, sa catégorie et son tarif de taxe de séjour s’appliquent à la ligne. | Ajout |
| E8.6 | `E8.6-service-location-moyen-de-transport.html` | Pour une location, la case « Moyen de transport » : le contrat porte alors sa durée, et la location longue d’un moyen de transport à un client établi hors de France est refusée. | Ajout |
| E8.7 | `E8.7-identite-attestations.html` | La section « Attestations d’assurance » de l’identité de la société : chaque attestation déposée avec sa période, son fichier et sa puce ; « Déposer une attestation » et le lien vers la page complète (N8.10) ; chaque établissement « Chantiers » désigne celles qui le couvrent. | Ajout |
| E8.8 | `E8.8-creation-limites-connues.html` | À l’étape « Activités » de la création d’un établissement, une carte « Limites connues » dit, pour chaque activité cochée (ici Hébergement, Location et Restauration), ce que PILIQI ne couvre pas : fiche de police des clients étrangers, planning des chambres, location de logements, location longue d’un moyen de transport hors de France, envoi en cuisine. | Ajout |
| E8.8 | `E8.8-creation-premier-hebergement.html` | Quand « Hébergement » est cochée, la création demande le premier hébergement (nature, catégorie, adresse, numéro de déclaration d’un meublé) ou renvoie à la page « Taxe de séjour » pour le saisir plus tard. | Ajout |
| E8.8 | `E8.8-creation-code-68-20-logements.html` | Pour un code d’activité 68.20 (location de logements), la création ne propose pas « Location » et la carte « Limites connues » dit la limite : les loyers se facturent en lignes exonérées, sans contrat ni dépôt de PILIQI, et le bail d’habitation n’est pas géré. | Ajout |
| E8.9 | `E8.9-clotures-hebergement.html` | Sur « Clôtures de caisse » d’un établissement « Hébergement » : la taxe de séjour collectée, comptée à part et hors chiffre d’affaires (16,98 € en décembre), et, selon Q8.3, les séjours en cours avec leur total provisoire (3 séjours, 1 192,33 €), hors chiffre d’affaires. | Ajout |
| E8.9 | `E8.9-clotures-location.html` | Sur « Clôtures de caisse » d’un établissement « Location » : les dépôts reçus (650,00 €), rendus (150,00 €) et gardés (0,00 €) et les indemnités (0,00 €), comptés à part, hors chiffre d’affaires et hors TVA. | Ajout |
| E8.9 | `E8.9-clotures-restauration.html` | Sur « Clôtures de caisse » d’un établissement « Restauration », selon Q8.2 : les tables encore ouvertes à la clôture du jour sont abandonnées et comptées ici ; chacune s’inscrit au journal. | Ajout |
| E8.9 | `E8.9-releves-location.html` | Sur « Les caisses » (relevés) d’un établissement « Location » : les dépôts reçus, rendus et gardés et les indemnités, comptés à part au-dessus des relevés. | Ajout |
| E8.10 | `E8.10-tableau-de-bord-chantiers.html` | Dans l’« À faire » d’un établissement « Chantiers » : « Retenue de garantie échue : à encaisser. » (deux retenues, 1 940,00 €) et « L’attestation d’assurance de l’établissement finit le 31/12. » ; une tuile « Retenues à encaisser » (4 870,00 €) lue dans les totaux du jour, la retenue jamais en retard avant son échéance. | Ajout |
| E8.10 | `E8.10-tableau-de-bord-hebergement.html` | Dans l’« À faire » d’un établissement « Hébergement » : l’état de la taxe de séjour à établir, le reversement en retard avec l’intérêt de 0,20 % par mois, et les tarifs de l’année qui vient. | Ajout |
| E8.10 | `E8.10-tableau-de-bord-location.html` | Dans l’« À faire » d’un établissement « Location » : « Dépôt de garantie à rendre : contrat clos le 15/11. », jusqu’à ce que le dépôt soit rendu ou gardé en entier. | Ajout |
| E8.11 | `E8.11-telecharger-hebergement.html` | Sur « Télécharger les documents » d’un établissement « Hébergement » : les états de la taxe de séjour et les reversements s’ajoutent aux types de documents, par période. | Ajout |
| E8.11 | `E8.11-telecharger-chantiers.html` | Sur « Télécharger les documents » d’un établissement « Chantiers » : les situations et les retenues de garantie s’ajoutent aux types de documents, par période. | Ajout |
| E8.11 | `E8.11-telecharger-location.html` | Sur « Télécharger les documents » d’un établissement « Location » : les contrats et les mouvements des dépôts de garantie s’ajoutent aux types de documents, par période. | Ajout |
| E8.12 | `E8.12-factures-et-devis-chantiers.html` | Dans les réglages « Factures et devis » d’un établissement « Chantiers » : le taux de retenue de garantie par défaut (5 %) et son mode (déduite, caution, consignation), et une ligne qui dit que l’attestation d’assurance se joint d’office aux devis et aux factures des travaux soumis. | Ajout |

### Corrections proposées

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| F8.1 | `F8.1-identite-assurance-professionnelle.html` | L’aide de la section « Assurance professionnelle » dit « Facultative » sans exception, alors que l’assurance est obligatoire dans un établissement « Chantiers » (la loi impose de joindre l’attestation aux devis et aux factures). | Correction proposée |
| F8.2 | `F8.2-creation-code-55-restauration.html` | Pour un code d’activité 55, « Hébergement » est cochée et « Restauration » est proposée à cocher, avec la bulle « Vous servez le petit-déjeuner ou des repas ? Cochez aussi Restauration. » : un hébergement qui sert le petit-déjeuner ou des repas coche aussi « Restauration ». | Correction proposée |

### Contradictions

Décision de l’éditeur du 13/12/2026 : la recommandation (a) de chaque question s’applique sans réponse. C8.2 (C2) et C8.7 (C7) l’appliquent : leurs règles sont dans `prix-et-tva.md` et `hebergement-chantiers-location.md`, et leurs bandes disent « recommandation appliquée (a) ». C8.1 (C1) reste une question ouverte, parce que la proposition irait contre la règle de l’indemnité hors TVA (`hebergement-chantiers-location.md`, « Dépôts de garantie » ; `paiements-et-avoirs.md`) : ses deux pages gardent leur dessin et leur bande le dit.

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| C8.1 | `C8.1-garder-une-part-remise-en-etat.html` | Le motif « Remise en état du bien loué » : le geste produit une facture « Frais de remise en état » de 80,00 € TTC à 20 % (HT 66,67 €, TVA 13,33 €) que le dépôt règle, au lieu d’une indemnité sans TVA. | Contradiction |
| C8.1 | `C8.1-garder-une-part-perte-ou-destruction.html` | Le motif « Perte ou destruction du bien » : seul cas qui reste une indemnité de 80,00 € hors du champ de la TVA, avec son reçu d’indemnité numéroté. | Contradiction |
| C8.2 | `C8.2-service-reparation-ou-entretien.html` | La case « Réparation ou entretien » du service d’un établissement « Chantiers » : une réparation ou un entretien de moins de 1 000,00 € TTC par document prend le taux réduit sans certification du client. | Contradiction |
| C8.2 | `C8.2-facture-moins-de-1000-euros.html` | Une facture de réparation de 999,99 € TTC à 10 % sans certification du client : la mention allégée remplace la certification (nom et adresse du client et de l’immeuble, nature des travaux, « Immeuble achevé depuis plus de deux ans »). | Contradiction |
| C8.2 | `C8.2-facture-travaux-d-urgence.html` | La case « Travaux d’urgence » de la facture : la certification du client est impossible, le prestataire porte la mention du § 170 du BOFiP, au taux de 10 % seulement ; ici un dépannage de 1 540,00 € TTC. | Contradiction |
| C8.2 | `C8.2-fiche-client-attestation-annuelle.html` | La fiche d’un client professionnel de la maquette, avec dans un encadré « Ajout » la carte « Attestation annuelle d’opérateur » : l’année qu’elle couvre, sa date, son fichier ; les documents de cette année impriment « Attestation annuelle du … reçue le … » au lieu de la mention de certification. | Contradiction |
| C8.7 | `C8.7-hebergements-prestations.html` | La fenêtre « Ajouter un hébergement » pour un meublé qui n’offre à tout client qu’une prestation sur quatre (le linge de maison) : le message dit que sa nuitée est exonérée de TVA et que la société doit déclarer le motif « Location d’un logement, hors hébergement » dans ses paramètres fiscaux ; derrière, une carte par hébergement avec ses prestations et ce que donne sa nuitée. | Contradiction |
| C8.7 | `C8.7-sejour-refuse-sans-motif.html` | Un séjour dans un meublé qui n’offre qu’une prestation sur quatre : sa nuitée est exonérée, avec le motif « location d’un logement, hors hébergement » ; la société ne l’ayant pas déclaré dans ses paramètres fiscaux, la vente est refusée avec le message de la règle ; la taxe de séjour reste due. | Contradiction |
| C8.7 | `C8.7-sejour-de-plus-de-trente-nuitees.html` | Un séjour de quarante-cinq nuitées dans un hôtel qui offre les quatre prestations : au-delà de trente nuitées, le séjour garde le taux de l’hébergement (CGI, art. 261 D, 4°, b et b bis) ; la note le dit ; la taxe de séjour se calcule comme pour tout séjour. | Contradiction |

## Recommandations appliquées pour les questions

Décision de l’éditeur du 13/12/2026 : la recommandation (a) de chaque question s’applique sans réponse. Q8.2 à Q8.7 sont reprises par les règles (`caisse-et-clotures.md`, `hebergement-chantiers-location.md`, `societe-et-etablissements.md`) ; chaque bande dit « Q8.n, recommandation appliquée (a) : … » et cite sa règle. Q8.1 et Q8.8 gardent « choix par défaut a ».

| Question | Choix dessiné (a) | Où il se voit |
|---|---|---|
| Q8.1 | Le mode « Sur place » ou « À emporter » de la vente s’applique d’office à chaque ligne et se change ligne par ligne ; le ticket regroupe ses lignes par mode et par taux. | E8.1 (restauration), E8.3 (restauration) |
| Q8.2 | Une table est un panier mis en attente, nommé par son numéro, plusieurs à la fois ; « Imprimer l’addition » imprime « Addition provisoire, ne vaut pas ticket » et s’inscrit au journal des événements ; une table encore ouverte à la clôture du jour est abandonnée et inscrite au journal (`caisse-et-clotures.md`). | N8.12, E8.1 « Tables », E8.9 |
| Q8.3 | Un séjour en cours, sans valeur fiscale, ouvert à l’arrivée ; « Mettre sur la chambre » y ajoute une consommation, une ligne ajoutée s’annule par une ligne tracée inscrite au journal des événements ; « Imprimer la note provisoire » ; « Facturer le séjour » émet un seul ticket ou une seule facture ; le ticket Z compte à part les séjours en cours (`hebergement-chantiers-location.md`, `caisse-et-clotures.md`). | N8.11, E8.1 « Mettre sur la chambre », E8.9 |
| Q8.4 | Un contrat numéroté à sa signature (série « CTR », par établissement et par année), imprimé, signé sur papier ou accepté par le lien d’un devis ; à chaque échéance PILIQI prépare le loyer en brouillon, la liste « À émettre » l’émet d’un geste (`hebergement-chantiers-location.md`). | N8.7, N8.8, numéros de contrat |
| Q8.5 | La location de logements (code 68.20) est une limite connue : l’activité « Location » ne leur est pas proposée à la création et la limite est dite ; les loyers se facturent en lignes exonérées, sans contrat ni dépôt de PILIQI (`societe-et-etablissements.md`, « Limites connues »). | E8.8 (dont `E8.8-creation-code-68-20-logements`) |
| Q8.6 | Pas de planning des chambres : il reste hors de PILIQI (limite connue) ; une réservation payée d’avance est un acompte. | E8.8 |
| Q8.7 | Les tarifs de la taxe de séjour du catalogue de la DGFiP sont proposés puis confirmés un à un, ou saisis à la main ; un tarif confirmé se copie dans les réglages et se fige (`hebergement-chantiers-location.md`). | N8.1 « Tarifs » |
| Q8.8 | En lecture seule continuent l’état et le reversement de la taxe de séjour, la note d’une réception ou d’une opposition, l’encaissement d’une retenue échue et le rendu d’un dépôt ; aucune vente, aucune situation, aucun contrat, aucun dépôt reçu, aucun e-mail ; un bandeau le dit. | états de lecture seule de N8.1, N8.4, N8.6, N8.8, N8.9 |

## Ce qui n’est pas dessiné, et pourquoi

- **C3, C4, C5, C6** : pas de page. Leur règle installée est la bonne ou l’étude ne propose qu’un texte ; aucun écran ne change selon la proposition, et la consigne n’en demande pas.
- **Reçu d’indemnité** : montré dans les pages N8.9 « Garder une part » (dommage au bien loué), pas comme page E à part.
- **Plan de salle** (choix c de Q8.2) et **planning des chambres** (choix de Q8.6) : non dessinés, ils ne sont pas le choix a.
- **Envoi en cuisine**, **location de logements** : hors de PILIQI, dits dans la carte « Limites connues » d’E8.8 ; aucun écran à dessiner.

## Hypothèses à confirmer

- « Départ sans paiement signalé le … » : l’étude (D2) dit que le départ sans paiement se signale au maire sous huit jours ; la fiche dessinée montre le bouton avant le 10/12/2027 pour un départ du 03/12/2027, et la date du signalement après le geste. À confirmer si l’éditeur veut un autre délai.
- Le tableau de bord (E8.10) et les listes que la maquette montre (dernières ventes, chiffres du jour) gardent les chiffres figés de la maquette actuelle ; seuls les « À faire » et la tuile ajoutée sont de la partie 8. Sur la caisse, le devis et la facture, les lignes de vente sont celles d’un établissement de l’activité.
- Les dates et les montants des exemples de séjour, de chantier et de location sont inventés mais cohérents d’une page à l’autre ; le BOFiP cité est « BOI-LETTRE-000280 » (modèles de la mention de certification), repris dans le bloc de certification des devis et des factures de chantier.
- Les pages C8.2 (« moins de 1 000 € », « Travaux d’urgence », attestation annuelle d’opérateur) et C8.7 (trois prestations sur quatre, séjour de plus de trente nuitées) appliquent les recommandations a de C2 et de C7, reprises par `prix-et-tva.md` et `hebergement-chantiers-location.md` ; les articles du CGI cités sont ceux des règles (261 D, 4°, b et b bis). Le motif « Location d’un logement, hors hébergement » se déclare dans les paramètres fiscaux de la société, sur l’écran N3.4 « Motifs d’exonération » de la partie 3 (`images-module-03/N3.4-motifs-d-exoneration.html`), qui le liste avec sa mention « Exonération de TVA, article L. 231-21 du CIBS ».

## Contrôles faits

- Chaque page, à 1 280 et à 390 px, clair et sombre : Inter chargée, aucun appel extérieur, aucune classe CSS sans règle, aucun défilement de côté, contraste du texte d’au moins 4,5 et des bordures d’au moins 3 dans les parties dessinées (par script, y compris avec `data-theme="dark"`), aucune étiquette « Ajout » ni « Correction proposée » qui recouvre un texte.
- Tous les SIREN et SIRET des pages passent la clé de Luhn ; aucune page ne contient « magasin », de script ni d’adresse extérieure.
- Les textes copiés d’une règle le sont mot pour mot ; les textes que j’ai écrits sont recensés plus bas.
- Les images de départ et les parties figées des écrans existants montrent la maquette actuelle sans la corriger : leurs défauts de contraste y sont laissés (pastilles vertes ou orange de statut des fiches, bouton de tri en sombre, étoile des champs obligatoires en sombre).

## Textes proposés par Claude (nouveaux, à faire accepter)

Les textes ci-dessous ne sont pas écrits mot pour mot dans une règle ; ils sont de moi. Chacun est suivi de la première page où il figure. Sont aussi de moi, sans figurer dans ce tableau : les phrases des bandes (résumé de chaque page, lignes D1 à D8, F8.1, F8.2, C8.1, C8.2, C8.7, « Q8.n, choix par défaut a » et « Correction proposée »), les titres de blocs et les libellés ajoutés aux écrans nouveaux, et les textes des modèles de la mention de certification repris de l’étude.

| Texte | Pages |
|---|---|
| L’avancement de cette ligne ne peut pas descendre sous 60 % : corrigez par un avoir. | N8.5-nouvelle-situation-refus-avancement |
| Ces travaux sont au taux de 10 % : la mention de certification du client est obligatoire (BOI-TVA-LIQ-30-20-90-40). | E8.3-facture-certification-manquante et 1 autre(s) |
| L’avancement d’une ligne ne peut pas dépasser 100 %. | N8.5-nouvelle-situation-refus-plus-de-100 |
| Avancez au moins une ligne : une situation sans avancement ne se facture pas. | N8.5-nouvelle-situation-aucune-ligne-avancee |
| Certification du client portée sur le devis n° DEV-RRN-2027-000058 accepté le 12/07/2027 | E8.3-facture-certification-manquante et 10 autre(s) |
| Aucune attestation d’assurance décennale : Rennes · Rénovation ne peut émettre ni devis ni facture de travaux. | N8.10-attestations-d-assurance-aucune et 1 autre(s) |
| Ce PDF contient un contenu actif et n’est pas accepté : imprimez-le en PDF depuis votre lecteur pour en obtenir une copie propre, puis déposez-la de nouveau. | N8.10-deposer-une-attestation-fichier-refuse |
| Facultative, sauf pour un établissement « Chantiers » : la loi impose alors l’assurance et joint son attestation aux devis et aux factures. | F8.1-identite-assurance-professionnelle |
| prestation effectuée dans une urgence telle que la certification par le client prévue par la loi avant l’exécution des travaux ou leur facturation est impossible et que, au vu des éléments dont il dispose, son intervention a eu lieu dans un local à usage d’habitation | C8.2-facture-travaux-d-urgence |
| Immeuble achevé depuis plus de deux ans | C8.2-facture-moins-de-1000-euros |
| Dépôt de garantie à rendre : contrat clos le 15/11. | E8.10-tableau-de-bord-location et 2 autre(s) |
| Créez votre premier contrat de location. | N8.7-contrats-de-location-vide |
| Plus de trente jours : la location se taxe dans le pays du client. | N8.8-nouveau-contrat-moyen-de-transport-refus |
| Cette location se taxe hors de France : PILIQI ne la gère pas. | N8.8-nouveau-contrat-moyen-de-transport-refus |
| Dépôt de garantie reçu | N8.9-recevoir-un-depot et 2 autre(s) |
| Une empreinte de carte bancaire n’encaisse rien : elle ne s’enregistre pas. Seul un débit réel se note. | N8.9-recevoir-un-depot et 2 autre(s) |
| Ouvrez votre caisse pour recevoir ou rendre un dépôt. | N8.9-recevoir-un-depot-caisse-fermee |
| Le montant ne dépasse pas ce qui reste du dépôt : 500,00 €. | N8.9-rendre-le-depot-au-dela-du-reste |
| Cet établissement est en lecture seule : le dépôt se rend par virement ou par chèque, la caisse étant fermée. | N8.9-rendre-le-depot-lecture-seule |
| Le montant gardé ne dépasse pas ce qui reste du dépôt : 500,00 €. | N8.9-garder-une-part-au-dela-du-reste |
| Une résidence principale ne se loue en meublé de tourisme que cent vingt jours par an, ou moins, jusqu’à quatre-vingt-dix, si la commune l’a décidé (code du tourisme, L. 324-1-1, IV) : PILIQI ne suit pas ces jours. | N8.1-taxe-de-sejour-ajouter-un-hebergement et 2 autre(s) |
| Ajoutez votre premier hébergement pour calculer la taxe de séjour. | N8.1-taxe-de-sejour-aucun-hebergement |
| Le tarif s’entend hors taxes additionnelles, par personne et par nuit ; chaque tarif confirmé se copie et se fige : un tarif voté plus tard ne change pas les ventes passées. | N8.1-taxe-de-sejour-tarifs |
| Le plancher 2027 de cette catégorie est de 0,50 € : la loi applique ce plancher. | N8.1-taxe-de-sejour-ajouter-un-tarif-sous-le-plancher |
| Le tarif d’une catégorie ne dépasse pas celui d’une catégorie supérieure de même nature : 0,90 € pour 3 étoiles. | N8.1-taxe-de-sejour-ajouter-un-tarif-refuse |
| Le taux d’un hébergement non classé va de 1 % à 5 % du prix de la nuitée par personne. | N8.1-taxe-de-sejour-ajouter-un-taux-refuse |
| Aucun tarif de taxe de séjour n’est saisi pour 2028 : saisissez-les avant le 1er janvier, ou proposez ceux du catalogue. | N8.1-taxe-de-sejour-tarifs-2028-a-saisir |
| Aucun tarif pour 2028. | N8.1-taxe-de-sejour-catalogue-non-publie et 1 autre(s) |
| Le catalogue des tarifs de 2028 n’est pas encore publié. | N8.1-taxe-de-sejour-catalogue-non-publie |
| Ces tarifs viennent du catalogue de la DGFiP. Vous en répondez : confirmez chacun, ou saisissez le vôtre. | N8.1-taxe-de-sejour-proposer-les-tarifs-du-catalogue |
| PILIQI propose celles du département de chaque hébergement ; vous confirmez chacune avec sa date de début. | N8.1-taxe-de-sejour-taxes-additionnelles |
| La départementale n’existe que là où le département l’a instituée : vérifiez-le avant de confirmer. | N8.1-taxe-de-sejour-taxes-additionnelles-a-confirmer |
| 1 séjour listé à part : la plateforme collecte la taxe, hors du montant à reverser. | N8.1-taxe-de-sejour-etat-a-etablir |
| 1 personne non assujettie (domiciliée dans la commune) : comptée à part. | N8.1-taxe-de-sejour-etat-a-etablir |
| Un séjour garde « Départ sans paiement signalé le 15/11/2027 » : la taxe reste due par l’établissement si la demande d’exonération n’est pas déposée sous huit jours. | N8.1-taxe-de-sejour-etat-a-etablir |
| Un état établi ne change plus ; un document émis après lui entre dans l’état suivant. Il se garde dix ans. | N8.1-taxe-de-sejour-etat-a-etablir et 1 autre(s) |
| L’intérêt de retard se saisit à part, après le reversement. | N8.1-taxe-de-sejour-noter-le-reversement et 1 autre(s) |
| Les périodes et les dates de reversement sont celles de la délibération de la commune (CGCT, L. 2333-34, I). | N8.1-taxe-de-sejour-reglages |
| Pour un loueur professionnel, la plateforme ne collecte la taxe que si l’établissement l’y a habilitée (CGCT, L. 2333-34, II). | N8.1-taxe-de-sejour-reglages |
| Taxe au forfait : rien ne s’ajoute à vos factures ; la taxe est une charge de l’établissement. | N8.1-taxe-de-sejour-forfait |
| La plateforme collecte la taxe : aucune ligne « Taxe de séjour ». | N8.2-sejour-plateforme |
| Aucun tarif de taxe de séjour pour la nuit du 01/01 : ajoutez-le dans « Taxe de séjour ». | N8.2-sejour-refus-aucun-tarif |
| Les exonérés et les non assujettis ne peuvent pas être plus nombreux que les personnes du séjour. | N8.2-sejour-refus-exoneres |
| Le départ est après l’arrivée : choisissez une date de départ plus tardive. | N8.2-sejour-refus-depart-avant-arrivee |
| Ouvrez un chantier depuis un devis accepté. | N8.3-chantiers-vide |
| La retenue de garantie sera due le 03/12/2028, un an après la réception, et ne se relance jamais avant. | N8.4-chantier-noter-la-reception et 1 autre(s) |
| La notification se fait avant l’échéance de la retenue : le 10/09/2027. | N8.4-chantier-noter-une-opposition-apres-l-echeance |
| Aucune retenue en cours. | N8.6-retenues-a-encaisser-vide |
| Déposez votre attestation d’assurance décennale. | N8.10-attestations-d-assurance-aucune |
| Aucune attestation d’assurance ne couvre cet établissement. | N8.10-attestation-de-l-etablissement-aucune |
| Ouvrez un séjour à l’arrivée du client : le bar et le restaurant s’ajoutent à la chambre, tout se règle au départ. | N8.11-sejours-en-cours-vide |
| Indiquez le motif de l’annulation. | N8.11-annuler-une-ligne-sans-motif |
| Le départ prévu de ce séjour était le 02/12/2027 : facturez-le ou changez le départ prévu. | N8.11-sejour-depart-passe |
| Aucune table ouverte. Ouvrez une table, imprimez l’addition, encaissez quand le client part. | N8.12-tables-aucune |
| Cette table est déjà ouverte : reprenez-la. | N8.12-nouvelle-table-numero-deja-ouvert |
| Addition provisoire, ne vaut pas ticket | E8.1-caisse-restauration-tables et 7 autre(s) |
| Cette table vient d’être modifiée : rechargez-la. | N8.12-table-modifiee |
| Aucun tarif de taxe de séjour pour 2028 : ajoutez-les dans « Taxe de séjour ». | E8.10-tableau-de-bord-hebergement |
| Un séjour de plus de trente nuitées garde le taux de l’hébergement : les 45 nuitées sont à 10 %. | C8.7-sejour-de-plus-de-trente-nuitees |

## Remise et redessins du 13/12/2026

Décisions de l’éditeur du 13/12/2026 appliquées à ce dossier.

- **Bandes** : Q8.2 à Q8.7, C2 et C7 ne sont plus « en attente » : elles disent « recommandation appliquée (a) » et citent leur règle ; plus aucune page ne dit « n’existe que si l’éditeur répond a ». C1 reste une question ouverte (elle irait contre la règle de l’indemnité) : C8.1 garde son dessin et sa bande le dit.
- **Q8.2, Q8.3 (004, 030, 043 et N8.11, N8.12)** : l’image de la caisse de la maquette (004, 030, 043) n’est changée que par des liserés « Ajout » (bouton « Tables », « Mettre sur la chambre », mode de la vente) ; N8.12 garde ses six pages, avec le journal des événements dit sur l’addition provisoire ; sur N8.11, la ligne annulée est dite inscrite au journal des événements.
- **Q8.4 (N8.7, N8.8)** : le bouton « Préparer les loyers » est retiré (c’est une tâche planifiée qui prépare le brouillon à chaque échéance) ; la liste s’appelle « À émettre » ; la fiche du contrat montre son mode de signature.
- **Q8.5** : nouvelle page `E8.8-creation-code-68-20-logements` (la création d’un établissement de code 68.20 ne propose pas « Location » et dit la limite).
- **Q8.7 (N8.1)** : la page « Proposer les tarifs du catalogue » garde son dessin, déjà conforme à la règle (un tarif confirmé se copie dans les réglages et se fige).
- **C2 (066, 067, C8.2)** : la fiche du client avec son attestation annuelle d’opérateur est refaite sur la fiche client de la maquette, dans un liseré « Ajout » ; la mention du prestataire des travaux d’urgence cite le § 170 ; la facture de moins de 1 000 € dit que le taux normal revient à 1 000,00 € TTC ou plus.
- **C7 (C8.7, N8.1)** : la nuitée n’est au taux de l’hébergement que si l’hébergement offre à tout client au moins trois des quatre prestations ; sinon elle est exonérée, avec le motif « location d’un logement, hors hébergement », et sans ce motif la vente est refusée avec le message de la règle ; un séjour de plus de trente nuitées garde le taux. La carte d’hébergement de N8.1 et la fenêtre « Ajouter un hébergement » portent les quatre prestations.
- **Avant et après** : chaque écran de la page de revue qui touche un écran existant montre « Tel qu’il est » ; les écarts de texte entre le départ et l’image dessinée venaient de l’établissement choisi pour l’exemple (menu des activités cochées) et sont dits « pas le même état », sans ligne « Changé ».
- **Écran de la société** : le motif « Location d’un logement, hors hébergement » se déclare sur l’écran N3.4 « Motifs d’exonération » de la partie 3, déjà dessiné (`images-module-03/N3.4-motifs-d-exoneration.html`) ; le message de C8.7 renvoie à ces paramètres fiscaux, mot pour mot comme `prix-et-tva.md`.

## Reprise des règles

Les textes écrits mot pour mot dans les règles :

| Règle | Texte | Page |
|---|---|---|
| tableau-de-bord.md | Reversement en retard depuis le 10/11 : un intérêt de 0,20 % par mois s’ajoute (CGCT, L. 2333-38). | E8.10-tableau-de-bord-hebergement et 2 autre(s) |
| hebergement-chantiers-location.md | Déposez l’attestation d’assurance décennale en vigueur au 03/12/2027 : la loi impose de la joindre à ce document (code des assurances, L. 243-2). | E8.2-devis-sans-attestation et 5 autre(s) |
| tableau-de-bord.md | Votre attestation d’assurance finit le 31/12 : déposez la suivante. | N8.10-attestations-d-assurance |
| tableau-de-bord.md | L’attestation d’assurance de l’établissement finit le 31/12. | E8.10-tableau-de-bord-chantiers et 1 autre(s) |
| hebergement-chantiers-location.md | Ce dépôt dépasse le prix de la location : la part excédentaire est taxable dès l’encaissement. | N8.9-recevoir-un-depot-au-dela-du-prix |
| hebergement-chantiers-location.md | Ce meublé n’a pas de numéro de déclaration : la loi l’exige sur toute offre (code du tourisme, L. 324-2). | N8.1-taxe-de-sejour-ajouter-un-meuble-sans-numero et 2 autre(s) |
| hebergement-chantiers-location.md | Le plafond 2027 de cette catégorie est de 1,70 € : la loi applique ce plafond. | N8.1-taxe-de-sejour-ajouter-un-tarif-au-dessus-du-plafond |
| tableau-de-bord.md | Retenue de garantie échue : à encaisser. | E8.10-tableau-de-bord-chantiers et 3 autre(s) |
| hebergement-chantiers-location.md | Retenue de garantie remplacée par une caution bancaire | N8.4-chantier-caution-bancaire |
| hebergement-chantiers-location.md | Retenue de garantie consignée auprès de Étude notariale Prigent, Rennes | N8.4-chantier-consignation |
| documents-de-vente.md | Autoliquidation | N8.5-situation-en-autoliquidation |
| hebergement-chantiers-location.md | Signalez ce départ au maire avant le 10/12/2027 (CGCT, L. 2333-35). | E8.4-fiche-facture-sejour |
| tableau-de-bord.md | État de la taxe de séjour à établir avant le 10/12. | E8.10-tableau-de-bord-hebergement |
| tableau-de-bord.md | Dépôt de garantie à rendre : contrat clos le 15/11. | E8.10-tableau-de-bord-location et 2 autre(s) |


## Balayage des données du 14/12/2026

- Données fixes · code d’activité 55.10Z → 55.10Y (4 pages).
- Données fixes · code d’activité 68.20A → 68.20G (1 page).
- Images · 4 pages recapturées sur 4 modifiées (16 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : E8.8-creation-code-68-20-logements, E8.8-creation-limites-connues, E8.8-creation-premier-hebergement, F8.2-creation-code-55-restauration.
