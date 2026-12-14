# Partie 9 : images des écrans, à faire accepter par l’éditeur

93 pages dessinées pour la partie 9 (facture électronique et e-reporting, plateforme agréée SUPER PDP) : 48 pages d’écrans nouveaux, 35 pages d’ajouts à des écrans existants, 4 pages de corrections proposées et 6 pages de contradiction, soit 372 images, plus 22 écrans de départ en deux tailles (44 images). Ce sont des images : aucun code n’est écrit. Rien ne remplace les règles de `.claude/rules/` ni l’étude de la partie 9 ; en cas d’écart, elles priment.

## Remise et redessins du 13/12/2026

Décisions appliquées : l'écran de la maquette n'est pas touché, seule la règle installée s'y ajoute, dans un liseré « Ajout » ; une partie n'est retirée ou changée que si une règle le dit, sinon elle revient comme dans la maquette ; chaque question dessinée avec la recommandation (a) est marquée « recommandation appliquée (a) » dans la bande de l'image, avec le fichier de règles qui la porte.

- **Remis comme dans la maquette.** E9.7 (« Achats et dépenses ») : les lignes d'origine gardent leur texte « Facture électronique » ; seules les deux lignes ajoutées portent « reçue par la plateforme agréée · Voir ». E9.1 (Montreuil, Lyon), E9.2 : rien à remettre, les changements gardés sont ceux de la règle.
- **Refait.** N9.3 (4 pages) et N9.4 (10 pages) : les factures reçues sont l'onglet « Reçues » de la page « Factures d'achat » (écran 018), à l'aspect de la liste d'achats, comme l'essai `essai-factures-recues/`, sans page ni entrée de menu « Factures reçues » (`facture-electronique.md`, décision du 12/12/2026) ; leurs états (à traiter, vide, société non connectée, importée, achat validé, refusée, en litige, fenêtres « Refuser » et « Contester ») sont gardés. Q9.1 (E9.5 société non connectée, N9.8), Q9.2 (E9.5 entité publique, F9.1), Q9.5 (N9.1, N9.2, N9.5, N9.6, N9.8), Q9.6 (N9.1 déclarer la taille), C9.1 (4 pages) et C9.3 (2 pages) : bande « recommandation appliquée (a) » avec la règle ; D2 (rattrapage des périodes dues depuis la date de l'obligation) et D4 (« Annuler et refaire » ; même numéro seulement après une erreur de conversion ou un refus pour erreur de routage) mis au texte installé ; C9.3 : le bouton et la fenêtre s'appellent « Tout rattraper ». Le menu de l'espace de la société garde le groupe « Avec votre cabinet » (cabinet lié, `cabinets.md`) sur toutes les pages de l'onglet « Facture électronique ».
- **Pages d'avant mal appariées.** F9.1 et C9.1 sont comparés à la fiche d'une facture émise (E9.3), non plus à « Créer une facture ».
- **Refait ensuite (suite de la remise).** N9.7 : « Redéposer » n'est plus offert qu'à une facture « Refusée par la conversion » (avant tout dépôt), avec « Retransmettre » pour l'erreur de routage ; E9.3, la fiche d'une facture rejetée (213) ou refusée par le client (210), offre « Annuler et refaire » (`facture-electronique.md`) ; nouvelle page E9.3 « refusée par la conversion ». N9.8 montre aussi les périodes d'e-reporting dues depuis la date de l'obligation (C9.3). Les bandes qui citaient l'ancien texte (« même numéro », « sans rattrapage ») sont toutes mises à jour (D2, D4) ; C9.1 et C9.3 reprennent la recommandation (a) appliquée. Les pages E9.3 « rejetée » et C9.1 « rejetée » se ressemblent donc.
- **Texte à relire.** Les lignes « Changé · », « Ajouté · », « Refait : » et « Remis comme dans la maquette : » des cartes « Tel qu'il est / Ce que je vais faire » et les constantes `Q9.1`, `Q9.2`, `Q9.4`, `Q9.5`, `Q9.6`, `D2`, `D4` des bandes ont été écrites par Claude d'après les règles installées.
- **À publier.** `page9/pub/a-publier.json` : 159 fichiers (158 images et la page de revue).

## Comment lire ce dossier

- `index.html` montre les images, en quatre groupes : « Écrans nouveaux », « Ajouts aux écrans existants », « Corrections proposées » et « Contradictions » ; les images de départ viennent après, dans leur propre section. Chaque image est dans un simple `<div class="cadre">`, sans chargement différé et sans défilement de côté.
- Chaque page HTML est autonome, du même nom que ses images, sans script ni appel extérieur ; la police Inter est intégrée et les icônes sont en SVG dans la page. Les fenêtres sont dessinées ouvertes, la page derrière elles est `inert`.
- Chaque page existe en mode clair et sombre, à 1 280 et à 390 px, en WebP sans perte au facteur 2 : `<page>-<clair|sombre>-<1280|390>.webp`. Noms des pages : `N9.n-…` (nouveau), `E9.n-…` (ajout), `F9.n-…` (correction), `C9.n-…` (contradiction).
- Chaque page porte en tête une bande « Annotation de maquette · ne se code pas » : une ligne par point, qui commence par « Nouveau · », « Ajout · » ou « Correction proposée · » puis le repère, par la décision de l’étude qui s’y applique (« D1 · » à « D7 · »), par la règle du cahier 4 (« R82 · » à « R88 · »), par « F9.n · », par « C9.n, proposition a : … » (contradiction) ou par « Q9.n, choix par défaut a : … » quand la page dépend d’une question ouverte. **D1 à D7 de l’étude sont les entrées R82 à R88 du cahier 4** (D1 = R82, D2 = R83, …, D7 = R88). Cette bande n’est pas un écran.
- **Dit une fois ici, pas sur chaque page** : les écrans nouveaux sont dessinés dans le style des modules 1 à 3 (`module-9.css` n’ajoute que ce qui manquait) ; les ajouts et les corrections gardent l’écran existant tel que la maquette le rend, avec son aspect, et seule la partie encadrée est nouvelle : l’ajout est entouré d’un liseré en tirets avec l’étiquette « Ajout », la correction est encadrée avec l’étiquette « Correction proposée » et la bande dit ce qui change. Aucun écran existant n’est redessiné.
- Aucun écran n’appelle le serveur pour un geste qui ne change que l’affichage ; le mot « magasin » n’apparaît nulle part : PILIQI parle d’établissements. Rien dans le panneau d’un établissement ne laisse deviner un autre établissement ni une autre société (l’e-reporting d’un établissement ne montre que ses propres jours, « Déposée » ou « Transmise », sans période, total, rejet ni motif).
- **La règle installée d’abord.** Les écrans nouveaux, les ajouts et les corrections suivent les règles de `.claude/rules/` telles qu’elles sont aujourd’hui (par exemple : un rejet de routage se redépose sous le même numéro par « Retransmettre » ; les factures émises avant la connexion se transmettent facture par facture, sans rattrapage en bloc). Ce que l’étude propose contre une règle n’est dessiné que sur les pages `C9.n`, qui le disent en première ligne de leur bande (« C9.n, proposition a : … », la page va contre une règle de l’éditeur et n’existe que si elle est acceptée).
- **Onglets de la page « Facture électronique » (Q9.5, choix par défaut a).** N9.1, N9.5, N9.6 et N9.8 sont des onglets d’une même page « Facture électronique » de l’espace de la société ; leur bande dit en première ligne « Q9.5, choix par défaut a : … » et que la page n’existe que si l’éditeur répond a. Même mécanique pour les écrans qui dépendent de Q9.1, Q9.2, Q9.4 et Q9.6.

## Images de départ

Pour chaque écran existant touché par un ajout, `depart-<repère>-<écran>-clair-<1280|390>.webp` montre l’écran tel que la maquette actuelle le rend, sans bande, sans ajout et sans correction, en mode clair seulement. Chacun a sa page HTML du même nom. Les listes longues sont coupées à huit lignes (comme dans les pages d’ajout) pour que l’image à 390 px reste sous la limite du WebP ; la maquette en montre davantage (C012 et C051 sont coupés à huit lignes, avec leur pied « sur 51 » et « sur 54 »). La page des charges à valider (S080) est coupée à ses quatre lignes validées.

| Image de départ | Écran existant |
|---|---|
| `depart-E9.1-e-reporting-montreuil-clair-<1280|390>.webp` | E-reporting de Montreuil |
| `depart-E9.1-e-reporting-lyon-clair-<1280|390>.webp` | E-reporting de Lyon |
| `depart-E9.2-fiche-d-une-journee-clair-<1280|390>.webp` | Fiche d’une journée d’e-reporting |
| `depart-E9.3-fiche-d-une-facture-clair-<1280|390>.webp` | Fiche d’une facture émise |
| `depart-E9.3-liste-des-factures-clair-<1280|390>.webp` | Factures de Montreuil |
| `depart-E9.3-ventes-de-la-societe-clair-<1280|390>.webp` | Ventes et caisses de la société |
| `depart-E9.4-fiche-d-une-cloture-clair-<1280|390>.webp` | Fiche d’une clôture |
| `depart-E9.5-creer-une-facture-clair-<1280|390>.webp` | Créer une facture |
| `depart-E9.6-factures-d-achat-clair-<1280|390>.webp` | Factures d’achat |
| `depart-E9.7-charges-clair-<1280|390>.webp` | Charges |
| `depart-E9.7-achats-et-depenses-clair-<1280|390>.webp` | Achats et dépenses |
| `depart-E9.8-accueil-de-la-societe-clair-<1280|390>.webp` | Accueil de la société |
| `depart-E9.8-tableau-de-bord-de-l-etablissement-clair-<1280|390>.webp` | Tableau de bord de l’établissement |
| `depart-E9.9-identite-de-la-societe-clair-<1280|390>.webp` | Identité de la société |
| `depart-E9.9-parametres-fiscaux-clair-<1280|390>.webp` | Paramètres fiscaux de la société |
| `depart-E9.10-comptes-et-roles-clair-<1280|390>.webp` | Comptes et rôles |
| `depart-E9.11-journal-d-audit-clair-<1280|390>.webp` | Journal d’audit |
| `depart-E9.12-etablissements-clair-<1280|390>.webp` | Établissements |
| `depart-E9.13-telecharger-les-documents-etablissement-clair-<1280|390>.webp` | Télécharger les documents (établissement) |
| `depart-E9.13-telecharger-les-documents-societe-clair-<1280|390>.webp` | Télécharger les documents (société) |
| `depart-E9.14-liaison-et-partage-clair-<1280|390>.webp` | Liaison et partage |
| `depart-E9.15-verification-de-la-societe-clair-<1280|390>.webp` | Vérification de la société |

## Données fictives

Dates ancrées au vendredi 03/12/2027 ; la société est « SAS Mobile Express » (SIREN 005 569 900, régime réel normal, TVA mensuelle : transactions déclarées par décade, paiements par mois), PME ; obligation de facture électronique depuis le 01/09/2027 ; taille déclarée le 14/06/2027 ; accord formel signé le 29/09/2027, connexion à SUPER PDP le 30/09/2027. Chaque SIREN et chaque SIRET dessiné passe la clé de Luhn (vérifié par script sur toutes les pages). Les montants sont exacts au centime, ligne par ligne (TTC = HT + TVA). Les écrans existants figés gardent les établissements propres à la maquette (Paris 11e, Montreuil, Vincennes), et non ceux d’une autre fiction. Les montants de septembre de C9.3 (périodes « En retard ») sont fictifs, calculés à 20 % de TVA. Adresses e-mail en `@exemple.fr`. Aucune vraie entreprise ni vraie personne.

## Les pages

### Écrans nouveaux

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| N9.1 | `N9.1-plateforme-connectee.html` | La page « Facture électronique » de l’espace de la société, onglet « Plateforme » : la carte « Connexion » (SUPER PDP, « Connectée depuis le 30/09/2027 », accord formel signé le 29/09/2027 avec son numéro, le signataire et sa qualité, l’adresse SIREN), la carte « Obligation » (taille PME déclarée le 14/06/2027, obligation depuis le 01/09/2027, rythme de l’e-reporting daté du régime) et une ligne d’adresse par établissement. Taille montrée : PME ; date de l’obligation : 01/09/2027. | Nouveau |
| N9.1 | `N9.1-plateforme-adresse-retiree.html` | Un établissement cédé le 15/11/2027 : son adresse SIREN_SIRET est retirée de l’annuaire le jour de la cession, sa puce « Retirée » dit pourquoi ; les autres adresses restent « Inscrite ». Un établissement fermé temporairement garderait son adresse. | Nouveau |
| N9.1 | `N9.1-plateforme-non-connectee.html` | Une société validée, obligée d’émettre depuis le 01/09/2027 et pas encore connectée : le bandeau commun « La société n’est pas connectée à sa plateforme agréée. », la carte « Connexion » avec « Connecter », et le rappel de l’« À faire » en rouge ; la bulle « i » dit les sanctions sans en calculer aucune. | Nouveau |
| N9.1 | `N9.1-connecter.html` | La fenêtre « Connecter » : avant de partir chez SUPER PDP, PILIQI dit que l’accord formel s’y signe par le représentant légal ou par une personne qui a son mandat, nomme le représentant légal lu au registre national des entreprises, et redemande le mot de passe du propriétaire. | Nouveau |
| N9.1 | `N9.1-connecter-mot-de-passe-incorrect.html` | Le mot de passe est refusé : le message du catalogue, rien n’est modifié, la société n’est pas partie chez SUPER PDP. | Nouveau |
| N9.1 | `N9.1-plateforme-en-attente-de-l-accord.html` | La connexion commencée, l’accord formel pas encore signé chez SUPER PDP : la puce « En attente de l’accord formel » et le message de la règle (rien ne se reçoit ni ne s’émet encore par la plateforme) ; les adresses sont « En cours » ; « Reprendre l’accord formel » est réservé au propriétaire. | Nouveau |
| N9.1 | `N9.1-plateforme-societe-non-validee.html` | Avant la validation de la société, la connexion se prépare sans que rien ne se transmette : le message le dit, « Connecter » est possible, aucune facture ne part. | Nouveau |
| N9.1 | `N9.1-plateforme-hors-territoires-de-la-tva.html` | Une société dont tous les établissements sont en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy ou à Saint-Pierre-et-Miquelon : la carte « Obligation » est remplacée par le message de la règle ; elle reçoit, comme toute société, les factures qui lui sont adressées. | Nouveau |
| N9.1 | `N9.1-plateforme-ne-repond-pas.html` | La plateforme ne répond pas : le message de la règle, en alerte claire ; rien n’a été modifié, l’état de la connexion affiché est celui d’avant. | Nouveau |
| N9.1 | `N9.1-plateforme-deconnectee.html` | Après la déconnexion : « Déconnectée le 02/12/2027 », PILIQI n’envoie plus rien et le dit avec le message de la règle ; les fichiers, rapports, statuts et accusés déjà reçus se gardent dix ans ; « Connecter » reste possible pour le propriétaire. | Nouveau |
| N9.1 | `N9.1-plateforme-lecture-seule.html` | Un administrateur qui suit la plateforme lit la connexion, l’accord formel et les adresses ; aucun geste de connexion ne lui est offert, un bandeau le dit. | Nouveau |
| N9.1 | `N9.1-declarer-la-taille.html` | La fenêtre « Déclarer la taille » (page dessinée à la date du 07/06/2027, avant le 01/09/2027, seule période où le menu existe) : un menu sans valeur par défaut, la catégorie lue au répertoire Sirene proposée avec son année sans être prise d’office (Q9.6), la date de l’obligation qui en découle, la confirmation du mot de passe ou du code ; la déclaration s’ajoute à un historique daté. | Nouveau |
| N9.1 | `N9.1-ajouter-un-code-de-routage.html` | La fenêtre « Ajouter un code de routage » d’un établissement : le code, l’adresse qui sera inscrite à l’annuaire, la confirmation ; l’inscription s’ajoute au journal des événements de l’établissement. | Nouveau |
| N9.2 | `N9.2-deconnecter-la-plateforme.html` | La fenêtre « Déconnecter la plateforme » : le message de la règle (l’émission et la réception restent obligatoires ; PILIQI n’envoie plus rien), le nom de la société à retaper, le mot de passe ; geste du propriétaire seul. | Nouveau |
| N9.2 | `N9.2-deconnecter-nom-incorrect.html` | Le nom retapé n’est pas celui de la société : refus en alerte claire, rien n’est modifié, la connexion reste active. | Nouveau |
| N9.2 | `N9.2-deconnecter-mot-de-passe-incorrect.html` | Le mot de passe est refusé : le message du catalogue, rien n’est modifié, la connexion reste active. | Nouveau |
| N9.3 | `N9.3-factures-recues.html` | La liste des factures que les fournisseurs adressent à l’établissement par leur plateforme agréée : trois chiffres (à traiter, importées, refusées ou en litige), une ligne par facture (fournisseur et numéro, date, TTC, ce qui en est né, puce d’état) et des filtres en pastilles. L’établissement ne voit que les factures qui lui sont attribuées. | Nouveau |
| N9.3 | `N9.3-factures-recues-a-traiter.html` | Le filtre « À traiter » : les trois factures qui attendent un geste (importer, refuser ou contester) ; le filtre ne change que l’affichage, il n’appelle pas le serveur. | Nouveau |
| N9.3 | `N9.3-factures-recues-vide.html` | Aucune facture reçue : le message d’attente explique d’où elles viennent, les chiffres sont à zéro. | Nouveau |
| N9.3 | `N9.3-factures-recues-non-connectee.html` | La société n’est pas connectée à sa plateforme agréée : le bandeau commun le dit, rien n’arrive ; seul le propriétaire peut connecter, l’établissement n’a pas ce geste. | Nouveau |
| N9.4 | `N9.4-facture-recue-a-traiter.html` | Une facture de marchandises attribuée à l’établissement : le document, ses données (fournisseur et son SIREN, numéro, adresse de réception), ses lignes et ses totaux par taux, l’historique des statuts ; « Importer » (en brouillon de facture d’achat, l’entrée en stock reste une validation manuelle), « Refuser », « Contester » et « Télécharger ». | Nouveau |
| N9.4 | `N9.4-facture-recue-charge.html` | Une facture de frais (maintenance de la caisse) : elle ne crée jamais de produit ni d’entrée en stock, « Importer » la range en charge à valider, à comptabiliser à l’étape 5 ; « Refuser » et « Contester » restent offerts. | Nouveau |
| N9.4 | `N9.4-facture-recue-sans-autorisation.html` | Le responsable de l’établissement qui voit les achats mais n’a pas l’autorisation « Factures reçues : refuser ou contester » : « Refuser » et « Contester » ne lui sont pas offerts ; « Importer » et « Télécharger » restent. | Nouveau |
| N9.4 | `N9.4-facture-recue-importee.html` | Une facture de marchandises déjà importée : le brouillon de facture d’achat qui en est né, avec son lien ; ses totaux sont ceux de la facture, ni proposés ni modifiables ; « Refuser » et « Contester » restent possibles tant que le brouillon n’est pas validé. | Nouveau |
| N9.4 | `N9.4-facture-recue-achat-valide.html` | Une facture d’achat déjà validée : « Refuser » n’existe plus, la société demande un avoir au fournisseur (règle des achats) ; « Contester » et « Télécharger » restent. | Nouveau |
| N9.4 | `N9.4-facture-recue-refusee.html` | Une facture refusée (statut 210) : lecture seule, le motif « Taux de TVA erroné » s’affiche, le brouillon qui en était né porte « Refusée », n’entre pas en stock et « ne se validera jamais » ; une facture rectificative reçue ensuite arrive en nouveau brouillon. | Nouveau |
| N9.4 | `N9.4-facture-recue-en-litige.html` | Une facture contestée (statut 207 « En litige »), que le fournisseur peut lever : le brouillon n’est pas validable tant qu’elle reste contestée ; « Refuser » reste offert. | Nouveau |
| N9.4 | `N9.4-refuser-la-facture.html` | La fenêtre « Refuser » : un motif de la liste officielle (obligatoire), un texte facultatif, le rappel « Un refus est définitif : le fournisseur devra émettre un avoir. », la confirmation ; elle envoie le statut 210 « Refusée » et s’inscrit au journal des événements de l’établissement et au journal d’audit de la société. | Nouveau |
| N9.4 | `N9.4-refuser-sans-motif.html` | Aucun motif choisi : le refus est refusé en alerte claire, « Refuser la facture » reste grisé, rien n’est envoyé. | Nouveau |
| N9.4 | `N9.4-contester-la-facture.html` | La fenêtre « Contester » : le statut 207 « En litige » part au fournisseur, qui peut le lever ; le brouillon éventuel ne se valide pas tant que la facture reste contestée ; geste réservé au propriétaire et aux administrateurs autorisés. | Nouveau |
| N9.5 | `N9.5-a-attribuer.html` | Les factures reçues dont le destinataire exact est incertain : fournisseur et numéro, date, TTC, adresse reçue (SIREN seul, code de routage inconnu, SIRET et adresse de facturation qui ne se recoupent pas) et pourquoi elle n’a pas été attribuée ; « Attribuer à » et « Ouvrir ». Propriétaire et administrateurs autorisés. | Nouveau |
| N9.5 | `N9.5-a-attribuer-vide.html` | Aucune facture à attribuer : le message dit que toutes les factures reçues ont trouvé leur établissement. | Nouveau |
| N9.5 | `N9.5-attribuer.html` | La fenêtre « Attribuer à » : la facture, l’adresse reçue, la liste des seuls établissements de la portée de la personne, la confirmation ; l’attribution s’inscrit au journal des événements de l’établissement et au journal d’audit de la société. | Nouveau |
| N9.6 | `N9.6-e-reporting-transactions.html` | L’onglet « E-reporting » de la société (réservé à qui voit la TVA de la société) : pastilles « Transactions » et « Paiements », une ligne par période du SIREN (début, fin, échéance, base HT et TVA, état, numéro de transmission) ; ici les décades du réel normal mensuel, du 01/10 au 10/12/2027. Les totaux sont la somme des journées figées de Montreuil, Lyon et Vannes ; la période du 01/11 au 10/11 a été rectifiée. | Nouveau |
| N9.6 | `N9.6-e-reporting-paiements.html` | La pastille « Paiements » : une période par mois (réel normal mensuel), le montant encaissé TTC des services, dont la TVA comprise, par jour d’encaissement ; un paiement de particulier se déclare avec son taux (réparation de 60,00 € TTC à 20 % : 60,00 € au taux de 20 %). | Nouveau |
| N9.6 | `N9.6-e-reporting-periode-rejetee.html` | Une période rejetée par la plateforme (état 301 « Rejetée ») : le motif en clair (REJ_COH, montants incohérents) et ce qu’il faut faire, l’échéance du 30/11/2027 étant dépassée le rappel de la sanction ; le motif ne se lit que dans l’espace de la société, jamais dans un établissement. | Nouveau |
| N9.6 | `N9.6-e-reporting-periode-en-retard.html` | Une période dont l’échéance est dépassée et qui n’est pas transmise : l’état « En retard » en rouge, la ligne de l’« À faire » (« Période d’e-reporting du 11/11 au 20/11 à transmettre avant le 30/11. ») en rouge dès le lendemain de l’échéance, avec le rappel de la sanction. | Nouveau |
| N9.6 | `N9.6-e-reporting-attente-de-la-cloture.html` | Une période dont un jour n’est pas clos : « À transmettre », avec « En attente de la clôture du 30/11 dans un établissement. » ; la ligne ne nomme pas l’établissement dont la clôture manque. | Nouveau |
| N9.6 | `N9.6-e-reporting-detail-de-la-periode.html` | Une période ouverte sur ses jours : les catégories de l’e-reporting (TLB1 livraisons de biens, TPS1 prestations de services) par taux, avec le total du SIREN ; puis les trois établissements de la société avec leur nombre de journées, leur base HT et leur TVA, visibles de qui voit ces établissements ; aucun nom de client. | Nouveau |
| N9.6 | `N9.6-rectifier-la-periode.html` | La fenêtre « Rectifier la période » : la rectification (RE) retransmet toute la période du SIREN depuis les totaux figés de chaque journée ; geste du propriétaire et des administrateurs qui suivent la plateforme ; la période garde son numéro, suivi de sa rectification. | Nouveau |
| N9.6 | `N9.6-e-reporting-activite-exoneree.html` | Une société qui ne fait que des opérations exonérées de TVA n’a pas de période : le message le dit, rien ne se transmet. | Nouveau |
| N9.7 | `N9.7-redeposer-la-facture-rejetee.html` | La fenêtre « Redéposer » d’une facture rejetée par la plateforme (statut 213) : le motif en clair, le seul champ corrigeable (code de routage du client, donnée de transmission ajoutée hors du document signé), la même facture redéposée sous le même numéro ; une erreur dans le document lui-même se corrige par un avoir et une nouvelle facture (la règle installée ; la proposition de l’étude est sur la page C9.1). | Nouveau |
| N9.7 | `N9.7-redeposer-code-de-routage-vide.html` | Le code de routage est effacé : la fenêtre refuse en alerte claire, « Redéposer sous le même numéro » reste grisé, rien n’est envoyé. | Nouveau |
| N9.7 | `N9.7-retransmettre-la-facture-refusee.html` | Une facture refusée par le client pour une erreur de routage (motif ROUTAGE_ERR) : seul « Retransmettre » est offert, une fois l’annuaire corrigé par le client, sans aucun changement ; la fenêtre dit « Le client a corrigé son adresse : la même facture repart sans changement. ». | Nouveau |
| N9.8 | `N9.8-a-rattraper.html` | Les factures émises depuis la date de l’obligation (01/09/2027) et avant la connexion (30/09/2027), qui ne sont pas parties : cinq factures, par établissement, avec « Tout transmettre » et « Transmettre » par ligne ; la bulle « i » dit les sanctions et l’exception de la première infraction réparée ; les clôtures antérieures à la connexion ne se rattrapent pas (règle installée ; la proposition de l’étude pour les périodes est sur la page C9.3). Propriétaire. | Nouveau |
| N9.8 | `N9.8-a-rattraper-vide.html` | Rien à rattraper : « Tout ce que PILIQI tient depuis le 01/09/2027 est transmis. » | Nouveau |
| N9.8 | `N9.8-a-rattraper-non-connectee.html` | La société n’est pas connectée : « Connectez d’abord la société. », aucun bouton de transmission ; les factures émises depuis le 01/09/2027 attendent la connexion. | Nouveau |
| N9.8 | `N9.8-tout-transmettre.html` | La fenêtre « Tout transmettre » : le nombre de factures, leurs dates, le TTC cumulé, la confirmation ; chaque envoi est relu dans l’établissement de la facture et désigné par son uuid. | Nouveau |

### Ajouts aux écrans existants

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| E9.1 | `E9.1-e-reporting-montreuil.html` | L’écran « E-reporting » de Montreuil (012) : la colonne « Statut » dit « Déposée » (la journée est à la plateforme) puis « Transmise » (sa période est acceptée) au lieu de « Aperçu, non transmis » ; les pastilles « Transactions » et « Paiements » ; le bandeau « étape 2 » de la maquette est remplacé (S144 de CONTRADICTIONS.md). Un établissement ne montre que ses journées : jamais la période, un total du SIREN, un rejet ni son motif. | Ajout |
| E9.1 | `E9.1-e-reporting-montreuil-journees-transmises.html` | La suite de la liste de Montreuil : les journées du 24/11 au 22/11/2027 sont « Déposées » (leur période n’est pas encore acceptée), celles du 20/11 et avant sont « Transmises » (période acceptée) ; aucune période, aucun total du SIREN. | Ajout |
| E9.1 | `E9.1-e-reporting-lyon.html` | L’écran « E-reporting » de Lyon (051), le même ajout que celui de Montreuil : états « Déposée » et « Transmise » et pastilles « Transactions » et « Paiements » ; chaque établissement ne voit que ses propres journées. | Ajout |
| E9.1 | `E9.1-e-reporting-paiements.html` | La pastille « Paiements » de Montreuil : une ligne par jour d’encaissement, le montant TTC encaissé des services soumis à la TVA et la TVA comprise ; les paiements de particuliers se déclarent par jour et par taux, jamais la part des biens. | Ajout |
| E9.2 | `E9.2-fiche-d-une-journee.html` | La fiche d’une journée (02/12/2027) : « Déposée » à la place de « Aperçu, non transmis », la référence de dépôt reçue de la plateforme et la date du dépôt ; sous l’aperçu, les quatre catégories de l’e-reporting (TLB1, TPS1, TNT1, TMA1) et ce que la journée en compte. | Ajout |
| E9.2 | `E9.2-fiche-d-une-journee-marge-et-non-soumis.html` | Une journée dessinée avec en plus un export à 0 % (catégorie TNT1, motif « Exportation hors de l’Union européenne ») et une vente d’occasion sur la marge (TMA1, marge de 41,67 € HT et 8,33 € de TVA, mention « Régime particulier – Biens d’occasion ») : la colonne « Motif » n’est plus toujours « — », le total est recalculé (2 406,41 € HT, 451,30 € de TVA). Journée dessinée, les données de la maquette actuelle n’en ont pas. | Ajout |
| E9.4 | `E9.4-fiche-d-une-cloture.html` | La fiche d’une clôture Z (02/12/2027) reçoit une section « E-reporting de la journée » : l’état du dépôt de la journée et sa référence, le lien vers sa ligne de l’écran « E-reporting », les ventes aux particuliers par catégorie et par taux, et les encaissements des prestations de services par taux. | Ajout |
| E9.3 | `E9.3-fiche-facture-deposee.html` | La section « Transmission électronique » de la fiche d’une facture à un professionnel : « Déposée » (statut 200) et la référence de dépôt au lieu de « Pas encore transmise… », puis l’historique des statuts (en préparation, déposée) ; le circuit de la maquette est laissé tel quel (voir F9.1). | Ajout |
| E9.3 | `E9.3-fiche-facture-rejetee.html` | Une facture rejetée (statut 213) : l’état « Rejetée », le motif en clair, le message de la règle (les données de transmission se corrigent, la facture se redépose sous le même numéro), le geste « Redéposer » (N9.7) à côté de « Avoir » ; le motif ne se lit que dans l’établissement de la facture. | Ajout |
| E9.3 | `E9.3-fiche-facture-refusee-par-le-client.html` | Une facture refusée par le client pour une erreur dans le document (statut 210, « Taux de TVA erroné ») : le motif en clair, le message de la règle (une erreur dans le document se corrige par un avoir et une nouvelle facture) ; le geste « Avoir » de la maquette est celui qui corrige. | Ajout |
| E9.3 | `E9.3-fiche-facture-refusee-erreur-de-routage.html` | Une facture refusée par le client avec le motif ROUTAGE_ERR : le geste « Retransmettre » (N9.7) à côté de « Relancer » et « Avoir » ; la même facture repart, sans aucun changement, une fois l’annuaire corrigé par le client. | Ajout |
| E9.3 | `E9.3-fiche-facture-non-transmise-incident.html` | Une transmission interrompue par une panne : après la dernière tentative automatique, « Non transmise : incident technique » ; PILIQI la relance chaque heure sous la même référence de dépôt, sans jamais déposer deux fois la même facture ; le geste « Relancer » est offert à qui suit la plateforme. | Ajout |
| E9.3 | `E9.3-liste-des-factures-transmission.html` | La liste des factures de Montreuil reçoit une colonne « Transmission » : « Déposée », « Approuvée », « Rejetée », « Refusée par le client », « Non transmise » ; chaque ligne mène à la fiche de sa facture, où se lisent le motif et l’historique ; un brouillon n’a pas d’état. | Ajout |
| E9.3 | `E9.3-ventes-de-la-societe-transmission.html` | L’écran « Ventes et caisses » de l’espace de la société reçoit, par établissement de la portée de la personne, le nombre des factures rejetées, refusées par le client et non transmises : jamais de nom de client ni de numéro, jamais un total du SIREN ; « Ouvrir » mène à la liste de l’établissement (Montreuil : une rejetée, deux refusées, une non transmise). | Ajout |
| E9.5 | `E9.5-creer-facture-plateforme-agreee.html` | Sur « Créer Facture », le circuit que prendra la facture se lit du client choisi : une entreprise assujettie à la TVA (statut figé de sa fiche), la facture électronique partira par la plateforme agréée, à l’adresse SIREN_SIRET du client ; PILIQI envoie les données, fait convertir en Factur-X, puis lit le rapport de validation. | Ajout |
| E9.5 | `E9.5-creer-facture-e-reporting.html` | Pour un professionnel non assujetti à la TVA, la facture ne part pas par la plateforme : elle se remet en PDF et ses données entrent dans l’e-reporting du jour, comme une vente à un particulier. | Ajout |
| E9.5 | `E9.5-creer-facture-entite-publique.html` | Pour une entité publique, la règle installée garde la facture hors de la plateforme agréée : le message dit de la déposer sur Chorus Pro ; le code service et le numéro d’engagement de l’acheteur public s’ajoutent à la facture. | Ajout |
| E9.5 | `E9.5-creer-facture-entite-publique-par-la-plateforme.html` | Dessinée avec le choix a de Q9.2 : la facture à une entité publique part par SUPER PDP vers Chorus Pro, avec son code service et son numéro d’engagement, dès que le bac à sable de SUPER PDP le confirme ; cette page n’existe que si l’éditeur répond a, d’ici là la page précédente est la règle. | Ajout |
| E9.5 | `E9.5-creer-facture-societe-non-connectee.html` | Dessinée avec le choix a de Q9.1 : la société, obligée d’émettre par une plateforme depuis le 01/09/2027 et pas connectée, peut émettre mais voit l’alerte « Votre société doit émettre ses factures par une plateforme agréée depuis le 01/09/2027. Cette facture ne partira qu’après la connexion de la société. » ; la facture se transmet par le bouton de « À rattraper » dès la connexion ; cette page n’existe que si l’éditeur répond a. | Ajout |
| E9.6 | `E9.6-factures-d-achat-origine.html` | La liste des factures d’achat de Montreuil reçoit une colonne « Origine » : « Reçue par la plateforme agréée » avec le lien vers la facture reçue (N9.4), « Saisie manuelle », « Récupérée automatiquement (API) » ; les factures reçues importées en brouillon s’y ajoutent avec leur puce, « Importée », « Refusée » ou « En litige », et le message d’un brouillon qui ne se validera jamais ; les tuiles et le pied suivent. | Ajout |
| E9.7 | `E9.7-charges-a-valider-d-une-facture-recue.html` | L’écran « Charges » de la société montre, avec son état « À valider », la charge née d’une facture reçue par la plateforme agréée (maintenance de la caisse, CPS-2027-1105, 216,00 € TTC dont 36,00 € de TVA) : l’origine « Plateforme agréée » et le geste « Voir la facture reçue » (N9.4), qui est sa pièce ; la tuile « À valider par le cabinet » passe de 5 à 6. | Ajout |
| E9.7 | `E9.7-achats-et-depenses-origine.html` | L’écran « Achats et dépenses » dit, pour une facture venue de la plateforme agréée, son origine « Facture électronique · reçue par la plateforme agréée » avec le lien « Voir » vers la facture reçue (N9.4) ; deux lignes s’ajoutent, la facture d’achat validée de Reconditionneur Atlantique (2 143,97 €) et la charge de maintenance (216,00 €), toutes deux « En cours de traitement » chez le cabinet. | Ajout |
| E9.8 | `E9.8-a-faire-de-la-societe.html` | L’« À faire » de l’accueil de la société reçoit trois lignes : les factures à traiter dans la transmission (nombre seul, jamais un nom de client ni un numéro, le détail par établissement se lit dans « Ventes et caisses »), les factures reçues à attribuer, et la période d’e-reporting à transmettre avec sa date limite. | Ajout |
| E9.8 | `E9.8-a-faire-de-la-societe-non-connectee.html` | La société obligée qui n’est pas connectée voit en tête de son « À faire » la phrase de la règle, « Votre société doit émettre ses factures par une plateforme agréée depuis le 01/09/2027 : connectez-la. », avec le geste « Connecter » (le propriétaire seul connecte). | Ajout |
| E9.8 | `E9.8-a-faire-de-l-etablissement.html` | L’« À faire » du tableau de bord de Montreuil reçoit ses propres factures à traiter : une rejetée, deux refusées par le client, une non transmise, et les factures reçues à traiter ; jamais un total du SIREN ni un autre établissement ; les pastilles de filtre (Tout, Urgent, En attente) comptent les lignes ajoutées. | Ajout |
| E9.9 | `E9.9-identite-taille-de-l-entreprise.html` | L’écran « Identité et paramètres fiscaux » reçoit la section « Taille de l’entreprise » : la taille déclarée par le propriétaire (PME), la date de la déclaration, la date de l’obligation d’émettre (01/09/2027), la réception depuis le 01/09/2026, et, passée la date de l’obligation, la taille en lecture seule ; la déclaration se fait avant (N9.1). Taille montrée : PME, obligation au 01/09/2027. | Ajout |
| E9.9 | `E9.9-parametres-fiscaux-rythme-de-l-e-reporting.html` | L’écran « Paramètres fiscaux de la société » reçoit, sous le régime de TVA, le rythme de l’e-reporting qui en découle, en lecture seule : pour le réel normal mensuel, les transactions par décade et les paiements chaque mois. | Ajout |
| E9.10 | `E9.10-comptes-autorisations-facture-electronique.html` | Les autorisations de la partie 9 s’ajoutent à « Suivre la plateforme agréée » : « Attribuer les factures reçues » (société), « Factures reçues : refuser ou contester » (établissement) et « E-reporting : voir les périodes de la société » (société) ; l’écran figé de la maquette ne montre que la liste des comptes, les autorisations d’un compte se donnent depuis sa fiche : la carte ajoutée en donne la liste et la portée. | Ajout |
| E9.11 | `E9.11-journal-d-audit-facture-electronique.html` | Le journal d’audit reçoit les événements de la partie 9 sous la catégorie « Facture électronique » : taille déclarée, accord formel enregistré, plateforme connectée, adresse de réception inscrite, facture reçue attribuée, refusée ou contestée, facture rejetée redéposée, période d’e-reporting rectifiée ; la déconnexion s’y inscrit de même quand elle a lieu. Chaque ligne a son auteur ; une entrée ne change jamais. | Ajout |
| E9.12 | `E9.12-etablissements-adresse-de-reception.html` | Chaque carte d’établissement reçoit son adresse de réception à l’annuaire de la plateforme (SIREN_SIRET) et la puce de son état, « Inscrite » ; l’adresse est celle de ses ventes et de ses factures reçues. | Ajout |
| E9.12 | `E9.12-etablissements-ceder-adresse-retiree.html` | À la fermeture pour cession d’un établissement, la fenêtre dit « Son adresse de réception sera retirée de l’annuaire. » ; la fenêtre de cession elle-même est celle de la maquette actuelle, seule la phrase s’y ajoute. | Ajout |
| E9.13 | `E9.13-telecharger-les-documents-etablissement.html` | L’écran « Télécharger les documents » d’un établissement reçoit un lot « Facture électronique et e-reporting » : les factures reçues (fichiers), les fichiers convertis et les rapports de validation des factures émises, les statuts et accusés, les journées d’e-reporting déposées ; seulement les siennes, jamais une période du SIREN. Trois lignes d’exemple sont ajoutées à la liste. | Ajout |
| E9.13 | `E9.13-telecharger-les-documents-societe.html` | L’écran « Télécharger les documents » de la société reçoit le même lot, avec en plus « Périodes d’e-reporting et leurs accusés » (la société lit ses périodes, les établissements non) ; le fichier d’une facture reçue ou émise est l’original et se garde dix ans. | Ajout |
| E9.14 | `E9.14-liaison-et-partage-facture-electronique.html` | Dans « Ce que vous partagez », à côté de « Factures électroniques » (reçues et émises), deux partages s’ajoutent : « Statuts des factures émises » et « Périodes d’e-reporting », que le cabinet lit depuis le dossier. Cet écran du cabinet se redessinera avec la modernisation de l’espace du cabinet. | Ajout |
| E9.15 | `E9.15-verification-connexion-a-la-plateforme.html` | L’écran « Vérification de la société » reçoit une ligne : la connexion à la plateforme agréée se prépare, mais rien ne part avant la validation de la société (aucune facture ni aucune journée ne se transmet avant elle). | Ajout |

### Corrections proposées

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| F9.1 | `F9.1-circuit-reglementaire-de-la-facture.html` | Sur la fiche d’une facture émise, le « Circuit réglementaire » dit aujourd’hui seulement deux valeurs ; la proposition en donne cinq, lues du statut figé du client et de l’établissement : facture électronique par la plateforme agréée, e-reporting des ventes aux particuliers, e-reporting des opérations internationales, « À déposer sur Chorus Pro » (selon Q9.2) et « Remise en PDF : hors du dispositif ». | Correction proposée |
| F9.2 | `F9.2-encaissements-de-services-par-taux.html` | Sur la fiche d’une journée d’e-reporting, « Encaissements des prestations de services » : un seul total (561,60 €) ; la proposition donne une ligne par taux, le taux et le montant encaissé, comme l’annexe II (242 nonies P) le demande. | Correction proposée |
| F9.3 | `F9.3-categories-de-l-e-reporting.html` | L’aperçu de l’e-reporting d’une journée ne compte que les ventes aux clients « particulier » et range en TLB1 toute ligne qui n’est pas un service, marge comprise ; la proposition compte aussi les ventes aux professionnels non assujettis, range la marge en TMA1 et les opérations non situées en France en TNT1. Journée dessinée : la maquette actuelle n’a pas de telles lignes. | Correction proposée |
| F9.4 | `F9.4-dossier-du-cabinet-date-de-l-obligation.html` | Dans « Mise en place du dossier » d’un nouveau client du cabinet, la ligne « Facturation électronique » donne une seule date pour l’émission et l’e-reporting ; la proposition dit les deux dates selon la taille (ou, une fois la taille déclarée par le client, sa date propre). Écran de l’espace du cabinet tel qu’il est : il se redessinera avec la modernisation de l’espace du cabinet. | Correction proposée |

### Contradictions

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| C9.1 | `C9.1-facture-rejetee-annuler-et-refaire.html` | La fiche d’une facture rejetée par la plateforme : l’alerte dit « Annulez-la par un avoir et refaites-la. » et le geste est « Annuler et refaire » à la place de « Redéposer ». | Contradiction |
| C9.1 | `C9.1-annuler-et-refaire-fenetre.html` | La fenêtre « Annuler et refaire » : l’avoir interne créé (AV-MTR-2027-000034, 295,10 €) avec le message « Annulation de la facture N rejetée par la plateforme : avoir non transmis. », la nouvelle facture en brouillon, la confirmation. | Contradiction |
| C9.1 | `C9.1-facture-refusee-annuler-et-refaire.html` | Une facture refusée par le client pour une erreur dans le document (« Taux de TVA erroné ») : « Annulez-la par un avoir et refaites-la. » et le geste « Annuler et refaire » ; une facture refusée pour erreur de routage garde « Retransmettre ». | Contradiction |
| C9.1 | `C9.1-avoir-interne-non-transmis.html` | L’avoir interne né de « Annuler et refaire » : il crédite la facture rejetée (FAC-MTR-2027-000394, 295,10 €), son motif est « Annulation de la facture N rejetée par la plateforme : avoir non transmis. » ; ni la plateforme ni le client n’en reçoivent rien. Avoir dessiné : la maquette actuelle n’a que des avoirs de tickets. | Contradiction |
| C9.3 | `C9.3-a-rattraper-periodes-depuis-l-obligation.html` | L’onglet « À rattraper » d’une société connectée le 30/09/2027, après sa date d’obligation (01/09/2027) : en plus des factures émises avant la connexion, les périodes d’e-reporting dues depuis le 01/09/2027 (trois décades de transactions et le mois de paiements de septembre 2027), « En retard », avec « Transmettre » par ligne ; les montants de septembre sont fictifs, la maquette n’a pas de ventes avant octobre. | Contradiction |
| C9.3 | `C9.3-tout-rattraper.html` | La fenêtre « Tout transmettre » de l’onglet « À rattraper » compte aussi les périodes dues depuis le 01/09/2027 : cinq factures et quatre périodes, confirmation, jeton unique par envoi. | Contradiction |

## Choix par défaut pour les questions ouvertes

Chaque question est dessinée avec la réponse « a » de l’étude, sans que l’éditeur ait encore tranché ; si l’éditeur choisit une autre réponse, les écrans concernés sont à refaire. **Q9.3 n’a pas de choix par défaut : rien n’est dessiné pour elle**, ni pour ce qui en dépend. Chaque page concernée dit « Q9.n, choix par défaut a : … » en première ligne de sa bande quand elle n’existe que si l’éditeur répond a (Q9.5 pour les onglets de la page « Facture électronique »).

| Question | Choix dessiné (a), mot pour mot de la bande | Où il se voit |
|---|---|---|
| Q9.1 | une facture à une entreprise assujettie s’émet même quand la société, obligée, n’est pas connectée, avec une alerte avant l’émission et une ligne dans l’« À faire » ; elle se transmet par le bouton de « À rattraper » dès la connexion. Cette page n’existe que si l’éditeur répond a. | C9.3, E9.5, N9.8 (5 page(s)) |
| Q9.2 | une facture à une entité publique part par SUPER PDP vers Chorus Pro dès que le bac à sable le confirme ; d’ici là, la règle actuelle (hors plateforme, avec un message qui dit de la déposer sur Chorus Pro). Cette page n’existe que si l’éditeur répond a. | E9.5 (1 page(s)) |
| Q9.2 | une facture à une entité publique part par SUPER PDP vers Chorus Pro dès que le bac à sable le confirme ; d’ici là, la règle actuelle (hors plateforme, avec un message qui dit de la déposer sur Chorus Pro). | E9.5, F9.1 (2 page(s)) |
| Q9.4 | « Refuser » (statut 210, motif obligatoire) et « Contester » (statut 207, en litige) ; les autres statuts facultatifs ne s’envoient pas. | N9.3, N9.4 (12 page(s)) |
| Q9.5 | une page « Facture électronique » de l’espace de la société, avec quatre onglets : « Plateforme », « À attribuer », « E-reporting » et « À rattraper ». Cette page n’existe que si l’éditeur répond a. | C9.3, N9.1, N9.2, N9.5, N9.6, N9.8 (33 page(s)) |
| Q9.6 | le propriétaire déclare la taille de l’entreprise ; PILIQI propose la catégorie lue au répertoire Sirene quand elle y figure, avec son année, sans la prendre d’office. Cette page n’existe que si l’éditeur répond a. | N9.1 (1 page(s)) |

## Ce qui n’est pas dessiné, et pourquoi

- **Q9.3** : aucun choix par défaut, donc aucune page.
- **C2 et C4** : pas de page ; la règle installée est la bonne ou l’étude ne propose qu’un texte, aucun écran ne change.
- Variantes b et c de Q9.4 ; autres variantes d’E9.6 (pièces 057 et 073, S028, S040) ; option de filtre « Source » ; option de filtre « catégorie » du journal d’audit ; événement de déconnexion du journal (la société est connectée) ; libellé « Base HT transmise » ; fiche d’avoir d’une facture pro autre que celle de C9.1 ; statut « Encaissée » sur la fiche de facture (il se voit dans N9.6, E9.1 et E9.4).
- **Dates et longueur des listes.** Toutes les pages sont ancrées au 03/12/2027, sauf N9.1-declarer-la-taille, datée du 07/06/2027 : c’est le moment où la société déclare sa taille (déclarée le 14/06/2027 dans les autres pages) ; ce n’est pas une erreur. Les listes longues sont coupées à huit ou douze lignes (avec leur pied « sur n » réel) pour que l’image à 390 px reste sous la limite de hauteur du WebP (16 383 px à facteur 2).
- **F9.4** touche l’espace du cabinet : elle est dessinée sur l’écran du cabinet tel qu’il est ; elle sera redessinée avec la modernisation de l’espace du cabinet.

## Hypothèses à confirmer

- Les tableaux de la maquette qui défilent dans leur cadre à 1 280 px (par exemple celui des factures d’achat, E9.6, et S080) gardent ce comportement de la maquette actuelle ; l’origine « Reçue par la plateforme agréée » est un lien sous le numéro, comme « Récupérée par API ».
- Les phrases des « À faire » (factures à traiter, à attribuer), les descriptions des autorisations d’E9.10, le texte de la fenêtre de cession d’E9.12, les textes d’E9.14 et les messages de C9.1 et C9.3 sont de moi (voir le tableau plus bas).

## Contrôles faits

- Chaque page, à 1 280 et à 390 px, clair et sombre : Inter chargée, aucun appel extérieur, aucun défilement de côté, contraste du texte d’au moins 4,5 et des bordures d’au moins 3 dans les parties dessinées (par script, y compris avec `data-theme="dark"`).
- Tous les SIREN et SIRET des pages passent la clé de Luhn ; aucune page ne contient « magasin », de script ni d’adresse extérieure.
- Les textes copiés d’une règle le sont mot pour mot ; les textes que j’ai écrits sont recensés plus bas.
- Les images de départ et les parties figées des écrans existants montrent la maquette actuelle sans la corriger : leurs défauts de contraste y sont laissés (boutons et pastilles de statut des fiches, boutons « · »).

## Textes proposés par Claude (nouveaux, à faire accepter)

Les textes ci-dessous ne sont pas écrits mot pour mot dans une règle ; ils sont de moi. Chacun est suivi de la première page où il figure. Sont aussi de moi, sans figurer dans ce tableau : les phrases des bandes (résumé de chaque page, lignes D1 à D7, F9.n, C9.n, « Q9.n, choix par défaut a » et « Correction proposée »), les titres de blocs et les libellés ajoutés aux écrans nouveaux.

| Texte | Pages |
|---|---|
| SUPER PDP vérifiera votre identité et vous fera signer l’accord qui la désigne pour recevoir vos factures. Cet accord se signe par le représentant légal de la société, ou par une personne qui a son mandat. | N9.1-connecter et 1 autre(s) |
| En attente de l’accord formel : rien ne se reçoit ni ne s’émet encore par la plateforme. | N9.1-plateforme-en-attente-de-l-accord |
| La connexion se prépare ; rien ne partira avant la validation de la société. | N9.1-plateforme-societe-non-validee |
| Votre société n’est pas tenue d’émettre par une plateforme agréée : ses établissements sont hors des territoires de la TVA. | N9.1-plateforme-hors-territoires-de-la-tva |
| SUPER PDP ne répond pas pour le moment. Rien n’a été modifié ; réessayez dans quelques minutes. | N9.1-plateforme-ne-repond-pas |
| La société n’est pas connectée à sa plateforme agréée. | N9.1-connecter et 4 autre(s) |
| Une facture qui n’est pas émise sous forme électronique coûte 50 € par facture, au plus 15 000 € par année civile ; une transmission manquée de données de transaction ou de paiement, 500 €, chacune au plus 15 000 € par année civile ; la réception d’une facture électronique, une mise en demeure de trois mois, puis 500 €, puis 1 000 € après chaque nouveau délai de trois mois. Aucune de ces amendes pour une première infraction réparée d’elle-même ou dans les trente jours d’une première demande. PILIQI ne calcule aucune amende. | C9.3-a-rattraper-periodes-depuis-l-obligation et 18 autre(s) |
| Cette facture à une entité publique est à déposer sur Chorus Pro : elle reste hors de la plateforme agréée. | E9.5-creer-facture-entite-publique |
| Le client a corrigé son adresse : la même facture repart sans changement. | N9.7-retransmettre-la-facture-refusee |
| Un refus est définitif : le fournisseur devra émettre un avoir. | N9.4-refuser-la-facture et 1 autre(s) |
| Ce brouillon ne se validera jamais : sa facture a été refusée. | E9.6-factures-d-achat-origine et 1 autre(s) |
| Toutes les factures reçues ont trouvé leur établissement. | N9.5-a-attribuer-vide |
| Les factures de vos fournisseurs arrivent ici dès qu’ils les émettent par leur plateforme agréée. | N9.3-factures-recues-non-connectee et 1 autre(s) |
| Connectez d’abord la société. | N9.8-a-rattraper-non-connectee |
| Votre société ne fait que des opérations exonérées : rien ne se transmet. | N9.6-e-reporting-activite-exoneree |
| Le nom retapé n’est pas celui de la société. | N9.2-deconnecter-nom-incorrect |
| Seul le propriétaire de la société connecte ou déconnecte la plateforme agréée. | N9.1-plateforme-lecture-seule |
| Choisissez le motif du refus. | N9.4-refuser-sans-motif |
| Les clôtures de ventes aux particuliers antérieures à la connexion ne se rattrapent pas : seules les factures émises avant la connexion se transmettent, par ce bouton. | C9.3-a-rattraper-periodes-depuis-l-obligation et 3 autre(s) |
| Ce brouillon ne se validera jamais : sa facture est contestée. | E9.6-factures-d-achat-origine |
| E-reporting des périodes dues depuis le 01/09/2027 en retard : transmettez-les au plus vite ; la première infraction réparée vite n’est pas sanctionnée. | C9.3-a-rattraper-periodes-depuis-l-obligation et 1 autre(s) |
| Votre mot de passe | N9.1-connecter et 4 autre(s) |
| Elle reçoit, comme toute société, les factures électroniques qui lui sont adressées ; aucune de ses ventes ne se transmet. | N9.1-plateforme-hors-territoires-de-la-tva |
| Le répertoire Sirene indique « PME » (année 2023) pour votre SIREN. C’est un repère : seule votre déclaration compte. | N9.1-declarer-la-taille |
| La taille s’apprécie au 01/01/2025 sur le dernier exercice clos (loi n° 2008-776 du 4 août 2008, art. 51). Elle fixe la date de l’obligation : 01/09/2026 pour une grande entreprise ou une ETI, 01/09/2027 pour une PME ou une microentreprise. | N9.1-declarer-la-taille |
| La déclaration est datée, s’ajoute à l’historique et se lit au journal d’audit : elle ne se supprime pas. | N9.1-declarer-la-taille |
| Code de votre application d’authentification | C9.1-annuler-et-refaire-fenetre et 12 autre(s) |
| Confirmez l’enregistrement avec le code à 6 chiffres. Sans double authentification, PILIQI demande votre mot de passe. | C9.1-annuler-et-refaire-fenetre et 12 autre(s) |
| Un code de routage désigne un service de l’établissement dans l’annuaire (par exemple sa comptabilité) ; une facture qui porte un code inconnu entre dans « À attribuer ». | N9.1-ajouter-un-code-de-routage |
| Le nom de la société est « Mobile Express ». | N9.2-deconnecter-la-plateforme et 1 autre(s) |
| Une facture d’achat déjà validée ne se refuse plus ici : demandez un avoir à votre fournisseur. | N9.4-facture-recue-achat-valide |
| Facture refusée le 23/11/2027 : Taux de TVA erroné. Un refus est définitif. | N9.4-facture-recue-refusee |
| Facture contestée le 19/11/2027 : en litige, en attente de la réponse du fournisseur. | N9.4-facture-recue-en-litige |
| Ce brouillon ne se validera pas tant que la facture reste contestée. | N9.4-facture-recue-en-litige |
| Les motifs sont ceux de la liste officielle des motifs de refus. | N9.4-refuser-la-facture |
| Contester envoie le statut « En litige » (207) au fournisseur, qui peut le lever. Contrairement au refus, une contestation se reprend. | N9.4-contester-la-facture |
| 3 factures reçues attendent leur établissement. | N9.5-a-attribuer |
| Seuls les établissements de votre portée sont proposés. Une facture n’entre jamais dans deux établissements ; chaque attribution se journalise. | N9.5-attribuer |
| Période du 11/11 au 20/11 rejetée par la plateforme (REJ_COH) : Les montants de la période ne sont pas cohérents entre eux. Rectifiez la période puis transmettez-la de nouveau. | N9.6-e-reporting-periode-rejetee |
| Une transmission manquée de données de transaction coûte 500 €, au plus 15 000 € par année civile, sauf première infraction réparée dans les trente jours. | N9.6-e-reporting-periode-en-retard et 1 autre(s) |
| Une journée close après la transmission de sa période fait transmettre une rectification de toute la période du SIREN. Les totaux figés de chaque journée sont relus, rien n’est recalculé ; les journées déjà « Transmise » le restent. | N9.6-rectifier-la-periode |
| Rejet de la plateforme : le code de routage du client n’est pas à l’annuaire de la plateforme. | N9.7-redeposer-code-de-routage-vide et 1 autre(s) |
| Seules les données de transmission, ajoutées hors du document signé, se corrigent : le document, son numéro et ses montants ne changent pas. | N9.7-redeposer-la-facture-rejetee |
| Une erreur dans le document lui-même se corrige par un avoir et une nouvelle facture. | N9.7-redeposer-code-de-routage-vide et 1 autre(s) |
| Facture rejetée par la plateforme : le code de routage du client n’est pas à l’annuaire de la plateforme. Corrigez les données de transmission : la facture se redépose sous le même numéro. | E9.3-fiche-facture-rejetee et 2 autre(s) |
| Saisissez le code de routage du client, ou laissez la facture à son adresse SIREN_SIRET. | N9.7-redeposer-code-de-routage-vide |
| Rien ne change : même numéro, même document, même contenu. La retransmission s’inscrit au journal des événements de l’établissement et au journal d’audit de la société. | N9.7-retransmettre-la-facture-refusee |
| Facture refusée par le client : Erreur de routage. Une fois l’annuaire corrigé par le client, retransmettez la même facture, sans aucun changement. | E9.3-fiche-facture-refusee-erreur-de-routage et 1 autre(s) |
| Tout ce que PILIQI tient depuis le 01/09/2027 est transmis. | N9.8-a-rattraper-vide |
| 5 factures émises du 08/09/2027 au 27/09/2027 vont être envoyées à SUPER PDP, chacune sous son numéro, sans aucun changement. | N9.8-tout-transmettre |
| Chaque transmission porte un jeton unique, lié à la facture : un envoi répété ne dépose jamais deux fois la même facture. | N9.8-tout-transmettre |
| Facture refusée par le client : Taux de TVA erroné. Une erreur dans le document se corrige par un avoir et une nouvelle facture. | E9.3-fiche-facture-refusee-par-le-client |
| Facture non transmise : incident technique. PILIQI la relance chaque heure, sous la même référence de dépôt, sans jamais la déposer deux fois ; vous pouvez aussi la relancer. | E9.3-fiche-facture-non-transmise-incident |
| La facture est envoyée en données à SUPER PDP, convertie en Factur-X, puis déposée : elle va à la plateforme de votre client. | E9.5-creer-facture-plateforme-agreee |
| La facture se remet en PDF, hors plateforme ; ses données entrent dans l’e-reporting des ventes du jour de son émission. | E9.5-creer-facture-e-reporting |
| La facture part par SUPER PDP vers Chorus Pro, avec le code service et le numéro d’engagement ci-dessus ; ses encaissements de services entrent dans les paiements. | E9.5-creer-facture-entite-publique-par-la-plateforme |
| Votre société doit émettre ses factures par une plateforme agréée depuis le 01/09/2027. Cette facture ne partira qu’après la connexion de la société. | E9.5-creer-facture-societe-non-connectee |
| 5 factures sont à traiter dans la transmission : voyez, par établissement, les rejetées, les refusées par le client et les non transmises. | E9.8-a-faire-de-la-societe |
| 3 factures reçues sont à attribuer à un établissement. | E9.8-a-faire-de-la-societe |
| 1 facture rejetée par la plateforme : corrigez les données de transmission et redéposez-la. | E9.8-a-faire-de-l-etablissement |
| 2 factures refusées par le client : relisez le motif de chacune. | E9.8-a-faire-de-l-etablissement |
| 1 facture non transmise : incident technique, PILIQI la relance. | E9.8-a-faire-de-l-etablissement |
| 3 factures reçues à traiter : à importer ou à refuser. | E9.8-a-faire-de-l-etablissement |
| Depuis le 01/09/2027, la taille déclarée ne se change plus ici. Vous pouvez connecter la plateforme agréée avant la date de l’obligation. | E9.9-identite-taille-de-l-entreprise |
| Il découle du régime de TVA et change avec lui, à la date du changement : le réel normal mensuel transmet les transactions par décade et les paiements chaque mois. | E9.9-parametres-fiscaux-rythme-de-l-e-reporting |
| S’accordent à un compte depuis sa fiche, comme les autres autorisations. Connecter et déconnecter la plateforme restent au propriétaire seul, mot de passe redemandé. | E9.10-comptes-autorisations-facture-electronique |
| Son adresse de réception sera retirée de l’annuaire. | E9.12-etablissements-ceder-adresse-retiree |
| Vincennes · Château est fermé pour cession : ses ventes, ses factures reçues et ses documents restent lisibles dans la société, et plus rien ne lui est adressé par la plateforme. | E9.12-etablissements-ceder-adresse-retiree |
| La connexion à la plateforme agréée se prépare, mais rien ne part avant la validation de la société. | E9.15-verification-connexion-a-la-plateforme |
| Le circuit se lit du statut figé du client et de l’établissement de la facture ; il ne change plus une fois la facture émise. | F9.1-circuit-reglementaire-de-la-facture |
| Facture rejetée par la plateforme : le code de routage du client n’est pas à l’annuaire de la plateforme. Annulez-la par un avoir et refaites-la. | C9.1-annuler-et-refaire-fenetre et 1 autre(s) |
| Annulation de la facture FAC-MTR-2027-000394 rejetée par la plateforme : avoir non transmis. | C9.1-annuler-et-refaire-fenetre et 1 autre(s) |
| L’avoir interne n’est transmis ni à la plateforme ni au client : il annule la facture dans PILIQI. La nouvelle facture s’ouvre en brouillon, à relire avant de l’émettre. | C9.1-annuler-et-refaire-fenetre |
| Facture refusée par le client : Taux de TVA erroné. Annulez-la par un avoir et refaites-la. | C9.1-facture-refusee-annuler-et-refaire |
| 5 factures et 4 périodes d’e-reporting dues depuis le 01/09/2027 vont être envoyées à SUPER PDP, chacune sous son numéro ou sa référence, sans aucun changement. | C9.3-tout-rattraper |
| Chaque transmission porte un jeton unique, lié à son contenu : un envoi répété ne dépose jamais deux fois la même facture ni la même période. | C9.3-tout-rattraper |

## Reprise des règles

Les textes écrits mot pour mot dans les règles :

| Règle | Texte | Page |
|---|---|---|
| facture-electronique.md | L’émission et la réception par une plateforme agréée restent obligatoires. Après la déconnexion, PILIQI n’envoie plus rien : choisissez une autre plateforme agréée, qui reprendra vos adresses à l’annuaire. | N9.1-plateforme-deconnectee et 3 autre(s) |
| tableau-de-bord.md | Votre société doit émettre ses factures par une plateforme agréée depuis le 01/09/2027 : connectez-la. | E9.8-a-faire-de-la-societe-non-connectee et 1 autre(s) |
| tableau-de-bord.md | Période d’e-reporting du 11/11 au 20/11 à transmettre avant le 30/11. | N9.6-e-reporting-periode-en-retard et 1 autre(s) |
| tableau-de-bord.md | Période d’e-reporting du 01/12 au 10/12 à transmettre avant le 20/12. | E9.8-a-faire-de-la-societe |


## Balayage des données du 14/12/2026

- Données fixes · SIREN 812 … 76 (numéro réel, masqué) → 008 123 473 (1 page).
- Données fixes · SIREN 816 903 470 → 008 169 039 (1 page).
- Données fixes · SIREN 821 … 44 (numéro réel, masqué) → 008 215 675 (1 page).
- Données fixes · SIREN 843 … 82 (numéro réel, masqué) → 008 431 256 (1 page).
- Données fixes · SIRET 812 … 17 (numéro réel, masqué) → 008 123 473 00012, clé de Luhn recalculée (1 page).
- Données fixes · SIRET 816 903 470 00010 → 008 169 039 00016, clé de Luhn recalculée (1 page).
- Données fixes · SIRET 821 … 14 (numéro réel, masqué) → 008 215 675 00011, clé de Luhn recalculée (1 page).
- Données fixes · SIRET 843 … 14 (numéro réel, masqué) → 008 431 256 00018, clé de Luhn recalculée (1 page).
- Données fixes · numéro de TVA FR1 … 76 (numéro réel, masqué) → FR54 008 123 473, clé recalculée (1 page).
- Données fixes · numéro de TVA FR2 … 82 (numéro réel, masqué) → FR60 008 431 256, clé recalculée (1 page).
- Données fixes · numéro de TVA FR4 … 44 (numéro réel, masqué) → FR16 008 215 675, clé recalculée (1 page).
- Données fixes · numéro de TVA FR87 816 903 470 → FR79 008 169 039, clé recalculée (1 page).
- Données fixes · code d’activité 47.42Z (NAF rév. 2) → 47.40Y (NAF 2025) (2 pages).
- Données fixes · code d’activité 47.42Z (NAF rév. 2) → 95.10Y (NAF 2025) (2 pages).
- Données fixes · code d’activité 47.79Z (NAF rév. 2) → 47.40Y (NAF 2025) (2 pages).
- Bande · une ligne « Données fixes » ajoutée dans la liste des changements de 2 pages dont les numéros ou les codes diffèrent maintenant de ceux de leur page « tel qu’il est » : E9.12-etablissements-adresse-de-reception, E9.12-etablissements-ceder-adresse-retiree.
- Images · 6 pages recapturées sur 6 modifiées (24 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : E9.12-etablissements-adresse-de-reception, E9.12-etablissements-ceder-adresse-retiree, N9.4-facture-recue-charge, N9.4-facture-recue-en-litige, N9.4-facture-recue-refusee, N9.4-facture-recue-sans-autorisation.
