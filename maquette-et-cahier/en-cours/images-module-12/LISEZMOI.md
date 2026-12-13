# Partie 12 : images des écrans, à faire accepter par l’éditeur

79 pages dessinées pour la partie 12 (livre de police et objets d’occasion) : 53 pages d’ajouts à des écrans existants (E12.1 à E12.6, dont deux pages du bon de rachat, décision de l’éditeur du 12/12/2026), 21 pages de corrections proposées (F12.1 à F12.14, sauf F12.13 et F12.15) et 5 pages de contradiction (C12.1, C12.7, C12.8), soit 316 images, plus 22 écrans de départ en mode clair (44 images). Aucun code de PILIQI n’est écrit : ce sont des images à faire accepter.

## Comment lire ce dossier

- `index.html` montre les images, en trois groupes : « Ajouts aux écrans existants », « Corrections proposées » et « Contradictions » ; les images de départ viennent après, dans leur propre section. Chaque écran est dans une `<section class="ecran" id="<nom-de-la-page>">` avec son titre, son étiquette, une phrase, le lien « Ouvrir la page » et ses quatre images.
- Chaque page HTML est autonome, du même nom que ses images, sans script ni appel extérieur ; la police Inter est intégrée et les icônes sont en SVG dans la page. Les fenêtres sont dessinées ouvertes, la page derrière elles est `inert`.
- Chaque page existe en mode clair et sombre, à 1 280 et à 390 px, en WebP sans perte au facteur 2 : `<page>-<clair|sombre>-<1280|390>.webp`. Noms des pages : `E12.n-…` (ajout), `F12.n-…` (correction), `C12.n-…` (contradiction).
- Chaque page porte en tête une bande « Annotation de maquette · ne se code pas » : une ligne par point, qui commence par « Ajout · », « Correction proposée · », « D1 · » à « D15 · », « F12.n · » ou « C12.n · » ; une ligne « Q12.n, choix par défaut a : … » pour chaque question ouverte que la page touche, en première ligne ; une page de contradiction commence par « C12.n, proposition a : … cette page va contre … et n’existe que si l’éditeur l’accepte ».
- **D1 à D15 sont les entrées R104 à R118 du cahier 4** (D1 = R104, D2 = R105, … D15 = R118) : la bande les cite avec ce repère et leur texte. Cette ligne ne se répète pas sur chaque page.
- **Style.** Les écrans existants (livre de police 021, 039, 077, registre 076, dépôt-vente 078, TVA sur marge 079, caisse, factures, produits, paramètres fiscaux…) gardent l’aspect que la maquette actuelle leur donne et ne reçoivent que ce qui manque, entouré d’un liseré en tirets et marqué « Ajout » ; une correction proposée est encadrée et marquée « Correction proposée ». Les écrans 076 et 109 sont le même écran dans la maquette : une seule série de pages.
- **La règle installée d’abord.** Quand l’étude et `.claude/rules/livre-de-police-et-occasion.md` diffèrent, la règle l’emporte : D3 (natures d’opération), D2 (case de force majeure jamais précochée), D5 (consultations du livre et « Présenter le livre », avec « Chaîne des empreintes vérifiée le JJ/MM/AAAA à HH:MM : intacte. »), D6 (message du déménagement), D7 (matière : jamais en espèces), D8 (message du neuf), D9 (message de la détaxe), D10 (lot), D11 (chiffre d’affaires d’une ligne sur la marge = TTC moins la TVA de la marge), D12 (copie privée vide par défaut), D13 (contrat de dépôt), D14 (globalisation), D15 (limites et avertissement à 10 000 €). La phrase « PILIQI ne demande ni ne garde aucune copie ni photo de la pièce d’identité » (F12.3) et l’effacement de l’identité le lendemain du dixième anniversaire de la clôture de l’exercice de l’inscription sont ceux de la règle.
- **C12.2 est tranchée par l’éditeur (12/12/2026)** : elle n’existe plus comme contradiction. Le bon de rachat n’imprime jamais le numéro d’une pièce d’identité (ni du vendeur, ni de qui consent pour un mineur) ; il imprime la nature de la pièce et « Relevée au livre de police n° [numéro d’ordre] ». Les deux pages `E12.1-bon-de-rachat` et `E12.1-bon-de-rachat-mineur` sont rangées avec les ajouts et marquées « Décision de l’éditeur du 12/12/2026 ».
- Les montants sont calculés une seule fois, en centimes, par un script qui vérifie chaque total (TVA de la marge, parts d’un lot, relevé de la marge globale, plafond de 1 000,00 € en espèces) ; le mot « magasin » n’apparaît nulle part : PILIQI parle d’établissements. Rien dans le panneau d’un établissement ne laisse deviner un autre établissement ni une autre société.

## Images de départ

Pour chaque écran existant touché, `depart-<repère>-<écran>-clair-<1280|390>.webp` montre l’écran tel que la maquette actuelle le rend, sans bande, sans ajout et sans correction, en mode clair seulement. Chacun a sa page HTML du même nom. Ils sont pris sur des sociétés qui ont des établissements « Objets d’occasion » (Mobile Express, Troc Multimédia) : **ils tranchent F12.15** (aucun établissement sans « Objets d’occasion » ne montre le livre dans son menu, et le tableau de bord de Lyon ci-dessous n’en a pas) ; F12.15 n’a donc pas de page propre.

| Image de départ | Écran existant |
|---|---|
| `depart-E12.1-livre-de-police-montreuil-clair-<1280|390>.webp` | Livre de police de Montreuil |
| `depart-E12.1-livre-de-police-vincennes-clair-<1280|390>.webp` | Livre de police de Vincennes |
| `depart-E12.1-nouveau-rachat-clair-<1280|390>.webp` | Nouveau rachat (Montreuil) |
| `depart-E12.1-fiche-d-un-rachat-clair-<1280|390>.webp` | Fiche d’un rachat |
| `depart-E12.1-presenter-le-livre-clair-<1280|390>.webp` | Présenter le livre |
| `depart-E12.2-livre-de-police-de-la-societe-clair-<1280|390>.webp` | Livre de police de la société |
| `depart-E12.3-registre-des-objets-clair-<1280|390>.webp` | Registre des objets d’occasion |
| `depart-E12.4-depot-vente-clair-<1280|390>.webp` | Dépôt-vente de la société |
| `depart-E12.4-livre-de-police-de-nantes-clair-<1280|390>.webp` | Livre de police de Nantes |
| `depart-E12.4-nouveau-depot-nantes-clair-<1280|390>.webp` | Nouveau rachat (Nantes) |
| `depart-E12.5-tva-sur-marge-clair-<1280|390>.webp` | TVA sur marge de la société |
| `depart-E12.5-parametres-fiscaux-clair-<1280|390>.webp` | Paramètres fiscaux de la société |
| `depart-E12.6-caisse-clair-<1280|390>.webp` | Caisse |
| `depart-E12.6-creer-une-facture-clair-<1280|390>.webp` | Créer une facture |
| `depart-E12.6-encaisser-une-facture-clair-<1280|390>.webp` | Encaisser une facture |
| `depart-E12.6-nouvelle-facture-d-achat-clair-<1280|390>.webp` | Nouvelle facture d’achat |
| `depart-E12.6-fiche-d-un-produit-clair-<1280|390>.webp` | Fiche d’un produit |
| `depart-E12.6-tableau-de-bord-de-nantes-clair-<1280|390>.webp` | Tableau de bord de Nantes |
| `depart-E12.6-accueil-de-la-societe-clair-<1280|390>.webp` | Accueil de la société |
| `depart-E12.6-creer-un-etablissement-clair-<1280|390>.webp` | Créer un établissement |
| `depart-F12.9-liste-des-produits-clair-<1280|390>.webp` | Liste des produits |
| `depart-F12.14-tableau-de-bord-de-lyon-clair-<1280|390>.webp` | Tableau de bord de Lyon |

## Données fictives

Société « SAS Mobile Express » (SIREN 005 569 900), trois établissements : Paris 11e · Oberkampf (PAR), Montreuil · Croix-de-Chavaux (MTR), Vincennes · Château (VIN) ; propriétaire S. Haddad, administrateur L. Fontaine. Pour les dépôts : « Troc Multimédia » (SARL, SIREN 006 679 310, J. Masson, Nantes · Talensac), la seule société de la maquette qui a des dépôts ; Créteil · Soleil et Boutique Nation sont des établissements que j’ai supposés pour la page « Ouvrir un livre dans un autre établissement ». Date : vendredi 03/12/2027 à 09:12 ; livre de Montreuil MTR-077 à MTR-085, prochain numéro MTR-086 (repris par plusieurs pages, chacune se lit seule) ; Vincennes VIN-029 à VIN-034, prochain 035 ; Paris jusqu’à PAR-046. SIREN, SIRET et IMEI passent la clé de Luhn ; les numéros d’ordre se suivent sans trou ; les espèces ne dépassent jamais 1 000,00 € et ne servent jamais à payer un métal.

## Les pages

### Ajouts aux écrans existants

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| E12.1 | `E12.1-livre.html` | Le livre de Montreuil (021), vu par le responsable de l’établissement : deux boutons de plus à côté de « Présenter le livre » (« Consultations du livre » et « Achats de métaux de l’année »), la ligne « Déménagement » de l’en-tête avec son geste, et une colonne « Étiquette » qui imprime l’étiquette du numéro d’ordre de chaque ligne. | Ajout |
| E12.1 | `E12.1-livre-vendeur-autorise.html` | Le livre de Vincennes (039), vu par un vendeur autorisé à inscrire un rachat : la colonne « Vendeur » ne montre que la qualité (« Particulier »), la colonne « Pièce d’identité ou facture » est réservée, sauf pour la ligne que ce vendeur a inscrite lui-même le jour même (VIN-035), qui garde l’identité lisible jusqu’à la fin de la journée. | Ajout |
| E12.1 | `E12.1-fiche-rachat.html` | La fiche d’un rachat (MTR-085) : sous le bon de rachat, la liste des mentions datées de la ligne (« Aucune mention ») et le geste « Ajouter une mention » (correction du prix, correction de l’objet, bon signé joint, numéro de série ajouté, autre oubli) ; « Imprimer l’étiquette » rejoint les boutons du pied de la fenêtre. | Ajout |
| E12.1 | `E12.1-mention-correction.html` | La fenêtre « Ajouter une mention » sur la ligne MTR-085 : la nature de la mention (correction du prix, correction de l’objet, bon de rachat signé, numéro de série, autre), le nouveau prix, le motif obligatoire ; le prix corrigé crée une pièce de correction liée, et la facture d’achat « Créée par le livre de police » ne change pas. | Ajout |
| E12.1 | `E12.1-etiquette.html` | La fenêtre « Étiquette de l’objet » ouverte depuis la ligne ou la fiche : l’aperçu de l’étiquette (numéro d’ordre, code-barres, établissement, date d’inscription), le choix du format (une étiquette de 57 × 32 mm ou une feuille A4), le bouton « Imprimer » ; jamais l’identité de la personne ni un prix. | Ajout |
| E12.1 | `E12.1-fin-inscription.html` | La fenêtre qui s’ouvre quand le rachat vient d’être inscrit (lot de deux objets, MTR-086 et MTR-087) : le bon de rachat à imprimer, « Imprimer les étiquettes » (une par objet) et, pour un lot qui dépasse les vingt objets d’une inscription, « Inscrire la suite du lot », qui préremplit la personne qui vend, sa pièce et le mode de règlement. | Ajout |
| E12.1 | `E12.1-consultations.html` | La fenêtre « Consultations du livre » : une ligne par consultation (compte, date, heure, objet consulté, poste), filtrée par période ; le journal se lit par le propriétaire, les administrateurs de tous les établissements et le responsable de l’établissement, se présente avec le livre et s’efface un an après chaque inscription. | Ajout |
| E12.1 | `E12.1-presenter-le-livre.html` | La fenêtre « Présenter le livre » (021), avec ce qui s’y ajoute : la ligne de la page de garde « Chaîne des empreintes vérifiée le 03/12/2027 à 09:14 : intacte. », l’adresse de l’établissement à chaque période, les mentions datées et le journal des consultations à la fin du document, et la mention que le livre se présente encore dans une société suspendue, un établissement fermé ou un livre clos. | Ajout |
| E12.1 | `E12.1-demenagement.html` | La fenêtre « Déclarer un déménagement » ouverte depuis l’en-tête du livre : le lieu de la déclaration (commissariat de police ou, à défaut, mairie), la date, le numéro du récépissé et son fichier ; « Déclaration faite le … » s’affiche ensuite dans l’en-tête du livre. | Ajout |
| E12.1 | `E12.1-metaux.html` | La fenêtre « Achats de métaux de l’année » : l’année choisie, le nombre d’achats pour la matière (or, argent, platine, autres métaux) et leurs totaux en grammes, puis les deux téléchargements (CSV et PDF) ; chaque ligne porte le numéro d’ordre, la date, la matière, le poids, le prix, le mode de règlement (chèque barré ou virement) et le titulaire du compte. | Ajout |
| E12.1 | `E12.1-nouveau-rachat-achat.html` | La fenêtre « Nouveau rachat » de Montreuil (021) : la nature de l’opération (« Achat » par défaut), la case « La personne qui vend est majeure, ou mineure émancipée » cochée par qui inscrit, le prix de revente prévu de l’objet, « Achat pour la matière » décochée, la mesure de protection sous « Plus d’informations » et les modes « Virement », « Chèque barré » et « Espèces (1 000 € au plus, inscriptions du lot comprises) ». | Ajout |
| E12.1 | `E12.1-nouveau-rachat-reprise.html` | La fenêtre « Nouveau rachat » en nature « Reprise sur une vente » : l’estimation est le prix de reprise convenu (230,00 €), la vente qu’elle règle se choisit (FAC-MTR-2027-000123, 589,00 €), le mode est « Reprise » ; le reste à payer (359,00 €) se règle par un autre mode. | Ajout |
| E12.1 | `E12.1-nouveau-rachat-don.html` | La fenêtre « Nouveau rachat » en nature « Don » : le prix est de 0,00 € (le prix d’achat de l’objet) et l’estimation de la valeur de l’objet, obligatoire, est vide : le message de la règle s’affiche sous le champ. La nature « Échange » se dessine de même, avec la contrepartie en objet. | Ajout |
| E12.1 | `E12.1-nouveau-rachat-mineur.html` | La fenêtre « Nouveau rachat » quand la case « La personne qui vend est majeure, ou mineure émancipée » est décochée : le consentement exprès du père, de la mère ou du tuteur, présent, avec son identité et sa pièce ; l’inscription est refusée sans lui, avec le message de la règle. | Ajout |
| E12.1 | `E12.1-nouveau-rachat-matiere.html` | La fenêtre « Nouveau rachat » pour une bague en or : la case « Achat pour la matière » est cochée (matière, poids en grammes, titre facultatif), le mode « Espèces » est refusé avec le message de la règle ; le rachat entier se paie par chèque barré ou virement au nom de la personne qui vend. | Ajout |
| E12.1 | `E12.1-nouveau-rachat-etat-neuf.html` | La fenêtre « Nouveau rachat » quand l’état « Neuf, jamais utilisé » est choisi (un état de plus parmi les états généraux) : PILIQI dit qu’un bien neuf n’est pas un bien d’occasion et renvoie au comptable, sans rien changer à l’inscription. | Ajout |
| E12.1 | `E12.1-nouveau-depot.html` | La fenêtre « Nouveau rachat » de Nantes · Talensac (Troc Multimédia, la seule société de la démonstration qui reçoit des dépôts), en nature « Dépôt » : l’identité et la pièce du déposant, l’objet et l’estimation de sa valeur vénale, puis le contrat de dépôt (prix de vente convenu, prix minimum facultatif, somme due en pourcentage ou en montant, durée et date de fin, ce qui se passe à la fin). | Ajout |
| E12.1 | `E12.1-nouveau-depot-estimation.html` | La même fenêtre quand l’estimation de la valeur vénale de l’objet n’est pas saisie : le message de la règle s’affiche sous le champ et l’inscription n’est pas faite. | Ajout |
| E12.1 | `E12.1-bon-de-rachat.html` | Le bon de rachat imprimé depuis la fiche d’un rachat : le vendeur, sa qualité, son domicile et la seule nature de sa pièce d’identité, suivie de « Relevée au livre de police n° MTR-086 » ; le numéro de la pièce n’y est pas, il reste au seul livre de police ; le bon ne dit plus rien sur la visibilité des données par le cabinet. | Décision de l’éditeur du 12/12/2026 |
| E12.1 | `E12.1-bon-de-rachat-mineur.html` | Le bon de rachat d’une personne mineure : la nature de la pièce de la personne qui vend et celle de son père, sa mère ou son tuteur qui consent, chacune suivie de « Relevée au livre de police n° MTR-086 », sans aucun numéro de pièce ; le consentement et la signature du parent restent sur le bon. | Décision de l’éditeur du 12/12/2026 |
| E12.2 | `E12.2-livre-societe.html` | Le livre de police vu depuis l’espace de la société par le propriétaire (077) : seuls les établissements qui ont coché « Objets d’occasion » sont proposés ; en tête, la déclaration préalable de la société avec son récépissé et son historique, écrite une seule fois ; les gestes d’une ligne (mention, bon, étiquette) restent dans l’établissement du rachat, vers lequel un bouton mène. | Ajout |
| E12.2 | `E12.2-ouvrir-un-livre.html` | La fenêtre « Ouvrir un livre » pour un établissement de la société qui n’en tient pas encore (Créteil · Soleil, cas supposé) : l’ancien livre papier (date de clôture et lieu de rangement obligatoire) et le rappel « Vérifiez que la déclaration préalable de la société couvre aussi cet établissement. », puisque ce n’est pas le premier livre de la société. | Ajout |
| E12.2 | `E12.2-avant-recepisse.html` | La fenêtre « Ouvrir un livre » d’une société qui n’a pas encore saisi le récépissé de sa déclaration préalable : le message de la règle remplace la suite ; le récépissé (numéro, date, préfecture, fichier) se saisit d’abord, une seule fois pour toute la société. | Ajout |
| E12.3 | `E12.3-registre-des-objets.html` | Le registre des objets (076) pris sur Mobile Express : le mois et l’établissement choisis, le lien du numéro d’ordre vers la ligne du livre, l’état « Prix à fixer » et son filtre, « En dépôt » et « En atelier », les gestes « Mettre en atelier », « Réserver » et « Remettre en vente » (qui ne bougent pas le stock), et la liste bornée des objets en stock depuis plus de 90 jours. | Ajout |
| E12.4 | `E12.4-depot-vente.html` | L’onglet « Dépôt-vente » (078), pris sur Troc Multimédia : le numéro d’ordre du livre à la place du « N° DV », les colonnes « Prix convenu », « Somme due » et « Fin du dépôt » à la place de « Commission », l’état de chaque dépôt, les gestes de chaque ligne (« Prolonger », « Rendre l’objet », « Régler le déposant », « Imprimer le contrat », « Imprimer la restitution »), trois tuiles et les filtres « Arrivés à échéance » et « Vendus, à régler ». | Ajout |
| E12.4 | `E12.4-depot-vente-echeance.html` | Le même onglet avec le filtre « Arrivés à échéance » : le dépôt n° 2027-829 (casque de réalité virtuelle), dont la date de fin est passée ; ses deux gestes sont « Rendre l’objet » et « Prolonger ». | Ajout |
| E12.4 | `E12.4-depot-vente-vide.html` | L’onglet « Dépôt-vente » d’une société qui n’a encore reçu aucun dépôt : il est présent dès qu’un établissement a coché « Objets d’occasion », et dit où se reçoit un dépôt. | Ajout |
| E12.4 | `E12.4-regler-le-deposant.html` | La fenêtre « Régler le déposant » sur le dépôt n° 2027-830, vendu le 01/12/2027 : la somme due au déposant (105,00 €), le montant payé (jamais plus que ce qui est dû), le mode, la date et la référence ; en espèces, la somme sort de la caisse ouverte de qui la note et suit le plafond des espèces. | Ajout |
| E12.4 | `E12.4-regler-le-deposant-trop.html` | La fenêtre « Régler le déposant » quand le montant saisi dépasse ce qui est dû : le règlement est refusé, la somme due reste la limite. | Ajout |
| E12.4 | `E12.4-prolonger.html` | La fenêtre « Prolonger » sur le dépôt n° 2027-829 : la nouvelle date de fin et le nouveau prix de vente convenu ; elle ajoute une mention datée à la ligne du livre, sans rien changer à la ligne. | Ajout |
| E12.4 | `E12.4-rendre-lobjet.html` | La fenêtre « Rendre l’objet » sur le dépôt n° 2027-829 : la date de la restitution et l’objet rendu ; elle fait le document de restitution (RES-NTE-2027-000001, dans sa propre série), pose une mention datée sur la ligne du livre et sort l’objet du stock. | Ajout |
| E12.4 | `E12.4-contrat-de-depot.html` | Le contrat de dépôt prérempli depuis la ligne n° 2027-828, tel qu’il s’imprime : le déposant et sa pièce, l’objet et son estimation, le prix convenu, la somme due, la durée et ce qui se passe à la fin ; il se signe par le déposant et se joint à la ligne comme le bon de rachat. | Ajout |
| E12.4 | `E12.4-restitution.html` | Le document de restitution du dépôt n° 2027-831 (tablette graphique rendue à BARRE Lina le 02/12/2027), dans sa propre série (RES-NTE-2027-000001), avec l’objet rendu, la date et la signature du déposant. | Ajout |
| E12.5 | `E12.5-tva-sur-marge.html` | L’onglet « TVA sur marge » (079) de Mobile Express : le mois, l’établissement et le taux choisis, le tableau « par taux » (lignes, TTC, base de la marge, TVA enregistrée ligne par ligne, HT de la marge, part hors marge, avoirs déduits), les lignes de la CA3 (A1, la ligne du taux, E2) et le réglage de la globalisation. | Ajout |
| E12.5 | `E12.5-globalisation.html` | L’onglet « TVA sur marge » d’une société qui globalise sa marge depuis le 01/12/2027 : le réglage daté et la liste des relevés numérotés (décembre 2027 : la hausse du stock de l’année, 1 335,00 €, est retirée des achats et la TVA du relevé est de 315,83 € ; janvier 2028 : aucune TVA, un excédent d’achats de 420,00 € passe à février), vus le 04/02/2028. | Ajout |
| E12.5 | `E12.5-releve-decembre.html` | Le relevé numéroté de décembre 2027 (RMG-2027-12), qui ne change plus : (ventes TTC − achats retenus − excédent reporté) × taux ÷ (1 + taux), arrondi une fois ; il comprend la régularisation annuelle du stock : le stock passe de 2 860,00 € au 01/12/2027 à 4 195,00 € au 31/12/2027, la hausse de 1 335,00 € est retirée des achats (6 920,00 € moins 1 335,00 € : 5 585,00 € retenus) ; la base est de 1 895,00 € et la TVA du relevé de 315,83 € ; aucun excédent d’achats ne passe à janvier. | Ajout |
| E12.5 | `E12.5-releve-janvier.html` | Le relevé de janvier 2028 (RMG-2028-01) : aucun excédent d’achats ne vient de décembre ; les achats de 6 540,00 € dépassent les ventes de 6 120,00 €, la TVA du relevé est nulle et l’excédent de 420,00 € passe à février 2028 ; la hausse du stock de 2027 est déjà retirée des achats du relevé de décembre. | Ajout |
| E12.5 | `E12.5-reglage-globalisation.html` | Les paramètres fiscaux de la société (propriétaire ou administrateur qui modifie les réglages fiscaux) : le bloc « Globalisation de la marge », avec l’historique des réglages datés (en ajout seul) et le geste « Ajouter un réglage daté ». | Ajout |
| E12.5 | `E12.5-reglage-globalisation-fenetre.html` | La fenêtre « Ajouter un réglage daté » : « Globaliser la marge » ou « Ne plus globaliser », la date d’effet (le premier jour d’une période de déclaration), et le refus d’une date qui toucherait des documents déjà émis. | Ajout |
| E12.6 | `E12.6-fiche-objet.html` | La fiche du produit d’un objet inscrit au livre de police (MTR-086) : au-dessus de ce qui existe, le taux du bien neuf (20 %), la mesure de protection et ses mentions, le lien vers sa ligne du livre, « Imprimer l’étiquette », la case « Rénové ou transformé » et la copie privée, vide par défaut. | Ajout |
| E12.6 | `E12.6-fiche-objet-renove.html` | La même fiche quand la case « Rénové ou transformé » est cochée : le régime devient « TVA sur le prix total », l’objet ne se vend plus sur la marge ; le prix d’achat et la ligne du livre ne changent pas. | Ajout |
| E12.6 | `E12.6-facture-achat-lot.html` | La ligne « Lot d’occasion à inscrire au livre de police » d’une nouvelle facture d’achat, quand le fournisseur ne facture pas de TVA : le motif de l’absence de TVA (« Régime de la marge du fournisseur » ou « Fournisseur non redevable de la TVA ») et la case « La facture porte la mention du régime de la marge ». | Ajout |
| E12.6 | `E12.6-facture-achat-lot-refus.html` | La même ligne quand la case de la mention n’est pas cochée : « Ajouter le lot » est refusé avec le message de la règle, en alerte claire sous la case ; le lot n’ouvre pas la marge tant que le fournisseur n’a pas rectifié sa facture. | Ajout |
| E12.6 | `E12.6-caisse-reprise.html` | La caisse avec un objet d’occasion à 589,00 € : au règlement, le mode « Reprise » s’ajoute aux modes existants ; l’objet repris (inscrit au livre en nature « Reprise sur une vente ») se choisit, règle 230,00 € de la vente, et le reste à payer (359,00 €) se règle par un autre mode. | Ajout |
| E12.6 | `E12.6-caisse-reprise-deja-utilisee.html` | La même caisse quand la reprise choisie a déjà réglé une vente : le message de la règle s’affiche en alerte claire, et l’encaissement attend un autre mode. | Ajout |
| E12.6 | `E12.6-facture-reprise.html` | La fenêtre « Encaisser » d’une facture (FAC-MTR-2027-000388, 156,40 € restants) : le mode « Reprise » s’ajoute à la liste, l’objet repris (iPhone 11 à 100,00 €) se choisit, et le reste à encaisser s’affiche (56,40 €) ; le règlement porte la reprise comme un paiement de la facture, sans toucher au document. | Ajout |
| E12.6 | `E12.6-facture-reprise-deja-utilisee.html` | La même fenêtre quand l’objet repris a déjà réglé une vente : le message de la règle s’affiche en alerte claire sous le choix de la reprise. | Ajout |
| E12.6 | `E12.6-caisse-prix-total.html` | La ligne d’un objet d’occasion (589,00 €) à la caisse : la case « TVA sur le prix total », décochée par défaut, sort la ligne de la marge pour cette seule vente ; cochée, la ligne prend le calcul ordinaire à 20 % depuis son TTC (TVA 98,17 €, HT 490,83 €). | Ajout |
| E12.6 | `E12.6-caisse-detaxe.html` | La même ligne, la case décochée, quand la détaxe est proposée : le message de la règle s’affiche en alerte claire, et dit de cocher « TVA sur le prix total » pour proposer la détaxe. | Ajout |
| E12.6 | `E12.6-facture-dix-mille.html` | Une facture de 10 400,00 € dans un établissement « Objets d’occasion » : l’avertissement de la règle sur le blanchiment s’affiche sous les totaux, sans bloquer l’émission. | Ajout |
| E12.6 | `E12.6-a-faire-depots.html` | Le tableau de bord de Troc Multimédia · Nantes · Talensac : deux lignes s’ajoutent à « À faire », celle d’un dépôt arrivé à échéance (rendre l’objet, prolonger ou appliquer le contrat) et celle d’un dépôt vendu dont la somme est à régler au déposant ; chacune mène à la page des dépôts. | Ajout |
| E12.6 | `E12.6-a-faire-demenagement.html` | L’« À faire » de la société quand un établissement qui tient un livre de police a changé de SIRET : le message de la règle demande de déclarer ce changement au commissariat de police ou, à défaut, à la mairie ; la ligne se solde par « Déclaration faite le … », avec le récépissé. | Ajout |
| E12.6 | `E12.6-limites-occasion.html` | La création d’un établissement, à l’étape des activités, quand « Objets d’occasion » est cochée : une carte « Limites connues » dit ce que PILIQI ne fait pas dans un établissement qui tient un livre de police, avec les articles de loi (code de commerce, L. 834-1 et L. 834-6) ; le même texte est dans l’aide du livre. | Ajout |

### Corrections proposées

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| F12.1 | `F12.1-controle-du-cabinet.html` | Le livre de Montreuil (021) : la colonne « Contrôle », le filtre « À contrôler » et la phrase qui dit que le cabinet contrôle le livre disparaissent ; le bloc « Qui fait quoi, selon la loi » dit ce que reçoit le cabinet. | Correction proposée |
| F12.1 | `F12.1-fiche-controle.html` | La fiche du rachat MTR-085 : la ligne « Contrôle : Contrôlé par le cabinet » disparaît ; la fiche ne dit rien d’un contrôle qu’aucune règle ne donne au cabinet. | Correction proposée |
| F12.2 | `F12.2-piece-manquante.html` | Le livre de Montreuil (021) : le filtre « Pièce manquante » et le geste « Compléter » disparaissent ; une inscription sans pièce d’identité est refusée, jamais complétée après coup. | Correction proposée |
| F12.3 | `F12.3-copie-de-la-piece.html` | La fenêtre « Nouveau rachat » : le champ « Copie de la pièce (facultatif) » disparaît ; le pied dit combien de temps les données se gardent et que le cabinet ne les voit pas. | Correction proposée |
| F12.3 | `F12.3-fiche-et-bon.html` | La fiche du rachat MTR-085 : la phrase du pied dit que les données se gardent jusqu’au lendemain du dixième anniversaire de la clôture de l’exercice, puis sont effacées, et que le cabinet ne les voit pas. | Correction proposée |
| F12.4 | `F12.4-imei.html` | La fenêtre « Nouveau rachat » : un IMEI déjà celui d’un objet encore en stock de l’établissement est refusé avec le message de la règle, qui ne cite jamais une ligne d’un autre établissement ni un objet déjà vendu. | Correction proposée |
| F12.5 | `F12.5-plafond-du-lot.html` | La fenêtre « Nouveau rachat » : le mode « Chèque » devient « Chèque barré » ; le plafond de 1 000 € des espèces compte toutes les inscriptions du même lot, et le message dit que le total du lot le dépasse ; l’achat d’un métal ne se paie jamais en espèces. | Correction proposée |
| F12.6 | `F12.6-partage-du-prix.html` | La fenêtre « Nouveau rachat » pour un lot de trois smartphones à 640,00 € : la part de chaque objet est proposée au prorata des prix de revente prévus (429,00 €, 289,00 €, 179,00 €), au plus fort reste, soit 306,09 €, 206,20 € et 127,71 € ; la somme égale le prix ; chaque part reste modifiable avant l’inscription. | Correction proposée |
| F12.6 | `F12.6-lot-heterogene.html` | La fenêtre « Nouveau rachat » : un lot d’objets dont le prix de revente n’est pas connu se partage à parts égales ; la case « Lot hétérogène » (objets de natures très différentes) s’ajoute, avec le prix d’achat réputé d’un objet vendu 150,00 € TTC à 20 % : 68,18 €. | Correction proposée |
| F12.7 | `F12.7-vendeur-autorise.html` | Le livre de police d’un vendeur autorisé de Vincennes (039) : il s’ouvre dans le panneau de son établissement, sur les seules lignes de celui-ci ; le vendeur n’a pas de page « Stock et occasions » dans l’espace de la société. | Correction proposée |
| F12.8 | `F12.8-conservation.html` | Le livre de Montreuil (021) : le bloc « Qui fait quoi, selon la loi » dit la règle de l’identité (effacée le lendemain du dixième anniversaire de la clôture de l’exercice de l’inscription : 01/01/2038 pour une ligne de 2027) ; la ligne elle-même reste au livre, qui se conserve jusqu’à cette date. | Correction proposée |
| F12.9 | `F12.9-liste-des-produits.html` | La liste des produits de Montreuil : la ligne du Galaxy S23 d’occasion porte le taux du bien neuf (20 %), noté « sur la marge », et sa marge HT est celle de la règle : la marge de 69,00 € moins la TVA de sa marge (11,50 €), soit 57,50 €, 15 % du prix HT. | Correction proposée |
| F12.9 | `F12.9-fiche-produit.html` | La fiche du produit « Smartphone Samsung Galaxy S23 » né du livre de police : le taux de TVA est celui du bien neuf, 20 %, avec la mention « sur la marge » ; la fiche garde son prix à fixer, son coût moyen (320,00 €) et son seul mouvement de stock. | Correction proposée |
| F12.9 | `F12.9-caisse.html` | La ligne du Galaxy S23 d’occasion (589,00 €) à la caisse : le champ « TVA % » montre 20 %, le taux du bien neuf, repris de la fiche ; les totaux rangent la ligne sous « Biens d’occasion (régime de la marge) » et ne comptent, en HT et en TVA, que le régime général. | Correction proposée |
| F12.9 | `F12.9-facture-pdf.html` | L’aperçu du PDF d’une facture qui mêle un câble au régime général (12,90 € TTC, TVA 2,15 €) et un objet sur la marge (589,00 €) : le pied range les deux régimes sur deux lignes, et le total HT et le total TVA ne comptent que le régime général ; la ligne de l’objet porte « Marge » en place du taux et ne montre ni HT ni TVA. | Correction proposée |
| F12.10 | `F12.10-registre.html` | Le registre des objets (076) : le mois et l’établissement se choisissent, au lieu du mois de novembre écrit dans le code ; la tuile de TVA reprend la somme des TVA enregistrées ligne par ligne, chacune au taux du bien neuf ; un objet réparé avant sa vente garde sa marge entière, sans en retrancher la remise en état (iPhone 12 : marge 158,90 €, TVA 26,48 €, HT 132,42 €). | Correction proposée |
| F12.10 | `F12.10-tva-sur-marge.html` | L’onglet « TVA sur marge » (079) : le mois et l’établissement se choisissent ; le tableau se range par taux du bien neuf (20 % : 21 objets, TVA 434,47 € ; 5,5 % : aucun objet ce mois) ; « En clair » écrit le calcul au taux de chaque bien (base × taux ÷ (1 + taux)) sans « × 20/120 », sans frais de remise en état ; les lignes de la CA3 sont A1 (HT de la marge), 08 ou 09 selon le taux, et E2 (part hors marge). | Correction proposée |
| F12.11 | `F12.11-registre.html` | Le registre des objets (076) de Mobile Express : chaque objet du Reconditionneur Atlantique reçu depuis le 21/11/2027 est inscrit au livre de police de son établissement, à la suite des numéros existants (VIN-035 et VIN-036), au prix d’achat de sa facture ; les téléphones neufs de Distrimobile France ne sont plus au registre, puisque ce ne sont pas des objets d’occasion ; les comptes (en stock 15, 2 830 € au prix d’achat) n’en comptent que les objets du livre. Le tableau est abrégé aux achats depuis le 21/11/2027 pour que les numéros du livre se suivent sans trou. | Correction proposée |
| F12.12 | `F12.12-depot-vente.html` | L’onglet « Dépôt-vente » (078), pris sur Troc Multimédia : l’établissement vend l’objet en son nom, sur la marge ; le tableau des ventes montre le prix de vente, la somme due au déposant (prix d’achat de l’objet), la marge et la TVA de la marge (console de 180,00 € dont 126,00 € dus : marge 54,00 €, TVA 9,00 €) ; les numéros sont ceux du livre de police, et plus de « commission » ni de numéro « DV- ». | Correction proposée |
| F12.14 | `F12.14-menu-societe.html` | L’espace de la société de Mobile Express, ouvert par le propriétaire : « Stock et occasions » paraît parce que des établissements de sa portée ont coché « Objets d’occasion » ; l’onglet « TVA sur marge » ne paraît que pour qui voit la TVA de la société ; un responsable ne voit jamais cette page, il lit le livre dans son établissement. | Correction proposée |
| F12.14 | `F12.14-menu-etablissement.html` | Le tableau de bord de Lyon · Les Halles, établissement qui n’a pas coché « Objets d’occasion » : son menu n’a ni groupe « Occasions » ni « Livre de police », et le livre, ses rachats et ses dépôts n’y paraissent pas ; ils ne paraissent que dans un établissement qui a coché cette activité (Montreuil · Croix-de-Chavaux, par exemple, a son groupe « Occasions »). | Correction proposée |

### Contradictions

| Repère | Page (nom du fichier) | Ce qu’elle montre | Nature |
|---|---|---|---|
| C12.1 | `C12.1-nouveau-rachat-personne-morale.html` | La fenêtre « Nouveau rachat » : la qualité de la personne qui vend se choisit (« Particulier », « Entrepreneur individuel », « Société, association ou autre personne morale ») ; pour une société, la dénomination et le siège, puis son représentant présent (nom, prénoms, qualité, domicile) et sa pièce d’identité (nature, numéro, date, autorité), sans copie de la pièce. | Contradiction |
| C12.1 | `C12.1-ligne-du-livre.html` | Le livre de Montreuil (021) : la ligne MTR-086 est un rachat à une société, inscrite avec sa dénomination, son siège, la qualité « Personne morale », puis son représentant (DURAND Karim, gérant) et la pièce d’identité de celui-ci ; les autres lignes restent celles de particuliers. | Contradiction |
| C12.7 | `C12.7-releve-decembre.html` | Le relevé de décembre 2027 (RMG-2027-12), vu le 04/01/2028 : (ventes TTC − achats − excédent reporté) × taux ÷ (1 + taux), sans ligne de stock ; la base est de 560,00 € et la TVA du relevé de 93,33 € ; aucun excédent d’achats ne passe à janvier ; la hausse du stock de l’année (1 335,00 €) est seulement rappelée, et se reprend sur le relevé de janvier 2028. | Contradiction |
| C12.7 | `C12.7-releve-janvier.html` | Le relevé de janvier 2028 (RMG-2028-01) : la hausse du stock de 2027 (1 335,00 €, de 2 860,00 € à 4 195,00 €) est retirée des achats de janvier (6 540,00 €), qui deviennent 5 205,00 € ; la base est de 915,00 € et la TVA du relevé de 152,50 € ; aucun excédent d’achats ne passe à février. | Contradiction |
| C12.8 | `C12.8-fiche-d-un-rachat.html` | La fiche du rachat MTR-085, inscrit le 26/11/2027 : elle dit que l’identité de la personne qui vend s’efface le 26/11/2037, dix ans après l’inscription, au lieu du 01/01/2038 (lendemain du dixième anniversaire de la clôture de l’exercice 2027) que donne la règle. | Contradiction |

## Choix par défaut pour les questions ouvertes

Chaque question est dessinée avec la réponse « a » de l’étude, sans que l’éditeur ait encore tranché ; si l’éditeur choisit une autre réponse, les écrans concernés sont à refaire. La bande de chaque page concernée dit « Q12.n, choix par défaut a : … » en première ligne.

| Question | Choix dessiné (a), mot pour mot de la bande | Où il se voit |
|---|---|---|
| Q12.1 | l’objet de faible valeur garde sa ligne et son numéro ; le bouton « Inscrire la suite du lot » préremplit la personne qui vend, sa pièce et le mode de règlement. Cette page n’existe que si l’éditeur répond a. | E12.1-fin-inscription |
| Q12.2 | le livre entier, avec les identités, est vu par le propriétaire, les administrateurs de leur portée et le responsable ; le vendeur autorisé voit les lignes sans les identités, sauf celles qu’il a inscrites le jour même ; tout compte qui a la case peut présenter le livre ; jamais l’observateur, jamais le cabinet. Cette page n’existe que si l’éditeur répond a. | E12.1-livre-vendeur-autorise, E12.1-presenter-le-livre, E12.2-livre-societe |
| Q12.2 | le livre entier, avec les identités, est vu par le propriétaire, les administrateurs de leur portée et le responsable ; le vendeur autorisé voit les lignes sans les identités, sauf celles qu’il a inscrites le jour même ; tout compte qui a la case peut présenter le livre ; jamais l’observateur, jamais le cabinet. | F12.14-menu-societe, F12.3-copie-de-la-piece, F12.3-fiche-et-bon, F12.7-vendeur-autorise |

## Ce qui n’est pas dessiné, et pourquoi

- **F12.13** (l’onglet du livre dans l’espace du cabinet) : rangé en partie 14, l’espace du cabinet ; rien n’est dessiné ici.
- **F12.15** : réglée par les images de départ (voir plus haut), pas de page propre.
- **C12.3 à C12.6** : pas de page ; C12.2 est tranchée par l’éditeur (bon de rachat, pages E12.1) ; seules C12.1, C12.7 et C12.8 sont dessinées.
- **« Compléter une inscription le jour même »** : retirée, la règle installée ne l’admet pas (une inscription ne change plus). **« Sortir un objet »** : aucun écran, hors la restitution d’un dépôt (E12.4) ; la règle ne le prévoit pas.
- **Détaxe** : aucun écran de détaxe n’existe dans la maquette ; la page E12.6-caisse-detaxe montre le message de la règle à côté d’un marqueur, pas un écran de détaxe.
- **Visible seulement à 1 280 px** : à 390 px, le tableau défile dans son cadre et la colonne ajoutée sort du cadre sur E12.1-livre-vendeur-autorise et E12.3-registre-des-objets ; l’élément du menu entouré sur F12.7-vendeur-autorise, F12.14-menu-societe et F12.14-menu-etablissement est derrière le bouton de menu (≡) : le changement se lit sur les images à 1 280 px.
- Les états en lecture seule d’un livre clos, d’une société suspendue ou d’un établissement fermé ne sont pas redessinés : l’aide de « Présenter le livre » les dit en une phrase (E12.1).

## Hypothèses à confirmer

- Troc Multimédia sert à tous les écrans du dépôt-vente, la maquette actuelle n’ayant pas de dépôts ailleurs ; Créteil · Soleil et Boutique Nation sont supposés.
- La régularisation annuelle du stock des relevés (E12.5, C12.7) porte sur la variation du stock entre le début et la fin de l’année, une hausse réduisant les achats (BOI-TVA-SECT-90-20-20, § 320) : stock des objets sur la marge de 2 860,00 € au 01/12/2027 (début de la globalisation) et de 4 195,00 € au 31/12/2027, hausse de 1 335,00 €. Ces deux stocks sont des valeurs données ; le stock de départ d’une année où la globalisation commence en cours d’année se relit avant le lot qui la code (phrase grise de chaque relevé). Ils ne se comparent pas aux 2 830 € de F12.11 (registre sans les trois téléphones neufs). Le bloc « Lignes de la CA3 » de E12.5 est celui de novembre 2027, avant la globalisation : il n’est pas celui du relevé de décembre. La liste des relevés a une colonne « Achats retenus » (achats moins la hausse du stock).
- Défauts de la maquette actuelle laissés tels quels sur les parties existantes : le mot « Contrôle » et le texte sur le cabinet (corrigés par F12.1), « Pièce manquante » (F12.2), « Copie de la pièce » et « visibles par la société et son cabinet » (F12.3), « Le cabinet contrôle ces registres chaque mois » (F12.13, non dessinée), la colonne de TVA à 0 % de la caisse (F12.9). Le pied du menu de la société porte une phrase de la maquette (« Ces écrans n’existent pas encore dans PILIQI… ») qui n’est pas de moi.
- Le réglage de globalisation, le relevé, la régularisation du stock et la manière de présenter la case du lot hétérogène sont mes hypothèses d’après l’étude et la règle ; le texte des fenêtres du réglage et ses refus (date antérieure à une période déjà déclarée) sont de moi.
- Un tableau trop large défile dans son cadre à 390 px, comme dans les autres pages de la maquette ; la page ne défile jamais de côté.

## Contrôles faits

- Chaque page, à 1 280 et à 390 px, clair et sombre : Inter chargée, aucun appel extérieur, aucun défilement de côté de la page, contraste du texte d’au moins 4,5 et des bordures d’au moins 3 dans les parties dessinées (par script, y compris avec `data-theme`), aucune classe sans règle CSS.
- Tous les SIREN, SIRET et IMEI des pages passent la clé de Luhn ; aucune page ne contient « magasin », « Écran proposé », de script ni d’adresse extérieure.
- Les textes copiés d’une règle le sont mot pour mot ; ceux que j’ai écrits sont recensés plus bas.
- Les images de départ montrent la maquette actuelle sans la corriger : leurs défauts de contraste (boutons verts et pastilles « En attente », « Payée », « Prix à fixer », liens « Voir les chiffres ») y sont laissés.

## Textes proposés par Claude (nouveaux, à faire accepter)

Les textes ci-dessous ne sont pas écrits mot pour mot dans une règle ; ils sont de moi ou viennent de la table des messages de l’étude. Chacun est suivi de la première page où il figure. Sont aussi de moi, sans figurer dans ce tableau : les phrases des bandes (résumé de chaque page, lignes D1 à D15, F12.n, C12.n, « Q12.n, choix par défaut a » et « Correction proposée »), les titres de blocs et les libellés ajoutés aux écrans nouveaux.

| Texte | Pages |
|---|---|
| Cet IMEI est déjà celui d’un objet en stock de cet établissement. | F12.4-imei |
| Ne se paie pas en espèces : le total de ce lot dépasse 1 000,00 €. | F12.5-plafond-du-lot |
| Chaîne des empreintes vérifiée le 03/12/2027 à 09:14 : intacte. | E12.1-presenter-le-livre |
| Saisissez d’abord le récépissé de la déclaration préalable de la société. | E12.2-avant-recepisse |
| Cette date toucherait des documents déjà émis : choisissez le 01/12/2027 ou une date plus tardive. | E12.5-reglage-globalisation-fenetre |
| Le règlement ne peut pas dépasser la somme due : 105,00 €. | E12.4-regler-le-deposant-trop |
| Dépôt n° 2027-829 arrivé à échéance : rendez l’objet, prolongez le dépôt ou appliquez le contrat. | E12.6-a-faire-depots |
| Dépôt n° 2027-830 vendu le 01/12 : 105,00 € à régler au déposant. | E12.6-a-faire-depots |
| Établissement Montreuil · Croix-de-Chavaux déplacé : déclarez ce changement au commissariat de police ou, à défaut, à la mairie (code pénal, R. 321-2). | E12.6-a-faire-demenagement |

## Reprise des règles

Les textes écrits mot pour mot dans les règles :

| Règle | Texte | Page |
|---|---|---|
| livre-de-police-et-occasion.md | Vérifiez que la déclaration préalable de la société couvre aussi cet établissement. | E12.2-ouvrir-un-livre |
| livre-de-police-et-occasion.md | Indiquez une estimation de la valeur de l’objet : la loi l’exige pour un échange, un don ou un dépôt. | E12.1-nouveau-depot-estimation et 1 autre(s) |
| livre-de-police-et-occasion.md | Un objet ne s’achète à un mineur qu’avec le consentement exprès de son père, de sa mère ou de son tuteur (code pénal, R. 635-4). | E12.1-nouveau-rachat-mineur |
| livre-de-police-et-occasion.md | Un achat pour la matière ne se paie jamais en espèces : choisissez le chèque barré ou le virement. | E12.1-nouveau-rachat-matiere |
| livre-de-police-et-occasion.md | Un bien neuf jamais utilisé n’est pas un bien d’occasion : vérifiez son régime avec votre comptable. | E12.1-nouveau-rachat-etat-neuf |
| livre-de-police-et-occasion.md | Sans la mention du régime de la marge sur sa facture, ce lot n’ouvre pas la marge : demandez une facture rectifiée au fournisseur. | E12.6-facture-achat-lot-refus |
| paiements-et-avoirs.md | Cette reprise a déjà réglé une vente. | E12.6-caisse-reprise-deja-utilisee et 1 autre(s) |
| territoires-et-ventes-hors-de-france.md | La détaxe ne s’applique pas à une ligne sur la marge dans PILIQI : cochez « TVA sur le prix total » pour la proposer. | E12.6-caisse-detaxe |
| societe-et-etablissements.md | Vente de 10 000 € ou plus : vérifiez vos obligations contre le blanchiment (code monétaire et financier, L. 561-2). | E12.6-facture-dix-mille et 1 autre(s) |


## Page de revue

Publiée pour l'éditeur : https://claude.ai/artifact/GhQQZywKzJ4QBM3fDg86gM (79 écrans, 209 points oui/non, 5 questions : Q12.1, Q12.2, C12.1, C12.7, C12.8).

Ses sources sont dans `page-de-revue/` :

- `extraire.py` lit `index.html` et les annotations des écrans et écrit `donnees.json` ;
- `questions.py` lit la section 5 de l'étude (`etudes/partie-12.md`) et écrit `questions.json` ;
- `ajout_c.py` ajoute les questions C12.1, C12.7 et C12.8 ;
- `generer.py` remplit `modele.html` et écrit `revue-partie-12.html`.

Le relevé de la globalisation (E12.5 et C12.7) suit le BOFiP, BOI-TVA-SECT-90-20-20, § 320 : la régularisation annuelle porte sur la variation du stock entre le début et la fin de l'année.
