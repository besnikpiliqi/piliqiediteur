# Partie 3 : images des écrans, à faire accepter par l’éditeur

99 écrans dessinés pour la partie 3 (paramètres fiscaux, régime de TVA, taux par territoire, versions des règles) : 51 écrans nouveaux, 32 ajouts à des écrans existants et 16 corrections proposées, soit 396 images. Ce sont des images : aucun code n’est écrit. Rien ne remplace les règles de `.claude/rules/` ni l’étude de la partie 3 ; en cas d’écart, ils priment.

## Comment lire ce dossier

- `index.html` montre les images, en trois groupes : écrans nouveaux, ajouts aux écrans existants, corrections proposées. Chaque image est dans un simple `<div class="cadre">`, sans chargement différé et sans défilement de côté.
- Chaque écran a sa page HTML autonome, du même nom que ses images, sans script ni appel extérieur ; la police Inter est intégrée et les icônes sont en SVG dans la page. Les fenêtres sont dessinées ouvertes, la page derrière elles est `inert`.
- Chaque écran existe en mode clair et sombre, à 1 280 et à 390 px, en WebP sans perte au facteur 2 : `<écran>-<clair|sombre>-<1280|390>.webp`.
- Les écrans nouveaux sont dessinés dans le style des modules 1 et 2 (`module-3.css` n’ajoute que ce qui manquait, après les styles de la maquette). Les ajouts et les corrections gardent la page existante figée telle qu’elle est rendue par la maquette : aucun écran existant n’est redessiné. L’ajout est entouré d’un liseré en tirets avec l’étiquette « Ajout » ; la correction est encadrée avec l’étiquette « Correction proposée », et une phrase dit ce qui change (« Aujourd’hui : … Proposé : … »).
- Chaque page porte en tête une bande « Annotation de maquette · ne se code pas » qui dit ce que montre l’écran et rappelle la décision de l’étude qui s’y applique. Cette bande n’est pas un écran.
- Aucun écran n’appelle le serveur pour un geste qui ne change que l’affichage ; le mot « magasin » n’apparaît nulle part : PILIQI parle d’établissements. Rien dans le panneau d’un établissement ne laisse deviner un autre établissement ni une autre société.

## Données fictives

Dates à partir du jour d’ancrage, le 03/12/2027, à l’heure de Paris. Chaque SIREN et chaque SIRET passe la clé de Luhn, adresses e-mail en `@exemple.fr`. Aucune vraie entreprise ni vraie personne. Les écrans existants gardent les sociétés et établissements fictifs de la maquette (Maison Ferrand pour la fenêtre du régime et la TGCA, et les autres déjà présents dans les écrans figés). Les établissements de Saint-Martin, de Guyane et de Corse montrés dans N3.6, E3.3 et E3.6 sont fictifs : leur nom est remplacé dans le bandeau de l’écran figé, et ces écrans ne montrent jamais un autre établissement.

## Les écrans

### Écrans nouveaux

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| N3.1 | `N3.1-regime-de-tva` | La fenêtre « Régime de TVA » depuis « Changer » : cinq cartes, le rythme de la CA3 au réel normal, la date d’effet, le motif du changement, la pièce. | Nouveau |
| N3.1 | `N3.1-regime-de-tva-franchise` | La franchise en base : la case obligatoire de certification des plafonds, le lien vers la page de la franchise, la mention des ventes. | Nouveau |
| N3.1 | `N3.1-regime-de-tva-simplifie-agricole` | Le régime simplifié agricole : la note « une déclaration par an et des acomptes ». | Nouveau |
| N3.1 | `N3.1-regime-de-tva-remboursement-forfaitaire` | Le remboursement forfaitaire agricole : l’avertissement de l’article L. 255-16 du CIBS, en alerte orange. | Nouveau |
| N3.1 | `N3.1-regime-de-tva-activite-exoneree-sans-motif` | L’activité exonérée sans motif déclaré : « Déclarez d’abord au moins un motif d’exonération. » et le bouton « Motifs d’exonération ». | Nouveau |
| N3.1 | `N3.1-regime-de-tva-activite-exoneree` | L’activité exonérée avec un motif déclaré : le motif en vigueur et la bulle des achats de services à l’étranger. | Nouveau |
| N3.1 | `N3.1-regime-de-tva-refus-date` | Les deux refus de la date d’effet (D1) : la date toucherait un document déjà émis ; elle toucherait une déclaration déjà déposée. | Nouveau |
| N3.1 | `N3.1-regime-de-tva-refus-date-documents` | Le refus de D1 quand la date toucherait un document déjà émis. | Nouveau |
| N3.1 | `N3.1-regime-de-tva-option-pour-la-tva` | Une société en franchise qui opte pour payer la TVA : effet le premier jour du mois de la déclaration, engagement jusqu’au 31/12/2028 (D4). | Nouveau |
| N3.1 | `N3.1-regime-de-tva-retour-franchise-refuse` | Le retour à la franchise refusé pendant l’engagement de l’option pour payer la TVA (D4). | Nouveau |
| N3.1 | `N3.1-regime-de-tva-deja-prevu` | Un réglage « À venir » existe déjà : la fenêtre le dit et renvoie à l’historique pour le corriger. | Nouveau |
| N3.1 | `N3.1-regime-de-tva-concurrence` | Deux personnes changent le même réglage en même temps : la seconde reçoit « Ce réglage vient d’être changé par une autre personne : rechargez la page. » | Nouveau |
| N3.2 | `N3.2-rythme-de-la-ca3-option-mensuel` | La fenêtre « Rythme de la CA3 » : les deux pastilles, le motif, la date d’effet (premier jour du trimestre civil qui suit), le jour habituel de dépôt et la puce d’e-reporting. | Nouveau |
| N3.2 | `N3.2-rythme-de-la-ca3-passage-d-office` | Le seuil de la déclaration trimestrielle franchi : la fenêtre s’ouvre depuis la carte de l’« À faire », origine et mois remplis ; le bouton est « Passer au mensuel ». | Nouveau |
| N3.2 | `N3.2-rythme-de-la-ca3-retour-trimestriel` | Le retour au trimestriel, proposé au 1er janvier quand les ventes de l’année dernière sont restées sous 1 000 000 €. | Nouveau |
| N3.2 | `N3.2-rythme-de-la-ca3-refus-date` | Le refus de D1 : l’option pour le mensuel ne prend effet qu’au premier jour d’un trimestre civil. | Nouveau |
| N3.3 | `N3.3-option-pour-les-debits-opter` | La fenêtre ouverte par l’interrupteur de 106 : la conséquence en une ligne, la mention imprimée, la date d’effet (premier jour du mois qui suit). | Nouveau |
| N3.3 | `N3.3-option-pour-les-debits-renoncer` | La renonciation à l’option, expresse et datée. | Nouveau |
| N3.3 | `N3.3-option-pour-les-debits-refus` | Le refus de D1 : l’option prend effet le premier jour d’un mois. | Nouveau |
| N3.4 | `N3.4-motifs-d-exoneration` | La liste des motifs déclarés (mention, « Depuis le … », « Retirer » dans le menu « ⋯ ») et l’ajout d’un motif du référentiel, chacun avec sa bulle « qui y a droit ». | Nouveau |
| N3.4 | `N3.4-motifs-d-exoneration-societe-mixte` | Au réel normal avec un motif déclaré : la puce « Société mixte », achats déduits selon un prorata, et le lien vers la page TVA pour qui la voit. | Nouveau |
| N3.4 | `N3.4-motifs-d-exoneration-vide` | Aucun motif déclaré : la liste le dit et le référentiel est ouvert à l’ajout. | Nouveau |
| N3.4 | `N3.4-motifs-d-exoneration-retrait-refuse` | Le retrait d’un motif refusé tant qu’un document émis le porte : « retirez-le à partir du lendemain ». | Nouveau |
| N3.4 | `N3.4-motifs-d-exoneration-dernier-motif` | Le dernier motif d’une société en activité exonérée ne se retire pas : le régime en demande au moins un. | Nouveau |
| N3.5 | `N3.5-franchise-en-base` | La page « Franchise en base » : deux cartes à jauge (toutes les ventes, les services) avec cette année et l’année dernière, ce que les bulles disent compter, les déclarations datées et les trois gestes. | Nouveau |
| N3.5 | `N3.5-franchise-en-base-annee-de-debut` | L’année du début d’activité (01/07/2027) : chaque plafond est proratisé à 184 jours sur 365, avec la puce « Proratisé : 184 jours ». | Nouveau |
| N3.5 | `N3.5-franchise-en-base-profession` | Pour un avocat, un auteur ou un artiste-interprète : les plafonds de L. 233-10 (50 000 € et 55 000 € pour le métier, 35 000 € et 38 500 € pour le reste). | Nouveau |
| N3.5 | `N3.5-franchise-en-base-finie` | La franchise a pris fin : le bandeau « La franchise a pris fin le … », les cumuls qui l’expliquent et le bouton « Choisir le régime de TVA » (N3.1). | Nouveau |
| N3.5 | `N3.5-franchise-en-base-jamais` | Une société qui n’a jamais été en franchise : « Votre société n’est pas en franchise en base. » et l’historique seul. | Nouveau |
| N3.5 | `N3.5-franchise-en-base-hors-territoire` | Aucun établissement dans un territoire de la TVA : la franchise ne concerne pas la société. | Nouveau |
| N3.5 | `N3.5-franchise-en-base-certifier` | La case datée de la certification, en ajout seul, inscrite au journal d’audit. | Nouveau |
| N3.5 | `N3.5-franchise-en-base-signaler-annee-en-cours` | Premier choix de la fenêtre « Signaler un dépassement » : un plafond de l’année en cours dépassé à une date passée (D3). | Nouveau |
| N3.5 | `N3.5-franchise-en-base-signaler-annee-precedente` | Second choix : l’année qui vient de finir au-delà du plafond de l’année précédente ; la franchise cesse le 1er janvier de l’année en cours. | Nouveau |
| N3.5 | `N3.5-franchise-en-base-ma-profession` | La profession de L. 233-10 : avocat, auteur d’œuvres de l’esprit ou artiste-interprète, qui change les plafonds. | Nouveau |
| N3.6 | `N3.6-tgca-de-saint-martin` | La fenêtre « TGCA de Saint-Martin » : numéro d’identification, exigibilité (à l’encaissement ou d’après les débits) et état (mensuel ou trimestriel), chacun avec sa valeur, « Depuis le … » et « Changer ». | Nouveau |
| N3.6 | `N3.6-tgca-de-saint-martin-changer` | Le changement d’une ligne : l’exigibilité d’après les débits, sur option, à partir du premier jour du mois qui suit, avec « Enregistrer » de la ligne. | Nouveau |
| N3.7 | `N3.7-historique-des-reglages-fiscaux` | La page « Historique » : filtres en pastilles (affichage seul), une frise par réglage (valeur, « Depuis le … », puce En vigueur, À venir ou Annulée, origine, auteur, pièce, motif d’une annulation) et « Corriger » dans le menu « ⋯ » des lignes qui peuvent l’être. | Nouveau |
| N3.7 | `N3.7-historique-des-reglages-fiscaux-vide` | Aucune ligne : « Aucun réglage fiscal enregistré pour l’instant. » | Nouveau |
| N3.7 | `N3.7-historique-des-reglages-fiscaux-corriger` | La fenêtre « Corriger une saisie » : la ligne rappelée, le motif obligatoire et « Annuler cette saisie ». | Nouveau |
| N3.7 | `N3.7-historique-des-reglages-fiscaux-refus` | Le refus de D2 : le réglage a déjà servi à des documents émis, il ne s’annule plus ; seul un nouveau réglage, daté, corrige pour l’avenir. | Nouveau |
| N3.8 | `N3.8-fin-de-l-exercice-en-cours` | La date de fin de l’exercice en cours, proposée à partir du mois de fin d’exercice, à confirmer d’un geste. | Nouveau |
| N3.8 | `N3.8-fin-de-l-exercice-en-cours-premier-exercice` | Premier exercice : l’avertissement, sans refus, au-delà du 31 décembre de l’année qui suit la création. | Nouveau |
| N3.8 | `N3.8-fin-de-l-exercice-en-cours-quatre-dates` | Exercice ouvert en 2026 et clos en 2027 : après l’enregistrement, le message des quatre dates de « Fin du régime simplifié ». | Nouveau |
| N3.9 | `N3.9-veille-et-mises-a-jour` | La veille de la société : la version à venir avec l’ancienne et la nouvelle valeur, ce qui vaut pour la société, le journal des versions (en vigueur, rétroactive, annulée). | Nouveau |
| N3.9 | `N3.9-veille-et-mises-a-jour-sans-version-a-venir` | Sans version programmée : la carte « À venir » dit « Aucune version à venir. » | Nouveau |
| N3.9 | `N3.9-veille-et-mises-a-jour-loi-retroactive` | Une loi qui rétroagit : la carte « À faire » lie à la liste des documents à vérifier (N3.11), rien n’est recalculé. | Nouveau |
| N3.10 | `N3.10-assujetti-unique-entree` | La fenêtre ouverte par l’interrupteur de 106 : la date d’entrée (1er janvier proposé), la conséquence en alerte, la case « Date fixée par le service des impôts ». | Nouveau |
| N3.10 | `N3.10-assujetti-unique-sortie` | La sortie d’un assujetti unique, datée : les ventes reprennent à cette date. | Nouveau |
| N3.11 | `N3.11-documents-a-verifier-franchise` | La raison en tête (fin de la franchise le 18/11/2027), la liste des documents émis en franchise depuis, la bulle « Rien n’a été recalculé », « C’est vérifié ». | Nouveau |
| N3.11 | `N3.11-documents-a-verifier-loi-retroactive` | La raison : une loi publiée après sa date d’effet ; les documents émis avant sa publication portent l’ancienne valeur. | Nouveau |
| N3.11 | `N3.11-documents-a-verifier-assujetti-unique` | Une entrée dans un assujetti unique saisie en retard : les documents émis depuis la date d’entrée sont listés. | Nouveau |

### Ajouts aux écrans existants

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| E3.1 | `E3.1-parametres-fiscaux-ajouts` | Ce qui s’ajoute à « Paramètres fiscaux de la société » : « Depuis le … » et « À venir : … » sous le régime, le rythme de la CA3 dans un champ à part, l’option pour les débits et l’assujetti unique datés, les liens vers les motifs, la franchise et l’historique, et la fin de l’exercice en cours. | Ajout |
| E3.1 | `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte` | Pour une société qui a un établissement à Saint-Martin et fait des ventes taxées et exonérées : le lien « TGCA de Saint-Martin » et le lien « Prorata de déduction ». | Ajout |
| E3.1 | `E3.1-parametres-fiscaux-micro-entrepreneur` | La case datée « Micro-entrepreneur », proposée à une entreprise individuelle, qui ouvre le livre des recettes et le registre des achats. | Ajout |
| E3.1 | `E3.1-parametres-fiscaux-regime-non-choisi` | Le régime pas encore choisi : la liste vide et la carte de l’« À faire » « Choisir le régime de TVA de la société ». | Ajout |
| E3.1 | `E3.1-parametres-fiscaux-hors-territoire-tva` | Une société sans établissement dans un territoire de la TVA : pas de régime à choisir, ses factures portent la mention de l’article L. 211-7 du CIBS. | Ajout |
| E3.1 | `E3.1-parametres-fiscaux-societe-non-validee` | Avant la validation de la société : les réglages se font dès maintenant, les ventes attendent. | Ajout |
| E3.1 | `E3.1-parametres-fiscaux-lecture-seule` | Société suspendue, administrateur sans l’autorisation « Paramètres de la société » ou expert-comptable déclaré : tout se lit, aucun « Changer ». | Ajout |
| E3.1 | `E3.1-parametres-fiscaux-page-fermee` | Un responsable ou un administrateur d’une sélection d’établissements : « Cette page n’est pas ouverte à votre compte. » | Ajout |
| E3.1 | `E3.1-parametres-fiscaux-exercice-2026-simplifie` | Une société dont l’exercice ouvert en 2026 se clôt en 2027 : elle reste au régime simplifié jusqu’à cette clôture, avec le message des quatre dates. | Ajout |
| E3.1 | `E3.1-parametres-fiscaux-activite-exoneree` | Au régime « Activité exonérée » : le motif déclaré, la mention des achats de services à l’étranger et le bouton « Motifs d’exonération » ; pas de rythme de la CA3. | Ajout |
| E3.3 | `E3.3-la-societe-depuis-debits-type-et-activite` | Ce qui s’ajoute dans « La société » d’un établissement d’un territoire de la TVA : « Depuis le … » sous le régime, l’option pour les débits dont ses factures impriment la mention, le type de la société et, à part, le code d’activité de l’établissement avec ses activités cochées. | Ajout |
| E3.3 | `E3.3-la-societe-saint-martin-tgca` | Dans un établissement de Saint-Martin seulement : le numéro d’identification TGCA de la société. | Ajout |
| E3.3 | `E3.3-la-societe-guyane-sans-regime` | Un établissement de Guyane, de Mayotte, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon : la seule mention « TVA non applicable, article L. 211-7 du CIBS », sans régime. | Ajout |
| E3.4 | `E3.4-veille-du-cabinet-versions` | Pour chaque version du journal : « Publiée le … » et « En vigueur le … », la puce « En vigueur », « À venir » ou « Annulée », la phrase de la loi qui rétroagit avec le lien vers les documents à vérifier, et l’annonce de la version programmée. | Ajout |
| E3.4 | `E3.4-veille-du-cabinet-aucune-version-a-venir` | L’état « Aucune version à venir » à la place de l’annonce. | Ajout |
| E3.5 | `E3.5-menu-de-la-societe-version-des-regles` | En bas du menu de l’espace de la société : « Règles fiscales 2027.4 » et le lien « Veille et mises à jour » (N3.9). Rien de tel dans le panneau d’un établissement. | Ajout |
| E3.5 | `E3.5-menu-du-cabinet-version-des-regles` | En bas du menu de l’espace du cabinet : « Règles fiscales 2027.4 » avec le lien vers « Veille et mises à jour ». | Ajout |
| E3.6 | `E3.6-taux-corse` | Dans un établissement de Corse : 20 %, 13 %, 10 %, 5,5 %, 2,1 %, 0,9 % et 0 %. | Ajout |
| E3.6 | `E3.6-taux-saint-martin` | Dans un établissement de Saint-Martin : les taux de la TGCA, 4 % par défaut, 2 % pour des travaux de logements abordables. | Ajout |
| E3.6 | `E3.6-taux-guyane-sans-champ` | Dans un établissement de Guyane, de Mayotte, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon : aucun champ de taux, la mention L. 211-7. | Ajout |
| E3.6 | `E3.6-taux-societe-sans-tva` | Société en franchise, au remboursement forfaitaire agricole ou en activité exonérée : aucun champ de taux ; ce que la fiche garde. | Ajout |
| E3.6 | `E3.6-taux-a-une-date` | La puce « 10 % jusqu’au 31/12/… » : la liste est datée et se met à jour d’elle-même. | Ajout |
| E3.8 | `E3.8-a-faire-regimes-et-exercice` | Les cartes de la partie 3 dans l’« À faire » : choisir le régime de TVA, saisir le numéro TGCA, confirmer la fin de l’exercice, passer au mensuel. | Ajout |
| E3.8 | `E3.8-a-faire-franchise-documents-et-versions` | Les cartes de la franchise (Pour information, Urgent), des documents à vérifier (D3, D6) et de la version annoncée (Q3.6), pour qui voit la TVA de la société. | Ajout |
| E3.8 | `E3.8-tableau-de-bord-etablissement-regime-non-choisi` | Dans un établissement d’un territoire de la TVA, quand le régime n’est pas encore choisi : la carte « Choisir le régime de TVA de la société ». Jamais dans un établissement hors de ces territoires. | Ajout |
| E3.10 | `E3.10-tva-societe-sans-tva` | Franchise en base, remboursement forfaitaire agricole, activité exonérée ou aucun établissement dans un territoire de la TVA : aucune TVA ne s’affiche, ni carte, ni tableau, ni zéro. | Ajout |
| E3.10 | `E3.10-tva-societe-simplifie-jusqu-a-la-cloture` | Société restée au régime simplifié jusqu’à la clôture de son exercice ouvert en 2026 : la TVA de chaque mois à titre d’information, sans déclaration, et le message des quatre dates. | Ajout |
| E3.10 | `E3.10-tva-societe-jour-de-depot-non-saisi` | Sans jour de dépôt saisi : « à la date de votre espace professionnel sur impots.gouv.fr » ; dans « Règles appliquées » : le rythme avec « depuis le … », l’option pour les débits et la version des règles. | Ajout |
| E3.11 | `E3.11-dossier-fiche-fiscalite-reglages-de-la-societe` | Dans le cadre « Fiscalité » de la fiche d’un dossier lié : le régime de TVA tel que la société le règle, l’option pour les débits, les motifs, le numéro TGCA et la fin de l’exercice en cours, lus sur la société, sans copie. | Ajout |
| E3.12 | `E3.12-declarations-cabinet-exercice-2026` | Pour une société dont l’exercice ouvert en 2026 se clôt en 2027, le texte « En clair » dit les quatre dates à la place de « le régime simplifié n’existe plus ». | Ajout |
| E3.13 | `E3.13-echeancier-sans-jour-de-depot` | Une société sans jour de dépôt saisi : la ligne de sa CA3 dit « à la date de votre espace professionnel sur impots.gouv.fr ». | Ajout |
| E3.13 | `E3.13-a-traiter-changement-de-reglage-fiscal` | L’entrée « Pour information » prévenant l’équipe du dossier d’un changement de régime de TVA. | Ajout |

### Corrections proposées

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| F3.1 | `F3.1-parametres-fiscaux-cinq-regimes-et-rythme` | Aujourd’hui : « Réel normal, déclaration mensuelle (CA3) ; Réel normal, déclaration trimestrielle (CA3) ; Franchise en base de TVA ». Proposé : « les cinq régimes, le rythme de la CA3 dans un second champ de même aspect ». La liste mêle régime et rythme et n’offre que trois choix. | Correction proposée |
| F3.2 | `F3.2-parametres-fiscaux-mentions-du-cibs` | Aujourd’hui : « En franchise, vos ventes sont à 0 % avec la mention « TVA non applicable, art. 293 B du CGI » ». Proposé : « En franchise, aucune TVA sur vos ventes, qui portent la mention « TVA non applicable, article L. 233-3 du CIBS » (ancien art. 293 B du CGI) ». De même, « groupe TVA, art. 256 C du CGI » devient « article L. 234-2 du CIBS (ancien art. 256 C du CGI) » ; le CIBS seul après le 30/06/2028. | Correction proposée |
| F3.3 | `F3.3-parametres-fiscaux-regime-exige-avant-la-premiere-vente` | Aujourd’hui : « Obligatoire avant toute vente, facture, avoir, encaissement ou devis numéroté ». Proposé : « Exigé avant la première vente d’un établissement en métropole, en Corse, en Guadeloupe, en Martinique ou à La Réunion ». | Correction proposée |
| F3.5 | `F3.5-parametres-fiscaux-enregistrer-ouvre-la-fenetre-datee` | Aujourd’hui, « Enregistrer » remplace la valeur sur place, et les interrupteurs de l’option pour les débits et de l’assujetti unique aussi. Proposé : le bouton garde sa place et son aspect et ouvre la fenêtre datée de chaque réglage changé (N3.1, N3.2, N3.3, N3.10) : rien ne s’écrit sans date d’effet. | Correction proposée |
| F3.6 | `F3.6-la-societe-lecture-seule-et-administrateur-autorise` | Aujourd’hui : « En lecture seule : seul le propriétaire de la société les change. ». Proposé : « En lecture seule : le propriétaire de la société, ou un administrateur qu’il y autorise, les change. ». | Correction proposée |
| F3.7 | `F3.7-la-societe-type-de-societe` | Aujourd’hui : « Type d’activité : Vente au détail et réparation de téléphones ». Proposé : « Type de société : Entreprise ». Le code d’activité de l’établissement s’affiche à part (voir E3.3). | Correction proposée |
| F3.8 | `F3.8-la-societe-regime-hors-territoire-de-la-tva` | Aujourd’hui, le régime de TVA s’affiche dans tout établissement, même hors des territoires de la TVA, où il révèle que la société a un établissement dans l’un d’eux (cette image montre un établissement fictif de Cayenne). Proposé : le champ ne s’affiche que dans un établissement d’un territoire de la TVA (voir E3.3). | Correction proposée |
| F3.10 | `F3.10-veille-du-cabinet-validation-par-l-editeur` | Aujourd’hui : « après validation par l’équipe de veille ». Proposé : « après validation par l’éditeur de PILIQI ». Aucune règle ne crée d’« équipe de veille ». | Correction proposée |
| F3.11 | `F3.11-veille-du-cabinet-dossiers-concernes` | Aujourd’hui, la colonne « Dossiers concernés » nomme des clients à tout membre du cabinet. Proposé : les seuls dossiers où le membre a un rôle (tous pour le propriétaire du cabinet), sinon « Aucun de vos dossiers » ; cette image montre un membre qui n’a un rôle que dans le dossier Lebrun Mobile. | Correction proposée |
| F3.12 | `F3.12-veille-du-cabinet-rien-ne-se-recalcule` | Aujourd’hui : « Les calculs : CA3, TVA sur marge, autoliquidation, IS, acomptes. ». Proposé : « Chaque changement s’applique de lui-même, à sa date, aux opérations à venir ; rien de ce qui est enregistré ne se recalcule. ». Le sous-titre « chaque changement de loi met à jour les calculs […] de tous les dossiers » se corrige de même. | Correction proposée |
| F3.13 | `F3.13-veille-du-cabinet-taux-des-dom` | Aujourd’hui : « 8,5 % et 2,1 % (CIBS, art. L. 213-151) ». Proposé : « 8,5 %, 2,1 %, 1,75 % et 1,05 % ». L’article se relit au lot qui code la liste. | Correction proposée |
| F3.14 | `F3.14-nouveau-produit-taux-des-dom` | Aujourd’hui, outre-mer, la liste des taux n’a pas 1,75 % (8,5 %, 2,1 %, 1,05 %, 0 %). Proposé : la liste datée du territoire de l’établissement : 8,5 % par défaut, 2,1 %, 1,75 %, 1,05 % et 0 %. En Corse et dans les territoires sans TVA, la liste reprend de même celle du territoire (voir E3.6). | Correction proposée |
| F3.15 | `F3.15-tva-de-la-societe-echeance-vers-le` | Aujourd’hui : « échéance le mercredi 19 janvier 2028 ». Proposé : « échéance vers le 19 janvier 2028 ». La date limite change chaque mois ; la bulle dit : « La date exacte change selon les mois : vérifiez-la dans votre espace professionnel sur impots.gouv.fr. » | Correction proposée |
| F3.15 | `F3.15-dossier-fiche-echeance-vers-le` | Aujourd’hui : « CA3 mensuelle · échéance le 24 du mois ». Proposé : « CA3 mensuelle · échéance vers le 24 du mois ». avec la bulle de D9 ; sans jour saisi, « à la date de votre espace professionnel sur impots.gouv.fr ». | Correction proposée |
| F3.15 | `F3.15-echeancier-vers-le` | Aujourd’hui : « 21 déc. · TVA de novembre (CA3) ». Proposé : « vers le 21 déc. · TVA de novembre (CA3) ». La même correction vaut pour 075, 082, 083, 088, 098, les synthèses 111 à 184 et 216 (« Préparer la TVA de novembre (échéance vers le 21/12) »). | Correction proposée |
| F3.15 | `F3.15-a-traiter-echeance-vers-le` | Aujourd’hui : « Préparer la TVA de novembre (échéance 21/12) ». Proposé : « Préparer la TVA de novembre (échéance vers le 21/12) ». | Correction proposée |

## Choix par défaut pour les questions ouvertes

Chaque question est dessinée avec la réponse « a » de l’étude, sans que l’éditeur ait encore tranché. Si l’éditeur choisit une autre réponse, l’écran concerné est à refaire.

| Question | Choix dessiné (a) | Où il se voit |
|---|---|---|
| Q3.1 | Aucun geste nouveau : rien n’est dessiné de plus. | aucun écran |
| Q3.2 | Confirmation par la double authentification quand le compte en a une, sinon par le mot de passe : c’est la fenêtre « Confirmez avec la double authentification » du module 2, réutilisée ; les fenêtres N3.x n’ont pas de ligne en plus. | N3.1 à N3.4, N3.8, N3.10 |
| Q3.3 | La lettre du service des impôts est une pièce facultative, jointe à la saisie et lisible dans l’historique. | N3.1, N3.7 |
| Q3.4 | Le message arrive dans le fil du dossier du cabinet, avec une entrée « Pour information ». | E3.13, N3.9 |
| Q3.5 | Tout compte qui ouvre l’espace de la société ouvre la veille ; elle ne montre que les règles des territoires de sa portée. | N3.9, E3.4, E3.5 |
| Q3.6 | Une entrée « Pour information » 30 jours avant l’entrée en vigueur d’une version. | N3.9, E3.8 |
| Q3.7 | Une seule case datée « Micro-entrepreneur ». | E3.1 (micro-entrepreneur), N3.5 |
| Q3.8 | Les versions de règles sont livrées par le code : aucun écran de saisie (N3.12 n’est pas dessiné). | aucun écran |
| Q3.9 | Le champ du taux est masqué quand le territoire fixe le taux ; la fiche garde le taux par défaut du territoire. | E3.6, F3.14 |

Un autre choix de Claude, à confirmer : pour le rythme de la CA3 envoyé à l’e-reporting, « mensuel » donne « Transactions par décade, paiements chaque mois » et « trimestriel » donne « Transactions et paiements chaque mois ».

## Ce qui n’est pas dessiné, et pourquoi

- **N3.12** (saisie des versions de règles) : Q3.8, choix a, les versions sont livrées par le code, donc aucun écran.
- **E3.2** : la fiche fiscale qu’il aurait complétée n’existe pas dans l’écran 100 de la maquette actuelle ; rien à ajouter.
- **E3.7** (premières étapes du propriétaire) : non dessiné. L’écran V1 du module 2 (`images-module-2/V1-premieres-etapes`) existe dans un autre style que les écrans figés de la maquette ; il reste à décider si les cartes « régime », « TGCA » et « fin d’exercice » s’y ajoutent.
- **E3.9** et **E3.14** : déjà complets dans la maquette, rien à ajouter.
- **F3.4** : le mot « magasin » est déjà corrigé dans la maquette actuelle.
- **F3.9** : l’encadré « Écran proposé » est propre à la démonstration (`ecrans.md`) : il est retiré partout, et aucune page ne lui est consacrée.
- La fenêtre de confirmation par mot de passe n’est pas redessinée : c’est celle du module 2.
- Les fenêtres des écrans N3.x sont posées sur l’écran existant figé tel quel, sans les ajouts de E3.1.

## À relire avec attention

- Exemples de lois à venir (loi n° 2026-103, seuil de 25 000 €) : inventés pour l’image, à vérifier avant tout code.
- Dates d’exemple de l’assujetti unique : entrée le 01/01/2029, sortie le 01/01/2030.
- Exercice ouvert en 2026 : les trois scénarios sont dessinés « avant la clôture », au 30/09/2027, avec une note qui le dit.
- Plafonds de la franchise : 93 500 € (ventes), 85 000 € (seuil) ; services 41 250 € et 37 500 € ; proratisés au prorata de 184 jours sur 365 : 47 134,25 € et 42 849,32 € (services 20 835,62 € et 18 678,08 €).
- Taux : TGCA 4 % par défaut, 2 % pour les travaux ; Corse 20 / 13 / 10 / 5,5 / 2,1 / 0,9 / 0 ; DOM 8,5 / 2,1 / 1,75 / 1,05 / 0 ; version 2027.4 en vigueur, 2028.1 programmée au 01/07/2028.

## Contrôles

Chaque image (396) a été capturée à partir de sa page, puis contrôlée : police Inter chargée, aucun appel extérieur, aucun défilement de côté à 390 px, rien de coupé, classes de style toutes définies pour les parties dessinées, contraste du texte d’au moins 4,5 : 1 et des traits d’au moins 3 : 1 dans le mode sombre comme dans le clair (y compris avec `data-theme`), aucun « magasin ». Écarts connus :
- F3.5 : le bouton « Enregistrer » de l’écran existant a un contraste de 3,77 : 1 ; il n’est pas modifié (écran figé).
- Les classes `chips`, `pg-sec-ic` et `db-stk` des écrans existants (E3.11, F3.15 fiche, E3.5 société, E3.8) n’ont aucune règle dans les feuilles de la maquette : elles étaient déjà sans style, rien n’est donc changé à l’aspect.
- `module-1.css` n’est pas joint : ses règles sont déjà dans les feuilles de la maquette intégrées aux pages figées.

## Remise et redessins du 13/12/2026

Décisions de l’éditeur du 13/12/2026 appliquées à ce dossier.

- **F3.15** (« échéance vers le … ») : gardée. Une règle l’exige : `declaration-de-tva.md` (« Échéance ») veut que les rappels et la page TVA disent « vers le JJ », avec la bulle « La date exacte change selon les mois : vérifiez-la dans votre espace professionnel sur impots.gouv.fr. », et « à la date de votre espace professionnel sur impots.gouv.fr » quand la société n’a saisi aucun jour. La source de l’écran cite cette règle.
- **Avant et après** : chaque écran de la page de revue qui touche un écran existant montre « Tel qu’il est » à côté de « Ce que je vais faire » ; chaque ligne « Changé » ou « Refait » cite sa règle, et une différence sans règle est remise comme dans la maquette (« Remis comme dans la maquette »).
- **Images** : seules les deux images de `F3.15-tva-de-la-societe-echeance-vers-le` ont été refaites ; les autres pages n’ont pas changé.

## Textes proposés

330 textes écrits ou repris pour ces écrans, avec les écrans où ils se lisent.

| Texte | Écrans |
|---|---|
| Au plus tôt le 04/12/2027 : le lendemain de votre dernière vente. | `N3.1-regime-de-tva` |
| Réel normal | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Vous facturez la TVA et la déclarez chaque mois ou chaque trimestre. | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Chaque vente porte sa TVA, que PILIQI déclare à votre rythme (formulaire CA3) ; vous récupérez la TVA de vos achats. Le rythme se choisit juste dessous. | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Franchise en base | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence`, `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-jamais`, `N3.5-franchise-en-base-hors-territoire`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession`, `E3.1-parametres-fiscaux-ajouts`, `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte`, `E3.1-parametres-fiscaux-micro-entrepreneur` |
| Vous ne facturez pas de TVA, sous des plafonds de ventes. | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Aucune TVA sur vos ventes, tant que vos ventes de l’année dernière et de cette année restent sous les plafonds. Vos documents portent la mention « TVA non applicable, article L. 233-3 du CIBS ». | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Régime simplifié agricole | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Exploitant agricole : une déclaration par an et des acomptes. | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Réservé aux exploitants agricoles : une déclaration de TVA par an, avec deux acomptes dans l’année. | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Remboursement forfaitaire agricole | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Exploitant agricole sous 46 000 € de recettes : pas de TVA sur vos ventes. | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Vous ne facturez pas de TVA ; l’État vous rembourse un forfait sur vos achats. Réservé aux exploitants dont les recettes restent sous 46 000 €. | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Activité exonérée | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Toutes vos ventes sont exonérées : aucune TVA, chaque ligne avec son motif. | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Pour une société dont toutes les opérations sont exonérées de TVA par la loi (santé, enseignement, assurance…). Chaque vente porte le motif de son exonération. | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Mensuel | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence`, `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date` |
| Trimestriel | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence`, `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date`, `N3.6-tgca-de-saint-martin`, `N3.6-tgca-de-saint-martin-changer` |
| Rythme de la CA3 | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence`, `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date`, `E3.1-parametres-fiscaux-ajouts`, `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte`, `E3.1-parametres-fiscaux-micro-entrepreneur`, `F3.1-parametres-fiscaux-cinq-regimes-et-rythme` |
| Trimestriel tant que votre chiffre d’affaires ne dépasse pas 1 000 000 € l’année dernière et 1 100 000 € cette année ; mensuel au-delà, ou sur option. Sans démarche, le service des impôts applique le trimestriel. | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Date d’effet | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence`, `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date`, `N3.3-option-pour-les-debits-opter`, `N3.3-option-pour-les-debits-renoncer`, `N3.3-option-pour-les-debits-refus`, `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif`, `N3.6-tgca-de-saint-martin-changer` |
| Premier choix | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| J’ai opté pour payer la TVA | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| J’ai dépassé un plafond de la franchise | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Date fixée par le service des impôts | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence`, `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date`, `N3.3-option-pour-les-debits-opter`, `N3.3-option-pour-les-debits-renoncer`, `N3.3-option-pour-les-debits-refus`, `N3.10-assujetti-unique-entree`, `N3.10-assujetti-unique-sortie` |
| Pourquoi ce changement ? | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence`, `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date` |
| Pièce | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Lettre ou accusé du service des impôts | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Facultatif · PDF, JPG ou PNG · gardée dix ans, lisible dans l’historique | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Choisir un fichier | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Régime de TVA | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence` |
| Enregistrer | `N3.1-regime-de-tva`, `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-simplifie-agricole`, `N3.1-regime-de-tva-remboursement-forfaitaire`, `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.1-regime-de-tva-activite-exoneree`, `N3.1-regime-de-tva-refus-date`, `N3.1-regime-de-tva-refus-date-documents`, `N3.1-regime-de-tva-option-pour-la-tva`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.1-regime-de-tva-deja-prevu`, `N3.1-regime-de-tva-concurrence`, `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date`, `N3.5-franchise-en-base-ma-profession`, `N3.6-tgca-de-saint-martin-changer` |
| Plafonds de la franchise | `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-retour-franchise-refuse` |
| Je certifie que mes ventes de l’année dernière et de cette année, faites dans PILIQI et ailleurs, sont sous les plafonds de la franchise. | `N3.1-regime-de-tva-franchise`, `N3.1-regime-de-tva-retour-franchise-refuse`, `N3.5-franchise-en-base-certifier` |
| Avocat, auteur ou artiste-interprète ? | `N3.1-regime-de-tva-franchise` |
| Vos ventes porteront la mention | `N3.1-regime-de-tva-franchise` |
| « TVA non applicable, article L. 233-3 du CIBS » | `N3.1-regime-de-tva-franchise` |
| Ancien article 293 B du CGI, que les factures peuvent encore citer jusqu’au 30/06/2028. | `N3.1-regime-de-tva-franchise` |
| Premier jour d’une période : vous pouvez aussi saisir une autre date. | `N3.1-regime-de-tva-franchise` |
| Une déclaration de TVA par an, et des acomptes : au-delà de 1 000 € d’acompte, PILIQI vous les rappelle. Le rythme mensuel ou trimestriel n’existe pas dans ce régime. | `N3.1-regime-de-tva-simplifie-agricole` |
| La vente sur un marché à place fixe avec du personnel dédié, dans un établissement agencé pour la vente au détail, sous une marque avec de la publicité, ou de biens transformés par des méthodes industrielles, sort de la franchise agricole et est taxable, sauf usage habituel et normal de l’agriculture (article L. 255-16 du CIBS). Si vous faites de telles ventes, choisissez un régime qui les taxe. | `N3.1-regime-de-tva-remboursement-forfaitaire` |
| Déclarez d’abord au moins un motif d’exonération. | `N3.1-regime-de-tva-activite-exoneree-sans-motif` |
| Motifs d’exonération | `N3.1-regime-de-tva-activite-exoneree-sans-motif`, `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif`, `E3.1-parametres-fiscaux-ajouts`, `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte`, `E3.1-parametres-fiscaux-micro-entrepreneur`, `E3.1-parametres-fiscaux-activite-exoneree`, `E3.11-dossier-fiche-fiscalite-reglages-de-la-societe` |
| Motif déclaré | `N3.1-regime-de-tva-activite-exoneree` |
| Exonération de TVA, article L. 213-98 du CIBS | `N3.1-regime-de-tva-activite-exoneree`, `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Depuis le 01/01/2027 | `N3.1-regime-de-tva-activite-exoneree`, `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif`, `N3.6-tgca-de-saint-martin`, `N3.6-tgca-de-saint-martin-changer`, `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte`, `E3.1-parametres-fiscaux-micro-entrepreneur`, `E3.1-parametres-fiscaux-activite-exoneree`, `E3.3-la-societe-depuis-debits-type-et-activite`, `E3.3-la-societe-saint-martin-tgca` |
| Vos achats de services à l’étranger restent soumis à la TVA, que vous déclarez vous-même : PILIQI ne fait pas cette déclaration. | `N3.1-regime-de-tva-activite-exoneree`, `E3.1-parametres-fiscaux-activite-exoneree` |
| Cette date toucherait une déclaration déjà déposée : PILIQI ne refait jamais une déclaration déposée. Choisissez le 01/10/2027 ou une date plus tardive. | `N3.1-regime-de-tva-refus-date` |
| Cette date toucherait des documents déjà émis : choisissez le 04/12/2027 ou une date plus tardive. | `N3.1-regime-de-tva-refus-date-documents` |
| Votre option vous engage jusqu’au 31/12/2028 : vous ne pourrez pas revenir à la franchise avant. Sans dénonciation au service des impôts, elle se renouvelle pour deux ans. | `N3.1-regime-de-tva-option-pour-la-tva` |
| Premier jour du mois où l’option a été déclarée au service des impôts. | `N3.1-regime-de-tva-option-pour-la-tva` |
| Votre option pour payer la TVA vous engage jusqu’au 31/12/2028. | `N3.1-regime-de-tva-retour-franchise-refuse` |
| Un changement est déjà prévu le 01/01/2028 : corrigez-le dans l’historique. | `N3.1-regime-de-tva-deja-prevu` |
| Ouvrir l’historique | `N3.1-regime-de-tva-deja-prevu` |
| Ce réglage vient d’être changé par une autre personne : rechargez la page. | `N3.1-regime-de-tva-concurrence` |
| Premier jour d’un trimestre civil, au plus tôt le 01/01/2028. | `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-retour-trimestriel` |
| Option pour la déclaration mensuelle | `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date` |
| Seuil dépassé en novembre 2027 | `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date` |
| Retour au trimestriel | `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date` |
| Jour habituel de dépôt | `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date` |
| Le jour lu dans votre espace professionnel : PILIQI dira « vers le … » et vous demandera de le vérifier. | `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date` |
| La date exacte change selon les mois : vérifiez-la dans votre espace professionnel sur impots.gouv.fr. | `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date`, `F3.15-dossier-fiche-echeance-vers-le` |
| E-reporting : | `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-retour-trimestriel`, `N3.2-rythme-de-la-ca3-refus-date` |
| Transactions par décade, paiements chaque mois | `N3.2-rythme-de-la-ca3-option-mensuel`, `N3.2-rythme-de-la-ca3-passage-d-office`, `N3.2-rythme-de-la-ca3-refus-date` |
| Le chiffre d’affaires de la société a dépassé en novembre le seuil de la déclaration trimestrielle : la TVA se déclare chaque mois dès novembre. Votre première déclaration mensuelle reprend toutes les opérations depuis le 01/10/2027. PILIQI ne voit ni vos acquisitions taxables ni vos ventes faites ailleurs. | `N3.2-rythme-de-la-ca3-passage-d-office`, `E3.8-a-faire-regimes-et-exercice` |
| Premier jour du mois du dépassement. | `N3.2-rythme-de-la-ca3-passage-d-office` |
| Passer au mensuel | `N3.2-rythme-de-la-ca3-passage-d-office`, `E3.8-a-faire-regimes-et-exercice` |
| Vos ventes de l’année dernière sont restées sous 1 000 000 € : vous pouvez demander à revenir à la déclaration trimestrielle. | `N3.2-rythme-de-la-ca3-retour-trimestriel` |
| Transactions et paiements chaque mois | `N3.2-rythme-de-la-ca3-retour-trimestriel` |
| L’option pour la déclaration mensuelle prend effet le premier jour d’un trimestre civil, au plus tôt le 01/01/2028. | `N3.2-rythme-de-la-ca3-refus-date` |
| Premier jour d’un mois, au plus tôt le 01/01/2028. | `N3.3-option-pour-les-debits-opter`, `N3.6-tgca-de-saint-martin-changer` |
| Pour vos prestations de services, la TVA sera due à la facture, et non plus à l’encaissement. | `N3.3-option-pour-les-debits-opter`, `N3.3-option-pour-les-debits-refus` |
| Mention imprimée | `N3.3-option-pour-les-debits-opter`, `N3.3-option-pour-les-debits-renoncer`, `N3.3-option-pour-les-debits-refus` |
| Option pour le paiement de la taxe d’après les débits | `N3.3-option-pour-les-debits-opter`, `N3.3-option-pour-les-debits-renoncer`, `N3.3-option-pour-les-debits-refus` |
| Elle figure sur vos factures tant que l’option dure. | `N3.3-option-pour-les-debits-opter`, `N3.3-option-pour-les-debits-renoncer`, `N3.3-option-pour-les-debits-refus` |
| L’option vaut pour tous les services de tous vos établissements. | `N3.3-option-pour-les-debits-opter`, `N3.3-option-pour-les-debits-renoncer`, `N3.3-option-pour-les-debits-refus` |
| Option pour les débits | `N3.3-option-pour-les-debits-opter`, `N3.3-option-pour-les-debits-renoncer`, `N3.3-option-pour-les-debits-refus`, `E3.3-la-societe-depuis-debits-type-et-activite`, `E3.3-la-societe-saint-martin-tgca`, `E3.11-dossier-fiche-fiscalite-reglages-de-la-societe` |
| Opter | `N3.3-option-pour-les-debits-opter`, `N3.3-option-pour-les-debits-refus` |
| Option en vigueur depuis le 01/07/2027. Renonciation : premier jour d’un mois, au plus tôt le 01/01/2028. | `N3.3-option-pour-les-debits-renoncer` |
| Pour vos prestations de services, la TVA sera de nouveau due à l’encaissement. | `N3.3-option-pour-les-debits-renoncer` |
| Renoncer à l’option | `N3.3-option-pour-les-debits-renoncer` |
| L’option pour les débits prend effet le premier jour d’un mois, au plus tôt le 01/01/2028. | `N3.3-option-pour-les-debits-refus` |
| Soins à finalité thérapeutique des professions de santé | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Vos motifs | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Prothèses dentaires | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Exonération de TVA, article L. 213-100 du CIBS | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Dentistes et prothésistes dentaires. | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Enseignement scolaire, supérieur et organismes listés | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Exonération de TVA, articles L. 213-87 à L. 213-89 du CIBS | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Établissements d’enseignement et organismes que la loi liste. | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Location d’un logement, hors hébergement | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Exonération de TVA, article L. 231-21 du CIBS | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Location nue ou meublée d’un logement à usage d’habitation. | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Ajouter un motif | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Fermer | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif`, `N3.6-tgca-de-saint-martin`, `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus`, `N3.11-documents-a-verifier-franchise`, `N3.11-documents-a-verifier-loi-retroactive`, `N3.11-documents-a-verifier-assujetti-unique` |
| Déclarer | `N3.4-motifs-d-exoneration`, `N3.4-motifs-d-exoneration-societe-mixte`, `N3.4-motifs-d-exoneration-vide`, `N3.4-motifs-d-exoneration-retrait-refuse`, `N3.4-motifs-d-exoneration-dernier-motif` |
| Société mixte : vos achats seront déduits selon un prorata. | `N3.4-motifs-d-exoneration-societe-mixte` |
| Voir la page TVA | `N3.4-motifs-d-exoneration-societe-mixte` |
| Aucun motif déclaré pour l’instant. | `N3.4-motifs-d-exoneration-vide` |
| Santé, ostéopathes, chiropracteurs, psychologues, psychothérapeutes et psychanalystes. | `N3.4-motifs-d-exoneration-vide` |
| Ce motif est sur des documents émis jusqu’au 03/12/2027 : retirez-le à partir du 04/12/2027. | `N3.4-motifs-d-exoneration-retrait-refuse` |
| Depuis le 01/07/2027 | `N3.4-motifs-d-exoneration-retrait-refuse` |
| Votre régime demande au moins un motif : changez d’abord de régime. | `N3.4-motifs-d-exoneration-dernier-motif` |
| Toutes vos ventes | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| Comptent : vos ventes taxables, la restauration sur place et l’hébergement avec les biens, les exports et les livraisons dans l’Union. Ne comptent pas : les services à un professionnel établi hors de France, les débours, la taxe de séjour et les dépôts de garantie. PILIQI ne voit pas vos ventes faites ailleurs : certifiez-les ci-dessous. | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| Tous vos établissements, TVA non comprise | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| Cette année | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| sur | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| L’année dernière | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| Vos services | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| Comptent : vos prestations de services taxables. Ne comptent pas : les services à un professionnel établi hors de France, les débours, la taxe de séjour. PILIQI ne voit pas vos ventes faites ailleurs. | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| Prestations de services seulement | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| Vos déclarations | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| Ventes faites ailleurs certifiées sous les plafonds | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| Le 02/01/2027 · N. Lebrun | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| Le 01/07/2027 · N. Lebrun | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| Certifier mes ventes faites ailleurs | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-certifier` |
| Signaler un dépassement | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente` |
| Ma profession | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-ma-profession` |
| Vos plafonds, ce que vous avez déclaré, et ce que PILIQI ne voit pas. | `N3.5-franchise-en-base`, `N3.5-franchise-en-base-annee-de-debut`, `N3.5-franchise-en-base-profession`, `N3.5-franchise-en-base-finie`, `N3.5-franchise-en-base-jamais`, `N3.5-franchise-en-base-hors-territoire`, `N3.5-franchise-en-base-certifier`, `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente`, `N3.5-franchise-en-base-ma-profession` |
| Proratisé : 184 jours | `N3.5-franchise-en-base-annee-de-debut` |
| Vos opérations de métier | `N3.5-franchise-en-base-profession` |
| Avocat · plafonds de l’article L. 233-10 | `N3.5-franchise-en-base-profession` |
| Vos autres opérations | `N3.5-franchise-en-base-profession` |
| Avocat · plafonds de l’article L. 233-11 | `N3.5-franchise-en-base-profession` |
| Profession déclarée : avocat | `N3.5-franchise-en-base-profession` |
| La franchise a pris fin le 18/11/2027. | `N3.5-franchise-en-base-finie` |
| Choisir le régime de TVA | `N3.5-franchise-en-base-finie` |
| Plafond de l’année en cours dépassé le 18/11/2027 | `N3.5-franchise-en-base-finie` |
| Déclaré le 20/11/2027 · N. Lebrun | `N3.5-franchise-en-base-finie` |
| Votre société n’est pas en franchise en base. | `N3.5-franchise-en-base-jamais` |
| Voir l’historique des réglages | `N3.5-franchise-en-base-jamais` |
| Vos établissements sont hors des territoires de la TVA : la franchise ne vous concerne pas. | `N3.5-franchise-en-base-hors-territoire` |
| Certification datée du | `N3.5-franchise-en-base-certifier` |
| Certifier | `N3.5-franchise-en-base-certifier` |
| Un plafond de l’année en cours a été dépassé le | `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente` |
| Une date de l’année en cours, au plus tard aujourd’hui. | `N3.5-franchise-en-base-signaler-annee-en-cours` |
| Date du dépassement | `N3.5-franchise-en-base-signaler-annee-en-cours` |
| L’année 2026 a fini au-delà du plafond de l’année précédente | `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente` |
| Dès la déclaration, toute vente en franchise est refusée. Vous choisirez ensuite votre régime de TVA, avec effet à la date du dépassement. | `N3.5-franchise-en-base-signaler-annee-en-cours` |
| Signaler | `N3.5-franchise-en-base-signaler-annee-en-cours`, `N3.5-franchise-en-base-signaler-annee-precedente` |
| La franchise a cessé le | `N3.5-franchise-en-base-signaler-annee-precedente` |
| Dès la déclaration, toute vente en franchise est refusée. Vous choisirez ensuite votre régime de TVA, avec effet au 01/01/2027. | `N3.5-franchise-en-base-signaler-annee-precedente` |
| Aucune de ces professions | `N3.5-franchise-en-base-ma-profession` |
| Avocat | `N3.5-franchise-en-base-ma-profession` |
| Auteur d’œuvres de l’esprit | `N3.5-franchise-en-base-ma-profession` |
| Artiste-interprète | `N3.5-franchise-en-base-ma-profession` |
| Plafonds de ces professions : 50 000 € et 55 000 € pour le métier, 35 000 € et 38 500 € pour les autres opérations. | `N3.5-franchise-en-base-ma-profession` |
| Numéro d’identification TGCA | `N3.6-tgca-de-saint-martin`, `N3.6-tgca-de-saint-martin-changer`, `E3.3-la-societe-saint-martin-tgca` |
| Changer | `N3.6-tgca-de-saint-martin`, `N3.6-tgca-de-saint-martin-changer`, `E3.1-parametres-fiscaux-ajouts`, `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte`, `E3.1-parametres-fiscaux-micro-entrepreneur`, `E3.1-parametres-fiscaux-activite-exoneree` |
| À l’encaissement | `N3.6-tgca-de-saint-martin`, `N3.6-tgca-de-saint-martin-changer` |
| Exigibilité | `N3.6-tgca-de-saint-martin`, `N3.6-tgca-de-saint-martin-changer` |
| Permis quand la TGCA de l’année est inférieure à 2 000 €. | `N3.6-tgca-de-saint-martin` |
| État de la TGCA | `N3.6-tgca-de-saint-martin`, `N3.6-tgca-de-saint-martin-changer` |
| TGCA de Saint-Martin | `N3.6-tgca-de-saint-martin`, `N3.6-tgca-de-saint-martin-changer`, `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte` |
| D’après les débits, sur option, à partir du premier jour du mois qui suit | `N3.6-tgca-de-saint-martin-changer` |
| Historique des réglages fiscaux | `N3.7-historique-des-reglages-fiscaux`, `N3.7-historique-des-reglages-fiscaux-vide`, `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus` |
| Ce qui a été réglé, quand, et par qui. Une ligne ne s’efface jamais. | `N3.7-historique-des-reglages-fiscaux`, `N3.7-historique-des-reglages-fiscaux-vide`, `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus` |
| Un réglage se change toujours par une nouvelle ligne, avec sa date d’effet. Une saisie faite par erreur s’annule tant qu’aucun document ni aucune déclaration ne l’a lue. | `N3.7-historique-des-reglages-fiscaux`, `N3.7-historique-des-reglages-fiscaux-vide`, `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus` |
| Tout | `N3.7-historique-des-reglages-fiscaux`, `N3.7-historique-des-reglages-fiscaux-vide`, `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus`, `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Régime | `N3.7-historique-des-reglages-fiscaux`, `N3.7-historique-des-reglages-fiscaux-vide`, `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus` |
| Rythme | `N3.7-historique-des-reglages-fiscaux`, `N3.7-historique-des-reglages-fiscaux-vide`, `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus` |
| Débits | `N3.7-historique-des-reglages-fiscaux`, `N3.7-historique-des-reglages-fiscaux-vide`, `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus` |
| Motifs | `N3.7-historique-des-reglages-fiscaux`, `N3.7-historique-des-reglages-fiscaux-vide`, `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus` |
| Franchise | `N3.7-historique-des-reglages-fiscaux`, `N3.7-historique-des-reglages-fiscaux-vide`, `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus` |
| TGCA | `N3.7-historique-des-reglages-fiscaux`, `N3.7-historique-des-reglages-fiscaux-vide`, `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus`, `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Exercice | `N3.7-historique-des-reglages-fiscaux`, `N3.7-historique-des-reglages-fiscaux-vide`, `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus` |
| Assujetti unique | `N3.7-historique-des-reglages-fiscaux`, `N3.7-historique-des-reglages-fiscaux-vide`, `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus` |
| Aucun réglage fiscal enregistré pour l’instant. | `N3.7-historique-des-reglages-fiscaux-vide` |
| Motif | `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus` |
| Obligatoire : il s’inscrit dans l’historique et au journal d’audit. | `N3.7-historique-des-reglages-fiscaux-corriger` |
| Corriger une saisie | `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus` |
| Annuler cette saisie | `N3.7-historique-des-reglages-fiscaux-corriger`, `N3.7-historique-des-reglages-fiscaux-refus` |
| Ce réglage a déjà servi à des documents émis : il ne s’annule plus. Ajoutez un nouveau réglage, avec sa date d’effet. | `N3.7-historique-des-reglages-fiscaux-refus` |
| Proposée d’après votre mois de fin d’exercice : décembre. | `N3.8-fin-de-l-exercice-en-cours` |
| Votre exercice en cours finit le | `N3.8-fin-de-l-exercice-en-cours`, `N3.8-fin-de-l-exercice-en-cours-premier-exercice`, `N3.8-fin-de-l-exercice-en-cours-quatre-dates` |
| Elle fixe votre première déclaration de TVA. Seule la procédure de l’éditeur la change ensuite, pour un exercice raccourci. | `N3.8-fin-de-l-exercice-en-cours` |
| Fin de l’exercice en cours | `N3.8-fin-de-l-exercice-en-cours`, `N3.8-fin-de-l-exercice-en-cours-premier-exercice`, `N3.8-fin-de-l-exercice-en-cours-quatre-dates`, `E3.11-dossier-fiche-fiscalite-reglages-de-la-societe` |
| Confirmer | `N3.8-fin-de-l-exercice-en-cours`, `N3.8-fin-de-l-exercice-en-cours-premier-exercice`, `N3.8-fin-de-l-exercice-en-cours-quatre-dates`, `E3.8-a-faire-regimes-et-exercice` |
| Un premier exercice dépasse rarement cette date : vérifiez vos statuts. | `N3.8-fin-de-l-exercice-en-cours-premier-exercice` |
| Votre société reste au régime simplifié jusqu’à cette clôture. Quatre dates à retenir : | `N3.8-fin-de-l-exercice-en-cours-quatre-dates` |
| la dernière déclaration annuelle (CA12E), à déposer dans les 3 mois de la clôture, soit au plus tard le 30/12/2027 ; | `N3.8-fin-de-l-exercice-en-cours-quatre-dates` |
| la première CA3, au titre du trimestre qui suit la clôture, du 01/10/2027 au 31/12/2027 ; | `N3.8-fin-de-l-exercice-en-cours-quatre-dates` |
| l’acompte de juillet 2027, dû seulement si la TVA exigible de l’exercice précédent dépasse 1 000 € ; | `N3.8-fin-de-l-exercice-en-cours-quatre-dates` |
| aucun acompte en décembre 2027. | `N3.8-fin-de-l-exercice-en-cours-quatre-dates` |
| Mention de franchise en base | `N3.9-veille-et-mises-a-jour` |
| Article L. 233-3 du CIBS | `N3.9-veille-et-mises-a-jour` |
| TVA non applicable, article L. 233-3 du CIBS (ancien art. 293 B du CGI) | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| TVA non applicable, article L. 233-3 du CIBS | `N3.9-veille-et-mises-a-jour` |
| À venir | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `E3.4-veille-du-cabinet-versions` |
| En vigueur le 01/07/2028 · publiée le 15/11/2027 | `N3.9-veille-et-mises-a-jour` |
| Taux normal | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| 20 % | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Ventes de biens et de services | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Taux intermédiaire | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| 10 % | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Restauration, hébergement | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Taux réduit | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| 5,5 % | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Alimentation | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Taux particulier | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| 2,1 % | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Médicaments remboursables | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Taux | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Valeur | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Pour | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Franchise en base : | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| et | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| (services : 41 250,00 € et 37 500,00 €) | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Mention de franchise : | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Ce qui vaut pour votre société | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Taux et seuils de la métropole | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Publiée le 20/11/2027 · en vigueur le 01/12/2027 | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Arrêté du 15/11/2027 | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Fin du régime simplifié d’imposition | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Publiée le 20/12/2026 · en vigueur le 01/01/2027 | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Loi n° 2025-127 du 14/02/2025, art. 38 | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Loi publiée après sa date d’effet : rétroactive | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Publiée le 19/02/2026 · en vigueur le 01/01/2026 | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive`, `E3.4-veille-du-cabinet-versions`, `E3.4-veille-du-cabinet-aucune-version-a-venir` |
| Loi n° 2026-103 du 19/02/2026 (mesure à relire) | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Seuil unique de franchise de 25 000 € | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Publiée le 14/02/2025 · prévue le 01/03/2025 | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive`, `E3.4-veille-du-cabinet-versions`, `E3.4-veille-du-cabinet-aucune-version-a-venir` |
| Loi n° 2025-127, art. 31 ; supprimé par la loi n° 2025-1044 du 03/11/2025 | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Journal des versions | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Veille et mises à jour | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Les règles fiscales de PILIQI et ce qui change. | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Chaque changement s’applique de lui-même à sa date. Un document déjà émis ne se recalcule jamais. | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Règles fiscales 2027.4 · en vigueur depuis le 01/12/2027 | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| TVA | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive`, `E3.6-taux-guyane-sans-champ` |
| Seuils | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Mentions | `N3.9-veille-et-mises-a-jour`, `N3.9-veille-et-mises-a-jour-sans-version-a-venir`, `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Aucune version à venir. | `N3.9-veille-et-mises-a-jour-sans-version-a-venir` |
| La loi du 19/02/2026 a changé le taux de certains services de gestion des déchets à 5,5 % à partir du 01/01/2026. 3 documents émis avant sa publication portent l’ancienne valeur. Vérifiez-les avec votre comptable. | `N3.9-veille-et-mises-a-jour-loi-retroactive` |
| Voir la liste | `N3.9-veille-et-mises-a-jour-loi-retroactive`, `E3.8-a-faire-franchise-documents-et-versions` |
| Premier jour de l’année : la loi fixe l’entrée au 1er janvier. | `N3.10-assujetti-unique-entree` |
| Entrée dans un assujetti unique le | `N3.10-assujetti-unique-entree` |
| À partir de cette date, PILIQI refuse toute vente, facture, avoir, encaissement et devis numéroté de la société. | `N3.10-assujetti-unique-entree` |
| Entrée dans un assujetti unique | `N3.10-assujetti-unique-entree` |
| Enregistrer l’entrée | `N3.10-assujetti-unique-entree` |
| La date de sortie. | `N3.10-assujetti-unique-sortie` |
| Sortie le | `N3.10-assujetti-unique-sortie` |
| À partir de cette date, les ventes de la société reprennent, avec les autres contrôles de PILIQI. | `N3.10-assujetti-unique-sortie` |
| Sortie d’un assujetti unique | `N3.10-assujetti-unique-sortie` |
| Enregistrer la sortie | `N3.10-assujetti-unique-sortie` |
| 4 documents ont été émis en franchise après la fin de la franchise, le 18/11/2027. Vérifiez-les avec votre comptable. | `N3.11-documents-a-verifier-franchise`, `E3.8-a-faire-franchise-documents-et-versions` |
| Rien n’a été recalculé. | `N3.11-documents-a-verifier-franchise`, `N3.11-documents-a-verifier-loi-retroactive`, `N3.11-documents-a-verifier-assujetti-unique` |
| Rien n’a été recalculé. Un avoir et une nouvelle facture corrigent un document, si votre comptable le juge utile. | `N3.11-documents-a-verifier-franchise`, `N3.11-documents-a-verifier-loi-retroactive`, `N3.11-documents-a-verifier-assujetti-unique` |
| Documents à vérifier | `N3.11-documents-a-verifier-franchise`, `N3.11-documents-a-verifier-loi-retroactive`, `N3.11-documents-a-verifier-assujetti-unique` |
| C’est vérifié | `N3.11-documents-a-verifier-franchise`, `N3.11-documents-a-verifier-loi-retroactive`, `N3.11-documents-a-verifier-assujetti-unique`, `E3.8-a-faire-franchise-documents-et-versions` |
| La loi du 19/02/2026 a changé le taux de certains services de gestion des déchets à 5,5 % à partir du 01/01/2026. 3 documents émis avant sa publication portent l’ancienne valeur. | `N3.11-documents-a-verifier-loi-retroactive` |
| La société est entrée dans un assujetti unique le 01/01/2027 ; 2 documents ont été émis depuis cette date. Vérifiez-les avec votre comptable. | `N3.11-documents-a-verifier-assujetti-unique` |
| Depuis le 01/01/2027 · À venir : réel normal mensuel le 01/01/2028 | `E3.1-parametres-fiscaux-ajouts` |
| Depuis le 01/01/2027 · À venir : mensuel le 01/01/2028 | `E3.1-parametres-fiscaux-ajouts` |
| Changer le rythme | `E3.1-parametres-fiscaux-ajouts`, `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte`, `E3.1-parametres-fiscaux-micro-entrepreneur` |
| Option depuis le 01/07/2027 · l’option se change par une fenêtre datée | `E3.1-parametres-fiscaux-ajouts`, `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte`, `E3.1-parametres-fiscaux-micro-entrepreneur` |
| Fin de l’exercice en cours : | `E3.1-parametres-fiscaux-ajouts`, `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte`, `E3.1-parametres-fiscaux-micro-entrepreneur` |
| Seul un changement légal de la date de clôture, sur procès-verbal, le modifie, par la procédure de l’éditeur. | `E3.1-parametres-fiscaux-ajouts`, `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte`, `E3.1-parametres-fiscaux-micro-entrepreneur` |
| Confirmer la date | `E3.1-parametres-fiscaux-ajouts`, `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte`, `E3.1-parametres-fiscaux-micro-entrepreneur` |
| Aucune entrée enregistrée · la date d’entrée se saisit dans une fenêtre | `E3.1-parametres-fiscaux-ajouts`, `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte`, `E3.1-parametres-fiscaux-micro-entrepreneur` |
| Historique des réglages | `E3.1-parametres-fiscaux-ajouts`, `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte`, `E3.1-parametres-fiscaux-micro-entrepreneur` |
| Prorata de déduction | `E3.1-parametres-fiscaux-saint-martin-et-societe-mixte` |
| Micro-entrepreneur | `E3.1-parametres-fiscaux-micro-entrepreneur` |
| Ouvre le livre des recettes et le registre des achats. Case datée, proposée à une entreprise individuelle. | `E3.1-parametres-fiscaux-micro-entrepreneur` |
| Le régime de TVA de la société n’est pas encore choisi. | `E3.1-parametres-fiscaux-regime-non-choisi` |
| Choisir le régime de TVA de la société | `E3.1-parametres-fiscaux-regime-non-choisi`, `E3.8-a-faire-regimes-et-exercice`, `E3.8-tableau-de-bord-etablissement-regime-non-choisi` |
| Tant qu’il n’est pas choisi, aucun de vos établissements d’un territoire de la TVA ne peut vendre. | `E3.1-parametres-fiscaux-regime-non-choisi`, `E3.8-a-faire-regimes-et-exercice` |
| Aucun de vos établissements n’est dans un territoire de la TVA : vous n’avez pas de régime de TVA à choisir. Vos factures portent : TVA non applicable, article L. 211-7 du CIBS. | `E3.1-parametres-fiscaux-hors-territoire-tva` |
| Vos réglages se font dès maintenant ; vos ventes attendent la validation de la société. | `E3.1-parametres-fiscaux-societe-non-validee` |
| En lecture seule : le propriétaire de la société, ou un administrateur qu’il y autorise, change ces réglages. | `E3.1-parametres-fiscaux-lecture-seule` |
| Cette page n’est pas ouverte à votre compte. | `E3.1-parametres-fiscaux-page-fermee` |
| Votre exercice ouvert en 2026 se clôt le 30/09/2027 : vous restez au régime simplifié jusqu’à cette clôture. Dernière CA12E dans les 3 mois de la clôture, au plus tard le 30/12/2027 ; première CA3 au titre du trimestre du 01/10/2027 au 31/12/2027 ; acompte de juillet 2027 dû seulement si la TVA exigible de l’exercice précédent dépasse 1 000 € ; aucun acompte en décembre 2027. | `E3.1-parametres-fiscaux-exercice-2026-simplifie` |
| Motif déclaré : Exonération de TVA, article L. 213-98 du CIBS. | `E3.1-parametres-fiscaux-activite-exoneree` |
| Option depuis le 01/07/2027 : la mention « Option pour le paiement de la taxe d’après les débits » s’imprime sur vos factures | `E3.3-la-societe-depuis-debits-type-et-activite`, `E3.3-la-societe-saint-martin-tgca` |
| Entreprise | `E3.3-la-societe-depuis-debits-type-et-activite`, `E3.3-la-societe-saint-martin-tgca` |
| Type de société | `E3.3-la-societe-depuis-debits-type-et-activite`, `E3.3-la-societe-saint-martin-tgca` |
| 95.10Y · Réparation et entretien d’ordinateurs et d’équipements de communication | `E3.3-la-societe-depuis-debits-type-et-activite`, `E3.3-la-societe-saint-martin-tgca` |
| Code d’activité de l’établissement | `E3.3-la-societe-depuis-debits-type-et-activite`, `E3.3-la-societe-saint-martin-tgca` |
| Revente d’articles · Objets d’occasion | `E3.3-la-societe-depuis-debits-type-et-activite`, `E3.3-la-societe-saint-martin-tgca` |
| Activités cochées | `E3.3-la-societe-depuis-debits-type-et-activite`, `E3.3-la-societe-saint-martin-tgca` |
| TVA non applicable, article L. 211-7 du CIBS | `E3.3-la-societe-guyane-sans-regime` |
| Version 2028.1 programmée | `E3.4-veille-du-cabinet-versions` |
| Publiée le 15/11/2027 · en vigueur le 01/07/2028 : mention de franchise en base écrite seulement avec l’article du CIBS. | `E3.4-veille-du-cabinet-versions` |
| Publiée le 15/11/2027 · en vigueur le 01/07/2028 | `E3.4-veille-du-cabinet-versions` |
| Mention de franchise : article L. 233-3 du CIBS seul, sans l’ancien article du CGI | `E3.4-veille-du-cabinet-versions` |
| En vigueur | `E3.4-veille-du-cabinet-versions`, `E3.4-veille-du-cabinet-aucune-version-a-venir` |
| Annulée | `E3.4-veille-du-cabinet-versions`, `E3.4-veille-du-cabinet-aucune-version-a-venir` |
| Seuil unique de franchise de 25 000 € : annulé avant sa date par la loi n° 2025-1044 du 03/11/2025 | `E3.4-veille-du-cabinet-versions`, `E3.4-veille-du-cabinet-aucune-version-a-venir` |
| Rétroactive | `E3.4-veille-du-cabinet-versions`, `E3.4-veille-du-cabinet-aucune-version-a-venir` |
| Loi publiée après sa date d’effet : les documents émis avant sa publication gardent l’ancienne valeur ; ceux émis entre les deux dates sont listés pour vérification dans les seuls dossiers où vous avez un rôle. | `E3.4-veille-du-cabinet-versions`, `E3.4-veille-du-cabinet-aucune-version-a-venir` |
| Voir les documents à vérifier | `E3.4-veille-du-cabinet-versions`, `E3.4-veille-du-cabinet-aucune-version-a-venir` |
| Aucune version à venir | `E3.4-veille-du-cabinet-aucune-version-a-venir` |
| Aucune version n’est programmée. Les règles en vigueur sont celles du journal ci-dessous. | `E3.4-veille-du-cabinet-aucune-version-a-venir` |
| Taux de la Corse : 20 %, 13 % (produits pétroliers), 10 %, 5,5 %, 2,1 %, 0,9 % et 0 %. 0 % seulement avec son fondement : le taux nul de la liste, ou un motif d’exonération. | `E3.6-taux-corse` |
| Taux de la TGCA de Saint-Martin : 4 % par défaut ; 2 % seulement pour des travaux qui accroissent le parc de logements abordables, avec la qualification du logement. | `E3.6-taux-saint-martin` |
| TVA non applicable, article L. 211-7 du CIBS : aucun taux à choisir dans ce territoire. | `E3.6-taux-guyane-sans-champ` |
| Aucune TVA ne s’affiche : la société est en franchise en base. La fiche garde, sans le montrer, le taux par défaut du territoire (20 %) ; si la société passe à un régime avec TVA, le champ revient et l’« À faire » demande de vérifier ce taux. | `E3.6-taux-societe-sans-tva` |
| 10 % jusqu’au 31/12/2028 | `E3.6-taux-a-une-date` |
| Exemple : un taux qui change à une date déjà publiée garde sa date de fin dans la liste, qui se met à jour d’elle-même. | `E3.6-taux-a-une-date` |
| Choisir | `E3.8-a-faire-regimes-et-exercice` |
| Saisir | `E3.8-a-faire-regimes-et-exercice` |
| Saisir le numéro d’identification TGCA de la société | `E3.8-a-faire-regimes-et-exercice` |
| Requis avant la première vente d’un établissement de Saint-Martin. | `E3.8-a-faire-regimes-et-exercice` |
| Confirmez la date de fin de votre exercice en cours : elle fixe votre première déclaration de TVA. | `E3.8-a-faire-regimes-et-exercice` |
| Jusqu’au 30/11/2027. | `E3.8-a-faire-regimes-et-exercice` |
| Les ventes de la société ont atteint cette année le plafond de la franchise de l’année précédente. Si l’année finit au-delà, la franchise cessera le 1er janvier : vous choisirez alors votre régime de TVA. | `E3.8-a-faire-franchise-documents-et-versions` |
| Choisir le régime | `E3.8-a-faire-franchise-documents-et-versions` |
| La franchise en base a pris fin le 01/01/2027 : les ventes de l’année dernière ont dépassé son plafond. Choisissez le régime de TVA, avec effet à cette date. | `E3.8-a-faire-franchise-documents-et-versions` |
| Voir ce qui change | `E3.8-a-faire-franchise-documents-et-versions` |
| Le 01/07/2028, les règles fiscales 2028.1 changent la mention de franchise en base. | `E3.8-a-faire-franchise-documents-et-versions` |
| Seul le propriétaire ou l’administrateur autorisé le choisit : demandez-le-lui. Les ventes de cet établissement attendent. | `E3.8-tableau-de-bord-etablissement-regime-non-choisi` |
| La société est en franchise en base : aucune TVA ne s’affiche, ni carte, ni tableau, ni zéro. | `E3.10-tva-societe-sans-tva` |
| Votre société reste au régime simplifié jusqu’à la clôture de son exercice, le 30/09/2027. Jusqu’à cette date, la TVA de chaque mois est donnée à titre d’information, sans déclaration à remplir. Quatre dates : dernière CA12E au plus tard le 30/12/2027 ; première CA3 du 01/10/2027 au 31/12/2027 ; acompte de juillet 2027 dû si la TVA exigible de l’exercice précédent dépasse 1 000 € ; aucun acompte en décembre 2027. | `E3.10-tva-societe-simplifie-jusqu-a-la-cloture` |
| Échéance : à la date de votre espace professionnel sur impots.gouv.fr. Saisissez votre jour habituel de dépôt dans le rythme de la CA3 pour que PILIQI dise « vers le … ». | `E3.10-tva-societe-jour-de-depot-non-saisi` |
| Règles appliquées | `E3.10-tva-societe-jour-de-depot-non-saisi` |
| CA3 trimestrielle, depuis le 01/01/2027 | `E3.10-tva-societe-jour-de-depot-non-saisi` |
| Option pour les débits, depuis le 01/07/2027 | `E3.10-tva-societe-jour-de-depot-non-saisi` |
| Règles fiscales 2027.4, en vigueur depuis le 01/12/2027 | `E3.10-tva-societe-jour-de-depot-non-saisi` |
| Régime de TVA de la société | `E3.11-dossier-fiche-fiscalite-reglages-de-la-societe` |
| Réel normal, mensuel · depuis le 01/01/2027 | `E3.11-dossier-fiche-fiscalite-reglages-de-la-societe` |
| Option depuis le 01/07/2027 | `E3.11-dossier-fiche-fiscalite-reglages-de-la-societe` |
| Aucun | `E3.11-dossier-fiche-fiscalite-reglages-de-la-societe` |
| Numéro TGCA | `E3.11-dossier-fiche-fiscalite-reglages-de-la-societe` |
| 97 000 0123 456 · établissement de Saint-Martin | `E3.11-dossier-fiche-fiscalite-reglages-de-la-societe` |
| 31/12/2027 | `E3.11-dossier-fiche-fiscalite-reglages-de-la-societe` |
| En clair | `E3.12-declarations-cabinet-exercice-2026` |
| Pour une société restée au régime simplifié jusqu’à la clôture de son exercice ouvert en 2026 : dernière CA12E dans les 3 mois de la clôture, première CA3 au titre du premier mois ou trimestre qui suit, acompte de juillet 2027 seulement si la TVA exigible de l’exercice précédent dépasse 1 000 €, aucun acompte en décembre 2027. | `E3.12-declarations-cabinet-exercice-2026` |
| Sans jour de dépôt saisi : à la date de votre espace professionnel sur impots.gouv.fr | `E3.13-echeancier-sans-jour-de-depot` |
| Pour information | `E3.13-a-traiter-changement-de-reglage-fiscal` |
| Régime de TVA : réel normal, mensuel, à partir du 01/04/2027, enregistré par N. Lebrun le 02/12/2027 | `E3.13-a-traiter-changement-de-reglage-fiscal` |
| Au réel normal seulement, sans valeur par défaut. | `F3.1-parametres-fiscaux-cinq-regimes-et-rythme` |

## Balayage des données du 14/12/2026

- Données fixes · code d’activité 47.29Z · Autres commerces de détail alimentaires en etablissement spécialisé → 47.27H · Commerce de détail spécialisé d’autres produits d’épicerie et d’autres produits alimentaires n.c.a. (2 pages).
- Données fixes · code d’activité 69.20Z → 69.20Y (1 page).
- Données fixes · code d’activité 95.12Z · Réparation d’équipements de communication → 95.10Y · Réparation et entretien d’ordinateurs et d’équipements de communication (3 pages).
- Images · 5 pages recapturées sur 5 modifiées (20 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : E3.11-dossier-fiche-fiscalite-reglages-de-la-societe, E3.3-la-societe-depuis-debits-type-et-activite, E3.3-la-societe-saint-martin-tgca, E3.5-menu-du-cabinet-version-des-regles, F3.15-dossier-fiche-echeance-vers-le.
