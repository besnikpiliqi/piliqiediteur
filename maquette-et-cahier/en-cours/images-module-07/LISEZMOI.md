# Partie 7 : images des écrans, à faire accepter par l’éditeur

137 pages dessinées pour la partie 7 (devis : lien public, réponse notée par l’établissement, devis signé hors de l’établissement ; e-mails ; preuves d’exonération ; détaxe ; ventes dans l’Union) : 75 pages d’écrans nouveaux, 46 pages d’ajouts à des écrans existants et 16 pages de corrections proposées, soit 548 images, plus 17 images de départ en deux tailles (34 images). Ce sont des images : aucun code n’est écrit. Rien ne remplace les règles de `.claude/rules/` ni l’étude de la partie 7 ; en cas d’écart, elles priment.

## Comment lire ce dossier

- `index.html` montre les images, en trois groupes : écrans nouveaux, ajouts aux écrans existants, corrections proposées ; les images de départ viennent après, dans leur propre section. Chaque image est dans un simple `<div class="cadre">`, sans chargement différé et sans défilement de côté.
- Chaque page HTML est autonome, du même nom que ses images, sans script ni appel extérieur ; la police Inter est intégrée et les icônes sont en SVG dans la page. Les fenêtres sont dessinées ouvertes, la page derrière elles est `inert`.
- Chaque page existe en mode clair et sombre, à 1 280 et à 390 px, en WebP sans perte au facteur 2 : `<page>-<clair|sombre>-<1280|390>.webp`.
- Chaque page porte en tête une bande « Annotation de maquette · ne se code pas » : une ligne par point, qui commence par « Nouveau · », « Ajout · » ou « Correction proposée · » puis le repère, par la décision de l’étude qui s’y applique (« R63 · » à « R73 · », « D1 » à « D11 » de l’étude), par « Cn » (contradiction) ou par « Q7.n, choix par défaut a : … » quand la page dépend d’une question ouverte. Cette bande n’est pas un écran.
- **Contradictions** : C1 à C7 sont des décisions de l’éditeur du 10/12/2026 ; leur bande commence par « Cn · décision de l’éditeur du 10/12/2026 » et cite la règle (la règle installée a été mise à jour). Les 14 pages concernées sont dessinées chacune à part ; chacune est une page à part, et aucune page qui suit une règle installée n’en reprend un élément. Ce sont : C1 (nouvelle version d’un devis et état « Remplacé »), C2 (le PDF dès la première visite du lien), C3 (rétractation en ligne sur le lien, après l’acceptation), C4 (client professionnel protégé comme un particulier), C6 (rétractation ouverte pendant la suspension de la société), C7 (devis sans droit de rétractation) et le remboursement de ce que le client a payé (décision de l’éditeur du 12/12/2026). C5 (monnaie du devis) ne se dessine pas : Q7.7, choix a, garde l’euro seul.
- **Dit une fois ici, pas sur chaque page** : les écrans nouveaux sont dessinés dans le style des modules 1 à 3 (`module-7.css` n’ajoute que ce qui manquait) ; les ajouts et les corrections gardent l’écran existant figé tel que la maquette le rend, et seule la partie encadrée est nouvelle : l’ajout est entouré d’un liseré en tirets avec l’étiquette « Ajout », la correction est encadrée avec l’étiquette « Correction proposée » et la bande dit « Aujourd’hui : … Proposé : … ». Aucun écran existant n’est redessiné.
- **La page publique du client** (N7.1) porte l’identité de l’établissement, jamais la marque PILIQI ni « Se connecter » : elle n’a ni menu ni couleur d’interface, et son pied reprend les liens du pied des pages publiques de la maquette (mentions légales, politique de confidentialité, conditions générales d’utilisation, aide) ; le médiateur de la consommation s’imprime au pied du PDF, pas sur cette page. Elle ne dit rien d’un autre établissement ni d’une autre société ; un lien qui ne vaut pas dit seulement « Ce lien n’est pas valable. ».
- Aucun écran n’appelle le serveur pour un geste qui ne change que l’affichage (aperçu d’un e-mail, liste ouverte, filtre) ; le mot « magasin » n’apparaît nulle part : PILIQI parle d’établissements. Rien dans le panneau d’un établissement ne laisse deviner un autre établissement ni une autre société ; une ligne ne s’y désigne jamais par son `id`.
- Les champs de date sont dessinés en jj/mm/aaaa : le navigateur qui a servi aux captures les écrit en mm/jj/aaaa quand aucun réglage régional n’est donné, ce qui ferait lire « 01/02/2028 » pour le 2 janvier. L’écran réel suit la langue du navigateur (point F6.11 de la partie 6).

## Images de départ

Pour chaque écran existant touché par un ajout, `depart-<repère>-<écran>-clair-<1280|390>.webp` montre l’écran tel que la maquette actuelle le rend, sans bande, sans ajout et sans correction, en mode clair seulement. Chacun a sa page HTML du même nom.

| Image de départ | Écran existant |
|---|---|
| `depart-E7.1-devis-clair-<1280 ou 390>.webp` | Devis |
| `depart-E7.2-fiche-d-un-devis-brouillon-clair-<1280 ou 390>.webp` | Fiche d’un devis (brouillon) |
| `depart-E7.2-fiche-d-un-devis-envoye-clair-<1280 ou 390>.webp` | Fiche d’un devis (envoyé) |
| `depart-E7.2-fiche-d-un-devis-accepte-clair-<1280 ou 390>.webp` | Fiche d’un devis (accepté) |
| `depart-E7.3-creer-un-devis-clair-<1280 ou 390>.webp` | Créer un devis |
| `depart-E7.4-factures-et-devis-clair-<1280 ou 390>.webp` | Factures et devis |
| `depart-E7.5-relances-clair-<1280 ou 390>.webp` | Relances |
| `depart-E7.6-fiche-d-une-facture-clair-<1280 ou 390>.webp` | Fiche d’une facture |
| `depart-E7.6-fiche-d-un-ticket-clair-<1280 ou 390>.webp` | Fiche d’un ticket |
| `depart-E7.7-fiche-d-un-avoir-clair-<1280 ou 390>.webp` | Fiche d’un avoir |
| `depart-E7.8-creer-facture-clair-<1280 ou 390>.webp` | Créer une facture |
| `depart-E7.9-tableau-de-bord-clair-<1280 ou 390>.webp` | Tableau de bord |
| `depart-E7.9-tableau-de-bord-de-la-societe-clair-<1280 ou 390>.webp` | Tableau de bord de la société |
| `depart-E7.9-identite-de-la-societe-clair-<1280 ou 390>.webp` | Identité de la société |
| `depart-E7.9-tva-de-la-societe-clair-<1280 ou 390>.webp` | TVA de la société |
| `depart-E7.9-fiche-client-particulier-clair-<1280 ou 390>.webp` | Fiche d’un client particulier |
| `depart-E7.9-fiche-client-professionnel-clair-<1280 ou 390>.webp` | Fiche d’un client professionnel |

## Données fictives

Dates ancrées au 03/12/2027 (un vendredi) ; la société est « Mobile Express » (SIREN 005 569 900), l’établissement « Montreuil · Croix-de-Chavaux » (MTR) comme aux parties précédentes, avec ses vendeurs et ses clients de la maquette (Camille Roux, Alex Martin, Eden Faure, SAS Nettoyage Pro Est, Opérateur Mobile Exemple, Atelier Mobile Bruxelles SRL…). Chaque SIREN et chaque SIRET dessiné passe la clé de Luhn (vérifié par script) ; les numéros de TVA français passent la clé française ; les montants sont exacts au centime, ligne par ligne (TTC = HT + TVA) et recalculés à part par `controle7.py` ; l’euro est la seule monnaie.
- **Numéros de TVA étrangers : ce sont des exemples au bon format**, pas des numéros réels ni validés auprès de VIES : DE812345676 (Allemagne, Handyteile Berlin GmbH), NL123456782B01 (Pays-Bas), XI123456789 (Irlande du Nord), ESB12345674 (Espagne), EL001234569 (Grèce, dont le préfixe est EL, non GR). Aucune consultation VIES n’est dessinée avec un résultat réel.
- Séries : une série par établissement et par année (`DEV-MTR-2027-…`, `FAC-MTR-2027-…`, `AV-MTR-2027-…`, `ACC-MTR-2027-…` pour la référence d’une acceptation en ligne ; la maquette actuelle montre ACC-MTR-2027-0004, les images en ajoutent une, 0005). Les bordereaux de détaxe sont `PABLO-2027-0907`, `1182`, `1190` et `1195` (numéros inventés).
- **Repris de la maquette actuelle** : les devis DEV-MTR-2027-000074 à 000078, les factures FAC-MTR-2027-000387, 000390, 000391 et 000394 (SAS Nettoyage Pro Est, 295,10 €), l’avoir AV-MTR-2027-000033, les tickets TK-MTR-2027-007556, 008171, 008178 et 008187 à 008192, la référence d’acceptation ACC-MTR-2027-0004. **Inventés pour ces images** (absents de la maquette actuelle) : DEV-MTR-2027-000071 à 000073 et 000079 à 000081, FAC-MTR-2027-000262, 000366, 000370, 000385, 000388, 000398, 000412, 000413, 000414 et 000415, FAC-MAR-2027-000031 (Saint-Martin), AV-MTR-2027-000034 et 000035, ACC-MTR-2027-0005, TK-MTR-2027-006610 et 008169, et les clients Julien Leroy, Marion Lefèvre, Nadia Garnier, Handyteile Berlin GmbH, Sunrise Trading Ltd, Pacific Gadgets Pty, Parts Lyon BV, Hôtel du Lagon SAS. Les numéros DEV-MTR-2027-000079 à 000081 dépassent la liste actuelle, qui s’arrête à 000078.
- **Histoires suivies d’une page à l’autre** : DEV-MTR-2027-000079 (Camille Roux, 132,90 € TTC) est envoyé le 29/11/2027, accepté en ligne le 03/12/2027 à 09:41, transformé en FAC-MTR-2027-000414 à 10:30, un acompte de 50,00 € payé, puis rétracté le 03/12/2027 à 16:20 : l’avoir AV-MTR-2027-000035 de 132,90 solde les 82,90 € restants et laisse 50,00 € de bon d’avoir ; la page « C1 de la partie 6 » dit de les rendre avant le 17/12/2027. DEV-MTR-2027-000072 (Julien Leroy) est signé hors de l’établissement le mercredi 01/12/2027 : FAC-MTR-2027-000413 s’émet sans paiement, rien ne s’encaisse jusqu’au 08/12/2027 inclus, le premier jour permis est le 09/12/2027 ; Julien Leroy préfère le papier. DEV-MTR-2027-000073 (Marion Lefèvre) est une intervention urgente : le refus est levé.
- L’établissement de La Réunion de F7.10 (« Saint-Denis · Centre ») est imaginé pour cette image : aucun établissement de la démonstration n’est outre-mer ; ses clients ne sont jamais ceux d’un autre établissement.

## Les pages

### Écrans nouveaux

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| N7.1 | `N7.1-lien-devis-particulier.html` | Ce que le client voit en ouvrant le lien reçu par e-mail : l’identité de l’établissement qui envoie, le devis en entier, son droit de rétractation et son formulaire type, « Comment ça marche », puis sa réponse en deux temps (« Vérifier ma réponse », « Refuser le devis »). Aucun PDF avant la réponse. | Nouveau |
| N7.1 | `N7.1-lien-devis-reponse-incomplete.html` | Le nom manque et « Bon pour accord » n’est pas coché : les deux erreurs s’écrivent sous leur champ, rien n’est enregistré. | Nouveau |
| N7.1 | `N7.1-lien-devis-recapitulatif.html` | Le second temps : numéro du devis, établissement, total TTC, nom tapé, choix du début de la prestation ; « Modifier ma réponse » ramène au premier temps sans rien enregistrer ; le bouton final dit « Accepter le devis avec obligation de paiement ». | Nouveau |
| N7.1 | `N7.1-lien-devis-accepte.html` | Après l’acceptation, le même lien ne montre que « Devis accepté le … par … » et le PDF du devis signé ; le client y retrouve son droit de rétractation de quatorze jours et le formulaire type. | Nouveau |
| N7.1 | `N7.1-lien-devis-email-en-echec.html` | Le devis est accepté, mais l’e-mail de confirmation n’a pas pu partir : la page le dit et garde le PDF signé à portée. | Nouveau |
| N7.1 | `N7.1-lien-devis-professionnel.html` | Pour un professionnel : le bouton dit « Accepter le devis », sans droit de rétractation ni demande de commencer avant la fin du délai ; le devis est en hors taxe. | Nouveau |
| N7.1 | `N7.1-lien-devis-refuse.html` | Après un refus, la page ne montre plus que « Votre refus est enregistré. » ; un second envoi du formulaire montre la même confirmation. | Nouveau |
| N7.1 | `N7.1-lien-devis-expire.html` | Le devis n’est plus valable : la page le dit, ne propose aucune réponse et renvoie à l’établissement. | Nouveau |
| N7.1 | `N7.1-lien-devis-retire.html` | L’établissement a retiré le lien avant la fin de la validité : le client lit la cause, jamais un refus sans explication. | Nouveau |
| N7.1 | `N7.1-lien-devis-remplace-par-un-envoi.html` | Un nouvel envoi a rendu ce lien caduc : le client lit « Ce devis a été remplacé par un envoi plus récent. » et se reporte au dernier e-mail. | Nouveau |
| N7.1 | `N7.1-lien-devis-inconnu.html` | Un lien qui ne correspond à aucun devis : « Ce lien n’est pas valable. », et rien d’autre, ni établissement ni société. | Nouveau |
| N7.1 | `N7.1-lien-devis-societe-suspendue.html` | La société est suspendue : le devis ne s’accepte plus en ligne, le client est renvoyé à l’établissement. Cette page ne dessine aucune rétractation (voir la page de la contradiction C6). | Nouveau |
| N7.1 | `N7.1-pdf-des-la-premiere-visite.html` | Le devis offre « Télécharger le devis (PDF) » dès la première visite : le PDF tel qu’il a été envoyé, celui dont l’empreinte est gardée ; l’e-mail d’envoi reste sans PDF. | Nouveau |
| N7.1 | `N7.1-retractation-en-ligne.html` | Après l’acceptation, le lien reste ouvert pour la seule rétractation et montre « Renoncer au contrat ici » jusqu’à la fin du délai, avec sa date (quatorze jours après le jour de l’acceptation) ; il ne reçoit plus aucune autre réponse. | Nouveau |
| N7.1 | `N7.1-retractation-formulaire.html` | Le formulaire de la fonctionnalité : nom et prénom (préremplis du nom tapé), le devis figé, l’adresse e-mail de l’accusé de réception, ce qui est dû si la prestation a commencé, « Confirmer la rétractation ». | Nouveau |
| N7.1 | `N7.1-retractation-adresse-invalide.html` | L’adresse de l’accusé de réception est incomplète : l’erreur s’écrit sous le champ, rien n’est enregistré. | Nouveau |
| N7.1 | `N7.1-retractation-recue.html` | Aussitôt, la rétractation s’enregistre une seule fois : « Rétractation reçue le … à … » et l’accusé de réception, avec le contenu de la déclaration, sa date et son heure ; le devis devient « Rétracté » chez l’établissement. | Nouveau |
| N7.1 | `N7.1-retractation-delai-passe.html` | Le délai est fini : la page dit « Le délai de rétractation a pris fin le … » et ne propose plus rien. | Nouveau |
| N7.1 | `N7.1-retractation-pas-de-droit.html` | Un devis marqué « Pas de droit de rétractation » (réparation urgente demandée par le client) : la page et le PDF impriment « Vous n’avez pas de droit de rétractation pour ce devis (code de la consommation, L. 221-28, 8°) » et n’offrent pas la fonctionnalité. | Nouveau |
| N7.1 | `N7.1-retractation-societe-suspendue.html` | Société suspendue : « Ce devis ne peut plus être accepté en ligne. Contactez l’établissement. », mais la rétractation reste ouverte jusqu’à la fin de son délai et son accusé de réception part ; aucun autre e-mail ne part. | Nouveau |
| N7.2 | `N7.2-envois.html` | La liste des e-mails partis de l’établissement : date et heure, document, nature (« Envoi », « Rappel », « Relance 1 », « Confirmation d’acceptation »), destinataire, état de remise, membre ; « Renvoyer » sur un envoi refusé ou en échec ; « Voir le PDF envoyé ». Aucune mesure d’ouverture : l’état ne vient que des avis du fournisseur d’e-mails. | Nouveau |
| N7.2 | `N7.2-envois-en-echec.html` | Le filtre « En échec » : les envois à reprendre, chacun avec sa cause en clair et « Renvoyer » (nouvel envoi, nouveau jeton). | Nouveau |
| N7.2 | `N7.2-envois-vide.html` | Un établissement qui n’a encore rien envoyé. | Nouveau |
| N7.2 | `N7.2-envois-plafond-atteint.html` | Le plafond de 200 e-mails par heure pour l’établissement (60 par membre) est atteint : les envois restants attendent l’heure suivante, la page le dit avec l’heure du départ. | Nouveau |
| N7.2 | `N7.2-envois-lecture-seule.html` | Une société suspendue : la liste se lit, mais « Renvoyer » est grisé ; seule la confirmation d’acceptation et l’accusé de rétractation d’un devis déjà accepté partent encore. | Nouveau |
| N7.3 | `N7.3-modele-envoi-d-un-devis.html` | Le modèle de l’e-mail d’envoi d’un devis : le lien, la validité, aucun PDF joint, l’identité de l’établissement, la phrase de la politique de confidentialité, aucun pixel ni lien de suivi. | Nouveau |
| N7.3 | `N7.3-modele-rappel-d-un-devis.html` | Le rappel d’un devis sans réponse, envoyé à la main avec « Rappeler au client » : le même lien, que le rappel ne change pas. | Nouveau |
| N7.3 | `N7.3-modele-confirmation-d-acceptation.html` | Le message qui part seul après l’acceptation en ligne : le PDF du devis signé, le droit de rétractation de quatorze jours avec la date de sa fin, le formulaire type. Il ne contient pas « Renoncer au contrat ici ». | Nouveau |
| N7.3 | `N7.3-modele-envoi-d-une-facture.html` | Le premier e-mail de facture à un client dit qu’il reçoit ses factures par e-mail et qu’il peut les demander sur papier ; le PDF est joint. Un devis et un reçu partent toujours, une facture jamais à un client qui la préfère sur papier. | Nouveau |
| N7.3 | `N7.3-modele-envoi-d-un-avoir.html` | L’e-mail d’un avoir au client : le PDF joint, la même phrase « sur papier » au premier envoi, le montant du crédit. | Nouveau |
| N7.3 | `N7.3-modele-relance-cheque-rejete.html` | La relance d’une facture dont un chèque a été contre-passé pour le motif « Chèque impayé » : « Votre chèque n° … a été rejeté le … : le montant reste dû ». Pour un client professionnel, elle ajoute les pénalités et l’indemnité forfaitaire de 40 € ; elle part sans PDF si le client préfère le papier. | Nouveau |
| N7.3 | `N7.3-modele-relance-particulier.html` | La relance à un particulier ne parle jamais de pénalités de retard ni de l’indemnité forfaitaire de 40 €. | Nouveau |
| N7.4 | `N7.4-preuves-intracommunautaire-incomplete.html` | La section « Preuves de l’opération » : la puce « Incomplète », ce qui manque en clair, la déclaration de l’acquéreur attendue au plus tard le 10 du mois suivant, les preuves notées (type, référence, date, « Établie par », « Notée par », pièce), « Noter une preuve » et « Télécharger le modèle de déclaration ». | Nouveau |
| N7.4 | `N7.4-preuves-export-a-fournir.html` | Un export sans sa preuve de sortie : « À fournir », en orange jusqu’au 30e jour après la facture, avec le rappel du 31e jour et de la régularisation au 150e. | Nouveau |
| N7.4 | `N7.4-preuves-export-en-retard.html` | À partir du 31e jour sans preuve de sortie, la puce reste « À fournir » et le rappel passe au rouge ; c’est un rappel interne, qu’aucun délai légal n’impose. | Nouveau |
| N7.4 | `N7.4-preuves-intracommunautaire-prouvee.html` | Deux éléments de deux parties indépendantes l’une de l’autre (le transporteur, l’assureur) et la déclaration écrite de l’acquéreur qui transporte : la puce passe à « Prouvée ». | Nouveau |
| N7.4 | `N7.4-preuves-export-prouve.html` | Une certification de sortie (MRN) suffit : la puce passe à « Prouvée » et l’« À faire » ne la rappelle plus. | Nouveau |
| N7.4 | `N7.4-preuves-etablie-par-le-client.html` | Un élément qui doit venir d’un tiers, établi par le client : la preuve s’enregistre, le statut reste « Incomplète » et dit pourquoi. | Nouveau |
| N7.4 | `N7.4-preuves-preuve-annulee.html` | Une preuve notée par erreur reste à l’écran, barrée, avec l’auteur de l’annulation et son motif ; elle ne compte plus. | Nouveau |
| N7.4 | `N7.4-preuves-saint-martin.html` | À Saint-Martin, une expédition hors de l’île sans TGCA se prouve par deux documents : le document de transport, puis le document de débarquement ou d’importation à destination. | Nouveau |
| N7.4 | `N7.4-preuves-lecture-seule.html` | Une société suspendue peut encore noter et annuler les preuves d’une vente passée : les boutons restent. | Nouveau |
| N7.4 | `N7.4-preuves-sans-autorisation.html` | Un compte qui voit la facture sans l’autorisation « noter les preuves d’exonération et les bordereaux de détaxe » lit les preuves, sans bouton. | Nouveau |
| N7.4 | `N7.4-noter-une-preuve.html` | La fenêtre « Noter une preuve » : « Type » (liste fermée de la nature de la facture), « Référence », « Date du document » (au plus tard aujourd’hui), « Établie par » (obligatoire), « Pièce » facultative. | Nouveau |
| N7.4 | `N7.4-noter-une-preuve-deja-notee.html` | Le même type avec la même référence : le refus de la règle, sous la référence. | Nouveau |
| N7.4 | `N7.4-noter-une-preuve-date-future.html` | Une date postérieure au jour de la saisie est refusée : « La date du document ne peut pas être après aujourd’hui. ». | Nouveau |
| N7.4 | `N7.4-noter-une-preuve-export.html` | Pour un export, la liste propose les preuves de sortie, puis, à défaut, une seule preuve de remplacement. | Nouveau |
| N7.4 | `N7.4-annuler-la-preuve.html` | La fenêtre « Annuler la preuve » : le motif est obligatoire ; la preuve reste à l’écran, barrée. | Nouveau |
| N7.4 | `N7.4-annuler-la-preuve-sans-motif.html` | Sans motif, l’annulation est refusée. | Nouveau |
| N7.4 | `N7.4-modele-de-declaration-de-l-acquereur.html` | Ce que « Télécharger le modèle de déclaration » donne : la déclaration préremplie de la facture, du client, des biens, des quantités et de l’adresse de livraison, en français et en anglais ; l’acquéreur y date, désigne l’État membre de destination, la date et le lieu d’arrivée, qui a accepté les biens, et signe. | Nouveau |
| N7.5 | `N7.5-preuves-et-visas-a-suivre.html` | La page ouverte depuis l’« À faire » : quatre groupes avec leur compteur, « Preuves à fournir » (orange jusqu’au 30e jour, rouge ensuite), « Déclarations de l’acquéreur attendues » (rouge dès le 11), « Bordereaux en attente du visa » avec la date limite, « Ventes à régulariser » (150e jour) ; chaque ligne ouvre sa fiche. | Nouveau |
| N7.5 | `N7.5-preuves-et-visas-a-suivre-rien-a-suivre.html` | Quand toutes les ventes exonérées ont leurs preuves. | Nouveau |
| N7.5 | `N7.5-preuves-et-visas-a-suivre-lecture-seule.html` | Les gestes restent permis dans une société suspendue : la page se lit et ses lignes s’ouvrent toujours. | Nouveau |
| N7.6 | `N7.6-detaxe-aucun-bordereau.html` | La section « Détaxe » d’un ticket entièrement payé : pas encore de bordereau, « Noter le bordereau ». | Nouveau |
| N7.6 | `N7.6-detaxe-noter-le-bordereau.html` | La fenêtre « Noter le bordereau » : « N° du bordereau », « Autres tickets du bordereau » (tickets de l’établissement des trois derniers jours calendaires, payés, sans bordereau), le total TTC figé de l’ensemble. | Nouveau |
| N7.6 | `N7.6-detaxe-bordereau-deja-note.html` | Le numéro de bordereau est unique dans l’établissement : le refus s’écrit sous le champ. | Nouveau |
| N7.6 | `N7.6-detaxe-bordereau-sous-le-seuil.html` | Un total de 100,00 € TTC ou moins avertit sans refuser : « Le seuil de la détaxe est de plus de 100 € TTC. Vérifiez que le bordereau est accepté. ». | Nouveau |
| N7.6 | `N7.6-detaxe-bordereau-note.html` | Le bordereau noté : son numéro, les tickets couverts, le TTC total figé et la date limite du visa (le dernier jour du troisième mois qui suit le mois du premier ticket : 29/02/2028 pour un ticket du 29/11/2027). | Nouveau |
| N7.6 | `N7.6-detaxe-noter-le-visa.html` | La fenêtre « Noter le visa » : « Date du visa » (une fois par bordereau, inscrite au journal d’audit) et la bulle « i » sur la régularisation de la TVA au mois du visa, avec l’exemple de la règle. | Nouveau |
| N7.6 | `N7.6-detaxe-visa-hors-delai.html` | Un visa daté après le dernier jour du troisième mois qui suit le mois du premier ticket (ticket du 10/06/2027 : limite le 30/09/2027) : la vente reste à la TVA française. | Nouveau |
| N7.6 | `N7.6-detaxe-sans-visa-dans-le-delai.html` | Le lendemain de la date limite, sans visa : le bordereau sort de l’« À faire » et la fiche du ticket le dit. | Nouveau |
| N7.6 | `N7.6-detaxe-visa-note.html` | Après le visa : la vente est une exportation exonérée, la TVA est régularisée dans la déclaration du mois du visa ; « Rembourser la détaxe » et « Noter l’annulation » restent à portée. | Nouveau |
| N7.6 | `N7.6-detaxe-avoir-emis.html` | Un avoir émis sur le ticket : le bandeau « Annulez ce bordereau dans PABLO, puis notez l’annulation. » reste tant que l’annulation n’est pas notée. | Nouveau |
| N7.6 | `N7.6-detaxe-noter-l-annulation.html` | La fenêtre « Noter l’annulation du bordereau » : la date, et le n° du nouveau bordereau s’il en reste à émettre (un bordereau ne se modifie pas). | Nouveau |
| N7.6 | `N7.6-detaxe-rembourser-la-detaxe.html` | La fenêtre « Rembourser la détaxe » : le montant (la TVA du bordereau, 74,65 €) et le mode, par qui encaisse dans la caisse. | Nouveau |
| N7.6 | `N7.6-detaxe-societe-suspendue.html` | Dans une société suspendue le visa se note encore ; sa régularisation compte au mois où il est noté, et la fiche dit de la reporter sur la déclaration déposée hors de PILIQI. | Nouveau |
| N7.7 | `N7.7-regulariser-la-vente.html` | Au 150e jour sans preuve de sortie : l’avoir sans retour en stock et la facture à la TVA française au même prix TTC, avec l’aperçu des deux montants ; « Émettre l’avoir et la facture » (un jeton pour chaque émission). | Nouveau |
| N7.7 | `N7.7-regulariser-la-vente-tva-en-plus.html` | Si le client accepte de payer la TVA en plus, la facture reprend le prix hors taxe d’origine : 600,00 € HT, 120,00 € de TVA, 720,00 € TTC. | Nouveau |
| N7.7 | `N7.7-regulariser-la-vente-preuve-notee.html` | Une preuve notée depuis l’ouverture de la fenêtre : « Une preuve a été notée : vérifiez le statut avant de régulariser. », rien n’est émis. | Nouveau |
| N7.7 | `N7.7-vente-deja-regularisee.html` | Une vente déjà régularisée : la puce « Régularisée » et le message qui désigne l’avoir et la facture qui l’ont fait. | Nouveau |
| N7.8 | `N7.8-ventes-a-distance.html` | Deux tuiles, le cumul hors taxe de l’année précédente et de l’année en cours face au seuil de 10 000 €, sans détail par établissement ni par pays ; vert sous 8 000 € ; la case datée « Le seuil de 10 000 € HT des ventes à distance est dépassé » et la phrase des limites. | Nouveau |
| N7.8 | `N7.8-ventes-a-distance-approche-du-seuil.html` | De 8 000 € à 10 000 € sur l’année en cours : la tuile passe à l’orange ; dans un établissement, seul un avertissement sans montant s’affiche. | Nouveau |
| N7.8 | `N7.8-ventes-a-distance-seuil-depasse.html` | Seuil dépassé l’année précédente (14 000,00 € en 2026) : en rouge, toute vente à distance est refusée jusqu’au 31/12/2027 ; la case est cochée, avec sa date et son auteur, en ajout seul. | Nouveau |
| N7.8 | `N7.8-ventes-a-distance-lecture.html` | Un compte qui voit la TVA de la société sans être le propriétaire lit les deux tuiles ; la case datée ne se coche que par le propriétaire. | Nouveau |
| N7.9 | `N7.9-ventes-dans-l-union.html` | La page du mois : « Livraisons intracommunautaires » et « Services autoliquidés par le client », une ligne par numéro de TVA du client, le montant hors taxe du mois, les régularisations de ses avoirs en négatif, les totaux, « Télécharger (CSV) » et « Télécharger (XLSX) ». Aucun établissement ni numéro de document ; PILIQI ne dépose rien. | Nouveau |
| N7.9 | `N7.9-ventes-dans-l-union-aucune-vente.html` | Un mois sans opération : « Aucune vente dans l’Union ce mois-ci. ». Une facture dont le client n’a pas de numéro de TVA de l’Union n’y figure jamais. | Nouveau |

### Ajouts aux écrans existants

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| E7.1 | `E7.1-devis-colonne-envoi.html` | Une colonne « Envoi » : l’état de remise du dernier envoi (« Envoyé », « Remis au serveur du destinataire », « Refusé : adresse inconnue », « En échec »), et le rappel quand il y en a eu un ; « — » pour un brouillon jamais envoyé. Aucune mesure d’ouverture du lien. | Ajout |
| E7.1 | `E7.1-devis-filtres-retracte-et-hors-etablissement.html` | Le filtre de statut propose « Rétracté » (devis accepté puis rétracté par le client particulier) et « Signé hors de l’établissement » (devis dont l’acceptation est notée « signé hors de l’établissement », pour retrouver ceux qui ne reçoivent aucun paiement pendant sept jours). | Ajout |
| E7.1 | `E7.1-devis-etat-retracte.html` | Un devis accepté puis rétracté par un client particulier : l’état « Rétracté » ; il ne se transforme plus en facture. | Ajout |
| E7.1 | `E7.1-devis-nouvelle-version-remplace.html` | Un devis remplacé par une nouvelle version numérotée : « Remplacé », avec le numéro de la version qui le remplace ; l’ancien reste lisible et figé. Cette page va contre la règle actuelle (un devis émis se modifie). | Ajout |
| E7.2 | `E7.2-fiche-devis-brouillon.html` | Un brouillon : « Modifier » et « Dupliquer » sont ajoutés à côté de « Envoyer » ; le brouillon n’a pas de numéro (il se prend à la première émission, par « Envoyer par e-mail » ou « Émettre ») et son PDF porte « Brouillon, sans valeur d’offre ». | Ajout |
| E7.2 | `E7.2-fiche-devis-envoye-envois.html` | Sur un devis envoyé : la section « Envois » (date, nature, destinataire, état de remise) et « Rappeler au client » à côté de « Retirer le lien de réponse » ; « Modifier » s’ajoute aux gestes. | Ajout |
| E7.2 | `E7.2-devis-rappeler-au-client.html` | La fenêtre du rappel : le même lien, une fois par jour au plus, à partir du troisième jour qui suit l’envoi (27/11/2027 pour un envoi du 23/11/2027) et jusqu’à la fin de la validité (23/12/2027). | Ajout |
| E7.2 | `E7.2-devis-retirer-le-lien-confirmation.html` | La fenêtre existante, complétée : l’avertissement « Le client avait jusqu’au 23/12 pour accepter ce devis. Le retirer avant engage la responsabilité de l’établissement (code civil, art. 1116). » et un motif facultatif, inscrit au journal des événements. | Ajout |
| E7.2 | `E7.2-devis-modifier-confirmation.html` | Modifier un devis envoyé dont la validité court demande la même confirmation (avertissement et motif facultatif) ; le lien envoyé devient caduc et le client qui l’ouvre lit « Ce devis a été remplacé par un envoi plus récent. ». | Ajout |
| E7.2 | `E7.2-devis-envoyer-par-e-mail-apercu-et-copie.html` | La fenêtre d’envoi existante complétée : l’objet de l’e-mail, un bouton « Aperçu » (affichage seul, sans appel au serveur), « M’envoyer une copie » (copie cachée à l’adresse de connexion du membre) et le compteur du message (1 000 caractères au plus). | Ajout |
| E7.2 | `E7.2-devis-envoyer-par-e-mail-message-trop-long.html` | Un message de plus de 1 000 caractères est refusé, avec le nombre de caractères. | Ajout |
| E7.2 | `E7.2-fiche-devis-accepte-retractation.html` | Un devis accepté par un particulier : le délai de rétractation (quatorze jours, jusqu’au 17/12/2027), « Noter une rétractation » (rétractation reçue par courrier ou par e-mail) et la section « Envois ». | Ajout |
| E7.2 | `E7.2-devis-noter-une-retractation.html` | La fenêtre : « Date de réception » (de la rétractation reçue par courrier ou par e-mail) et la pièce facultative ; le devis devient « Rétracté », l’établissement en est prévenu. | Ajout |
| E7.2 | `E7.2-fiche-devis-retracte.html` | Un devis rétracté : l’état « Rétracté » et la date de réception de la rétractation, notée par un membre ; la fiche ne propose plus de transformation en facture, l’acceptation reste lisible. | Ajout |
| E7.2 | `E7.2-fiche-devis-accepte-envois.html` | Sur un devis accepté : la section « Envois », avec la confirmation d’acceptation partie au client. | Ajout |
| E7.2 | `E7.2-devis-retractation-en-ligne-recue.html` | La rétractation faite par le client sur le lien : « Rétractation reçue le 03/12/2027 à 16:20 » ; le devis est « Rétracté » sans geste de l’établissement, qui en est prévenu. | Ajout |
| E7.3 | `E7.3-creer-devis-particulier-execution-et-validite.html` | Pour un client particulier : « Délai après l’acceptation » à côté de « Date prévue de la livraison ou de la prestation » (l’un des deux est exigé) et une validité préremplie à trente jours d’après le réglage de l’établissement. | Ajout |
| E7.3 | `E7.3-creer-devis-particulier-execution-manquante.html` | Sans date prévue ni délai, le devis d’un particulier n’est pas émis : les deux champs portent le message. | Ajout |
| E7.3 | `E7.3-creer-devis-signe-hors-de-l-etablissement.html` | La case « Signé hors de l’établissement (chez le client) » sur un devis à un particulier : cochée, la case « Intervention urgente… » apparaît ; le PDF imprimera le droit de rétractation et son formulaire sur une page à part. | Ajout |
| E7.3 | `E7.3-creer-devis-intervention-urgente.html` | La case « Intervention urgente demandée par le client (pièces et travaux strictement nécessaires) » cochée : elle lève le refus de tout paiement pendant sept jours ; PILIQI n’offre pas les autres exceptions de la loi. | Ajout |
| E7.3 | `E7.3-devis-mediateur-manquant.html` | La société n’a pas indiqué son médiateur de la consommation : l’émission d’un devis à un particulier avertit, sans refuser ; le médiateur, quand il est indiqué, s’imprime au pied du devis. | Ajout |
| E7.3 | `E7.3-creer-devis-pas-de-droit-de-retractation.html` | Un devis marqué « Pas de droit de rétractation » avec son motif (biens personnalisés, réparation urgente demandée par le client, prestation à date fixe) : la page du lien et le PDF impriment la phrase de la loi et n’offrent pas la fonctionnalité. | Ajout |
| E7.3 | `E7.3-fiche-client-cinq-salaries.html` | La fiche d’un client professionnel porte la case « Cinq salariés au plus, achat hors de son activité principale » : un tel client est protégé comme un particulier pour un contrat conclu hors de l’établissement. | Ajout |
| E7.3 | `E7.3-creer-devis-professionnel-protege.html` | Sur le devis d’un client professionnel dont la fiche porte la case « Cinq salariés au plus… » : la case « Signé hors de l’établissement (chez le client) » est offerte comme à un particulier ; sans la case de la fiche, elle ne l’est pas. | Ajout |
| E7.4 | `E7.4-factures-et-devis-validite-et-conditions.html` | Dans la section « Devis » : « Validité par défaut des devis » (30 jours proposés, que chaque devis change) et « Conditions de paiement par défaut », reprises sur chaque nouveau devis. | Ajout |
| E7.5 | `E7.5-relances-texte-des-paliers.html` | Le texte de chaque palier se lit et se change, avec son aperçu (affichage seul, sans appel au serveur) ; un lien mène aux relances déjà parties, dans « Envois ». | Ajout |
| E7.5 | `E7.5-relances-apres-cheque-impaye.html` | Le texte d’une relance de facture dont un chèque a été contre-passé pour le motif « Chèque impayé » : il lit le restant dû et le motif de la contre-passation. | Ajout |
| E7.5 | `E7.5-relances-entite-publique.html` | La relance d’un client « Entité publique » ne parle ni de pénalités de retard ni de l’indemnité forfaitaire, ce que l’écran dit sous le texte. | Ajout |
| E7.6 | `E7.6-fiche-facture-devis-signe-hors-etablissement.html` | Une facture née d’un devis signé hors de l’établissement le 01/12 : l’encadré dit que rien ne s’encaisse avant le 09/12 ; la facture, elle, s’émet sans paiement. | Ajout |
| E7.6 | `E7.6-facture-encaisser-refuse-sept-jours.html` | Le refus d’encaisser, en alerte claire dans la fenêtre : la date de la signature et le premier jour permis (09/12, le septième jour qui suit la signature du 01/12 étant le 08/12) ; la même règle vaut à l’écran des paiements. | Ajout |
| E7.6 | `E7.6-facture-encaisser-intervention-urgente.html` | Quand le devis porte « Intervention urgente demandée par le client (pièces et travaux strictement nécessaires) », le paiement se reçoit : aucun refus, la fenêtre d’encaissement est celle de toute facture. | Ajout |
| E7.6 | `E7.6-fiche-facture-envois.html` | La section « Envois » de la facture : chaque e-mail parti (facture, reçu de paiement, relance) avec son état de remise, et le lien vers le message gardé. | Ajout |
| E7.6 | `E7.6-facture-envoyer-par-e-mail-premier-envoi.html` | La fenêtre d’envoi existante, complétée de l’objet, de l’aperçu, de « M’envoyer une copie » ; au premier envoi d’une facture à ce client, l’e-mail porte la phrase sur le papier, que la fenêtre annonce. | Ajout |
| E7.6 | `E7.6-facture-envoyer-prefere-le-papier.html` | Un client dont la fiche porte « Préfère recevoir ses factures sur papier » : l’e-mail d’une facture est refusé en alerte claire ; un devis et un reçu partent toujours. | Ajout |
| E7.7 | `E7.7-fiche-avoir-retractation.html` | L’avoir né d’une rétractation porte le motif « Rétractation » et crédite la facture née du devis, dont il solde le restant dû ; ce qui reste du crédit est le bon d’avoir du client. | Ajout |
| E7.7 | `E7.7-avoir-envoyer-par-e-mail.html` | Le bouton envoie l’avoir par e-mail, avec la même fenêtre que la facture (objet, aperçu, copie) ; il n’ouvre plus le PDF. | Ajout |
| E7.7 | `E7.7-fiche-avoir-envois.html` | La section « Envois » de l’avoir : l’e-mail parti, son état de remise et le lien vers le message gardé. | Ajout |
| E7.7 | `E7.7-avoir-prefere-le-papier.html` | L’e-mail d’un avoir est refusé comme celui d’une facture pour un client qui a demandé ses factures sur papier. | Ajout |
| E7.8 | `E7.8-creer-facture-livraison-enlevee-par-le-client.html` | Pour une livraison intracommunautaire « Enlevé par le client ou son transporteur », la section « Livraison » annonce la déclaration de l’acquéreur attendue au plus tard le 10 du mois qui suit la livraison (10/01/2028 pour une livraison du 10/12/2027). | Ajout |
| E7.9 | `E7.9-tableau-de-bord-a-faire.html` | Dans l’« À faire » de l’établissement : le groupe « Preuves et visas » (en rouge ce qui dépasse le délai, en orange ce qui attend) qui ouvre « Preuves et visas à suivre », et la rétractation à traiter : « Émettez l’avoir de la rétractation ». | Ajout |
| E7.9 | `E7.9-a-faire-rendre-ce-qui-a-ete-recu.html` | Après une rétractation, l’« À faire » dit la somme à rendre et la date limite, quatorze jours après la date où l’établissement a été informé (03/12/2027) : « Rendez au client les 50,00 € reçus, avant le 17/12/2027 ». Cette page va contre la règle « rien n’est jamais remboursé ». | Ajout |
| E7.9 | `E7.9-tableau-de-bord-de-la-societe-a-faire.html` | Dans l’« À faire » de la société : le médiateur à indiquer (au propriétaire), le compte des preuves et visas qui attendent, et le 1er du mois, « Ventes dans l’Union de novembre 2027 : déposez l’état récapitulatif sur le site des douanes. », sans montant. | Ajout |
| E7.9 | `E7.9-identite-de-la-societe-mediateur.html` | Une section « Médiateur de la consommation » (nom et adresse de son site) : elle s’imprime au pied de chaque devis à un particulier ; tant qu’elle est vide, l’« À faire » de la société la demande au propriétaire. | Ajout |
| E7.9 | `E7.9-tva-de-la-societe-ventes-dans-l-union.html` | La page TVA de la société mène aux deux pages de l’Union : « Ventes dans l’Union » (état récapitulatif mensuel) et « Ventes à distance dans l’Union » (seuil de 10 000 €) ; PILIQI ne dépose rien. | Ajout |
| E7.9 | `E7.9-fiche-client-prefere-le-papier.html` | Une case sur la fiche du client : cochée, les factures et les avoirs ne partent plus par e-mail (l’e-mail est refusé en alerte claire) ; un devis et un reçu partent toujours. | Ajout |
| E7.2 | `E7.2-devis-noter-le-refus.html` | Le refus noté par l’établissement demande la date et un motif facultatif ; il rend caduc le lien du devis. | Ajout |

### Corrections proposées

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| F7.1 | `F7.1-creer-devis-natures-et-mentions.html` | Les natures et leurs mentions suivent le code actuel : « Export vers un territoire tiers », « Livraison vers un autre territoire français », « Prestation à un professionnel établi dans un territoire tiers », et la nature manquante « Vente à distance dans l’Union » ; les mentions citent le CIBS. | Correction proposée |
| F7.1 | `F7.1-creer-facture-natures-et-mentions.html` | Pour un client professionnel de l’Union : la liste de six natures aux libellés du code actuel, et la mention de la livraison intracommunautaire qui cite le CIBS. | Correction proposée |
| F7.2 | `F7.2-creer-facture-pays-ou-territoire.html` | La section « Livraison » choisit le pays ou le territoire dans une liste : les territoires français par leur nom, Monaco, puis les autres pays avec leur code ISO. | Correction proposée |
| F7.3 | `F7.3-creer-devis-depannage-gratuit.html` | Quand l’établissement a coché « Dépannage, réparation ou entretien à domicile », le devis à un particulier porte le lieu de l’intervention, « Devis gratuit » et « Vous pouvez conserver les pièces remplacées. » ; la case « signé chez le client » est celle de « Signé hors de l’établissement ». | Correction proposée |
| F7.3 | `F7.3-creer-devis-depannage-payant.html` | Le prix du devis payant vient du réglage de l’établissement (29,00 € TTC ici) et s’annonce au client avant d’établir le devis ; les frais de déplacement vont sur une ligne à part. | Correction proposée |
| F7.4 | `F7.4-devis-noter-l-acceptation.html` | La fenêtre « Accepter » devient « Noter l’acceptation » : la forme (signé dans l’établissement, hors de l’établissement, reçu par courrier ou par e-mail, accord oral), la date, le nom du signataire (celui du client) et le document signé facultatif. | Correction proposée |
| F7.4 | `F7.4-devis-noter-l-acceptation-hors-etablissement.html` | Forme « Signé hors de l’établissement » : la date notée est celle de la signature (01/12/2027, un mercredi) et la fenêtre dit que rien ne s’encaisse jusqu’au 08/12 inclus ; la facture née du devis s’émet sans paiement. | Correction proposée |
| F7.4 | `F7.4-devis-noter-l-acceptation-validite-passee.html` | Un devis dont la validité a pris fin pendant que la fenêtre restait ouverte (valide jusqu’au 02/12/2027, acceptation notée le 03/12/2027) : le geste est refusé en alerte claire, l’offre est caduque. | Correction proposée |
| F7.4 | `F7.4-devis-noter-l-acceptation-plus-de-1500.html` | Pour un particulier, un accord oral ou sans document au-delà de 1 500,00 € TTC (ici 1 573,00 €) avertit, sans refuser ; en dessous, ou avec le document signé, aucun avertissement. | Correction proposée |
| F7.5 | `F7.5-fiche-devis-sans-autorisation.html` | Un observateur ouvre la fiche d’un devis envoyé : « Télécharger le PDF » seul reste ; « Renvoyer par e-mail », « Accepter » (noter l’acceptation), « Refuser » et « Retirer le lien de réponse » ne se montrent pas. | Correction proposée |
| F7.6 | `F7.6-fiche-avoir-envoyer-par-e-mail.html` | Le bouton « Envoyer par e-mail » d’un avoir ouvre la fenêtre d’envoi des factures (adresse, message, objet, aperçu, copie) ; l’e-mail part avec le PDF joint. | Correction proposée |
| F7.7 | `F7.7-fiche-facture-nature-de-l-operation.html` | La fiche d’une facture dit sa vraie nature : un export vers un territoire tiers (ici vers le Royaume-Uni) n’est plus « Vente en France » ; la mention d’exonération reste sous les lignes. | Correction proposée |
| F7.8 | `F7.8-devis-tuile-a-relancer.html` | La tuile garde son texte « 205,90 € à relancer » : le geste « Rappeler au client » existe sur la fiche du devis (choix a de Q7.2) ; elle ouvre la liste des devis qui expirent sous sept jours. | Correction proposée |
| F7.9 | `F7.9-factures-et-devis-delai-fin-de-mois.html` | La bulle du délai dit la limite entière de la loi, « 60 jours après la facture, ou 45 jours fin de mois », et la case « Fin de mois » s’ajoute au délai de l’établissement. | Correction proposée |
| F7.9 | `F7.9-factures-et-devis-delai-fin-de-mois-trop-long.html` | Un délai de 50 jours avec la case « Fin de mois » dépasse 45 jours : l’enregistrement est refusé avec la phrase de la loi. | Correction proposée |
| F7.10 | `F7.10-creer-devis-natures-par-territoire.html` | Dans un établissement de La Réunion (établissement imaginé pour cette image : aucun établissement de la démonstration n’est outre-mer), la livraison intracommunautaire, la vente à distance et l’autoliquidation de l’Union ne se proposent pas ; un bien expédié vers un autre pays de l’Union y est un export vers un territoire tiers. | Correction proposée |

## Choix par défaut pour les questions ouvertes

Chaque question est dessinée avec la réponse « a » de l’étude, sans que l’éditeur ait encore tranché. Si l’éditeur choisit une autre réponse, les écrans concernés sont à refaire. Chaque page concernée le dit dans sa bande (« Q7.n, recommandation appliquée (a) : … » ou « Cn · décision de l’éditeur du 10/12/2026 »).

| Question | Choix dessiné (a) | Où il se voit |
|---|---|---|
| Q7.1 | Une nouvelle version numérotée remplace l’ancienne, qui reste lisible et figée ; un devis émis ne se modifie plus. Décision de l’éditeur du 10/12/2026 (C1), dans `devis.md` : « Modifier » devient « Nouvelle version ». | E7.1 (état « Remplacé ») |
| Q7.2 | « Rappeler au client », à la main : même lien, une fois par jour au plus, dès le troisième jour qui suit l’envoi, jusqu’à la fin de la validité. | E7.2, E7.1, F7.8 |
| Q7.3 | « Dupliquer » un devis, aux prix d’aujourd’hui ; aucun modèle nommé : N7.10 n’est pas dessiné. | E7.2 (brouillon) |
| Q7.4 | L’état de remise seulement ; aucune mesure d’ouverture du lien. | N7.2, E7.1, E7.2, E7.6, E7.7 |
| Q7.5 | « M’envoyer une copie » : copie cachée à l’adresse de connexion du membre qui envoie, jamais au cabinet. | E7.2, E7.6, E7.7 |
| Q7.6 | Pas d’envoi groupé de factures : N7.11 n’est pas dessiné. | aucun écran |
| Q7.7 | L’euro seul : aucun choix de monnaie ; C5 n’est pas dessinée. | N7.3, E7.5 |
| Q7.8 | Le français seul, hors le modèle de déclaration de l’acquéreur, en français et en anglais. | N7.3, E7.5, N7.4 |
| Q7.9 | Une pièce facultative (PDF ou image) jointe à chaque preuve et à chaque bordereau, contrôlée comme tout fichier reçu et gardée dix ans. | N7.4, N7.6, E7.2 |

## Ce qui n’est pas dessiné, et pourquoi

- **N7.10** (modèles de devis nommés) et **N7.11** (envoi groupé de factures) : ils n’existent qu’avec le choix b de Q7.3 et de Q7.6.
- **C5** (monnaie autre que l’euro) : Q7.7, choix a, garde l’euro seul.
- **Les options b et c** de Q7.1 à Q7.9 : seule la réponse a est dessinée. Pour F7.8, le texte « X € expirent sous 7 jours » (choix c de Q7.2) n’est pas dessiné.
- **Téléchargements** (partie 11) : les preuves et les envois d’une période se téléchargent depuis 014, 053 et 108, écrans de la partie 11 ; E7.9 n’en dessine rien ici.
- **L’écran 069 (nouveau paiement) et N6.8 (acompte)** de la partie 6 : le refus de recevoir un paiement pendant sept jours y vaut aussi (D5) ; il est dessiné une fois, sur la fiche de la facture née du devis (E7.6), avec le même message. L’autre agent de la partie 6 dessine ces deux écrans.
- **Le délai de rétractation qui finit un samedi, un dimanche ou un jour férié** se prolonge au premier jour ouvrable suivant (code de la consommation, L. 221-19) : tous les jours dessinés tombent un jour ouvré (17/12/2027 est un vendredi) ; à régler au codage.
- **Le dépassement du seuil des ventes à distance** : une année N dépassée se refuse jusqu’au 31/12 de l’année N+1 ; le message « Toute vente à distance est refusée jusqu’au 31/12/AAAA. » est dessiné une fois (N7.8).
- **Texte d’une relance à une entité publique** : l’étude parle d’intérêts moratoires et d’indemnité forfaitaire propres au code de la commande publique, à relire au lot ; la règle installée dit seulement « Sa relance ne parle ni de pénalités ni de l’indemnité forfaitaire » : c’est ce que E7.5 dessine.

## Points à trancher par l’éditeur, vus en dessinant

- **« avant le JJ/MM »** : la règle écrit « avant le JJ/MM » pour trois messages, et le jour qu’elle désigne n’est pas le même. D5 (« interdit de recevoir un paiement avant le 09/12 ») : le premier jour où l’on peut encaisser, après le septième jour qui suit la signature du 01/12. D10 (« Le visa devait être obtenu avant le 01/10 ») : le lendemain du dernier jour permis (30/09), comme pour D5, car un visa daté du 30/09 est permis. D9 (« Déclaration de l’acquéreur attendue avant le 10/MM ») : dessinée « au plus tard le 10/12/2027 », car la règle dit « au plus tard le 10 du mois qui suit ». À confirmer.
- **L’avoir de la rétractation** : le client reçoit ce qu’il a payé dans les quatorze jours (L. 221-24) ; l’avoir se rembourse dans le mode choisi, PILIQI notant le remboursement sans opération de banque (décision de l’éditeur du 12/12/2026, `paiements-et-avoirs.md`) ; la ligne « À faire » dit « Remboursez … ».
- **Le compte des preuves de l’« À faire » de la société** (7 ventes exonérées ou bordereaux) est un exemple : la maquette actuelle le tire au hasard ; il doit lire les statuts gardés.

## Contrôles faits

- Chaque page, à 1 280 et à 390 px, clair et sombre : Inter chargée, aucun appel extérieur, aucune classe CSS sans règle, aucun défilement de côté, contraste du texte d’au moins 4,5 et des bordures d’au moins 3 dans les parties dessinées (par script, y compris avec `data-theme="dark"`), aucun « magasin » (`capturer4.js`). Aucune étiquette « Ajout » ni « Correction proposée » ne recouvre un texte (`chevauche.js`).
- Tous les SIREN et SIRET des pages passent la clé de Luhn (`luhn_scan.py`) ; il signale six suites de neuf ou quatorze chiffres qui ne la passent pas, toutes sans objet : quatre sont un montant collé à une année dans le tableau « Ventes dans l’Union » de E7.9, deux sont les chiffres des exemples de numéros de TVA XI et EL, qui n’ont pas de clé de Luhn. Aucune page ne contient de script ni d’adresse extérieure.
- `controle7.py` recalcule à part chaque date et chaque montant affiché et les cherche dans les pages : le 03/12/2027 est un vendredi, le 01/12/2027 un mercredi, sept jours qui suivent la signature (08/12 inclus), validité de trente jours (29/12/2027 et 02/01/2028), quatorze jours de rétractation (17/12/2027), visa de détaxe au plus tard le 29/02/2028 (2028 est bissextile) et le 30/09/2027, 31e et 150e jours des preuves (16/12/2027 et 13/04/2028 pour une facture du 15/11/2027 ; 29/11/2027 et 27/03/2028 pour une facture du 29/10/2027 ; 03/12/2027 pour une facture du 06/07/2027), TVA ligne par ligne de DEV-79 (110,75 + 22,15 = 132,90), de DEV-80 (1 310,83 + 262,17 = 1 573,00, au-delà de 1 500,00), de FAC-413 et FAC-415, bordereau de 447,90 € et TVA à rembourser de 74,65 €, avoir de 132,90 € avec 82,90 € soldés et 50,00 € de bon d’avoir, totaux de l’état récapitulatif (2 750,00 € de livraisons, 595,00 € de services).
- Les textes copiés d’une règle le sont mot pour mot (vérifiés par script contre `.claude/rules/`) ; les textes que j’ai écrits sont recensés plus bas.
- Les images de départ montrent la maquette actuelle sans la corriger : leurs défauts de contraste y sont donc laissés.

## Messages et « À faire » de l’étude, cochés

Chaque message du tableau « Messages et « À faire » du module » de l’étude se lit sur une page, ou sur une page de contradiction.

| Message (ou son début) | Première page | Pages |
|---|---|---|
| Brouillon, sans valeur d’offre | `E7.2-fiche-devis-brouillon` | 1 |
| Indiquez le médiateur de la consommation de la société dans son identité | `E7.3-devis-mediateur-manquant` | 2 |
| Accepter le devis avec obligation de paiement | `N7.1-lien-devis-recapitulatif` | 1 |
| Renoncer au contrat ici | `N7.1-retractation-en-ligne` | 2 |
| Confirmer la rétractation | `N7.1-retractation-adresse-invalide` | 2 |
| Rétractation reçue le | `E7.2-devis-retractation-en-ligne-recue` | 2 |
| Rendez au client les | `E7.9-a-faire-rendre-ce-qui-a-ete-recu` | 1 |
| Ce devis ne peut plus être accepté en ligne. Contactez l’établissement. | `N7.1-lien-devis-societe-suspendue` | 2 |
| la loi interdit de recevoir un paiement avant le | `E7.6-facture-encaisser-refuse-sept-jours` | 1 |
| La validité de ce devis est passée : l’offre est caduque. Émettez un nouveau devis. | `F7.4-devis-noter-l-acceptation-validite-passee` | 1 |
| Au-delà de 1 500 €, un accord avec un particulier se prouve par écrit | `F7.4-devis-noter-l-acceptation-plus-de-1500` | 1 |
| Le client avait jusqu’au | `E7.2-devis-modifier-confirmation` | 2 |
| Ce devis a été retiré par l’établissement le | `N7.1-lien-devis-retire` | 1 |
| Ce devis a été remplacé par un envoi plus récent. | `N7.1-lien-devis-remplace-par-un-envoi` | 1 |
| Vous recevez vos factures par e-mail. Si vous préférez les recevoir sur papier, dites-le à | `E7.6-facture-envoyer-par-e-mail-premier-envoi` | 3 |
| Ce client a demandé ses factures sur papier. Imprimez-la et remettez-la-lui. | `E7.6-facture-envoyer-prefere-le-papier` | 2 |
| Déclaration de l’acquéreur attendue | `E7.8-creer-facture-livraison-enlevee-par-le-client` | 12 |
| Le seuil de la détaxe est de plus de 100 € TTC. Vérifiez que le bordereau est accepté. | `N7.6-detaxe-bordereau-sous-le-seuil` | 1 |
| Le visa devait être obtenu avant le | `N7.6-detaxe-visa-hors-delai` | 1 |
| Ventes dans l’Union de novembre 2027 : déposez l’état récapitulatif sur le site des douanes. | `E7.9-tableau-de-bord-de-la-societe-a-faire` | 1 |
| Ce lien n’est pas valable. | `N7.1-lien-devis-inconnu` | 1 |
| Émettez l’avoir de la rétractation | `E7.9-tableau-de-bord-a-faire` | 1 |
| Toute vente à distance est refusée jusqu’au | `N7.8-ventes-a-distance-seuil-depasse` | 1 |

## Exemples et chiffres inventés pour les images (à vérifier)

- Les montants des e-mails, des devis, des factures, des avoirs et des preuves sont inventés mais cohérents ligne à ligne ; la liste des clients et des numéros inventés est plus haut. Le médiateur de la consommation (« Association de médiation du commerce », site `mediation-commerce.example`) et les adresses e-mail en `.example` sont fictifs.
- Le compte des e-mails du plafond (60 par heure et par membre, 200 par établissement) est le chiffre de la règle ; les lignes de la liste des envois sont des exemples.
- Le premier mois de l’état récapitulatif est novembre 2027, avec trois clients de l’Union en livraisons et deux en services : exemples de format, sans lien avec une vraie société.

## Textes proposés par Claude (nouveaux, à faire accepter)

Les textes ci-dessous ne sont pas écrits mot pour mot dans une règle ; ils sont de moi. Chacun est suivi de la première page où il figure.

Sont aussi de moi, sans figurer dans ce tableau : les phrases des bandes (résumé de chaque page, lignes R63 à R73, C1 à C7, « Q7.n, choix par défaut a » et « Aujourd’hui : … Proposé : … » des corrections), les titres de blocs et de colonnes ajoutés aux écrans existants (« Envois », « Texte de chaque relance », « Relances parties », « Médiateur de la consommation », « Ventes dans l’Union »), les libellés de boutons ajoutés (« Rappeler au client », « Aperçu », « Indiquer »).

| Texte | Pages |
|---|---|
| Vous pouvez renoncer à ce contrat dans les quatorze jours qui suivent le jour où vous l’acceptez, sans donner de motif (code de la consommation, L. 221-18). | N7.1-lien-devis-accepte et 4 autre(s) |
| Formulaire type de rétractation | N7.1-lien-devis-accepte et 4 autre(s) |
| À l’attention de SAS Mobile Express, 4 place de la Croix-de-Chavaux, 93100 Montreuil, montreuil@mobile-express.example : je vous notifie par la présente ma rétractation du contrat portant sur la prestation ci-dessous. | N7.1-lien-devis-accepte et 5 autre(s) |
| Commandé le … · Nom du consommateur : … · Adresse du consommateur : … · Date : … | N7.1-lien-devis-accepte et 5 autre(s) |
| Vous vérifiez votre réponse | N7.1-lien-devis-particulier et 3 autre(s) |
| Votre nom, « Bon pour accord » : rien n’est enregistré à cette étape. | N7.1-lien-devis-particulier et 3 autre(s) |
| Vous confirmez | N7.1-lien-devis-particulier et 3 autre(s) |
| Le récapitulatif, puis le bouton d’acceptation : votre réponse est alors enregistrée. | N7.1-lien-devis-particulier et 3 autre(s) |
| Cette page est en français. L’établissement garde le devis et votre réponse dix ans ; vous en recevez la copie par e-mail. | N7.1-lien-devis-particulier et 3 autre(s) |
| Je valide le devis ci-dessus aux conditions indiquées. | N7.1-lien-devis-particulier et 4 autre(s) |
| Je demande que la prestation commence avant la fin du délai de rétractation | N7.1-lien-devis-particulier et 2 autre(s) |
| Si je me rétracte après le début, je paie la part déjà exécutée (code de la consommation, L. 221-25). | N7.1-lien-devis-particulier et 2 autre(s) |
| Refuser le devis | N7.1-lien-devis-particulier et 4 autre(s) |
| Saisissez votre nom et votre prénom. | N7.1-lien-devis-reponse-incomplete |
| Cochez « Bon pour accord » pour continuer. | N7.1-lien-devis-reponse-incomplete |
| Vérifiez votre réponse | N7.1-lien-devis-recapitulatif |
| Avant la fin du délai de rétractation, à votre demande | N7.1-lien-devis-recapitulatif |
| Rien n’est enregistré tant que vous n’avez pas accepté. | N7.1-lien-devis-recapitulatif |
| Référence de l’acceptation : ACC-MTR-2027-0005. | N7.1-lien-devis-accepte et 4 autre(s) |
| Votre devis signé | N7.1-lien-devis-accepte et 3 autre(s) |
| PDF · 118 Ko · cachet « Accepté en ligne » le 03/12/2027 à 09:41, ACC-MTR-2027-0005. | N7.1-lien-devis-accepte et 3 autre(s) |
| Télécharger le devis signé (PDF) | N7.1-lien-devis-accepte et 3 autre(s) |
| Un e-mail de confirmation avec ce PDF et le formulaire type de rétractation est parti à camille.roux@courriel.example. | N7.1-lien-devis-accepte |
| L’e-mail de confirmation n’a pas pu partir : téléchargez votre devis signé ci-dessous. | N7.1-lien-devis-email-en-echec |
| Votre refus est enregistré. | N7.1-lien-devis-refuse |
| La validité de ce devis a pris fin le 29/12/2027 : contactez l’établissement. | N7.1-lien-devis-expire |
| Ouvrez le lien de l’e-mail le plus récent. | N7.1-lien-devis-remplace-par-un-envoi |
| Ce lien n’est pas valable. | N7.1-lien-devis-inconnu |
| Ce devis ne peut plus être accepté en ligne. Contactez l’établissement. | N7.1-lien-devis-societe-suspendue et 1 autre(s) |
| Conservez ce devis | N7.1-pdf-des-la-premiere-visite |
| PDF tel qu’il vous a été envoyé · 96 Ko | N7.1-pdf-des-la-premiere-visite |
| Télécharger le devis (PDF) | N7.1-pdf-des-la-premiere-visite |
| Renoncer au contrat | E7.1-devis-etat-retracte et 20 autre(s) |
| Vous pouvez renoncer à ce contrat jusqu’au 17/12/2027 inclus, sans donner de motif. | N7.1-retractation-en-ligne et 1 autre(s) |
| Renoncer au contrat ici | E7.1-devis-etat-retracte et 20 autre(s) |
| Devis concerné | N7.1-retractation-adresse-invalide et 1 autre(s) |
| Adresse e-mail où recevoir l’accusé de réception | N7.1-retractation-adresse-invalide et 1 autre(s) |
| Confirmer votre rétractation | N7.1-retractation-adresse-invalide et 1 autre(s) |
| Vous avez demandé que la prestation commence avant la fin du délai : si vous renoncez, vous paierez la part déjà exécutée (code de la consommation, L. 221-25). | N7.1-retractation-adresse-invalide et 1 autre(s) |
| Confirmer la rétractation | N7.1-retractation-adresse-invalide et 1 autre(s) |
| Revenir au devis | N7.1-retractation-adresse-invalide et 1 autre(s) |
| Saisissez une adresse e-mail valide. | N7.1-retractation-adresse-invalide |
| Rétractation reçue le 03/12/2027 à 16:20. | E7.2-devis-retractation-en-ligne-recue et 1 autre(s) |
| Un accusé de réception est parti à camille.roux@courriel.example. | N7.1-retractation-recue |
| Accusé de réception | E7.9-tva-de-la-societe-ventes-dans-l-union et 1 autre(s) |
| Je renonce au contrat du devis DEV-MTR-2027-000079. | N7.1-retractation-recue |
| Le délai de rétractation a pris fin le 17/12/2027. | N7.1-retractation-delai-passe |
| Vous n’avez pas de droit de rétractation pour ce devis (code de la consommation, L. 221-28, 8°). | N7.1-retractation-pas-de-droit |
| Réparation urgente demandée par le client : pas de droit de rétractation. | N7.1-retractation-pas-de-droit |
| L’accusé de réception de votre rétractation vous sera envoyé, comme la loi le veut. | N7.1-retractation-societe-suspendue |
| Aucun e-mail n’est encore parti de cet établissement. | N7.2-envois-vide |
| Plafond d’e-mails de l’heure atteint : l’envoi partira à 15:00. | N7.2-envois-plafond-atteint |
| La société est en lecture seule : les envois ne partent plus. Vous pouvez encore lire cette liste. | N7.2-envois-lecture-seule |
| Voici le devis pour le nettoyage des vitrines, comme convenu. | N7.3-modele-envoi-d-un-devis |
| Aperçu : le texte est celui du modèle, rien n’est envoyé. | N7.3-modele-envoi-d-un-avoir et 5 autre(s) |
| Message gardé avec l’envoi : copie du texte et du PDF joint. | N7.3-modele-confirmation-d-acceptation |
| Des pénalités de retard et l’indemnité forfaitaire de 40 € pour frais de recouvrement s’ajoutent à cette somme (code de commerce, L. 441-10 et D. 441-5). | N7.3-modele-relance-cheque-rejete |
| Merci de régler cette facture ; si c’est déjà fait, ne tenez pas compte de ce message. | N7.3-modele-relance-cheque-rejete et 1 autre(s) |
| Rappel : la preuve de sortie manque depuis plus de 30 jours. C’est un rappel interne, aucun délai légal ne l’impose. | N7.4-preuves-export-en-retard |
| 27FRXXXXXXXXXXXXX1 | N7.4-noter-une-preuve-export et 1 autre(s) |
| Il manque un élément d’une autre partie que le transporteur. | N7.4-annuler-la-preuve et 10 autre(s) |
| « Établie par » est le client : cet élément ne compte pas. | N7.4-preuves-etablie-par-le-client |
| Annulée :  | N7.4-preuves-preuve-annulee |
| Il manque le document de débarquement ou d’importation à destination. | N7.4-preuves-saint-martin |
| La société est en lecture seule : les ventes sont fermées, mais les preuves se notent encore. | N7.4-preuves-lecture-seule |
| La liste dépend de la nature de la facture. | N7.4-noter-une-preuve et 3 autre(s) |
| Au plus tard aujourd’hui. | N7.4-noter-une-preuve et 1 autre(s) |
| Qui a délivré le document : le transporteur, l’assureur, la douane… | N7.4-noter-une-preuve et 2 autre(s) |
| Facultative : un PDF ou une image, conservée dix ans comme la facture. | E7.2-devis-noter-une-retractation et 4 autre(s) |
| Facture FAC-MTR-2027-000398 · Handyteile Berlin GmbH | N7.4-noter-une-preuve et 2 autre(s) |
| Cette preuve est déjà notée. | N7.4-noter-une-preuve-deja-notee |
| La date du document ne peut pas être après aujourd’hui. | N7.4-noter-une-preuve-date-future |
| Facture FAC-MTR-2027-000385 · Sunrise Trading Ltd | N7.4-noter-une-preuve-export |
| Lettre de voiture CMR signée · CMR-2027-11-0472. La preuve n’est pas effacée : elle reste barrée, avec votre nom, l’instant et le motif. | N7.4-annuler-la-preuve et 1 autre(s) |
| Indiquez le motif de l’annulation. | N7.4-annuler-la-preuve-sans-motif |
| Je déclare que ces biens ont été transportés par moi-même ou pour mon compte à destination de l’État membre suivant : | N7.4-modele-de-declaration-de-l-acquereur |
| Toutes les ventes exonérées de l’établissement ont leurs preuves. | N7.5-preuves-et-visas-a-suivre-rien-a-suivre |
| La société est en lecture seule : les preuves et les visas se notent encore. | N7.5-preuves-et-visas-a-suivre-lecture-seule |
| Ce ticket n’a pas de bordereau de détaxe. Le ticket reste à la TVA française tant que le visa n’est pas noté. | N7.6-detaxe-aucun-bordereau |
| Ce ticket n’a pas de bordereau de détaxe. | N7.6-detaxe-aucun-bordereau et 3 autre(s) |
| Le numéro donné par PABLO, unique dans l’établissement. | N7.6-detaxe-bordereau-deja-note et 1 autre(s) |
| Tickets de l’établissement des trois derniers jours, payés, sans bordereau. | N7.6-detaxe-bordereau-deja-note et 1 autre(s) |
| Ticket TK-MTR-2027-008171 · 218,90 € | N7.6-detaxe-bordereau-deja-note et 1 autre(s) |
| Ce numéro de bordereau est déjà noté. | N7.6-detaxe-bordereau-deja-note |
| Ticket TK-MTR-2027-008169 · 49,90 € | N7.6-detaxe-bordereau-sous-le-seuil |
| Au plus tôt le jour du dernier ticket (30/11/2027), au plus tard aujourd’hui et le 29/02/2028. | N7.6-detaxe-noter-le-visa |
| Au visa noté, la vente devient une exportation exonérée : la TVA des tickets est retirée de la déclaration du mois où le visa est noté, qui est décembre 2027 ici. Exemple : un ticket de 1 200,00 € TTC à 20 % (TVA 200,00 €, HT 1 000,00 €) retire 1 000,00 € de base et 200,00 € de taxe de la ligne de 20 %. | N7.6-detaxe-noter-le-visa |
| Bordereau PABLO-2027-1182 · 447,90 € TTC | N7.6-detaxe-noter-l-annulation et 1 autre(s) |
| Bordereau PABLO-2027-0907 · 1 200,00 € TTC | N7.6-detaxe-visa-hors-delai |
| Sans visa dans le délai : la vente reste à la TVA française. | N7.6-detaxe-sans-visa-dans-le-delai |
| Annulez ce bordereau dans PABLO, puis notez l’annulation. | N7.6-detaxe-avoir-emis |
| Un avoir a été émis sur ce ticket. | N7.6-detaxe-avoir-emis |
| Si des articles restent à détaxer. | N7.6-detaxe-noter-l-annulation |
| La TVA des deux tickets : 36,48 € + 38,17 €. | N7.6-detaxe-rembourser-la-detaxe |
| Bordereau PABLO-2027-1182 | N7.6-detaxe-noter-l-annulation et 2 autre(s) |
| La société est suspendue : le visa se note encore. Reportez sa régularisation sur la déclaration que la société dépose hors de PILIQI. | N7.6-detaxe-societe-suspendue |
| Sans preuve de sortie 150 jours après la vente, PILIQI émet un avoir sans retour en stock, puis une facture à la TVA française. | N7.7-regulariser-la-vente et 2 autre(s) |
| Facture FAC-MTR-2027-000262 · Sunrise Trading Ltd · 06/07/2027 | N7.7-regulariser-la-vente et 2 autre(s) |
| Une preuve a été notée : vérifiez le statut avant de régulariser. | N7.7-regulariser-la-vente-preuve-notee |
| Cette vente est déjà régularisée par l’avoir n° AV-MTR-2027-000035 et la facture n° FAC-MTR-2027-000414. | N7.7-vente-deja-regularisee |
| Toute vente à distance est refusée jusqu’au 31/12/2027. | N7.8-ventes-a-distance-seuil-depasse |
| Seul le propriétaire coche la case. | N7.8-ventes-a-distance-lecture |
| Aucune vente dans l’Union ce mois-ci. | N7.9-ventes-dans-l-union-aucune-vente |
| Le client reçoit un rappel avec le même lien que l’envoi du 23/11/2027. Un rappel par jour au plus, à partir du 27/11/2027 et jusqu’au 23/12/2027. | E7.2-devis-rappeler-au-client |
| Vous allez modifier le devis DEV-MTR-2027-000074. Le lien envoyé le 23/11/2027 ne marchera plus quand vous aurez envoyé la nouvelle version. | E7.2-devis-modifier-confirmation |
| Le client a renoncé au contrat par courrier ou par e-mail : notez la date où l’établissement l’a reçue. Le devis devient « Rétracté » et ne se transforme plus en facture. | E7.2-devis-noter-une-retractation |
| Au plus tôt le jour de l’acceptation (03/12/2027), au plus tard aujourd’hui, et pendant le délai de rétractation. | E7.2-devis-noter-une-retractation |
| Devis DEV-MTR-2027-000079 · Camille Roux | E7.2-devis-noter-une-retractation |
| Reçue par e-mail le 03/12/2027. Le contrat est résilié. | E7.2-fiche-devis-retracte |
| Faite par le client sur le lien du devis : un accusé de réception lui est parti à camille.roux@courriel.example. | E7.2-devis-retractation-en-ligne-recue |
| Proposée d’après « Validité par défaut des devis » des réglages (30 jours) ; changez-la pour ce devis. | E7.3-creer-devis-particulier-execution-et-validite et 1 autre(s) |
| Un particulier exige l’un des deux : la date prévue ou ce délai. Imprimé : « Exécution dans les  | E7.3-creer-devis-particulier-execution-et-validite |
| Indiquez une date prévue ou un délai après l’acceptation. | E7.3-creer-devis-particulier-execution-manquante |
| Un particulier exige l’un des deux : la date prévue ou ce délai. | E7.3-creer-devis-particulier-execution-et-validite et 1 autre(s) |
| Contrat signé, les deux parties présentes, ailleurs que là où l’établissement exerce. La date de la signature se note avec l’acceptation. Le PDF imprime alors, sur une page à part, le droit de rétractation de quatorze jours, son formulaire type et la demande de commencer avant la fin du délai. | E7.3-creer-devis-intervention-urgente et 2 autre(s) |
| Lève l’interdiction de recevoir un paiement pendant les sept jours qui suivent la signature (code de la consommation, L. 221-10, 4°). | E7.3-creer-devis-intervention-urgente et 2 autre(s) |
| Le numéro DEV et la date d’émission se prennent maintenant ; le devis ne se modifie plus sans confirmation. | E7.3-devis-mediateur-manquant |
| Devis à Camille Roux · 132,90 € TTC | E7.3-devis-mediateur-manquant |
| Biens faits selon vos spécifications ou personnalisés | E7.3-creer-devis-pas-de-droit-de-retractation |
| Réparation urgente à votre domicile, demandée par vous | E7.3-creer-devis-pas-de-droit-de-retractation |
| Prestation à une date fixée : hébergement, restauration ou loisirs | E7.3-creer-devis-pas-de-droit-de-retractation |
| Le devis imprime « Vous n’avez pas de droit de rétractation pour ce devis (code de la consommation, L. 221-28, 8°) » et n’offre ni formulaire ni bouton de rétractation. | E7.3-creer-devis-pas-de-droit-de-retractation |
| Le motif se choisit dans la liste ; il s’imprime avec la phrase. | E7.3-creer-devis-pas-de-droit-de-retractation |
| Cinq salariés au plus, achat hors de son activité principale | E7.3-fiche-client-cinq-salaries |
| Cochée, les devis signés hors de l’établissement à ce client portent le droit de rétractation de quatorze jours et le refus de tout paiement pendant sept jours, comme pour un particulier (code de la consommation, L. 221-3). | E7.3-fiche-client-cinq-salaries |
| Proposée sur chaque nouveau devis : la date « Valide jusqu’au » est celle du jour plus ce nombre de jours, et chaque devis la change. | E7.4-factures-et-devis-validite-et-conditions |
| Paiement par carte, virement ou chèque, à la livraison ou à la fin de la prestation. | E7.4-factures-et-devis-validite-et-conditions |
| Préremplies sur chaque nouveau devis, que le devis change. | E7.4-factures-et-devis-validite-et-conditions |
| Les crochets se remplacent à l’envoi par les chiffres de la facture. | E7.5-relances-texte-des-paliers |
| Les e-mails de relance déjà envoyés se lisent, avec leur état de remise, dans la liste des envois. | E7.5-relances-texte-des-paliers |
| Les relances 2 et 3 se règlent de la même façon. | E7.5-relances-apres-cheque-impaye et 1 autre(s) |
| Bonjour, votre chèque n° [numéro] a été rejeté le [date] : le montant reste dû. Restant dû : [restant]. Merci de régler par un autre moyen. | E7.5-relances-apres-cheque-impaye |
| Ce texte remplace celui du palier tant que le motif « Chèque impayé » est le dernier événement de la facture. | E7.5-relances-apres-cheque-impaye |
| Bonjour, la facture n° [numéro] reste à régler : restant dû [restant]. Merci de transmettre cette relance au service chargé du paiement. | E7.5-relances-entite-publique |
|  : le texte ci-dessus n’en contient aucune. | E7.5-relances-entite-publique |
| Aucun paiement ne se reçoit jusqu’au 08/12 inclus ; le premier jour où l’on peut encaisser est le 09/12. | E7.6-facture-encaisser-refuse-sept-jours et 2 autre(s) |
| Le paiement se reçoit tout de suite : l’interdiction des sept jours est levée (code de la consommation, L. 221-10, 4°). | E7.6-facture-encaisser-intervention-urgente |
| Premier e-mail de facture à ce client : il lira | E7.6-facture-envoyer-par-e-mail-premier-envoi |
| Aucun envoi : ce client reçoit ses factures sur papier. | E7.6-facture-envoyer-prefere-le-papier |
| Appliqué à la facture FAC-MTR-2027-000414 : 82,90 €, son restant dû, est soldé. Le reste du crédit, 50,00 €, est le bon d’avoir de ce client. | E7.7-avoir-envoyer-par-e-mail et 4 autre(s) |
| Le document part par e-mail, PDF en pièce jointe ; s’il ne part pas, vous en serez prévenu. | E7.6-facture-envoyer-par-e-mail-premier-envoi et 3 autre(s) |
| Elle se note sur la facture, avec « Noter une preuve ». | E7.8-creer-facture-livraison-enlevee-par-le-client |
| Rendez au client les 50,00 € reçus, avant le 17/12/2027 (code de la consommation, L. 221-24). | E7.9-a-faire-rendre-ce-qui-a-ete-recu |
| 7 ventes exonérées ou bordereaux de détaxe attendent une preuve ou un visa. | E7.9-tableau-de-bord-de-la-societe-a-faire |
| Imprimée au pied de chaque devis à un particulier (code de la consommation, L. 616-1 et R. 616-1). | E7.9-identite-de-la-societe-mediateur |
| Les livraisons intracommunautaires et les services autoliquidés de chaque mois, par client et par numéro de TVA, pour votre état récapitulatif. PILIQI ne dépose rien : vous le déposez sur le site des douanes. | E7.9-tva-de-la-societe-ventes-dans-l-union |
| Cochée, une facture ou un avoir ne part plus par e-mail à ce client : imprimez-la et remettez-la-lui. Un devis et un reçu de paiement partent toujours. | E7.9-fiche-client-prefere-le-papier |
| Sur un devis de dépannage, cette case est celle de « signé chez le client » : le droit de rétractation de quatorze jours s’imprime sur une page à part. | F7.3-creer-devis-depannage-gratuit et 1 autre(s) |
| Prérempli avec l’adresse du client ; que celle d’un autre client choisi remplace tant que vous ne l’avez pas retapé. | F7.3-creer-devis-depannage-gratuit et 1 autre(s) |
| Le réglage « Dépannage, réparation ou entretien à domicile » des paramètres « Factures et devis » décide du prix : vide, le devis est gratuit. | F7.3-creer-devis-depannage-gratuit et 1 autre(s) |
| Celui du client, jamais celui du membre qui note. | F7.4-devis-noter-l-acceptation et 3 autre(s) |
| Facultatif : un PDF ou une image, conservé dix ans comme le devis. | F7.4-devis-noter-l-acceptation et 3 autre(s) |
| Devis DEV-MTR-2027-000074 · SAS Nettoyage Pro Est | E7.2-devis-noter-le-refus et 1 autre(s) |
| Pour un devis signé hors de l’établissement, c’est la date de la signature : aucun paiement ne se reçoit jusqu’au 08/12 inclus. | F7.4-devis-noter-l-acceptation-hors-etablissement |
| Devis DEV-MTR-2027-000072 · Julien Leroy | F7.4-devis-noter-l-acceptation-hors-etablissement |
| Devis DEV-MTR-2027-000071 · Alex Martin | F7.4-devis-noter-l-acceptation-validite-passee |
| Devis DEV-MTR-2027-000080 · Eden Faure | F7.4-devis-noter-l-acceptation-plus-de-1500 |
| Au plus tôt la date d’émission du devis, au plus tard aujourd’hui. | E7.2-devis-noter-le-refus |
| Entre professionnels, la loi limite le délai à 60 jours après la date de la facture, ou 45 jours fin de mois. | F7.9-factures-et-devis-delai-fin-de-mois et 1 autre(s) |
| Cochée, l’échéance est le dernier jour du mois où tombe la date d’émission plus le délai, et le délai ne dépasse pas 45 jours. | F7.9-factures-et-devis-delai-fin-de-mois et 1 autre(s) |

## Remise et redessins du 13/12/2026

Décisions de l’éditeur du 13/12/2026 appliquées à ce dossier.

- **C1 à C7** : ce ne sont plus des contradictions en attente ; leurs bandes disent « Cn · décision de l’éditeur du 10/12/2026 » et citent leur règle (`devis.md`, `documents-de-vente.md`). Les questions Q7.n portent « recommandation appliquée (a) ».
- **E7.2 « Nouvelle version »** : la fenêtre de confirmation, la fiche d’un devis envoyé (envois) et la liste des devis disent « Nouvelle version » au lieu de « Modifier » : la nouvelle version remplace l’ancienne (`devis.md`).
- **N7.1 société suspendue** : la page du lien ne dessine plus de rétractation ; elle renvoie le client à l’établissement (C6, décision du 10/12/2026).
- **C4 et C7** : la fiche d’un client professionnel porte « Cinq salariés au plus » ; le devis d’un client professionnel protégé dit « Pas de droit de rétractation » avec son motif.
- **E7.9 « À faire »** : « Remboursez … (L. 221-24) » quand un devis rétracté a reçu un acompte.
- **Écrans « Correction proposée » triés** : F7.1, F7.2, F7.3, F7.4, F7.5, F7.7 et F7.10 gardés avec leur règle (`documents-de-vente.md`, `territoires-et-ventes-hors-de-france.md`, `catalogue.md`, `devis.md`, `ecrans.md`) ; les écarts « Sélectionnez une option » viennent de l’état de la liste et sont dits « pas le même état ».
- **Avant et après** : chaque écran de la page de revue qui touche un écran existant montre « Tel qu’il est » à côté de « Ce que je vais faire » ; chaque ligne « Changé » ou « Refait » cite sa règle, et une différence sans règle est remise comme dans la maquette (« Remis comme dans la maquette »).

## Reprise des règles

Les textes écrits mot pour mot dans les règles :

| Règle | Texte | Page |
|---|---|---|
| documents-de-vente.md | Nom et prénom | N7.1-lien-devis-particulier et 6 autre(s) |
| documents-de-vente.md | Bon pour accord | E7.2-devis-modifier-confirmation et 13 autre(s) |
| documents-de-vente.md | Vérifier ma réponse | N7.1-lien-devis-particulier et 4 autre(s) |
| documents-de-vente.md | Modifier ma réponse | N7.1-lien-devis-recapitulatif |
| documents-de-vente.md | Accepter le devis avec obligation de paiement | N7.1-lien-devis-accepte et 12 autre(s) |
| documents-de-vente.md | Devis accepté le 03/12/2027 à 09:41 par Camille Roux. | N7.1-lien-devis-accepte et 4 autre(s) |
| documents-de-vente.md | Ce devis a été retiré par l’établissement le 02/12. | N7.1-lien-devis-retire |
| documents-de-vente.md | Ce devis a été remplacé par un envoi plus récent. | E7.2-devis-modifier-confirmation et 1 autre(s) |
| territoires-et-ventes-hors-de-france.md | Le seuil de la détaxe est de plus de 100 € TTC. Vérifiez que le bordereau est accepté. | N7.6-detaxe-bordereau-sous-le-seuil |
| territoires-et-ventes-hors-de-france.md | Le visa devait être obtenu avant le 01/10 : la vente reste à la TVA française. | N7.6-detaxe-visa-hors-delai |
| territoires-et-ventes-hors-de-france.md | Les ventes à distance de la société approchent du seuil de 10 000 € HT de l’année. | N7.8-ventes-a-distance-approche-du-seuil |
| documents-de-vente.md | Le client avait jusqu’au 23/12 pour accepter ce devis. Le retirer avant engage la responsabilité de l’établissement (code civil, art. 1116). | E7.2-devis-modifier-confirmation et 1 autre(s) |
| documents-de-vente.md | Sa relance ne parle ni de pénalités ni de l’indemnité forfaitaire | E7.5-relances-entite-publique |


- Complément du 14/12/2026 : le numéro de TVA grec d’Aegean Repairs AE, attribué à une vraie entreprise selon VIES, devient EL001234569 (clé juste, absent de VIES le 14/12/2026) ; page N7.9-ventes-dans-l-union recapturée. Les autres numéros de TVA étrangers des exemples (DE812345676, DE812345674, NL123456782B01, XI123456789, ESB12345674) sont absents de VIES le 14/12/2026.
