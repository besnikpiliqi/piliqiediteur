---
paths:
  - "app/Domain/Facturation/**"
  - "app/Domain/CaisseSecurisee/**"
  - "tests/Feature/Facturation/**"
  - "**/*{Territoire,Tgca,TaxeDeSejour,Export,Vies,Nature,Detaxe,Oss,VenteADistance,Collectivite}*"
  - "**/*{Territoire,Tgca,TaxeDeSejour,Export,Vies,Nature,Detaxe,Oss,VenteADistance,Collectivite}*/**"
---
# Territoires et ventes hors de France

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Le calcul de chaque vente, ses taux et ses arrondis sont ceux de « Prix et TVA des ventes ».

## Décisions de l'éditeur

- Territoires
  - Territoires de la TVA (décision du 08/12/2026) : la métropole, Corse comprise, la Guadeloupe, la Martinique et La Réunion (CIBS L. 211-7) ; un établissement de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon est hors des territoires de la TVA, sans régime de TVA exigé (territoire lu à sa commune : voir « Société et établissements »).
  - Guyane et Mayotte (décision du 08/12/2026) : la TVA n'y existe pas ; un établissement de ces territoires vend sans aucune ligne de TVA, avec la mention « TVA non applicable, article L. 211-7 du CIBS », n'a pas de déclaration de TVA et ne transmet ses ventes ni en facture électronique ni en e-reporting ; l'octroi de mer n'est pas calculé, ce que dit la création de l'établissement.
  - Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon (décision du 08/12/2026) : leurs établissements entrent dans PILIQI ; ce sont des territoires tiers (CIBS L. 112-2).
    - Pour les trois : aucune ligne de TVA, « TVA non applicable, article L. 211-7 du CIBS » sur chaque document, ni déclaration de TVA, ni facture électronique ni e-reporting de leurs ventes ; une taxe locale ou étrangère payée à un fournisseur n'est jamais déductible ni autoliquidée : l'achat garde les montants et le nom de la taxe de sa pièce, dans son coût.
    - Saint-Martin : chaque ligne porte la taxe générale sur le chiffre d'affaires (TGCA, CGI de Saint-Martin), sans seuil ni franchise, calculée exactement comme la TVA (voir « Calcul d'une vente ») : depuis le TTC, ligne par ligne, une fois, en centimes, avec le même centime d'ajustement par taux et le PU HT à six décimales.
      - Taux, dans une liste datée : 4 % par défaut ; 2 % seulement pour des travaux qui accroissent le parc de logements abordables, avec la qualification du logement (LLTS, LLS, PLS, LLI, PSLA ou LES).
      - Une ligne ne se vend sans TGCA qu'avec son motif, dont la mention s'imprime sur la ligne (voir « Documents de vente »), au prix hors taxe calculé depuis son TTC à 4 % de la même façon :
        - expédition par l'établissement, ou sur son ordre, à un acquéreur établi hors de Saint-Martin, jamais vers la partie néerlandaise de l'île ni à un acquéreur qui y est établi (art. 254) ;
        - livraison à un assujetti pour son stock, jamais pour ses immobilisations, sur facture, le client ayant son numéro d'identification TGCA et son engagement daté de comptabiliser ces biens en stock, notés sur sa fiche (art. 251, I, 3°) ;
        - livraison d'un article fabriqué, transformé, extrait, cultivé ou pêché par l'établissement, à un assujetti qui a son numéro d'identification TGCA, sur facture (art. 251, I, 2°) ;
        - première livraison après importation d'un bien que la société a fait entrer à Saint-Martin sans l'avoir acheté hors de l'île, condition confirmée sur la ligne ; la revente d'un bien acheté à un fournisseur hors de l'île reste à 4 % (art. 251, I, 1°) ;
        - service non utilisé à Saint-Martin, à un preneur établi hors de l'île, jamais une nuitée, un repas, une location de véhicule ni un travail fait sur l'île (art. 252, II) ;
        - exonération des art. 253 et 253 bis, choisie point par point.
      - Hébergement : nuitée à 4 %, sans taxe de séjour, sauf pour un client qui atteste résider à Saint-Martin plus de 90 jours dans l'année (art. 253, II, 4°), jamais pour le mouillage d'un bateau de plaisance ; la liste des documents de l'établissement est l'état de ses clients et de la taxe (art. 264, VII).
      - Exigibilité : à l'encaissement, biens compris, sauf option de la société pour les débits, datée, en ajout seul, effective le premier jour du mois qui suit (art. 257), qui la compte au mois de la facture ; la TGCA de chaque encaissement d'une facture se calcule une fois, à son enregistrement, comme la TVA exigible d'un encaissement de services (voir « Charges et TVA ») : l'encaissement qui solde prend le reste, et un avoir rend la TGCA déjà comptée au prorata de ce qu'il annule de l'encaissé.
      - État de la TGCA : un état de la société, pour tous ses établissements de Saint-Martin, sur la page « TVA et TGCA », montré aux mêmes personnes que la TVA de la société (voir « Charges et TVA »).
        - Mensuel, ou trimestriel au choix quand la TGCA de l'année est inférieure à 2 000 € (art. 263), réglage daté, en ajout seul ; au trimestriel, l'« À faire » prévient le propriétaire quand la TGCA de l'année civile atteint 2 000 €, sans rien changer.
        - Il reprend, depuis les montants enregistrés, les lignes 01 à 11 du formulaire 46460, dont les nuitées d'un établissement « Hébergement » et les locations de véhicules d'un établissement « Location », marquées sur leur ligne, et les lignes sans TGCA par motif (06 art. 254 ; 07 art. 251, I, 2° et 3° ; 08 résidents ; 09 les autres) ; s'y ajoutent une ligne « Travaux de logements abordables, 2 % » et les achats et charges auprès de fournisseurs établis hors de Saint-Martin, HT et taxe de leurs pièces (art. 263, 5, b).
        - Arrondi, exception écrite (voir « Sommes enregistrées ») : chaque base et chaque taxe s'arrondit une fois à l'euro le plus proche, 0,50 € compté pour 1 €, depuis la somme en centimes des montants enregistrés ; la taxe due d'une ligne est la plus haute de sa TGCA enregistrée ainsi arrondie et de sa base arrondie × son taux, arrondie de même (art. 258 et 260, 2), les deux montrées côte à côte avec une phrase qui dit pourquoi.
        - Document de travail, en PDF et en Excel, jamais transmis : l'aide dit que la société le dépose au service des impôts de Saint-Martin et paie avant le 15 du mois suivant.
    - Saint-Barthélemy et Saint-Pierre-et-Miquelon : aucune taxe sur les ventes.
      - Un établissement « Hébergement » ajoute à la facture du séjour, jamais à une facture d'acompte, une ligne « Taxe de séjour (5 %) » hors chiffre d'affaires, une par document : la somme en centimes de ses nuitées, hors prestations annexes (petit-déjeuner, repas, transfert), quel que soit le nombre de personnes, × 5 ÷ 100, arrondie une fois au centime le plus proche, un demi-centime au centime supérieur.
      - Exonérés, par une case du document : à Saint-Barthélemy, le salarié saisonnier employé sur l'île et le titulaire d'une location de plus de six mois ; à Saint-Pierre-et-Miquelon, la personne domiciliée dans l'archipel. Quand une plateforme numérique collecte la taxe, la case « Taxe collectée par la plateforme » ne met aucune ligne, et la réservation n'entre pas dans l'état.
      - Le numéro d'enregistrement à 13 chiffres d'un meublé de tourisme ou d'une chambre d'hôtes se note sur l'établissement.
      - PILIQI établit l'état de chaque mois (nuitées, prix des nuitées, taxe), la taxe d'un document comptant au mois de l'arrivée, et suit son reversement, par mois à Saint-Barthélemy, par quatre mois à Saint-Pierre-et-Miquelon, sans rien transmettre.
    - Depuis ces collectivités, un service taxé là où il se rend (nuitée, repas, location de courte durée, transport de personnes, entrée à une manifestation, travaux sur l'île) se vend comme à tout client, et seul un service de la règle générale (conseil, informatique, publicité, études…) à un professionnel établi dans un territoire de la TVA prend la nature « Prestation à un professionnel établi dans un territoire de la TVA », jamais proposée sur une ligne de nuitée, de restauration, de chantier ni de location de courte durée.
      - Siège de la société hors des territoires de la TVA : « Autoliquidation », sans TVA, et à Saint-Martin, sans TGCA, « service non utilisé à Saint-Martin » avec le nom et l'adresse du client.
      - Siège dans un territoire de la TVA : vente refusée, avec « Ce service est soumis à la TVA française, car le siège de la société est en France : il ne se facture pas depuis cet établissement. » Le siège, imprimé sur chaque document, ne révèle aucun autre établissement.

- Ventes hors de France : les natures qui portent sur des biens ne se proposent et ne s'acceptent que dans un établissement qui vend des articles (« Revente d'articles » cochée ou article fabriqué à son catalogue) ; ailleurs, seules les natures qui ne portent pas sur des biens sont proposées et acceptées, et ni preuve d'export ou de livraison ni bordereau de détaxe n'existe.
  - Natures d'opération
    - La nature d'opération de la facture (vente en France, export vers un territoire tiers expédié par l'établissement, livraison vers un DOM, livraison intracommunautaire à un professionnel, vente à distance d'un bien expédié par l'établissement à un particulier d'un autre pays de l'Union, prestation à un professionnel de l'UE en autoliquidation, prestation à un professionnel établi dans un territoire tiers, et, dans un établissement « Chantiers », sous-traitance de travaux de construction en autoliquidation, pour un client assujetti entrepreneur principal) n'exonère que si toutes ses conditions sont réunies, dont un n° de TVA de l'UE valide sur VIES le jour même, consultation conservée.
    - Sinon la vente reste à la TVA française.
    - Territoire tiers (CIBS L. 112-2) : hors du territoire douanier de l'Union (Saint-Barthélemy et Saint-Pierre-et-Miquelon compris) ou exclu du champ de la TVA de l'Union (Saint-Martin compris), jamais un département d'outre-mer.
      - Un client professionnel des trois collectivités, sans n° de TVA de l'UE, prouve sa qualité par son SIREN ou, à Saint-Martin, par son numéro d'identification TGCA.
      - Dans un établissement de ces collectivités, la livraison intracommunautaire, la vente à distance dans l'Union, la prestation en autoliquidation de l'Union et la sous-traitance en autoliquidation ne se proposent pas, et seule s'y ajoute la « Prestation à un professionnel établi dans un territoire de la TVA » (voir « Taux de TVA ») ; à Saint-Martin, une vente vers un autre pays de l'Union est une expédition hors de Saint-Martin.
  - Vente à distance dans l'Union (décision du 08/12/2026)
    - Les ventes à distance de biens à des particuliers d'autres pays de l'Union restent à la TVA française tant qu'elles ne dépassent pas 10 000 € HT par année civile, comptés en centimes sur tous les établissements de la société.
    - PILIQI prévient à 8 000 € et refuse, avec un message clair, la vente qui ferait dépasser 10 000 € : au-delà, la TVA est celle du pays de destination, déclarée par le guichet unique (OSS), qu'un lot ajouté après l'étape 14 codera.
      - Dans un établissement, l'avertissement et le refus ne donnent aucun montant ni aucun autre établissement (« Les ventes à distance de la société approchent du seuil de 10 000 € HT de l'année. ») ; le cumul ne se lit que dans l'espace de la société, par qui voit la TVA de la société (lecture permise de `isolation-et-lectures.md`).
    - Exemple : 9 500 € vendus en Belgique et en Allemagne depuis janvier ; une commande de 800 € vers Liège est refusée (10 300 €), une commande de 400 € passe (9 900 €).
    - Une boutique en ligne en France vend comme tout établissement : ticket ou facture de l'établissement qui expédie, e-reporting des ventes aux particuliers.
  - Preuves d'export et de livraison
    - Les références des preuves d'export et de livraison sont enregistrées sur la facture, et celles qui manquent sont rappelées.
    - Un export vers un territoire tiers sans sa preuve de sortie (MRN ou CN23 ; vers Saint-Martin, qui est dans le territoire douanier de l'Union, aussi la référence du document de transport) est en orange dans l'« À faire » jusqu'au 30e jour après la date de la facture, puis en rouge à partir du 31e, en jours du calendrier de l'établissement ; c'est un rappel interne, qu'aucun délai légal n'impose.
    - Sans preuve de sortie 150 jours après la vente, une vente exonérée se régularise par un avoir sans retour en stock et une facture à la TVA française au même prix TTC, sauf si le client accepte de payer la TVA en plus.
    - Une expédition hors de Saint-Martin sans TGCA (art. 254) note la référence du document de transport, puis celle du document de débarquement ou d'importation à destination, avec les mêmes rappels ; sans preuve 150 jours après la vente, un avoir sans retour en stock et une facture à la TGCA de 4 % au même prix TTC.
    - Noter ces preuves, comme le n° du bordereau de détaxe, exige l'autorisation « noter les preuves d'exonération et les bordereaux de détaxe ».
    - Le propriétaire et les responsables de l'établissement l'ont toujours ; elle est précochée pour les vendeurs et les administrateurs, jamais pour les observateurs, à qui le propriétaire ou un responsable de l'établissement peut la cocher ; un cabinet lié ne l'a jamais.
  - Détaxe
    - Le ticket reste à la TVA française ; on note le n° du bordereau.
    - La TVA n'est régularisée qu'après le visa, dont la date se note sur la fiche du ticket par qui note les bordereaux, une fois par bordereau, inscrite au journal d'audit.
    - Jusque-là, le ticket attend son visa dans l'« À faire ».
