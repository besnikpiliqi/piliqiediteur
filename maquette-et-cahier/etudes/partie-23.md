# Étude de complétude · Partie 23 · Intégrations externes et paiement en ligne

Faite le 13/12/2026, sans rien modifier, sur :
- la maquette de la branche `claude/sauvegarde-maquette-cahier` (commit da8411e2, « Partie 19 : images des écrans », qui suit le commit b97d07af de l'étude de la partie 22) ;
- les règles du dépôt au commit d9b8fc01 (parties 2 à 20 installées). Pendant l'étude est arrivé le commit f4cfcdd2, qui installe les règles de la partie 21 (fichier nouveau `donnees-personnelles.md`) :
  - il ne change aucune décision de cette étude ;
  - il décale quelques lignes citées : `isolation-et-lectures.md` après la l. 112 (+1), `paiements-et-avoirs.md` après la l. 103 (+1), `caisse-et-clotures.md` après la l. 131 (+5), `developpement.md` après la l. 97 (+5, « Sécurité » en l. 106 à 123) ; les numéros cités sont ceux de f4cfcdd2, vérifiés sur chaque ancre citée ;
  - les tailles de la section 6 sont mesurées à f4cfcdd2.
- Les règles de l'étude 22 s'écrivent encore : son étude fait foi là où les règles se taisent (option a de ses questions), sauf Q22.1, ouverte. Q16.1, Q16.2, Q17.7, Q18.2 et Q18.4 restent ouvertes : rien n'est bâti ici sur leur option a.

Le plan à 26 modules (module 23, « Intégrations externes et paiement en ligne », phase 3.11, lot L82, étape 11 de la feuille de route) est lu sur la branche `claude/sauvegarde-modules-etapes` (commit 4b7c5f4d), qui seule le porte, l. 3507 à 3606. C'est le cas aussi :
- de ses quatre tables `connexions_integrations`, `comptes_paiement_en_ligne`, `liens_paiement`, `paiements_en_ligne`, absentes du `cahier/2` courant ;
- de ses questions QE4 (le prestataire du paiement en ligne) et QE5 (aucun outil comptable nommé), l. 3880 à 3910 ;
- de PE1 (« PILIQI, prestataire technique »), au `cahier/4` de la branche (l. 2170), absent du `cahier/4` courant.

Le `cahier/2` courant n'a aucune table du lien de paiement ni du compte chez le prestataire. Il a déjà, pour cette partie : `paiements` (mode `paiement_en_ligne`, colonne `evenement_prestataire`, contrainte `paiements_en_ligne_sans_vendeur`), `connexions_bancaires` (vide tant qu'aucun agrégateur n'est accepté, C16.6), `echanges_interfaces` (dont la liste des interfaces ne connaît ni le paiement en ligne ni un outil comptable) et `liens_des_devis`.

Lu pour l'étude :

- `CLAUDE.md` ; `.claude/feuille-de-route.md` (étape 11, l. 26).
- Les règles :
  - en entier : `paiements-et-avoirs.md` ;
  - par passages : `outillage.md` (l. 1 à 74, dont l. 27, 28 et 74), `ecrans.md` (l. 18, 37 à 51), `comptabilite.md` (l. 12 à 105), `isolation-et-lectures.md` (en entier), `facture-electronique.md` (l. 20, 51 à 64, 102 à 113), `tva-exigible-et-regimes.md` (l. 23, 40 à 51), `caisse-et-clotures.md` (l. 43, 56, 104 à 145), `developpement.md` (l. 37 à 39, « Vitesse » et « Sécurité », l. 106 à 123), `connexion-et-securite.md` (l. 28 à 46), `emails-audit-fichiers.md` (l. 33 à 44, 86 à 95), `societe-et-etablissements.md` (l. 14 à 30, 125 à 135), `comptes-et-equipe.md` (l. 26, 30 à 70), `devis.md` (l. 27, 40 à 68), `cabinets.md` (l. 17 à 32), `production-comptable-du-cabinet.md` (l. 24 à 30), `equipe-du-cabinet.md` (l. 17, 32, 60 à 64), `missions-du-cabinet.md` (l. 29, 42 et 43), `declaration-de-tva.md` (l. 46 à 48).
- `cahier/1` : § 30 (« Interfaces et intégrations externes », l. 1316 à 1340) et ENF-08 (SSO « en option »).
- `cahier/4` : R17 (l. 2639, paiement en ligne), EQ10 (l. 1851, forme de la signature, et son complément de l'étude 17), R263 (l. 7935, lettre de mission) ; par leur titre : S19, S20, R44, R60, R65 à R67, R81, R86, R242, R261, R323, R325.
- `cahier/5` : L82 (l. 2476 à 2490), L57 (l. 2111 à 2119), L67, L69, la table 5.9 des services extérieurs (l. 3226 à 3250) et S115 à S117 (l. 3162 à 3164).
- `cahier/8` : `app-domain-facturation.md`, l. 54 (`ModePaiement`, « garder ») ; `tests-unit-et-appuis.md`, l. 86.
- `PARTIES-ET-ECRANS.md` : l. 31 et l. 451 (la partie 23 n'a aucun écran rangé).
- Les études :
  - 22 en entier, comme modèle ; 21 (D4, LR21.1, IL21.4) et 20 par leur plan ;
  - 6 (l. 84, 132, 144, 230 : le paiement en ligne hors de toute caisse personnelle) ; 7 (l. 137, 143, 262, 350 : N7.3, D3 sur la signature simple du devis, Q6.1) ; 8 (l. 135, 257, 670 : réservation payée en ligne, empreinte) ; 10 (M10.17, M10.39, Q10.2, F10.6) ; 11 (M11.13, M11.18, D3, N11.7) ; 16 (N16.4, C16.6) ; 17 (M17.62, Q17.5) ; 18 (M18.7).
- Le code existant (`/home/user/piliqiediteur`, commit d9b8fc01) :
  - `app/Domain/Facturation/Enums/ModePaiement.php` : cinq modes (`virement`, `cheque`, `especes`, `carte_bancaire`, `prelevement`), aucun paiement en ligne ;
  - `app/Providers/FournisseursExternesServiceProvider.php` : chaque service extérieur a un pilote réel et un pilote `faux`, choisis par la configuration (Sirene, RNE, recommandé, Ordre, plateforme agréée, VIES) ;
  - aucune route, aucun contrôleur, aucun test d'un prestataire de paiement, d'un lien de paiement ni d'un outil comptable.
- Le code de la maquette : `app-etab.js` (l. 36, `MODES_PAIEMENT` ; l. 525 à 568, fiche d'une facture, « Encaisser », « Envoyer par e-mail », « Relancer » ; l. 626 à 628, « Nouveau paiement »), `app-listes.js` (l. 289, « Paiements »), `app-etab2.js` (l. 107, encaissements de la clôture), `app-core.js` (l. 455 et 465) et `app-fin.js` (l. 319) (« Paiement en ligne préparé par le cabinet », pour un acompte d'impôt sur les sociétés), `app-cab.js` (l. 177, « sans OCR ») ; aucun compte chez un prestataire, aucun lien de paiement, aucune page publique de paiement dans `maquette/demo/*.js`.
- Les images :
  - vues : `en-cours/images-module-07/N7.3-modele-envoi-d-une-facture-clair-1280.webp`, `en-cours/images-module-07/E7.6-fiche-facture-envois-clair-1280.webp`, `en-cours/images-module-06/E6.5-paiements-modes-et-cloture-clair-1280.webp`, `en-cours/images-module-11/N11.7-banque-operations-a-affecter-clair-1280.webp` ;
  - lues dans leur fichier `.html` (texte de l'écran, sans l'image) : `en-cours/images-module-07/E7.6-facture-envoyer-par-e-mail-premier-envoi.html`, `en-cours/images-module-07/E7.6-facture-encaisser-refuse-sept-jours.html` et `en-cours/images-module-06/N6.9-rembourser.html` (« Paiement en ligne » dans la liste des modes) ;
  - par leur LISEZMOI seulement : E6.10 du module 6, N7.1 du module 7 (états de la page du lien d'un devis), N17.6 et N17.7 du module 17 (signature de la lettre de mission) ;
  - non ouvertes, citées seulement comme image « Tel qu'il est » : `modeles/ecrans/etablissement/011-clotures-de-caisse-etablissement-mtr.webp` ; `modeles/ecrans/societe/102-journal-d-audit.webp` (vue par l'étude 22) ; `modeles/ecrans/cabinet/159-mobile-express-ventes-et-achats.webp`, `161-mobile-express-banque.webp` ; `modeles/ecrans/etablissement/001-tableau-de-bord-etablissement-mtr.webp`.
- Les textes de droit et les normes de la section 8, lus le 13/12/2026, chacun avec ce qui n'en est lu qu'en résumé.

Décisions de l'éditeur appliquées :

- Écrans :
  - les écrans de la société et des établissements tirés de la maquette unique se gardent tels quels, complétés seulement de ce qu'une règle exige, à leur style, sans rien retirer ni changer d'autre (13/12/2026) ;
  - les écrans de l'espace du cabinet se modernisent (10/12/2026, confirmée le 13/12/2026) ;
  - les écrans nouveaux se dessinent au style nouveau de `ecrans.md` (09/12/2026) ; chaque image est acceptée sauf refus de l'éditeur (13/12/2026) ;
  - un écran existant complété donne son image « Tel qu'il est » et la liste précise de ce qui change (13/12/2026).
- PILIQI ne fait aucune opération de banque (12/12/2026) : il note les paiements et les remboursements, ne détient jamais de fonds, n'initie aucun paiement et ne garde aucun numéro de carte.
- Le paiement en ligne existe : par un lien, sur le compte de l'établissement chez son prestataire, l'argent allant à l'établissement, jamais à l'éditeur (02/11/2026) ; PILIQI l'enregistre seul, sans vendeur ; un devis ne se paie pas en ligne ; l'établissement paie les frais (09/12/2026).
- Chaque service extérieur de `outillage.md`, l. 28, se soumet à l'éditeur, un par un, avant le code ; un service non accepté reste simulé dans la maquette ; un service payant ou qui reçoit des données de PILIQI aussi (l. 27). Les questions qui les touchent restent ouvertes pour le code : leur option a ne vaut que pour les images (13/12/2026).
- Le cabinet lié et l'expert-comptable déclaré ont les mêmes droits ; seule la place change (12/12/2026). La section 2.1 le dit geste par geste.
- On dit « établissement », jamais « magasin » (07/12/2026).
- L'isolation des sociétés et des établissements est stricte.
- L'éditeur n'a jamais à répondre : chaque question porte une option a recommandée, la plus sûre, qui s'applique sans réponse ; elle ne remplace jamais une décision écrite (13/12/2026).

Repères utilisés :

- M23.1 à M23.44 : manques.
- D1 à D6 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur.
- Q23.1 à Q23.12 : questions à l'éditeur.
- Écrans :
  - E23.1 à E23.10 : écrans existants des établissements, de la société ou d'une étude acceptée, complétés ;
  - R23.1 et R23.2 : écrans du cabinet, à moderniser ;
  - N23.1 à N23.6 : écrans nouveaux ;
  - F23.1 à F23.4 : défauts ;
  - EM23.1 à EM23.3 : e-mails.
- IL23.1 à IL23.5 : lignes d'isolation à écrire ; LR23.1 à LR23.9 : lignes de règle à écrire.
- C23.1 à C23.9 : contradictions.
- [S1] à [S14] : sources (section 8).
- PC23.n, CG23.n : phrases pour les pages légales (section 9).
- Repères d'autres textes : « cahier/4 · R17 » est une entrée existante ; « D4 de l'étude de la partie 21 » est un repère d'une autre étude ; « QE4 du plan » et « PE1 du plan » sont de la branche, absents du `cahier/4` courant.

Vocabulaire :

- Le « prestataire » est le prestataire de services de paiement agréé (établissement de paiement, de monnaie électronique ou de crédit) chez qui l'établissement a ouvert, en son nom, son « compte de paiement en ligne ». L'argent du client y arrive ; PILIQI n'y touche jamais.
- Le « lien de paiement » est l'adresse d'une page publique de PILIQI, propre à une facture émise ; la « page du prestataire » est la page de paiement que le prestataire héberge chez lui, où le client choisit son moyen et paie.
- La « notification » est le message signé que le prestataire envoie à PILIQI (paiement confirmé, refusé, contesté, remboursé, versement fait). Elle ne se confond pas avec le webhook que PILIQI envoie à un outil de la société (partie 22).
- La « confirmation » est le moment où le prestataire dit que la somme est à la disposition de l'établissement sur son compte chez lui ; le « versement » est le virement que le prestataire fait ensuite de ce compte vers la banque de la société, frais retenus.
- La « contestation » est le retrait d'une somme par le prestataire à la demande de la banque du client (opposition à un paiement par carte, rejet ou remboursement d'un prélèvement) ; le « litige gagné » est le retour de cette somme à l'établissement.
- Un « remboursement chez le prestataire » est celui que l'établissement fait lui-même dans son compte chez le prestataire ; PILIQI ne le fait jamais, il le note.
- Une « intégration » est la connexion d'une société ou d'un établissement à un service extérieur : le compte de paiement en ligne, et les services de `outillage.md`, l. 28, une fois acceptés.

Ce que couvre la partie 23, et où c'est défini :

| Sujet | Définition lue | Ce qu'elle en dit |
|---|---|---|
| Objet | Plan, module 23, l. 3507 à 3520 ; feuille de route, étape 11 | « Couche d'intégrations externes (paiement en ligne, outils comptables), branchée sur les événements » ; PILIQI enregistre seul le paiement confirmé, sans vendeur ; frais à l'établissement ; argent jamais à l'éditeur ; contestation en contre-passation |
| Paiement en ligne | `paiements-et-avoirs.md`, l. 16, 30, 31 à 38, 52, 58 à 60, 88 | Lien sur une facture émise, restant dû, fin à la facture soldée ; carte, depuis sa banque, PayPal ; enregistrement seul, date de confirmation, jeton = identifiant de l'événement ; contestation ; remboursement fait chez le prestataire puis noté |
| Caisse et clôtures | `caisse-et-clotures.md`, l. 43 et 56 | Hors de toute caisse personnelle ; compté dans la clôture du jour, mode « Paiement en ligne » |
| Comptabilité | `comptabilite.md`, l. 42, 50, 52, 57 | `5118` paiements en ligne à encaisser ; journal `CA-EL` ; la remise du prestataire solde `5118` |
| Banque | `comptabilite.md`, l. 89 à 99 ; études 10 (Q10.2) et 16 (C16.6) | Import des relevés seulement, sans service extérieur ni clé de banque ; propositions de rapprochement |
| TVA et e-reporting | `tva-exigible-et-regimes.md`, l. 23 ; `facture-electronique.md`, l. 52 à 64 | Mois de la TVA = date de réception ; statut 212 « Encaissée » à cette date ; e-reporting des paiements des particuliers |
| Services extérieurs | `outillage.md`, l. 27 et 28 ; `cahier/5`, 5.9 ; `cahier/1`, § 30 | Chaque service soumis à l'éditeur avant le code : signature eIDAS, agrégateur, OCR, réception d'e-mails, autres plateformes agréées, SSO, API et OAuth 2.0 ; « Paiement en ligne, outils comptables, outils du client » attendent leur choix (L82) |
| Formulaires et pages | `ecrans.md`, l. 50 et 51 | Aucune page ne charge rien d'un autre site ; aucun formulaire ne part vers un autre site ; `form-action` ne s'élargit que pour un service accepté |
| Signature | `devis.md`, l. 65 à 68 ; `equipe-du-cabinet.md`, l. 60 à 64 ; `cahier/4` · EQ10, R263 ; étude 7, D3 | Signature simple du devis ; lettre de mission signée avec double authentification ; aucune signature eIDAS tant qu'aucun service n'est accepté |
| OCR, e-mails reçus, SSO | `emails-audit-fichiers.md`, l. 93 ; `connexion-et-securite.md` (« Pas de SSO tant que l'éditeur ne le demande pas ») | Aucun OCR avant son acceptation ; aucun SSO |
| Outils comptables | Plan, QE5 ; `cabinets.md`, l. 17 à 32 ; `comptabilite.md` (FEC) | Aucun outil nommé ; exports CSV, XLSX et FEC ; le cabinet lié lit dans PILIQI |

## 1. En bref

- **La règle du paiement en ligne existe ; rien d'autre de la partie n'existe, et l'accord de l'éditeur sur le prestataire manque.**
  - Ce qui existe :
    - `paiements-et-avoirs.md`, « Paiement en ligne » (l. 31 à 38) : un lien sur une facture émise, le compte de l'établissement chez son prestataire, l'argent jamais à l'éditeur, le restant dû, l'enregistrement par PILIQI seul, sans vendeur, la contestation en contre-passation, les frais à l'établissement ; la clôture du jour (`caisse-et-clotures.md`, l. 56) ; le journal `CA-EL` et `5118` (`comptabilite.md`) ; la banque par l'import des relevés seulement (l. 90) ;
    - au `cahier/2`, le mode `paiement_en_ligne` des paiements et `paiements_en_ligne_sans_vendeur` ; dans la maquette, « Paiement en ligne » dans la fenêtre « Rembourser » (N6.9) ;
    - aucun écran rangé (`PARTIES-ET-ECRANS.md`, l. 451), aucun code ; `ModePaiement` n'a pas le mode (F23.2).
  - Ce qui manque :
    - l'accord de l'éditeur sur le prestataire, que `outillage.md`, l. 27 et 28, exige avant le code (Q23.1, ouverte), et sur chaque autre service de la l. 28 (Q23.6 à Q23.12, ouvertes) ;
    - ce qui garde PILIQI hors des services de paiement, le compte chez le prestataire, le lien et sa page, l'attente, le refus, le trop-perçu, la contestation tardive, le remboursement signalé, le versement à la banque, les données gardées : un fichier nouveau `integrations-et-paiement-en-ligne.md` (LR23.1) ;
    - tous les écrans du paiement en ligne.
  - Le plan (module 23) est repris, corrigé sur quatre points : l'unicité de l'empreinte du lien (C23.2), le montant figé (C23.4), « rien n'est jamais remboursé » (C23.5), les statuts d'un paiement (C23.8) ; `connexions_integrations` n'est pas créée (Q23.12, option a) ; le journal des interfaces garde la notification réduite, jamais son corps (C23.9).
- **Manques : 44** (section 3) :
  - 33 de droit (hors des services de paiement, lien et enregistrement, après le paiement, frais et versement, données, fin du compte, services de la l. 28) ;
  - 6 besoins des professionnels et du client qui paie ;
  - 1 d'écrans et d'états, avec le tableau des états de six objets ;
  - 1 d'isolation, qui couvre cinq lectures nouvelles ;
  - 1 de vitesse, avec son tableau ;
  - 2 pour le lot du code : cinq tables (`comptes_paiement_en_ligne`, `liens_paiement`, `paiements_en_ligne`, `remboursements_signales`, `versements_prestataire`), et ce qui se reprend du code existant.
- **Six décisions de droit (section 4)** :
  - D1 : PILIQI reste hors des services de paiement : l'argent va au compte de l'établissement chez son prestataire ; le client choisit son moyen, donne son ordre et son consentement sur la page du prestataire ; ni initiation, ni lecture de comptes, ni carte. Sources : CMF, L. 314-1, L. 521-1, L. 521-2, L. 572-5 [S2] ; DSP2, art. 3, j [S1] ; ACPR [S4], [S5].
  - D2 : le lien d'une facture émise (une facture d'acompte comprise, jamais un devis) ; le restant dû fixé au passage pour une heure ; le paiement enregistré à la confirmation, les fonds mis à la disposition de l'établissement chez le prestataire ; l'attente et le refus n'enregistrent rien ; un an ; sept jours après un devis signé hors de l'établissement. Sources : Code de commerce, L. 441-9, I [S6] ; BOI-TVA-BASE-20-20, § 40 et 50 [S7] ; [S4], diapositive 7.
  - D3 : une contestation se contre-passe à toute date ; le litige gagné est un nouveau paiement ; le remboursement fait chez le prestataire prépare la note, que l'établissement fait ; le prélèvement suit Q23.4 (option a : aucun) ; les notifications se lisent quinze mois après la coupure. Sources : CMF, L. 133-24, L. 133-25, L. 133-25-1 [S2] ; DSP2, art. 71, 76 et 77 [S1].
  - D4 : aucun frais ni pénalité ajoutés au lien ; le versement se propose contre `5118`, les frais vers la charge du prestataire ou en attente de sa facture. Sources : CMF, L. 112-12 [S2] ; DSP2, art. 62, § 4 [S1] ; Code de commerce, L. 441-10, II, et D. 441-5 [S6].
  - D5 : aucune carte, aucun IBAN du payeur, aucun script du prestataire dans les pages de PILIQI ; le strict nécessaire envoyé ; la notification gardée réduite ; le prestataire n'est pas un sous-traitant de PILIQI. Sources : CNIL, délibération n° 2018-303 [S8] ; RGPD, art. 4 et 28 [S14] ; PCI DSS, SAQ A [S12, lu en résumé].
  - D6 : le compte, branché et coupé par le propriétaire seul, sous double authentification, jamais depuis un poste reconnu ; le SIREN du titulaire comparé ; secrets chiffrés, l'ancien gardé 24 heures ; coupé d'office à la fermeture ou à la cession ; alerte de sécurité. Sources : CMF, L. 133-24 [S2] ; [S8], art. 4.2.
- **Douze questions (section 5), option a par défaut** :
  - Q23.1 : un seul prestataire, choisi par l'éditeur, agréé, à page hébergée ; **reste ouverte** (décision écrite de `outillage.md`) : l'option a vaut pour les images, le code attend l'accord, avec le nom du prestataire.
  - Q23.2 : un trop-perçu devient un crédit du client.
  - Q23.3 : une société suspendue, résiliée ou révoquée : ses liens n'acceptent plus de paiement ; les notifications des paiements passés s'enregistrent.
  - Q23.4 : pas de prélèvement SEPA par le lien.
  - Q23.5 : le compte au propriétaire seul ; le lien à tout compte autorisé à encaisser dans l'établissement.
  - Q23.6 à Q23.12 : aucun agrégateur bancaire, aucun service de signature eIDAS, aucun OCR, aucune adresse de collecte des e-mails, aucun SSO, aucune plateforme agréée autre que SUPER PDP, aucun connecteur ni OAuth 2.0 ; **chacune reste ouverte pour le code** (`outillage.md`, l. 28) : l'option a ne vaut que pour les images, qui n'en montrent rien.
- **Écrans (section 6)** :
  - à compléter : E23.1 à E23.10 (fiche d'une facture, modèles d'e-mail de la facture et de la relance, fenêtres d'envoi, liste des paiements, clôture du jour, menu « Paramètres » d'un établissement, « Affecter une opération », « Rembourser », « À faire », menu de la société) ; images vues : E7.6, N7.3, E6.5, N11.7 ; lues par leur fichier `.html` : la fenêtre d'envoi de E7.6, N6.9 ; 102 vue par l'étude 22 ;
  - à moderniser : R23.1 (« Ventes et achats » du dossier) et R23.2 (banque du dossier) ;
  - nouveaux : N23.1 à N23.6 (« Paiement en ligne » d'un établissement, ses notifications, la page publique du lien, les pages de retour, « Intégrations » de la société, les fenêtres du compte) ;
  - e-mails : EM23.1 à EM23.3 (contestation, compte à reconnecter, alerte de sécurité) ;
  - défauts : F23.1 (le mode manque à la clôture du jour et au filtre des paiements), F23.2 (`ModePaiement`), F23.3 (plan), F23.4 (`cahier/1`, § 30, sans le prestataire).
- **Contradictions : 9** (section 7), dont C23.1 (`outillage.md` contre l'étape 11 de la feuille de route), C23.2 (l'unicité de l'empreinte contre le protocole, point 2) et C23.5 (« rien n'est jamais remboursé » contre la décision du 12/12/2026).
- **Parité** : le cabinet lié et l'expert-comptable déclaré lisent les mêmes choses, chacun à sa place (les paiements en ligne, les contre-passations, la clôture du jour, le versement et son affectation, `CA-EL`, l'export) ; ni l'un ni l'autre ne voit le compte chez le prestataire, ne crée de lien, ne note de remboursement ni ne reçoit les « À faire » de l'établissement (2.1).
- **Isolation** : cinq lectures hors portée nouvelles (IL23.1 à IL23.5), toutes dans le fichier nouveau ; la page publique désignée par un uuid public et un secret comparé à son empreinte, sans unicité nouvelle ; une notification lue par la seule ligne de son compte, signature vérifiée avant toute autre lecture ; l'identifiant chez le prestataire unique dans la société seulement ; aucun compte ni secret partagé entre deux établissements.
- **Vitesse** : chaque écran sur des index à ajouter (liens et passages d'une facture, paiements reçus non versés, versements à affecter, remboursements à noter, comptes en erreur) ; la clôture lit sa table des totaux par mode ; notifications et versements traités en file, un par un.
- **Taille des règles** : le fichier nouveau fait 8 954 caractères ; `isolation-et-lectures.md`, à 39 433 après l'étude 22, se partage : l'espace de la société part, sans un mot changé, dans `isolation-espace-de-la-societe.md` (21 971), et il reste 19 107 ; `paiements-et-avoirs.md` passe à 37 085 ; aucun fichier ne dépasse 40 000.
- **Incertain** :
  - la qualité de PILIQI, hors des services de paiement et non agent, repose sur la lecture des critères de l'ACPR (D1) : à confirmer par un professionnel ;
  - le BOFiP ne dit rien de la carte ni du paiement en ligne : la date d'encaissement à la confirmation vient du Code de commerce et de l'ACPR (D2) ;
  - la TVA des commissions du prestataire : PILIQI reprend sa facture telle qu'elle est (D4) ;
  - le règlement sur les services de paiement et la DSP3 [S9], eIDAS [S11], le questionnaire SAQ A [S12] et l'ICS et la RUM [S13] ne sont lus qu'en résumé, ou pas du tout ;
  - les places de LR23.3, LR23.6, LR23.7 et LR23.8 suivent les lignes de l'étude 22, pas encore écrites : elles se recalent sur leur place réelle.

## 2. Ce qui est complet

### 2.1 Où chacun lit et agit : le cabinet lié et l'expert-comptable déclaré, geste par geste

Ni l'un ni l'autre n'ouvre un établissement du client (`cabinets.md`, l. 17) ; ni l'un ni l'autre ne reçoit jamais la vente, l'encaissement ni les réglages d'un établissement (l. 83 et 84). Le cabinet lié lit dans le dossier de son client, dans l'espace de son cabinet ; l'expert-comptable déclaré lit dans l'espace de la société, sur la page « Ventes et achats » qui est la même (l. 37).

| Geste | Cabinet lié : où | Expert-comptable déclaré : où | Condition | Règle | Maquette | Écart |
|---|---|---|---|---|---|---|
| Voir un paiement en ligne (facture, date de réception, montant, « Paiement en ligne », sans vendeur) | « Ventes et achats » du dossier, journal « Encaissements », filtré par mode | « Ventes et achats » de l'espace de la société, même journal | Case « Paiements : voir » | `cabinets.md`, l. 17, 18 et 25 ; `paiements-et-avoirs.md`, l. 30 | Le filtre des modes ne connaît pas « Paiement en ligne » (`app-etab.js`, l. 36, repris partout) | R23.1, E23.4 : le mode s'ajoute au filtre ; l'auteur se lit « Paiement en ligne (sans vendeur) » |
| Voir la contre-passation faite par PILIQI après une contestation | Même journal | Même journal | Case « Paiements : voir » | `paiements-et-avoirs.md`, l. 30 et 34 | Aucune | R23.1 : l'auteur se lit « PILIQI (contestation chez le prestataire) » |
| Voir la clôture du jour et sa ligne « Paiement en ligne » | « Ventes et achats », journal « Clôtures » | Même page | Case « Clôtures de caisse : voir… » | `caisse-et-clotures.md`, l. 56 ; `cabinets.md`, l. 18 | La clôture ne montre pas ce mode | E23.5, R23.1 |
| Voir le versement du prestataire et son affectation (`512`, `5118`, frais) | Dossier du client, banque partagée et comptabilité de la société | Espace de la société, « Banque » et « Comptabilité » | Partage « banque en lecture seule » ; comptabilité selon `comptabilite.md` | `comptabilite.md`, l. 52, 89 à 99 ; `cabinets.md`, l. 38 et 44 | N11.7 n'a pas de part « Versement du prestataire » | E23.7 |
| Affecter le versement du prestataire | Depuis le dossier, en « Tenue dans PILIQI » quand il tient la comptabilité de la société, ou dans sa production en « Tenue par mon cabinet » | Espace de la société, quand il tient la comptabilité | Qui tient la comptabilité (`comptabilite.md`, l. 12 à 22) | `comptabilite.md`, l. 52 et 91 | Même manque | E23.7 |
| Lire le journal `CA-EL` et le FEC | Dossier | Espace de la société | Selon `comptabilite.md` | `comptabilite.md`, l. 50 ; `cabinets.md`, l. 44 | Rien à changer | Aucun |
| Exporter le journal des encaissements en CSV | « Ventes et achats » du dossier | « Ventes et achats » de l'espace de la société | Case « Paiements : voir » | `cabinets.md`, l. 25 | Rien à changer | Le mode « Paiement en ligne » sort dans sa colonne |
| Voir le compte chez le prestataire, créer, envoyer ou retirer un lien, brancher ou couper le compte | Jamais | Jamais | — | `cabinets.md`, l. 17, 83 et 84 | Rien | Aucun : la base le refuse (D6) |
| Noter un remboursement fait chez le prestataire | Jamais | Jamais | — | `cabinets.md`, l. 83 ; `paiements-et-avoirs.md`, l. 58 et 59 | Rien | Aucun |
| Recevoir les « À faire » du paiement en ligne (contestation, remboursement à noter, compte à reconnecter) | Jamais | Jamais | — | `cabinets.md`, l. 32 (leurs « À faire » sont ceux du suivi des pièces) | Rien | Une contre-passation née d'une contestation est une pièce nouvelle du mois : elle entre dans « N pièces nouvelles en [mois] » comme toute pièce |

### 2.2 Ce que les règles tiennent déjà, et ce que la maquette en montre

| Point | Règle | Maquette | Ce qui manque |
|---|---|---|---|
| Le principe : un lien sur une facture émise, le compte de l'établissement chez son prestataire, l'argent jamais à l'éditeur, le restant dû, la fin quand la facture est soldée | `paiements-et-avoirs.md`, l. 33 | Rien | Le compte, le lien, la page publique, leurs états (N23.1 à N23.4) ; la forme du lien (D2) |
| L'enregistrement par PILIQI seul, sans vendeur, mode « Paiement en ligne », jamais saisi | `paiements-et-avoirs.md`, l. 16, 30, 35 ; `cahier/2`, `paiements_en_ligne_sans_vendeur` | « Nouveau paiement » et `MODES_PAIEMENT` n'ont pas ce mode, ce qui est juste : il ne se saisit jamais | Ce qui est confirmé, et quand (D2) ; l'attente, le refus (D2) |
| La date de réception et le jeton | `paiements-et-avoirs.md`, l. 38 et 88 | Rien | Ce que veut dire « confirme » pour un moyen qui n'est pas immédiat (D2) |
| La contestation en contre-passation par PILIQI, le litige gagné en nouveau paiement | `paiements-et-avoirs.md`, l. 34 et 52 | Rien | Les délais, la contestation tardive, la contestation après la coupure du compte (D3) |
| Le remboursement fait chez le prestataire, puis noté | `paiements-et-avoirs.md`, l. 34 et 58 ; images E6.10 et N6.9 (« Paiement en ligne » dans la liste des modes) | E6.10, N6.9 | La notification du remboursement, qui n'enregistre rien et prépare la note (D3, E23.8) |
| Les frais à l'établissement, jamais déduits | `paiements-et-avoirs.md`, l. 37 | Rien | Aucun frais au client, aucune pénalité dans le lien (D4) ; le versement net à la banque (E23.7) |
| Hors de toute caisse personnelle ; dans la clôture du jour | `caisse-et-clotures.md`, l. 43 et 56 | Relevés du module 6 (LISEZMOI, l. 133 et 138) : juste ; la clôture du jour ne montre pas le mode | E23.5 |
| Les écritures | `comptabilite.md`, l. 42, 50, 52, 57 | Écritures du module 11 | La part « Versement du prestataire » (E23.7) |
| TVA et e-reporting d'un paiement en ligne | `tva-exigible-et-regimes.md`, l. 23 ; `facture-electronique.md`, l. 52 à 64 | Rien à montrer de plus | Rien : la date de réception fixe le mois et le statut 212 ; l'effet d'une contre-passation se vérifie au bac à sable de SUPER PDP, comme la règle le dit |
| Un devis ne se paie pas en ligne | `paiements-et-avoirs.md`, l. 36 ; `devis.md`, l. 51 | N7.1 : la page du lien d'un devis n'a aucun bouton de paiement | Rien |
| Aucun paiement pendant sept jours après un devis signé hors de l'établissement | `paiements-et-avoirs.md`, l. 45 ; `devis.md`, l. 68 | Rien | Le lien suit la même règle (D2) |
| La banque par l'import des relevés | `comptabilite.md`, l. 90 | N10.5, N11.7 | Rien ; l'agrégateur reste une question (Q23.6) |
| La signature : simple pour le devis, sous double authentification pour la lettre de mission | `devis.md`, l. 65 à 68 ; `equipe-du-cabinet.md`, l. 60 à 64 ; `cahier/4` · EQ10, R263 | N7.1, N17.6, N17.7 | Rien ; le service eIDAS reste une question (Q23.7) |
| Aucun OCR, aucun SSO, aucune autre plateforme agréée | `emails-audit-fichiers.md`, l. 93 ; `connexion-et-securite.md` ; `facture-electronique.md` | `app-cab.js`, l. 177 (« sans OCR ») | Rien ; Q23.8 à Q23.11 |
| Les exports pour un outil comptable (FEC, CSV, XLSX) | `comptabilite.md` ; `cabinets.md`, l. 25 | Modules 11, 13 à 16 | Rien ; aucun connecteur (Q23.12) |
| Le journal à part des interfaces | `emails-audit-fichiers.md`, l. 40 | Sans objet | `echanges_interfaces` ne connaît pas le paiement en ligne (M23.33) |
| Aucune page ne charge rien d'un autre site ; aucun formulaire vers un autre site | `ecrans.md`, l. 50 et 51 | Respecté | Le lien mène à la page du prestataire par une simple navigation (D5) |
| Les secrets jamais dans le code, le dépôt ni les journaux | `developpement.md`, « Sécurité » (l. 106 à 123) | Sans objet | Ce que PILIQI garde du compte chez le prestataire (D6) |

## 3. Ce qui manque

### 3.1 Le droit

**PILIQI hors des services de paiement**

- **M23.1 · Aucune règle ne dit à quelle condition PILIQI reste hors des services de paiement.** PE1 du plan (« prestataire technique ») n'est pas au `cahier/4` courant ; R17 cite le CMF sans l'avoir relu. Fournir un service de paiement à titre habituel sans en être un prestataire est interdit [S2, L. 521-1 et L. 521-2] et puni de trois ans d'emprisonnement et de 375 000 € d'amende [S2, L. 572-5]. L'exclusion du prestataire technique ne vaut que s'il n'entre « à aucun moment » en possession des fonds [S2, L. 314-1, III, 7° ; S1, art. 3, j]. → D1, LR23.1.
- **M23.2 · Recueillir l'ordre de paiement et le consentement du payeur, ou les transmettre au prestataire, fait de PILIQI un agent du prestataire**, qui doit être déclaré à l'ACPR et inscrit au REGAFI avant d'agir [S4, diapositive 13]. Une page de PILIQI qui demanderait la carte, ou un bouton qui donnerait l'ordre de payer, y mènerait. → D1.
- **M23.3 · « Depuis sa banque » (`paiements-et-avoirs.md`, l. 33) est un service d'initiation de paiement** [S2, L. 314-1, II, 7°], que l'exclusion du prestataire technique ne couvre pas (III, 7°, « à l'exception des services d'initiation de paiement et des services d'information sur les comptes »). Il ne peut être que celui du prestataire, sur sa page. → D1.
- **M23.4 · L'agrégateur bancaire est un service d'information sur les comptes** [S2, L. 314-1, II, 8°], hors de la même exclusion : PE1 ne peut pas le couvrir. S'il est accepté, il est fourni par un prestataire agréé, qui en répond, et PILIQI ne reçoit que ce que la société lui demande de transmettre. → Q23.6 (ouverte), D1.

**Le lien et l'enregistrement**

- **M23.5 · Ce que « le prestataire confirme » veut dire n'est écrit nulle part** (`paiements-et-avoirs.md`, l. 35 et 38). Pour une carte, la confirmation suit l'autorisation et la capture ; pour un virement « depuis sa banque » ou un paiement PayPal, le prestataire peut dire « en cours » avant de dire « reçu ». Le règlement est réputé fait à la date où les fonds sont mis à la disposition du bénéficiaire [S6, L. 441-9, I] ; un virement est encaissé à son inscription au compte du fournisseur [S7, § 50] ; dans l'acquisition, la somme est disponible pour le bénéficiaire dès qu'elle est créditée sur le compte du prestataire [S4, diapositive 7]. → D2.
- **M23.6 · Un paiement en attente, puis refusé ou abandonné, n'a aucune règle.** Rien ne s'enregistre, mais l'établissement et le client doivent le voir, et la facture ne doit pas paraître payée. → D2.
- **M23.7 · Le montant du lien est figé à sa création dans le plan** (`liens_paiement.montant`, contrainte `paiements_en_ligne_montant_du_lien`), alors que la règle dit « le restant dû ». Un paiement au comptoir ou un avoir entre la création et le paiement rend ce montant faux. → D2 (le montant se fixe quand le client passe à la page du prestataire, pour une heure), C23.4.
- **M23.8 · Le trop-perçu.** Un paiement confirmé après que la facture a été soldée autrement : L82 dit « ce que devient le trop-perçu attend la réponse de l'éditeur ». → Q23.2.
- **M23.9 · La durée d'un lien n'est pas dite** (`liens_paiement.expire_le` sans durée). → D2 (un an au plus, renouvelable).
- **M23.10 · La règle des sept jours** (`paiements-et-avoirs.md`, l. 45 ; `devis.md`, l. 68) refuse tout paiement d'une facture née d'un devis signé hors de l'établissement ; le lien n'en dit rien. → D2.
- **M23.11 · La consigne de l'étude ouvre le lien à « une facture, un acompte ou un devis accepté »** ; la règle ne l'ouvre qu'à une facture émise (l. 33 et 36), comme le plan (« pour un devis, l'établissement le transforme d'abord en facture »). Une facture d'acompte émise est une facture ; un reçu d'acompte d'un devis n'en est pas une. → D2, C23.3.
- **M23.12 · Qui branche le compte, qui crée, envoie et retire un lien** : le plan (propriétaire seul pour le compte, déclencheur `comptes_paiement_en_ligne_par_le_proprietaire` ; droit `paiement.creer` pour le lien) n'est dans aucune règle. → Q23.5, D6.

**Après le paiement**

- **M23.13 · Les délais d'une contestation ne sont pas dits.** L'utilisateur signale une opération non autorisée jusqu'à treize mois après le débit [S2, L. 133-24] ; un prélèvement SEPA se rembourse sans condition pendant huit semaines [S2, L. 133-25, III, et L. 133-25-1 ; S1, art. 76 et 77]. La contre-passation peut donc tomber dans un mois déclaré, un exercice clos, ou après la coupure du compte. → D3.
- **M23.14 · Un remboursement fait chez le prestataire lui est notifié ; aucune règle ne dit ce que PILIQI en fait.** La règle dit que l'établissement le note (l. 34). → D3 (un « À faire » prérempli, rien d'enregistré seul).
- **M23.15 · Le prélèvement SEPA par le lien** n'est ni dans la liste des moyens (l. 33) ni exclu ; il se rembourse sans motif pendant huit semaines ; le mandat se garde chez le bénéficiaire ou un tiers pour lui [S3, art. 5, § 3, a, ii]. → Q23.4, D3.
- **M23.16 · Le litige gagné est un nouveau paiement** (l. 34), sans date ni jeton dits. → D3.

**Frais, pénalités, versement**

- **M23.17 · Aucune règle n'interdit d'ajouter au client des frais de paiement en ligne.** Le bénéficiaire ne peut appliquer de frais pour l'utilisation d'un instrument de paiement donné [S2, L. 112-12 ; S1, art. 62, § 4]. → D4.
- **M23.18 · Les pénalités de retard et l'indemnité forfaitaire de 40 €** [S6, L. 441-10, II, et D. 441-5] : le lien ne propose que le restant dû ; rien ne dit qu'il ne les ajoute jamais. → D4.
- **M23.19 · Le versement du prestataire à la banque**, net des frais et des remboursements : `comptabilite.md`, l. 52, dit que « la remise […] du prestataire » solde `5118`, mais N11.7 n'a pas cette part, et rien ne dit comment les frais retenus rejoignent la charge de la société. → D4, E23.7.
- **M23.20 · La TVA des frais du prestataire** n'est pas une question de PILIQI : sa facture est une charge de la société (partie 10), avec la TVA qu'elle porte, ou sans TVA. → D4 (question au professionnel), aucune règle de TVA nouvelle.

**Données et sécurité**

- **M23.21 · Aucune règle ne dit que PILIQI ne voit, ne transmet ni ne garde jamais un numéro de carte, ni l'IBAN du payeur.** La CNIL n'admet la conservation du numéro de carte que pour la transaction, et pour la preuve en cas de contestation pendant treize mois, quinze pour un débit différé, et jamais celle du cryptogramme [S8, art. 4] ; une page de paiement hébergée par le prestataire garde le site du marchand hors des données de carte [S12]. → D5.
- **M23.22 · Le prestataire au regard du RGPD.** Choisi par la société, sur son propre compte, il n'est pas un sous-traitant de PILIQI : il traite les données de paiement pour ses propres obligations et, pour ce qu'il garde au service du marchand, comme sous-traitant de ce marchand [S8, art. 6]. La liste des sous-traitants de l'étude 21 (D4, N21.10) ne le porte pas, comme SUPER PDP ; la politique de confidentialité doit le dire. → D5, PC23.1.
- **M23.23 · Ce que PILIQI envoie au prestataire n'est pas dit** par le plan. → D5 (numéro de la facture, montant, devise, nom de l'établissement ; jamais l'adresse ni les lignes du client).
- **M23.24 · Les secrets du compte** (jeton d'accès ou clé, secret des notifications) : chiffrés, jamais montrés ni journalisés ; leur durée après la coupure n'est pas dite. → D6.
- **M23.25 · Le compte d'une autre entreprise.** Rien n'empêche qu'un établissement branche un compte qui n'est pas au nom de sa société, ce qui ferait encaisser par PILIQI pour un tiers. → D6 (le SIREN que rend le prestataire est comparé à celui de la société).

**Fin d'un compte, d'un établissement, d'une société**

- **M23.26 · Suspension, résiliation, révocation, fermeture d'un établissement, cession, fin d'abonnement** : la règle met en lecture seule et interdit toute vente et tout e-mail aux clients (`societe-et-etablissements.md`, l. 18) ; elle ne dit rien d'un lien déjà envoyé ni d'une notification qui arrive ensuite. → Q23.3, D6.
- **M23.27 · La coupure du compte.** Les paiements déjà faits peuvent encore être contestés ou remboursés pendant treize mois ; PILIQI doit encore lire ces notifications, sans plus rien ouvrir. → D3, D6.

**Signature, OCR, e-mails reçus, SSO, plateformes, outils**

- **M23.28 · Signature électronique eIDAS.** L67, L69 et L75 l'attendent (`cahier/5`, 5.9) ; EQ10 et R263 (signature sous double authentification, nom et qualité tapés), D3 de l'étude 7 (devis) et M17.62 la font sans service. L'écrit électronique vaut l'écrit papier si son auteur est identifié et son intégrité garantie [S10, art. 1366] ; seule la signature qualifiée est présumée fiable [S10, art. 1367 ; S11]. → Q23.7 (ouverte).
- **M23.29 · Lecture des pièces (OCR)** : L56 l'attend ; `emails-audit-fichiers.md`, l. 93, l'écarte avant son acceptation. → Q23.8 (ouverte).
- **M23.30 · Réception des e-mails et adresse de collecte d'un dossier** (S115, L52, L56 ; `cahier/1`, § 30, « Messagerie ») : aucune règle n'en fait rien. → Q23.9 (ouverte).
- **M23.31 · SSO** : `cahier/1`, ENF-08, le met « en option » ; la règle dit « Pas de SSO tant que l'éditeur ne le demande pas ». → Q23.10 (ouverte), C23.6.
- **M23.32 · Plateformes agréées autres que SUPER PDP** (S90, L56). → Q23.11 (ouverte).
- **M23.33 · Outils comptables et outils du client.** QE5 du plan : aucun outil nommé ; OAuth 2.0 est renvoyé ici par Q22.1, option a ; `connexions_integrations` du plan suppose un connecteur ; `echanges_interfaces` ne connaît ni le paiement en ligne ni un outil comptable. → Q23.12 (ouverte), M23.43.

### 3.2 Les besoins des professionnels

- **M23.34 · Le propriétaire** veut brancher le compte de chaque établissement en quelques gestes, en voir l'état, et savoir, pour la société, quels comptes sont à reconnecter et quels paiements en ligne n'ont pas encore été versés à la banque. → N23.1, N23.5.
- **M23.35 · Le responsable et le vendeur** veulent envoyer le lien avec la facture et avec la relance, le copier pour un SMS, voir qu'un client a payé, et savoir pourquoi un paiement est en attente ou refusé. La relance de la maquette (`app-etab.js`, l. 568) ne porte pas le lien. → E23.1 à E23.3, EM23.1.
- **M23.36 · Qui tient la comptabilité de la société** veut que chaque versement du prestataire se propose contre les paiements en ligne qu'il solde, les frais retenus allant à la facture du prestataire, et voir ce qui reste à verser par établissement. → E23.7.
- **M23.37 · Le cabinet lié et l'expert-comptable déclaré** veulent lire le mode, l'auteur et chaque contre-passation, sans rien de plus. → R23.1, R23.2.
- **M23.38 · Le client qui paie** doit savoir qui il paie (l'établissement, jamais PILIQI), combien, pour quelle facture, et qu'il paie sur la page du prestataire ; après le paiement, il doit lire que la confirmation vient ; un lien payé, expiré, retiré ou indisponible doit le dire, sans rien révéler d'autre. → N23.3, N23.4.
- **M23.39 · L'éditeur** doit pouvoir dire que PILIQI ne touche jamais l'argent ni la carte, et, s'il soupçonne la fuite d'un secret, le changer sans lire d'autre société. → D1, D5, IL23.5.

### 3.3 Les écrans et leurs états

- **M23.40 · Aucun écran du paiement en ligne n'existe** (`PARTIES-ET-ECRANS.md`, l. 451 : aucun écran rangé). Les états à dessiner :

| Objet | États | Où | Repère |
|---|---|---|---|
| Compte de paiement en ligne d'un établissement | Non branché ; en attente de vérification chez le prestataire ; branché ; à reconnecter ; en erreur ; coupé (les notifications des paiements passés lues jusqu'au JJ/MM/AAAA) | N23.1, N23.5 | D6 |
| Lien de paiement | Ouvert (expire le JJ/MM/AAAA) ; payé ; réglée autrement (facture soldée par un autre paiement ou un avoir) ; expiré ; retiré (par qui, quand) ; fermé (établissement fermé ou cédé, société suspendue, compte coupé) | E23.1, N23.3 | D2, Q23.3 |
| Paiement en ligne | En attente de confirmation ; reçu ; refusé ; abandonné ; contesté (contre-passé par PILIQI) ; litige gagné (nouveau paiement) ; remboursé (noté) ; remboursement fait chez le prestataire, à noter | E23.1, E23.4, E23.8 | D2, D3 |
| Versement du prestataire | À affecter ; affecté (à une opération de banque, avec les frais retenus) | E23.7 | D4 |
| Relevé et opération de banque | Ceux des études 10 et 11 (importé, déjà importé ; à affecter, affectée, à classer) | N10.5, N11.7 | Aucun nouveau |
| Service extérieur non accepté | Aucun écran : rien ne se montre, ni « bientôt », ni bouton grisé | — | Q23.6 à Q23.12 |

### 3.4 L'isolation

- **M23.41 · Les lectures hors portée de la partie ne sont écrites nulle part.** Elles vont dans le fichier nouveau `integrations-et-paiement-en-ligne.md` (LR23.1), section « Lectures permises hors portée » :
  - la page publique du lien, qui lit, par l'uuid public que porte le lien et son secret comparé à l'empreinte, la seule facture désignée et ce que la page en montre (IL23.1), comme le lien d'un devis (`isolation-et-lectures.md`, l. 63) ;
  - la réception des notifications, à l'adresse propre de chaque compte (son uuid), la signature vérifiée par le secret de ce seul compte avant toute lecture, puis le travail depuis le contexte de son établissement ; un objet que la notification nomme et qui n'est pas de cet établissement est ignoré, sans réponse qui le dise (IL23.2) ;
  - les tâches planifiées (liens qui expirent, état des comptes, fin de la lecture des notifications d'un compte coupé), qui lisent identifiant, société et établissement, puis travaillent depuis le contexte de chaque société (IL23.3) ;
  - le passage à la page du prestataire, qui relit la facture et son restant dû dans l'établissement du lien (IL23.4) ;
  - l'éditeur, dans sa procédure d'une violation de données, pour les comptes de la seule société touchée (IL23.5).
- Les clés : `comptes_paiement_en_ligne`, `liens_paiement`, `paiements_en_ligne`, `remboursements_signales`, `versements_prestataire` portent `etablissement_id` et leurs références composées (etablissement_id, …) ; `versements_prestataire` est relu par la banque de la société seulement pour les établissements de la portée de la personne (`isolation-et-lectures.md`, l. 93).
- Les unicités : un compte en cours par établissement ; l'identifiant chez le prestataire, unique dans la société seulement (jamais dans tout le logiciel : un même compte branché par deux sociétés est refusé par le SIREN comparé, D6, sans aucune recherche dans les autres sociétés) ; la référence d'un événement du prestataire unique par établissement ; aucune unicité de l'empreinte d'un lien dans tout le logiciel (C23.2).
- Un client qui paie deux sociétés y a deux fiches, sans lien entre elles ; aucun compte chez un prestataire, aucun mandat, aucun secret ne se partage entre deux sociétés, ni entre deux établissements d'une même société.

### 3.5 La vitesse

- **M23.42 · Les tables et les index de la partie manquent au `cahier/2` courant.** Aucun écran ne lit plus que ce qu'il montre ; les notifications et les versements se traitent en file, une par une, chacune dans le contexte de sa société.

| Ce que l'écran montre | Où | Table ou index lu | Écrit quand | Au cahier 2 |
|---|---|---|---|---|
| Section « Paiement en ligne » d'une facture (lien, état, passages, paiements) | E23.1 | `liens_paiement` (etablissement_id, facture_id, cree_le) ; `paiements_en_ligne` (etablissement_id, lien_id) | À chaque geste et à chaque notification | À écrire |
| Page publique du lien | N23.3 | `liens_paiement`, index (uuid_public), non unique, la ligne vérifiée par son secret | À la création du lien | À écrire |
| Compteur « Comptes à reconnecter ou en erreur » | N23.5, « À faire » | `comptes_paiement_en_ligne`, index partiel (societe_id) où statut in ('a_reconnecter', 'en_erreur') | À chaque changement d'état | À écrire |
| Paiements en ligne pas encore versés, par établissement | N23.5, E23.7 | `paiements_en_ligne`, index partiel (etablissement_id, confirme_le) où statut = 'recu' et versement_id nul | À la confirmation, puis au versement | À écrire |
| Versements à affecter | E23.7 | `versements_prestataire`, index partiel (societe_id, verse_le) où operation_bancaire_id nul | À la notification du versement | À écrire |
| Remboursements faits chez le prestataire, à noter | E23.8, « À faire » | `remboursements_signales`, index partiel (etablissement_id, signale_le) où remboursement_id nul | À la notification | À écrire |
| Liens qui expirent | Tâche quotidienne | `liens_paiement`, index partiel (expire_le) où statut = 'ouvert' | À la création | À écrire |
| Notifications reçues d'un compte | N23.2 | `echanges_interfaces`, index (societe_id, interface, survenu_le) | À chaque notification | La table existe ; l'index et la valeur `paiement_en_ligne` à ajouter |
| Ligne « Paiement en ligne » de la clôture du jour | E23.5 | La table des totaux des encaissements du jour par mode (étude 11) | À l'enregistrement du paiement | Le mode à ajouter à sa liste |

### 3.6 Le lot du code

- **M23.43 · Ce que L82 écrit**, l'accord de l'éditeur reçu sur le prestataire (Q23.1) :
  - Tables (corrigées du plan) :
    - `comptes_paiement_en_ligne` : uuid ; prestataire (liste fermée, le seul accepté) ; identifiant chez le prestataire ; SIREN du titulaire lu chez le prestataire ; mode de branchement (« autorisation » ou « clé restreinte ») ; jeton d'accès chiffré ; secret des notifications chiffré, et le précédent pendant un changement ; statut (en_attente, branche, a_reconnecter, en_erreur, coupe) ; branché par et le ; coupé par et le, motif ; « notifications lues jusqu'au » (coupure + 15 mois) ; unicités (etablissement_id, id), un compte non coupé par établissement, (societe_id, prestataire, identifiant) ;
    - `liens_paiement` : uuid ; uuid public ; empreinte du secret ; facture ; compte ; statut (ouvert, paye, reglee_autrement, expire, retire, ferme) ; expire_le ; créé par et le ; retiré par et le ; motif de fermeture ; un lien ouvert par facture ; plus de colonne `montant` ni d'unicité de l'empreinte (C23.2, C23.4) ;
    - `paiements_en_ligne` : une ligne par passage à la page du prestataire : uuid ; lien ; référence de la session chez le prestataire (unique par établissement) ; montant fixé au passage ; expiration du passage ; statut (ouvert, en_attente, recu, refuse, abandonne, conteste) ; famille du moyen (carte, banque, PayPal), sans aucun numéro ; confirmé le ; paiement (pour « reçu ») ; contre-passation et litige gagné (paiements liés) ; versement ; référence de l'événement de confirmation ;
    - `remboursements_signales` : paiement en ligne, référence chez le prestataire (unique par établissement), montant, signalé le, remboursement noté (nul jusqu'à la note) ;
    - `versements_prestataire` : compte, référence (unique par établissement), montant net, frais retenus, remboursements retenus, contestations retenues, date du versement, opération de banque affectée ;
    - `connexions_integrations` du plan n'est pas créée (Q23.12, option a) ; `connexions_bancaires` reste vide (Q23.6, option a) ;
    - `echanges_interfaces.interface` reçoit `paiement_en_ligne` ; son résumé ne garde jamais le corps reçu (D5).
  - Isolation : chaque table, ses clés composées et ses déclencheurs dans `app:verifier-isolation` ; les cinq lectures IL23.1 à IL23.5, et rien d'autre.
  - Code :
    - une interface `PrestataireDePaiement` (ouvrir un passage, l'expirer, lire un paiement, vérifier une notification, lire l'état du compte) dans `app/Integrations/PaiementEnLigne`, son pilote `faux` et, après Q23.1, son pilote réel, choisis comme les autres dans `FournisseursExternesServiceProvider` ;
    - les routes publiques `GET /payer/{lien}` et `GET /payer/{lien}/prestataire` (qui crée ou reprend le passage et renvoie vers la page du prestataire par une redirection 303, sans formulaire), et `POST /notifications/paiement/{compte}` (hors protection CSRF, signature vérifiée avant toute lecture, limitée par adresse IP) ;
    - chaque paiement reçu passe par l'action de paiement de L22, sans vendeur, son jeton étant l'identifiant de l'événement, dans la caisse sécurisée ; la contre-passation par celle de la contre-passation, motif « Paiement en ligne contesté » ;
    - `ModePaiement` reçoit `PaiementEnLigne`, jamais proposé dans un formulaire de saisie, avec son abréviation des relevés (F23.2).
  - Services simulés de la maquette (repris du plan, complétés) : `Services.paiement.brancher`, `ouvrirPassage`, `payer(lien, carte)` (4242 4242 4242 4242 reçu ; 4000 0000 0000 0002 refusé ; « Depuis sa banque » en attente, puis reçu), `contester`, `gagnerLitige`, `signalerRemboursement`, `verser` ; la page du prestataire y est une page de la maquette, titrée « Page du prestataire (simulée) ».
  - Données fictives : `fictif/m23.js` du plan, avec Montreuil branché, Lyon non branché, un lien ouvert, un lien payé, un lien expiré, une contestation, un remboursement à noter, un versement de 236,40 € pour 240,00 € de paiements et 3,60 € de frais.
  - Tests (CI) : ceux de L82, plus : une page de lien d'une autre société ou d'un secret faux rend la même page « Lien introuvable » ; une notification adressée au compte d'un établissement qui nomme une session d'un autre établissement est ignorée ; une notification à la signature fausse ou trop ancienne est refusée sans rien lire ; un paiement « en attente » n'enregistre rien, puis « reçu » enregistre une seule fois ; un refus laisse le lien ouvert ; un passage ouvert puis un paiement au comptoir expire le passage ; la règle des sept jours refuse le lien et le passage ; aucun frais ni pénalité dans le montant ; une contestation treize mois plus tard, compte coupé, se contre-passe ; un remboursement signalé n'enregistre rien et prépare l'« À faire » ; un compte au SIREN d'une autre entreprise est refusé ; le cabinet lié et l'expert-comptable déclaré ne branchent ni ne voient le compte ; société suspendue (Q23.3, option a) ; concurrence entre une confirmation et un paiement au comptoir sur la même facture, et entre deux notifications du même événement ; en navigateur, chaque geste de N23.1 à N23.6 et de E23.1 à E23.10.
- **M23.44 · Ce que le lot reprend du code existant.** `ModePaiement` se garde mais reçoit un cas (F23.2) ; `FournisseursExternesServiceProvider` reçoit le pilote `paiement_en_ligne` ; rien d'autre n'existe. `cahier/1`, § 30, reçoit la ligne du prestataire de paiement en ligne, qui lui manque alors que `cahier/5` (5.9) la lui attribue (F23.4).

## 4. Décisions de droit

Six décisions, prises là où aucune règle ne décide. Chacune est écrite comme une entrée du `cahier/4`, à numéroter par le coordinateur. Aucune ne se code avant l'accord de l'éditeur sur le prestataire (Q23.1) : d'ici là, elles valent pour les images.

### Texte de D1

```markdown
## D1 · PILIQI reste hors des services de paiement : l'établissement encaisse sur son propre compte, et le client paie sur la page de son prestataire

**Question.** Quand un client paie en ligne une facture d'un établissement, PILIQI fournit-il un service de paiement, ou agit-il comme l'agent d'un prestataire ? À quelles conditions reste-t-il un simple outil de l'établissement ?

**Décision de Claude.** PILIQI ne fournit aucun service de paiement et n'est l'agent d'aucun prestataire, à quatre conditions que le code tient : l'argent va du client au compte de l'établissement chez son prestataire, ouvert au nom de sa société, jamais à un compte de l'éditeur ; le client choisit son moyen, saisit ses données, donne son ordre et son consentement sur la page du prestataire, jamais sur une page de PILIQI ; PILIQI n'initie aucun paiement et ne lit aucun compte bancaire ; il ne voit ni ne garde aucune donnée de carte ni l'IBAN du payeur.

**Pourquoi**
- Fournir un service de paiement à titre habituel est réservé aux prestataires de services de paiement [S2, L. 521-1 et L. 521-2], sous peine de trois ans d'emprisonnement et de 375 000 € d'amende [S2, L. 572-5].
- Recevoir un paiement qui vous est dû n'est pas un service de paiement ; recevoir un paiement pour le compte d'autrui en est un [S4, diapositive 5]. L'établissement reçoit ce qui lui est dû, sur son compte ; PILIQI ne reçoit rien.
- Le prestataire technique est exclu s'il n'entre « à aucun moment » en possession des fonds [S2, L. 314-1, III, 7° ; S1, art. 3, j]. Cette exclusion ne couvre ni l'initiation de paiement ni l'information sur les comptes (même texte, « à l'exception ») : « payer depuis sa banque » ne peut être que le service du prestataire, et un agrégateur, celui d'un prestataire agréé.
- Recueillir un ordre de paiement et le consentement à son exécution, ou les transmettre au prestataire, sont des critères de l'agent d'un prestataire, qui doit être déclaré à l'ACPR et inscrit au REGAFI [S4, diapositive 13 ; S5].

**Ce que PILIQI fait**
1. La page publique du lien montre la facture et mène, par un simple lien, à la page du prestataire ; elle n'a aucun champ de paiement, aucun choix de moyen, aucune case de consentement.
2. Le passage à la page du prestataire crée chez lui, par l'accès que l'établissement a donné à son compte, une page de paiement pour le montant dû ; le client y fait tout le reste.
3. PILIQI ne reçoit du prestataire que l'état du paiement, son montant, ses dates, ses références et la famille du moyen (carte, banque, PayPal).
4. L'éditeur n'a aucun compte chez le prestataire pour les établissements et ne prend rien sur les paiements (`paiements-et-avoirs.md`, l. 37).
5. Aucun service d'initiation de paiement ni d'information sur les comptes n'est fourni par PILIQI ; un agrégateur, s'il est accepté (Q23.6), est celui d'un prestataire agréé, avec qui la société contracte.
6. Règles : `integrations-et-paiement-en-ligne.md` (LR23.1) ; `paiements-et-avoirs.md`, « Paiement en ligne ».

**Ce sur quoi repose la décision (à confirmer)**
- CMF, L. 314-1, II et III, 7°, L. 521-1, L. 521-2, L. 572-5 [S2].
- Directive (UE) 2015/2366, art. 3, j, et art. 4, 15 et 16 [S1].
- ACPR, Forum Fintech du 09/10/2025, atelier « Services de paiement », diapositives 5, 7 et 13 [S4] ; « Agent de PSP et PSP : qui fait quoi ? » [S5].
- Le règlement sur les services de paiement et la troisième directive, en accord provisoire depuis le 27/11/2025, ne sont pas lus [S9] : à relire à leur publication.

**Questions au professionnel**
- Une page de PILIQI qui montre la facture et mène à la page du prestataire suffit-elle à écarter la qualité d'agent ?
- Le passage créé par l'accès de l'établissement à son compte est-il un service technique au sens du III, 7° ?
- Faut-il un écrit du prestataire choisi qui décrive le rôle de PILIQI ?

**État.** Décision de Claude du 13/12/2026, à confirmer ; remplace PE1 du plan ; le code attend Q23.1.
```

### Texte de D2

```markdown
## D2 · Le lien de paiement : ce qu'il désigne, ce qu'il propose, quand le paiement s'enregistre

**Question.** Pour quel montant le client peut-il payer, combien de temps, et à quel moment PILIQI enregistre-t-il le paiement : quand le client valide, quand le prestataire confirme, ou quand l'argent arrive à la banque ?

**Décision de Claude.** Un lien désigne une facture émise. Le montant se fixe quand le client passe à la page du prestataire : c'est le restant dû de ce moment, pour une heure. PILIQI enregistre le paiement quand le prestataire confirme que la somme est à la disposition de l'établissement sur son compte chez lui ; un paiement « en attente » n'enregistre rien ; un refus non plus. Le lien vaut un an au plus et cesse dès que la facture est soldée.

**Pourquoi**
- Le règlement est réputé réalisé à la date où les fonds sont mis à la disposition du bénéficiaire [S6, L. 441-9, I] ; un virement est encaissé à son inscription au compte du fournisseur [S7, § 50] ; dans l'acquisition, la somme est disponible pour le bénéficiaire dès qu'elle est créditée sur le compte du prestataire [S4, diapositive 7]. Le versement à la banque, plus tard et net des frais, n'est pas le paiement du client.
- La règle ne propose que le restant dû, et un paiement ne dépasse jamais le restant dû (`paiements-et-avoirs.md`, l. 19 et 33) : figer le montant à la création du lien, comme le plan, le rendrait faux après un paiement au comptoir ou un avoir.
- Un lien est une adresse que n'importe qui peut ouvrir : il porte un secret, et sa ligne se désigne par un uuid public, sans aucune unicité nouvelle dans tout le logiciel (protocole, point 2 ; comme D1 de l'étude 22).
- Aucun paiement ne se reçoit avant la fin du septième jour qui suit un devis signé hors de l'établissement (`paiements-et-avoirs.md`, l. 45).

**Ce que PILIQI fait**
1. « Lien de paiement » sur une facture émise dont le restant dû est positif, facture d'acompte comprise, jamais sur un devis ni sur le reçu d'acompte d'un devis ; seulement si la société est validée, son régime de TVA choisi, la société et l'établissement actifs, le compte de l'établissement branché, et hors du délai des sept jours : « Ce devis a été signé hors de l'établissement le JJ/MM : le lien de paiement s'ouvre le JJ/MM (code de la consommation, L. 221-10). »
2. Un seul lien ouvert par facture ; « Nouveau lien » retire le précédent. Le lien a la forme `/payer/<uuid public>.<secret>` ; le secret est fait de 32 octets tirés au hasard ; PILIQI n'en garde que l'empreinte SHA-256, comparée en temps constant ; un lien inconnu, faux, d'une autre société ou retiré rend la même page « Lien introuvable ».
3. Au passage, PILIQI relit la facture dans son établissement, fixe le montant au restant dû, crée chez le prestataire une page valable une heure, et y renvoie le client ; un passage encore ouvert se reprend. Un paiement au comptoir, un avoir ou le retrait du lien fait expirer chez le prestataire les passages ouverts de la facture.
4. À la confirmation, PILIQI enregistre le paiement par l'action de paiement de l'établissement, sans vendeur, en mode « Paiement en ligne », à la date de la confirmation au calendrier de l'établissement, sous le jeton qu'est l'identifiant de l'événement ; la facture est payée aussitôt, la clôture du jour le compte, le statut « Encaissée » et l'e-reporting suivent leurs règles.
5. « En attente » (virement depuis la banque, PayPal en revue) : la facture et la page du lien disent « Paiement en ligne de [montant] en attente de confirmation » ; le restant dû ne change pas ; aucun autre passage ne s'ouvre pour cette facture tant qu'il attend.
6. Refusé ou abandonné : rien ne s'enregistre ; le lien reste ouvert ; l'historique de la facture le montre.
7. Le lien vaut un an à partir de sa création ; il se ferme « Payé » ou « Réglée autrement » dès que la facture est soldée, « Expiré » à son terme, « Retiré » par un geste.
8. La page du lien ne montre que le nom et l'adresse de l'établissement, le numéro, la date et l'échéance de la facture, son total TTC et son restant dû : ni le client, ni les lignes, ni le PDF.
9. Règles : LR23.1 ; LR23.2.

**Ce sur quoi repose la décision (à confirmer)**
- Code de commerce, L. 441-9, I [S6] ; BOFiP, BOI-TVA-BASE-20-20, § 40 et 50 [S7] ; ACPR, Forum Fintech 2025, diapositive 7 [S4].
- `paiements-et-avoirs.md`, l. 19, 33, 35, 38 et 45.

**Questions au professionnel**
- Pour un virement initié sur la page du prestataire, la date de réception est-elle celle de la confirmation du prestataire, comme pour la carte, et non celle du versement à la banque ?
- Un an de validité vous paraît-il juste pour une facture de longue échéance ?
- La page du lien doit-elle porter une mention de plus (identité complète du vendeur, conditions de paiement) ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D3

```markdown
## D3 · Après le paiement : contestation, litige gagné, remboursement fait chez le prestataire, prélèvement

**Question.** Jusqu'à quand une contestation peut-elle arriver, et que fait PILIQI quand le prestataire lui signale un remboursement que l'établissement a fait chez lui ?

**Décision de Claude.** Une contestation s'enregistre quand le prestataire la notifie, à toute date : contre-passation faite par PILIQI, motif « Paiement en ligne contesté », datée du jour où le prestataire retire la somme. Un litige gagné est un nouveau paiement de la même facture, daté du jour où le prestataire rend la somme. Un remboursement signalé par le prestataire n'enregistre rien : il prépare la note du remboursement, que fait l'établissement. Le prélèvement SEPA ne se propose pas par le lien (Q23.4, option a).

**Pourquoi**
- L'utilisateur signale une opération non autorisée jusqu'à treize mois après le débit [S2, L. 133-24 ; S1, art. 71] ; la CNIL retient treize mois, quinze pour une carte à débit différé, comme durée des contestations [S8, art. 4.2].
- Un prélèvement SEPA se rembourse sans condition pendant huit semaines [S2, L. 133-25, III, et L. 133-25-1 ; S1, art. 76 et 77] : un paiement par prélèvement reste révocable longtemps après sa confirmation ; son mandat se garde chez le bénéficiaire ou un tiers pour lui [S3, art. 5, § 3, a, ii].
- La règle veut que PILIQI ne déclenche aucun remboursement et que l'établissement le note (`paiements-et-avoirs.md`, l. 34 et 58) ; un remboursement noté seul serait une écriture de caisse sans auteur, que la règle ne permet qu'au paiement en ligne et à sa contre-passation (l. 30).

**Ce que PILIQI fait**
1. Contestation : la contre-passation, sans vendeur, sous le jeton de l'événement, à la date du retrait, même dans un mois déclaré ou un exercice clos (la TVA se corrige selon `paiements-et-avoirs.md`, l. 53) ; la facture redevient due ; le crédit d'avoir du client s'impute selon l. 51 ; « À faire » du propriétaire et du responsable : « Paiement en ligne de [montant] contesté par la banque du client : la facture [numéro] est de nouveau due. »
2. Litige gagné : nouveau paiement « Paiement en ligne », sans vendeur, sous le jeton de l'événement ; si la facture a été soldée entre-temps, la règle du trop-perçu s'applique (Q23.2).
3. Remboursement signalé : une ligne « Remboursement fait chez le prestataire, à noter » sur la facture et l'« À faire » de qui peut noter un remboursement ; « Noter le remboursement » ouvre l'avoir ou « Rembourser », prérempli (mode « Paiement en ligne », date, montant, référence) ; sans avoir, « Émettez d'abord l'avoir de cette facture, puis notez le remboursement. ».
4. Les notifications d'un compte coupé se lisent encore quinze mois (D6), pour ces seuls événements.
5. PILIQI ne garde rien d'un mandat SEPA ni l'IBAN du payeur : si le prestataire en reçoit un, il le garde pour l'établissement.
6. Règles : LR23.1 ; LR23.2.

**Ce sur quoi repose la décision (à confirmer)**
- CMF, L. 133-24, L. 133-25 et L. 133-25-1 [S2] ; directive (UE) 2015/2366, art. 71, 76 et 77 [S1] ; règlement (UE) n° 260/2012, art. 5, § 3, a, ii [S3] ; CNIL, délibération n° 2018-303, art. 4.2 [S8].

**Questions au professionnel**
- La TVA d'une contestation se corrige-t-elle dans la période où le prestataire retire la somme, comme pour un chèque impayé (BOI-TVA-BASE-20-20, § 40) ?
- Un litige gagné est-il un nouvel encaissement de la même facture, avec son statut « Encaissée » ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D4

```markdown
## D4 · Aucun frais au client ; les frais du prestataire et son versement à la banque

**Question.** L'établissement peut-il faire payer au client les frais du paiement en ligne, ou ajouter au lien ses pénalités de retard ? Comment le versement net du prestataire rejoint-il la comptabilité ?

**Décision de Claude.** Le lien ne propose jamais que le restant dû : ni frais de paiement, ni pénalités, ni indemnité forfaitaire. Le versement du prestataire se propose, à l'affectation de l'opération de banque, contre les paiements en ligne qu'il solde ; les frais retenus vont à la facture du prestataire, charge de la société.

**Pourquoi**
- Le bénéficiaire ne peut appliquer de frais pour l'utilisation d'un instrument de paiement donné [S2, L. 112-12 ; S1, art. 62, § 4].
- Les pénalités et l'indemnité de 40 € sont dues de plein droit [S6, L. 441-10, II ; D. 441-5], mais une facture émise ne change plus ; la règle fait déjà facturer à part les frais d'un rejet (`paiements-et-avoirs.md`, l. 54).
- La remise du prestataire solde `5118` (`comptabilite.md`, l. 52) ; les frais sont une charge, jamais déduits du paiement (`paiements-et-avoirs.md`, l. 37).

**Ce que PILIQI fait**
1. Le montant du passage est le restant dû ; aucun champ ne l'augmente ; une pénalité ou une indemnité se facture par une vente ordinaire, payable par son propre lien.
2. À la notification d'un versement, PILIQI garde sa référence, son montant net, les paiements, remboursements, contestations et frais qu'il porte (`versements_prestataire`).
3. Dans « Affecter une opération » (N11.7), une opération de même montant se propose contre ce versement : `512` au débit du net ; `5118` au crédit des paiements, au débit des remboursements et des contestations ; les frais en part vers la charge du prestataire saisie par la société, ou en attente (`4711`, motif « Frais du prestataire, facture attendue ») tant qu'elle n'est pas saisie.
4. Cas : 240,00 € de paiements, 3,60 € de frais, versement de 236,40 € : `512` 236,40 au débit ; `401` du prestataire 3,60 au débit ; `5118` 240,00 au crédit.
5. Règles : LR23.1 ; LR23.5 (`comptabilite.md`).

**Ce sur quoi repose la décision (à confirmer)**
- CMF, L. 112-12 [S2] ; directive (UE) 2015/2366, art. 62, § 4 [S1] ; Code de commerce, L. 441-10, II, et D. 441-5 [S6].

**Questions au professionnel**
- Les commissions du prestataire portent-elles de la TVA, ou sont-elles exonérées comme services de paiement ? PILIQI reprend la facture telle qu'elle est.
- La compensation des frais retenus (`401` du prestataire contre le versement) vous convient-elle ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D5

```markdown
## D5 · Les données du paiement : aucune carte, aucun IBAN du payeur ; le prestataire, choisi par la société, n'est pas un sous-traitant de PILIQI

**Question.** Quelles données passent entre PILIQI et le prestataire, que garde PILIQI, et qui répond du prestataire au regard du RGPD ?

**Décision de Claude.** Aucune donnée de carte ni l'IBAN du payeur ne passe par PILIQI : le client les saisit sur la page du prestataire, et aucune page de PILIQI ne charge rien du prestataire. PILIQI envoie au prestataire le numéro de la facture, le montant, la devise et le nom de l'établissement ; il en reçoit l'état, les dates, les références et la famille du moyen. Le prestataire, choisi par la société sous son propre contrat, est responsable de ses traitements et n'est pas un sous-traitant de PILIQI.

**Pourquoi**
- La CNIL n'admet la conservation du numéro de carte que pour la transaction et pour la preuve des contestations, et jamais celle du cryptogramme [S8, art. 3 et 4] ; le prestataire qui garde une carte pour le marchand est le sous-traitant de ce marchand [S8, art. 6].
- Le responsable du traitement détermine les finalités et les moyens ; le sous-traitant traite pour son compte ; le destinataire reçoit communication des données [S14, art. 4, 7 à 9]. La société choisit son prestataire et contracte avec lui ; PILIQI lui transmet sur instruction de la société, comme à SUPER PDP (D4 de l'étude 21).
- Une page de paiement hébergée par le prestataire, sans script de lui sur le site du marchand, garde ce site hors des données de carte [S12, en résumé] ; `ecrans.md`, l. 50 et 51, l'impose déjà.

**Ce que PILIQI fait**
1. Aucune page de PILIQI ne charge un script, une police, un cadre ni une image du prestataire ; le client y va par un lien, sans formulaire : `form-action` ne s'élargit pas.
2. PILIQI n'envoie ni le nom, ni l'adresse, ni l'e-mail, ni les lignes du client ; le client tape chez le prestataire ce que celui-ci demande.
3. PILIQI ne garde ni numéro de carte, même tronqué, ni nom du titulaire, ni IBAN, ni mandat : seulement la famille du moyen et les références du prestataire.
4. Une notification se garde réduite (type, références, montant, état, dates) dans le journal des interfaces, jamais son corps : dix ans quand elle a fait ou changé un paiement, comme ce paiement ; un an sinon.
5. La liste des sous-traitants de PILIQI ne porte pas le prestataire ; la politique de confidentialité dit son rôle (PC23.1, PC23.2).
6. Règles : LR23.1 ; LR23.6 (`caisse-et-clotures.md`).

**Ce sur quoi repose la décision (à confirmer)**
- CNIL, délibération n° 2018-303 du 06/09/2018, art. 3, 4 et 6 [S8] ; RGPD, art. 4, 7 à 9, et 28, § 1 [S14] ; PCI DSS v4.0.1, questionnaire SAQ A [S12, lu en résumé].

**Questions au professionnel**
- Le prestataire est-il bien un responsable distinct, et non un sous-traitant de PILIQI, quand la société l'a choisi sur la liste fermée de PILIQI (Q23.1) ?
- L'établissement reste-t-il éligible au questionnaire SAQ A avec une page de PILIQI qui mène au prestataire par un lien ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Texte de D6

```markdown
## D6 · Le compte chez le prestataire : qui le branche, ce que PILIQI en garde, comment il finit

**Question.** Qui branche le compte d'un établissement, comment PILIQI s'assure qu'il est au nom de la société, que garde-t-il de ses secrets, et que devient-il à la coupure, à la fermeture, à la cession ou à la suspension ?

**Décision de Claude.** Le propriétaire branche le compte (Q23.5, option a), la double authentification redemandée, par le parcours d'autorisation du prestataire, ou par une clé aux droits restreints quand le prestataire n'en a pas. Le SIREN du titulaire, lu chez le prestataire, doit être celui de la société. Les secrets se gardent chiffrés et ne se montrent jamais. Coupé, le compte n'ouvre plus rien, mais ses notifications se lisent encore quinze mois pour les contestations et les remboursements des paiements passés.

**Pourquoi**
- Un compte au nom d'une autre entreprise ferait encaisser par PILIQI pour un tiers (D1).
- Les secrets ne sont jamais dans le code, le dépôt ni les journaux (`developpement.md`, « Sécurité ») ; un secret qui fuit permet de créer de faux paiements, et doit pouvoir changer sans coupure.
- Les contestations arrivent jusqu'à treize mois après le débit, quinze pour un débit différé [S2, L. 133-24 ; S8, art. 4.2] ; la caisse doit les compter (D3).
- Une société suspendue, résiliée ou révoquée, et un établissement fermé, sont en lecture seule, sans vente ni e-mail aux clients, leurs clôtures continuant (`societe-et-etablissements.md`, l. 18 et 19).

**Ce que PILIQI fait**
1. « Brancher le compte » au propriétaire, jamais depuis un poste reconnu, la double authentification redemandée ; société validée et régime de TVA choisi ; le cabinet lié et l'expert-comptable déclaré jamais.
2. Si le SIREN lu n'est pas celui de la société : « Ce compte n'est pas au nom de [dénomination] : branchez le compte de votre entreprise. » ; aucune recherche dans les autres sociétés.
3. Jeton d'accès, clé et secret des notifications chiffrés ; montrés une seule fois à la saisie, jamais ensuite ; « Changer le secret des notifications » garde l'ancien vingt-quatre heures.
4. États : en attente de vérification chez le prestataire ; branché ; à reconnecter (accès retiré ou expiré chez le prestataire) ; en erreur (notifications refusées ou appels en échec, constatés par la tâche quotidienne) ; coupé.
5. « Couper le compte » (propriétaire, double authentification) : plus aucun lien ni passage ; les liens ouverts se ferment « Fermé » ; les notifications des paiements passés se lisent quinze mois, puis les secrets s'effacent par la fonction unique des effacements (IL21.4 de l'étude 21).
6. D'office : coupé à la fermeture de l'établissement et à sa cession, à leur date ; la société qui reprend l'établissement branche son propre compte. Société suspendue, résiliée ou révoquée : Q23.3.
7. Au journal d'audit de la société : branchement, coupure, changement de secret, création et retrait d'un lien ; alerte de sécurité au propriétaire au branchement et à la coupure (EM23.3).
8. Règles : LR23.1 ; LR23.7 (`connexion-et-securite.md`).

**Ce sur quoi repose la décision (à confirmer)**
- CMF, L. 133-24 [S2] ; CNIL, délibération n° 2018-303, art. 4.2 [S8] ; `developpement.md`, « Sécurité » ; `societe-et-etablissements.md`, l. 18 et 19.

**Questions au professionnel**
- La comparaison du SIREN que rend le prestataire suffit-elle à établir que le compte est celui de la société ?
- Quinze mois de lecture après la coupure vous paraissent-ils justes ?

**État.** Décision de Claude du 13/12/2026, à confirmer ; le code attend Q23.1.
```

### Compléments d'entrées existantes de `cahier/4`

| Entrée | Complément |
|---|---|
| R17 (l. 2639, paiement en ligne) | « Rien n'est remboursé » est remplacé par la décision de l'éditeur du 12/12/2026 : l'établissement rembourse chez son prestataire, puis note le remboursement (D3) ; la date de réception est la confirmation que la somme est à la disposition de l'établissement chez le prestataire (D2) ; aucun frais au client (D4) ; PILIQI hors des services de paiement (D1) |
| R60 (jour de réception d'un paiement selon son mode) | « Paiement en ligne » : le jour de la confirmation par le prestataire, au calendrier de l'établissement ; « en attente » ne fixe aucune date (D2) |
| R67 (devis signé hors de l'établissement) | Le lien de paiement ne s'ouvre qu'au huitième jour (D2) |
| R81 (empreinte de carte) | PILIQI ne voit ni ne garde aucune donnée de carte, même pour une empreinte (D5) |
| R86 (statut « Encaissée ») | Un paiement en ligne est « Encaissée » à sa confirmation ; une contestation et un litige gagné suivent la règle de la contre-passation et du nouveau paiement (D3) |
| R242 (rapprochement et lettrage) | Le versement du prestataire se propose contre les paiements en ligne qu'il solde, frais retenus vers la charge du prestataire (D4) |
| EQ10 (forme de la signature) | Rien ne change tant que Q23.7 reste ouverte |

### Lignes du tableau récapitulatif

| Repère | Sujet | Décision | Règles | Maquette |
|---|---|---|---|---|
| D1 | Hors des services de paiement | L'argent au compte de l'établissement ; ordre et consentement sur la page du prestataire ; ni initiation, ni lecture de comptes, ni carte | LR23.1, LR23.2 | N23.3, N23.4 |
| D2 | Lien de paiement | Facture émise ; restant dû fixé au passage pour une heure ; enregistré à la confirmation ; attente et refus sans paiement ; un an ; sept jours | LR23.1, LR23.2 | E23.1, N23.3, N23.4 |
| D3 | Après le paiement | Contestation à toute date ; litige gagné ; remboursement signalé, noté par l'établissement ; le prélèvement suit Q23.4 (option a : aucun) | LR23.1, LR23.2 | E23.1, E23.8, E23.9 |
| D4 | Frais et versement | Aucun frais ni pénalité au client ; versement proposé contre `5118`, frais vers la charge | LR23.1, LR23.5 | E23.7 |
| D5 | Données du paiement | Aucune carte, aucun IBAN, aucun script du prestataire ; prestataire hors de la liste des sous-traitants | LR23.1, LR23.6 | N23.3 |
| D6 | Compte chez le prestataire | Propriétaire, double authentification, SIREN comparé, secrets chiffrés, quinze mois après la coupure | LR23.1, LR23.7 | N23.1, N23.2, N23.5, EM23.3 |

## 5. Questions à l'éditeur

Chaque question porte une option a recommandée, la plus sûre, qui s'applique sans réponse. Q23.1 et Q23.6 à Q23.12 touchent une décision écrite (`outillage.md`, l. 27 ou 28) : elles restent ouvertes pour le code ; leur option a ne vaut que pour les images. Q23.2 à Q23.5 s'appliquent sans réponse, dès l'accord de Q23.1.

### Q23.1 · Quel prestataire de paiement en ligne PILIQI propose-t-il aux établissements ?

**Écrans.** N23.1, N23.3, N23.4.

**Le contexte.** L'éditeur a décidé le paiement en ligne par un lien, sur le compte de l'établissement chez son prestataire (02/11/2026, 09/12/2026). Le choix du prestataire reste à faire (QE4 du plan ; L82, « Attend le choix de l'éditeur ») : c'est un service extérieur qui reçoit des données de PILIQI (`outillage.md`, l. 27). Le prestataire décide des moyens offerts, de ses frais, de son parcours d'autorisation et de ses notifications.

**Les options.**
- **a. Recommandée : un seul prestataire, choisi par l'éditeur.** Un établissement de paiement ou de crédit agréé par l'ACPR ou agréé dans l'Espace économique européen et passeporté en France ; une page de paiement hébergée chez lui ; un parcours d'autorisation pour brancher un compte ; des notifications signées ; ses données dans l'Union européenne. Chaque établissement ouvre son compte chez lui, en son nom, sous son contrat.
  - Conséquences : un seul pilote à coder, à tester et à surveiller ; un établissement déjà client d'un autre prestataire doit en ouvrir un second.
- **b. Deux ou trois prestataires, au choix de l'établissement.**
  - Conséquences : un pilote, des tests et un suivi de plus pour chacun ; plus d'établissements servis.
- **c. Aucun prestataire au lancement.** Le paiement en ligne reste dans la maquette.
  - Conséquences : la règle du paiement en ligne (`paiements-et-avoirs.md`, l. 31 à 38) attend une version suivante.

**État.** Reste ouverte pour le code ; l'option a ne vaut que pour les images. L'accord se dit avec le nom du prestataire.

### Q23.2 · Un paiement en ligne confirmé alors que la facture est déjà soldée : que devient l'excédent ?

**Écrans.** E23.1, E23.9.

**Le contexte.** Un client paie en ligne pendant qu'un vendeur encaisse la même facture au comptoir, ou qu'un avoir la solde ; la confirmation arrive après. L'argent est sur le compte de l'établissement : il doit s'enregistrer en entier. L82 laisse « le trop-perçu » à l'éditeur ; le plan le met en crédit du client.

**Les options.**
- **a. Recommandée : l'excédent devient un crédit du client.** Le paiement s'enregistre en entier ; il solde ce qui reste dû ; l'excédent s'impute sur les autres factures impayées du client dans l'établissement, de la plus ancienne, puis reste à son crédit, comme un crédit d'avoir ; l'« À faire » dit : « Trop-perçu de [montant] sur la facture [numéro] : remboursez-le chez votre prestataire puis notez-le, ou laissez-le en crédit. »
  - Conséquences : rien ne se perd ; la TVA de ce crédit suit celle d'un acompte de services, à faire confirmer par un professionnel.
- **b. L'excédent ne s'impute jamais** : il reste « à rendre » jusqu'à son remboursement noté.
  - Conséquences : plus simple ; le client attend son argent même s'il doit une autre facture.
- **c. PILIQI demande au prestataire de rembourser l'excédent.**
  - Conséquences : contraire à la décision du 12/12/2026 (PILIQI ne fait aucune opération de banque) ; écartée.

### Q23.3 · Société suspendue, résiliée ou révoquée : un lien déjà envoyé accepte-t-il encore un paiement ?

**Écrans.** N23.3, N23.4, N23.1.

**Le contexte.** La société est alors en lecture seule, sans vente ni e-mail aux clients ; ses clôtures continuent (`societe-et-etablissements.md`, l. 18 et 19). Payer une facture déjà émise n'est pas une vente, mais c'est une écriture nouvelle de sa caisse. La page du lien d'un devis, dans le même cas, n'accepte plus que la rétractation.

**Les options.**
- **a. Recommandée : le lien n'accepte plus aucun paiement jusqu'à la levée.** La page dit : « Le paiement en ligne de cette facture est indisponible. Contactez [nom de l'établissement]. » ; aucun passage ne s'ouvre ; les notifications des passages déjà ouverts, des contestations et des remboursements s'enregistrent, l'argent ayant bougé ; à la levée, les liens rouvrent s'ils n'ont pas expiré.
  - Conséquences : rien de neuf n'entre dans une société en lecture seule ; un client qui veut payer s'adresse à l'établissement.
- **b. Le lien continue d'accepter les paiements.**
  - Conséquences : l'établissement est payé ; une société suspendue pour abus encaisse encore par PILIQI.
- **c. Tous les liens sont retirés à la suspension.**
  - Conséquences : l'établissement refait chaque lien à la levée.

### Q23.4 · Le prélèvement SEPA se propose-t-il par le lien ?

**Écrans.** N23.4.

**Le contexte.** La règle nomme la carte, Apple Pay et Google Pay, le paiement depuis sa banque et PayPal (`paiements-et-avoirs.md`, l. 33). Un prélèvement SEPA se confirme en plusieurs jours, se rembourse sans motif pendant huit semaines [S2, L. 133-25-1] et suppose un mandat, avec l'identifiant de créancier SEPA de l'établissement et la référence unique du mandat [S3, annexe ; S13, lu en résumé], que le prestataire garde pour l'établissement [S3, art. 5, § 3, a, ii]. Les abonnements par prélèvement sont l'affaire de la partie 24 (QE6 du plan).

**Les options.**
- **a. Recommandée : non.** PILIQI ne demande au prestataire que les moyens de la règle.
  - Conséquences : aucune contestation sans motif à huit semaines ; PILIQI ne touche à aucun mandat.
- **b. Oui, comme un paiement « en attente » jusqu'à sa confirmation**, contestable huit semaines.
  - Conséquences : des factures payées puis de nouveau dues des semaines plus tard.
- **c. Oui, seulement le prélèvement interentreprises pour un client professionnel.**
  - Conséquences : le client doit prévenir sa banque du mandat ; un parcours de plus.

### Q23.5 · Qui branche le compte d'un établissement, et qui crée un lien ?

**Écrans.** N23.1, E23.1.

**Le contexte.** Le plan réserve le compte au propriétaire (déclencheur `comptes_paiement_en_ligne_par_le_proprietaire`) et ouvre le lien à qui peut créer un paiement. Le responsable a tous les droits de son établissement, réglages compris, jamais ceux de la société (`comptes-et-equipe.md`, l. 50 à 52) ; les finances sont au propriétaire et à l'administrateur de tous les établissements (l. 64).

**Les options.**
- **a. Recommandée : le compte au propriétaire seul ; le lien à tout compte autorisé à encaisser dans l'établissement.** Le lien part avec la facture par qui peut l'envoyer ; « Retirer le lien », à qui peut le créer.
  - Conséquences : l'argent de l'établissement ne va jamais vers un compte qu'un autre que le propriétaire a branché.
- **b. Le compte au propriétaire et à l'administrateur qui a cet établissement dans sa portée.**
  - Conséquences : plus souple dans une société à plusieurs administrateurs ; un compte de plus à surveiller.
- **c. Le compte aussi au responsable de l'établissement.**
  - Conséquences : un responsable pourrait faire verser les paiements sur un compte qu'il contrôle.

### Q23.6 · L'agrégateur bancaire

**Écrans.** Aucun (N10.5 et N11.7 restent tels quels).

**Le contexte.** `outillage.md`, l. 28 ; Q10.2 de l'étude 10 (option a : l'import des relevés) et C16.6 de l'étude 16 (`connexions_bancaires` vide) l'ont déjà traité. Lire les comptes de la société chez sa banque est un service d'information sur les comptes [S2, L. 314-1, II, 8°], que seul un prestataire agréé fournit, et que l'exclusion du prestataire technique ne couvre pas (D1).

**Les options.**
- **a. Recommandée : aucun agrégateur.** La banque entre par l'import des relevés (`comptabilite.md`, l. 90).
  - Conséquences : rien de plus à coder ; la société dépose ses relevés.
- **b. Un agrégateur agréé**, avec qui la société contracte et à qui elle donne son consentement, que PILIQI branche comme le compte de paiement en ligne.
  - Conséquences : relevés quotidiens ; un service payant, un consentement à renouveler, un statut à faire vérifier pour PILIQI (D1).
- **c. EBICS par la banque de la société.**
  - Conséquences : un contrat par banque ; peu de petites entreprises y ont accès.

**État.** Reste ouverte pour le code ; l'option a ne vaut que pour les images.

### Q23.7 · La signature électronique eIDAS

**Écrans.** Aucun (N7.1, N17.6, N17.7 restent tels quels).

**Le contexte.** `outillage.md`, l. 28 ; L67, L69, L75. Sans service, la lettre de mission et l'attestation se signent sous double authentification (EQ10, R263, M17.62), le devis par une signature simple (D3 de l'étude 7). La loi admet l'écrit électronique si l'auteur est identifié et l'intégrité garantie [S10, art. 1366] ; seule la signature qualifiée est présumée fiable [S10, art. 1367 ; S11].

**Les options.**
- **a. Recommandée : aucun service.** Les signatures restent celles des règles.
  - Conséquences : en cas de contestation, l'établissement ou le cabinet prouve la signature par l'identification, la double authentification et l'empreinte gardées.
- **b. Un prestataire de signature qualifiée pour la lettre de mission et l'attestation.**
  - Conséquences : une présomption de fiabilité ; un service payant, des données au prestataire.
- **c. Aussi pour le devis.**
  - Conséquences : un geste de plus pour le client de l'établissement.

**État.** Reste ouverte pour le code ; l'option a ne vaut que pour les images.

### Q23.8 · La lecture des pièces (OCR)

**Écrans.** Aucun.

**Le contexte.** `outillage.md`, l. 28 ; L56 ; `emails-audit-fichiers.md`, l. 93 (aucun OCR avant son acceptation) ; `cahier/1`, ENF-06 (« une facture reçue est lue et proposée en moins de 10 secondes »).

**Les options.**
- **a. Recommandée : aucune lecture.** Les pièces se saisissent ; les factures électroniques arrivent déjà structurées par la plateforme agréée.
  - Conséquences : ENF-06 ne vaut que pour les factures électroniques.
- **b. Un service de lecture hébergé dans l'Union européenne**, sous-traitant ultérieur de PILIQI, annoncé trente jours avant (étude 21, D4).
  - Conséquences : un service payant ; des pièces qui sortent de PILIQI.
- **c. Une lecture faite sur les serveurs de PILIQI, sans service extérieur.**
  - Conséquences : un paquet à faire accepter (`outillage.md`, l. 27) ; une précision moindre.

**État.** Reste ouverte pour le code ; l'option a ne vaut que pour les images.

### Q23.9 · La réception des e-mails et l'adresse de collecte d'un dossier

**Écrans.** Aucun.

**Le contexte.** `outillage.md`, l. 28 ; S115 ; L52, L56 ; `cahier/1`, § 30 (« Messagerie : adresse de collecte par dossier »).

**Les options.**
- **a. Recommandée : aucune adresse de collecte.** Les pièces se déposent dans PILIQI.
  - Conséquences : aucun courrier entrant à filtrer.
- **b. Une adresse par dossier d'un cabinet**, reçue par un service extérieur, chaque fichier passé à l'antivirus et à l'empreinte comme tout fichier reçu.
  - Conséquences : un service, des pourriels, des pièces d'expéditeurs inconnus à trier.
- **c. Une adresse par société.**
  - Conséquences : les mêmes, pour chaque société.

**État.** Reste ouverte pour le code ; l'option a ne vaut que pour les images.

### Q23.10 · L'authentification unique (SSO)

**Écrans.** Aucun.

**Le contexte.** `outillage.md`, l. 28 ; `connexion-et-securite.md` : « Pas de SSO tant que l'éditeur ne le demande pas » ; `cahier/1`, ENF-08, le met « en option » (C23.6).

**Les options.**
- **a. Recommandée : aucun SSO.** Identifiant, mot de passe et double authentification.
  - Conséquences : rien à coder.
- **b. OpenID Connect pour les comptes d'un cabinet.**
  - Conséquences : un fournisseur d'identité de plus à surveiller ; la double authentification à garantir chez lui.
- **c. SAML et OpenID Connect pour toute société.**
  - Conséquences : un chantier de sécurité à part.

**État.** Reste ouverte pour le code ; l'option a ne vaut que pour les images.

### Q23.11 · Les plateformes agréées autres que SUPER PDP

**Écrans.** Aucun.

**Le contexte.** `outillage.md`, l. 28 ; S90 ; L56. Une société peut déjà avoir choisi sa plateforme agréée.

**Les options.**
- **a. Recommandée : SUPER PDP seulement.**
  - Conséquences : une société qui garde une autre plateforme n'en reçoit pas les factures dans PILIQI.
- **b. Une deuxième plateforme, branchée comme SUPER PDP.**
  - Conséquences : un pilote, des tests et un contrat de plus.
- **c. Toute plateforme agréée qui offre une API.**
  - Conséquences : autant de pilotes que de plateformes.

**État.** Reste ouverte pour le code ; l'option a ne vaut que pour les images.

### Q23.12 · Les connecteurs vers des outils comptables, et OAuth 2.0

**Écrans.** N23.5.

**Le contexte.** `outillage.md`, l. 28 ; QE5 du plan (aucun outil nommé) ; Q22.1, option a, renvoie OAuth 2.0 à cette partie ; `cahier/1`, § 30 (« Outils du client : factures de vente, notes de frais, API ou CSV ») ; le plan prévoit `connexions_integrations`.

**Les options.**
- **a. Recommandée : aucun connecteur.** Les outils prennent le FEC, les exports CSV et XLSX, et l'API v1 si Q22.1 est acceptée ; `connexions_integrations` n'est pas créée.
  - Conséquences : un cabinet qui tient sa production ailleurs importe le FEC ; rien d'un tiers n'agit dans PILIQI sans jeton d'un compte.
- **b. OAuth 2.0 pour les outils d'éditeurs tiers**, autorisés par le propriétaire, sur l'API v1.
  - Conséquences : un serveur d'autorisation à écrire, à faire auditer ; des tiers à vérifier.
- **c. Des connecteurs nommés vers des logiciels comptables.**
  - Conséquences : un contrat et un pilote par logiciel.

**État.** Reste ouverte pour le code ; l'option a ne vaut que pour les images.

## 6. Écrans

### Ce qui vaut pour tous les écrans de la partie (dit ici une seule fois)

- Les écrans nouveaux suivent le style nouveau de `ecrans.md` (modules 1 et 2), en clair et en sombre, à 1 280 et à 390 px ; les écrans existants gardent leur aspect.
- Un compte, un lien, un passage et un versement se désignent par leur uuid dans chaque adresse de page et chaque geste ; une ligne d'ailleurs rend « Page introuvable. » dans un panneau, « Lien introuvable » sur la page publique.
- Chaque geste qui ne change que l'affichage (onglet, filtre, « Copier le lien », détail d'une notification) n'appelle jamais le serveur (protocole, point 8).
- Brancher, couper un compte et changer son secret redemandent la double authentification, même sur un appareil de confiance ; depuis un poste reconnu, les boutons ne se montrent pas et le serveur refuse : « Le compte de paiement en ligne ne se branche pas depuis un poste reconnu. »
- Un bouton suit la garde de son geste : il ne se montre qu'à qui peut le faire (Q23.5, option a).
- Le nom du prestataire s'affiche partout où l'argent est en jeu (« sur la page de [prestataire] », « votre compte chez [prestataire] ») ; PILIQI ne se présente jamais comme celui qui encaisse.
- Les instants s'affichent à l'heure du territoire de l'établissement ; la date de réception d'un paiement en ligne est celle de sa confirmation, au calendrier de l'établissement.
- Un paiement en ligne et sa contre-passation se lisent partout « Paiement en ligne (sans vendeur) » et « PILIQI (contestation chez le prestataire) » ; jamais un nom de compte.
- Toute la partie vient sous Q23.1 : ses images se dessinent avec l'option a et un prestataire fictif nommé « Prestataire de paiement (fictif) » ; le code attend l'accord. Les services de Q23.6 à Q23.12 n'ont aucun écran.

### Écrans existants complétés

#### E23.1 · Fiche d'une facture (établissement) : « Lien de paiement » et section « Paiement en ligne »

- **Image « Tel qu'il est »** : `en-cours/images-module-07/E7.6-fiche-facture-envois-clair-1280.webp` (vue).
- **Tel qu'il est** : boutons « Encaisser », « Télécharger le PDF », « Envoyer par e-mail », « Avoir » ; statut « Partiellement payée » ; sections « Facture », « Lignes », « TVA par taux », « Totaux et règlement », « Paiements reçus » (Reçu le, Mode, Montant imputé, Référence, N° du reçu, « Contre-passer »), « Envois », « Avoirs émis », « Transmission électronique » (`app-etab.js`, l. 525 à 556).
- **Ajout** :
  - un bouton « Lien de paiement », après « Envoyer par e-mail », aux conditions de D2 et pour qui peut encaisser ; dans le délai des sept jours, il reste visible, comme « Encaisser » (`E7.6-facture-encaisser-refuse-sept-jours.html`, lu : le bandeau « Devis signé hors de l'établissement le 01/12… » et le refus en alerte dans la fenêtre) : la fenêtre répond en alerte « Ce devis a été signé hors de l'établissement le JJ/MM : le lien de paiement s'ouvre le JJ/MM (code de la consommation, L. 221-10). », et rien ne se crée ;
  - une section « Paiement en ligne », après « Paiements reçus », quand un lien existe ou a existé : le lien (pastille d'état, créé le … par …, expire le …), « Copier le lien », « Nouveau lien », « Retirer le lien » ; la liste des passages (date et heure, montant, moyen : « Carte », « Depuis sa banque », « PayPal », état : « En attente de confirmation », « Reçu », « Refusé », « Abandonné ») ; une ligne « Remboursement de [montant] fait chez [prestataire] le JJ/MM : à noter » avec « Noter le remboursement » ;
  - un bandeau, tant qu'un paiement attend : « Paiement en ligne de [montant] en attente de confirmation depuis le JJ/MM. La facture reste due tant que le prestataire ne l'a pas confirmé. » ;
  - dans « Paiements reçus », une ligne de mode « Paiement en ligne », sa référence étant celle du prestataire, et la contre-passation de PILIQI, motif « Paiement en ligne contesté ».
- **Changé** : sur une ligne « Paiement en ligne », « Contre-passer » ne se montre pas, sa contre-passation n'étant faite que par PILIQI (`paiements-et-avoirs.md`, l. 52). Le bouton reste sur toute autre ligne.
- **Retiré** : rien.
- **Vitesse** : `liens_paiement` (etablissement_id, facture_id, cree_le) ; `paiements_en_ligne` (etablissement_id, lien_id) ; `remboursements_signales` (etablissement_id, paiement_en_ligne_id), à ajouter.

#### E23.2 · Modèles d'e-mail « Envoi d'une facture » et « Relance » : le bloc « Payer en ligne »

- **Image « Tel qu'il est »** : `en-cours/images-module-07/N7.3-modele-envoi-d-une-facture-clair-1280.webp` (vue).
- **Tel qu'il est** : aperçu de l'e-mail de FAC-MTR-2027-000394 (Mobile Express · Montreuil · Croix-de-Chavaux, 295,10 € TTC, « à régler avant le 03/01/2028 »), phrase de la préférence papier, PDF joint, identité de l'établissement, pied « aucun pixel ni lien de suivi ».
- **Ajout** : quand un lien est ouvert, un bloc après le montant : le lien « Payer [restant dû] en ligne », puis « Vous payez [nom de l'établissement] sur la page sécurisée de [prestataire]. Aucuns frais ne s'ajoutent. » ; le même bloc dans le modèle « Relance » du même écran (N7.3).
- **Changé** : rien ; le pied reste vrai : le lien de paiement n'est pas un lien de suivi, PILIQI ne compte ni ses ouvertures ni ses clics.
- **Retiré** : rien.
- **Vitesse** : aucune lecture de plus que le lien ouvert de la facture.

#### E23.3 · Fenêtres « Envoyer par e-mail » et « Relancer » d'une facture

- **Image « Tel qu'il est »** : `en-cours/images-module-07/E7.6-facture-envoyer-par-e-mail-premier-envoi-clair-1280.webp` (lue dans son fichier `.html`) ; « Relancer » par le code (`app-etab.js`, l. 566 à 568).
- **Tel qu'il est** : « Envoyer par e-mail » : « Le document part par e-mail, PDF en pièce jointe ; s'il ne part pas, vous en serez prévenu. », « Adresse e-mail », « Objet », « Message (facultatif) », la phrase du premier envoi sur le papier, « M'envoyer une copie », « Aperçu », « Envoyer », « Annuler » ; « Relancer » : un rappel avec la facture.
- **Ajout** : une case « Joindre le lien de paiement en ligne », après « M'envoyer une copie », cochée par défaut quand le compte est branché et que la facture permet un lien (D2) ; s'il n'y en a pas, le lien se crée avec l'envoi, sous son jeton ; la case ne se montre pas sinon.
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : le compte de l'établissement et le lien ouvert de la facture.

#### E23.4 · Liste « Paiements » de l'établissement : le mode « Paiement en ligne »

- **Image « Tel qu'il est »** : `en-cours/images-module-06/E6.5-paiements-modes-et-cloture-clair-1280.webp` (vue).
- **Tel qu'il est** : cartes « Paiements », « Aujourd'hui », « Espèces », « Contre-passations » ; filtres « Mode », « Période », recherche ; colonnes « Reçu le », « Client », « Mode », « Montant », « Documents réglés », « Clôture », « Référence » ; le filtre des modes n'a pas « Paiement en ligne ».
- **Ajout** : « Paiement en ligne » dans le filtre « Mode », après « Prélèvement » ; ses lignes avec la référence du prestataire. La page « Ventes et achats » de l'expert-comptable déclaré, dans l'espace de la société (étude 13), reçoit le même filtre.
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : l'index des paiements par (etablissement_id, mode_paiement, date de réception), s'il manque.

#### E23.5 · Clôture du jour : la ligne « Paiement en ligne » (F23.1)

- **Image « Tel qu'il est »** : `modeles/ecrans/etablissement/011-clotures-de-caisse-etablissement-mtr.webp` (non ouverte) ; le tableau des encaissements par le code (`app-etab2.js`, l. 107).
- **Tel qu'il est** : les encaissements du jour par mode, sans « Paiement en ligne ».
- **Ajout** : une ligne « Paiement en ligne », contre-passations déduites, comme le veut `caisse-et-clotures.md`, l. 56 ; dans le détail, chaque paiement en ligne avec sa facture et sa référence.
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : la table des totaux des encaissements du jour par mode, le mode ajouté à sa liste.

#### E23.6 · Menu d'un établissement, groupe « Paramètres » : « Paiement en ligne »

- **Image « Tel qu'il est »** : `en-cours/images-module-07/E7.6-fiche-facture-envois-clair-1280.webp` (vue : le groupe « Paramètres » entier).
- **Tel qu'il est** : Coordonnées, Équipe de l'établissement, Postes reconnus, Factures et devis, Prix de vente, Relances.
- **Ajout** : « Paiement en ligne », après « Relances », pour le propriétaire (Q23.5, option a) ; elle ouvre N23.1. Après « API et webhooks » de l'étude 22 (E22.2) si Q22.1 est acceptée.
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : aucune lecture de plus.

#### E23.7 · « Affecter une opération » (N11.7 de l'étude 11) : la part « Versement du prestataire »

- **Image « Tel qu'il est »** : `en-cours/images-module-11/N11.7-banque-operations-a-affecter-clair-1280.webp` (vue).
- **Tel qu'il est** : « Banque de la société » ; « Les relevés se déposent par la société : aucun service extérieur ne synchronise la banque. » ; avertissement `4711` ; « Comptes », « Relevés importés », « Opérations » (Toutes, À affecter, Affectées, À classer ; « Affecter ») ; « Remboursements à rapprocher » ; la fenêtre d'une opération propose des parts vers une facture, une charge, une CA3, une remise de carte, un remboursement noté ou un compte.
- **Ajout** :
  - une sorte de part « Versement du prestataire de paiement en ligne » : la liste des versements à affecter des établissements de la portée (établissement, date, référence, net, paiements, remboursements, contestations, frais), la proposition « même montant » en tête ; choisi, il remplit les parts : `5118` pour le brut, les frais vers la charge du prestataire si elle est saisie, sinon « Mettre en attente » prérempli du motif « Frais du prestataire, facture attendue » ;
  - une carte « Paiements en ligne pas encore versés » (nombre, total, par établissement).
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : `versements_prestataire`, index partiel (societe_id, verse_le) où l'opération de banque est nulle ; `paiements_en_ligne`, index partiel des reçus non versés.

#### E23.8 · Avoir : « Remboursement » et « Rembourser » (E6.10 et N6.9 de l'étude 6)

- **Image « Tel qu'il est »** : `en-cours/images-module-06/N6.9-rembourser-clair-1280.webp` (lue dans son fichier `.html`) ; `E6.10-avoir-apercu-de-l-imputation-clair-1280.webp` (non ouverte).
- **Tel qu'il est** : « Crédit qui reste », « Moyen du paiement d'origine » ; « PILIQI ne rembourse rien : vous rendez l'argent à votre client hors de PILIQI, puis vous le notez ici. » ; « Montant (€) » ; « Mode » (Espèces, Carte bancaire, Chèque, Virement, Paiement en ligne) et « Le mode du paiement d'origine est proposé. » ; « Date du remboursement » ; « Référence » ; « Noter le remboursement ».
- **Ajout** : pour le mode « Paiement en ligne », la bulle « Le remboursement d'un paiement en ligne se fait dans votre compte chez [prestataire], puis se note ici. » ; ouverte depuis « Noter le remboursement » (E23.1), la fenêtre arrive préremplie (mode, date, montant, référence du prestataire), chaque champ restant modifiable.
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : la ligne de `remboursements_signales` désignée.

#### E23.9 · « À faire » de l'établissement

- **Image « Tel qu'il est »** : `modeles/ecrans/etablissement/001-tableau-de-bord-etablissement-mtr.webp` (non ouverte).
- **Ajout** : les entrées du tableau « Messages et « À faire » » ci-dessous, pour le propriétaire et le responsable de l'établissement, et, pour « Remboursement … à noter », pour qui peut noter un remboursement.
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : index partiels de `paiements_en_ligne` (contestés non vus), `remboursements_signales` (non notés), `comptes_paiement_en_ligne` (à reconnecter, en erreur).

#### E23.10 · Menu de l'espace de la société : « Intégrations »

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/102-journal-d-audit.webp` (vue par l'étude 22 ; menu coupé en bas).
- **Tel qu'il est** : Tableau de bord, Cabinet comptable, Comptes, Vérification, Identité, Établissements, Paramètres fiscaux, Les caisses, Charges, TVA, Télécharger les documents, Journal d'audit (`app-fin2.js`, l. 140 à 166), puis « Données personnelles » (N21.1) et « API et webhooks » (E22.1) des études 21 et 22.
- **Ajout** : « Intégrations », après « API et webhooks » (ou après « Données personnelles » tant que Q22.1 est ouverte), pour le propriétaire et l'administrateur de tous les établissements ; elle ouvre N23.5.
- **Changé** : rien. **Retiré** : rien.
- **Vitesse** : aucune lecture de plus.

### Écrans du cabinet à moderniser

#### R23.1 · « Ventes et achats » du dossier : le mode « Paiement en ligne »

- **Image « Tel qu'il est »** : `modeles/ecrans/cabinet/159-mobile-express-ventes-et-achats.webp` (non ouverte).
- **Ce que je vais faire** : au style nouveau, dans le journal « Encaissements », le mode « Paiement en ligne » dans le filtre et dans l'export CSV ; l'auteur « Paiement en ligne (sans vendeur) » ou « PILIQI (contestation chez le prestataire) » ; dans le journal « Clôtures », la ligne « Paiement en ligne ». Rien du compte, du lien ni des passages : ils ne sont pas des pièces.

#### R23.2 · Banque du dossier : l'affectation d'un versement du prestataire

- **Image « Tel qu'il est »** : `modeles/ecrans/cabinet/161-mobile-express-banque.webp` (non ouverte).
- **Ce que je vais faire** : au style nouveau, sous le partage « banque en lecture seule », l'opération affectée à un versement se lit « Versement du prestataire de paiement en ligne · [établissement] · [référence] », avec ses parts (`5118`, frais) ; le cabinet lié affecte lui-même seulement quand il tient la comptabilité de la société (`comptabilite.md`).

### Écrans nouveaux

**N23.1 · « Paiement en ligne » d'un établissement (paramètres)**

- Où : groupe « Paramètres » (E23.6), pour le propriétaire. « Image à faire accepter. »
- En tête : « Vos clients paient vos factures en ligne, par carte, depuis leur banque ou par PayPal. L'argent va directement sur le compte de [nom de l'établissement] chez [prestataire] : PILIQI ne le touche jamais et ne prend rien dessus. [Prestataire] vous facture ses frais ; ils ne s'ajoutent jamais au montant que paie votre client. »
- États :
  - non branché : « Aucun compte n'est branché. » ; « Brancher le compte de [nom de l'établissement] » (N23.6) ;
  - en attente de vérification chez le prestataire : « [Prestataire] vérifie votre compte. Les liens de paiement s'ouvriront dès qu'il l'aura validé. » ;
  - branché : prestataire, identifiant masqué (« acct_…7Q2F »), titulaire et SIREN lus chez le prestataire, branché le … par …, dernière notification reçue le … ; « Changer le secret des notifications », « Couper le compte » ;
  - à reconnecter : « L'accès de PILIQI à votre compte chez [prestataire] a pris fin. Les liens ne s'ouvrent plus. » ; « Reconnecter » ;
  - en erreur : « Les notifications de [prestataire] n'arrivent plus depuis le JJ/MM à HH:MM. » ; « Réessayer » ;
  - coupé : « Coupé le JJ/MM/AAAA par … Les notifications de vos paiements passés sont lues jusqu'au JJ/MM/AAAA. » ; « Brancher un compte ».
- Onglets : « Compte » ; « Notifications » (N23.2) ; « Versements » (référence, date, net, frais, état de l'affectation).
- Bandeaux : société suspendue (Q23.3, option a) : « La société est suspendue : vos liens de paiement n'acceptent plus de paiement jusqu'à la levée. » ; établissement fermé : « Établissement fermé : le compte est coupé depuis le JJ/MM/AAAA. »

**N23.2 · Onglet « Notifications » du compte**

- Où : N23.1, pour le propriétaire. « Image à faire accepter. »
- Contenu : date et heure, type (« Paiement reçu », « En attente », « Refusé », « Contesté », « Litige gagné », « Remboursement signalé », « Versement »), facture, montant, traitement (« Enregistré », « Déjà reçu », « Ignoré », « Signature refusée ») ; filtres par type et par traitement, dans le navigateur ; jamais le corps reçu.
- État vide : « Aucune notification reçue. »

**N23.3 · Page publique du lien de paiement (le client)**

- Où : `/payer/<uuid public>.<secret>`, sans connexion, à 390 px d'abord. « Image à faire accepter. »
- Contenu : nom et adresse de l'établissement ; « Facture n° [numéro] du JJ/MM/AAAA », « À régler avant le JJ/MM/AAAA » ; « Total : [montant] » ; « Reste à payer : [montant] » ; le lien « Payer [montant] sur la page de [prestataire] » ; « Vous payez [nom de l'établissement] sur la page sécurisée de son prestataire de paiement. PILIQI, son logiciel de facturation, ne voit pas votre carte. Aucuns frais ne s'ajoutent. » ; pied : mentions légales de PILIQI.
- États :
  - en attente : « Votre paiement de [montant] attend la confirmation de [prestataire]. » ;
  - payée : « Cette facture est payée. Merci. » ;
  - réglée autrement : « Cette facture n'a plus rien à payer. » ;
  - expiré : « Ce lien a expiré. Demandez un nouveau lien à [nom de l'établissement]. » ;
  - sept jours : « Le paiement de cette facture s'ouvre le JJ/MM. » ;
  - indisponible (société suspendue, établissement fermé, compte coupé) : « Le paiement en ligne de cette facture est indisponible. Contactez [nom de l'établissement]. » ;
  - inconnu, faux ou retiré : « Lien introuvable », la même page.

**N23.4 · Pages de retour du prestataire (le client)**

- Où : l'adresse où le prestataire renvoie le client. « Image à faire accepter. »
- Retour après paiement : « Merci. [Prestataire] a reçu votre paiement pour [nom de l'établissement] ; la facture se met à jour dès sa confirmation. » ; rien ne s'enregistre par ce retour.
- Retour sans paiement : « Le paiement n'a pas été fait. Vous pouvez réessayer. » et le lien vers N23.3.

**N23.5 · « Intégrations » de l'espace de la société**

- Où : menu de l'espace de la société (E23.10), pour le propriétaire et l'administrateur de tous les établissements. « Image à faire accepter. »
- Cartes :
  - « Paiement en ligne » : chaque établissement, l'état de son compte, les paiements pas encore versés (nombre, total) ; « Ouvrir » mène à N23.1 pour le propriétaire ;
  - « Plateforme agréée » : l'état de la connexion à SUPER PDP, menant à sa page existante ;
  - « Banque » : le dernier relevé importé de chaque compte, menant à « Banque » ;
  - « API et webhooks » : seulement si Q22.1 est acceptée.
- Aucune carte pour un service que l'éditeur n'a pas accepté (Q23.6 à Q23.12).
- Bandeau : « [n] comptes de paiement en ligne à reconnecter ou en erreur. »

**N23.6 · Fenêtres « Brancher le compte », « Changer le secret des notifications », « Couper le compte »**

- Où : N23.1, pour le propriétaire, double authentification redemandée. « Image à faire accepter. »
- « Brancher le compte » : « Vous allez sur le site de [prestataire] pour autoriser PILIQI à créer des pages de paiement sur le compte de [nom de l'établissement]. PILIQI ne verra jamais votre mot de passe chez [prestataire]. » ; « Continuer vers [prestataire] » (un lien) ; au retour, le titulaire et le SIREN lus ; refus : « Ce compte n'est pas au nom de [dénomination] : branchez le compte de votre entreprise. »
- « Changer le secret des notifications » : le nouveau secret montré une fois, « Copier » ; « L'ancien secret reste accepté 24 heures. »
- « Couper le compte » : « Les liens ouverts se ferment et aucun nouveau ne s'ouvre. Les contestations et remboursements de vos paiements passés seront encore lus jusqu'au JJ/MM/AAAA. » ; « Couper ».

### Défauts

Chaque défaut se propose à l'éditeur avec son image corrigée, dessinée à part, comme une question dont la correction est la recommandation, qui s'applique sans réponse (`nouveau-piliqi.md`).

| Repère | Où | Ce qui ne va pas | Correction |
|---|---|---|---|
| F23.1 | `app-etab2.js`, l. 107 ; image `011-clotures-de-caisse-etablissement-mtr.webp` ; filtre de E6.5 | La clôture du jour et le filtre des paiements n'ont pas le mode « Paiement en ligne », que `caisse-et-clotures.md`, l. 56, exige dans la clôture | E23.4, E23.5 ; `MODES_PAIEMENT` (`app-etab.js`, l. 36) reste sans ce mode, juste pour la saisie, et une liste des modes affichés le reçoit |
| F23.2 | Code existant : `app/Domain/Facturation/Enums/ModePaiement.php` ; `cahier/8`, `app-domain-facturation.md`, l. 54 (« garder · rien : il suit déjà la maquette et les règles ») | Le mode « Paiement en ligne » de la règle (l. 16 et 35) et de `cahier/2` (`paiements.mode_paiement`) manque | Au lot L22 ou L82 : le cas `PaiementEnLigne`, son libellé et son abréviation des relevés, jamais proposé à la saisie ; `tests/Unit/ModePaiementTest.php` repris avec toutes ses assertions, plus celles du nouveau cas |
| F23.3 | Plan, `liens_paiement` (unicité de l'empreinte dans tout le logiciel ; `montant` figé) ; `paiements_en_ligne` (statuts « confirmé » et « contesté » seuls) | Voir C23.2, C23.4, C23.8 | Corrigé dans M23.43 |
| F23.4 | `cahier/1`, § 30 | Aucune ligne pour le prestataire de paiement en ligne, alors que `cahier/5` (5.9) lui attribue « Paiement en ligne, outils comptables, outils du client » | Une ligne : « Prestataire de paiement en ligne · paiement des factures émises par un lien, sur le compte de l'établissement · page hébergée, notifications signées · entrant · P2 · le service où le client paie, choisi par l'éditeur (Q23.1) » |

Suite de F23.2 (14/12/2026, vérification des défauts laissés ouverts) : le test `test_l_ordre_des_releves_compte_chaque_mode_une_fois_les_especes_d_abord` s'adapte à la règle, sans s'affaiblir (`nouveau-piliqi.md`, « chaque test existant se reprend… ») : `dansLOrdreDesReleves()` donne chaque mode de caisse une fois, les espèces d'abord, et le paiement en ligne, qui n'entre dans aucune caisse personnelle (`caisse-et-clotures.md`), n'y est pas ; l'abréviation du nouveau cas se choisit au lot, sur le modèle de CB, ESP, CHQ, VIR, PRLV. Au même fichier manquent aussi « Titre-restaurant », « Chèque-vacances », « Reprise » et « Dépôt de garantie » (`paiements-et-avoirs.md`) : le lot qui touche `ModePaiement` les ajoute avec leurs tests.

La mention « Paiement en ligne préparé par le cabinet » (`app-core.js`, l. 455 et 465 ; `app-fin.js`, l. 319), pour un acompte d'impôt sur les sociétés, peut se confondre avec le mode de cette partie ; aucune règle ne demande de la changer : elle reste telle quelle.

### Messages et « À faire » de la partie

| Où | Texte | Repère |
|---|---|---|
| Fiche d'une facture, fenêtre « Lien de paiement », alerte | « Ce devis a été signé hors de l'établissement le JJ/MM : le lien de paiement s'ouvre le JJ/MM (code de la consommation, L. 221-10). » | D2 |
| Fiche d'une facture, bandeau | « Paiement en ligne de [montant] en attente de confirmation depuis le JJ/MM. La facture reste due tant que le prestataire ne l'a pas confirmé. » | D2 |
| Refus d'un lien (serveur) | « Cette facture n'a plus rien à payer. » ; « Branchez d'abord le compte de paiement en ligne de l'établissement. » ; « Un devis ne se paie pas en ligne : transformez-le en facture. » | D2 |
| Branchement refusé | « Ce compte n'est pas au nom de [dénomination] : branchez le compte de votre entreprise. » ; « Le compte de paiement en ligne ne se branche pas depuis un poste reconnu. » | D6 |
| « À faire » du propriétaire et du responsable | « Paiement en ligne de [montant] contesté par la banque du client : la facture [numéro] est de nouveau due. » | D3 |
| « À faire » de qui peut noter un remboursement | « Remboursement de [montant] fait chez [prestataire] le JJ/MM : notez-le sur l'avoir de la facture [numéro]. » | D3 |
| « À faire » du propriétaire et du responsable | « Trop-perçu de [montant] sur la facture [numéro] : remboursez-le chez votre prestataire puis notez-le, ou laissez-le en crédit. » | Q23.2 |
| « À faire » du propriétaire | « Compte de paiement en ligne de [établissement] : à reconnecter. » ; « … : les notifications n'arrivent plus depuis le JJ/MM. » | D6 |
| « À faire » de qui tient la comptabilité | « [n] versements du prestataire à affecter. » | D4 |
| E-mail EM23.1 au propriétaire et au responsable | Objet « Paiement en ligne contesté : facture [numéro] » ; corps : le montant, la date, « La facture est de nouveau due. Votre prestataire vous dit comment répondre à la contestation. » | D3 |
| E-mail EM23.2 au propriétaire | Objet « Le compte de paiement en ligne de [établissement] est à reconnecter » ; corps : depuis quand, « Vos liens de paiement n'acceptent plus de paiement. », « Reconnecter » | D6 |
| E-mail EM23.3 au propriétaire (alerte de sécurité) | Objet « Un compte de paiement en ligne a été branché pour [établissement] » (ou « coupé ») ; corps : quoi, quand, depuis quel appareil, le titulaire lu, « Ce n'est pas vous ? Coupez-le et changez votre mot de passe. » | D6, LR23.7 |
| Journal d'audit de la société | « Compte de paiement en ligne branché », « … coupé », « Secret des notifications changé », « Lien de paiement créé », « … retiré » (établissement, facture, auteur) | D6 |

Les e-mails EM23.1 à EM23.3 vont à des comptes de la société : ce ne sont pas des e-mails aux clients ; ils partent même d'une société en lecture seule.

### Lignes d'isolation à écrire

Toutes vont dans le fichier nouveau `integrations-et-paiement-en-ligne.md`, section « Lectures permises hors portée » (LR23.1). `isolation-et-lectures.md` ne reçoit que le renvoi LR23.3.

| Repère | Lecture | Filtre | Texte |
|---|---|---|---|
| IL23.1 | Page publique d'un lien | La ligne de l'uuid public, son secret comparé ; la seule facture ; même page pour tout refus | Premier point de la section |
| IL23.2 | Réception des notifications | La ligne du compte de l'adresse ; signature vérifiée avant toute autre lecture ; contexte de son établissement | Deuxième point |
| IL23.3 | Tâches planifiées | Identifiant, société, établissement ; puis le contexte de la société | Quatrième point |
| IL23.4 | Passage à la page du prestataire | La facture du lien, relue dans son établissement | Troisième point |
| IL23.5 | Procédure d'une violation | Les comptes de la seule société touchée | Cinquième point |

Les effacements (notifications sans paiement après un an, secrets quinze mois après la coupure) passent par la fonction unique des effacements de l'étude 21 (IL21.4), une portée à la fois : aucune ligne de plus.

### Lignes de règle à écrire

Tailles mesurées par `LC_ALL=C.UTF-8 wc -m` au commit f4cfcdd2 (règles de la partie 21 installées), puis avec les lignes de l'étude 22, encore à écrire :
- `isolation-et-lectures.md` : 39 222 mesurés ; 39 433 avec LR22.2 (211) ;
- `paiements-et-avoirs.md` : 36 478 ; 36 813 avec LR22.4 (335) ;
- `caisse-et-clotures.md` : 32 640 ; 32 815 avec LR22.3 (175) ;
- `connexion-et-securite.md` : 22 488 ; 22 559 avec LR22.5 (71) ;
- `emails-audit-fichiers.md` : 26 873 ; 27 086 avec LR22.7 (213) ;
- `comptabilite.md` : 32 997 ; l'étude 22 n'y ajoute rien ;
- `societe-et-etablissements.md` : 39 690 : il ne reçoit rien ; les effets de la suspension et de la fermeture sur le paiement en ligne vont dans le fichier nouveau.

Les textes exacts sont dans `etude-p23/lr/` du dossier de travail, recopiés ci-dessous.

| Repère | Fichier et place | Texte | Taille après |
|---|---|---|---|
| LR23.1 | Fichier nouveau `.claude/rules/integrations-et-paiement-en-ligne.md`, avec ses `paths` | Le texte entier ci-dessous (D1 à D6 ; Q23.2 à Q23.5, option a ; pour Q23.6 à Q23.12, seulement le rappel de `outillage.md`, l. 28, qu'un service non accepté reste hors de PILIQI, sans rien décider d'eux ; IL23.1 à IL23.5) | 8 954 |
| LR23.2 | `paiements-et-avoirs.md`, après l. 38 (« Sa date de réception est le jour… »), quatre espaces | « - Le compte de l'établissement chez son prestataire, le lien et sa page, le passage, l'attente, le refus, le trop-perçu, la contestation tardive, le remboursement signalé et le versement : voir « Intégrations et paiement en ligne » (décision de Claude du 13/12/2026). » | 37 085 (272 de plus) |
| LR23.3 | `isolation-et-lectures.md`, après la ligne de LR22.2 (deux espaces) | « - Paiement en ligne (page publique d'un lien, notifications d'un prestataire, passage à sa page, tâches planifiées, procédure d'une violation) : voir `integrations-et-paiement-en-ligne.md`, dont chaque lecture fait partie de celles-ci. » | Voir LR23.4 |
| LR23.4 | `isolation-et-lectures.md`, partagé : les l. 64 à 112 (« Société : » et ses sous-points, « Téléchargement des documents par période », « Chiffres clés et graphiques du tableau de bord », « Charges de la société », « Déclarations du crédit de TVA de la société », 20 823 caractères) vont, recopiées sans un mot changé, dans un fichier nouveau `.claude/rules/isolation-espace-de-la-societe.md` ; à leur place, une seule ligne (deux espaces) | « - Espace de la société (« Société », téléchargement des documents par période, chiffres clés et graphiques du tableau de bord, charges, déclarations du crédit de TVA) : voir `isolation-espace-de-la-societe.md`, dont chaque lecture fait partie de celles-ci. » | `isolation-et-lectures.md` : 19 107 (39 433 − 20 823 + 259 + 238) ; `isolation-espace-de-la-societe.md` : 21 971 |
| LR23.5 | `comptabilite.md`, l. 91, mots remplacés | « , une charge ou une CA3 » devient « , une charge, une CA3 ou un versement du prestataire de paiement en ligne (voir « Intégrations et paiement en ligne ») » | 33 092 (95 de plus) |
| LR23.6 | `caisse-et-clotures.md`, après la ligne de LR22.3, sous « Seules s'effacent » (six espaces) | « - les notifications d'un prestataire de paiement en ligne qui n'ont fait ni changé aucun paiement, un an après leur réception, et les secrets d'un compte de paiement en ligne coupé, quinze mois après sa coupure (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) ; » | 33 114 (299 de plus) |
| LR23.7 | `connexion-et-securite.md`, l. 32 et 43, mots ajoutés | l. 32 : « ou produire son FEC » devient « ou produire son FEC, et pour brancher, couper ou changer le secret du compte de paiement en ligne d'un établissement (voir « Intégrations et paiement en ligne ») » ; l. 43, après les mots de LR22.5 « quand un jeton de l'API est créé à son nom (voir « API et webhooks ») », ajouter « et, pour le propriétaire, quand un compte de paiement en ligne est branché ou coupé (voir « Intégrations et paiement en ligne ») » | 22 830 (271 de plus) |
| LR23.8 | `emails-audit-fichiers.md`, sous l. 40 (« Les échanges de chaque interface extérieure… »), après la ligne de LR22.7 (quatre espaces) | « - Une notification d'un prestataire de paiement en ligne s'y garde réduite (type, références, montant, état, dates), jamais son corps (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026). » | 27 305 (219 de plus) |
| LR23.9 | `CLAUDE.md`, tableau « Où sont les règles », que le coordinateur écrit : après la ligne « Isolation, suite : lectures permises aux cabinets… », et après la ligne de LR22.8 | « \| Isolation, suite : lectures permises dans l'espace de la société (« Société », téléchargements par période, chiffres clés, charges, crédit de TVA) \| `isolation-espace-de-la-societe.md` \| » ; « \| Intégrations et paiement en ligne : compte chez le prestataire, lien de paiement, notifications, contestations, versements, services extérieurs non acceptés \| `integrations-et-paiement-en-ligne.md` \| » | — |

Aucun fichier ne dépasse 40 000 caractères. `isolation-et-lectures.md` se partage : à 39 433 après l'étude 22, la ligne LR23.3 le porterait à 39 671, sous la limite mais sans place pour la ligne suivante ; la consigne de l'étude veut qu'une ligne nouvelle y fasse partager le fichier. Le partage proposé :
- prend un bloc entier et cohérent, les lectures permises dans l'espace de la société, qui se lisent déjà ensemble ;
- garde chaque mot, dans son ordre ; le fichier nouveau reçoit les mêmes `paths` que `isolation-et-lectures.md`, le titre « Isolation, suite : lectures permises dans l'espace de la société », et l'introduction et le premier point de `isolation-cabinets.md`, « cabinets et liens » devenant « espace de la société » (son début est donné plus bas) ;
- laisse à `isolation-et-lectures.md` 19 107 caractères, de quoi recevoir les renvois des parties 24 à 26.

`outillage.md`, l. 27 et 28, et `ecrans.md`, l. 51, ne changent pas : le client va à la page du prestataire par un lien et le branchement par le parcours du prestataire, sans aucun formulaire vers un autre site ; aucun site ne s'inscrit dans `form-action`. Un fichier nouveau « Intégrations et paiement en ligne » se justifie :
- ses règles touchent la caisse, les paiements, la banque, la comptabilité, la connexion, les journaux et l'isolation à la fois, et `paiements-et-avoirs.md` (36 813 après l'étude 22) ne peut pas recevoir ses 8 954 caractères ;
- ses `paths` le chargent pour le seul code du paiement en ligne et des intégrations ;
- il ne recopie aucune règle existante : il renvoie au paiement, à la caisse, à la comptabilité et aux effacements.

**Texte de LR23.1** (`integrations-et-paiement-en-ligne.md`) :

```markdown
---
paths:
  - "app/Integrations/PaiementEnLigne/**"
  - "app/Domain/PaiementEnLigne/**"
  - "app/Http/Controllers/PaiementEnLigne/**"
  - "tests/Feature/PaiementEnLigne/**"
  - "tests/Browser/PaiementEnLigne/**"
  - "**/*{PaiementEnLigne,LienDePaiement,PassageAuPrestataire,Prestataire,VersementPrestataire,RemboursementSignale,Integration}*"
---
# Intégrations et paiement en ligne

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Rien de ce fichier ne se code avant l'accord de l'éditeur sur le prestataire de paiement en ligne (voir « Outillage ») : d'ici là, ses écrans se dessinent seulement dans la maquette. Les règles du paiement lui-même restent celles de « Paiements et avoirs, demandes répétées », « Paiement en ligne ».

## Décisions de l'éditeur

- Hors des services de paiement : l'argent va du client au compte de l'établissement chez son prestataire, ouvert au nom de sa société ; le client choisit son moyen, saisit ses données, donne son ordre et son consentement sur la page du prestataire, jamais sur une page de PILIQI ; PILIQI n'initie aucun paiement, ne lit aucun compte bancaire, ne voit ni ne garde aucune donnée de carte, ni l'IBAN, ni le mandat du payeur (code monétaire et financier, L. 314-1, III, 7°, L. 521-2) (décision de Claude du 13/12/2026).
- Le compte chez le prestataire :
  - un par établissement, branché par le propriétaire seul, jamais depuis un poste reconnu, la double authentification redemandée, la société validée et son régime de TVA choisi, par le parcours d'autorisation du prestataire ou une clé aux droits restreints ; le cabinet lié et l'expert-comptable déclaré jamais (décision de Claude, option recommandée, 13/12/2026) ;
  - le SIREN du titulaire, lu chez le prestataire, est celui de la société, sinon : « Ce compte n'est pas au nom de [dénomination] : branchez le compte de votre entreprise. » ; l'identifiant chez le prestataire n'est unique que dans la société ;
  - le jeton d'accès, la clé et le secret des notifications se gardent chiffrés, montrés une seule fois à la saisie ; changer le secret garde l'ancien vingt-quatre heures ;
  - états : en attente de vérification chez le prestataire, branché, à reconnecter, en erreur (constaté par une tâche quotidienne), coupé ;
  - « Couper le compte » (propriétaire, double authentification) ferme les liens ouverts et n'ouvre plus aucun passage ; il est coupé d'office à la fermeture et à la cession de l'établissement, à leur date ; les notifications de ses paiements passés se lisent encore quinze mois, puis ses secrets s'effacent (code monétaire et financier, L. 133-24) ;
  - branchement, coupure, changement de secret, création et retrait d'un lien vont au journal d'audit de la société (décision de Claude du 13/12/2026).
- Le lien de paiement :
  - sur une facture émise dont le restant dû est positif, facture d'acompte comprise, jamais sur un devis ni sur le reçu d'acompte d'un devis, par tout compte autorisé à encaisser dans l'établissement, compte branché, société et établissement actifs ; pas avant le huitième jour qui suit un devis signé hors de l'établissement : « Ce devis a été signé hors de l'établissement le JJ/MM : le lien de paiement s'ouvre le JJ/MM (code de la consommation, L. 221-10). » ;
  - un lien ouvert par facture ; « Nouveau lien » retire le précédent ; adresse `/payer/<uuid public>.<secret>`, secret de 32 octets dont seule l'empreinte se garde, comparée en temps constant ; aucune unicité de l'empreinte dans tout le logiciel ; un lien inconnu, faux, retiré ou d'une autre société rend la même page « Lien introuvable » ;
  - il vaut un an et se ferme « Payé » ou « Réglée autrement » dès que la facture est soldée, « Expiré » à son terme, « Retiré » par un geste, « Fermé » à la coupure du compte ;
  - sa page ne montre que le nom et l'adresse de l'établissement, le numéro, la date et l'échéance de la facture, son total et son restant dû, et mène à la page du prestataire par un lien, sans formulaire ; aucune page de PILIQI ne charge rien du prestataire ;
  - il part dans l'e-mail de la facture et de sa relance, case cochée par défaut, et se copie ; un e-mail ne part pas d'une société ou d'un établissement en lecture seule (décision de Claude du 13/12/2026).
- Le passage et la confirmation :
  - au passage, PILIQI relit la facture dans son établissement, fixe le montant au restant dû de ce moment, crée chez le prestataire une page valable une heure, avec les seuls moyens de la règle (pas de prélèvement), et n'envoie que le numéro de la facture, le montant, la devise et le nom de l'établissement ; un paiement au comptoir, un avoir ou le retrait du lien fait expirer les passages ouverts de la facture ;
  - le paiement s'enregistre quand le prestataire confirme que la somme est à la disposition de l'établissement sur son compte chez lui (code de commerce, L. 441-9) ; « en attente », il n'enregistre rien, la facture le dit et aucun autre passage ne s'ouvre ; refusé ou abandonné, rien ne s'enregistre et le lien reste ouvert ;
  - une notification se lit à l'adresse propre du compte, sa signature vérifiée avant toute lecture ; elle se garde réduite (type, références, montant, état, dates), jamais son corps ;
  - un paiement confirmé au-delà du restant dû s'enregistre en entier : l'excédent s'impute sur les autres factures impayées du client dans l'établissement, de la plus ancienne, puis reste à son crédit, et l'« À faire » propose de le rembourser chez le prestataire puis de le noter (décision de Claude, option recommandée, 13/12/2026).
- Après le paiement :
  - une contestation s'enregistre à toute date, par la contre-passation sans vendeur, motif « Paiement en ligne contesté », datée du jour où le prestataire retire la somme ; un litige gagné est un nouveau paiement de la même facture, daté du jour où il rend la somme ;
  - un remboursement signalé par le prestataire n'enregistre rien : il prépare la note du remboursement de l'avoir (mode « Paiement en ligne », date, montant, référence), que fait un compte autorisé ;
  - le versement du prestataire se garde avec ce qu'il porte (paiements, remboursements, contestations, frais) et se propose à l'affectation de l'opération de banque de même montant : `5118` pour les paiements, les remboursements et les contestations, les frais vers la charge du prestataire, ou `4711` avec le motif « Frais du prestataire, facture attendue » ;
  - le lien ne propose jamais de frais de paiement, de pénalité ni d'indemnité forfaitaire : ils se facturent par une vente ordinaire (code monétaire et financier, L. 112-12) (décision de Claude du 13/12/2026).
- Société suspendue, résiliée ou révoquée : le lien n'accepte plus aucun paiement (« Le paiement en ligne de cette facture est indisponible. Contactez [nom de l'établissement]. ») ; les notifications des passages déjà ouverts, des contestations et des remboursements s'enregistrent ; à la levée, les liens rouvrent s'ils n'ont pas expiré (décision de Claude, option recommandée, 13/12/2026).
- Le prestataire, choisi par la société sous son propre contrat, n'est pas un sous-traitant de PILIQI ; la politique de confidentialité le dit (décision de Claude du 13/12/2026).
- Les services extérieurs de « Outillage » (agrégateur bancaire, signature électronique, lecture des pièces, réception d'e-mails, authentification unique, autres plateformes agréées, connecteurs d'outils comptables) restent hors de PILIQI tant que l'éditeur ne les a pas acceptés, un par un, simulés seulement dans la maquette (voir « Outillage ») ; aucun écran de PILIQI ne les annonce, ni « bientôt », ni bouton grisé (décision de Claude du 13/12/2026).

## Lectures permises hors portée

- La page publique d'un lien de paiement, avant toute portée : la ligne du lien que désigne l'uuid public qu'il porte, son secret comparé à l'empreinte, puis la seule facture désignée et ce que la page en montre ; tout refus rend la même page.
- La réception des notifications d'un prestataire, à l'adresse propre de chaque compte : la ligne de ce compte (société, établissement, secrets, état), la signature vérifiée par son seul secret avant toute autre lecture, puis le travail depuis le contexte de son établissement ; un objet nommé qui n'est pas de cet établissement est ignoré, sans réponse qui le dise.
- Le passage à la page du prestataire : la facture du lien et son restant dû, relus dans l'établissement du lien.
- Les tâches planifiées (liens qui expirent, état des comptes, fin de la lecture des notifications d'un compte coupé), qui lisent dans tout le logiciel l'identifiant, la société et l'établissement des lignes dues, puis travaillent depuis le contexte de chaque société, filtrées par elle.
- Pour l'éditeur, dans sa procédure d'une violation de données, les comptes de paiement en ligne de la seule société touchée (identifiant, état), pour en faire changer les secrets.
```

**Texte de LR23.2** (`paiements-et-avoirs.md`, après l. 38, dans « Paiement en ligne ») :

```markdown
    - Le compte de l'établissement chez son prestataire, le lien et sa page, le passage, l'attente, le refus, le trop-perçu, la contestation tardive, le remboursement signalé et le versement : voir « Intégrations et paiement en ligne » (décision de Claude du 13/12/2026).
```

**Texte de LR23.3** (`isolation-et-lectures.md`, après la ligne de LR22.2, au même niveau) :

```markdown
  - Paiement en ligne (page publique d'un lien, notifications d'un prestataire, passage à sa page, tâches planifiées, procédure d'une violation) : voir `integrations-et-paiement-en-ligne.md`, dont chaque lecture fait partie de celles-ci.
```

**Texte de LR23.4** (`isolation-et-lectures.md`, à la place des l. 64 à 112, de « - Société : » à la dernière ligne des déclarations du crédit de TVA, qui partent sans un mot changé dans le fichier nouveau) :

```markdown
  - Espace de la société (« Société », téléchargement des documents par période, chiffres clés et graphiques du tableau de bord, charges, déclarations du crédit de TVA) : voir `isolation-espace-de-la-societe.md`, dont chaque lecture fait partie de celles-ci.
```

**Début du fichier nouveau `isolation-espace-de-la-societe.md`** (les `paths` de `isolation-et-lectures.md`, recopiés ; puis, sous le dernier point, les l. 64 à 112 de `isolation-et-lectures.md`, recopiées telles quelles, ce qui fait 21 971 caractères) :

```markdown
---
paths:
  - "app/Domain/Tenancy/**"
  - "app/Domain/Authorization/**"
  - "app/Filament/Societe/**"
  - "app/Filament/Cabinet/**"
  - "app/Filament/EspaceDeLaSociete.php"
  - "app/Console/**"
  - "app/Jobs/**"
  - "tests/Feature/Tenancy/**"
  - "tests/AuditIntegriteSql/**"
  - "**/*{Scope,Isolation,Portee,Graphique,TableauDeBord}*"
  - "**/*{Scope,Isolation,Portee,Graphique,TableauDeBord}*/**"
---
# Isolation, suite : lectures permises dans l'espace de la société

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Ce fichier est la partie « espace de la société » des lectures permises hors portée de « Isolation des sociétés et des établissements, lectures permises hors portée », mise à part le 13/12/2026 pour la taille ; ses lectures sont de ces seules lectures permises, et les deux se lisent ensemble.

## Décisions de l'éditeur

- Lectures permises hors de l'établissement ou de la société courants (suite de « Isolation des sociétés et des établissements, lectures permises hors portée »), dans l'espace de la société :
```

**Texte de LR23.5** (`comptabilite.md`, l. 91), les mots :

```markdown
, une charge ou une CA3
```

deviennent :

```markdown
, une charge, une CA3 ou un versement du prestataire de paiement en ligne (voir « Intégrations et paiement en ligne »)
```

**Texte de LR23.6** (`caisse-et-clotures.md`, sous « Seules s'effacent », après la ligne de LR22.3) :

```markdown
      - les notifications d'un prestataire de paiement en ligne qui n'ont fait ni changé aucun paiement, un an après leur réception, et les secrets d'un compte de paiement en ligne coupé, quinze mois après sa coupure (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026) ;
```

**Texte de LR23.7** (`connexion-et-securite.md`). L. 32, les mots :

```markdown
ou produire son FEC
```

deviennent :

```markdown
ou produire son FEC, et pour brancher, couper ou changer le secret du compte de paiement en ligne d'un établissement (voir « Intégrations et paiement en ligne »)
```

L. 43, après les mots de LR22.5 « quand un jeton de l'API est créé à son nom (voir « API et webhooks ») », ajouter (une espace devant) :

```markdown
et, pour le propriétaire, quand un compte de paiement en ligne est branché ou coupé (voir « Intégrations et paiement en ligne »)
```

**Texte de LR23.8** (`emails-audit-fichiers.md`, sous l. 40, après la ligne de LR22.7) :

```markdown
    - Une notification d'un prestataire de paiement en ligne s'y garde réduite (type, références, montant, état, dates), jamais son corps (voir « Intégrations et paiement en ligne ») (décision de Claude du 13/12/2026).
```

## 7. Contradictions

| Repère | Entre | Ce qui se contredit | Ce que propose l'étude |
|---|---|---|---|
| C23.1 | `outillage.md`, l. 27 et 28, et la feuille de route, étape 11 (« Couche d'intégrations externes (paiement en ligne, outils comptables) »), avec `cahier/5`, L82 | La règle soumet à l'éditeur, avant le code, tout service payant ou qui reçoit des données de PILIQI, dont le prestataire de paiement en ligne et chaque service de la liste de la l. 28 ; la feuille de route met l'étape au plan comme une étape à coder | La règle prime : l'étape 11 attend Q23.1 (prestataire) et, pour les outils comptables, Q23.12, qui restent ouvertes ; les images se dessinent maintenant (option a), le code après l'accord ; L82 le dit déjà dans son « Entrée » |
| C23.2 | Plan, `liens_paiement` (unicité de `empreinte_du_lien_de_paiement` dans tout le logiciel), et le protocole, point 2 | Une unicité de plus dans tout le logiciel, hors de la liste fermée du protocole, que les numéros 1 à 9 ne changent jamais | Un uuid public dans le lien désigne sa ligne ; le secret se compare à son empreinte ; aucune unicité nouvelle (M23.43, LR23.1), comme C22.2. `liens_des_devis` (unicité de `jeton_hache` dans tout le logiciel) a le même défaut : à signaler au coordinateur, hors de cette partie |
| C23.3 | La consigne de l'étude (« une facture ou un devis en ligne (carte, prélèvement SEPA, virement) » ; « lien de paiement sur une facture, un acompte ou un devis accepté ») et `paiements-et-avoirs.md`, l. 33 et 36 | La règle n'ouvre le lien qu'à une facture émise, le devis se transformant d'abord en facture ; le plan dit de même ; elle ne nomme pas le prélèvement SEPA | La règle prime : une facture émise, dont une facture d'acompte émise ; jamais un devis ni un reçu d'acompte (D2) ; le prélèvement attend Q23.4 (option a : non) |
| C23.4 | Plan, `liens_paiement.montant` (« reste dû de la facture à la création du lien ») et le contrôle `paiements_en_ligne_montant_du_lien`, et `paiements-et-avoirs.md`, l. 33 (« le restant dû ») | Un paiement au comptoir ou un avoir après la création du lien rend son montant faux, et le contrôle refuserait alors le paiement confirmé chez le prestataire | Le montant se fixe au passage à la page du prestataire, pour une heure ; ce qui dépasse suit Q23.2 (D2, M23.43) |
| C23.5 | Plan, module 23 (« rien n'est jamais remboursé », action `paiement_en_ligne.contester`), PE1 de la branche (`cahier/4`, l. 2181 et 2189) et R17 du `cahier/4` courant, et la décision de l'éditeur du 12/12/2026 (`paiements-et-avoirs.md`, l. 58 et 59) | Le plan et le cahier interdisent tout remboursement ; la décision du 12/12/2026 laisse le vendeur rembourser un avoir dans le mode qu'il choisit, PILIQI notant le remboursement sans opération de banque | La décision du 12/12/2026 prime : l'établissement rembourse chez son prestataire, puis le note ; PILIQI ne rembourse rien lui-même (D3, complément de R17) |
| C23.6 | `cahier/1`, ENF-08 (« SSO SAML ou OpenID Connect en option »), et `connexion-et-securite.md`, l. 32 (« Pas de SSO tant que l'éditeur ne le demande pas ») | Le cahier offre le SSO ; la règle l'écarte | La règle prime ; Q23.10 reste ouverte (option a : aucun SSO) |
| C23.7 | `cahier/1`, § 30, l. 1324 (« Banques · EBICS, API DSP2 par un agrégateur agréé ») et EF-M05-01, et `comptabilite.md`, l. 90 (la banque entre par l'import de ses relevés, sans service extérieur) | Le cahier veut une connexion bancaire ; la règle n'en veut aucune | La règle prime, comme C16.6 de l'étude 16 ; Q23.6 reste ouverte (option a : aucun agrégateur) |
| C23.8 | Plan, `paiements_en_ligne` (une ligne par paiement, statut « confirme » par défaut, ou « conteste »), et `paiements-et-avoirs.md`, l. 35 (« dès que le prestataire le confirme ») | Un paiement en attente, refusé ou abandonné n'a pas de place ; un virement « depuis sa banque » peut rester en attente des jours | Une ligne par passage à la page du prestataire, de statut ouvert, en attente, reçu, refusé, abandonné ou contesté ; seul « reçu » enregistre un paiement (D2, M23.43) |
| C23.9 | `emails-audit-fichiers.md`, l. 40 (le journal de chaque interface garde « date, contenu envoyé, réponse »), et D5 | Le corps d'une notification du prestataire peut porter des données du payeur (nom, adresse, quatre derniers chiffres, pays de la carte) que PILIQI n'a pas à garder | La notification se garde réduite (type, références, montant, état, dates), jamais son corps (LR23.8) |

Le service simulé du plan (`Services.paiement.payer(lien, carte)`, cartes d'essai `4242 4242 4242 4242` et `4000 0000 0000 0002`, plan, l. 595) ne contredit rien s'il reste dans la maquette : la page où se tape la carte d'essai se dessine comme la page du « Prestataire de paiement (fictif) », jamais comme une page de PILIQI (D1, D5).

## 8. Sources lues

Toutes lues le 13/12/2026. Ce qui n'est lu qu'en résumé est dit. Légifrance a refusé chaque demande (403) : les codes français sont lus dans des copies du fonds LEGI, datées.

| Repère | Source | Ce qui en est lu |
|---|---|---|
| [S1] | Directive (UE) 2015/2366 (DSP2), JO L 337 du 23/12/2015, texte d'EUR-Lex | Art. 3, b et j ; art. 4, 15 et 16 ; art. 62, § 3 et 4 ; art. 71, 76, 77 et 97, lus |
| [S2] | Code monétaire et financier, copie du fonds LEGI (codes.droit.org), à jour au 20/11/2026 | Art. L. 112-12, L. 133-4 (f), L. 133-6, L. 133-24, L. 133-25, L. 133-25-1, L. 133-44, L. 314-1 (II et III), L. 521-1, L. 521-2, L. 521-3 et L. 572-5, lus en entier |
| [S3] | Règlement (UE) n° 260/2012 (SEPA), texte d'EUR-Lex | Art. 5, § 3, a, ii ; art. 9 ; annexe, exigences du prélèvement (référence unique du mandat, date de signature, identifiant du créancier), lus |
| [S4] | ACPR, Forum Fintech du 09/10/2025, atelier « Services de paiement », PDF d'acpr.banque-france.fr | Diapositives 5 (recevoir ce qui vous est dû), 7 (acquisition), 9 (initiation et information sur les comptes), 13 (critères de l'agent) et 14 (exemptions), lues |
| [S5] | ACPR, « Agent de PSP et PSP : qui fait quoi ? », page mise à jour le 24/04/2026 | Lue |
| [S6] | Code de commerce, copie du fonds LEGI, à jour au 29/11/2026 | Art. L. 441-9 (I), L. 441-10 (II) et D. 441-5, lus |
| [S7] | BOI-TVA-BASE-20-20, version du 07/11/2018, bofip.impots.gouv.fr | § 30 (espèces), 40 (chèque), 50 (virement), 60, 70, 80 et 140 (mandataire), lus ; aucun paragraphe ne traite la carte ni le paiement en ligne |
| [S8] | CNIL, délibération n° 2018-303 du 06/09/2018 (recommandation sur les cartes de paiement), PDF de cnil.fr | Art. 3, 4 (dont 4.2, durées) et 6, lus |
| [S9] | Règlement sur les services de paiement et troisième directive (DSP3) | Lus en résumé seulement : accord provisoire du 27/11/2025 ; leur adoption et leur publication au JO non vérifiées (page du Parlement vide, site du Conseil refusé) ; rien ne s'appuie sur eux |
| [S10] | Code civil, copie du fonds LEGI de l'étude 7, à jour au 29/07/2026 | Art. 1366 et 1367, lus |
| [S11] | Règlement (UE) n° 910/2014 (eIDAS), modifié par le règlement (UE) 2024/1183 | Non lu : EUR-Lex n'a rendu qu'une page vide ; cité à travers des résumés de l'ANSSI et d'economie.gouv.fr (présomption de fiabilité de la signature qualifiée) |
| [S12] | PCI DSS v4.0.1, questionnaire SAQ A, révision de janvier 2025 | Lu en résumé, par des tiers : exigences 6.4.3, 11.6.1 et 12.3.1 retirées, critère d'éligibilité nouveau sur les scripts de la page du marchand, en vigueur le 31/03/2025 ; le texte du PCI SSC non lu |
| [S13] | Banque de France et Conseil européen des paiements, identifiant créancier SEPA (ICS) et référence unique du mandat (RUM) | Lus en résumé : l'ICS s'obtient de la Banque de France par la banque du créancier ; la RUM, choisie par le créancier, compte 35 caractères au plus |
| [S14] | Règlement (UE) 2016/679 (RGPD), texte d'EUR-Lex (copie de l'étude 20) | Art. 4, 7, 8 et 9 ; art. 28, § 1 et 2, lus |

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 23 · Intégrations et paiement en ligne ». Mêmes conventions que les parties 2 à 22 : **Page**, **Phrase**, **Source**, **Vient de**. Les crochets sont ce que l'éditeur remplit. Tout ce qui suit attend Q23.1 : rien ne se publie avant l'accord, et le nom du prestataire se met à sa place.

### 9.1 Politique de confidentialité

**PC23.1 · Le paiement en ligne des factures**
- Page : politique de confidentialité, partie « Les données que nous traitons pour les entreprises » (PC21.2).
- Phrase : « Quand le client d'une entreprise paie une facture en ligne, il paie sur la page du prestataire de paiement de cette entreprise. PILIQI ne voit ni ne garde son numéro de carte, ni l'IBAN de son compte : il reçoit seulement du prestataire l'état du paiement, son montant, ses dates et ses références. »
- Source : CNIL, délibération n° 2018-303, art. 3 et 4 [S8].
- Vient de : D1, D5.

**PC23.2 · Le prestataire de paiement**
- Page : politique de confidentialité, « Nos sous-traitants et les services de vos entreprises ».
- Phrase : « Le prestataire de paiement en ligne est choisi par l'entreprise, qui a son propre contrat avec lui. Il traite les données du paiement pour ses propres obligations : il n'est pas un sous-traitant de PILIQI, et sa propre politique de confidentialité s'applique sur sa page. »
- Source : RGPD, art. 4, 7 et 8, et art. 28 [S14] ; CNIL, délibération n° 2018-303, art. 6 [S8].
- Vient de : D5.

**PC23.3 · Les notifications du prestataire**
- Page : politique de confidentialité, « Durées de conservation ».
- Phrase : « Les notifications du prestataire qui ont fait ou changé un paiement sont gardées dix ans avec les pièces de la vente, réduites à leur type, leurs références, leur montant, leur état et leurs dates ; les autres sont effacées au bout d'un an. »
- Source : `caisse-et-clotures.md` (conservation de dix ans) ; CMF, L. 133-24 [S2].
- Vient de : D5, LR23.6, LR23.8.

**PC23.4 · L'alerte d'un compte branché ou coupé**
- Page : politique de confidentialité, « Sécurité de votre compte ».
- Phrase : « Quand un compte de paiement en ligne est branché ou coupé pour l'un de vos établissements, nous prévenons le propriétaire par e-mail. »
- Source : `connexion-et-securite.md` (alertes de sécurité).
- Vient de : D6, EM23.3.

### 9.2 Conditions générales : partie « Paiement en ligne »

**CG23.1 · Le rôle de PILIQI** : « PILIQI n'encaisse rien pour vous. Vos clients paient sur la page de votre prestataire de paiement, sur le compte que votre entreprise a chez lui. PILIQI crée le lien, montre la facture et note le paiement que le prestataire confirme. » Source : CMF, L. 314-1, III, 7°, et L. 521-2 [S2] ; [S4], diapositive 5. Vient de : D1.

**CG23.2 · Votre contrat avec le prestataire** : « Votre entreprise ouvre son compte chez [prestataire], en accepte les conditions et en paie les frais. PILIQI ne prend aucune commission sur vos paiements. » Source : `paiements-et-avoirs.md`, l. 37. Vient de : D1, D4.

**CG23.3 · Aucuns frais pour votre client** : « Aucuns frais ne s'ajoutent au montant que paie votre client en ligne. » Source : CMF, L. 112-12 [S2]. Vient de : D4.

**CG23.4 · Quand une facture est payée** : « Un paiement en ligne s'enregistre quand le prestataire le confirme. Tant qu'il est en attente, la facture reste due. » Source : Code de commerce, L. 441-9, I [S6]. Vient de : D2.

**CG23.5 · Contestations et remboursements** : « Si la banque de votre client conteste un paiement, PILIQI le contre-passe et la facture redevient due ; vous répondez à la contestation chez votre prestataire. Un remboursement se fait chez votre prestataire, puis se note dans PILIQI : PILIQI ne rembourse rien lui-même. » Source : CMF, L. 133-24 [S2] ; décision de l'éditeur du 12/12/2026. Vient de : D3.

**CG23.6 · Brancher et couper** : « Seul le propriétaire branche ou coupe le compte de paiement en ligne d'un établissement, avec sa double authentification. Le compte doit être au nom de votre entreprise. À la fermeture d'un établissement ou à la cession de la société, il est coupé. » Source : `societe-et-etablissements.md`. Vient de : D6.

**CG23.7 · Suspension** : « Tant que votre société est suspendue, vos liens de paiement n'acceptent plus de paiement. » Source : `societe-et-etablissements.md` (suspension). Vient de : Q23.3, option a.

### 9.3 Mentions légales et cookies

- **CT23.1** : aucun témoin nouveau. La page publique du lien (N23.3) et les pages de retour (N23.4) n'en posent aucun et ne chargent rien d'un autre site ; la page du prestataire pose les siens, sous sa responsabilité.
- Mentions légales : rien de nouveau.

## 10. Pour les pages de présentation du site public

À écrire, dans `cahier/9-site-public/pages-de-presentation.md`, sous « Partie 23 », une page « Intégrations et paiement en ligne », une fois Q23.1 acceptée :
- « Vos clients paient vos factures en ligne, par carte, depuis leur banque ou par PayPal, d'un simple lien reçu avec la facture ou la relance. » (D2).
- « L'argent va directement sur le compte de votre établissement chez [prestataire] : PILIQI ne le touche jamais et ne prend rien dessus. » (D1, D4).
- « La facture se solde toute seule dès que [prestataire] confirme le paiement, et la clôture du jour le montre. » (D2 ; `caisse-et-clotures.md`, l. 56).
- « Une contestation de la banque de votre client ? Vous êtes prévenu, et la facture redevient due. » (D3).
- « Le versement de [prestataire] se rapproche, dans votre banque, des paiements qu'il solde, frais compris. » (D4).
- « Aucuns frais ne s'ajoutent pour votre client. » (D4).
- « Vos relevés bancaires s'importent en un fichier ; vos factures électroniques passent par SUPER PDP. » (Q23.6 et Q23.11, option a).

À ne pas écrire :
- « PILIQI encaisse pour vous », « paiement sécurisé par PILIQI », « solution de paiement PILIQI », ou toute phrase qui présente PILIQI comme celui qui reçoit l'argent ou comme agréé ;
- le nom d'un prestataire avant l'accord de Q23.1 ;
- « certifié PCI DSS », « conforme DSP2 », « sécurité garantie » ;
- « prélèvement SEPA » tant que Q23.4 a vaut ;
- « l'argent arrive tout de suite » ou « paiement instantané » : le versement à la banque suit le calendrier du prestataire ;
- « synchronisation bancaire », « signature électronique qualifiée », « lecture automatique des factures », « connexion unique (SSO) », « connecteurs » vers des outils comptables, ni « bientôt » pour l'un d'eux, tant que l'éditeur ne les a pas acceptés (Q23.6 à Q23.12).
