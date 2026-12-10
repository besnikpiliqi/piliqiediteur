# Étude de complétude · partie 4 : catalogue, clients, fournisseurs de la société, services, VIES

Faite les 09 et 10/12/2026 sur la maquette de la branche `claude/sauvegarde-maquette-cahier` (lue sans rien modifier) :
- les onze écrans de la partie 4 selon `PARTIES-ET-ECRANS.md` : 005, 031, 044 (Clients), 016, 038, 055 (Services), 017, 056 (Fournisseurs), 071 (Nouveau service), 072 (Nouveau fournisseur), 074 (Créer Client) ;
- les images 005, 016, 017, 056, 071, 072 et 074, vues ; 031, 044, 038 et 055, lues par leur code, qui est celui de 005 et 016 ;
- les écrans d'autres parties qui montrent un client, un fournisseur ou un service : 004 (Caisse), 067 (Créer Facture) et 073 (Nouvelle facture d'achat), vus ; 030, 043 et 066, lus par leur code ; la page des charges (080), lue par son code ;
- le code : `maquette/demo/app-clients.js` (en entier), `app-listes.js` (services et fournisseurs), `app-etab2.js` (formulaires et fiche d'un fournisseur), `app-auts.js` (autorisations), `app-real2.js` (fournisseur d'une charge), `app-real3.js` (graphiques), `app-etab.js` (devis) ;
- le cahier : `cahier/2-base-de-donnees` (`clients`, `fournisseurs`, `services`, `consultations_vies`, `adresses_reception_pdp`, les deux référentiels des autorisations, `0-index.md`), `cahier/4` (entrées D2, D10, R11, R13, R23, R25, Q2, tableau récapitulatif), `cahier/5` (lots L13, L14, L15) ;
- les règles `catalogue.md`, `isolation-et-lectures.md`, `ecrans.md`, `nouveau-piliqi.md`, `prix-et-tva.md`, `territoires-et-ventes-hors-de-france.md`, `documents-de-vente.md`, `facture-electronique.md`, `achats-et-stock.md`, `comptes-et-equipe.md`, `emails-audit-fichiers.md`, `paiements-et-avoirs.md`, `societe-et-etablissements.md`, `cabinets.md`, `caisse-et-clotures.md`, `charges-et-tva.md`, `tableau-de-bord.md`, `developpement.md` ;
- le modèle de l'étude : `etudes/partie-03.md`.

Numéros des écrans : l'étude suit la numérotation de la galerie, celle de la première table de `PARTIES-ET-ECRANS.md`. `ECRANS.md` en a une autre (005, 016 et 017 y sont 003, 014 et 015) ; l'étude la donne entre parenthèses la première fois, quand elle existe.

Repères utilisés dans tout le texte :
- M4.1 à M4.57 pour les manques ;
- D1 à D9 pour les nouvelles décisions de droit, à numéroter par le coordinateur dans `cahier/4` ; une entrée qui existe déjà dans `cahier/4` se cite toujours avec son fichier : « cahier/4 · D2 », « cahier/4 · R13 », jamais un « D2 » seul ;
- Q4.1 à Q4.8 pour les questions à l'éditeur ;
- N4.1 à N4.9 pour les écrans nouveaux à dessiner (N4.6 à N4.9 seulement selon une question) ;
- E4.1 à E4.12 pour l'analyse des écrans existants, qui ne se redessinent pas (décision de l'éditeur du 09/12/2026) : chaque entrée ne liste que ce qui leur manque ;
- F4.1 à F4.12 pour les défauts à proposer à l'éditeur : ce qui est faux, et non manquant, sur un écran existant ;
- C1 à C9 pour les contradictions ;
- [S1] à [S14] pour les sources.

## 1. En bref

- **Le partage est bien décidé ; la fiche d'un client est trop pauvre pour la facture de 2026.** Les règles fixent qui crée, modifie et archive, le client comptoir, les fournisseurs de la société et leur isolation. Il manque ce que la loi demande sur une facture (adresse exigée, adresse de livraison, bon de commande), le statut d'un client professionnel (non assujetti, entité publique), la preuve VIES complète, le lieu des services et les données personnelles des clients particuliers.
- **57 manques** : droit 17 (M4.1 à M4.17), besoins des professionnels 13 (M4.18 à M4.30), écrans et états 10 (M4.31 à M4.40), code 17 (M4.41 à M4.57).
- **Les plus lourds :**
  - une facture peut s'émettre sans l'adresse du client, et ni l'adresse de livraison ni le n° de bon de commande n'existent (M4.1 à M4.3, D1) ;
  - les règles de la facture électronique distinguent le client public et le professionnel non assujetti, mais aucune fiche ne le dit (M4.4, M4.5, D2) ;
  - VIES : seule une personne qui peut modifier le client vérifie, l'état « indisponible » n'existe pas, et un numéro XI d'Irlande du Nord passe pour des services (M4.7 à M4.9, D3, F4.11) ;
  - la page « Fournisseurs » de l'espace de la société, seule à archiver, n'est pas dessinée, et l'établissement archive à sa place (M4.31, N4.1, F4.2, F4.3) ;
  - la fiche d'un particulier n'a ni durée ni effacement, contre la liste fermée des effacements (M4.15, C1, Q4.6) ;
  - `clients`, `fournisseurs`, `services` et `consultations_vies` n'ont pas d'uuid dans `cahier/2` (M4.41, C7).
- **9 décisions de droit** (D1 à D9) et 3 compléments (cahier/4 · D2, cahier/4 · D10, cahier/4 · R13) :
  - D1 : nom et adresse du client exigés à l'émission d'une facture ; adresse de livraison et adresse de facturation quand elles diffèrent ; n° de bon de commande quand l'acheteur l'a donné ; tout figé à l'émission ;
  - D2 : un client professionnel est « assujetti », « non assujetti » ou « entité publique » ; l'entité publique a son SIRET, son code service et le n° d'engagement sur la facture ; un non assujetti sans SIREN est permis ;
  - D3 : VIES vérifié d'office à l'émission, le jour même, par qui émet ; preuve complète gardée ; pas d'exonération sans réponse valide du jour ; XI pour les biens seulement ;
  - D4 : délai de paiement d'un professionnel plafonné à 60 jours, ou 45 jours fin de mois ;
  - D5 : chaque service porte la catégorie de son lieu, la case « service électronique » et la case « prestation immatérielle » ; les frais accessoires suivent les biens ;
  - D6 : la société répond de son fichier clients, PILIQI est son sous-traitant ; durées, droits, zone « Notes » encadrée, export inscrit au journal d'audit ;
  - D7 : un fournisseur a son SIREN ; une facture reçue le reconnaît par son SIRET, sinon par un SIREN sans ambiguïté ;
  - D8 : « Pays ou territoire » choisi dans une liste, départements et collectivités d'outre-mer compris, jamais un code tapé ;
  - D9 : le SIREN de la société elle-même est refusé sur une fiche de client et de fournisseur.
- **8 questions** (Q4.1 à Q4.8), chacune avec mon choix par défaut :
  - Q4.1 : import des clients, des services et des fournisseurs par un fichier CSV, avec un aperçu ;
  - Q4.2 : pas de fusion des doublons, le doublon s'archive ;
  - Q4.3 : une adresse de livraison et un contact sur la fiche, l'adresse modifiable sur le document ;
  - Q4.4 : rien ne se copie d'un établissement à l'autre : on recrée ou on importe ;
  - Q4.5 : une autorisation nouvelle « Clients : exporter la liste », jamais précochée ;
  - Q4.6 : PILIQI propose dans l'« À faire » d'anonymiser une fiche de particulier inactive depuis 3 ans ; la société confirme ;
  - Q4.7 : la quantité d'une ligne reste entière, un service se vend à l'unité choisie (quart d'heure, heure) ;
  - Q4.8 : le cabinet reprend à la demande l'identité du dossier dans la fiche client de son établissement.
- **Écrans nouveaux à dessiner :** 5 (N4.1 à N4.5), plus N4.6 à N4.9 selon les questions.
- **Écrans existants :** 12 entrées analysées (14 images vues ou lues et 4 écrans en code seul) : 12 incomplètes, aucune complète. Aucun ne se redessine ; on n'y ajoute que ce qui manque.
- **Défauts à proposer à l'éditeur :** 12 (F4.1 à F4.12) : « magasin », archivage dans l'établissement, tuile « Hors de France » fausse pour Monaco, données de démonstration contradictoires, droits des services et des clients, XI pour les services, chiffres lus dans tous les documents.
- **9 contradictions** (C1 à C9), dont deux qui changent une règle : la liste fermée des effacements face au RGPD (C1) ; les noms des autorisations des fournisseurs, qui diffèrent dans quatre textes (C2).

## 2. Ce qui est complet

La partie 4 est bien décidée sur le partage : les clients, produits et services de chaque établissement, les fournisseurs de la société, le client comptoir, l'archivage, la recherche sans accents. Ce qui manque touche la loi de la facture, le statut du client, la preuve VIES, le lieu des services et les données personnelles.

| Point | Où c'est décidé | Où c'est dessiné | Conformité |
|---|---|---|---|
| Client professionnel établi en France : SIREN (9 chiffres) ou SIRET (14) ; à l'étranger : n° de TVA ou autre identifiant | `catalogue.md` | 074 et la création rapide ; messages de `clErreurs` (app-clients.js) | SIREN du client exigé sur la facture depuis le 01/09/2026 (cahier/4 · D2 ; [S1], lue) ; clé de contrôle : voir C5 |
| Client comptoir : jamais archivé, ni listé, ni consulté, jamais relancé | `catalogue.md`, `documents-de-vente.md` | 004 (« Client comptoir » par défaut), absent de 005 | — |
| Une fiche ne se supprime pas : elle s'archive, se restaure et reste sur ses documents ; un service se retire de la caisse | `catalogue.md` ; `cahier/2`, `services` (S89) | 005 (filtre « Archivés »), 016 (« Proposé à la caisse »), 071 | Voir C1 pour les particuliers |
| Mode de paiement préféré présélectionné à l'encaissement | `catalogue.md` | 074 | Liste incomplète (E4.2) |
| Relances automatiques aux seuls professionnels, sauf « Relancer aussi les particuliers » ; jamais de pénalités ni d'indemnité de 40 € pour un particulier | `catalogue.md`, `documents-de-vente.md` | Partie 7 (027, 065) | Indemnité forfaitaire réservée aux professionnels : L. 441-10 du code de commerce [S9], résumé |
| Recherche sans casse ni accents | `catalogue.md` ; `cahier/2`, `0-reglages-et-fonctions-de-la-base.md` | 005 (« Nom, SIREN, n° de TVA, e-mail ») | — |
| Création d'un client depuis la vente, dans une fenêtre, par toute l'équipe autorisée | `catalogue.md` | 004, 066, 067 (bouton « + ») ; fenêtre en code (`clCreationRapide`) | — |
| Alerte de doublon (même SIREN, même n° de TVA, même e-mail ou même nom), archivé compris | Maquette seulement (`clDoublon`) | 074, en code | Pas de règle : voir Q4.2 |
| Fournisseurs de la société, proposés dans chaque établissement ; créés et modifiés dans l'établissement, archivés par la seule page de la société ; SIRET unique dans la société, deux messages ; « Créée dans » ; fiche d'établissement sans autre établissement | `catalogue.md`, `isolation-et-lectures.md` ; `cahier/2`, `fournisseurs` (déclencheurs `fournisseurs_archives_par_la_societe`, `fournisseurs_jamais_ecrits_par_un_comptable`) ; plan L14 | 017, 056, 072 ; page de la société non dessinée (N4.1) | Défauts F4.2, F4.3 |
| Saint-Martin : n° TGCA et engagement « stock » daté sur la fiche d'un client professionnel | `catalogue.md`, `territoires-et-ventes-hors-de-france.md`, `documents-de-vente.md` | Non (N4.4, E4.2) | CGI de Saint-Martin, art. 264, cité par les règles ; non relu |
| Service : « Travaux dans un logement » (Chantiers) et « Opération métier » (avocat, auteur, artiste-interprète) | `catalogue.md`, `societe-et-etablissements.md` | Non (E4.6) | cahier/4 · D6 |
| Natures d'opération ; n° de TVA de l'Union valide sur VIES le jour même, consultation conservée | `territoires-et-ventes-hors-de-france.md` ; `cahier/2`, `consultations_vies` (ajout seul) | 067 (« Nature de l'opération ») ; onglet « Vérifications VIES » de la fiche, en code | BOI-TVA-CHAMP-30-20-10 du 01/07/2026, § 100 [S2] : n° valide « à la date de l'opération » |
| Factures aux clients publics et aux professionnels non assujettis hors plateforme ; message « déposer sur Chorus Pro » | `facture-electronique.md` | Non (E4.10) | FAQ des collectivités locales du 03/12/2026 [S5], résumé |
| Fiche client du cabinet créée depuis la lettre de mission, identité légale du client lié copiée | `cabinets.md`, `isolation-et-lectures.md` | Non | Voir Q4.8 |
| Exports CSV et XLSX, apostrophe devant une formule, inscrits au journal d'audit | `emails-audit-fichiers.md` | Non dans 005 (E4.1) | — |
| Le cabinet ne voit jamais les fiches des clients, des fournisseurs, des produits ni des services | `cabinets.md`, `comptes-et-equipe.md` ; `GESTES_CLIENTS_LECTURE` (maquette) | — | — |

## 3. Ce qui manque

Chaque manque dit ce qui manque, puis où l'étude le traite : décision de droit (D), question à l'éditeur (Q), écran nouveau (N), fonctionnalité à ajouter à un écran existant (E), défaut (F), contradiction (C), tables et gestes (section 3.4).

### 3.1 Droit

- **M4.1 · L'adresse du client n'est exigée nulle part.** 074 n'oblige que le nom, le type et le pays. Une facture d'un particulier connu par son seul téléphone s'émet donc sans adresse. Or la facture porte « le nom complet et l'adresse » du client (CGI, annexe II, art. 242 nonies A, I, 2°, texte non relu [S14]) et le code de commerce le nom et l'adresse des parties (L. 441-9 [S8], résumé). Aucune règle ne le dit. → D1, E4.2, E4.10.
- **M4.2 · L'adresse de livraison n'existe ni sur la fiche ni sur le document.** Elle est l'une des quatre mentions nouvelles « si elle diffère » (cahier/4 · D2), et une donnée de la facture électronique « attendue à compter » du 01/09/2027 [S1]. Elle sert aussi à cocher d'office « Livraison ou exécution en Corse » (`prix-et-tva.md`), qui n'a donc pas de source. → D1, complément de cahier/4 · D2, E4.2, E4.10.
- **M4.3 · Ni l'adresse de facturation ni le n° de bon de commande.** Le code de commerce exige l'adresse de facturation quand elle diffère, et le numéro du bon de commande « lorsqu'il a été préalablement établi par l'acheteur » (L. 441-9, ordonnance n° 2019-359, en vigueur le 01/10/2019 [S8], résumé). Les « références d'acheteur » des paramètres de l'établissement sont les siennes, pour les factures qu'il reçoit (`societe-et-etablissements.md`), pas celles de ses clients. → D1, E4.10.
- **M4.4 · Le statut du client professionnel n'existe pas.** `facture-electronique.md` sort de la plateforme « les clients publics et les professionnels non assujettis », et met le non assujetti dans l'e-reporting comme un particulier ; la fiche n'a que « Particulier » ou « Professionnel ». → D2, E4.2.
- **M4.5 · Le client public n'a ni SIRET exigé, ni code service, ni n° d'engagement.** Une facture à une entité publique porte le numéro du bon de commande, ou la référence du contrat ou le n° d'engagement, et le code du service chargé du paiement (code de la commande publique, D. 2192-2 [S6], résumé) ; le SIRET est obligatoire et une facture sur un SIRET fermé est rejetée par Chorus Pro [S5]. → D2, E4.10.
- **M4.6 · Un professionnel établi en France sans SIREN ne peut pas être créé.** La règle exige le SIREN ou le SIRET. Une petite association sans salarié ni activité fiscale n'en a pas toujours ; elle n'est pas assujettie et doit pouvoir recevoir une facture. → D2.
- **M4.7 · La preuve VIES et son moment ne sont pas fixés.** La règle dit « valide sur VIES le jour même, consultation conservée ». Elle ne dit pas qui vérifie, ni quand, ni ce qui se garde. La maquette ne vérifie que par un geste manuel de qui peut modifier le client (« Vérifier sur VIES demande de pouvoir modifier ce client. ») : le vendeur qui émet une livraison intracommunautaire ne peut pas l'obtenir. Le n° de consultation n'existe que si le demandeur donne son propre n° de TVA [S3, résumé des guides] ; le nom et l'adresse ne sont pas toujours renvoyés [S3]. → D3, C9, N4.3, E4.3.
- **M4.8 · « VIES indisponible » n'a pas de règle.** La Commission prévient que le service s'arrête parfois, le temps des sauvegardes nationales [S3]. Une société sans n° de TVA (franchise, Saint-Martin) n'obtient pas de n° de consultation. → D3.
- **M4.9 · Un n° XI d'Irlande du Nord passe pour tout.** `TVA_UE` le contient et `clVerifiable` le vérifie pour toute nature. Il ne vaut que pour les biens ; pour les services, l'Irlande du Nord suit le Royaume-Uni [S7], résumé : un service à ce client est une prestation à un professionnel établi dans un territoire tiers. La Grèce s'écrit EL, jamais GR. → D3, F4.11.
- **M4.10 · Le délai de paiement d'un professionnel va jusqu'à 365 jours.** Entre professionnels, le délai convenu ne dépasse pas 60 jours après la facture, ou 45 jours fin de mois s'il est écrit au contrat (code de commerce, L. 441-10 [S9], résumé). → D4, E4.2.
- **M4.11 · Le lieu d'un service n'est pas classé.** Les règles traitent à part la nuitée, le repas, la location de courte durée, le transport de personnes, l'entrée à une manifestation et les travaux sur un immeuble, et refusent certaines natures sur ces lignes (`territoires-et-ventes-hors-de-france.md`). La fiche n'a qu'une case « Lieu fixé par la loi » (`lieu_specifique`), sans dire lequel. → D5, C8, E4.6.
- **M4.12 · Rien ne marque un service électronique, de télécommunication ou de radiodiffusion.** Ces services comptent dans le seuil de 10 000 € des ventes à distance (cahier/4 · D10) ; PILIQI ne peut pas les compter. → D5, C6, complément de cahier/4 · D10.
- **M4.13 · Une prestation immatérielle à un particulier établi hors de l'Union n'a pas de nature.** Publicité, conseil, informatique, cession de droits : leur lieu n'est pas en France pour un preneur non assujetti établi hors de l'Union (ancien art. 259 B du CGI ; BOI-TVA-CHAMP-20-50-50 [S10], résumé ; article du CIBS non trouvé). PILIQI les taxerait à tort. La catégorie E ou O d'une prestation à un professionnel hors de l'Union reste celle de cahier/4 · Q2. → D5.
- **M4.14 · Les frais de livraison et accessoires n'ont pas de règle.** 071 dit « Facturés avec des biens, ils suivent leur taux de TVA ; seuls, le taux choisi ici. » ; aucune règle ne fixe le taux quand les biens ont plusieurs taux. La facture électronique transmettra les majorations de prix (frais de transport) dès le 01/09/2027 [S1]. → D5.
- **M4.15 · La fiche d'un particulier n'a ni durée, ni information, ni droits.** Le référentiel de la CNIL garde les données du client pendant la relation, puis en archive intermédiaire pour une obligation légale ; il recommande d'« éviter les zones de commentaires libres ou les encadrer strictement » [S4], lu. La fiche a un champ « Notes » libre, et aucune règle ne dit comment la société répond à une demande d'accès, de portabilité ou d'effacement d'un client. → D6, C1, Q4.6, N4.5.
- **M4.16 · Un fournisseur n'a pas de SIREN.** La facture électronique porte le SIREN du fournisseur, obligatoire, et son pays [S1] ; le SIRET n'y est pas toujours. Or la règle reconnaît un fournisseur « par son SIRET parmi les fournisseurs de la société ». → D7, E4.8.
- **M4.17 · Le client établi à Monaco n'est tranché par aucune règle.** Sa vente suit la TVA française ; il n'a pas de SIREN ; on ne sait pas s'il reçoit une facture électronique ou s'il entre dans l'e-reporting (CGI, art. 290, I, 4°, a, cité par un cabinet de conseil [S13], non relu). Seul l'achat à Monaco a sa règle (`achats-et-stock.md`). → complément de cahier/4 · R13 (question au professionnel), D8.

### 3.2 Besoins des professionnels

- **M4.18 · Le commerçant qui arrive d'un autre logiciel a des centaines de clients.** Les taper un à un est un frein à l'arrivée. Aucun import n'existe, ni pour les services ni pour les fournisseurs. → Q4.1, N4.7.
- **M4.19 · Les doublons arrivent quand même.** L'alerte de 074 avertit, mais deux fiches du même client portent chacune des documents. → Q4.2.
- **M4.20 · L'artisan livre ou intervient ailleurs qu'au domicile ; l'entreprise a un service comptable et un acheteur.** Une seule adresse et aucun contact nommé (« Contact » de 005 n'est que le téléphone et l'e-mail). → Q4.3, D1.
- **M4.21 · Un client passe d'un établissement à un autre de la société.** L'isolation interdit de le voir ailleurs ; rien n'aide à le recréer. → Q4.4.
- **M4.22 · Le comptable ou l'assureur demande la liste des clients.** La règle des exports existe ; 005 n'a pas de bouton, et aucune règle ne dit qui peut sortir un fichier de données personnelles. → E4.1, Q4.5.
- **M4.23 · Les professionnels paient souvent « à 45 jours fin de mois ».** La fiche n'a que des jours. → D4, E4.2.
- **M4.24 · Le restaurateur encaisse en titres-restaurant, l'hôtelier en chèques-vacances.** Le mode préféré de la fiche ne propose que virement, chèque, espèces, carte et prélèvement (`CL_MODES`), alors que `paiements-et-avoirs.md` en connaît d'autres. → E4.2.
- **M4.25 · Qui a changé l'adresse de ce client, et quand ?** La règle inscrit au journal d'audit chaque écriture d'un fournisseur, rien pour un client ni pour un service ; la fiche ne montre aucune date de modification. → E4.3, M4.50.
- **M4.26 · Le plombier facture 1 h 30 de main-d'œuvre.** La quantité d'une ligne est entière (`QuantiteEntiere`, plan L16). → Q4.7.
- **M4.27 · Le cabinet facture ses honoraires à un client lié qui déménage son siège.** Sa fiche client a copié l'identité à la création ; rien ne la reprend ensuite. → Q4.8.
- **M4.28 · L'établissement de Saint-Martin doit noter le n° TGCA de son client et son engagement « stock ».** La règle existe ; aucun champ ni aucune fenêtre. → N4.4, E4.2, E4.3.
- **M4.29 · L'artisan du bâtiment et l'avocat ne trouvent pas leurs cases sur la fiche d'un service.** « Travaux dans un logement » et « Opération métier » manquent à 071. → E4.6.
- **M4.30 · Le commerçant crée son fournisseur en saisissant l'achat.** La règle le permet ; 073 n'a qu'une liste « Choisir », sans bouton « + ». → E4.11.

### 3.3 Écrans et états

- **M4.31 · La page « Fournisseurs » de l'espace de la société n'existe pas.** Seule elle archive et restaure, montre « Créée dans » et les achats de chaque établissement ; le plan L14 la marque « Attend l'écran de la maquette ». → N4.1, N4.2.
- **M4.32 · Quatre écrans existent en code, sans image.** La fiche d'un client (`pgClient`, ses onglets et sa section VIES), la fenêtre de création rapide (`clCreationRapide`), la fiche d'un fournisseur dans l'établissement (`pgFournisseur`) et les formulaires de modification. Ils se capturent tels quels pour l'acceptation, puis reçoivent ce qui leur manque. → E4.3, E4.4, E4.8.
- **M4.33 · L'établissement archive un fournisseur.** La fiche de 017 a « Archiver » et « Restaurer » ; la liste montre la tuile « Archivés » et leur filtre. → F4.2, F4.3, C2.
- **M4.34 · « Magasin » partout.** Menu « Charges du magasin », rôle « Responsable du magasin de Montreuil », aide « délai par défaut du magasin », mot « Magasin » à côté du logo. → F4.1.
- **M4.35 · Les encadrés « Proposé » sont des notes de maquette.** « n'existent pas encore dans PILIQI » (005, 017, 056) ne doit pas passer dans le code. → F4.9.
- **M4.36 · Les messages du module sont épars ou absents.** Adresse manquante, Chorus Pro, VIES indisponible, XI, délai trop long, SIREN de la société elle-même. → section 6, « Messages et « À faire » du module ».
- **M4.37 · Les états des listes ne sont pas dessinés.** Société pas encore validée (les fiches se créent, rien ne se vend), établissement fermé ou société suspendue (lecture seule), compte sans « Clients : créer » (aucun bouton), observateur (lecture seule), fiche archivée ouverte depuis un ancien document. → E4.1, E4.5, E4.7.
- **M4.38 · 071 est un formulaire de l'ancien style, sans les cases des règles.** → E4.6.
- **M4.39 · La création rapide depuis la vente ne sait rien d'un professionnel étranger ni d'une entité publique.** → E4.4.
- **M4.40 · Le fournisseur d'une charge propose des noms dont l'origine n'est pas bornée.** La liste de 080 mêle les noms des charges déjà saisies et les fiches (`fournisseursProposes`, app-real2.js) ; l'aide dit « un fournisseur de vos établissements ». → E4.12, F4.12.

### 3.4 Pour le lot du code

Ce que le code de PILIQI devra créer, en plus du plan (lots L13, L14, L15). Rien ne s'ajoute à la base JavaScript de la maquette, qui est arrêtée. Chaque table d'un établissement utilise `BelongsToEtablissement`, chaque table d'une société `BelongsToSociete` ; chaque référence est une clé composée vers l'unicité (`etablissement_id`, `id`) ou (`societe_id`, `id`) ; chaque table nouvelle ou changée entre dans `php artisan app:verifier-isolation` (protocole, points 2 et 6).

**Principe commun des fiches.** Chaque fiche (client, service, fournisseur) :
- a un `uuid` tiré au hasard, seule désignation qui sort de la base (`isolation-et-lectures.md`) ;
- se relit dans l'établissement actif (client, service) ou dans la société active (fournisseur) avant toute écriture, par son uuid (protocole, point 2) ;
- inscrit chaque création, modification, archivage, restauration et export au journal d'audit, avec la valeur avant et après ;
- garde `cree_par`, `cree_par_nom`, `modifie_par`, `modifie_par_nom` (figés à l'écriture), comme `fournisseurs` le fait déjà.

| Repère | Table ou colonne | Ce qui manque | Isolation | Unicités | Jeton |
|---|---|---|---|---|---|
| M4.41 | `clients`, `fournisseurs`, `services`, `consultations_vies` | Colonne `uuid` (C7). | Existante | `uuid` unique dans toute la base (clé d'accès, `0-index.md`) | — |
| M4.42 | `clients` | `statut_pro` (`assujetti`, `non_assujetti`, `entite_publique`, nul pour un particulier) et contrôle ; `sans_siren` (booléen, seulement pour `non_assujetti`, D2) ; `code_service` (entité publique) ; `adresse_livraison`, `complement_livraison`, `code_postal_livraison`, `ville_livraison`, `pays_livraison` ; `adresse_facturation_*` (même découpage) ; `nom_contact` (Q4.3) ; `delai_fin_de_mois` (booléen, D4) et contrôle `delai_paiement_jours <= 60` quand `type_client = 'professionnel'` (D4) ; `numero_tgca` ; `nom_normalise` (recherche) ; `notes` limitées à 1 000 caractères (D6) ; `anonymise_le` (Q4.6) ; colonnes communes. Contrôle : pays dans la liste de D8 ; SIREN refusé quand il est celui de la société (déclencheur, D9). | `BelongsToEtablissement` (existant) | (`etablissement_id`, `id`) existante ; aucune unicité du SIREN ou de l'e-mail : l'alerte de doublon avertit sans refuser (Q4.2) | `client.creer`, `client.modifier` |
| M4.43 | `engagements_stock_clients` (nouvelle, Saint-Martin) | id, uuid, `etablissement_id`, `client_id`, `engage_le` (date), `note_par`, `note_par_nom`, `created_at`, `annule_id`, `motif_annulation`. Ajout seul (déclencheur). Seulement dans un établissement de Saint-Martin, pour un client professionnel qui a un `numero_tgca`. | `BelongsToEtablissement` ; (`etablissement_id`, `client_id`) → `clients` | (`etablissement_id`, `id`) | `client.engagement_stock.noter`, `.annuler` |
| M4.44 | `factures`, `avoirs`, `devis` | Colonnes figées à l'émission : `client_adresse_livraison` (texte figé), `client_adresse_facturation`, `reference_acheteur` (n° de bon de commande, n° d'engagement ou référence du contrat), `code_service`, `client_statut_pro`, `client_pays`. Contrôle à l'émission d'une facture ou d'un avoir sur facture : nom et adresse du client non vides (D1) ; pour une entité publique, SIRET de 14 chiffres (D2). | Existante | — | Ceux de l'émission (inchangés) |
| M4.45 | `consultations_vies` | `pays` (code VIES, EL pour la Grèce), `numero_tva_demandeur` (nul quand la société n'en a pas), `etat` (`valide`, `invalide`, `indisponible`, `erreur`), `nom_communique` et `adresse_communiquee` (booléens), `motif` (`emission`, `manuelle`), `document_id` nul (facture qui l'a demandée). `valide` reste, égal à `etat = 'valide'`. | Existante | (`etablissement_id`, `id`) | `client.vies.verifier` ; à l'émission, le jeton de l'émission |
| M4.46 | `services` | `categorie_lieu` (`regle_generale`, `immeuble`, `restauration`, `hebergement`, `location_courte_duree`, `transport_personnes`, `manifestation`) au lieu de `lieu_specifique` ; `service_electronique` (booléen, seulement en `regle_generale`) ; `prestation_immaterielle` (booléen, idem) ; `travaux_logement` (Chantiers) ; `operation_metier` ; `frais_accessoires` (existant) ; `unite` (code d'unité de la facture électronique, « unité » par défaut, à relire chez SUPER PDP) ; `nom_normalise` (existant) ; colonnes communes. | `BelongsToEtablissement` (existant) | (`etablissement_id`, `nom_normalise`) existante | `service.creer`, `service.modifier` |
| M4.47 | `fournisseurs` | `siren` (9 chiffres, clé de contrôle), contrôle : le SIRET commence par le SIREN ; `pays` dans la liste de D8 ; SIREN et SIRET de la société elle-même refusés (D9). | `BelongsToSociete` (existant) | (`societe_id`, `siret`) existante ; aucune unicité du SIREN (plusieurs SIRET d'un même fournisseur) | `fournisseur.creer`, `fournisseur.modifier`, `societe.fournisseur.archiver`, `.restaurer` |
| M4.48 | `totaux_clients` (nouvelle) | id, `etablissement_id`, `client_id`, `annee`, `facture_ttc_centimes`, `a_encaisser_centimes`, `en_retard_centimes`, `credit_avoir_centimes`, `dernier_document_le`, `derniere_activite_le` (dernier document, paiement ou modification, pour D6). Tenue dans la transaction de chaque émission, paiement, avoir et contre-passation. La liste 005, la fiche et le graphique « Meilleurs clients » la lisent (règle de vitesse, `developpement.md`). | `BelongsToEtablissement` ; (`etablissement_id`, `client_id`) → `clients` | (`etablissement_id`, `client_id`, `annee`) | — (écrite par les gestes de vente) |
| M4.49 | `totaux_fournisseurs` (nouvelle) | id, `societe_id`, `etablissement_id`, `fournisseur_id`, `annee`, `achats_ttc_centimes`, `derniere_facture_le`. Tenue à la validation d'un achat et d'un avoir fournisseur. L'établissement ne lit que sa ligne ; la page de la société, celles des établissements de la portée du compte. | `BelongsToEtablissement` ; (`societe_id`, `fournisseur_id`) → `fournisseurs` | (`etablissement_id`, `fournisseur_id`, `annee`) | — |
| M4.50 | Journal d'audit des clients et des services | Chaque écriture d'un client ou d'un service, chaque vérification VIES manuelle, chaque export de la liste ou des données d'un client (D6), chaque anonymisation (Q4.6). | Celui de la société, filtré par établissement | — | — |
| M4.51 | Recherche | Index sur `sans_casse_ni_accents(nom)` et sur SIREN, n° de TVA, e-mail et téléphone des clients ; sur nom, SIREN, SIRET et n° de TVA des fournisseurs ; servie par le serveur, sans rien retenir (plan L13, S57). | Filtre explicite par établissement ou par société | — | — |
| M4.52 | Lecture de l'annuaire | À l'émission d'une facture à un client assujetti établi en France, SUPER PDP trouve son adresse de réception par son SIREN [S12] ; PILIQI ne garde ni ne montre cette adresse sur la fiche. Un client absent de l'annuaire fait échouer la transmission, avec le message de la section 6. | Appel par la connexion de la société | — | Celui de l'émission |
| M4.53 | Gestes absents du plan | Voir le tableau ci-dessous. | — | — | — |
| M4.54 | Jetons | Chaque geste qui écrit une fiche, une vérification ou un engagement porte un jeton unique lié au contenu de la demande : deux créations répétées après une réponse perdue ne font qu'une fiche (plan L13). | — | — | tous les gestes ci-dessous |
| M4.55 | Tâches planifiées | Voir la liste ci-dessous. | Chaque tâche filtre par établissement | — | — |
| M4.56 | `app:verifier-isolation` | Ajouter `engagements_stock_clients`, `totaux_clients`, `totaux_fournisseurs` ; vérifier les colonnes `uuid` ; vérifier qu'aucune consultation VIES ne vise un client d'un autre établissement (requête existante) et qu'aucun total de fournisseur ne vise un fournisseur d'une autre société. | — | — | — |
| M4.57 | Concurrence | Deux créations du même SIRET de fournisseur dans deux établissements (plan L14) ; deux modifications d'une même fiche : verrou sur la ligne, la seconde reçoit « Cette fiche vient d'être modifiée par une autre personne : rechargez la page. » ; deux vérifications VIES du même numéro le même jour : une seule consultation gardée par émission. Tests du groupe `concurrence`. | — | — | — |

**M4.53 · Gestes à ajouter au plan.** Le plan nomme les écrans et les autorisations, pas les gestes. Chacun a sa garde, son jeton et son entrée au journal d'audit :

| Geste | Écran | Jeton | Note |
|---|---|---|---|
| `client.creer`, `client.modifier` | 074, E4.3, E4.4 | oui | Garde `client.create` ou `client.update` (référentiel, C4). |
| `client.archiver`, `client.restaurer` | 005, E4.3 | oui | Garde `client.archiver`. |
| `client.vies.verifier` | N4.3 | oui | Manuel : qui peut modifier le client ou émettre une facture (D3). |
| `client.engagement_stock.noter`, `.annuler` | N4.4 | oui | Saint-Martin seulement. |
| `client.exporter_liste` | 005 | oui | Garde de Q4.5 ; journal d'audit. |
| `client.donnees.exporter` | N4.5 | oui | Accès et portabilité (D6) ; journal d'audit. |
| `client.anonymiser` | N4.5, N4.6 | oui | Selon Q4.6 ; propriétaire et responsable seulement. |
| `client.importer` | N4.7 | oui | Selon Q4.1. |
| `service.creer`, `service.modifier`, `service.retirer`, `service.remettre` | 071, 016 | oui | Le prix de référence demande aussi `vente.remises_et_prix` (plan L15). |
| `fournisseur.creer`, `fournisseur.modifier` | 072, 073 (fenêtre), E4.8 | oui | Garde `fournisseur.create` ou `fournisseur.update` avec `fournisseur.view` (C2). |
| `societe.fournisseur.creer`, `.modifier`, `.archiver`, `.restaurer` | N4.1, N4.2 | oui | Garde `societe.fournisseurs.gerer`. |
| Filtres, tris, onglets, colonnes, bulles « i » | Toutes les listes et fiches | non | Affichage seul, sans appel au serveur ; la recherche et la page suivante appellent le serveur (plan L13). |

**M4.55 · Tâches planifiées** (chacune filtre explicitement par établissement, protocole, point 2) :
- chaque nuit, selon Q4.6 : les fiches de particuliers dont `derniere_activite_le` a plus de 3 ans entrent dans la liste « Fiches à anonymiser » de l'établissement (option a), ou s'anonymisent (option b) ;
- aucune tâche pour VIES : la vérification se fait à l'émission (D3).

**Tests à ajouter à ceux du plan** (le plan en liste déjà pour L13, L14 et L15) :
- émission d'une facture sans adresse du client : refusée ; avec voie, code postal et ville : permise ; ticket sans client : permis (D1) ;
- adresse de livraison égale à celle du client : non imprimée ; différente : imprimée et figée ; changer la fiche après l'émission ne change pas la facture ;
- client « entité publique » sans SIRET : refusé ; avec un SIRET de 13 chiffres : refusé ; facture émise : hors plateforme, avec le message de Chorus Pro ; « non assujetti » sans SIREN avec la case : permis ; « assujetti » sans SIREN : refusé (D2) ;
- VIES : émission d'une livraison intracommunautaire avec une consultation valide du jour : exonérée ; d'hier : nouvelle consultation ; réponse « indisponible » : refusée en exonération, permise avec la TVA française ; n° XI pour une livraison de biens : permis ; pour une prestation en autoliquidation : refusé ; n° GR : refusé, EL demandé (D3) ;
- délai de 60 jours pour un professionnel : permis ; 61 : refusé ; 45 jours fin de mois : permis ; 365 jours pour un particulier : permis (D4) ;
- service « Hébergement » : la nature « Prestation à un professionnel établi dans un territoire de la TVA » refusée sur sa ligne ; service électronique vendu à un particulier belge : compté dans le cumul des ventes à distance ; prestation immatérielle à un particulier suisse : hors de France ; à un particulier belge : TVA française (D5) ;
- SIREN de la société elle-même sur une fiche de client ou de fournisseur : refusé, même par une requête forgée (D9) ;
- isolation : un client, un service ou une consultation VIES d'un autre établissement n'existe pas (« Page introuvable. ») ; une fiche désignée par un `id` au lieu d'un uuid : introuvable ; un fournisseur archivé n'apparaît dans aucun établissement, ni dans la liste ni dans la fenêtre de 073 ; un administrateur d'une sélection ne lit aucun total de fournisseur d'un établissement hors de sa portée ; l'export d'un établissement ne contient que ses clients ;
- concurrence : M4.57 ;
- navigateur : chaque geste de N4.1 à N4.5 (et de N4.6 à N4.9 selon les questions), chaque fonctionnalité ajoutée aux écrans existants (E4.1 à E4.12), chaque défaut corrigé (F4.1 à F4.12).

## 4. Décisions de droit

Neuf décisions nouvelles, D1 à D9, prêtes à copier dans `cahier/4-a-faire-verifier-par-un-professionnel.md` sous les numéros que le coordinateur leur donnera (le prochain numéro libre est R38 ; les repères D1 à D9 de cette étude sont locaux). Elles suivent les rubriques demandées : Question, Décision de Claude, Pourquoi, Ce que PILIQI fait, Sources, État. Suivent trois compléments d'entrées existantes (cahier/4 · D2, cahier/4 · D10, cahier/4 · R13) et les lignes du tableau récapitulatif. L'effacement d'une fiche de particulier n'est pas décidé ici : la liste fermée des effacements est une décision de l'éditeur (C1, Q4.6).

### Texte de D1

```markdown
## D1 · Identité, adresses et références du client sur une facture

**Question.** Que doit porter une facture sur son client, et que PILIQI exige-t-il avant de l'émettre ?

**Décision de Claude : le nom et l'adresse du client sont exigés à l'émission de toute facture et de tout avoir sur facture ; l'adresse de livraison et l'adresse de facturation s'impriment quand elles diffèrent ; le n° de bon de commande donné par l'acheteur s'imprime ; tout est figé à l'émission.**

**Pourquoi**

- La facture porte le nom complet et l'adresse du client (CGI, annexe II, art. 242 nonies A, I, 2°) ; le code de commerce, le nom des parties, leur adresse, l'adresse de facturation si elle est différente et le numéro du bon de commande établi par l'acheteur (L. 441-9, depuis le 01/10/2019).
- L'adresse de livraison, si elle diffère, est l'une des quatre mentions nouvelles (cahier/4 · D2) ; la facture électronique la transmet à compter du 01/09/2027.
- Un ticket n'identifie pas son client : rien ne change pour lui.
- Exiger l'adresse à la création gênerait la vente au comptoir d'un client connu par son téléphone ; l'exiger à l'émission suffit.

**Ce que PILIQI fait**

1. À l'émission d'une facture ou d'un avoir sur facture, PILIQI refuse un client sans nom, voie, code postal (sauf à l'étranger, où il est facultatif) et ville : « Ajoutez l'adresse du client sur sa fiche : une facture la porte toujours. » Le brouillon reste.
2. La fiche porte, facultatives, une adresse de livraison et une adresse de facturation. Le document les reprend, modifiables jusqu'à l'émission ; l'adresse de livraison sert à cocher d'office « Livraison ou exécution en Corse » (code postal en 20).
3. Le PDF imprime « Adresse de livraison » et « Adresse de facturation » sous le bloc du client, seulement quand elles diffèrent de son adresse.
4. Le document a un champ facultatif « Votre référence (n° de commande) », imprimé et transmis dans la facture électronique.
5. Le nom, les adresses, les identifiants, le statut et la référence sont figés à l'émission (règle existante).
6. Règles : à écrire dans `documents-de-vente.md` (« Mentions », « PDF ») et `catalogue.md`.

**Sources**

- CGI, annexe II, art. 242 nonies A, modifié par le décret n° 2022-1299 : texte non relu (Légifrance refuse la lecture automatique, 10/12/2026) ; connu par cahier/4 · D2 et des résumés.
- Code de commerce, L. 441-9, ordonnance n° 2019-359 : résumés (Lefebvre Dalloz, CMS), lus le 09/12/2026 ; texte non relu (Légifrance, 403).
- « Données de facture à transmettre à l'administration », impots.gouv.fr, mise à jour d'août 2026 : adresse de livraison « attendue à compter » du 01/09/2027 ; SIREN et pays du client dès le 01/09/2026 (lue le 09/12/2026).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 4). Règles à compléter. Maquette à mettre à jour (E4.2, E4.10). À faire confirmer : qu'une adresse sans code postal suffit pour un client établi à l'étranger ; que l'adresse du siège d'un client professionnel n'est pas exigée quand l'adresse donnée est celle d'un de ses établissements. Réponse d'un professionnel : en attente.
```

### Texte de D2

```markdown
## D2 · Statut d'un client professionnel : assujetti, non assujetti, entité publique

**Question.** Comment PILIQI sait-il qu'une facture va à une entité publique ou à un professionnel non assujetti, qui restent hors de la plateforme, et que doit porter la facture d'une entité publique ?

**Décision de Claude : la fiche d'un client professionnel établi en France porte son statut, « Entreprise assujettie à la TVA » par défaut, « Professionnel non assujetti » ou « Entité publique » ; l'entité publique a son SIRET exigé, son code service, et sa facture le n° d'engagement ou de bon de commande.**

**Pourquoi**

- Les règles sortent de la plateforme les factures aux clients publics et aux professionnels non assujettis, et mettent le non assujetti dans l'e-reporting comme un particulier (`facture-electronique.md`) : sans le statut, PILIQI ne peut pas les appliquer.
- Une facture à une entité publique porte le numéro du bon de commande, ou la référence du contrat ou le n° d'engagement, et le code du service chargé du paiement (code de la commande publique, D. 2192-2) ; le SIRET y est obligatoire, et une facture sur un SIRET fermé est rejetée.
- Une association sans salarié ni activité fiscale peut ne pas avoir de SIREN ; non assujettie, elle n'entre pas dans la facture électronique.

**Ce que PILIQI fait**

1. « Statut » s'affiche pour un professionnel établi en France ; « Entreprise assujettie à la TVA » est choisi d'office.
2. Assujetti : SIREN ou SIRET exigé (règle existante) ; facture électronique.
3. Professionnel non assujetti : SIREN quand il en a un ; la case « Pas de SIREN » le dispense, avec la bulle « Une petite association peut ne pas en avoir. » ; facture en PDF ; e-reporting du jour, comme un particulier (règle existante).
4. Entité publique : SIRET de 14 chiffres exigé ; « Code service » facultatif sur la fiche ; sur la facture, « N° d'engagement ou de bon de commande » et « Code service », repris de la fiche, modifiables ; facture en PDF avec le message de Chorus Pro (règle existante) ; jamais d'e-reporting.
5. La relance d'une entité publique suit celle d'un professionnel, sans pénalités ni indemnité tant que le délai de la commande publique n'est pas relu (voir « À faire confirmer »).
6. Changer le statut ne touche aucun document émis.
7. Règles : à écrire dans `catalogue.md` et `facture-electronique.md`.

**Sources**

- FAQ « La facturation électronique pour la gestion publique locale », collectivites-locales.gouv.fr, mise à jour le 03/12/2026 (lue le 09/12/2026) : SIREN de l'acheteur et du vendeur obligatoires ; SIRET obligatoire ; « Une facture émise sur un SIRET clos sera rejetée par Chorus Pro » ; annuaire des entités publiques dupliqué dans l'annuaire de la facturation électronique.
- Code de la commande publique, D. 2192-2 (décret n° 2019-748) : lu à travers code-commande-publique.com, en résumé ; texte non relu (Légifrance, 403).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 4). Règles à compléter. Maquette à mettre à jour (E4.2, E4.4, E4.10). À faire confirmer : qu'une facture à une entité publique peut, depuis le 01/09/2026, partir par la plateforme du vendeur vers Chorus Pro grâce à l'annuaire, au lieu d'un dépôt à la main ; le délai de paiement de la commande publique (30 jours pour l'État, de mémoire) et ses intérêts moratoires. Réponse d'un professionnel : en attente.
```

### Texte de D3

```markdown
## D3 · VIES : qui vérifie, quand, ce qui se garde, ce qui se refuse

**Question.** Comment PILIQI obtient-il, le jour même de l'opération, la preuve qu'un n° de TVA de l'Union est valide, et que fait-il quand VIES ne répond pas ?

**Décision de Claude : PILIQI vérifie d'office à l'émission, le jour même, quand la nature choisie exonère par un n° de TVA de l'Union ; il garde la consultation complète ; sans réponse « valide » du jour, la nature est refusée et la facture peut partir avec la TVA française ; un n° XI ne vaut que pour des biens.**

**Pourquoi**

- L'exonération demande un n° de TVA communiqué avant l'expédition et valide à la date de l'opération ; un n° invalide à cette date rend la livraison imposable ; le vendeur s'assure de son existence et de sa validité (BOI-TVA-CHAMP-30-20-10, § 100).
- La Commission conseille de garder trace de chaque validation pour un contrôle ; le service s'arrête parfois ; il ne renvoie pas toujours le nom ni l'adresse.
- Le n° de consultation n'est délivré que si le demandeur donne son propre n° de TVA.
- Le n° XI d'Irlande du Nord sert aux échanges de biens avec l'Union ; pour les services, l'Irlande du Nord suit le Royaume-Uni.
- La maquette ne laisse vérifier que qui modifie le client : le vendeur qui émet une livraison intracommunautaire ne pourrait jamais exonérer.

**Ce que PILIQI fait**

1. À l'émission d'une facture dont la nature exonère par un n° de TVA de l'Union (livraison intracommunautaire, prestation à un professionnel de l'Union en autoliquidation), PILIQI interroge VIES pour le n° figé sur le document, sauf s'il a déjà une consultation « valide » de ce même n° ce jour-là dans l'établissement. La consultation se rattache à la facture.
2. Chaque consultation garde : l'instant (UTC), le pays (EL pour la Grèce) et le n°, le n° de TVA de la société envoyé comme demandeur, l'état (`valide`, `invalide`, `indisponible`, `erreur`), le n° de consultation, le nom et l'adresse renvoyés ou « non communiqués », la réponse brute, l'auteur, en ajout seul (table existante).
3. `invalide` : « VIES dit que ce n° de TVA n'est pas valide aujourd'hui : la vente ne peut pas être exonérée. Vérifiez le n° avec votre client, ou émettez avec la TVA française. » `indisponible` ou `erreur` : « VIES ne répond pas pour ce pays. Réessayez dans quelques minutes, ou émettez avec la TVA française. » Le brouillon reste ; aucune exonération sans réponse « valide » du jour.
4. Un n° XI n'est accepté que pour une nature qui porte sur des biens ; pour un service, PILIQI propose « Prestation à un professionnel établi dans un territoire tiers » : « Un n° XI ne vaut que pour des biens : pour un service, ce client est établi au Royaume-Uni. » Un préfixe GR est refusé : « Pour la Grèce, le n° de TVA commence par EL. »
5. Une société sans n° de TVA interroge sans demandeur : la consultation n'a pas de n° de consultation, et la fiche le dit.
6. Le bouton « Vérifier sur VIES » de la fiche reste, pour qui peut modifier le client ou émettre une facture ; il ne sert qu'à prévenir, jamais de preuve pour une facture d'un autre jour.
7. Un nom renvoyé très différent du nom de la fiche s'affiche en avertissement, sans bloquer.
8. Une facture émise avec la TVA française parce que VIES ne répondait pas ne se recalcule pas ; si le client prouve ensuite son n° valide, la société la corrige par un avoir et une nouvelle facture (§ 100).
9. Règles : à écrire dans `territoires-et-ventes-hors-de-france.md` (« Natures d'opération »).

**Sources**

- BOI-TVA-CHAMP-30-20-10, version du 01/07/2026, § 10, § 100, § 110, § 115 (lu en résumé le 09/12/2026).
- Your Europe, « Check a VAT number (VIES) », vérifiée le 18/06/2026 (lue le 09/12/2026) : « It is recommended that you keep track of your validation in case of tax control » ; nom et adresse non fournis par certaines autorités ; indisponibilités.
- N° de consultation lié au n° du demandeur : guides d'éditeurs (Oracle, lookuptax), résumés ; la page de la Commission qui le dit n'a pas été trouvée.
- HMRC, VATNIEU2100 et guide « Selling or moving goods between Northern Ireland and the EU » : résumés ; n° XI pour les biens, pas pour les services.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 4). Règle à compléter. Maquette à mettre à jour (N4.3, E4.3, E4.10, F4.11). À faire confirmer : qu'une consultation du jour de l'émission suffit quand l'expédition a lieu un autre jour ; que l'absence de n° de consultation (société sans n° de TVA) ne retire pas la valeur de preuve ; la conduite quand VIES reste indisponible plusieurs jours. Réponse d'un professionnel : en attente.
```

### Texte de D4

```markdown
## D4 · Délai de paiement d'un client professionnel

**Question.** Quel délai de paiement PILIQI accepte-t-il sur la fiche d'un client professionnel et dans les paramètres d'un établissement ?

**Décision de Claude : pour un client professionnel, 60 jours au plus après la facture, ou 45 jours fin de mois ; pour un particulier, un délai libre de 0 à 365 jours.**

**Pourquoi**

- Entre professionnels, le délai convenu ne dépasse pas 60 jours après la date d'émission de la facture ; par dérogation écrite au contrat, 45 jours fin de mois.
- Le délai de l'établissement (30 jours, réglable) s'applique aux professionnels sans délai propre : il ne peut pas dépasser la loi non plus.
- PILIQI calcule l'échéance et les relances : un délai illégal produirait une échéance fausse.

**Ce que PILIQI fait**

1. Fiche d'un client professionnel : « Délai de paiement » en jours, de 0 à 60, et la case « Fin de mois », qui limite le délai à 45 jours ; un délai plus long est refusé : « Entre professionnels, le délai de paiement ne dépasse pas 60 jours après la facture, ou 45 jours fin de mois (article L. 441-10 du code de commerce). »
2. Échéance « fin de mois » : date d'émission plus le délai, puis dernier jour de ce mois ; l'autre calcul admis (fin du mois d'émission plus 45 jours) n'est pas proposé.
3. Paramètres de l'établissement : le délai par défaut va de 0 à 60 jours, avec la même case.
4. Entité publique : le délai de la commande publique, à relire (D2).
5. Les délais des secteurs qui ont une règle propre (transport, produits alimentaires périssables, par exemple) ne sont pas gérés : la bulle le dit.
6. Règles : à écrire dans `documents-de-vente.md` (« Échéance ») et `catalogue.md`.

**Sources**

- Code de commerce, L. 441-10 : fiche « Délais de paiement » de la DGCCRF (economie.gouv.fr) et brochure de la DREETS Nouvelle-Aquitaine, résumés lus le 09/12/2026 (deux calculs du « 45 jours fin de mois ») ; texte non relu (Légifrance, 403).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 4). Règles à compléter. Maquette à mettre à jour (E4.2). À faire confirmer : le calcul « fin de mois » retenu ; la liste des délais propres à certains secteurs. Réponse d'un professionnel : en attente.
```

### Texte de D5

```markdown
## D5 · Lieu et nature des services : catégorie de la fiche, services électroniques, prestations immatérielles, frais accessoires

**Question.** Que doit dire la fiche d'un service pour que PILIQI applique le bon lieu de taxation, compte les services électroniques dans le seuil des ventes à distance et taxe bien les frais de port ?

**Décision de Claude : chaque service porte la catégorie de son lieu (règle générale, immeuble, restauration, hébergement, location de courte durée, transport de personnes, manifestation) ; en règle générale, deux cases : « Service électronique, de télécommunication ou de radiodiffusion » et « Prestation immatérielle (publicité, conseil, informatique, droits) » ; des frais accessoires vendus avec des biens prennent le taux de ces biens, ou se répartissent entre leurs taux.**

**Pourquoi**

- Les règles traitent à part la nuitée, le repas, la location de courte durée, le transport de personnes, l'entrée à une manifestation et les travaux, et refusent sur leurs lignes la nature « Prestation à un professionnel établi dans un territoire de la TVA » (`territoires-et-ventes-hors-de-france.md`) : la ligne doit savoir ce qu'elle vend.
- Les services électroniques, de télécommunication et de radiodiffusion à des particuliers d'autres pays de l'Union comptent dans le seuil de 10 000 € (cahier/4 · D10) : sans marque, PILIQI ne les voit pas.
- Une prestation immatérielle à un particulier établi hors de l'Union n'a pas son lieu en France (ancien art. 259 B du CGI) : PILIQI la taxerait à tort.
- Des frais accessoires à une livraison de biens suivent le régime de cette livraison ; la facture électronique transmettra les majorations de prix (frais de transport) à compter du 01/09/2027.

**Ce que PILIQI fait**

1. « Où ce service est-il taxé ? », liste fermée, « Règle générale » d'office ; elle remplace la case « Lieu fixé par la loi ». Chaque ligne recopie la catégorie, figée à l'émission ; les natures proposées et refusées suivent les règles existantes.
2. En règle générale, la case « Service électronique, de télécommunication ou de radiodiffusion » : vendu à un particulier d'un autre pays de l'Union, il prend la nature « vente à distance » des services et compte dans le cumul de la société, avec l'avertissement à 8 000 € et le refus au-delà de 10 000 € (règle existante).
3. En règle générale, la case « Prestation immatérielle » : vendue à un particulier établi hors de l'Union, elle prend la nature « Prestation à un particulier établi hors de l'Union », sans TVA française, avec la mention « TVA non applicable, lieu de la prestation hors de France » ; vendue à un particulier de l'Union, elle reste à la TVA française.
4. Frais accessoires (« Frais de livraison ou accessoires », case existante) : sur un document qui ne vend que des biens d'un seul taux, ils prennent ce taux ; avec des biens de plusieurs taux, ils se répartissent entre ces taux au prorata du HT des biens, une ligne par taux, au centime, le dernier centime à la plus grosse part ; seuls, le taux de leur fiche.
5. Les cases « Travaux dans un logement » (Chantiers) et « Opération métier » restent comme les règles les décrivent.
6. Règles : à écrire dans `catalogue.md`, `prix-et-tva.md` (« Biens et services ») et `territoires-et-ventes-hors-de-france.md`.

**Sources**

- BOI-TVA-CHAMP-20-50-50 (prestations de l'ancien art. 259 B à un preneur non assujetti établi hors de l'Union) : résumé lu le 09/12/2026 ; l'article du CIBS qui le reprend n'a pas été trouvé.
- CIBS L. 232-15 et L. 232-16 : cahier/4 · D10.
- « Données de facture à transmettre à l'administration », impots.gouv.fr, août 2026 : majorations de prix (frais de transport) à compter du 01/09/2027 (lue le 09/12/2026).
- Régime des frais accessoires : principe connu (l'accessoire suit le principal ; CJCE, Card Protection Plan, C-349/96) ; aucun texte relu pour la répartition entre plusieurs taux.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 4). Règles à compléter. Maquette à mettre à jour (E4.6, C8). À faire confirmer : l'article du CIBS et la mention exacte de la prestation immatérielle hors de l'Union ; la répartition des frais accessoires entre plusieurs taux ; la catégorie de la prestation immatérielle dans l'e-reporting. Réponse d'un professionnel : en attente.
```

### Texte de D6

```markdown
## D6 · Données personnelles des clients : qui en répond, ce qui se garde, les droits, la zone « Notes »

**Question.** Pour les fiches des clients particuliers, qui est responsable du traitement, combien de temps PILIQI garde-t-il les données, et comment la société répond-elle aux droits de ses clients ?

**Décision de Claude : la société est responsable du traitement de son fichier clients, l'éditeur son sous-traitant ; la fiche se garde pendant la relation, ses documents dix ans avec l'identité figée ; la société exporte les données d'un client à sa demande ; la zone « Notes » est encadrée ; tout export s'inscrit au journal d'audit.**

**Pourquoi**

- L'éditeur traite les données de l'activité de la société pour elle (cahier/4 · R23) : c'est la société qui choisit ses clients, ses finalités et ses durées.
- Le référentiel de la CNIL garde les données nécessaires au contrat pendant la relation, puis en archive intermédiaire le temps d'une obligation légale (les pièces comptables : dix ans) ; il recommande d'« éviter les zones de commentaires libres ou les encadrer strictement » ; il rappelle l'accès, la rectification, l'effacement, la limitation et la portabilité.
- Les documents de vente se gardent dix ans, l'identité du client figée (`caisse-et-clotures.md`, `documents-de-vente.md`).
- PILIQI n'envoie aucune prospection : les relances d'une facture due relèvent du contrat.

**Ce que PILIQI fait**

1. La fiche ne collecte que nom, adresses, téléphone, e-mail, identifiants professionnels, délai, mode préféré et notes.
2. « Notes » : 1 000 caractères au plus ; bulle : « Notez ce qui sert à la vente. N'écrivez ni santé, ni opinion, ni jugement sur la personne. »
3. « Données personnelles » de la fiche (N4.5), pour le propriétaire et le responsable de l'établissement : « Exporter ses données » (fiche et documents, en CSV et en PDF), inscrit au journal d'audit ; la rectification se fait en modifiant la fiche, jamais un document émis.
4. Effacement : selon la réponse de l'éditeur à Q4.6 (C1) ; aucune donnée d'un document émis ne s'efface avant dix ans.
5. L'export de la liste des clients s'inscrit au journal d'audit (règle existante), avec la garde de Q4.5.
6. L'aide donne à la société un modèle de phrase d'information pour ses clients ; PILIQI n'en imprime aucune d'office.
7. Règles : à écrire dans `catalogue.md` et `emails-audit-fichiers.md` (« Durées de conservation »).

**Sources**

- CNIL, référentiel relatif aux traitements mis en œuvre aux fins de gestion des activités commerciales, délibération n° 2021-131 du 23/09/2021 (PDF lu le 09/12/2026) : durées, archivage intermédiaire, « trois ans à compter de la fin de la relation commerciale » pour la prospection, zones de commentaires, droits.
- RGPD, art. 5, § 1, c et e ; art. 15 à 20 ; art. 28 : cités par cahier/4 · R23 et cahier/4 · R25.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 4). Règles à compléter. Maquette à mettre à jour (N4.5, E4.2, E4.3). Contradiction C1 et question Q4.6 à l'éditeur. À faire confirmer : que la fin de la relation peut se compter depuis le dernier document, paiement ou contact. Réponse d'un professionnel : en attente.
```

### Texte de D7

```markdown
## D7 · Fiche d'un fournisseur : SIREN, SIRET, n° de TVA, reconnaissance d'une facture reçue

**Question.** Quels identifiants porte la fiche d'un fournisseur, et comment PILIQI rattache-t-il une facture électronique reçue à la bonne fiche ?

**Décision de Claude : un fournisseur établi en France a son SIREN, son SIRET facultatif ; un fournisseur étranger, son n° de TVA ou un autre identifiant ; une facture reçue se rattache par le SIRET du vendeur, sinon par son SIREN quand une seule fiche non archivée le porte, sinon elle se propose.**

**Pourquoi**

- La facture électronique porte toujours le SIREN du fournisseur et le pays de son siège ; le SIRET n'y est pas obligatoire.
- La règle reconnaît un fournisseur « par son SIRET parmi les fournisseurs de la société » : une facture sans SIRET ne serait jamais reconnue.
- Un fournisseur établi à Monaco facture la TVA française (`achats-et-stock.md`) ; il n'a pas de SIREN.

**Ce que PILIQI fait**

1. Fiche : « SIREN » (9 chiffres, clé de contrôle), exigé pour un fournisseur établi en France ; « SIRET » facultatif, qui commence par le SIREN, unique dans la société (règle existante) ; « N° de TVA » ; « Pays ou territoire » (D8).
2. Fournisseur établi hors de France ou à Monaco : n° de TVA ou autre identifiant, sans SIREN.
3. Facture reçue : SIRET du vendeur trouvé sur une fiche non archivée de la société, elle s'y rattache ; sinon, SIREN porté par une seule fiche non archivée, elle s'y rattache ; sinon, le brouillon propose les fiches de ce SIREN, ou la création.
4. Plusieurs fiches d'un même SIREN (plusieurs SIRET) sont permises, avec l'alerte de doublon.
5. Règles : à écrire dans `catalogue.md` (« Fournisseurs ») et `facture-electronique.md` (« Import d'une facture reçue »).

**Sources**

- « Données de facture à transmettre à l'administration », impots.gouv.fr, août 2026 : SIREN et pays du fournisseur dès le 01/09/2026 (lue le 09/12/2026).

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 4). Règles à compléter. Maquette à mettre à jour (E4.8, N4.1, N4.2). Réponse d'un professionnel : en attente (sans question de droit).
```

### Texte de D8

```markdown
## D8 · Pays ou territoire d'un client et d'un fournisseur

**Question.** Comment la fiche dit-elle où le client est établi, quand le territoire change la TVA ?

**Décision de Claude : « Pays ou territoire » se choisit dans une liste, qui nomme à part la Guadeloupe, la Martinique, la Guyane, La Réunion, Mayotte, Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon et Monaco ; la Corse se lit au code postal.**

**Pourquoi**

- Pour la TVA, les territoires de L. 112-4 sont chacun un territoire tiers vis-à-vis des autres, et les collectivités d'outre-mer des territoires tiers (`territoires-et-ventes-hors-de-france.md`) ; un service de la règle générale à un professionnel établi dans un autre territoire de taxation y est situé (L. 211-92).
- 074 et 072 demandent un code à deux lettres tapé (« FR, BE, CH… ») : « FR » pour un client de Fort-de-France cache son territoire.
- La facture électronique transmet le pays du siège du client.

**Ce que PILIQI fait**

1. Liste : « France métropolitaine », les huit départements et collectivités d'outre-mer par leur nom, « Monaco », puis les autres pays ; chacun garde son code ISO 3166 (FR, GP, MQ, GF, RE, YT, MF, BL, PM, MC…).
2. « Établi en France » se déduit : la métropole et l'outre-mer ; Monaco suit la TVA française mais n'a pas de SIREN (D7, complément de cahier/4 · R13).
3. La Corse se reconnaît au code postal en 20, pour la case « Livraison ou exécution en Corse » (règle existante).
4. Le code transmis dans la facture électronique se relit chez SUPER PDP pour l'outre-mer.
5. Règles : à écrire dans `catalogue.md`.

**Sources**

- CIBS L. 112-2, L. 112-4, L. 112-5, L. 211-92 : cités par les règles et cahier/4 · D11.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 4). Règle à compléter. Maquette à mettre à jour (E4.2, E4.8). Réponse d'un professionnel : en attente (sans question de droit).
```

### Texte de D9

```markdown
## D9 · Le SIREN de la société elle-même sur une fiche de client ou de fournisseur

**Question.** Un établissement peut-il facturer un autre établissement de sa société, ou l'enregistrer comme fournisseur ?

**Décision de Claude : non ; le SIREN, le SIRET et le n° de TVA de la société elle-même sont refusés sur une fiche de client et de fournisseur.**

**Pourquoi**

- Deux établissements d'une même société sont une seule personne : une opération entre eux n'est ni une vente ni un achat, et ne se facture pas.
- La maquette refuse déjà le SIREN et le n° de TVA sur la fiche d'un client ; le plan L14 teste le refus du SIRET de l'entreprise sur un fournisseur ; aucune règle ne l'écrit.

**Ce que PILIQI fait**

1. Refus sur la fiche d'un client : « Ce SIREN est celui de votre propre entreprise : une opération entre établissements d'une même société n'est pas une vente. » (de même pour le n° de TVA).
2. Refus sur la fiche d'un fournisseur : « Ce SIREN est celui de votre propre entreprise : une opération entre établissements d'une même société n'est pas un achat. »
3. Le refus ne nomme aucun établissement.
4. Une autre société du même groupe, d'un autre SIREN, reste un client ou un fournisseur ordinaire.
5. Règles : à écrire dans `catalogue.md`.

**Sources**

- Analyse de Claude ; aucun texte relu. Les transferts de biens entre établissements ne relèvent pas de la partie 4.

**État.** Décision prise le 10/12/2026 (étude de complétude de la partie 4). Règle à compléter. Réponse d'un professionnel : en attente.
```

### Complément de cahier/4 · D2 (à ajouter à l'entrée existante)

- **Ce sur quoi repose la décision, à compléter par :** « Tableau « Données de facture à transmettre à l'administration » (impots.gouv.fr, mise à jour d'août 2026, lu le 09/12/2026) : SIREN et pays du client, catégorie de l'opération et option pour les débits attendus à compter du 01/09/2026 ; adresse de livraison « si différente de l'adresse du client », majorations de prix et désignation des lignes à compter du 01/09/2027. Ce calendrier est celui des données transmises ; la mention sur la facture reste due depuis le 01/09/2026 (art. 242 nonies A de l'annexe II, décret n° 2022-1299). »
- **Ce que PILIQI fait, à compléter par :** « L'adresse de livraison, l'adresse de facturation et le n° de bon de commande se saisissent sur la fiche et le document dès maintenant (D1 de l'étude de la partie 4). »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 4). »

### Complément de cahier/4 · D10 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, point 2, à compléter par :** « Un service porte la case « Service électronique, de télécommunication ou de radiodiffusion » ; vendu à un particulier d'un autre pays de l'Union, PILIQI le compte lui-même dans le cumul. La case datée ne sert plus qu'aux ventes faites hors de PILIQI. »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 4, D5). »

### Complément de cahier/4 · R13 (à ajouter à l'entrée existante)

- **Ce que PILIQI fait, nouveau point :** « Un client professionnel « Entité publique » ou « Professionnel non assujetti » reçoit sa facture en PDF, hors de la plateforme (règle existante, D2 de l'étude de la partie 4). »
- **Questions au professionnel, à compléter par :** « Un client établi à Monaco, facturé avec la TVA française, reçoit-il une facture électronique, ou ses données entrent-elles dans l'e-reporting, et dans quel sens (CGI, art. 290, I, 4°, a, cité par un cabinet de conseil, non relu) ? » ; « Une facture à une entité publique peut-elle partir par SUPER PDP vers Chorus Pro, l'annuaire de la facturation électronique reprenant celui des entités publiques ? »
- **État, à compléter par :** « Complétée le 10/12/2026 (étude de complétude de la partie 4). »

### Lignes du tableau récapitulatif

```markdown
| D1 | Identité, adresses et références du client | Nom et adresse exigés à l'émission d'une facture ; adresse de livraison et de facturation quand elles diffèrent ; n° de bon de commande ; tout figé | `documents-de-vente.md`, `catalogue.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D2 | Statut d'un client professionnel | Assujetti, non assujetti ou entité publique ; SIRET, code service et n° d'engagement pour l'entité publique ; non assujetti sans SIREN permis | `catalogue.md`, `facture-electronique.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D3 | VIES | Vérification d'office à l'émission, le jour même ; consultation complète gardée ; pas d'exonération sans réponse valide du jour ; XI pour les biens seulement ; EL pour la Grèce | `territoires-et-ventes-hors-de-france.md` | Décision prise le 10/12/2026 ; règle et maquette à mettre à jour ; réponse en attente |
| D4 | Délai de paiement d'un professionnel | 60 jours au plus, ou 45 jours fin de mois ; libre pour un particulier | `documents-de-vente.md`, `catalogue.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D5 | Lieu et nature des services | Catégorie du lieu sur la fiche ; cases « service électronique » et « prestation immatérielle » ; frais accessoires au taux des biens ou répartis | `catalogue.md`, `prix-et-tva.md`, `territoires-et-ventes-hors-de-france.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; réponse en attente |
| D6 | Données personnelles des clients | Société responsable, éditeur sous-traitant ; fiche pendant la relation, documents dix ans ; export des données d'un client ; « Notes » encadrées ; exports au journal d'audit | `catalogue.md`, `emails-audit-fichiers.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; effacement en Q4.6 ; réponse en attente |
| D7 | Identifiants d'un fournisseur | SIREN exigé en France, SIRET facultatif ; facture reçue rattachée par SIRET, sinon par un SIREN sans ambiguïté | `catalogue.md`, `facture-electronique.md` | Décision prise le 10/12/2026 ; règles et maquette à mettre à jour ; sans question de droit |
| D8 | Pays ou territoire | Liste qui nomme l'outre-mer et Monaco ; Corse au code postal | `catalogue.md` | Décision prise le 10/12/2026 ; règle et maquette à mettre à jour ; sans question de droit |
| D9 | SIREN de la société elle-même | Refusé sur une fiche de client et de fournisseur | `catalogue.md` | Décision prise le 10/12/2026 ; règle à écrire ; réponse en attente |
```

## 5. Questions pour l'éditeur

Huit choix de produit. Le droit est tranché en section 4. Chaque question nomme l'écran qu'elle change ; l'option a est mon choix par défaut, qui s'applique si l'éditeur ne répond pas autrement.

### Q4.1 · Importer des clients, des services et des fournisseurs ?

**Écran changé.** 005, 016 et 017 (menu « ⋯ ») ; N4.7.

**Le contexte.**
- Un commerçant qui quitte un autre logiciel a souvent des centaines de clients et des dizaines de services.
- Aucune règle ne prévoit d'import ; les fiches se tapent une à une.

**Les options.**
- **a. Recommandée : un import CSV par établissement**, avec un modèle à télécharger, un aperçu ligne par ligne, les doublons signalés (alerte de 074), les lignes en erreur écartées avec leur raison, puis « Importer » ; les fournisseurs s'importent dans l'espace de la société.
  - Conséquences : une fenêtre (N4.7), un geste par type, un test par erreur ; les fichiers reçus suivent `emails-audit-fichiers.md`.
- **b. Pas d'import.**
  - Conséquences : rien à faire ; l'arrivée reste lente.
- **c. L'import, et une API qui crée les fiches.**
  - Conséquences : jetons d'API, documentation, sécurité ; beaucoup plus long.

### Q4.2 · Fusionner deux fiches du même client ?

**Écran changé.** La fiche d'un client (E4.3) ; N4.9 seulement en b.

**Le contexte.**
- L'alerte de doublon prévient sans refuser.
- Une facture émise ne change plus jamais : elle garde le client figé.

**Les options.**
- **a. Recommandée : pas de fusion.** On archive le doublon ; ses documents restent sous sa fiche ; la fiche gardée dit « Doublon archivé : <nom> » avec un lien.
  - Conséquences : rien de nouveau dans la base ; l'historique d'un client reste sur deux fiches.
- **b. Fusion :** les documents futurs, les crédits d'avoir et les consultations VIES passent à la fiche gardée ; les documents émis gardent leur client figé ; la fiche fusionnée s'archive.
  - Conséquences : une fenêtre, un geste, des tests sur les crédits et les relances ; les totaux par client à recalculer.

### Q4.3 · Plusieurs adresses et plusieurs contacts ?

**Écran changé.** 074 et la fiche (E4.2, E4.3) ; 066 et 067 (E4.10).

**Le contexte.**
- D1 demande une adresse de livraison et une adresse de facturation quand elles diffèrent.
- Un client professionnel a souvent un acheteur et un service comptable.

**Les options.**
- **a. Recommandée : une adresse de livraison, une adresse de facturation et un nom de contact sur la fiche ; l'adresse de livraison se change sur le document.**
  - Conséquences : quelques champs ; aucune table nouvelle.
- **b. Un carnet d'adresses et plusieurs contacts**, chacun avec son rôle et son e-mail ; le document choisit.
  - Conséquences : deux tables, des écrans de plus ; plus de données personnelles à encadrer (D6).

### Q4.4 · Un client qui passe d'un établissement à un autre ?

**Écran changé.** Aucun en a ; N4.8 en b.

**Le contexte.**
- Chaque établissement garde ses clients ; aucun écran ne laisse deviner un autre établissement (`isolation-et-lectures.md`).
- Une copie serait une lecture nouvelle hors de l'établissement.

**Les options.**
- **a. Recommandée : rien ne se copie.** Le client se recrée, ou s'importe (Q4.1).
  - Conséquences : l'isolation reste entière ; aucune lecture nouvelle.
- **b. « Copier vers un autre établissement »**, par le propriétaire ou un administrateur qui a les deux établissements dans sa portée : identité et coordonnées seulement, jamais les documents ni les notes.
  - Conséquences : une lecture permise à ajouter à `isolation-et-lectures.md` ; une fenêtre ; des tests d'isolation.

### Q4.5 · Qui exporte la liste des clients ?

**Écran changé.** 005 (bouton « Exporter »).

**Le contexte.**
- La règle exporte toute liste en CSV et XLSX, au journal d'audit, sans dire qui le peut.
- Un fichier de clients est un fichier de données personnelles : il quitte PILIQI.

**Les options.**
- **a. Recommandée : une autorisation nouvelle « Clients : exporter la liste »,** famille « commune », jamais précochée ; le propriétaire et les responsables l'ont toujours.
  - Conséquences : une ligne au référentiel ; le bouton suit la garde.
- **b. Tout compte qui voit les clients.**
  - Conséquences : rien de nouveau ; un vendeur peut sortir tout le fichier.

### Q4.6 · Effacer la fiche d'un client particulier ?

**Écran changé.** La fiche (E4.3) ; N4.5 ; N4.6 en a.

**Le contexte.**
- Le RGPD demande de ne garder les données que le temps nécessaire, et d'effacer sur demande ce que la loi n'oblige pas à garder (D6).
- La règle dit qu'une fiche ne se supprime pas, et la liste des effacements est fermée (C1).
- Les documents gardent l'identité figée dix ans : seule la fiche est en cause.

**Les options.**
- **a. Recommandée : l'anonymisation proposée, la société confirme.** Une fiche de particulier sans document, paiement ni modification depuis 3 ans entre dans « Fiches à anonymiser » de l'« À faire » ; le propriétaire ou le responsable confirme ; la fiche garde « Client anonymisé » et ses documents ; nom, adresses, téléphone, e-mail et notes s'effacent. Le même geste sert à la demande d'un client.
  - Conséquences : la liste fermée des effacements de `caisse-et-clotures.md` s'agrandit d'une ligne ; une tâche de nuit, une fenêtre (N4.6), un geste.
- **b. L'anonymisation automatique après 3 ans.**
  - Conséquences : PILIQI décide à la place de la société, qui est responsable du traitement.
- **c. Seulement à la demande d'un client,** par la fenêtre N4.5.
  - Conséquences : rien de planifié ; les fiches s'accumulent sans limite.

### Q4.7 · Une quantité décimale pour un service ?

**Écran changé.** Les lignes de la caisse, des devis et des factures (parties 6 et 7).

**Le contexte.**
- La quantité d'une ligne est entière ; le calcul d'une vente est écrit et testé ainsi (plan L16).
- Un artisan facture souvent 1 h 30.

**Les options.**
- **a. Recommandée : quantité entière ; le service se vend à l'unité choisie sur sa fiche** (« le quart d'heure », « l'heure »), imprimée sur la ligne.
  - Conséquences : aucun changement du calcul ; un champ « Unité » (M4.46).
- **b. Deux décimales pour les services.**
  - Conséquences : le calcul, ses bornes et ses tests changent (L16) ; plus de cas d'arrondi.

### Q4.8 · Le cabinet reprend-il l'identité du dossier dans sa fiche client ?

**Écran changé.** La fiche client de l'établissement du cabinet (E4.3).

**Le contexte.**
- La fiche se crée depuis la lettre de mission, l'identité légale du client lié copiée (`cabinets.md`).
- Un client lié qui déménage son siège garde son ancienne adresse dans la fiche du cabinet.

**Les options.**
- **a. Recommandée : « Reprendre l'identité du dossier »,** sur la fiche, pour le propriétaire et le membre de l'équipe du dossier ; la même lecture permise, au moment du geste.
  - Conséquences : la lecture permise de `isolation-et-lectures.md` s'étend à ce geste ; un bouton ; un test.
- **b. Non :** le cabinet modifie la fiche à la main.
  - Conséquences : rien à faire.

## 6. Écrans nouveaux à dessiner, analyse des écrans existants et défauts à proposer

Les écrans nouveaux suivent le style des images acceptées des modules 1 et 2 : cartes à icône, chiffres mis en avant, puces d'état (« Archivé », « Valide », « Indisponible »), filtres en pastilles, menu « ⋯ », peu de texte, explications dans les bulles « i », vert dans l'espace de la société, indigo dans le panneau d'un établissement. Les messages entre guillemets entrent au catalogue. Un geste qui ne change que l'affichage n'appelle pas le serveur. Les écrans existants ne se redessinent pas : la fin de cette partie les analyse un par un, puis liste à part les défauts.

Accès commun : aucun compte d'un cabinet, aucun expert-comptable déclaré n'ouvre un écran de cette partie dans une société cliente (`cabinets.md`) ; une société suspendue, résiliée ou révoquée, un établissement fermé, les lisent sans rien écrire ; avant la validation de la société, les fiches se créent, rien ne se vend. Chaque bouton suit la garde de son geste.

### N4.1 · « Fournisseurs » de l'espace de la société (partie 4, page)

- **Accès.** Menu de l'espace de la société, pour le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société » (`ecrans.md`) ; « Cette page n'est pas ouverte à votre compte. » pour tout autre compte.
- **Contenu.**
  - Trois tuiles : « Fournisseurs » (nombre non archivés) ; « Achats de l'année » (somme des établissements de la portée) ; « Archivés » (nombre), qui filtre.
  - Filtres en pastilles « Actifs », « Archivés », « Tous » ; « Pays ou territoire » ; recherche (nom, SIREN, SIRET, n° de TVA).
  - Colonnes : Fournisseur (nom, ville, pays), SIREN, SIRET, N° de TVA, « Créée dans » (« La société », le nom d'un établissement de la portée, ou « — »), « Achats de l'année », « Dernière facture ».
  - Menu « ⋯ » de chaque ligne : « Voir », « Modifier », « Archiver » ou « Restaurer ».
- **Boutons.** « Nouveau fournisseur » (`societe.fournisseur.creer`) ; « Exporter » (journal d'audit).
- **États.** Aucune fiche : « Vos fournisseurs naissent avec vos achats. Créez le premier ici ou en saisissant une facture d'achat. » ; société sans établissement « Revente d'articles » : « Vos établissements ne revendent pas d'articles : vous n'avez pas de fiche de fournisseur. » ; refus du SIRET : le message de la société (règle).

### N4.2 · Fiche d'un fournisseur dans l'espace de la société (partie 4, page et fenêtres)

- **Accès.** Une ligne de N4.1.
- **Contenu.** Identité (SIREN, SIRET, n° de TVA, adresse, téléphone, e-mail) ; phrase grise « Créée le JJ/MM/AAAA dans <établissement ou « la société »> par <nom> · modifiée le … » (rien pour une écriture hors de la portée d'un administrateur, règle) ; tableau « Achats par établissement » (établissements de la portée seulement) ; puce « Archivé » et bandeau « Ce fournisseur n'est plus proposé dans vos établissements. ».
- **Boutons.** « Modifier » ; « Archiver » (fenêtre : « Il ne sera plus proposé dans vos établissements. Un achat en brouillon chez lui ne pourra plus se valider. ») ; « Restaurer ».

### N4.3 · « Vérifier sur VIES » (partie 4, fenêtre)

- **Accès.** Menu « ⋯ » de la fiche et de la liste ; refus d'une émission (lien « Voir le détail »).
- **Contenu.** Le n° vérifié et son pays ; la puce de l'état (« Valide », « Non valide », « VIES indisponible ») ; le n° de consultation ou « Sans n° de consultation : votre société n'a pas de n° de TVA » ; le nom et l'adresse renvoyés, ou « Non communiqués par ce pays » ; l'avertissement d'un nom différent ; bulle : « Une vérification sert de preuve pour une facture émise le même jour. »
- **Boutons.** « Vérifier » (`client.vies.verifier`) ; « Fermer ».

### N4.4 · « TGCA et engagement stock » (partie 4, fenêtre, Saint-Martin)

- **Accès.** Fiche d'un client professionnel dans un établissement de Saint-Martin.
- **Contenu.** « N° d'identification TGCA » ; la liste des engagements « Comptabiliser en stock les biens achetés », chacun avec sa date, qui l'a noté et sa puce « Annulé » s'il l'est ; bulle : « Une ligne « stock » sans TGCA ne se vend qu'à un client qui a les deux. »
- **Boutons.** « Enregistrer le n° » (`client.modifier`) ; « Noter un engagement » (`client.engagement_stock.noter`) ; « Annuler » d'un engagement noté par erreur, avec son motif (`.annuler`).

### N4.5 · « Données personnelles du client » (partie 4, fenêtre)

- **Accès.** Menu « ⋯ » de la fiche d'un particulier, pour le propriétaire et le responsable de l'établissement.
- **Contenu.** Ce que PILIQI garde de ce client (fiche, nombre de documents, dernière activité) ; « Les documents émis se gardent dix ans, avec son nom et son adresse. » ; selon Q4.6, l'anonymisation et ce qu'elle efface.
- **Boutons.** « Exporter ses données » (`client.donnees.exporter`) ; « Anonymiser la fiche » (`client.anonymiser`, selon Q4.6) ; « Fermer ».

### N4.6 · « Fiches à anonymiser » (partie 4, fenêtre de l'« À faire », seulement si Q4.6 reçoit la réponse a)

- **Accès.** Carte de l'« À faire » de l'établissement, pour le propriétaire et le responsable.
- **Contenu.** Les fiches de particuliers inactives depuis 3 ans : nom, dernière activité, nombre de documents ; cases à cocher, « Tout cocher » (affichage seul).
- **Boutons.** « Anonymiser les fiches cochées » (`client.anonymiser`) ; « Garder » (sort la fiche de la liste pour un an) ; « Fermer ».

### N4.7 · « Importer des clients » (partie 4, fenêtre, seulement si Q4.1 reçoit la réponse a ou c)

- **Accès.** Menu « ⋯ » de 005 (de 016 et de N4.1 pour les services et les fournisseurs).
- **Contenu.** Étape 1 : « Télécharger le modèle », dépôt du fichier ; étape 2 : aperçu, lignes vertes, orange (doublon possible), rouges (avec la raison : « SIREN de 8 chiffres », « Pays inconnu ») ; étape 3 : résultat.
- **Boutons.** « Importer <n> fiches » (`client.importer`) ; « Annuler ».

### N4.8 · « Copier vers un autre établissement » (partie 4, fenêtre, seulement si Q4.4 reçoit la réponse b)

- **Accès.** Fiche d'un client, pour le propriétaire et l'administrateur qui a les deux établissements dans sa portée.
- **Contenu.** L'établissement d'arrivée, parmi ceux de la portée ; ce qui se copie (identité, coordonnées) et ce qui ne se copie pas (documents, notes, crédits).
- **Boutons.** « Copier » ; « Annuler ».

### N4.9 · « Fusionner » (partie 4, fenêtre, seulement si Q4.2 reçoit la réponse b)

- **Accès.** Alerte de doublon de la fiche.
- **Contenu.** Les deux fiches côte à côte ; la fiche gardée ; ce qui passe (documents futurs, crédits, consultations VIES) et ce qui reste (documents émis).
- **Boutons.** « Fusionner » ; « Annuler ».

### Analyse des écrans existants (12 entrées, 14 images vues ou lues et 4 écrans en code seul)

Aucun écran existant ne se redessine ; il ne reçoit que la fonctionnalité qui lui manque (décision de l'éditeur du 09/12/2026). Sont analysés : les onze écrans de la partie 4 selon `PARTIES-ET-ECRANS.md`, tous à l'état (c), « gardés tels quels » ; les écrans en code seul de la partie (M4.32) ; puis chaque écran d'une autre partie qui montre un client, un fournisseur ou un service, pour cette seule donnée. Ce qui est faux est dans les défauts F4.1 à F4.12.

**E4.1 · 005 (ECRANS 003), 031, 044 « Clients »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"clients"}` (et VIN, LYO) ; partie 4 ; image 005 vue par le responsable de Montreuil.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - « Exporter » (CSV, XLSX), avec la garde de Q4.5 et l'entrée au journal d'audit (`emails-audit-fichiers.md`).
  - « Importer » dans le menu « ⋯ », selon Q4.1.
  - Le statut d'un professionnel dans la puce de type : « Pro · Entité publique », « Pro · Non assujetti » (D2).
  - Les états : liste vide (existe en code) ; compte sans « Clients : créer » (aucun bouton) ; établissement fermé ou société suspendue (lecture seule, bandeau) ; société pas encore validée (bandeau « Vos fiches se créent dès maintenant ; vos ventes attendent la validation de la société. »).
  - La carte de l'« À faire » « Fiches à anonymiser », selon Q4.6.
  - Les chiffres des tuiles et des colonnes lus dans `totaux_clients` (M4.48).
- **Défauts.** F4.1, F4.9, F4.10.

**E4.2 · 074 « Créer Client » (et la modification, même formulaire)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"clients","x":"new"}` ; partie 4 ; image vue.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - « Statut » d'un professionnel établi en France, la case « Pas de SIREN », le SIRET exigé et « Code service » d'une entité publique (D2).
  - « Pays ou territoire » en liste au lieu du code tapé (D8).
  - Une case « Livrer à une autre adresse » qui ouvre l'adresse de livraison, et de même « Adresse de facturation différente » (D1, Q4.3) ; « Nom du contact » (Q4.3).
  - « Fin de mois » à côté du délai, et le plafond de 60 jours pour un professionnel, avec le message de D4.
  - Le mode préféré parmi tous les modes de `paiements-et-avoirs.md` que l'établissement accepte (titre-restaurant, chèque-vacances…).
  - Dans un établissement de Saint-Martin : « N° d'identification TGCA » d'un professionnel (`catalogue.md`).
  - La bulle de « Notes » et la limite de 1 000 caractères (D6).
  - Le refus du SIREN de la société elle-même (D9, existe en code).
  - « Ce que PILIQI contrôle » : ajouter l'adresse exigée à l'émission d'une facture (D1).
- **Défauts.** F4.1 (« délai par défaut du magasin »).

**E4.3 · Fiche d'un client (code seul, `pgClient`, app-clients.js)**

- **Route et partie.** `{"v":"m","t":"clients","x":<uuid>}` ; partie 4 ; image à capturer pour l'acceptation.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - La phrase grise « Créée le … par … · modifiée le … par … » (M4.25).
  - Dans « Identifiants » : le statut (D2), le code service, le n° TGCA et le lien vers N4.4 (Saint-Martin).
  - Dans « Coordonnées » : les adresses de livraison et de facturation, le contact.
  - Onglet « Vérifications VIES » : les colonnes « État », « Demandeur », « Document » ; les puces « Indisponible » et « Non communiqué » ; le bouton ouvert à qui émet une facture (D3, N4.3).
  - Menu « ⋯ » : « Données personnelles » (N4.5) pour un particulier ; selon Q4.2, « Doublon archivé : <nom> » ; selon Q4.8, dans un établissement d'un cabinet, « Reprendre l'identité du dossier ».
  - Les tuiles lues dans `totaux_clients` (M4.48).
  - Fiche archivée ouverte depuis un document : lecture seule, bandeau « Ce client est archivé : il n'est plus proposé. » et « Restaurer » pour qui le peut.
- **Défauts.** F4.7, F4.11.

**E4.4 · Création rapide d'un client depuis la vente (code seul, `clCreationRapide`)**

- **Route et partie.** Fenêtre ouverte par « + » dans 004, 066, 067 ; partie 4.
- **Verdict.** Incomplet.
- **Ce qui manque.** Le statut et le SIRET d'une entité publique (D2) ; « Pays ou territoire » en liste (D8) ; pour un professionnel de l'Union, la phrase « Le n° de TVA sera vérifié sur VIES à l'émission. » (D3) ; l'adresse, facultative, avec la bulle « Exigée pour émettre une facture. » (D1).
- **Défauts.** Aucun.

**E4.5 · 016 (ECRANS 014), 038, 055 « Services »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"services"}` (et VIN, LYO) ; partie 4 ; image 016 vue.
- **Verdict.** Incomplet.
- **Ce qui manque.** Une colonne ou une puce de la catégorie du lieu quand elle n'est pas « Règle générale » (D5) ; les puces « Électronique », « Travaux dans un logement », « Opération métier » ; « Exporter » ; « Importer » selon Q4.1 ; les états d'un compte sans « Services : créer » et d'un établissement fermé.
- **Défauts.** F4.1, F4.8.

**E4.6 · 071 « Nouveau service » (et la modification)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"services","x":"new"}` ; partie 4 ; image vue.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - « Où ce service est-il taxé ? » en liste, à la place de l'interrupteur « Lieu fixé par la loi » (D5, C8) ; les cases « Service électronique, de télécommunication ou de radiodiffusion » et « Prestation immatérielle » en règle générale.
  - « Travaux dans un logement » dans un établissement « Chantiers » ; « Opération métier » pour une société dont la profession est déclarée (`catalogue.md`, `societe-et-etablissements.md`).
  - « Unité » (Q4.7).
  - Le prix de référence en lecture seule pour qui n'a pas « accorder des remises et fixer le prix d'un service » (plan L15).
  - L'aide des frais accessoires selon D5 (plusieurs taux).
- **Défauts.** F4.1, F4.8.

**E4.7 · 017 (ECRANS 015), 056 « Fournisseurs » de l'établissement**

- **Route et partie.** `{"v":"m","g":"MTR","t":"fournisseurs"}` (et LYO) ; partie 4 ; images vues.
- **Verdict.** Incomplet.
- **Ce qui manque.** La colonne « SIREN » (D7) ; « Pays ou territoire » en clair (D8) ; les chiffres lus dans `totaux_fournisseurs` (M4.49) ; l'état d'un compte sans « Fournisseurs : créer » ; l'état d'une société sans « Revente d'articles » (page absente du menu).
- **Défauts.** F4.1, F4.3, F4.4, F4.5, F4.6, F4.9.

**E4.8 · 072 « Nouveau fournisseur », la modification, et la fiche d'un fournisseur dans l'établissement (code seul, `pgFournisseur`)**

- **Route et partie.** `{"v":"m","g":"MTR","t":"fournisseurs","x":"new"}` ; partie 4 ; image 072 vue, fiche en code.
- **Verdict.** Incomplet.
- **Ce qui manque.** « SIREN », exigé en France (D7) ; « Pays ou territoire » en liste (D8) ; les deux refus du SIRET déjà pris (règle ; le code ne les a pas) ; le refus du SIREN de la société (D9) ; sur la fiche : les seuls achats et avoirs fournisseur de l'établissement, sans auteur ni établissement de création (règle) ; dans la fenêtre de 073, la même création (E4.11).
- **Défauts.** F4.1, F4.2.

**E4.9 · 004 (ECRANS 027), 030, 043 « Caisse »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"caisse"}` ; partie 6 ; image 004 vue ; seule la sélection du client est analysée.
- **Verdict.** Incomplet.
- **Ce qui manque.** Dans la recherche du client, le SIREN et la ville sous le nom, pour distinguer deux homonymes ; la puce « Archivé » jamais proposée (règle, à tester) ; le mode préféré du client présélectionné au règlement (règle existante, non visible sur l'image, à vérifier dans le code de la partie 6).
- **Défauts.** F4.1.

**E4.10 · 066 « Créer Devis », 067 « Créer Facture »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"factures","x":"new"}` (partie 6) et `{"v":"m","g":"MTR","t":"devis","x":"new"}` (partie 7) ; image 067 vue, 066 lue par son code.
- **Verdict.** Incomplet.
- **Ce qui manque.**
  - Sous le client : son adresse, avec « Ajoutez l'adresse du client » quand elle manque (D1) ; « Adresse de livraison » reprise de la fiche, modifiable (D1, Q4.3).
  - « Votre référence (n° de commande) » ; pour une entité publique, « N° d'engagement ou de bon de commande » et « Code service » (D1, D2).
  - Pour une entité publique ou un non assujetti, le message de `facture-electronique.md` avant l'émission (section 6).
  - Pour une nature qui exonère par un n° de TVA de l'Union : « Vérifié sur VIES à l'émission » et les refus de D3 ; le n° XI refusé pour une prestation.
  - L'échéance « fin de mois » (D4).
- **Défauts.** F4.1.

**E4.11 · 073 « Nouvelle facture d'achat »**

- **Route et partie.** `{"v":"m","g":"MTR","t":"achats","x":"new"}` ; partie 5 ; image vue ; seul le choix du fournisseur est analysé.
- **Verdict.** Incomplet.
- **Ce qui manque.** Le bouton « + » qui crée un fournisseur dans une fenêtre, sans quitter l'achat (`catalogue.md`, « y compris à la saisie d'un achat ») ; la recherche par nom, SIREN ou SIRET au lieu d'une liste ; aucun fournisseur archivé proposé ; l'alerte d'un brouillon chez un fournisseur archivé, qui ne nomme personne (règle).
- **Défauts.** F4.1.

**E4.12 · 080 (ECRANS 032) « Charges » (fournisseur d'une charge, code `app-real2.js`)**

- **Route et partie.** `{"v":"fin","t":"charges"}` et les charges de l'établissement ; partie 10 ; lue par son code ; seul le champ « Fournisseur » est analysé.
- **Verdict.** Incomplet.
- **Ce qui manque.** Les fiches de fournisseurs non archivées de la société, à part des noms tapés, dans la liste proposée ; seuls les noms des charges que le compte voit.
- **Défauts.** F4.12.

### Défauts à proposer à l'éditeur

Ce qui est faux sur un écran existant, et non manquant. Chaque correction garde l'aspect de l'écran : seuls le texte, la liste ou le comportement en cause changent. Chacune attend l'accord de l'éditeur.

| Repère | Écrans | Ce qui est faux | Source | Proposition |
|---|---|---|---|---|
| F4.1 | 004, 005, 016, 017, 067, 071, 072, 073, 074 (menu, rôle, en-tête) | « Charges du magasin », « Responsable du magasin de Montreuil », « Magasin » à côté du logo, « délai par défaut du magasin » (074). | CLAUDE.md, rappels (décision du 07/12/2026) ; F3.4 de l'étude de la partie 3 | « Charges de l'établissement », « Responsable de l'établissement de Montreuil », « délai par défaut de l'établissement ». |
| F4.2 | Fiche d'un fournisseur dans l'établissement (`pgFournisseur`, `A.foarch`, app-etab2.js) ; `app-auts.js` (`fournisseur.archiver`) | L'établissement archive et restaure un fournisseur ; une autorisation d'établissement « Fournisseurs : archiver et restaurer » existe. | `catalogue.md` (« elle ne l'archive ni ne la restaure jamais ») ; `cahier/2`, référentiel et déclencheur `fournisseurs_archives_par_la_societe` ; C2 | Retirer le bouton et l'autorisation ; l'archivage passe à N4.2. |
| F4.3 | 017, 056 | Tuile « Archivés » et liste des archivés dans l'établissement. | `catalogue.md` (« ni montré dans leur panneau ») | Retirer la tuile et le filtre ; la tuile « Hors de France » reste seule à côté de « Fournisseurs ». |
| F4.4 | 017, 056 | « Hors de France · Leurs factures n'ont pas de TVA française » : faux pour un fournisseur de Monaco, qui facture la TVA française ; 056 dit « Tous en France ». | `achats-et-stock.md` (Monaco) | Compter hors de France ni Monaco ni l'outre-mer ; texte : « Établis hors de France et de Monaco ». |
| F4.5 | 017 (données de démonstration) | « Mobilteile Großhandel GmbH » : pays DE, ville Vincennes, SIRET français et n° FR. | D7, D8 | Pays DE, ville allemande, n° DE, sans SIRET. |
| F4.6 | 017, 056 (`pgFournisseurs`, app-listes.js) | « Nouveau fournisseur » montré à tout compte qui ouvre la page. | `ecrans.md` (« Un bouton suit la garde de son geste ») ; référentiel (`fournisseur.create`) | Bouton seulement avec « Fournisseurs : créer ». |
| F4.7 | Fiche et liste des clients (`clPeutModifier`, app-clients.js) | « Modifier » refusé à tout vendeur, même coché « Clients : modifier », que le modèle du vendeur précoche. | `cahier/2`, `referentiel_autorisations_etablissement` (`client.update`, modèle vendeur) ; plan L13 ; C4 | La garde lit l'autorisation `client.update`, pas le rôle. |
| F4.8 | 016, 038, 055, 071 (`pgServices`, `pgServiceForm`) | Créer et modifier un service est gardé par le droit des achats (`D.achats`). | Référentiel (`service.create`, `service.update`, `vente.remises_et_prix`) ; plan L15 ; C3 | Garde `service.create` ou `service.update`, et le prix de référence par `vente.remises_et_prix`. |
| F4.9 | 005, 017, 056 | Encadrés « Proposé : … n'existent pas encore dans PILIQI ». | `nouveau-piliqi.md` (la maquette décrit le nouveau PILIQI) | Les retirer de l'écran codé ; les compteurs, colonnes et filtres restent. |
| F4.10 | 005 et la fiche (`chiffresDesClients`, app-clients.js) | Tuiles et colonnes calculées en relisant tous les documents de l'établissement. | `developpement.md` (vitesse, décision du 09/12/2026) | Lecture de `totaux_clients` (M4.48). |
| F4.11 | Fiche d'un client (`clVerifiable`, `TVA_UE`) | Un n° XI est vérifiable et utilisable pour toute nature ; GR n'est pas refusé. | D3 ; HMRC [S7] | XI pour les biens seulement ; EL pour la Grèce. |
| F4.12 | 080 (`TX_CH.FOUR`, `fournisseursProposes`, app-real2.js) | « un fournisseur de vos établissements ou de vos charges » ; liste de noms tirés des charges sans borne de portée. | `charges-et-tva.md` (« texte libre ou un fournisseur de la société ») ; `isolation-et-lectures.md` | « Texte libre, ou un fournisseur de la société ; aucune fiche n'est créée. » ; liste limitée aux fiches non archivées et aux charges que le compte voit. |

### Messages et « À faire » du module

| Texte | Qui le voit | Où | Jamais | Vient de |
|---|---|---|---|---|
| « Ajoutez l'adresse du client sur sa fiche : une facture la porte toujours. » | Qui émet | Refus d'émettre une facture ou un avoir sur facture | Ticket | D1 |
| « Le SIREN (ou le SIRET) est obligatoire pour un client professionnel établi en France. » | Qui crée ou modifie | 074, E4.4 | Non assujetti coché « Pas de SIREN » | `catalogue.md`, D2 |
| « Le SIRET de 14 chiffres est obligatoire pour une entité publique : Chorus Pro rejette une facture sans lui. » | Idem | Idem | — | D2 (texte à valider) |
| « Cette facture va à une entité publique : elle ne part pas par la plateforme. Déposez son PDF sur Chorus Pro. » | Qui émet | Après l'émission, 067 | — | `facture-electronique.md` (texte à valider) |
| « Ce client n'est pas assujetti à la TVA : sa facture ne part pas par la plateforme et entre dans votre e-reporting du jour. » | Idem | Idem | — | Idem (texte à valider) |
| « Votre client n'a pas d'adresse de réception à l'annuaire de la facturation électronique : vérifiez son SIREN avec lui. » | Idem | Échec de la transmission | — | M4.52 (texte à valider) |
| Les refus `invalide`, `indisponible`, XI et GR de D3 | Qui émet ou vérifie | 067, N4.3 | — | D3 |
| « Entre professionnels, le délai de paiement ne dépasse pas 60 jours après la facture, ou 45 jours fin de mois (article L. 441-10 du code de commerce). » | Qui crée ou modifie | 074, paramètres de l'établissement | Particulier | D4 |
| Les deux refus du SIREN de la société elle-même | Idem | 074, 072, N4.1 | Aucun établissement nommé | D9 |
| Les deux refus du SIRET de fournisseur déjà pris | Idem | 072, N4.1 | Aucun établissement nommé | `catalogue.md` |
| « Ce fournisseur n'est plus proposé : demandez à la société de le restaurer avant de valider cet achat. » | Qui valide un achat | 073 | Aucun nom de personne | `catalogue.md` (texte à valider) |
| « Cette fiche vient d'être modifiée par une autre personne : rechargez la page. » | Qui enregistre | Toutes les fiches | — | M4.57 |
| Carte « Fiches à anonymiser » (Pour information) | Propriétaire, responsable | « À faire » de l'établissement | Compte d'un cabinet | Q4.6, option a |
| « Un n° XI ne vaut que pour des biens : pour un service, ce client est établi au Royaume-Uni. » | Qui émet | 067 | — | D3 |

Aucun e-mail n'est propre au module.

## 7. Contradictions

Pour chacune, les deux textes, puis ce que l'étude propose. Le protocole veut qu'une contradiction se soumette à l'éditeur : chaque proposition attend son accord.

**C1 · Une fiche ne se supprime pas, la liste des effacements est fermée, contre le RGPD pour un particulier**

- `catalogue.md` : « Une fiche ne se supprime pas : elle s'archive, n'est plus proposée, reste lisible sur les anciens documents et se restaure. » ; `caisse-et-clotures.md` : « Seules s'effacent, à leur échéance : » suivi d'une liste où la fiche d'un client n'est pas.
- RGPD, art. 5, § 1, e (durée limitée) et art. 17 (effacement) ; référentiel de la CNIL [S4] : données gardées pendant la relation, puis en archive intermédiaire le temps d'une obligation légale.
- Proposition : les documents gardent l'identité figée dix ans ; la fiche d'un particulier peut s'anonymiser (nom, adresses, téléphone, e-mail, notes), sans être supprimée ; la ligne s'ajoute à la liste fermée. Le choix entre proposé, automatique ou à la demande est Q4.6.

**C2 · Les autorisations des fournisseurs ont quatre noms**

- `catalogue.md` : « Fournisseurs : voir » et « Fournisseurs : modifier », « Cocher « Fournisseurs : modifier » coche aussi « Fournisseurs : voir » ».
- `cahier/2`, `referentiel_autorisations_etablissement` : `fournisseur.view`, `fournisseur.create`, `fournisseur.update` ; note : « Un établissement n'archive ni ne restaure une fiche de fournisseur ».
- Plan L14 : « autorisations d'établissement « Fournisseurs : voir », « Fournisseurs : gérer » ».
- `app-auts.js` : en plus, `'fournisseur.archiver': 'Fournisseurs : archiver et restaurer'`.
- Proposition : le référentiel prime (voir, créer, modifier) ; cocher créer ou modifier coche voir ; `fournisseur.archiver` disparaît (F4.2) ; `catalogue.md` et le plan reprennent ces trois noms.

**C3 · Les autorisations des services**

- Plan L15 : « « Services : voir », « Services : gérer » ».
- Référentiel : `service.view`, `service.create`, `service.update`, et `vente.remises_et_prix` pour fixer un prix.
- Maquette : `D.achats` garde la création et la modification (F4.8).
- Proposition : le référentiel prime ; le plan et la maquette le suivent.

**C4 · Le vendeur peut-il modifier un client ?**

- Référentiel : `client.update`, « Clients : modifier », précochée au modèle du vendeur ; `app-auts.js` aussi (`vend`).
- `clPeutModifier` (app-clients.js) : « (D.prop || D.resp || D.admin) » ; commentaire « « Clients : modifier » : ni le vendeur, ni le cabinet ».
- Proposition : l'autorisation décide (plan L13 : « policy qui compare l'établissement, puis la case ») ; F4.7.

**C5 · La clé de contrôle du SIREN**

- Plan L13 : « Calculs : clé de contrôle du SIREN (Luhn) ».
- Maquette, 074 : « Le format seul : aucune clé de contrôle n'est calculée ».
- Proposition : la clé se contrôle (SIREN des clients et des fournisseurs, D7), avec « Ce SIREN n'existe pas : vérifiez ses 9 chiffres. » ; l'aide de 074 change.

**C6 · Les services électroniques : comptés par PILIQI ou déclarés à la main ?**

- `territoires-et-ventes-hors-de-france.md` : la somme des ventes à distance « et de ses services électroniques, de télécommunication ou de radiodiffusion », « sur tous les établissements de la société » ; puis la case datée « dès un dépassement que PILIQI ne voit pas (ventes faites ailleurs, services électroniques) ».
- Aucune fiche de service ne dit qu'un service est électronique.
- Proposition : D5 et le complément de cahier/4 · D10 : la fiche les marque, PILIQI les compte ; la case datée ne sert plus qu'aux ventes faites ailleurs.

**C7 · Les fiches du catalogue n'ont pas d'uuid**

- `isolation-et-lectures.md` : « chaque ligne s'y désigne par son uuid » ; `cahier/2`, `0-index.md` : « Une ligne qu'un écran, une adresse, un geste, un fichier ou un message désigne a une colonne `uuid` ».
- `cahier/2`, `clients`, `fournisseurs`, `services`, `consultations_vies` : aucune colonne `uuid`.
- Proposition : ajouter `uuid` aux quatre tables (M4.41).

**C8 · « Lieu fixé par la loi » : une case pour six cas**

- `cahier/2`, `services` : `lieu_specifique` booléen ; 071 : « Pour les prestations liées à un immeuble, la restauration, les manifestations ou le transport de personnes. »
- `territoires-et-ventes-hors-de-france.md` : la nature « jamais proposée sur une ligne de nuitée, de restauration, de chantier ni de location de courte durée ».
- Proposition : D5, la catégorie du lieu en liste fermée.

**C9 · Qui vérifie sur VIES**

- `territoires-et-ventes-hors-de-france.md` : l'exonération demande « un n° de TVA de l'UE valide sur VIES le jour même, consultation conservée ».
- Maquette : « Vérifier sur VIES demande de pouvoir modifier ce client. » ; le modèle du vendeur émet des factures.
- Proposition : D3, la vérification d'office à l'émission, par qui émet.

## 8. Sources lues

Toutes lues ou cherchées les 09 et 10/12/2026. Légifrance a refusé la lecture (403) des articles demandés [S14] : aucun article du code de commerce, du CGI ni de son annexe II n'a pu être lu dans son texte. Chaque source dit si son texte a été ouvert (« lue ») ou seulement connu par un résumé (« résumé »). Aucune donnée de personne ni de société réelle n'a servi aux recherches.

- **[S1] impots.gouv.fr, « Données de facture à transmettre à l'administration »** (tableau de l'article 41 septies D de l'annexe IV au CGI, mis à jour en août 2026) : https://www.impots.gouv.fr/facturation-electronique-donnees-de-facture — lue (PDF) : SIREN et pays du client, catégorie de l'opération, option pour les débits au 01/09/2026 ; adresse de livraison, majorations de prix, désignation des lignes au 01/09/2027.
- **[S2] BOI-TVA-CHAMP-30-20-10**, version du 01/07/2026 : https://bofip.impots.gouv.fr/bofip/697-PGP.html — résumé : § 10, § 100 (n° valide à la date de l'opération, vérification par le vendeur, correction de la facture), § 110, § 115 (état récapitulatif).
- **[S3] Your Europe, « Check a VAT number (VIES) »**, vérifiée le 18/06/2026 : https://europa.eu/youreurope/business/taxation/vat/check-vat-number-vies/index_en.htm — résumé : garder trace des validations, nom et adresse non fournis par certaines autorités, indisponibilités. N° de consultation lié au n° du demandeur : guides d'éditeurs, résumés.
- **[S4] CNIL, référentiel « gestion des activités commerciales »**, délibération n° 2021-131 du 23/09/2021 : https://cnil.fr/sites/cnil/files/atoms/files/referentiel_traitements-donnees-caractere-personnel_gestion-activites-commerciales.pdf — lue : durées, archivage intermédiaire, trois ans pour la prospection, zones de commentaires, droits, sous-traitant.
- **[S5] collectivites-locales.gouv.fr, FAQ « La facturation électronique pour la gestion publique locale »**, mise à jour le 03/12/2026 : https://www.collectivites-locales.gouv.fr/FAQ/faq-la-facturation-electronique-pour-la-gestion-publique-locale — résumé : SIREN et SIRET obligatoires, SIRET clos rejeté, Chorus Pro plateforme du secteur public, annuaire.
- **[S6] Code de la commande publique, art. D. 2192-2** : https://www.code-commande-publique.com/art-d-2192-2/ — résumé (le site limite la citation) : n° de bon de commande, référence du contrat ou n° d'engagement, code du service chargé du paiement.
- **[S7] HMRC, VATNIEU2100, et GOV.UK, « Selling or moving goods between Northern Ireland and the EU »** : https://www.gov.uk/hmrc-internal-manuals/vat-northern-ireland-and-the-eu/vatnieu2100 — résumé : préfixe XI pour les biens, pas pour les services.
- **[S8] Code de commerce, L. 441-9 (ordonnance n° 2019-359)** : Lefebvre Dalloz, « 1er octobre 2019 : deux nouvelles mentions obligatoires sur les factures », et CMS — résumés : adresse de facturation si différente, n° de bon de commande établi par l'acheteur.
- **[S9] Code de commerce, L. 441-10** : DGCCRF, fiche « Délais de paiement » (economie.gouv.fr), et brochure de la DREETS Nouvelle-Aquitaine — résumés : 60 jours, 45 jours fin de mois, deux calculs.
- **[S10] BOI-TVA-CHAMP-20-50-50** (ancien art. 259 B) : https://bofip.impots.gouv.fr/bofip/1495-PGP — résumé ; article du CIBS non trouvé.
- **[S11] Décret n° 2022-1299 et les quatre mentions nouvelles** : sites d'éditeurs et de conseils (legifiscal.fr, ma-facture-electronique.org) — résumés ; la fiche F31808 d'entreprendre.service-public.fr était en maintenance le 09/12/2026, et la page des mentions d'economie.gouv.fr a refusé la lecture (403).
- **[S12] Annuaire de la facturation électronique** : actualité « Facturation électronique : ouverture de l'annuaire dédié » (economie.gouv.fr) et annuaire public (facturation.chorus-pro.gouv.fr/annuaire) — résumés : adresse de facturation dérivée du SIREN.
- **[S13] Monaco et la facture électronique** : article d'un cabinet de conseil (mathez-compliance.com), citant le CGI, art. 290, I, 4°, a — résumé, non relu.
- **[S14] Légifrance** : https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038414089 — refus (403) le 09/12/2026.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 4 · Catalogue : clients, fournisseurs de la société, services, VIES ». Mêmes conventions que les parties 2 et 3 : **Page**, **Phrase**, **Source**, **Vient de** ; crochets pour ce que l'éditeur remplit ; « Conditionnel » pour ce qui dépend d'une option.

### 9.1 Mentions légales

Rien de propre à la partie.

### 9.2 Politique de confidentialité

**PC4.1 · Les clients de votre société**
- Page : politique de confidentialité, partie « Les données que nous traitons pour votre société ».
- Phrase : « Les fiches de vos clients et de vos fournisseurs, et les documents qui les nomment, sont à votre société, qui en décide : PILIQI les traite pour elle, en sous-traitant. Les documents se gardent dix ans, avec le nom et l'adresse du client tels qu'ils étaient à leur émission. »
- Source : RGPD, art. 28 ; art. 13, § 2, a.
- Vient de : cahier/4 · R23 ; D6 ; `caisse-et-clotures.md` (conservation).

**PC4.2 · La vérification sur VIES**
- Page : politique de confidentialité, partie « Les données que nous traitons pour votre société » (destinataires et durées).
- Phrase : « Quand votre société vend à un professionnel d'un autre pays de l'Union, PILIQI envoie son n° de TVA au service VIES de la Commission européenne et garde la réponse, comme preuve, aussi longtemps que la facture qu'elle justifie. »
- Source : RGPD, art. 13, § 1, e et § 2, a.
- Vient de : D3 (consultation rattachée à la facture) ; `caisse-et-clotures.md` (conservation des documents) ; `cahier/2`, `consultations_vies` (ajout seul).

**PC4.3 · Ce que votre société fait des demandes de ses clients**
- Page : politique de confidentialité, partie « Vos droits » (droits des personnes dont votre société tient les données).
- Phrase : « Si un client de votre société vous demande ses données, vous les exportez depuis sa fiche. [Conditionnel Q4.6, option a ou c : S'il demande leur effacement, vous anonymisez sa fiche ; ses documents restent, comme la loi l'exige.] »
- Source : RGPD, art. 15, 17, 20.
- Vient de : D6, Q4.6.

**PC4.4 · Qui a créé ou modifié une fiche**
- Page : politique de confidentialité, partie « Les données que nous traitons sur les membres de votre équipe ».
- Phrase : « PILIQI garde avec chaque fiche le nom de la personne qui l'a créée ou modifiée, et l'instant, pour prouver qui l'a fait, aussi longtemps que le journal d'audit de la société, [durée du journal d'audit]. »
- Source : RGPD, art. 13, § 2, a.
- Vient de : M4.50 ; `emails-audit-fichiers.md`, qui ne fixe pas de durée unique (« chaque catégorie se conserve selon l'obligation légale qui la concerne ») : l'éditeur remplit le crochet.

### 9.3 Conditions générales d'utilisation

**CG4.1 · Votre fichier clients**
- Page : conditions générales d'utilisation, partie « Vos données et celles de vos clients ».
- Phrase : « Votre société est responsable de son fichier clients : elle informe ses clients, répond à leurs demandes et choisit ce qu'elle garde. PILIQI ne leur envoie aucune publicité. »
- Source : ce que PILIQI promet.
- Vient de : D6.

**CG4.2 · VIES**
- Page : conditions générales d'utilisation, partie « Ventes hors de France ».
- Phrase : « PILIQI vérifie sur VIES le n° de TVA de votre client le jour de la facture et garde la réponse. Il ne garantit pas les autres conditions de l'exonération, dont la preuve du transport, qui restent les vôtres. »
- Source : ce que PILIQI promet.
- Vient de : D3 ; `territoires-et-ventes-hors-de-france.md` (« Preuves d'export et de livraison »).

**CG4.3 · Clients publics**
- Page : conditions générales d'utilisation, partie « Facture électronique ».
- Phrase : « PILIQI prépare la facture d'une entité publique avec les références qu'elle demande ; vous la déposez vous-même sur Chorus Pro. »
- Source : ce que PILIQI promet.
- Vient de : D2 ; `facture-electronique.md`.

**CG4.4 · Vos fournisseurs**
- Page : conditions générales d'utilisation, partie « Société et établissements ».
- Phrase : « Les fiches de vos fournisseurs sont à votre société : chacun de vos établissements les utilise, mais seul l'espace de la société les archive. »
- Source : ce que PILIQI promet.
- Vient de : `catalogue.md` (« Fournisseurs »).

**CG4.5 · Import (Conditionnel : Q4.1, option a ou c)**
- Page : conditions générales d'utilisation, partie « Vos données et celles de vos clients ».
- Phrase : « Vous pouvez importer vos clients, vos services et vos fournisseurs depuis un fichier CSV ; vous restez responsable des données que vous importez. »
- Source : ce que PILIQI promet.
- Vient de : Q4.1.

### 9.4 Cookies et traceurs

Rien de propre à la partie : les filtres, tris et colonnes des listes ne gardent rien dans le navigateur.

## 10. Pour les pages de présentation du site public

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient l'option dite.

**Vos clients**

- « Un client se crée en quelques secondes, depuis la caisse ou la facture, sans quitter la vente. »
  - Règle : `catalogue.md` (« Toute l'équipe qui en a le droit crée un client depuis la vente »).
- « Cherchez « creme », trouvez « Crème » : la recherche ignore les accents et les majuscules. »
  - Règle : `catalogue.md`.
- « Son mode de paiement préféré est déjà choisi quand il paie. »
  - Règle : `catalogue.md`.
- « Vos factures portent tout ce que la loi demande sur votre client : SIREN, adresse, adresse de livraison, n° de commande. »
  - Règle : D1 ; cahier/4 · D2.
- Conditionnel (Q4.1, option a ou c) : « Vous arrivez d'un autre logiciel ? Importez vos clients en un fichier. »
  - Règle : Q4.1.

**Vos clients en Europe**

- « Le n° de TVA de votre client européen est vérifié sur VIES le jour de la facture, et la preuve est gardée. »
  - Règle : D3 ; `territoires-et-ventes-hors-de-france.md`.

**Vos clients publics**

- « Mairie, école, hôpital : votre facture porte le n° d'engagement et le code service, prête pour Chorus Pro. »
  - Règle : D2.

**Vos services**

- « Une réparation, une pose, une livraison : un service se vend comme un produit, sans stock. »
  - Règle : `catalogue.md` (service sans stock ni achat).
- « Un prix à fixer à chaque fois ? Laissez-le vide : seul un membre autorisé le fixe à la vente. »
  - Règle : `prix-et-tva.md` (« Remises et prix dérogatoires ») ; plan L15.

**Vos fournisseurs**

- « Vos fournisseurs sont ceux de votre société : créés une fois, proposés dans chacun de vos établissements. »
  - Règle : `catalogue.md`.
- « Chaque établissement ne voit que ses propres achats chez un fournisseur. »
  - Règle : `catalogue.md`, `isolation-et-lectures.md`.

**Données de vos clients**

- « Chaque établissement a ses propres clients : ils ne s'affichent jamais dans vos autres établissements, ni dans une autre société. »
  - Règle : `isolation-et-lectures.md` ; CLAUDE.md (« Produit »).
- « Votre cabinet comptable ne voit pas vos fiches clients : seulement les pièces que vous lui ouvrez, avec le nom qu'elles portent. »
  - Règle : `cabinets.md` (« ils ne voient ni les fiches des clients […] ; un nom n'apparaît que tel qu'il est écrit sur la pièce »).
- Conditionnel (Q4.6, option a) : « PILIQI vous rappelle les fiches de clients inactifs depuis trois ans, pour que votre fichier reste conforme. »
  - Règle : Q4.6 ; D6.
