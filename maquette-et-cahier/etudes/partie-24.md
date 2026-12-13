# Étude de complétude · Partie 24 · Abonnements et facturation des sociétés par l'éditeur

Faite le 13/12/2026, sans rien modifier, sur :
- la maquette de la branche `claude/sauvegarde-maquette-cahier`, commencée au commit 0590387b (« Étude de la partie 23 ») ; pendant l'étude est arrivé le commit f0e6edb0 (« Partie 20 bis », images de la partie 20) : il ne touche aucun écran ni aucun texte cité ici ;
- les règles du dépôt au commit f4cfcdd2 (parties 2 à 21 installées). Pendant l'étude est arrivé le commit 32bc84a4, qui installe les règles de la partie 22 (fichier nouveau `api-et-webhooks.md`) :
  - il ne change aucune décision de cette étude ;
  - il décale quelques lignes citées : `comptes-et-equipe.md` après la l. 52 et après la l. 79 (+1 chacune), `donnees-personnelles.md` après la l. 40 (+1), `caisse-et-clotures.md` après la l. 29 (+1), `emails-audit-fichiers.md` après la l. 40 (+1), `connexion-et-securite.md` après les l. 40, 44, 50 et 51 (+1 chacune), `isolation-et-lectures.md` après la l. 113 (+1) ; les numéros cités sont ceux de 32bc84a4, vérifiés sur chaque ancre citée ;
  - les tailles de la section 6 sont mesurées à 32bc84a4.
- Les lignes de l'étude 23 ne sont pas encore écrites : son étude fait foi là où les règles se taisent (option a de ses questions), sauf Q23.1 et Q23.6 à Q23.12, ouvertes ; Q22.1 reste ouverte. Q16.1, Q16.2, Q17.7, Q18.2, Q18.4 et C19.12 restent ouvertes : rien n'est bâti ici sur leur option a.

Le plan à 26 modules (module 24, « Abonnements et facturation des sociétés par l'éditeur », phase 3.11, lot L83, étape 12 de la feuille de route) est lu sur la branche `claude/sauvegarde-modules-etapes` (commit 4b7c5f4d), qui seule le porte, l. 3607 à 3684. C'est le cas aussi :
- de ses sept tables `plans_abonnement`, `periodes_abonnement`, `series_factures_editeur`, `factures_editeur`, `lignes_facture_editeur`, `paiements_factures_editeur`, `suspensions_societe`, décrites au `cahier/2` de la branche et absentes du `cahier/2` courant ;
- de ses questions QE1 (plans et prix), QE2 (le cabinet qui paie pour un client), QE6 (le prestataire des prélèvements) et QE13 (la plateforme agréée de l'éditeur), l. 3890 à 3900 ;
- de AB1 (« Les factures de l'éditeur »), au `cahier/4` de la branche (l. 2206 à 2262), absent du `cahier/4` courant.

Le `cahier/2` courant n'a aucune table de l'abonnement. Il a déjà, pour cette partie : `periodes_activite` (début et fin de chaque période d'un établissement, motif de fin, cession), `societes` et `etablissements` (territoire, état), `charges` (type `abonnements_logiciels`) et les tables de la facture reçue de la partie 9.

Lu pour l'étude :

- `CLAUDE.md` ; `.claude/feuille-de-route.md` (étapes 12 et 13, l. 27 et 28).
- Les règles :
  - en entier : `societe-et-etablissements.md`, `donnees-personnelles.md`, `outillage.md`, `nouveau-piliqi.md`, `demonstration.md`, `inscription-et-verification.md` ;
  - par passages : `cabinets.md` (l. 15 à 119), `comptes-et-equipe.md` (l. 20 à 26, 32 à 65, 91 à 100), `connexion-et-securite.md` (l. 15 à 44), `facture-electronique.md` (l. 14 à 70, 79, 114, 119), `territoires-et-ventes-hors-de-france.md` (l. 17 à 19, 62 à 68), `documents-de-vente.md` (l. 31, 40 à 50, 75 à 100), `paiements-et-avoirs.md` (l. 23, 58, 70 à 72, 88 à 101), `charges-et-tva.md` (l. 14, 21, 40), `isolation-et-lectures.md` (l. 17, 58, 63, 89 à 96, 113, 119), `caisse-et-clotures.md` (l. 115, « Seules s'effacent »), `tableau-de-bord.md` (l. 31 à 46), `ecrans.md` (l. 10 à 67), `organisation-du-travail.md` (l. 20, 30, 39 à 42, 53).
- `cahier/1` : l. 536, 549 et 1025 (le mot « abonnement » n'y désigne que des écritures répétées et les honoraires d'un cabinet) ; aucune exigence sur l'abonnement de PILIQI.
- `cahier/2` : `0-index.md`, `periodes_activite.md` ; sur la branche, `plans_abonnement.md`, `periodes_abonnement.md`, `factures_editeur.md`.
- `cahier/4` : S11 (l. 144 à 175, départ d'une société et pièces que PILIQI garde) ; l. 7164 (coût du partenaire EDI « à inclure dans l'abonnement ») ; l. 9237 (registre de l'éditeur) ; AB1 et AD1 de la branche.
- `cahier/5` : L83 (l. 2490 à 2501), l. 167, 2244, 2512, 2527 et la table 5.9 (l. 3249).
- `cahier/9-site-public` : `idees-des-pages.md` (§ 8, idées 110 à 119), `pages-legales.md` (ML1 à ML6, CG1 à CG13), `etude-des-sites-gestion.md` (R1, R11, R14, l. 182, 592, 620), `etude-des-sites-caisse-et-metiers.md` (l. 36, 339, 445, Q6, R6, R25).
- `PARTIES-ET-ECRANS.md` : l. 32 et l. 452 (la partie 24 n'a aucun écran rangé).
- Les études :
  - 23 en entier, comme modèle ; 22 (l. 1 à 200, Q22.4) ; 21 (l. 1 à 265, D9, N21.8, N21.9, N21.10, CG21.1, IL21.4) ;
  - 2 (A18, l. 1297, 1450 à 1462, 1697 : suspension et résiliation) ; 9 (N9.5, M9.7, M9.40) ; 13 (l. 73 à 89, 123 à 126, 156 : invitations) ; 7, 10, 13 et 16 par leurs passages sur l'abonnement (grep).
- Les notes de pilotage (`origin/claude/pilotage-reprise`) : T74 du registre (« Abonnements : plans, prix, cabinets et clients invités », ouvert) ; décision S8 (« L'abonnement d'un magasin s'arrête quand il ferme et reprend quand il rouvre ») ; T100.4 (le coût du courrier recommandé, environ 8,60 €, « à compter dans les abonnements ») ; T56 (« les conditions générales diront que l'utilisateur répond de ses mentions »).
- Le code existant (`/home/user/piliqiediteur`, commit 32bc84a4) :
  - `database/migrations/2026_10_02_100004_create_periodes_activite_table.php` : « l'abonnement d'un magasin ne court que sur elles » ; périodes en instants (`debut`, `fin`), jamais rouvertes ni effacées ;
  - les événements `SocieteValidee`, `MagasinOuvert`, `MagasinFerme`, `MagasinRouvert` et les actions `ValiderLaSocieteAction`, `FermerMagasinAction`, `RouvrirMagasinAction`, `RevoquerSocieteAction`, dont les commentaires renvoient à l'étape 12 ;
  - `app/Domain/Charges/Enums/TypeDeCharge.php` : `AbonnementsEtLogiciels` (« Abonnements et logiciels ») ;
  - aucune table, route, action ni test d'abonnement, de facture de l'éditeur ou de moyen de paiement.
- Le code de la maquette (`maquette/demo/*.js`) : aucun abonnement, aucune facture de l'éditeur, aucun moyen de paiement ; seulement le type de charge `abonnements_logiciels` (`app-fin.js`, l. 183 à 195, compte `651100`), et les statuts « suspendu » des comptes (`app-m1.js`, `app-cabr2.js`).
- Les images :
  - vues : `en-cours/images-module-2/S1-societe-suspendue-clair-1280.webp`, `en-cours/images-module-2/S2-societe-resiliee-clair-1280.webp`, `en-cours/images-module-2/V3-verification-valide-clair-1280.webp`, `en-cours/images-module-09/N9.5-a-attribuer-clair-1280.webp`, `modeles/ecrans/societe/105-etablissements.webp`, `modeles/ecrans/cabinet/213-clients.webp` ;
  - par leur LISEZMOI seulement : S1, S2, T1 à T9 du module 2 (`en-cours/images-module-2/LISEZMOI.md`, l. 15, 166 à 173, 543 à 562, 711 à 738) ;
  - non ouvertes, citées seulement comme image « Tel qu'il est » : `en-cours/images-module-2/V1-premieres-etapes-clair-1280.webp`, `en-cours/images-module-2b/N11-conditions-generales-clair-1280.webp`, `en-cours/images-module-2b/C6-conditions-changent-clair-1280.webp`, `en-cours/images-module-1/A-etablissements-clair-1280.png`, `en-cours/images-module-1/A-creation-clair-1280.png`, `modeles/ecrans/societe/075-bonjour-j-morel.webp`, `modeles/ecrans/societe/102-journal-d-audit.webp`, `modeles/ecrans/cabinet/209-cabinet-exemple.webp`.
- Les textes de droit de la section 8, lus le 13/12/2026, chacun avec ce qui n'en est lu qu'en résumé ; les prix de trois logiciels comparables, lus le même jour sur leur site.

Décisions de l'éditeur appliquées :

- Écrans :
  - les écrans de la société et des établissements tirés de la maquette unique se gardent tels quels, complétés seulement de ce qu'une règle exige, à leur style, sans rien retirer ni changer d'autre (13/12/2026) ;
  - les écrans de l'espace du cabinet se modernisent (10/12/2026, confirmée le 13/12/2026) ;
  - les écrans nouveaux se dessinent au style nouveau de `ecrans.md` (09/12/2026) ; chaque image est acceptée sauf refus de l'éditeur (13/12/2026) ;
  - un écran existant complété donne son image « Tel qu'il est » et la liste précise de ce qui change (13/12/2026) ;
  - les pages du site public se proposent en idées numérotées, acceptées une à une (09/12/2026) : la page « Abonnements » est en section 10, sans rien décider.
- PILIQI ne fait aucune opération de banque pour les sociétés (12/12/2026). L'éditeur, lui, encaisse ses propres abonnements : il est le créancier de ses factures, comme toute entreprise ; ce n'est pas un service de paiement rendu à autrui (D4).
- Une facture émise ne change plus jamais et se corrige par un avoir ; rien ne se supprime (12/12/2026). Cela vaut aussi pour les factures de l'éditeur.
- Lecture seule d'une société suspendue, résiliée ou révoquée, et obligations qui survivent (10/12/2026, `societe-et-etablissements.md`, l. 18 à 21).
- L'abonnement d'un établissement s'arrête à sa fermeture et reprend à sa réouverture (décision S8 des notes de pilotage ; feuille de route, étape 12) ; une société non validée n'est jamais facturée.
- Chaque service extérieur de `outillage.md`, l. 28, se soumet à l'éditeur, un par un, avant le code ; un service payant ou qui reçoit des données de PILIQI aussi (l. 27). Le prestataire qui encaisse les abonnements et la plateforme agréée de l'éditeur en sont : leurs questions restent ouvertes pour le code ; leur option a ne vaut que pour les images (13/12/2026). Les prix sont une décision commerciale de l'éditeur : leur question reste ouverte de même.
- Le cabinet lié et l'expert-comptable déclaré ont les mêmes droits ; seule la place change (12/12/2026). La section 2.1 le dit geste par geste.
- On dit « établissement », jamais « magasin » (07/12/2026).
- L'isolation des sociétés et des établissements est stricte : l'abonnement, les factures de l'éditeur et le moyen de paiement sont de la société ; aucun écran d'un établissement n'en montre rien ; chaque ligne se désigne par son uuid.
- L'éditeur n'a jamais à répondre : chaque question porte une option a recommandée, la plus sûre, qui s'applique sans réponse ; elle ne remplace jamais une décision écrite (13/12/2026).

Repères utilisés :

- M24.1 à M24.44 : manques.
- D1 à D7 : décisions de droit de cette étude, à numéroter dans `cahier/4` par le coordinateur.
- Q24.1 à Q24.13 : questions à l'éditeur.
- Écrans :
  - E24.1 à E24.11 : écrans existants de la société, des établissements, du site public ou d'une étude acceptée, complétés ;
  - R24.1 et R24.2 : écrans du cabinet, à moderniser ;
  - N24.1 à N24.9 : écrans nouveaux ;
  - F24.1 à F24.3 : défauts ;
  - EM24.1 à EM24.12 : e-mails.
- IL24.1 à IL24.6 : lignes d'isolation à écrire ; LR24.1 à LR24.10 : lignes de règle à écrire.
- C24.1 à C24.10 : contradictions.
- [S1] à [S16] : sources (section 8).
- PC24.1 et PC24.2, CG24.1 à CG24.10, ML24.1, CT24.1 : phrases pour les pages légales (section 9) ; A24.1 à A24.12 : idées pour la page « Abonnements » (section 10).
- Repères d'autres textes : « cahier/4 · S11 » est une entrée existante ; « D9 de l'étude de la partie 21 » est un repère d'une autre étude ; « QE1 du plan » et « AB1 du plan » sont de la branche, absents du `cahier/4` courant ; « idée 114 » est un numéro de `cahier/9-site-public/idees-des-pages.md`.

Vocabulaire :

- L'« abonnement » est le contrat entre l'éditeur et une société : une seule ligne en cours par société, avec sa formule, son moyen de paiement et son état.
- Un « établissement compté » est un établissement de la société qui a été dans une période d'activité (`periodes_activite`) au moins un moment d'un jour donné ; un « jour compté » est un tel jour. La facture d'un mois compte, pour chaque établissement, ses jours comptés de ce mois.
- Une « facture de PILIQI » est une facture que l'éditeur émet à une société pour son abonnement ; l'« avoir de PILIQI » la corrige. Elles ne se confondent jamais avec les documents de vente de la société.
- Le « prestataire d'encaissement » est l'établissement de paiement agréé chez qui l'éditeur, créancier, prélève ou débite la carte des sociétés ; il ne se confond pas avec le prestataire de paiement en ligne d'un établissement (partie 23).
- Le « moyen de paiement » est le mandat de prélèvement SEPA ou la carte qu'une société a donnés au prestataire d'encaissement, sur la page de celui-ci ; PILIQI n'en garde que des références.
- « Suspendue pour impayé » est la suspension que PILIQI pose seul, au terme des relances ; « suspendue par l'éditeur » est celle que l'éditeur décide (partie 25). Leurs effets sont les mêmes (`societe-et-etablissements.md`, l. 18 à 21) ; seuls leur bandeau et leur levée diffèrent.

Ce que couvre la partie 24, et où c'est défini :

| Sujet | Définition lue | Ce qu'elle en dit |
|---|---|---|
| Objet | Feuille de route, étape 12 (l. 27) ; plan, module 24, l. 3607 à 3620 | Plans, limites, fonctionnalités par plan, facturation des sociétés par l'éditeur ; abonnement d'un cabinet et facturation des clients qu'il invite ; abonnement d'un établissement arrêté à sa fermeture, repris à sa réouverture ; société non validée et société sans établissement, « hors un cabinet », jamais facturées ; suspension, résiliation, réactivation au niveau de la société ; page publique des abonnements |
| Établissements comptés | `societe-et-etablissements.md`, l. 53 ; `cabinets.md`, l. 119 | « L'abonnement (étape 12) compte les établissements de toute société, cabinet d'expertise comptable compris » ; l'abonnement d'un cabinet et la facturation de ses clients « se décident à l'étape 12 » |
| Périodes d'activité | `societe-et-etablissements.md`, l. 22 et 24 ; `cahier/2`, `periodes_activite` ; code existant | Une période s'ouvre à la validation, à la création dans une société validée ou à la réouverture, et se ferme à la fermeture ; un établissement rouvert avant la validation n'a pas de période |
| Avant la validation | `inscription-et-verification.md`, l. 48 | Aucune opération commerciale réelle ; la société se configure |
| Lecture seule | `societe-et-etablissements.md`, l. 18 à 21 ; `cabinets.md`, l. 34, 57 à 61 | Suspendue, résiliée, révoquée : lecture seule, obligations qui survivent ; CA3 et charges arrêtées ; équipe gérable ; le lien du cabinet continue |
| Départ | `donnees-personnelles.md`, l. 48 ; `outillage.md`, l. 73 ; étude 21, D9, N21.8, N21.9 | « Résiliée · conservation légale » ; export complet dans les 30 jours ; « Effacer maintenant » ou « Garder jusqu'aux délais légaux » ; attestation de départ ; « PILIQI ne garde que ses propres pièces » |
| Conditions acceptées | `comptes-et-equipe.md`, l. 20 à 25 ; `pages-legales.md`, CG1 à CG13 | Conditions acceptées à l'inscription, version, instant, personne, PDF et empreinte ; nouvelle version présentée au propriétaire ; « les conditions disent ce que devient un refus » |
| Facture électronique | `facture-electronique.md`, l. 14 à 24, 52 à 66 | Réception obligatoire depuis le 01/09/2026 ; adresse SIREN seule → « À attribuer » ; statut 212 « Encaissée » des services |
| TVA des services entre territoires | `territoires-et-ventes-hors-de-france.md`, l. 62 à 68 ; `documents-de-vente.md`, l. 75 à 86 ; `outillage.md`, l. 74 | Service à un professionnel : chez lui ; taux de son territoire ; mentions du CIBS dès le 01/01/2027 |
| Services extérieurs | `outillage.md`, l. 27 et 28 ; `cahier/5`, L83, et 5.9 | « Attend le choix de l'éditeur : prestataire de paiement des abonnements et plateforme agréée des factures de l'éditeur » ; « Attend l'écran de la maquette : plans, abonnement, factures de l'éditeur » |
| Page publique | `cahier/9-site-public/idees-des-pages.md`, § 8 (idées 112 à 119) | Prix HT et TTC par établissement et par mois ; questions ouvertes sur la formule, l'essai, l'engagement, ce qui est compris, les cabinets |
| Administration de l'éditeur | Feuille de route, étape 13 ; plan, module 25 | Abonnements, suspension, avoirs de l'éditeur, procédures `editeur:*` : partie 25 |

## 1. En bref

- **Rien de la partie n'existe, hors deux règles de principe et le socle des périodes d'activité ; l'accord de l'éditeur manque sur les prix, le prestataire d'encaissement et sa plateforme agréée.**
  - Ce qui existe :
    - `societe-et-etablissements.md`, l. 53 (l'abonnement compte les établissements de toute société, cabinet compris) ; `cabinets.md`, l. 119 (« se décident à l'étape 12 ») ; la lecture seule et les obligations qui survivent (l. 18 à 21) ; le départ (`donnees-personnelles.md`, l. 48 ; étude 21, D9) ;
    - les périodes d'activité, dans le code (`periodes_activite` et ses événements) et au `cahier/2` ; `RevoquerSocieteAction` ; le type de charge « Abonnements et logiciels » (`TypeDeCharge`) ;
    - dans la maquette, seulement les images S1 et S2 du module 2 (société suspendue, résiliée) ; aucun écran rangé (`PARTIES-ET-ECRANS.md`, l. 452), aucun code.
  - Ce qui manque :
    - l'accord de l'éditeur sur les prix (Q24.1), le prestataire d'encaissement (Q24.4) et sa plateforme agréée (Q24.5), que `outillage.md`, l. 27 et 28, et L83 attendent avant le code ;
    - qui facture, quand, comment, à quelle TVA, comment la société paie et reçoit sa facture, ce que fait un impayé, comment l'abonnement commence et finit : un fichier nouveau `abonnements.md` (LR24.1) ;
    - tous les écrans de l'abonnement.
  - Le plan (module 24) est repris, corrigé sur six points : la TVA ligne par ligne au lieu du siège (C24.2), la suspension après mise en demeure (C24.3), la résiliation au jour près (C24.4), le cabinet qui ne paie pas pour ses clients (C24.5), le calendrier du territoire (C24.6), le taux des pénalités (C24.10) ; AB1 est remplacé par D1.
- **Manques : 44** (section 3) :
  - 30 de droit (factures de l'éditeur, TVA, facture électronique et réception après le départ, paiement, impayé et suspension, contrat en ligne, conservation) ;
  - 7 besoins des professionnels (propriétaire, administrateur, responsable et vendeur, cabinet, expert-comptable déclaré, qui tient la comptabilité, éditeur) ;
  - 1 d'écrans et d'états, avec le tableau des états de six objets ;
  - 2 d'isolation, qui couvrent six lectures nouvelles ;
  - 1 de vitesse, avec son tableau ;
  - 3 pour le lot du code : huit tables, ce qui se reprend du code existant, services simulés et tests.
- **Sept décisions de droit (section 4)** :
  - D1 : l'éditeur émet, le 1er à 7 h (heure de Paris), la facture du mois écoulé, une ligne par établissement compté, une série par société, les mentions de 242 nonies A (SIREN du client, « Prestations de services ») et de L. 441-9, échéance le 15. Sources : CGI, art. 269, 1, a, et 289, I [S3] ; annexe II, art. 242 nonies A [S4] ; Code de commerce, L. 441-9, L. 441-10, D. 441-5 [S1].
  - D2 : la TVA de chaque ligne au territoire de l'établissement compté : 20 %, 8,5 % due par l'éditeur, ou aucune avec « TVA non applicable, art. L. 211-92 du CIBS » ; statut « Encaissée ». Sources : CGI, art. 259, 1°, 294, 296 [S3] ; `territoires-et-ventes-hors-de-france.md`, l. 65 à 68.
  - D3 : par la plateforme de l'éditeur dès la première facture ; la société l'importe en charge de « Toute la société » depuis « À attribuer » ; PDF hors des territoires de la TVA ; après la résiliation, la réception continue jusqu'au changement de plateforme, au plus un an. Sources : CGI, art. 289 bis, I et III [S3].
  - D4 : l'éditeur créancier, prélèvement SEPA de base ou carte chez son prestataire, la facture vaut notification, prélèvement le 15, jamais un nouveau prélèvement d'office après un rejet ; ni IBAN entier ni carte dans PILIQI. Sources : CMF, L. 133-24, L. 133-25, L. 133-25-1 [S8] ; Banque de France [S9] ; La Banque Postale [S10, en résumé] ; règlement (UE) n° 260/2012 non relu [S15] ; étude 23, D1 [S2].
  - D5 : relances J+1 et J+7, mise en demeure J+15, suspension pour impayé J+30, levée au paiement, résolution après trois mois ; ni ce qui survit à la lecture seule ni le départ jamais bloqués, la CA3 s'arrêtant comme à toute suspension (l. 19). Sources : Code de commerce, L. 441-10, II, L. 442-1, II [S1] ; Code civil, art. 1211, 1219, 1220, 1224 à 1226 [S6].
  - D6 : conditions « Abonnement », prix vu à la validation, durée indéterminée, résiliation en ligne au jour choisi, prix changé avec trois mois de préavis ; ni rétractation ni règles de reconduction pour une société. Sources : Code civil, art. 1119, 1125 à 1127-4, 1165, 1171, 1211 [S6] ; Code de la consommation, article liminaire, L. 215-1 à L. 215-5, L. 221-1, L. 221-3 [S7] ; Code de commerce, L. 442-1, I, 2° [S1].
  - D7 : les pièces de l'éditeur gardées dix ans, même après « Effacer maintenant » ; politique de confidentialité. Sources : Code de commerce, L. 123-22 [S1] ; LPF, L. 102 B [S5] ; RGPD, art. 6, 1, b et c [S11] ; CNIL, référentiel « gestion des activités commerciales » [S12].
- **Treize questions (section 5), option a par défaut** :
  - Q24.1 : une seule formule, 49 € HT par établissement compté et par mois, tout compris, sans limite (prix comparés : Tactill, Evoliz, Pennylane, lus le 13/12/2026) ; **reste ouverte pour le code ; l'option a ne vaut que pour les images** ; les idées de la page publique (section 10) ne sont qu'un projet.
  - Q24.2 : pas d'essai ; rien n'est facturé avant la validation.
  - Q24.3 : chaque société paie son propre abonnement ; le cabinet ne paie pas pour ses clients.
  - Q24.4 : un établissement de paiement agréé, SEPA de base et carte sur ses pages ; **reste ouverte pour le code ; l'option a ne vaut que pour les images**.
  - Q24.5 : SUPER PDP, par un compte de l'éditeur à son nom ; **reste ouverte pour le code ; l'option a ne vaut que pour les images**.
  - Q24.6 : relances, mise en demeure à J+15, suspension à J+30, résolution après trois mois.
  - Q24.7 : pénalités et indemnité imprimées, jamais ajoutées d'office.
  - Q24.8 : résiliation à la fin du jour choisi.
  - Q24.9 : jours comptés au calendrier du territoire de l'établissement.
  - Q24.10 : trois mois de préavis pour un nouveau prix, aucune hausse la première année.
  - Q24.11 : un cabinet aux établissements tous fermés, avec un lien actif, paie une ligne « Espace du cabinet ».
  - Q24.12 : la réception des factures continue après la résiliation, au plus un an.
  - Q24.13 : pas d'option pour les débits.
- **Écrans (section 6)** :
  - à compléter : E24.1 à E24.11 (validation, société suspendue, société résiliée, menu de la société, établissements, « À faire », « À attribuer », premières étapes, conditions générales et « Les conditions changent », « Après votre départ », journal d'audit) ; images vues : V3, S1, S2 (module 2), N9.5 (module 9), 105 (société) ; non ouvertes, citées « Tel qu'il est » : V1, N11, C6 (module 2 b), A-etablissements, A-creation (module 1), 075, 102 ; N21.8 sans image ;
  - à moderniser : R24.1 (« Clients » du cabinet, 213, vue) et R24.2 (tableau de bord et menu du cabinet, 209, non ouverte) ;
  - nouveaux : N24.1 à N24.9 (« Abonnement », « Factures de PILIQI », moyen de paiement, résilier, réactiver, PDF de la facture, page publique, bandeaux, pages de retour du prestataire) ;
  - e-mails : EM24.1 à EM24.12 (facture, paiement refusé, retard, rappel, mise en demeure, suspension, reprise, carte, mandat, résiliation, changement de prix, alerte de sécurité) ;
  - défauts : F24.1 (S1 promet la CA3 pendant la suspension), F24.2 (LISEZMOI du module 2 sans menu), F24.3 (plan).
- **Contradictions : 10** (section 7), dont C24.1 (« hors un cabinet » de la feuille de route), C24.2 (TVA au siège du plan), C24.7 (LPF : six ans lus, dix ans cités) et C24.8 (les art. 1127-5 et 1127-6 n'existent pas).
- **Parité** : le cabinet lié et l'expert-comptable déclaré lisent la facture de PILIQI importée en charge et son écriture, chacun à sa place, et rien d'autre de l'abonnement ; sous Q24.3 b seulement, le cabinet lié pourrait payer et l'expert-comptable déclaré non, raison de l'option a (2.1).
- **Isolation** : six lectures hors portée (IL24.1 à IL24.6), toutes dans le fichier nouveau ; la tâche du 1er lit société par société les seules périodes d'activité, jamais un document ; une facture de PILIQI attribuée à un établissement montrerait les autres à son responsable : d'où « Importer en charge de toute la société » ; la page « Abonnement » fermée à l'administrateur d'une sélection.
- **Vitesse** : chaque écran sur une ligne ou un index (abonnement en cours, périodes du mois, factures dues en index partiel) ; la facturation et les relances en file, une société à la fois ; tables et index absents du `cahier/2` courant.
- **Taille des règles** : le fichier nouveau `abonnements.md` fait 10 104 caractères ; `societe-et-etablissements.md` (39 713) et `cabinets.md` (39 058) ne reçoivent qu'un renvoi ; `isolation-et-lectures.md` atteindrait 39 934 sans le partage de l'étude 23, 19 368 avec lui ; aucun fichier ne dépasse 40 000.
- **Incertain** :
  - la facture du 1er pour le mois écoulé repose sur la lecture de l'article 269, 1, a, sans doctrine relue (D1) ;
  - le lieu de la prestation ligne par ligne (établissement stable) plutôt qu'au siège : le règlement d'exécution (UE) n° 282/2011 n'est pas relu (D2) ;
  - la durée de L. 102 B : six ans dans la copie lue, dix ans selon `cahier/4` · S11 (C24.7) ; sans effet, le Code de commerce donnant dix ans ;
  - le règlement (UE) n° 260/2012 n'est pas relu (EUR-Lex a rendu des pages vides) [S15] : le prélèvement repose sur la Banque de France, une page ancienne de La Banque Postale et le CMF (D4) ;
  - le calendrier de la facture électronique de l'éditeur (émission dès la première facture, avant le 01/09/2027) est à confirmer (D3) ;
  - l'article L. 211-92 du CIBS vient des règles, non relu : la partie TVA du CIBS manque à la copie lue [S13] (D2) ;
  - les prix des logiciels comparables sont lus par un outil de résumé [S16] ; les prix réels de PILIQI restent à l'éditeur ;
  - les places de LR24.2, LR24.6, LR24.7 et LR24.8 suivent les lignes de l'étude 23, pas encore écrites : elles se recalent sur leur place réelle.

## 2. Ce qui est complet

### 2.1 Où chacun lit et agit : le cabinet lié et l'expert-comptable déclaré, geste par geste

Ni l'un ni l'autre n'ouvre un établissement du client (`cabinets.md`, l. 17), ni ne reçoit la vente, l'encaissement, les comptes ou les réglages (l. 83). L'abonnement d'une société est un réglage et un engagement de la société : ni l'un ni l'autre n'en voit la page, la formule, le moyen de paiement ni le mandat. La facture de PILIQI, une fois attribuée ou importée en charge, devient une pièce d'achat de la société, que chacun lit à sa place, comme toute pièce d'achat.

| Geste | Cabinet lié : où | Expert-comptable déclaré : où | Condition | Règle | Maquette | Écart |
|---|---|---|---|---|---|---|
| Lire la facture de PILIQI importée en charge (« Abonnements et logiciels ») | Dossier du client, « Achats et dépenses » et « Charges » | Espace de la société, « Charges » (même page) | Case des achats ouverte ; « Toute la société » lue selon `charges-et-tva.md`, l. 21 | `charges-et-tva.md`, l. 14 et 21 ; `cabinets.md`, l. 37 | Type `abonnements_logiciels` (`app-fin.js`, l. 183) | Aucun, une fois E24.7 fait |
| Lire son écriture (charge, TVA déductible, fournisseur) | Dossier, « Comptabilité » | Espace de la société, « Comptabilité » | Qui lit la comptabilité de la société | `comptabilite.md` | `651100` (`app-fin.js`, l. 187) | Aucun |
| Lire la page « Abonnement », la formule, les établissements comptés | Jamais | Jamais | — | `cabinets.md`, l. 83 ; `comptes-et-equipe.md`, l. 65 | Rien | À écrire (LR24.1) |
| Lire la liste « Factures de PILIQI », le reste dû, les relances | Jamais | Jamais | — | idem | Rien | À écrire (LR24.1) |
| Voir le moyen de paiement, le mandat, la carte | Jamais | Jamais | — | idem | Rien | À écrire (LR24.1) |
| Payer l'abonnement d'un client | Seulement sous Q24.3 b, par le propriétaire du cabinet, le client l'ayant accepté | Jamais (il n'a pas toujours de cabinet inscrit) | Q24.3 | `cabinets.md`, l. 119 (« se décident à l'étape 12 ») | Rien | Q24.3 ; sous l'option a, aucun |
| Continuer de lire quand la société est suspendue ou résiliée | Oui, en lecture seule | Oui, en lecture seule | Lien actif | `cabinets.md`, l. 34 | S1, S2 | Aucun |
| Voir l'abonnement de son propre cabinet | Espace du cabinet, « Abonnement » (propriétaire, administrateurs de tous les établissements du cabinet) | Sans objet | Le cabinet est une société | `societe-et-etablissements.md`, l. 53 | Rien | R24.2 |

Sous Q24.3 b seulement, la parité se rompt : le cabinet lié peut payer, l'expert-comptable déclaré non. C'est l'une des raisons de l'option a.

### 2.2 Ce que les règles tiennent déjà, et ce que la maquette en montre

| Point | Règle | Maquette | Ce qui manque |
|---|---|---|---|
| L'abonnement compte les établissements de toute société, cabinet compris | `societe-et-etablissements.md`, l. 53 | Rien | Le compte au jour près, le calendrier (Q24.9), la facture (D1, D2) |
| L'abonnement d'un établissement s'arrête à sa fermeture et reprend à sa réouverture | Feuille de route, étape 12 ; décision S8 ; `periodes_activite` (code et `cahier/2`) | Fermeture et réouverture (module 1) | Le dire à la fermeture et à la création (E24.5) ; compter les jours (LR24.1) |
| Une société non validée n'est jamais facturée ; avant la validation, aucune opération réelle | Feuille de route ; `inscription-et-verification.md`, l. 48 | V1 à V3 (module 2) | Le dire avant et à la validation (E24.1) ; l'essai (Q24.2) |
| Lecture seule d'une société suspendue, résiliée, révoquée ; obligations qui survivent ; CA3 et charges arrêtées | `societe-et-etablissements.md`, l. 18 à 21 | S1, S2 (module 2) | La cause « impayé » et sa levée par le paiement (E24.2) ; le défaut F24.1 |
| Une réouverture ne lève jamais une suspension décidée par l'éditeur | `societe-et-etablissements.md`, l. 22 | Rien | La levée d'une suspension pour impayé, par le paiement seul (D5) |
| Départ : export, choix de conservation, attestation | `donnees-personnelles.md`, l. 48 ; étude 21, D9 | N21.8, N21.9 (étude 21, non dessinés) | Les factures de PILIQI et le reste dû dans le départ (E24.10) ; l'export jamais retenu (D5) |
| Conditions acceptées et versionnées | `comptes-et-equipe.md`, l. 20 à 25 ; CG1 à CG13 | N11, C6 (module 2) | La partie « Abonnement » des conditions (D6, CG24.n) ; son changement de prix (Q24.10) |
| Sous-traitant changé : la société peut résilier sans frais | `donnees-personnelles.md`, l. 37 | Rien | La résiliation de l'abonnement qui le permet (D6) |
| Facture reçue adressée au seul SIREN : « À attribuer » | `facture-electronique.md`, l. 24 | N9.5 (module 9) | L'import en charge de « Toute la société » (D3, E24.7) |
| Charges de « Toute la société », type « Abonnements et logiciels » | `charges-et-tva.md`, l. 14 et 21 ; code `TypeDeCharge` | 080 ; `app-fin.js` | Rien |
| Coût du courrier recommandé et du partenaire EDI compris dans l'abonnement | Notes T100.4 ; `cahier/4`, l. 7164 | Rien | Ce que la formule comprend (Q24.1, idée 117) |
| Page publique « Abonnements » | Feuille de route, étape 12 ; `cahier/9`, idées 112 à 119 | Rien | Section 10 |

## 3. Ce qui manque

### 3.1 Le droit

**Les factures de l'éditeur**

- **M24.1 · Aucune règle ne dit qui émet la facture d'abonnement, où elle se numérote, se garde et se lit.** AB1 du plan n'est qu'au `cahier/4` de la branche. L'éditeur est l'assujetti qui rend le service : c'est lui qui émet [S3, art. 289, I, 1, a], jamais une société ni un établissement ; la facture n'est ni un document de vente de la société ni une pièce de sa caisse. → D1.
- **M24.2 · Les mentions de l'article 242 nonies A, dans sa version issue du décret n° 2024-1195, ne sont reprises nulle part pour l'éditeur** [S4] : le numéro SIREN du client (1°), la catégorie « prestations de services » (8° bis), le taux par ligne ou l'exonération (8°, 12°), le total par taux (11°), « Option pour le paiement de la taxe d'après les débits » si l'éditeur l'a prise (11° bis), « Autoliquidation » quand le preneur est redevable (13°). Le Code de commerce y ajoute la date de règlement, le taux des pénalités, l'indemnité forfaitaire et les conditions d'escompte [S1, L. 441-9, I]. → D1.
- **M24.3 · La date d'émission.** Le plan émet le 1er du mois la facture du mois écoulé. L'article 289, I, 3, du CGI permet une facture périodique « au plus tard à la fin de ce même mois » pour plusieurs opérations d'un mois [S3] ; mais une prestation qui donne lieu à des décomptes successifs est effectuée « au moment de l'expiration des périodes auxquelles ces décomptes […] se rapportent » [S3, art. 269, 1, a], et la facture s'émet « dès la réalisation » (art. 289, I, 3, premier alinéa). L'abonnement d'un mois est réalisé à la fin du mois : la facture du 1er du mois suivant, émise dès la première heure, suit cette règle. → D1 ; à confirmer par un professionnel.
- **M24.4 · L'échéance.** Pour une facture périodique, le délai convenu ne peut dépasser 45 jours après l'émission [S1, L. 441-10, I] ; le prélèvement SEPA se notifie au moins 14 jours calendaires avant, sauf accord [S9]. Rien ne fixe l'échéance des factures de PILIQI. → D1, D4.
- **M24.5 · La série.** La numérotation peut se faire « par séries distinctes lorsque les conditions d'exercice de l'activité […] le justifient » [S4, 7°]. AB1 du plan retient une série par société, au préfixe tiré au hasard, pour qu'un numéro ne révèle pas le nombre de clients de l'éditeur ; aucune règle ne le dit. → D1.
- **M24.6 · L'avoir de PILIQI.** Qui l'émet, pourquoi (établissement compté à tort, erreur de taux, geste de l'éditeur), et ce qu'il fait du reste dû : rien n'est écrit. La facture émise ne change jamais (décision du 12/12/2026). → D1 ; le geste est de la partie 25.

**La TVA de l'abonnement**

- **M24.7 · Le lieu de la prestation.** Pour un preneur assujetti, c'est son siège, « sauf lorsqu'il dispose d'un établissement stable non situé en France auquel les services sont fournis », ou l'établissement stable auquel ils sont fournis [S3, art. 259, 1°]. Le plan prend toujours le siège (C24.2) ; or PILIQI sait, ligne par ligne, quel établissement reçoit le service. Les règles disent déjà « chez lui » pour un service rendu à un professionnel d'un autre territoire (`territoires-et-ventes-hors-de-france.md`, l. 68). → D2.
- **M24.8 · Le taux et la mention par territoire.** 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion [S3, art. 296, 1°, b] ; aucune TVA en Guyane et à Mayotte [S3, art. 294, 1], ni à Saint-Martin, Saint-Barthélemy et Saint-Pierre-et-Miquelon (`territoires-et-ventes-hors-de-france.md`, l. 65), avec « TVA non applicable, art. L. 211-92 du CIBS » (`documents-de-vente.md`, l. 75 à 86). Une facture peut porter plusieurs taux [S4, 11°]. → D2.
- **M24.9 · L'exigibilité.** Une prestation de services est exigible à l'encaissement, sauf option pour les débits (`tva-exigible-et-regimes.md`) ; avec la facture électronique, l'éditeur transmet le statut 212 « Encaissée » de chaque paiement (`facture-electronique.md`, l. 52 à 63). Le régime de TVA de l'éditeur n'est écrit nulle part. → D2, Q24.13.

**La facture électronique de l'éditeur, et sa réception par la société**

- **M24.10 · L'éditeur émet par une plateforme agréée.** L'émission, la transmission et la réception des factures entre assujettis établis en France se font sous forme électronique, par une plateforme agréée [S3, art. 289 bis, I], au plus tard le 01/09/2027 pour une PME (`facture-electronique.md`, l. 17). Quelle plateforme est celle de l'éditeur (QE13 du plan) : rien n'est décidé. → D3, Q24.5.
- **M24.11 · La facture de PILIQI arrive dans « À attribuer », où seul « Attribuer à » existe.** Adressée au SIREN de la société (`facture-electronique.md`, l. 24), elle compte plusieurs établissements : l'attribuer à l'un d'eux montrerait à son responsable des lignes d'autres établissements, ce que `CLAUDE.md` (« Produit ») interdit. Il manque « Importer en charge de toute la société », pour toute facture reçue adressée au SIREN, pas seulement celle de PILIQI (`charges-et-tva.md`, l. 14). → D3, E24.7, LR24.5.
- **M24.12 · La société sans établissement dans un territoire de la TVA** n'a pas l'obligation de réception (`facture-electronique.md`, l. 16) : sa facture de PILIQI est un PDF, lu dans « Factures de PILIQI », et l'opération entre dans l'e-reporting de l'éditeur. → D3.
- **M24.13 · Après la résiliation, la réception des factures reste obligatoire pour la société**, et un changement de plateforme oblige l'ancienne à des services minimaux d'au moins un an [S3, art. 289 bis, III]. Rien ne dit ce que deviennent les adresses de l'annuaire d'une société résiliée ou effacée, ni les factures qui arrivent après son départ. → D3, Q24.12.

**Le paiement de l'abonnement**

- **M24.14 · Rien n'écrit que l'éditeur qui encaisse ses propres abonnements ne rend aucun service de paiement.** Recevoir un paiement qui vous est dû n'en est pas un (étude 23, D1 ; [S2]) ; la décision du 12/12/2026 vaut pour les sociétés, pas pour l'éditeur créancier. Il faut aussi dire que PILIQI ne garde ni numéro de carte ni IBAN entier. → D4.
- **M24.15 · Le prélèvement SEPA** : mandat signé par la société, référence unique du mandat (RUM), identifiant créancier SEPA (ICS) de l'éditeur, notification préalable d'au moins 14 jours calendaires sauf accord, caducité d'un mandat inutilisé pendant 36 mois [S9] ; choix entre le prélèvement de base (CORE), remboursable sans condition pendant huit semaines [S8, L. 133-25-1], et le prélèvement interentreprises (B2B), sans remboursement d'une opération autorisée, dont le mandat s'enregistre d'abord à la banque du débiteur [S10]. → D4, Q24.4.
- **M24.16 · Le rejet, le remboursement, la carte refusée ou expirée** : aucun état ni aucune suite n'est écrit. → D4, D5.
- **M24.17 · Le virement** : une société peut régler une facture due par virement ; sa référence et son rapprochement sont de l'éditeur (partie 25). → D4.

**Le retard, l'impayé, la suspension et la fin**

- **M24.18 · Pénalités et indemnité de 40 €.** Elles sont exigibles sans rappel [S1, L. 441-10, II ; D. 441-5] ; leur taux ne peut être inférieur à trois fois le taux d'intérêt légal. Le plan prend le taux de la BCE majoré de 10 points ; les factures des sociétés impriment « 3 fois le taux d'intérêt légal » (`documents-de-vente.md`, l. 45). Les réclamer ou non n'est écrit nulle part. → D5, Q24.7.
- **M24.19 · La suspension pour impayé.** Une partie peut refuser d'exécuter son obligation si l'autre n'exécute pas la sienne et si l'inexécution est suffisamment grave [S6, art. 1219], ou suspendre la sienne, à charge de le notifier [art. 1220]. Le plan suspend quinze jours après le rejet, sans mise en demeure ni notification (C24.3). → D5, Q24.6.
- **M24.20 · La résiliation par l'éditeur.** Pour un impayé qui dure : résolution par notification après mise en demeure [S6, art. 1224 à 1226]. Sans faute de la société : préavis raisonnable [art. 1211], préavis écrit qui tienne compte de la durée de la relation [S1, L. 442-1, II]. Rien n'est écrit. → D5.
- **M24.21 · Une limite ou un impayé ne bloque jamais ce qui survit à la lecture seule.** La consigne le demande ; les règles le disent pour la lecture seule (`societe-et-etablissements.md`, l. 19) mais pas pour une limite d'une formule. La liste : clôture de caisse et ticket Z, e-reporting, réception des factures, reçu de rétractation, consultation et téléchargement, export complet, réponse à une demande d'une personne, registres, conservation et effacements à leur terme. La CA3 et les charges, elles, s'arrêtent pendant une suspension : la société déclare sa TVA hors de PILIQI (l. 19 ; F24.1). → D5.
- **M24.22 · L'export complet et le départ ne dépendent jamais du paiement.** `outillage.md`, l. 73, promet l'export dans les 30 jours ; rien n'interdit de le retenir pour un impayé. → D5.

**Le contrat en ligne**

- **M24.23 · Les conditions acceptées n'ont pas de partie « Abonnement »** : formule et prix, durée, résiliation, suspension, retard, réversibilité, responsabilité, et la clause que l'utilisateur répond de ses mentions (notes, T56). → D6, CG24.1 à CG24.10.
- **M24.24 · Le prix total avant de s'engager.** Le contrat en ligne n'est conclu que si le destinataire a pu vérifier le détail de sa commande et son prix total [S6, art. 1127-2] ; entre professionnels on peut y déroger [art. 1127-3], mais PILIQI l'applique déjà (CG1, CG2). L'abonnement commence à la validation, sans écran qui en montre le prix. → D6, E24.1.
- **M24.25 · Ni rétractation ni règles des contrats reconduits.** Le contrat à distance et le droit de rétractation sont définis pour le consommateur [S7, L. 221-1] ; leur extension au professionnel de cinq salariés au plus ne vaut que pour un contrat conclu hors établissement [S7, L. 221-3] ; les règles de la reconduction tacite ne visent que le consommateur et le non-professionnel [S7, L. 215-1, L. 215-3 ; article liminaire, 2°]. Aucune règle ne le dit, ni ce que PILIQI offre quand même. → D6.
- **M24.26 · Le changement de prix.** Dans un contrat d'adhésion, une clause non négociable qui crée un déséquilibre significatif est réputée non écrite [S6, art. 1171] ; entre professionnels, la soumission à un tel déséquilibre engage son auteur [S1, L. 442-1, I, 2°]. Préavis et faculté de résilier sans frais : rien n'est écrit. → D6, Q24.10.
- **M24.27 · La résiliation par la société** : qui, comment, à quelle date ; le plan dit « fin du mois en cours » (C24.4). → D6, Q24.8.
- **M24.28 · Le sous-traitant changé** permet à la société de résilier sans frais (`donnees-personnelles.md`, l. 37) : la résiliation doit être possible à tout moment, sans frais ni préavis. → D6.

**La conservation**

- **M24.29 · La durée de conservation des factures de l'éditeur et des données de facturation.** Dix ans pour les pièces justificatives [S1, L. 123-22] ; le Livre des procédures fiscales, dans sa copie lue, dit encore six ans [S5, L. 102 B] alors que `cahier/4` · S11 cite dix ans (loi n° 2026-534) : C24.7. Après « Effacer maintenant », PILIQI garde ses propres pièces (`donnees-personnelles.md`, l. 48) : lesquelles, et qui les lit, n'est pas dit. → D7.
- **M24.30 · Les données de facturation de la société** (identité, adresse, références du mandat ou de la carte, historique des paiements) ont l'éditeur pour responsable de traitement, pour exécuter le contrat et pour ses obligations comptables [S11, art. 6, 1, b et c] ; `comptes-et-equipe.md`, l. 26, ne les nomme pas. → D7, PC24.1, PC24.2.

### 3.2 Les besoins des professionnels

- **M24.31 · Le propriétaire** veut connaître le prix avant de valider, voir les établissements comptés ce mois et le montant prévu de la prochaine facture, changer de moyen de paiement, télécharger ses factures, savoir ce que coûte un établissement qu'il crée ou ferme, et résilier sans appeler personne. → E24.1, E24.5, N24.1 à N24.4.
- **M24.32 · L'administrateur de tous les établissements** lit les finances de la société (`comptes-et-equipe.md`, l. 65) : il veut lire l'abonnement et télécharger les factures, sans engager la société. L'administrateur d'une sélection n'en voit rien. → N24.1, N24.2, LR24.1.
- **M24.33 · Le responsable d'un établissement et le vendeur** n'ont rien à voir de l'abonnement ; seulement, quand la société est suspendue, le bandeau de la lecture seule, qui ne dit ni montant ni autre établissement. → E24.2.
- **M24.34 · Le cabinet** veut voir son propre abonnement, savoir qui paie quand il invite un client, et lire la facture de PILIQI de son client comme toute pièce d'achat. → R24.1, R24.2, Q24.3.
- **M24.35 · L'expert-comptable déclaré** lit la facture importée en charge comme le cabinet lié, rien d'autre (2.1).
- **M24.36 · Qui tient la comptabilité de la société** veut la facture de PILIQI en charge, au bon type, avec sa TVA déductible, sans la ressaisir. → E24.7.
- **M24.37 · L'éditeur** veut savoir, chaque mois, ce qui a été facturé, payé, rejeté, relancé, suspendu ; émettre un avoir ; lever une suspension ; ces écrans sont de la partie 25. Cette partie ne lui laisse que des tâches, des états et des e-mails.

### 3.3 Les écrans et leurs états

- **M24.38 · Aucun écran de l'abonnement n'existe** (`PARTIES-ET-ECRANS.md`, l. 452). Les états à dessiner :

| Objet | États | Où | Repère |
|---|---|---|---|
| Abonnement de la société | Avant la validation (rien n'est facturé) ; actif ; paiement échoué ; en délai de grâce (« à régler avant le JJ/MM ») ; suspendu pour impayé ; suspendu par l'éditeur ; résilié (fin le JJ/MM) ; réactivé | N24.1, E24.1 à E24.3 | D5, D6 |
| Formule | Choisie ; changée (prend effet le JJ/MM) ; sous Q24.1 b ou c seulement : limite proche, limite atteinte (« Votre formule compte 3 comptes au plus. ») | N24.1 | Q24.1, D5 |
| Facture de PILIQI | À venir (montant prévu) ; émise ; prélèvement prévu le JJ/MM ; payée ; en retard ; rejetée ; corrigée par un avoir ; avoir | N24.2, N24.6 | D1, D4 |
| Moyen de paiement | Aucun ; carte valide ; carte qui expire ce mois ; carte refusée ; mandat SEPA actif ; mandat révoqué par la société ; mandat caduc | N24.3 | D4 |
| Établissement compté | Compté ce mois (n jours) ; fermé le JJ/MM (n jours) ; rouvert le JJ/MM ; non compté (aucune période ce mois) | N24.1, E24.5 | D2, Q24.9 |
| Cabinet payeur (Q24.3 b seulement) | Proposé ; accepté ; refusé ; arrêté | R24.1 | Q24.3 |

### 3.4 L'isolation

- **M24.39 · Les lectures hors portée de la partie ne sont écrites nulle part.** Elles vont dans le fichier nouveau `abonnements.md` (LR24.1), section « Lectures permises hors portée » :
  - la tâche de facturation du mois, qui lit, société par société, par l'identifiant de la société, les périodes d'activité de ses seuls établissements, jamais aucun document (IL24.1) ;
  - la réception des notifications du prestataire d'encaissement, à l'adresse propre de l'éditeur, signature vérifiée avant toute lecture, puis le travail dans le contexte de la société de la facture nommée (IL24.2) ;
  - la tâche des relances et de la suspension pour impayé, qui lit les factures de PILIQI dues, puis chaque société par son identifiant (IL24.3) ;
  - la page publique « Abonnements », qui ne lit que la table des formules, sans aucune donnée d'une société (IL24.4) ;
  - sous Q24.3 b, le cabinet qui paie pour un client : il lit le nom du client et le forfait, jamais ses établissements comptés (IL24.5) ;
  - le PDF d'une facture de PILIQI, désigné par son uuid, lu dans la seule société (IL24.6).
- **M24.40 · La page « Abonnement » liste les établissements comptés de la société.** Elle ne s'ouvre qu'au propriétaire et à l'administrateur de tous les établissements (`comptes-et-equipe.md`, l. 65) ; un administrateur d'une sélection, un responsable ou un vendeur n'en voit ni la page ni le menu, et l'adresse lui rend « Cette page n'est pas ouverte à votre compte. » (`ecrans.md`, l. 59 à 62). → LR24.1.

### 3.5 La vitesse

- **M24.41 · Les tables et les index de la partie manquent au `cahier/2` courant** (elles ne sont qu'au `cahier/2` de la branche). Aucun écran ne lit plus que ce qu'il montre ; la facturation et les relances tournent en file, une société à la fois.

| Ce que l'écran montre | Où | Table ou index lu | Écrit quand | Au cahier 2 |
|---|---|---|---|---|
| L'abonnement en cours | N24.1 | `abonnements` (societe_id) où fin_le est nul, une ligne | Souscription, changement, suspension, résiliation | Branche seulement (`periodes_abonnement`) |
| Les établissements comptés du mois et le montant prévu | N24.1 | `periodes_activite` (societe_id, etablissement_id, debut) pour le mois en cours ; `formules_abonnement` (une ligne) | Fermeture, réouverture, création, validation | `periodes_activite` existe ; index (societe_id, debut) à ajouter |
| La liste des factures de PILIQI, 25 par page | N24.2 | `factures_editeur` (societe_id, emise_le desc) | Émission | Branche seulement |
| Le reste dû et le prochain prélèvement | N24.1, E24.6 | `factures_editeur` (societe_id) où payee_le est nul, index partiel | Émission, paiement, rejet | Branche seulement ; index partiel à ajouter |
| Le moyen de paiement | N24.3 | `moyens_paiement_abonnement` (societe_id) où actif, une ligne | Notification du prestataire | Nouvelle |
| L'« À faire » de l'abonnement | E24.6 | Les deux index ci-dessus ; aucun calcul sur les documents | — | — |
| La tâche de facturation du 1er | Tâche | `abonnements` en cours (index sur statut) ; puis, par société, `periodes_activite` (societe_id, fin) chevauchant le mois | Le 1er du mois | Index à ajouter |
| La tâche des relances | Tâche | `factures_editeur` (echeance_le) où payee_le est nul, index partiel | Chaque jour | Index à ajouter |
| La page publique | Site public | `formules_abonnement` en vigueur | Décision de l'éditeur | Branche seulement (`plans_abonnement`) |

### 3.6 Le lot du code

- **M24.42 · Ce que L83 écrit**, les questions ouvertes répondues (Q24.1, Q24.4, Q24.5) :
  - Tables (corrigées du plan) :
    - `formules_abonnement` (globale ; le plan l'appelle `plans_abonnement`) : uuid ; code ; nom ; pour_un_cabinet ; prix_mensuel_ht par établissement compté ; limites (vides sous Q24.1 a) ; fonctionnalités ; valable_du, valable_au ; un prix ne change jamais, un nouveau prix est une nouvelle ligne ;
    - `abonnements` (société ; le plan l'appelle `periodes_abonnement`) : uuid ; formule ; statut (actif, suspendu, resilie) ; motif de suspension (impaye, editeur) ; debut_le, fin_le ; souscrit par et nom figé ; une seule ligne en cours par société ; plus de `mode_paiement` ni de `reference_mandat` (dans `moyens_paiement_abonnement`), plus de `lien_payeur_id` sous Q24.3 a ;
    - `moyens_paiement_abonnement` (société, nouvelle) : uuid ; nature (mandat_sepa, carte) ; référence chez le prestataire ; RUM ; quatre derniers chiffres de l'IBAN ou de la carte, mois d'expiration ; statut (actif, expire, refuse, revoque, caduc) ; ajouté par et le ; jamais d'IBAN entier ni de numéro de carte ;
    - `series_factures_editeur` (globale), `factures_editeur`, `lignes_facture_editeur`, `paiements_factures_editeur` du plan, avec : une ligne par établissement compté, son territoire de TVA et son taux (D2) au lieu du seul territoire du siège ; `taux_penalites` (3 fois le taux d'intérêt légal) ; `echeance_le` le 15 ; `transmise_le` et la référence de la plateforme ;
    - `relances_factures_editeur` (société, nouvelle) : facture, nature (rejet, relance, mise_en_demeure, suspension, resiliation), envoyée le ; une par nature et par facture ;
    - `suspensions_societe` du plan, son motif réduit à « impaye » ou « editeur ».
  - Isolation : `abonnements`, `moyens_paiement_abonnement`, `factures_editeur`, `lignes_facture_editeur`, `paiements_factures_editeur`, `relances_factures_editeur` et `suspensions_societe` utilisent `BelongsToSociete` ; chaque ligne de facture vers son établissement est une clé composée (societe_id, etablissement_id) ; `formules_abonnement` et `series_factures_editeur` entrent dans les tables globales de `app:verifier-isolation`, avec le contrôle qu'aucune facture ne compte un établissement d'une autre société.
  - Code : la tâche du 1er (D1), la tâche des relances (D5), la réception des notifications (D4), les gestes du propriétaire (N24.3 à N24.5), le PDF (N24.6), le dépôt sur la plateforme de l'éditeur (D3).
- **M24.43 · Ce qui se reprend du code existant** : `periodes_activite` et ses événements (`SocieteValidee`, `MagasinOuvert`, `MagasinFerme`, `MagasinRouvert`), renommés au vocabulaire des établissements ; `RevoquerSocieteAction`, dont la révocation arrête l'abonnement ; `TypeDeCharge::AbonnementsEtLogiciels`. Rien d'autre n'existe.
- **M24.44 · Services simulés, données fictives et tests.** Le prestataire d'encaissement et la plateforme de l'éditeur ont chacun un pilote `faux` (`inscription-et-verification.md`, l. 57) tant que Q24.4 et Q24.5 restent ouvertes. Les tests de la CI couvrent : société non validée jamais facturée ; établissement fermé le 10, rouvert le 21 ; établissement de La Réunion à 8,5 % et de Guyane sans TVA sur la même facture ; société suspendue pour impayé puis levée par le paiement ; rejet d'un prélèvement ; résiliation le jour même ; isolation (aucune facture ne compte l'établissement d'une autre société ; un administrateur d'une sélection ne voit rien) ; concurrence (fermeture d'un établissement pendant la tâche du 1er, deux résiliations simultanées) ; chaque geste de N24.1 à N24.5 en navigateur.

## 4. Décisions de droit

Sept décisions, prises là où aucune règle ne décide. Chacune est écrite comme une entrée du `cahier/4`, à numéroter par le coordinateur. D1 remplace AB1 du plan. Aucune ne se code avant l'accord de l'éditeur sur les prix (Q24.1), sur le prestataire d'encaissement (Q24.4) et sur sa plateforme agréée (Q24.5) : d'ici là, elles valent pour les images.

### Texte de D1

```markdown
## D1 · Les factures de PILIQI : l'éditeur les émet, chaque mois, une série par société, avec les mentions d'une facture entre professionnels

**Question.** Qui émet la facture d'abonnement d'une société, quand, sous quel numéro, avec quelles mentions et quelle échéance ? Comment se corrige-t-elle ?

**Décision de Claude.** L'éditeur émet, en son nom, une facture par société et par mois civil, le 1er du mois suivant à 7 h, heure de Paris, quand le mois est fini dans chaque territoire, pour les jours comptés du mois écoulé. Elle porte une ligne par établissement compté, une série propre à la société, les mentions de l'article 242 nonies A et du Code de commerce, et une échéance le 15 du mois de l'émission. Elle ne change plus jamais : une erreur se corrige par un avoir de PILIQI.

**Pourquoi**
- L'assujetti qui rend le service s'assure qu'une facture est émise pour toute prestation à un autre assujetti [S3, art. 289, I, 1, a] ; c'est l'éditeur, jamais une société ni un établissement.
- Une prestation qui donne lieu à des décomptes successifs est effectuée à l'expiration de chaque période [S3, art. 269, 1, a] ; la facture s'émet dès la réalisation [art. 289, I, 3]. L'abonnement d'un mois est réalisé à sa fin : le 1er du mois suivant est le premier moment où son montant est connu, les fermetures et réouvertures du dernier jour comprises.
- Les mentions obligatoires, dans la version issue du décret n° 2024-1195 : identité et SIREN des deux parties (1°), numéro de TVA de l'éditeur (2°), date (6°), numéro unique d'une séquence continue, par séries distinctes quand l'activité le justifie (7°), catégorie de l'opération (8° bis), quantité, dénomination, prix unitaire hors taxe, taux ou exonération par ligne (8°, 12°), date de la prestation quand elle diffère de l'émission (10°), total par taux et TVA due (11°), option pour les débits si elle est prise (11° bis), « Autoliquidation » quand le preneur est redevable (13°) [S4].
- Le Code de commerce y ajoute la date de règlement, les conditions d'escompte, le taux des pénalités et l'indemnité forfaitaire [S1, L. 441-9, I] ; une facture périodique ne peut avoir un délai convenu de plus de 45 jours après son émission [S1, L. 441-10, I].
- Une série par société évite qu'un numéro révèle à une société le nombre de clients de l'éditeur ; la séquence reste continue dans chaque série [S4, 7°].

**Ce que PILIQI fait**
1. La tâche du 1er du mois, à 7 h, heure de Paris (minuit est alors passé en Guadeloupe, à UTC−4 ; hors de 2 h à 3 h, `outillage.md`), émet, société par société, la facture du mois écoulé de chaque société validée qui a au moins un jour compté dans le mois ; une société sans jour compté ne reçoit rien (sous Q24.11 a, un cabinet aux liens actifs, tous ses établissements fermés, reçoit une ligne « Espace du cabinet »).
2. Chaque ligne : « Abonnement PILIQI · [nom de l'établissement] · [code] · du JJ/MM au JJ/MM · n jours sur N » ; montant HT = prix mensuel HT × jours comptés ÷ jours du mois, arrondi une fois au centime ; puis la TVA de D2 par taux ; total HT, TVA, TTC.
3. La catégorie « Prestations de services » ; la période (du 1er au dernier jour du mois) comme date de la prestation ; l'échéance « le 15/MM/AAAA, par [prélèvement SEPA | carte | virement] » ; « Pénalités de retard : 3 fois le taux d'intérêt légal. Indemnité forfaitaire pour frais de recouvrement : 40 €. Pas d'escompte pour paiement anticipé. »
4. Le numéro : le code de la série de la société (six caractères tirés au hasard à sa création), puis un numéro continu dans la série (« K7Q2XD-000012 »).
5. La facture est faite une seule fois, ligne par ligne, et jamais recalculée ; son PDF garde son empreinte SHA-256.
6. Un avoir de PILIQI, émis par l'éditeur (partie 25), cite la facture qu'il corrige, porte ses lignes négatives aux mêmes taux et diminue le reste dû ; un avoir sur une facture payée laisse un crédit, imputé sur la facture suivante, ou remboursé par l'éditeur à la demande de la société.
7. Aucune facture pour une société non validée, ni pour un jour hors d'une période d'activité ; une société suspendue n'a aucun jour compté pendant sa suspension (D5) ; une société révoquée n'est plus facturée dès sa révocation.
8. Règles : `abonnements.md` (LR24.1).

**Ce sur quoi repose la décision (à confirmer)**
- CGI, art. 269, 1, a, 289, I [S3] ; annexe II, art. 242 nonies A, I [S4].
- Code de commerce, L. 441-9, I, L. 441-10, I et II, D. 441-5 [S1].
- La facture du mois écoulé émise le 1er du mois suivant : lecture de l'article 269, 1, a ; aucune doctrine du BOFiP n'est relue sur ce point.

**Questions au professionnel**
- La facture émise le 1er pour le mois écoulé respecte-t-elle l'article 289, I, 3, ou faut-il l'émettre le dernier jour du mois ?
- Une série par société, au code tiré au hasard, est-elle une justification admise des séries distinctes ?
- La période du mois suffit-elle comme « date de la prestation » d'un abonnement ?

**État.** Décision de Claude du 13/12/2026, à confirmer ; remplace AB1 du plan ; le code attend Q24.1, Q24.4 et Q24.5.
```

### Texte de D2

```markdown
## D2 · La TVA de l'abonnement : chaque établissement compté, au taux de son territoire

**Question.** Où se situe l'abonnement d'une société pour la TVA, à quel taux, avec quelle mention, et quand la TVA de l'éditeur devient-elle exigible ?

**Décision de Claude.** Chaque ligne d'une facture de PILIQI prend le territoire de TVA de l'établissement qu'elle compte, l'établissement étant celui auquel le service est fourni : 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, due par l'éditeur, sans autoliquidation ; aucune TVA en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, avec la mention de `documents-de-vente.md`. Sans établissement compté (Q24.11), le territoire est celui du siège. L'éditeur, sans option pour les débits, transmet le statut « Encaissée » de chaque paiement.

**Pourquoi**
- Le lieu d'une prestation à un assujetti est son siège, sauf établissement stable auquel les services sont fournis [S3, art. 259, 1°]. Chaque ligne d'une facture de PILIQI dit à quel établissement le service est fourni ; l'établissement d'une société, avec ses caisses et son équipe, est un tel établissement.
- Les règles retiennent déjà, pour un service à un professionnel d'un autre territoire, le lieu « chez lui », la TVA du taux de son territoire due par le vendeur, et « TVA non applicable, art. L. 211-92 du CIBS » pour un territoire tiers (`territoires-et-ventes-hors-de-france.md`, l. 65 à 68 ; `documents-de-vente.md`, l. 75 à 86).
- Taux normal de 8,50 % en Guadeloupe, en Martinique et à La Réunion [S3, art. 296, 1°, b] ; TVA « provisoirement pas applicable » en Guyane et à Mayotte [S3, art. 294, 1].
- Une facture peut porter plusieurs taux, avec le total hors taxe et la taxe de chacun [S4, 11°].
- Une prestation de services est exigible à l'encaissement, sauf option pour les débits, qui s'imprime alors [S4, 11° bis] (`tva-exigible-et-regimes.md`).

**Ce que PILIQI fait**
1. Le territoire de chaque ligne est celui de l'établissement compté, lu sur sa fiche à la fin du mois facturé ; le taux, dans la table des taux par territoire à la même date ; rien ne se recalcule après l'émission.
2. Sous une ligne sans TVA : la mention de son territoire, dans la loi en vigueur à la date de la facture : celle du CIBS, que PILIQI cite dès le 01/01/2027 (`outillage.md`, l. 74), aucune facture de PILIQI n'étant émise avant ; la facture imprime les taux et les mentions de toutes ses lignes.
3. Une société dont aucun établissement n'est dans un territoire de la TVA reçoit une facture sans TVA, en PDF (D3).
4. Chaque paiement d'une facture de PILIQI fait transmettre, par la plateforme de l'éditeur, le statut « Encaissée » à sa date (`facture-electronique.md`, l. 52 à 63), sous Q24.13 a.
5. Une société dont le siège est hors de France n'existe pas dans PILIQI (SIREN, établissements en France) : la mention « Autoliquidation » ne sert pas ; elle reste prévue, sans écran.
6. Règles : `abonnements.md` (LR24.1).

**Ce sur quoi repose la décision (à confirmer)**
- CGI, art. 259, 1°, 294, 296 [S3] ; annexe II, art. 242 nonies A, I, 11°, 11° bis et 12° [S4].
- Le CIBS dans sa version lue [S13] n'a pas encore sa partie sur la TVA en vigueur : le numéro de l'article cité (L. 211-92) vient des règles (`documents-de-vente.md`, l. 80 ; `facture-electronique.md`, l. 79), non relu ; il se relit sur Légifrance avant la mise en production (`outillage.md`, l. 74).

**Questions au professionnel**
- L'établissement d'une société qui reçoit l'abonnement est-il « l'établissement stable auquel les services sont fournis » (règlement d'exécution (UE) n° 282/2011, art. 11 et 22, non relu), ou faut-il prendre le siège pour toute la facture, comme le proposait le plan ?
- Une ligne pour un établissement de Guyane, quand le siège est en métropole, est-elle bien hors du champ de la TVA française ?

**État.** Décision de Claude du 13/12/2026, à confirmer ; corrige le plan (C24.2).
```

### Texte de D3

```markdown
## D3 · La facture électronique de PILIQI, sa réception par la société, et la réception après le départ

**Question.** Comment la facture de PILIQI parvient-elle à la société, comment celle-ci la reçoit-elle dans PILIQI, et que deviennent ses factures reçues après sa résiliation ?

**Décision de Claude.** L'éditeur émet chaque facture de PILIQI par sa plateforme agréée, dès la première facture, à l'adresse SIREN de la société. La société la reçoit comme toute facture d'achat : dans « À attribuer », d'où elle s'importe en charge de « Toute la société ». Une société sans établissement dans un territoire de la TVA reçoit le PDF. Après la résiliation, PILIQI continue de recevoir, en lecture seule, les factures adressées à la société, jusqu'à ce qu'elle ait changé de plateforme et au plus un an.

**Pourquoi**
- Les factures entre assujettis établis en France s'émettent, se transmettent et se reçoivent sous forme électronique, par une plateforme agréée [S3, art. 289 bis, I] ; la réception est obligatoire depuis le 01/09/2026, l'émission au plus tard le 01/09/2027 pour une PME (`facture-electronique.md`, l. 15 et 17). Émettre par la plateforme dès la première facture évite deux circuits.
- Une facture adressée au seul SIREN entre dans « À attribuer » (`facture-electronique.md`, l. 24). L'attribuer à un établissement mettrait sous les yeux de son responsable les lignes des autres établissements (`CLAUDE.md`, « Produit ») ; une charge de « Toute la société » n'est lue que par qui voit la société (`charges-et-tva.md`, l. 14 et 21).
- Une société dont aucun établissement n'est dans un territoire de la TVA n'a pas l'obligation de réception (`facture-electronique.md`, l. 16).
- La réception reste obligatoire tant que la société existe ; un changement de plateforme oblige l'ancienne à des services minimaux d'au moins un an [S3, art. 289 bis, III].

**Ce que PILIQI fait**
1. Chaque facture et chaque avoir de PILIQI se déposent sur la plateforme de l'éditeur (Q24.5) le jour de leur émission ; leur dépôt, leur référence et leurs statuts se gardent sur la facture.
2. Dans « À attribuer », une facture reçue adressée au seul SIREN a, en plus de « Attribuer à », « Importer en charge de toute la société », pour qui peut déposer une charge de « Toute la société » ; pour une facture de PILIQI, le type « Abonnements et logiciels » est proposé.
3. La société lit aussi ses factures de PILIQI dans « Factures de PILIQI » (N24.2), qu'elle les ait importées ou non.
4. Une société hors des territoires de la TVA : la facture n'est pas déposée ; son PDF est dans « Factures de PILIQI » et un e-mail l'annonce (EM24.1) ; l'opération entre dans l'e-reporting de l'éditeur.
5. À la résiliation (D6), le propriétaire lit : « La réception des factures électroniques reste obligatoire pour votre société. Désignez une autre plateforme agréée : jusque-là, et au plus un an, PILIQI continue de recevoir vos factures, que vous lisez ici. » ; les factures reçues s'ajoutent en lecture seule ; un e-mail mensuel le rappelle tant que l'adresse n'a pas changé.
6. « Effacer maintenant » (`donnees-personnelles.md`, l. 48) n'est possible qu'après ce changement, ou à la fin de l'année ; il coupe la connexion à la plateforme d'abord.
7. Règles : `abonnements.md` (LR24.1) ; `facture-electronique.md` (LR24.5).

**Ce sur quoi repose la décision (à confirmer)**
- CGI, art. 289 bis, I et III [S3] ; `facture-electronique.md`, l. 15 à 26.

**Questions au professionnel**
- L'éditeur peut-il émettre ses factures par la plateforme avant le 01/09/2027 vers toute société établie en France ?
- La réception, par PILIQI, des factures d'une société résiliée, en lecture seule, en fait-il encore un service rendu à la société, qui demande un contrat ?

**État.** Décision de Claude du 13/12/2026, à confirmer ; le code attend Q24.5 ; le point 5 suit Q24.12 a.
```

### Texte de D4

```markdown
## D4 · Le paiement de l'abonnement : l'éditeur créancier, par prélèvement SEPA ou par carte chez son prestataire, jamais une carte ni un IBAN dans PILIQI

**Question.** Comment l'éditeur se fait-il payer, sans que PILIQI garde des données de paiement ni devienne un service de paiement, et que se passe-t-il quand un paiement échoue ?

**Décision de Claude.** L'éditeur encaisse ses propres factures, comme créancier, par un prestataire d'encaissement agréé (Q24.4) : prélèvement SEPA de base (CORE) sur un mandat que la société signe sur la page du prestataire, ou carte enregistrée sur cette page ; un virement règle une facture due. La facture vaut notification préalable : elle est émise le 1er et prélevée le 15. PILIQI ne garde que des références : jamais un IBAN entier ni un numéro de carte.

**Pourquoi**
- Recevoir un paiement qui vous est dû n'est pas un service de paiement ; recevoir pour autrui en est un (étude 23, D1, et ses sources ACPR) [S2]. L'éditeur reçoit ce que lui doivent ses clients ; il ne touche jamais l'argent d'une société pour un tiers.
- Le prélèvement SEPA repose sur un mandat, sa référence unique et l'identifiant créancier SEPA du créancier ; le créancier notifie le débiteur au moins 14 jours calendaires avant le paiement, sauf accord, en donnant au moins la date et le montant ; un mandat inutilisé pendant 36 mois devient caduc ; un prélèvement autorisé se fait rembourser dans les huit semaines [S9 ; S8, L. 133-25-1], une opération non autorisée se signale dans les treize mois [S8, L. 133-24].
- Le prélèvement interentreprises (B2B) ne se rembourse pas, mais son mandat doit d'abord être enregistré par la société à sa banque [S10] : une étape que beaucoup de petites sociétés ne savent pas faire ; le prélèvement de base est le plus répandu.
- PILIQI n'a aucun besoin d'un IBAN entier ni d'un numéro de carte : le prestataire les garde, sous ses obligations (`cnil-ref`, [S12] ; délibération n° 2018-303, lue par l'étude 23).

**Ce que PILIQI fait**
1. « Ajouter un moyen de paiement » mène, par un simple lien, à la page du prestataire ; la société y signe le mandat (nom, IBAN, RUM donnée par le prestataire, ICS de l'éditeur) ou enregistre sa carte ; PILIQI reçoit, par une notification signée, la nature, la référence chez le prestataire, la RUM, les quatre derniers chiffres et, pour une carte, le mois d'expiration.
2. La facture imprime « Prélèvement SEPA le 15/MM/AAAA · RUM [RUM] · ICS [ICS de l'éditeur] » ou « Carte •••• 4242 débitée le 15/MM/AAAA » ; l'e-mail de la facture (EM24.1) part le jour de l'émission : il vaut notification préalable.
3. Le 15, la tâche demande au prestataire le prélèvement ou le débit du reste dû ; le paiement s'enregistre à la notification de sa réussite, à la date où les fonds sont mis à la disposition de l'éditeur [S1, L. 441-9, I].
4. Un rejet, un refus de carte, un remboursement demandé dans les huit semaines ou une contestation font revenir la facture « due », avec la date du retour ; le paiement n'est jamais effacé : une ligne de retour le compense (EM24.2). Après un rejet, aucun nouveau prélèvement SEPA ne part d'office : il demanderait une nouvelle notification d'au moins 14 jours, et chaque rejet coûte des frais bancaires à la société ; seule une carte refusée est présentée de nouveau, à J+7 (D5) ; sinon, la société règle par « Régler maintenant » (carte, sur la page du prestataire) ou par virement.
5. Un mandat révoqué par la société chez sa banque, un mandat caduc ou une carte expirée laissent la société sans moyen de paiement : bandeau, « À faire » et e-mail (EM24.8, EM24.9).
6. Un virement : la facture imprime l'IBAN de l'éditeur et sa référence ; l'éditeur l'enregistre (partie 25).
7. Ajouter, changer ou retirer le moyen de paiement : le propriétaire seul, la double authentification redemandée, jamais depuis un poste reconnu ; alerte de sécurité (EM24.12).
8. Règles : `abonnements.md` (LR24.1) ; `connexion-et-securite.md` (LR24.6).

**Ce sur quoi repose la décision (à confirmer)**
- Code monétaire et financier, L. 133-24, L. 133-25, L. 133-25-1 [S8].
- Banque de France, « Le prélèvement SEPA », mis à jour le 15/09/2026 [S9] ; La Banque Postale, prélèvement interentreprises [S10, lu en résumé].
- Règlement (UE) n° 260/2012 : non relu, EUR-Lex refusant la lecture [S15] ; lu par l'étude 23 (art. 5 et annexe).
- Étude 23, D1, pour la qualité de créancier hors des services de paiement [S2].

**Questions au professionnel**
- La facture émise le 1er, envoyée par e-mail, vaut-elle notification préalable d'un prélèvement du 15 ?
- Faut-il prévoir le prélèvement interentreprises pour les sociétés qui le demandent ?

**État.** Décision de Claude du 13/12/2026, à confirmer ; le code attend Q24.4, avec le nom du prestataire.
```

### Texte de D5

```markdown
## D5 · Retard, impayé, suspension et résiliation par l'éditeur ; ce qu'un impayé ou une limite ne bloque jamais

**Question.** Que fait PILIQI d'une facture non payée à son échéance, quand peut-il suspendre puis résilier, et qu'est-ce qui reste toujours possible ?

**Décision de Claude.** Une facture non payée le 15 est « en retard » ; elle porte les pénalités et l'indemnité de 40 €, que PILIQI ne réclame pas de lui-même (Q24.7 a). Après une relance le lendemain de l'échéance et une autre sept jours après, une mise en demeure part le 15e jour ; la société est suspendue pour impayé le 30e jour après l'échéance, jamais moins de huit jours après la mise en demeure, et la suspension se lève d'elle-même au paiement du reste dû. Après trois mois de suspension pour impayé, l'éditeur peut résoudre le contrat, après une nouvelle mise en demeure. Ni un impayé, ni une suspension, ni une limite de formule ne bloque ce qui survit à la lecture seule (`societe-et-etablissements.md`, l. 19), ni la consultation, ni l'export, ni le départ ; la déclaration de TVA (CA3) et les charges s'arrêtent, comme à toute suspension, et la société déclare sa TVA hors de PILIQI.

**Pourquoi**
- Les pénalités sont exigibles le jour suivant la date de règlement, sans rappel ; leur taux ne peut être inférieur à trois fois le taux d'intérêt légal ; l'indemnité forfaitaire est de 40 € [S1, L. 441-10, II ; D. 441-5]. PILIQI imprime déjà « 3 fois le taux d'intérêt légal » sur les factures des sociétés (`documents-de-vente.md`, l. 45).
- Une partie peut refuser d'exécuter son obligation si l'inexécution de l'autre est suffisamment grave, ou suspendre la sienne en le notifiant [S6, art. 1219 et 1220].
- La résolution se fait par notification après une mise en demeure qui l'annonce expressément [S6, art. 1224 à 1226].
- Rompre sans préavis écrit une relation commerciale établie engage son auteur, sauf inexécution de l'autre partie [S1, L. 442-1, II] ; un contrat à durée indéterminée se termine avec un préavis raisonnable [S6, art. 1211].
- Les obligations de la société survivent à sa lecture seule (`societe-et-etablissements.md`, l. 19) ; l'export complet se livre dans les 30 jours (`outillage.md`, l. 73).

**Ce que PILIQI fait**
1. Le lendemain de l'échéance (J+1) : EM24.3 au propriétaire et aux administrateurs de tous les établissements ; bandeau dans l'espace de la société ; « À faire ».
2. J+7 : nouvelle tentative de la carte seulement, quand le prestataire le permet, jamais un nouveau prélèvement SEPA d'office (D4), et EM24.4.
3. J+15 : mise en demeure (EM24.5), qui dit le montant, la date de la suspension et sa cause : « À défaut de paiement avant le JJ/MM, votre société sera suspendue : ses établissements passeront en lecture seule. »
4. J+30, et au moins huit jours après la mise en demeure : suspension pour impayé, notifiée (EM24.6) ; elle a les effets de `societe-et-etablissements.md`, l. 18 à 21 ; aucun jour n'est compté pendant la suspension.
5. La suspension se lève au paiement confirmé du reste dû, d'elle-même, le jour même (EM24.7) ; une suspension décidée par l'éditeur ne se lève que par lui.
6. Après trois mois de suspension pour impayé : mise en demeure de résolution (EM24.5, variante), puis, faute de paiement, résolution notifiée ; la société devient « Résiliée · conservation légale » (étude 21, D9) ; la créance reste due.
7. Résiliation par l'éditeur sans faute de la société (fin du service, par exemple) : préavis écrit d'au moins six mois, et l'export complet offert à chaque société.
8. Toujours possible, en toute situation : clôture de caisse et ticket Z, e-reporting, réception des factures, reçu de rétractation, consultation et téléchargement de tout document, registre et journal, export complet, départ et attestation, réponse à une demande d'une personne, effacements à leur terme, gestion de l'équipe, paiement du reste dû.
9. Règles : `abonnements.md` (LR24.1).

**Ce sur quoi repose la décision (à confirmer)**
- Code de commerce, L. 441-10, II, D. 441-5, L. 442-1, II [S1].
- Code civil, art. 1211, 1219, 1220, 1224 à 1226 [S6].

**Questions au professionnel**
- Une suspension de l'accès, avec lecture seule, est-elle une « suspension de l'exécution » proportionnée à un impayé de trente jours ?
- Un préavis de six mois suffit-il pour une fin du service à toutes les sociétés ?

**État.** Décision de Claude du 13/12/2026, à confirmer ; les délais suivent Q24.6 a, le non-recouvrement d'office des pénalités Q24.7 a.
```

### Texte de D6

```markdown
## D6 · Le contrat d'abonnement en ligne : conditions acceptées, prix vu avant l'engagement, durée indéterminée, résiliation à tout moment, prix changé avec préavis

**Question.** Comment l'abonnement se conclut-il en ligne, combien de temps dure-t-il, comment la société le termine-t-elle, et comment l'éditeur change-t-il son prix ? Une petite entreprise a-t-elle les droits d'un consommateur ?

**Décision de Claude.** Les conditions générales acceptées à l'inscription comprennent une partie « Abonnement » ; l'abonnement commence le jour de la validation, après un écran qui en montre le prix, et dure sans terme fixé. La société le résilie à tout moment, en ligne, sans frais ni préavis. Un changement de prix s'annonce par e-mail trois mois avant (Q24.10 a), et la société peut résilier sans frais jusque-là. Aucun droit de rétractation ni aucune règle de la reconduction ne s'impose ; PILIQI offre quand même la résiliation en ligne.

**Pourquoi**
- Des conditions générales n'ont effet que portées à la connaissance de l'autre partie et acceptées [S6, art. 1119] ; le contrat en ligne demande des stipulations conservables et reproductibles, les étapes, la correction des erreurs, la langue, l'archivage, la vérification du détail et du prix total avant l'acceptation, et un accusé de réception [S6, art. 1127-1 et 1127-2], auxquels on peut déroger entre professionnels [art. 1127-3] ; PILIQI les applique déjà (CG1 à CG6).
- Un contrat à durée indéterminée se termine à tout moment, avec le préavis prévu ou un préavis raisonnable [S6, art. 1211].
- Le droit de rétractation et le contrat à distance visent le consommateur [S7, L. 221-1] ; leur extension au professionnel de cinq salariés au plus ne vaut que pour un contrat conclu hors établissement [S7, L. 221-3], ce que n'est pas une inscription en ligne. Les règles de la reconduction et de la résiliation en ligne ne visent que le consommateur et le non-professionnel, personne morale qui n'agit pas à des fins professionnelles [S7, article liminaire, L. 215-1, L. 215-1-1, L. 215-3].
- Dans un contrat d'adhésion, une clause non négociable qui crée un déséquilibre significatif est réputée non écrite [S6, art. 1171] ; entre professionnels, soumettre l'autre partie à un tel déséquilibre engage son auteur [S1, L. 442-1, I, 2°]. Une hausse imposée sans préavis ni faculté de partir en serait une ; dans un contrat de prestation, le prix fixé par le créancier se motive en cas de contestation [S6, art. 1165].
- La société peut résilier sans frais quand un sous-traitant change (`donnees-personnelles.md`, l. 37).

**Ce que PILIQI fait**
1. Les conditions générales gagnent une partie « Abonnement » (CG24.1 à CG24.10), versionnée comme le reste (`comptes-et-equipe.md`, l. 20 à 25).
2. Avant la validation, la page « Vérification » dit : « Rien n'est facturé avant la validation de votre société. » ; la validation ouvre l'écran « Votre abonnement commence » (E24.1) : formule, prix HT et TTC par établissement et par mois, établissements comptés dès ce jour, date de la première facture, moyen de paiement à ajouter.
3. La société n'a rien à signer de plus : l'abonnement commence à la validation, dont le code fait la preuve ; l'e-mail de la validation en accuse réception, avec le prix et la version des conditions.
4. « Résilier l'abonnement » (N24.4) : le propriétaire seul, la double authentification redemandée, le nom de la société retapé ; la résiliation prend effet à la fin du jour choisi, aujourd'hui ou plus tard (Q24.8 a) ; un e-mail la confirme, avec la date de fin et ses effets (EM24.10) ; la société devient « Résiliée · conservation légale » (étude 21, D9).
5. Un changement de prix : une nouvelle formule, aux dates de validité, jamais un prix modifié ; e-mail aux propriétaires trois mois avant, bandeau, « À faire » ; une résiliation avant la date est sans frais.
6. « Réactiver l'abonnement » : une société résiliée et non effacée, ou suspendue pour impayé après paiement, reprend son abonnement le jour même ; une société révoquée, jamais.
7. Règles : `abonnements.md` (LR24.1) ; `comptes-et-equipe.md` (LR24.9).

**Ce sur quoi repose la décision (à confirmer)**
- Code civil, art. 1119, 1125 à 1127-4, 1165, 1171, 1211 [S6] ; les art. 1127-5 et 1127-6 n'existent pas dans la version lue.
- Code de la consommation, article liminaire, L. 215-1 à L. 215-5, L. 221-1, L. 221-3 [S7].
- Code de commerce, L. 442-1, I, 2° [S1].

**Questions au professionnel**
- L'abonnement commencé à la validation, sans nouvelle acceptation, satisfait-il l'article 1127-2, la société ayant vu le prix à l'inscription et le revoyant à la validation ?
- Trois mois de préavis pour un changement de prix suffisent-ils à écarter le déséquilibre significatif ?

**État.** Décision de Claude du 13/12/2026, à confirmer ; le prix et la formule attendent Q24.1.
```

### Texte de D7

```markdown
## D7 · Les factures de PILIQI et les données de facturation : dix ans, même après le départ

**Question.** Combien de temps l'éditeur garde-t-il ses factures, ses avoirs, ses paiements et les données de facturation d'une société, et qui les lit après le départ ?

**Décision de Claude.** L'éditeur garde ses factures, ses avoirs, leurs paiements et les références du moyen de paiement dix ans après la fin de l'exercice de l'éditeur où ils sont nés ; ils sont ses propres pièces et survivent à « Effacer maintenant ». La société les lit dans « Factures de PILIQI » tant qu'elle n'est pas effacée ; après, l'éditeur les lui remet sur demande.

**Pourquoi**
- Les pièces justificatives se gardent dix ans [S1, L. 123-22]. Le Livre des procédures fiscales, dans sa copie lue, dit six ans [S5, L. 102 B] ; `cahier/4` · S11 cite dix ans par la loi n° 2026-534 : dix ans couvrent les deux (C24.7).
- « PILIQI ne garde que ses propres pièces » après l'effacement (`donnees-personnelles.md`, l. 48 ; `cahier/4` · S11 : « ses factures d'abonnement, sa comptabilité »).
- Les données de facturation d'une société qui sont des données personnelles (un entrepreneur individuel, le nom de qui signe le mandat) se traitent pour exécuter le contrat et respecter une obligation légale [S11, art. 6, 1, b et c], par l'éditeur responsable de traitement ; elles se gardent le temps de la relation, puis en archive pour la durée légale [S12].

**Ce que PILIQI fait**
1. `factures_editeur`, `lignes_facture_editeur`, `paiements_factures_editeur`, `relances_factures_editeur` et `moyens_paiement_abonnement` n'entrent jamais dans la fonction unique des effacements d'une société (étude 21, IL21.4) avant leur terme de dix ans ; au terme, la fonction les efface, une portée à la fois.
2. Après « Effacer maintenant », la ligne de la société garde son SIREN (`donnees-personnelles.md`, l. 48) : les factures de PILIQI y restent attachées.
3. La politique de confidentialité nomme ce traitement (PC24.1, PC24.2).
4. Règles : `abonnements.md` (LR24.1) ; `caisse-et-clotures.md`, « Seules s'effacent » (LR24.7).

**Ce sur quoi repose la décision (à confirmer)**
- Code de commerce, L. 123-22 [S1] ; Livre des procédures fiscales, L. 102 B [S5] ; RGPD, art. 6, 1, b et c [S11] ; CNIL, référentiel « gestion des activités commerciales » [S12].

**Questions au professionnel**
- La loi n° 2026-534 porte-t-elle bien le délai de L. 102 B à dix ans, et à quelle date ?

**État.** Décision de Claude du 13/12/2026, à confirmer.
```

### Compléments d'entrées existantes de `cahier/4`

| Entrée | Complément |
|---|---|
| S11 (l. 144 à 175, départ d'une société) | « Ses factures d'abonnement » se gardent dix ans avec leurs paiements, leurs avoirs et les références du moyen de paiement (D7) ; l'export et le départ ne dépendent jamais du paiement (D5) ; la réception des factures continue jusqu'au changement de plateforme, au plus un an (D3) |
| R84 (connexion à la plateforme agréée de la société) | « Effacer maintenant » coupe la connexion d'abord, et pas avant le changement de plateforme ou la fin de l'année (D3) |
| l. 7164 (coût du partenaire EDI) | Le coût est compris dans la formule, sans ligne à part (Q24.1 a, idée 117 a) |

### Lignes du tableau récapitulatif

| Repère | Sujet | Décision | Règles | Maquette |
|---|---|---|---|---|
| D1 | Factures de PILIQI | L'éditeur émet le 1er le mois écoulé ; une ligne par établissement compté ; série par société ; mentions ; échéance le 15 ; avoir | LR24.1 | N24.2, N24.6 |
| D2 | TVA de l'abonnement | Territoire de chaque établissement compté ; 20 %, 8,5 %, hors champ avec mention ; statut « Encaissée » | LR24.1 | N24.6 |
| D3 | Facture électronique | Par la plateforme de l'éditeur dès la première ; « Importer en charge de toute la société » ; PDF hors territoires ; réception après le départ | LR24.1, LR24.5 | E24.7, N24.2, N24.4 |
| D4 | Paiement | Créancier ; SEPA de base ou carte chez le prestataire ; facture = notification ; prélevé le 15 ; aucune carte ni IBAN | LR24.1, LR24.6 | N24.3 |
| D5 | Impayé | Relances, mise en demeure, suspension au 30e jour, levée au paiement, résolution après trois mois ; obligations jamais bloquées | LR24.1 | E24.2, E24.6 |
| D6 | Contrat en ligne | Prix vu à la validation ; durée indéterminée ; résiliation en ligne à tout moment ; prix changé avec trois mois de préavis | LR24.1, LR24.9 | E24.1, E24.9, N24.4, N24.5 |
| D7 | Conservation | Dix ans, même après l'effacement ; politique de confidentialité | LR24.1, LR24.7 | N24.2 |

## 5. Questions à l'éditeur

Chaque question porte une option a recommandée, la plus sûre, qui s'applique sans réponse. Q24.1 (les prix, décision commerciale de l'éditeur), Q24.4 (le prestataire d'encaissement) et Q24.5 (la plateforme agréée de l'éditeur) touchent une décision écrite (`outillage.md`, l. 27 et 28) ou une décision qui n'appartient qu'à l'éditeur : elles restent ouvertes pour le code ; leur option a ne vaut que pour les images et le projet de page publique. Les autres s'appliquent sans réponse, dès l'accord de ces trois-là.

### Q24.1 · Quelle formule et quel prix ?

**Écrans.** E24.1, E24.5, N24.1, N24.6, N24.7 ; section 10.

**Le contexte.** La feuille de route parle de « plans, limites, fonctionnalités par plan » ; le plan (QE1) recommandait trois formules pour les entreprises et une pour les cabinets, sans limite de fonctionnalités ; les idées 113, 114 et 117 demandent un prix HT et TTC par établissement et par mois, tout compris. Une limite ne doit jamais bloquer une obligation légale (D5) : chaque limite ajoute des états, des refus et des tests. Le courrier recommandé (environ 8,60 €, notes T100.4) et le partenaire EDI (`cahier/4`, l. 7164) sont des coûts de l'éditeur. Prix lus le 13/12/2026 sur le site de chaque éditeur [S16] : Tactill, caisse seule, 29, 49 ou 69 € HT par caisse et par mois, sans engagement ; Evoliz, facturation (plateforme agréée comprise), 29 ou 49 € HT par mois pour un utilisateur, 9 € par utilisateur de plus ; Pennylane, 7 à 79 € HT par mois pour un utilisateur, sans engagement, plateforme agréée comprise ; SumUp, Caisse Plus, 49 € HT par mois (`cahier/9`, étude des sites de caisse, l. 36, lu à sa date). PILIQI réunit la caisse sécurisée, la facturation, la facture électronique et la comptabilité, sans limite de comptes ni de caisses.

**Les options.**
- **a. Recommandée : une seule formule, 49 € HT par établissement compté et par mois, tout compris.** Au jour près ; caisses, comptes, documents, plateforme agréée, courrier recommandé de la vérification, export au départ compris ; aucune limite ; le même prix pour un établissement d'un cabinet. Soit 58,80 € TTC en métropole, 53,17 € TTC à La Réunion, 49,00 € en Guyane ; une société de trois établissements paie 147 € HT (176,40 € TTC) par mois.
  - Conséquences : aucun état de limite à dessiner ni à tester ; un seul prix à dire ; une société qui ouvre un établissement sait ce qu'il coûte ; le prix d'un petit commerce à une caisse est celui d'une caisse seule chez un concurrent.
- **b. Deux ou trois formules, avec des limites (comptes, caisses, modules).**
  - Conséquences : les états « limite proche » et « limite atteinte », les refus et leurs tests ; chaque limite à confronter à la liste de D5 ; une page publique plus longue.
- **c. Un prix par société, plus un prix par établissement.**
  - Conséquences : une société d'un établissement paie plus qu'en a ; la ligne de la société sur chaque facture.

**État.** Reste ouverte pour le code ; l'option a ne vaut que pour les images. Le prix réel se dit avec l'accord ; les idées de la page publique (section 10) ne sont qu'un projet, qui le reprendra.

### Q24.2 · Une période d'essai ?

**Écrans.** E24.1, N24.1 ; section 10 (idée 115).

**Le contexte.** Avant la validation par le code du courrier, la société configure tout, sans aucune opération réelle (`inscription-et-verification.md`, l. 48) : quelques jours à trente jours. La démonstration publique montre PILIQI sans inscription (`demonstration.md`). Les trois logiciels lus offrent quinze jours d'essai [S16], mais ils permettent des ventes réelles dès l'inscription.

**Les options.**
- **a. Recommandée : pas d'essai ; rien n'est facturé avant la validation, puis au jour près.** « Configurez votre société gratuitement pendant que la lettre arrive. » (étude des sites, R14.)
  - Conséquences : aucun état d'essai ; la première facture compte les jours depuis la validation ; une société qui part dans le mois ne paie que ses jours.
- **b. Le premier mois après la validation offert.**
  - Conséquences : un état « offert jusqu'au JJ/MM » ; une ligne à zéro sur la première facture.
- **c. Quinze jours d'essai après la validation.**
  - Conséquences : idem, plus court ; des ventes réelles pendant l'essai, à facturer ou non.

**État.** S'applique sans réponse.

### Q24.3 · Le cabinet paie-t-il pour ses clients ?

**Écrans.** R24.1, N24.1 ; section 10 (idée 119).

**Le contexte.** `cabinets.md`, l. 119, renvoie ici l'abonnement du cabinet et « la facturation des clients qu'il invite ou qui le rejoignent par la déclaration de leur expert-comptable ». Le plan (QE2) recommandait que le cabinet puisse payer un forfait par client invité, accepté par le client, sa facture ne montrant que le nom du client. Avec un prix par établissement, un montant par client révèle le nombre de ses établissements comptés. L'expert-comptable déclaré n'a pas toujours de cabinet inscrit : il ne pourrait pas payer (2.1).

**Les options.**
- **a. Recommandée : chaque société paie son propre abonnement.** Le cabinet paie ses établissements ; un client invité ou venu par la déclaration de son expert-comptable paie les siens, comme toute société.
  - Conséquences : aucune facture ne parle d'une autre société ; parité entre cabinet lié et expert-comptable déclaré ; aucun écran de plus.
- **b. Le cabinet peut payer l'abonnement d'un client qui l'accepte, au forfait par client.** La facture du cabinet porte une ligne par client payé (nom et forfait, jamais ses établissements) ; le client lit « Abonnement payé par [cabinet] » ; à la fin du lien ou au refus du cabinet, le client paie lui-même dès le jour suivant.
  - Conséquences : un geste d'acceptation, un état de plus, la table du payeur ; une lecture hors portée (IL24.5).
- **c. Un prix réduit pour un client lié à un cabinet.**
  - Conséquences : le prix dépend d'un lien qui peut finir ; un changement de prix à chaque lien et fin de lien.

**État.** S'applique sans réponse.

### Q24.4 · Quel prestataire d'encaissement pour l'éditeur ?

**Écrans.** N24.3 ; EM24.1, EM24.2.

**Le contexte.** L83 attend « le choix de l'éditeur : prestataire de paiement des abonnements » ; le plan (QE6) recommandait le prélèvement SEPA d'abord, la carte ensuite, chez un établissement de paiement agréé. C'est un service extérieur qui reçoit des données (`outillage.md`, l. 27). Aucune carte ni aucun IBAN ne doit entrer dans PILIQI (D4).

**Les options.**
- **a. Recommandée : un seul établissement de paiement agréé (ACPR, ou agréé dans l'Espace économique européen et passeporté), qui offre le prélèvement SEPA de base et la carte sur ses pages hébergées.** Mandats signés chez lui ; notifications signées ; données dans l'Union européenne.
  - Conséquences : un pilote, des tests, un suivi ; la société choisit SEPA ou carte.
- **b. Le prélèvement SEPA par la banque de l'éditeur, sans prestataire.** Mandats signés dans PILIQI, fichiers remis à la banque.
  - Conséquences : PILIQI garderait l'IBAN entier et le mandat ; ni carte ni notification ; plus de code et de risques.
- **c. Le virement seul.**
  - Conséquences : chaque facture à rapprocher à la main ; plus d'impayés.

**État.** Reste ouverte pour le code ; l'option a ne vaut que pour les images. L'accord se dit avec le nom du prestataire.

### Q24.5 · Quelle plateforme agréée pour les factures de l'éditeur ?

**Écrans.** N24.2 (statut de transmission).

**Le contexte.** L83 attend la « plateforme agréée des factures de l'éditeur » ; QE13 du plan recommandait celle que les sociétés utilisent, l'éditeur comme émetteur. SUPER PDP est la plateforme des sociétés (`facture-electronique.md`, l. 14) ; l'éditeur, lui, contracte en son nom.

**Les options.**
- **a. Recommandée : SUPER PDP, par un compte de l'éditeur à son nom, distinct de ceux des sociétés.**
  - Conséquences : le même pilote ; aucune donnée d'une société ne passe par le compte de l'éditeur, ni l'inverse.
- **b. Une autre plateforme agréée.**
  - Conséquences : un second pilote, d'autres tests.

**État.** Reste ouverte pour le code ; l'option a ne vaut que pour les images.

### Q24.6 · Les délais de l'impayé

**Écrans.** E24.2, E24.6, N24.1 ; EM24.3 à EM24.7.

**Le contexte.** Le plan suspend quinze jours après le rejet (C24.3). Le Code civil demande une inexécution suffisamment grave et une notification (D5). Une suspension met tous les établissements en lecture seule : plus aucune vente.

**Les options.**
- **a. Recommandée : relance J+1 et J+7, mise en demeure J+15, suspension J+30 (au moins huit jours après la mise en demeure), résolution possible après trois mois de suspension, après une nouvelle mise en demeure.**
  - Conséquences : un mois de ventes au plus sans paiement ; aucune suspension sans avertissement écrit.
- **b. Suspension J+15, comme le plan.**
  - Conséquences : moins de risque pour l'éditeur ; une société qui change de banque peut être suspendue sans l'avoir vu.
- **c. Aucune suspension, seulement des relances.**
  - Conséquences : l'impayé dure ; la créance se recouvre hors de PILIQI.

**État.** S'applique sans réponse.

### Q24.7 · Les pénalités et l'indemnité de 40 €

**Écrans.** N24.2, N24.6.

**Le contexte.** Elles s'impriment sur chaque facture [S1, L. 441-9, I] et sont dues de plein droit [L. 441-10, II]. Les réclamer à chaque retard d'un jour heurterait des sociétés dont le prélèvement a seulement échoué.

**Les options.**
- **a. Recommandée : imprimées, jamais ajoutées d'office ; l'éditeur peut les réclamer pour une facture (partie 25).**
  - Conséquences : rien à calculer ; la créance reste entière.
- **b. Ajoutées d'office sur la facture suivante.**
  - Conséquences : une ligne de pénalités, son calcul au taux légal du semestre, ses litiges.

**État.** S'applique sans réponse.

### Q24.8 · Quand prend effet la résiliation par la société ?

**Écrans.** N24.4 ; EM24.10.

**Le contexte.** Le plan résilie à la fin du mois en cours (C24.4). Le compte est au jour près : rien n'oblige à attendre la fin du mois.

**Les options.**
- **a. Recommandée : à la fin du jour que choisit le propriétaire, aujourd'hui ou plus tard ; les jours comptés s'arrêtent ce jour-là ; la dernière facture part le 1er du mois suivant.**
  - Conséquences : la société ne paie que ses jours ; le départ commence aussitôt (étude 21, D9).
- **b. À la fin du mois en cours.**
  - Conséquences : des jours payés sans usage ; une date de fin à expliquer.

**État.** S'applique sans réponse.

### Q24.9 · Quel calendrier compte les jours ?

**Écrans.** N24.1, N24.6.

**Le contexte.** Le calendrier d'un établissement est celui de son territoire (`CLAUDE.md`) ; la société et l'éditeur suivent Paris (`outillage.md`, l. 40 à 47). La Réunion est à UTC+4, la Guadeloupe à UTC−4 : un même instant de fermeture tombe sur deux jours différents selon le calendrier.

**Les options.**
- **a. Recommandée : un jour compte quand l'établissement a été dans une période d'activité à un moment quelconque de ce jour, au calendrier de son territoire ; le mois facturé est celui de ce calendrier.**
  - Conséquences : le jour de la fermeture compte, celui de la réouverture aussi ; la facture dit les dates que l'établissement a vécues.
- **b. Le calendrier de Paris pour tous.**
  - Conséquences : un établissement de Guadeloupe fermé un soir peut voir compter le lendemain.

**État.** S'applique sans réponse.

### Q24.10 · Le préavis d'un changement de prix

**Écrans.** E24.6, N24.1 ; EM24.11.

**Le contexte.** Aucune loi ne fixe de préavis entre professionnels ; une hausse sans préavis ni faculté de partir créerait un déséquilibre significatif (D6).

**Les options.**
- **a. Recommandée : trois mois, par e-mail et bandeau ; résiliation sans frais jusque-là ; aucune hausse dans les douze mois qui suivent la validation.**
  - Conséquences : chaque société a le temps de comparer ; l'éditeur prévoit ses hausses un trimestre avant.
- **b. Un mois.**
  - Conséquences : plus de souplesse pour l'éditeur ; plus de risque de contestation.

**État.** S'applique sans réponse.

### Q24.11 · Un cabinet dont tous les établissements sont fermés est-il facturé ?

**Écrans.** N24.1 (cabinet) ; R24.2.

**Le contexte.** La feuille de route dit « société sans établissement, hors un cabinet, jamais facturée », écrit avant la décision du 08/12/2026 qui donne à chaque cabinet un établissement (C24.1). Un cabinet aux établissements fermés garde ses liens et lit ses clients.

**Les options.**
- **a. Recommandée : oui, d'un établissement, tant qu'il a au moins un lien actif ; la ligne s'appelle « Espace du cabinet ».**
  - Conséquences : suit le texte de la feuille de route ; un cabinet sans lien ni établissement ouvert ne paie rien.
- **b. Non : comme toute société, rien n'est compté sans établissement ouvert.**
  - Conséquences : un cabinet peut servir ses clients sans payer.

**État.** S'applique sans réponse.

### Q24.12 · Les factures reçues après la résiliation

**Écrans.** N24.4, E24.10 ; EM24.10.

**Le contexte.** La réception reste obligatoire pour la société ; l'ancienne plateforme garde des services minimaux un an quand on en change [S3, art. 289 bis, III] (D3).

**Les options.**
- **a. Recommandée : PILIQI continue de recevoir, en lecture seule, jusqu'au changement de plateforme de la société, au plus un an ; « Effacer maintenant » attend ce changement ou la fin de l'année.**
  - Conséquences : aucune facture perdue ; un e-mail mensuel de rappel ; un an de lecture seule de plus au plus.
- **b. La connexion se coupe à la résiliation.**
  - Conséquences : des factures rejetées ou perdues pour la société qui n'a pas encore changé.

**État.** S'applique sans réponse.

### Q24.13 · L'éditeur opte-t-il pour la TVA d'après les débits ?

**Écrans.** N24.6.

**Le contexte.** Sans option, la TVA de l'éditeur est exigible à chaque encaissement et la plateforme transmet le statut « Encaissée » ; avec l'option, la mention s'imprime [S4, 11° bis] et aucun statut d'encaissement n'est dû. C'est le choix fiscal de l'éditeur.

**Les options.**
- **a. Recommandée : pas d'option ; statut « Encaissée » transmis à chaque paiement.**
  - Conséquences : le même circuit que les sociétés de services (`facture-electronique.md`, l. 52 à 63).
- **b. Option pour les débits.**
  - Conséquences : la mention sur chaque facture ; la TVA due dès l'émission, même impayée.

**État.** S'applique sans réponse.

## 6. Écrans

### Ce qui vaut pour tous les écrans de la partie (dit ici une seule fois)

- Les écrans nouveaux suivent le style nouveau de `ecrans.md` (modules 1 et 2), en clair et en sombre, à 1 280 et à 390 px ; les écrans existants gardent leur aspect.
- Tout est dans l'espace de la société (ou du cabinet, pour son propre abonnement), jamais dans un établissement : aucun écran d'un établissement ne montre l'abonnement, une facture de PILIQI ni le moyen de paiement ; seul le bandeau de la lecture seule y paraît, sans montant ni nom d'un autre établissement.
- Le propriétaire et l'administrateur de tous les établissements voient le menu « Abonnement » ; seul le propriétaire en voit les boutons (moyen de paiement, résilier, réactiver) ; un bouton suit la garde de son geste (`ecrans.md`, l. 62) ; une adresse ouverte par un autre compte rend « Cette page n'est pas ouverte à votre compte. ».
- Une facture, un avoir, un moyen de paiement se désignent par leur uuid dans chaque adresse et chaque geste ; une ligne d'une autre société rend « Page introuvable. ».
- Ajouter, changer ou retirer le moyen de paiement, résilier et réactiver redemandent la double authentification, même sur un appareil de confiance ; depuis un poste reconnu, les boutons ne se montrent pas et le serveur refuse : « L'abonnement ne se gère pas depuis un poste reconnu. ».
- Chaque geste qui ne change que l'affichage (onglet, filtre, détail d'une ligne, calcul du montant prévu sur la page publique) n'appelle jamais le serveur (protocole, point 8).
- Les montants sont HT et TTC, en euros, au centime ; les dates de jours comptés au calendrier du territoire de chaque établissement (Q24.9) ; les autres instants à l'heure de Paris.
- Toute la partie vient sous Q24.1, Q24.4 et Q24.5 : ses images se dessinent avec l'option a, un prix de 49 € HT marqué « Prix fictif », un prestataire nommé « Prestataire d'encaissement (fictif) » ; le code attend l'accord.

### Écrans existants complétés

#### E24.1 · Vérification de la société, validée : la carte « Votre abonnement commence »

- **Image « Tel qu'il est »** : `en-cours/images-module-2/V3-verification-valide-clair-1280.webp` (vue).
- **Tel qu'il est** : bandeau vert « Votre société est validée — Les ventes, factures et encaissements réels sont ouverts dans vos établissements. » ; titre « Vérification de la société », pastille « Validée le 06/12/2027 » ; carte « Votre courrier » (quatre étapes datées) ; carte « Ce que la validation ouvre » (trois lignes cochées) ; menu de la société.
- **Ajout** : sous « Ce que la validation ouvre », une carte « Votre abonnement commence », pour le propriétaire et l'administrateur de tous les établissements :
  - « Depuis le 06/12/2027, PILIQI compte vos établissements ouverts : [prix] HT ([prix TTC] TTC) par établissement et par mois, au jour près. » ;
  - « Établissements comptés aujourd'hui : 2 » et la liste (nom, code) ;
  - « Première facture le 01/01/2028, pour les jours du 06/12 au 31/12. » ;
  - sans moyen de paiement : « Ajoutez un moyen de paiement avant le 15/01/2028. » et le bouton « Ajouter un moyen de paiement » (propriétaire seul, N24.3) ;
  - un lien « Voir votre abonnement » (N24.1) et « Lire les conditions de l'abonnement » (PDF de la version acceptée).
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : `abonnements` (societe_id, une ligne) ; `periodes_activite` (societe_id, fin) où fin est nul.

#### E24.2 · Société suspendue : la cause, « Régler maintenant », les factures

- **Image « Tel qu'il est »** : `en-cours/images-module-2/S1-societe-suspendue-clair-1280.webp` (vue).
- **Tel qu'il est** : pastille « Suspendue » ; bandeau rouge « Votre société est suspendue — Tous vos établissements sont en lecture seule… » ; cartes « Ce qui reste possible » et « Ce qui est arrêté » ; « Une question sur la suspension ? Contacter l'éditeur » ; menu de la société.
- **Ajout** :
  - suspendue pour impayé : la pastille devient « Suspendue pour impayé » ; sous le bandeau, « [montant] TTC restent dus depuis le 15/MM/AAAA (factures [numéros]). Votre société reprend dès que le paiement est confirmé. » et, pour le propriétaire, « Régler maintenant » (N24.3, paiement du reste dû par carte ou prélèvement, ou les coordonnées du virement) ; pour l'administrateur : « Seul le propriétaire peut régler. » ;
  - suspendue par l'éditeur : « Suspendue par l'éditeur le JJ/MM/AAAA. » sans bouton de paiement ; « Contacter l'éditeur » reste ;
  - dans « Ce qui reste possible » : « Payer votre abonnement et télécharger vos factures de PILIQI » ; « Recevoir vos factures d'achat » ;
  - dans « Ce qui est arrêté » : « Préparer, faire valider ou déposer une déclaration de TVA, déposer une charge » (F24.1).
- **Changé** : la ligne « Clôturer vos caisses, déposer et faire valider vos déclarations de TVA » devient « Clôturer vos caisses ; vos déclarations de TVA se déposent hors de PILIQI pendant la suspension » (F24.1, règle `societe-et-etablissements.md`, l. 19).
- **Retiré** : rien d'autre.
- **Vitesse** : `abonnements` (une ligne) ; `factures_editeur` (societe_id) où payee_le est nul.

#### E24.3 · Société résiliée : « Résiliée · conservation légale », factures, réception, réactivation

- **Image « Tel qu'il est »** : `en-cours/images-module-2/S2-societe-resiliee-clair-1280.webp` (vue).
- **Tel qu'il est** : pastille « Résiliée le 30/11/2027 » ; bandeau gris « Votre abonnement est résilié — La société reste en lecture seule : documents, registres et journaux se conservent 10 ans et se téléchargent. Aucune vente, aucun e-mail aux clients. » ; carte « Télécharger vos documents » et son bouton ; menu de la société.
- **Ajout** :
  - la pastille « Résiliée · conservation légale » (étude 21, D9) à côté de la date ;
  - une carte « Vos factures de PILIQI » : le reste dû s'il y en a (« [montant] TTC restent dus : votre départ et vos téléchargements n'en dépendent pas. »), le lien vers N24.2 ;
  - une carte « Vos factures d'achat » : « La réception des factures électroniques reste obligatoire. Désignez une autre plateforme agréée : jusqu'au JJ/MM/AAAA au plus tard, PILIQI continue de recevoir vos factures, en lecture seule. » (D3, Q24.12) ;
  - le lien vers « Après votre départ » (N21.8 de l'étude 21) ;
  - pour le propriétaire, tant que la société n'est pas effacée : « Réactiver l'abonnement » (N24.5).
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : comme E24.2.

#### E24.4 · Menu de la société : « Abonnement »

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/105-etablissements.webp` (vue : son menu de gauche).
- **Tel qu'il est** : Tableau de bord, Cabinet comptable, Comptes, Vérification, Identité, « Magasins » (mot de l'image ; « Établissements » dans les images du module 1), Paramètres fiscaux, Les caisses, Charges, TVA, Télécharger les documents, Journal d'audit ; puis « Avec votre cabinet ».
- **Ajout** : « Abonnement », après « Journal d'audit », pour le propriétaire et l'administrateur de tous les établissements ; sa page a deux onglets, « Abonnement » (N24.1) et « Factures de PILIQI » (N24.2). Dans l'espace du cabinet, le même lien (R24.2).
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : aucune lecture (le menu suit la garde, `ecrans.md`, l. 67).

#### E24.5 · Établissements : ce que coûte un établissement créé, fermé ou rouvert

- **Image « Tel qu'il est »** : `en-cours/images-module-1/A-etablissements-clair-1280.png` et `en-cours/images-module-1/A-creation-clair-1280.png` (non ouvertes).
- **Tel qu'il est** : la liste des établissements et leur état ; la création en étapes ; la fermeture et la réouverture (module 1).
- **Ajout** :
  - à la dernière étape de la création : « Dès son ouverture, cet établissement est compté dans votre abonnement : [prix] HT par mois, au jour près. » (avant la validation : « Rien n'est facturé avant la validation de votre société. ») ;
  - dans la fenêtre de fermeture : « Son abonnement s'arrête ce jour : le JJ/MM est le dernier jour compté. » ;
  - dans la fenêtre de réouverture : « Son abonnement reprend aujourd'hui. » ;
  - sur la liste, pour le propriétaire et l'administrateur de tous les établissements, une colonne « Compté ce mois » (« 31 jours », « 9 jours · fermé le 09/12 », « — »).
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : `periodes_activite` (societe_id, etablissement_id, debut), pour le mois en cours.

#### E24.6 · Tableau de bord de la société : l'« À faire » de l'abonnement

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/075-bonjour-j-morel.webp` (non ouverte) ; complétée par l'étude 21 : `en-cours/images-module-21/E21.1-075-tableau-de-bord-a-faire-donnees-personnelles-clair-1280.webp`.
- **Tel qu'il est** : le bloc « À faire » de la société.
- **Ajout** : pour le propriétaire et l'administrateur de tous les établissements, les lignes du tableau « Messages et « À faire » » ci-dessous (moyen de paiement, facture en retard, suspension annoncée, changement de prix, réception après la résiliation).
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : `factures_editeur` (societe_id) où payee_le est nul ; `moyens_paiement_abonnement` (societe_id) actif ; `formules_abonnement` à venir.

#### E24.7 · « À attribuer » : « Importer en charge de toute la société »

- **Image « Tel qu'il est »** : `en-cours/images-module-09/N9.5-a-attribuer-clair-1280.webp` (vue).
- **Tel qu'il est** : page « Facture électronique », onglet « À attribuer » ; bandeau « 3 factures reçues attendent leur établissement. » ; colonnes Facture, Date, TTC, Adresse reçue, Pourquoi ; « Attribuer à » et « Ouvrir ».
- **Ajout** : sur une ligne « Adressée au seul SIREN de la société », un troisième bouton « Importer en charge de toute la société », pour qui peut déposer une charge de « Toute la société » ; il ouvre la saisie de la charge préremplie (fournisseur, numéro, date, montants par taux, fichier reçu), le type proposé « Abonnements et logiciels » quand le fournisseur est l'éditeur ; le bandeau devient « 3 factures reçues attendent leur établissement ou la société. ».
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : rien de plus que N9.5.

#### E24.8 · Vérification, avant la validation : « Rien n'est facturé avant la validation »

- **Image « Tel qu'il est »** : `en-cours/images-module-2/V1-premieres-etapes-clair-1280.webp` (non ouverte).
- **Tel qu'il est** : les premières étapes de la société qui attend son courrier.
- **Ajout** : une ligne grise sous les étapes : « Configurez votre société gratuitement pendant que la lettre arrive : rien n'est facturé avant la validation. Ensuite, [prix] HT par établissement ouvert et par mois. » (Q24.2 a).
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : aucune lecture de plus.

#### E24.9 · Conditions générales et « Les conditions changent »

- **Image « Tel qu'il est »** : `en-cours/images-module-2b/N11-conditions-generales-clair-1280.webp` et `en-cours/images-module-2b/C6-conditions-changent-clair-1280.webp` (non ouvertes).
- **Tel qu'il est** : la page publique des conditions générales ; l'écran qui présente une nouvelle version au propriétaire à sa connexion.
- **Ajout** : dans N11, la partie « Abonnement » (CG24.1 à CG24.10) ; dans C6, quand la nouvelle version change un prix : « Le prix de l'abonnement passe à [prix] HT par établissement et par mois le JJ/MM/AAAA. Vous pouvez résilier sans frais jusque-là. » et le lien « Résilier l'abonnement » (N24.4).
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : aucune lecture de plus.

#### E24.10 · « Après votre départ » (N21.8 de l'étude 21) : les factures de PILIQI

- **Image « Tel qu'il est »** : aucune ; texte de l'étude 21, N21.8.
- **Tel qu'il est** : l'état « Résiliée · conservation légale », l'export complet, le choix « Effacer maintenant » ou « Garder jusqu'aux délais légaux », l'attestation de départ.
- **Ajout** :
  - une ligne « Factures de PILIQI » : « Vos factures d'abonnement restent téléchargeables ici ; l'éditeur les garde dix ans. » ;
  - sous « Effacer maintenant », tant que la réception continue (D3) : « Possible quand votre nouvelle plateforme agréée reçoit vos factures, ou à partir du JJ/MM/AAAA. » ;
  - si un reste est dû : « Votre export et votre attestation ne dépendent pas de ce paiement. ».
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : `factures_editeur` (societe_id) ; aucune autre lecture.

#### E24.11 · Journal d'audit de la société

- **Image « Tel qu'il est »** : `modeles/ecrans/societe/102-journal-d-audit.webp` (non ouverte ; vue par l'étude 22).
- **Tel qu'il est** : les entrées du journal, filtrables.
- **Ajout** : les entrées « Moyen de paiement de l'abonnement ajouté », « … changé », « … retiré », « Abonnement résilié (fin le JJ/MM) », « Abonnement réactivé », « Société suspendue pour impayé », « Suspension levée (paiement reçu) » (LR24.8).
- **Changé** : rien.
- **Retiré** : rien.
- **Vitesse** : rien de plus.

### Écrans du cabinet à moderniser

#### R24.1 · « Clients » du cabinet : qui paie l'abonnement d'un client invité

- **Image « Tel qu'il est »** : `modeles/ecrans/cabinet/213-clients.webp` (vue).
- **Ce que je vais faire** : au style nouveau, dans la fenêtre « Inviter par SIREN » et sous « Invitations envoyées », la phrase « Votre client paie son propre abonnement à PILIQI, dès la validation de sa société. » (Q24.3 a). Sous Q24.3 b seulement : une case « Mon cabinet paie l'abonnement de ce client », une colonne « Abonnement » (« Payé par le cabinet », « Payé par le client ») et un onglet « Abonnements payés pour mes clients ». Rien des établissements comptés d'un client.

#### R24.2 · Tableau de bord et menu du cabinet : son propre abonnement

- **Image « Tel qu'il est »** : `modeles/ecrans/cabinet/209-cabinet-exemple.webp` (non ouverte).
- **Ce que je vais faire** : au style nouveau, le lien « Abonnement » dans le menu du cabinet (N24.1 et N24.2 pour le cabinet, mêmes écrans) ; dans l'« À faire » du propriétaire du cabinet, les lignes de l'abonnement ; sous Q24.11 a, la ligne « Espace du cabinet » quand aucun établissement n'est ouvert.

### Écrans nouveaux

**N24.1 · « Abonnement » (espace de la société ou du cabinet)**

- Où : menu « Abonnement » (E24.4), onglet « Abonnement ». « Image à faire accepter. »
- En tête : « Votre abonnement : [prix] HT par établissement ouvert et par mois, tout compris, au jour près. Vous ne payez que les jours où chaque établissement est ouvert. »
- Bloc « Ce mois-ci » : la liste des établissements comptés (nom, code, territoire, jours comptés, montant HT prévu, taux), le total HT et TTC prévu ; « Montant prévu au JJ/MM : la facture du 01/MM le fixe. »
- Bloc « Moyen de paiement » : « Prélèvement SEPA · IBAN ••••1234 · RUM [RUM] » ou « Carte •••• 4242 · expire 08/2028 » ; « Changer » (propriétaire, N24.3).
- Bloc « Prochaine facture » : date, montant prévu, date du prélèvement.
- Bloc « Votre contrat » : début (date de la validation), version des conditions acceptée (PDF), « Résilier l'abonnement » (propriétaire, N24.4).
- États (en tête et bandeau) : actif ; paiement échoué (« Le prélèvement du 15/MM a été rejeté. ») ; en retard (« [montant] dus depuis le 15/MM. Régler maintenant ») ; suspension annoncée (« Votre société sera suspendue le JJ/MM. ») ; suspendue pour impayé ; suspendue par l'éditeur ; résiliée (fin le JJ/MM) ; réactivée ; sans moyen de paiement ; carte qui expire ; mandat révoqué ; changement de prix annoncé. Sous Q24.1 b seulement : formule, limite proche, limite atteinte.
- Vue d'un administrateur de tous les établissements : la même page, sans aucun bouton.

**N24.2 · « Factures de PILIQI »**

- Où : onglet de la page « Abonnement ». « Image à faire accepter. »
- Liste, 25 par page : numéro, période, émise le, montant HT, TTC, échéance, état (« Émise », « Prélèvement prévu le JJ/MM », « Payée le JJ/MM », « En retard », « Rejetée », « Corrigée par un avoir », « Avoir »), transmission (« Déposée sur la plateforme le JJ/MM » ou « PDF »), « Télécharger le PDF ».
- Filtres rapides (sans appel au serveur) : « Toutes », « À payer », « Avoirs ».
- Total « Reste dû » en tête quand il y en a un, et « Régler maintenant » pour le propriétaire.
- Vide : « Votre première facture arrivera le 01/MM/AAAA. ».

**N24.3 · Moyen de paiement (fenêtre et retour du prestataire)**

- Où : N24.1, E24.1, E24.2. « Image à faire accepter. »
- Fenêtre : « Comment voulez-vous payer ? » ; « Prélèvement SEPA » (« Vous signez un mandat sur la page de [prestataire]. Chaque facture vous est envoyée le 1er et prélevée le 15. ») ; « Carte » (« Votre carte s'enregistre sur la page de [prestataire] ; PILIQI n'en garde que les quatre derniers chiffres. ») ; code de double authentification ; « Continuer sur la page de [prestataire] ».
- Retour : « Moyen de paiement enregistré : prélèvement SEPA, IBAN ••••1234, RUM [RUM]. » ; « Vous n'avez rien enregistré : votre moyen de paiement n'a pas changé. » ; « [Prestataire] n'a pas accepté ce moyen de paiement. Essayez-en un autre. ».
- Pour un reste dû (« Régler maintenant ») : le montant, puis la même page du prestataire, ou « Payer par virement » avec l'IBAN de l'éditeur et la référence de la facture.
- Depuis un poste reconnu : aucun bouton (règle commune).

**N24.4 · « Résilier l'abonnement »**

- Où : N24.1, E24.9. « Image à faire accepter. »
- Contenu : « Votre abonnement prend fin le soir du jour que vous choisissez. Vos établissements passent alors en lecture seule et votre départ commence : export complet de vos données dans les 30 jours, puis votre choix de les effacer ou de les garder jusqu'aux délais légaux. » ; date (aujourd'hui par défaut) ; « La réception des factures électroniques reste obligatoire pour votre société : PILIQI continue de les recevoir jusqu'à ce que vous ayez changé de plateforme, au plus un an. » ; « Votre dernière facture arrivera le 01/MM. » ; nom de la société à retaper ; code de double authentification ; « Résilier ».
- Refus : « Le nom saisi n'est pas celui de la société. » ; « Code de double authentification incorrect. ».
- Une résiliation à une date future s'annule jusqu'à cette date (« Annuler la résiliation »).

**N24.5 · « Réactiver l'abonnement »**

- Où : E24.2 (après paiement), E24.3. « Image à faire accepter. »
- Contenu : « Votre abonnement reprend aujourd'hui : vos établissements ouverts sont comptés dès ce jour. » ; moyen de paiement à confirmer ; code de double authentification ; « Réactiver ».
- Refus : « Une société révoquée ne se réactive pas. » ; « Une société effacée ne se réactive pas : inscrivez-la de nouveau. ».

**N24.6 · Facture de PILIQI (PDF)**

- « Image à faire accepter. »
- En tête : l'éditeur (dénomination, forme, capital, siège, SIREN, RCS, n° de TVA) ; « Facture » et son numéro, date d'émission ; la société facturée (dénomination, SIREN, adresse du siège, n° de TVA).
- « Prestations de services · Abonnement PILIQI du 01/MM/AAAA au 31/MM/AAAA ».
- Lignes : établissement (nom, code, territoire), du … au …, jours comptés sur N, prix mensuel HT, montant HT, taux ou mention.
- Totaux par taux, total HT, TVA, TTC ; mentions sans TVA par territoire.
- « Échéance : 15/MM/AAAA · Prélèvement SEPA · RUM … · ICS … » (ou carte, ou virement avec IBAN de l'éditeur) ; pénalités, indemnité, escompte (D1).
- Pied : « Page x sur y ».
- Variante : « Avoir » et la facture qu'il corrige.

**N24.7 · Page publique « Abonnements »**

- Où : site public, menu « Abonnements ». « Image à faire accepter », une fois les idées de la section 10 acceptées une à une.

**N24.8 · Bandeaux de l'abonnement dans l'espace de la société**

- « Image à faire accepter. » Pour le propriétaire et l'administrateur de tous les établissements, sur chaque page de l'espace de la société, jamais dans un établissement :
  - « Ajoutez un moyen de paiement avant le 15/MM. » ;
  - « Le prélèvement de votre facture [numéro] a été rejeté. Régler maintenant » ;
  - « Votre société sera suspendue le JJ/MM faute de paiement de [montant]. Régler maintenant » ;
  - « Le prix de l'abonnement passe à [prix] HT le JJ/MM/AAAA. ».

**N24.9 · Pages de retour du prestataire d'encaissement**

- « Image à faire accepter. » Pages simples de PILIQI où revient le navigateur après la page du prestataire : « Enregistrement en cours… » tant que la notification n'est pas arrivée, puis le retour de N24.3 ; aucune donnée de paiement ne passe par l'adresse de retour, seul l'uuid de la demande.

### Défauts

Chaque défaut se propose à l'éditeur avec son image corrigée, dessinée à part, comme une question dont la correction est la recommandation, qui s'applique sans réponse (`nouveau-piliqi.md`).

| Repère | Où | Ce qui ne va pas | Correction |
|---|---|---|---|
| F24.1 | Image S1 (`en-cours/images-module-2/S1-societe-suspendue-clair-1280.webp`), carte « Ce qui reste possible » | « Clôturer vos caisses, déposer et faire valider vos déclarations de TVA » : la CA3 et les charges d'une société suspendue s'arrêtent et la TVA se déclare hors de PILIQI (`societe-et-etablissements.md`, l. 19) | E24.2 : « Clôturer vos caisses ; vos déclarations de TVA se déposent hors de PILIQI pendant la suspension » ; dans « Ce qui est arrêté », « Préparer, faire valider ou déposer une déclaration de TVA, déposer une charge » |
| F24.2 | `en-cours/images-module-2/LISEZMOI.md`, l. 15 | Il dit que les pages d'une société suspendue n'ont pas de menu (« coque simple »), alors que S1 et S2 le montrent, comme la règle le veut (espace d'administration consultable, `societe-et-etablissements.md`, l. 20) | Le LISEZMOI suit les images |
| F24.3 | Plan, module 24 (`periodes_abonnement`, `facturation.emettre`, suspension) | TVA prise au seul siège (C24.2) ; suspension quinze jours après le rejet, sans mise en demeure (C24.3) ; résiliation à la fin du mois (C24.4) ; mode et mandat dans la ligne d'abonnement | Corrigé dans M24.42 et D2, D5, D6 |

### Messages et « À faire » de la partie

| Où | Texte | Repère |
|---|---|---|
| « À faire » du propriétaire et de l'administrateur de tous les établissements | « Ajoutez un moyen de paiement à votre abonnement avant le 15/MM. » ; « Votre carte expire à la fin du mois : changez-la avant le 15/MM. » ; « Votre mandat de prélèvement a été révoqué : ajoutez un moyen de paiement. » | D4 |
| idem | « Facture de PILIQI [numéro] : [montant] dus depuis le 15/MM. » ; « Votre société sera suspendue le JJ/MM faute de paiement. » | D5 |
| idem | « Le prix de l'abonnement change le JJ/MM/AAAA. » | D6 |
| idem, société résiliée | « Désignez une autre plateforme agréée : PILIQI reçoit vos factures jusqu'au JJ/MM/AAAA au plus tard. » | D3 |
| Refus (serveur) | « L'abonnement ne se gère pas depuis un poste reconnu. » ; « Une société révoquée ne se réactive pas. » ; « Cette facture n'a plus rien à payer. » | D4, D6 |
| E-mail EM24.1, au propriétaire et aux administrateurs de tous les établissements | Objet « Votre facture PILIQI [numéro] » ; corps : période, montant TTC, « Prélèvement le 15/MM sur le compte ••••1234 (RUM …, ICS …) » ou « Débit de votre carte •••• 4242 le 15/MM » ; « Vos factures » ; le PDF pour une société hors des territoires de la TVA | D1, D4 |
| E-mail EM24.2 | Objet « Paiement refusé : facture PILIQI [numéro] » ; la cause donnée par le prestataire (« provision insuffisante », « mandat révoqué », « carte expirée »), « Régler maintenant » | D4 |
| E-mail EM24.3 (J+1) | Objet « Facture PILIQI [numéro] en retard » ; montant, échéance, « Régler maintenant » | D5 |
| E-mail EM24.4 (J+7) | Objet « Rappel : facture PILIQI [numéro] » ; « Une nouvelle tentative sur votre carte a échoué » s'il y en a eu une (jamais un nouveau prélèvement SEPA d'office, D4) | D5 |
| E-mail EM24.5 (J+15) | Objet « Mise en demeure : facture PILIQI [numéro] » ; montant, « À défaut de paiement avant le JJ/MM, votre société sera suspendue : ses établissements passeront en lecture seule. » ; variante après trois mois : « … l'éditeur résoudra votre abonnement le JJ/MM. » | D5 |
| E-mail EM24.6 (J+30) | Objet « Votre société est suspendue pour impayé » ; ce qui reste possible, « Régler maintenant » | D5 |
| E-mail EM24.7 | Objet « Votre société est de nouveau active » ; « Paiement reçu le JJ/MM. » | D5 |
| E-mail EM24.8 | Objet « Votre carte expire bientôt » | D4 |
| E-mail EM24.9 | Objet « Votre mandat de prélèvement n'est plus valable » (révoqué ou caduc) | D4 |
| E-mail EM24.10 | Objet « Résiliation de votre abonnement PILIQI » ; date de fin, effets, export, réception des factures jusqu'au JJ/MM ; puis, chaque mois tant que la réception continue, « Rappel : désignez votre nouvelle plateforme agréée » | D3, D6 |
| E-mail EM24.11 (trois mois avant) | Objet « Le prix de votre abonnement PILIQI change le JJ/MM/AAAA » ; ancien et nouveau prix HT et TTC par établissement, « Vous pouvez résilier sans frais jusqu'au JJ/MM/AAAA. » | D6 |
| E-mail EM24.12 au propriétaire (alerte de sécurité) | Objet « Le moyen de paiement de votre abonnement a changé » ; quoi, quand, depuis quel appareil, « Ce n'est pas vous ? Changez votre mot de passe et contactez l'éditeur. » | D4, LR24.6 |
| Journal d'audit de la société | E24.11 | LR24.8 |

Les e-mails EM24.1 à EM24.12 vont à des comptes de la société, jamais à ses clients : ils partent même d'une société en lecture seule. Ils ne disent jamais le nom d'un établissement à un compte qui ne voit pas toute la société.

### Lignes d'isolation à écrire

Toutes vont dans le fichier nouveau `abonnements.md`, section « Lectures permises hors portée » (LR24.1). `isolation-et-lectures.md` ne reçoit que le renvoi LR24.2.

| Repère | Lecture | Filtre | Texte |
|---|---|---|---|
| IL24.1 | Tâche de facturation du mois | Abonnements en cours ; puis, par société et par son identifiant, les périodes d'activité de ses établissements et leur territoire ; jamais un document | Premier point de la section |
| IL24.2 | Notifications du prestataire d'encaissement | Signature vérifiée d'abord ; la seule facture ou le seul moyen de paiement nommé, par uuid, dans le contexte de sa société | Deuxième point |
| IL24.3 | Tâche des relances et de la suspension pour impayé | Factures de PILIQI dues, par leur échéance ; puis chaque société par son identifiant | Troisième point |
| IL24.4 | Page publique des formules | Formules en vigueur seulement | Quatrième point |
| IL24.5 | Cabinet qui paie pour un client (Q24.3 b seulement) | Nom du client et forfait ; jamais ses établissements | Rien sous l'option a |
| IL24.6 | Page « Abonnement », factures et PDF | Les lignes de la seule société, par uuid ; « Page introuvable. » sinon | Cinquième point |

L'effacement des pièces de l'éditeur, au terme de dix ans, passe par la fonction unique des effacements de l'étude 21 (IL21.4), une portée à la fois : aucune ligne de plus.

### Lignes de règle à écrire

Tailles mesurées par `LC_ALL=C.UTF-8 wc -m` au commit 32bc84a4 (règles de la partie 22 installées), puis avec les lignes de l'étude 23, encore à écrire :
- `isolation-et-lectures.md` : 39 435 mesurés ; 39 673 avec LR23.3 (238) ; 19 107 si le partage LR23.4 se fait ;
- `facture-electronique.md` : 33 883 ;
- `caisse-et-clotures.md` : 33 397 ; 33 696 avec LR23.6 (299) ;
- `emails-audit-fichiers.md` : 27 302 ; 27 521 avec LR23.8 (219) ;
- `connexion-et-securite.md` : 23 574 ; 23 845 avec LR23.7 (271) ;
- `comptes-et-equipe.md` : 28 175 ;
- `societe-et-etablissements.md` : 39 690 ; `cabinets.md` : 39 085.

Les textes exacts sont dans `etude-p24/lr/` du dossier de travail, recopiés ci-dessous.

| Repère | Fichier et place | Texte | Taille après |
|---|---|---|---|
| LR24.1 | Fichier nouveau `.claude/rules/abonnements.md`, avec ses `paths` | Le texte entier ci-dessous (D1 à D7 ; Q24.2, Q24.3, Q24.6 à Q24.13, option a ; pour Q24.1, Q24.4 et Q24.5, seulement l'attente de l'accord ; IL24.1 à IL24.6) | 10 104 |
| LR24.2 | `isolation-et-lectures.md`, après la ligne de LR23.3 (deux espaces) | « - Abonnements (facturation du mois, notifications du prestataire d'encaissement, relances et suspension pour impayé, page publique des formules, page « Abonnement » et factures de PILIQI) : voir `abonnements.md`, dont chaque lecture fait partie de celles-ci. » | 19 368 après le partage ; 39 934 sans lui |
| LR24.3 | `societe-et-etablissements.md`, l. 53, mots ajoutés | « cabinet d'expertise comptable compris. » devient « cabinet d'expertise comptable compris (voir « Abonnements »). » | 39 713 (23 de plus) |
| LR24.4 | `cabinets.md`, l. 119, phrase remplacée | « L'abonnement d'un cabinet, qui compte ses établissements comme ceux de toute société, et la facturation des clients qu'il invite ou qui le rejoignent par la déclaration de leur expert-comptable se décident à l'étape 12. » devient « L'abonnement d'un cabinet compte ses établissements comme ceux de toute société ; chaque client, invité ou venu par la déclaration de son expert-comptable, paie le sien (voir « Abonnements »). » | 39 058 (27 de moins) |
| LR24.5 | `facture-electronique.md`, après la l. 24 (« Adresses de l'annuaire… »), quatre espaces | « - Une facture reçue adressée au seul SIREN s'importe aussi, depuis « À attribuer », en charge de « Toute la société », par qui peut en déposer une (voir « Charges et TVA ») ; c'est le cas de chaque facture de PILIQI (voir « Abonnements »). » | 34 127 (244 de plus) |
| LR24.6 | `connexion-et-securite.md`, après la l. 40 (« … le compte bancaire d'un fournisseur… »), quatre espaces ; et à la l. 44 (« Alertes de sécurité »), mots ajoutés | « - Elle est aussi exigée, code redemandé même sur un appareil de confiance, pour ajouter, changer ou retirer le moyen de paiement de l'abonnement, le résilier ou le réactiver, jamais depuis un poste reconnu (voir « Abonnements »). » ; l. 44, après « quand de nouveaux codes de secours sont générés » : « , et au propriétaire quand le moyen de paiement de l'abonnement change » | 24 149 avec LR23.7 (234 et 70 de plus) |
| LR24.7 | `caisse-et-clotures.md`, sous « Seules s'effacent » (l. 115), après la ligne de LR23.6 (six espaces) | « - les factures et avoirs de PILIQI, leurs paiements, leurs relances et les références d'un moyen de paiement de l'abonnement, dix ans après la fin de l'exercice de l'éditeur où ils sont nés, même après « Effacer maintenant » (voir « Abonnements ») ; » | 33 952 avec LR23.6 (256 de plus) |
| LR24.8 | `emails-audit-fichiers.md`, après la l. 42 (« S'inscrivent aussi au journal d'audit de la société la connexion à la plateforme agréée… »), deux espaces | « - S'inscrivent aussi au journal d'audit de la société chaque geste de l'abonnement (moyen de paiement ajouté, changé ou retiré, résiliation, réactivation), la suspension pour impayé et sa levée (voir « Abonnements »). » | 27 741 avec LR23.8 (220 de plus) |
| LR24.9 | `comptes-et-equipe.md`, après la l. 92 (« Déconnecter la plateforme agréée… »), quatre espaces | « - Ajouter, changer ou retirer le moyen de paiement de l'abonnement, le résilier et le réactiver lui sont aussi réservés, double authentification redemandée, jamais depuis un poste reconnu (voir « Abonnements »). » | 28 391 (216 de plus) |
| LR24.10 | `CLAUDE.md`, tableau « Où sont les règles », que le coordinateur écrit : après la ligne « Paiements et avoirs, demandes répétées » | « \| Abonnements : formule et prix, établissements comptés, factures de PILIQI et leur TVA, paiement de l'abonnement, impayé et suspension, résiliation, réactivation, changement de prix \| `abonnements.md` \| » | — |

Aucun fichier ne dépasse 40 000 caractères. Sans le partage LR23.4, `isolation-et-lectures.md` atteindrait 39 934 : sous la limite, mais sans place pour la partie 25 ; le partage de l'étude 23 reste nécessaire. `societe-et-etablissements.md` (39 713) et `cabinets.md` (39 058) ne reçoivent qu'un renvoi.

Un fichier nouveau « Abonnements » se justifie :
- ses règles touchent la société, les établissements, les cabinets, la facture électronique, la connexion, les effacements et l'isolation à la fois, et ni `societe-et-etablissements.md` (39 690) ni `cabinets.md` (39 085) ne peuvent recevoir ses 10 104 caractères ;
- ses `paths` le chargent pour le seul code de l'abonnement et de la facturation de l'éditeur ;
- il ne recopie aucune règle existante : il renvoie à la lecture seule, au départ, à la facture électronique, aux effacements et aux comptes.

`outillage.md`, l. 27 et 28, ne change pas : le prestataire d'encaissement et la plateforme de l'éditeur y entrent comme services soumis à l'accord de l'éditeur, que le coordinateur nomme dans la liste de la l. 28 à l'accord (« prestataire d'encaissement des abonnements », « plateforme agréée de l'éditeur ») ; aucun formulaire ne part vers le prestataire (`ecrans.md`, l. 51) : la société y va par un simple lien.

**Texte de LR24.1** (`abonnements.md`) :

```markdown
---
paths:
  - "app/Domain/Abonnements/**"
  - "app/Domain/Editeur/Facturation/**"
  - "app/Integrations/EncaissementEditeur/**"
  - "app/Filament/**/Abonnement*"
  - "app/Http/Controllers/Abonnements/**"
  - "tests/Feature/Abonnements/**"
  - "tests/Browser/Abonnements/**"
  - "**/*{Abonnement,FormuleAbonnement,FactureEditeur,AvoirEditeur,MoyenDePaiementAbonnement,SuspensionPourImpaye,Relance*Editeur}*"
---
# Abonnements

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Le prix et la formule, le prestataire d'encaissement et la plateforme agréée de l'éditeur attendent son accord (voir « Outillage ») : d'ici là, leurs écrans se dessinent avec une formule et un prestataire fictifs, et rien de ce qui dépend d'eux ne se code.

- Abonnement :
  - Chaque société a un abonnement, une seule ligne en cours, de la validation de la société à sa résiliation ou à sa révocation ; une société non validée n'est jamais facturée : rien n'est facturé avant la validation, sans période d'essai (décision de Claude, option recommandée, 13/12/2026).
  - Une seule formule : un prix HT par établissement compté et par mois, tout compris (caisses, comptes, documents, plateforme agréée, courrier de la vérification, export au départ), sans aucune limite ; un nouveau prix est une nouvelle formule datée, jamais un prix modifié (décision de Claude, option recommandée, 13/12/2026 ; le prix attend l'accord de l'éditeur).
  - Un jour compte pour un établissement quand il a été dans une période d'activité à un moment quelconque de ce jour, au calendrier de son territoire ; un jour de suspension de la société ne compte pas. Un cabinet dont aucun établissement n'est ouvert compte, tant qu'il a un lien actif, une ligne « Espace du cabinet » au prix d'un établissement (décisions de Claude, options recommandées, 13/12/2026).
  - Chaque société paie son propre abonnement : un cabinet paie ses établissements, un client invité ou venu par la déclaration de son expert-comptable paie les siens (décision de Claude, option recommandée, 13/12/2026).
  - L'abonnement commence à la validation, après l'écran qui en montre la formule, le prix HT et TTC par établissement et la date de la première facture ; l'e-mail de la validation en accuse réception avec le prix et la version des conditions. Il dure sans terme fixé.
  - Le propriétaire seul ajoute, change ou retire le moyen de paiement, résilie et réactive (voir « Comptes et équipe ») ; l'administrateur de tous les établissements lit l'abonnement et les factures de PILIQI ; aucun autre compte, ni le cabinet lié, ni l'expert-comptable déclaré n'en voit rien.
- Factures de PILIQI :
  - L'éditeur émet, en son nom, une facture par société et par mois civil, le 1er du mois suivant à 7 h, heure de Paris, pour les jours comptés du mois écoulé ; aucune facture sans jour compté. Elle ne change jamais ; une erreur se corrige par un avoir de PILIQI, émis par l'éditeur, qui cite la facture et diminue le reste dû ou laisse un crédit.
  - Une ligne par établissement compté (nom, code, dates, n jours sur N) : prix × jours comptés ÷ jours du mois, arrondi une fois au centime ; la facture est faite une seule fois, ligne par ligne, et jamais recalculée.
  - Une série par société, au code de six caractères tiré au hasard, numérotée sans trou ; mentions de l'article 242 nonies A de l'annexe II au CGI (SIREN des deux parties, catégorie « Prestations de services », période, taux ou mention par ligne, total par taux) ; échéance le 15 du mois de l'émission ; « Pénalités de retard : 3 fois le taux d'intérêt légal. Indemnité forfaitaire pour frais de recouvrement : 40 €. Pas d'escompte pour paiement anticipé. »
  - TVA : chaque ligne prend le territoire de l'établissement compté, à la fin du mois facturé ; 20 % en métropole et en Corse ; 8,5 % en Guadeloupe, en Martinique et à La Réunion, due par l'éditeur, sans autoliquidation ; aucune TVA en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon, avec « TVA non applicable, art. L. 211-92 du CIBS » ; la ligne « Espace du cabinet » prend le territoire du siège. Pas d'option pour les débits : chaque paiement fait transmettre le statut « Encaissée » (décision de Claude, option recommandée, 13/12/2026).
  - Chaque facture et chaque avoir se déposent sur la plateforme agréée de l'éditeur, par son compte à son nom, le jour de leur émission, à l'adresse SIREN de la société ; une société sans établissement dans un territoire de la TVA reçoit le PDF par « Factures de PILIQI » et un e-mail. La société importe la facture en charge de « Toute la société » depuis « À attribuer » (voir « Facture électronique (SUPER PDP) »).
  - Les factures et avoirs de PILIQI, leurs paiements, leurs relances et les références d'un moyen de paiement se gardent dix ans après la fin de l'exercice de l'éditeur où ils sont nés, même après « Effacer maintenant » : ce sont des pièces de l'éditeur (voir « Caisse sécurisée et clôtures », « Conservation et effacements »).
- Paiement :
  - L'éditeur encaisse ses propres factures, comme créancier, chez son prestataire d'encaissement : prélèvement SEPA de base sur un mandat signé sur la page du prestataire, ou carte enregistrée sur cette page ; un virement règle une facture due. PILIQI ne garde ni IBAN entier ni numéro de carte : seulement la nature, la référence chez le prestataire, la RUM, les quatre derniers chiffres et le mois d'expiration d'une carte.
  - La facture, émise le 1er et envoyée par e-mail, vaut notification préalable du prélèvement du 15 ; elle imprime la RUM et l'identifiant créancier SEPA de l'éditeur, ou la carte masquée.
  - Le paiement s'enregistre à la notification signée de sa réussite, à la date où les fonds sont à la disposition de l'éditeur ; un rejet, un refus, un remboursement ou une contestation font revenir la facture due, par une ligne de retour, sans effacer le paiement.
  - Ajouter, changer ou retirer le moyen de paiement : double authentification redemandée, même sur un appareil de confiance, jamais depuis un poste reconnu ; alerte de sécurité au propriétaire (voir « Connexion et sécurité des comptes »).
- Impayé (décisions de Claude, options recommandées, 13/12/2026) :
  - Une facture non payée à son échéance est en retard : relance le lendemain et sept jours après, avec une nouvelle tentative sur la carte quand le prestataire le permet, jamais un nouveau prélèvement SEPA d'office ; mise en demeure le quinzième jour, qui dit le montant et la date de la suspension ; suspension pour impayé le trentième jour, jamais moins de huit jours après la mise en demeure, notifiée par e-mail.
  - Les pénalités et l'indemnité s'impriment, jamais ajoutées d'office ; l'éditeur peut les réclamer pour une facture.
  - La suspension pour impayé a les effets de toute suspension (voir « Société et établissements ») et se lève d'elle-même au paiement confirmé du reste dû ; une suspension décidée par l'éditeur ne se lève que par lui.
  - Après trois mois de suspension pour impayé, l'éditeur peut résoudre le contrat, après une mise en demeure qui l'annonce ; la société devient « Résiliée · conservation légale » (voir « Données personnelles », « Départ ») et la créance reste due. Sans faute de la société, l'éditeur ne met fin à un abonnement qu'avec un préavis écrit de six mois.
  - Ni un impayé, ni une suspension, ni une limite ne bloquent jamais ce qui survit à la lecture seule ni le départ : clôture de caisse et ticket Z, e-reporting, réception des factures, reçu de rétractation, consultation et téléchargement, export complet et attestation de départ, réponse à une demande d'une personne, effacements à leur terme, gestion de l'équipe, paiement du reste dû. La CA3 et les charges d'une société suspendue s'arrêtent : elle déclare sa TVA hors de PILIQI (« Société et établissements »).
- Résiliation, réactivation et prix :
  - La société résilie à tout moment, en ligne, sans frais ni préavis : propriétaire seul, double authentification redemandée, nom de la société retapé ; effet à la fin du jour qu'il choisit, aujourd'hui ou plus tard ; e-mail de confirmation avec la date de fin et ses effets ; puis le départ (voir « Données personnelles »).
  - Après la résiliation, PILIQI continue de recevoir, en lecture seule, les factures adressées à la société, jusqu'à ce qu'elle ait changé de plateforme agréée et au plus un an, avec un e-mail mensuel ; « Effacer maintenant » attend ce changement ou la fin de l'année et coupe d'abord la connexion à la plateforme.
  - Une société résiliée et non effacée, ou suspendue pour impayé après paiement, se réactive le jour même ; une société révoquée, jamais.
  - Un changement de prix s'annonce par e-mail et par bandeau au propriétaire trois mois avant ; résilier jusque-là est sans frais ; aucune hausse dans les douze mois qui suivent la validation (décision de Claude, option recommandée, 13/12/2026).
- Lectures permises hors portée :
  - la tâche de facturation du mois lit les abonnements en cours, puis, société par société, par l'identifiant de la société, les périodes d'activité de ses seuls établissements et leur territoire, jamais un document ; elle écrit dans le contexte de cette société ;
  - la réception des notifications du prestataire d'encaissement, à l'adresse de l'éditeur, vérifie la signature avant toute lecture, puis lit la seule facture ou le seul moyen de paiement que nomme la notification, par son uuid, dans le contexte de sa société ; une référence inconnue est ignorée, sans réponse qui le dise ;
  - la tâche des relances et de la suspension pour impayé lit les factures de PILIQI dues par leur échéance, puis chaque société par son identifiant, dans son contexte ;
  - la page publique des formules ne lit que les formules en vigueur, aucune donnée d'une société ;
  - la page « Abonnement » et « Factures de PILIQI » d'une société ne lisent que ses lignes ; une facture, un avoir, un moyen de paiement se désignent par leur uuid ; une ligne d'une autre société rend « Page introuvable. ».
```

## 7. Contradictions

| Repère | Entre | Ce qui se contredit | Ce que propose l'étude |
|---|---|---|---|
| C24.1 | Feuille de route, étape 12 (« société sans établissement, hors un cabinet, jamais facturées »), et la décision du 08/12/2026 (chaque société, cabinet compris, a au moins un établissement) | Le « hors un cabinet » suppose un cabinet sans établissement, qui n'existe plus ; reste le cabinet dont tous les établissements sont fermés | Q24.11 : option a, une ligne « Espace du cabinet » tant qu'il a un lien actif |
| C24.2 | Plan, `factures_editeur.territoire_tva` (« territoire du siège du client ») et AB1, et CGI, art. 259, 1° (l'établissement stable auquel le service est fourni) | Une facture au taux du siège pour un établissement de La Réunion ou de Guyane | D2 : le territoire de chaque établissement compté, ligne par ligne |
| C24.3 | Plan, `facturation.rejet` (suspension quinze jours après), et Code civil, art. 1220 (suspension notifiée) | Une suspension sans mise en demeure ni notification | D5, Q24.6 : relances, mise en demeure à J+15, suspension à J+30 |
| C24.4 | Plan, `abonnement.resilier` (fin du mois en cours), et le compte au jour près (décision S8, `periodes_activite`) | Des jours payés sans usage après une résiliation | Q24.8 : fin du jour choisi |
| C24.5 | Plan, QE2 (le cabinet paie un forfait par client invité), et `cabinets.md`, l. 15 (parité du cabinet lié et de l'expert-comptable déclaré) | Le cabinet lié pourrait payer, l'expert-comptable déclaré non | Q24.3 : option a, chaque société paie le sien |
| C24.6 | Plan, `facturation.emettre` (« jours du mois, calendrier de Paris »), et `CLAUDE.md` (« Le calendrier d'un établissement est celui de son territoire ») | Un établissement de Guadeloupe fermé un soir verrait compter le lendemain | Q24.9 : calendrier du territoire de l'établissement ; tâche à 7 h, heure de Paris |
| C24.7 | `cahier/4` · S11 (LPF, L. 102 B, dix ans par la loi n° 2026-534, lu par service-public) et le Livre des procédures fiscales lu [S5] (édition du 27/11/2026 : six ans) | Deux durées pour la même règle | D7 garde dix ans, par le Code de commerce, L. 123-22 ; à vérifier : date d'effet de la loi n° 2026-534 |
| C24.8 | La consigne de l'étude (« C. civ. 1125 à 1127-6 ») et le Code civil lu [S6] | Les art. 1127-5 et 1127-6 n'existent pas dans la version en vigueur : la sous-section s'arrête à 1127-4 | Citer 1125 à 1127-4 |
| C24.9 | Image S1 du module 2 et `societe-et-etablissements.md`, l. 19 | S1 promet « déposer et faire valider vos déclarations de TVA » pendant la suspension | F24.1, E24.2 |
| C24.10 | AB1 et le plan (pénalités au taux de la BCE majoré de 10 points) et `documents-de-vente.md`, l. 45 (« 3 fois le taux d'intérêt légal ») | Deux taux de pénalités dans le même logiciel | D1 : trois fois le taux d'intérêt légal, le minimum légal, comme les sociétés |

## 8. Sources lues

Toutes lues le 13/12/2026. Ce qui n'est lu qu'en résumé est dit. Légifrance n'a pas été essayé, les études 20 à 23 ayant reçu des refus (403) : les codes français sont lus dans les éditions de codes.droit.org, copies datées du fonds LEGI ; EUR-Lex a refusé la lecture (réponse vide).

| Repère | Source | Ce qui en est lu |
|---|---|---|
| [S1] | Code de commerce, édition de codes.droit.org du 01/12/2026 (dernière modification le 29/11/2026) | Art. L. 123-22, L. 441-1, L. 441-9, L. 441-10, L. 441-16, L. 442-1 (I et II, dans sa version de la loi n° 2026-796 du 18/08/2026), D. 441-5, lus en entier |
| [S2] | Étude de la partie 23, D1, et ses sources : ACPR, Forum Fintech du 09/10/2025, et « Agent de PSP et PSP : qui fait quoi ? » | Non relues : le raisonnement (recevoir ce qui vous est dû n'est pas un service de paiement) est repris de l'étude 23 |
| [S3] | Code général des impôts, édition de codes.droit.org du 21/11/2026 | Art. 259, 269 (1, a), 289 (I, 1 et 3), 289 bis (I et III), 294, 296, lus |
| [S4] | Code général des impôts, annexe II, édition du 09/12/2026 | Art. 242 nonies A, I et II (version du décret n° 2024-1195), lu en entier |
| [S5] | Livre des procédures fiscales, édition du 27/11/2026 (dernière modification le 01/10/2026) | Art. L. 102 B, I : « six ans » ; aucune trace de la loi n° 2026-534 (C24.7) |
| [S6] | Code civil, édition de codes.droit.org du 20/11/2026 (dernière modification le 29/07/2026) | Art. 1119, 1125, 1126, 1127, 1127-1 à 1127-4 (1127-5 et 1127-6 absents), 1164, 1165, 1171, 1211, 1212, 1219, 1220, 1224 à 1226, lus |
| [S7] | Code de la consommation, édition de codes.droit.org du 13/12/2026 | Article liminaire (1° à 3°, 8°), L. 212-2, L. 215-1, L. 215-1-1, L. 215-2 à L. 215-5, L. 221-1 (I), L. 221-3, lus |
| [S8] | Code monétaire et financier, copie LEGI de l'étude 23 (à jour au 20/11/2026) | Art. L. 133-24, L. 133-25 (I), L. 133-25-1, lus |
| [S9] | Banque de France, « Qu'est-ce qu'un prélèvement SEPA ? Comment fonctionne-t-il ? », mise à jour du 15/09/2026 | Mandat, RUM, ICS parmi les mentions du mandat, notification au moins 14 jours calendaires avant sauf accord, date et montant au minimum, remboursement dans les huit semaines, caducité après 36 mois, révocation ; lu par un outil de lecture, en résumé avec citations |
| [S10] | La Banque Postale, « Le prélèvement SEPA interentreprises », page du 21/11/2015 | Débiteurs non consommateurs, aucun remboursement d'une opération autorisée, mandat remis d'abord à la banque, notification avec RUM et ICS ; lu en résumé, page ancienne |
| [S11] | Règlement (UE) 2016/679 (RGPD), JO L 119 du 04/05/2016, copie de l'étude 20 | Art. 6, 1, b et c, lus |
| [S12] | CNIL, référentiel relatif aux traitements mis en œuvre aux fins de gestion des activités commerciales, copie de l'étude 20 | Durées : relation contractuelle, puis archive pour la durée légale (« obligation comptable de 10 ans ») ; données de carte ; lu par passages |
| [S13] | Code des impositions sur les biens et services, édition de codes.droit.org du 05/12/2026 | Sa partie sur la TVA (L. 211-x) n'y est pas : elle n'est pas encore en vigueur ; art. L. 112-5 présent |
| [S14] | impots.gouv.fr, « Facturation électronique et plateformes agréées » (sans date) | Seulement : obligations « à partir du 1er septembre 2026 », plateforme agréée ; ni calendrier par taille, ni DOM ; lu en résumé |
| [S15] | Règlement (UE) n° 260/2012 (SEPA) | Non lu : EUR-Lex a rendu une page vide (HTML, PDF et ELI) ; lu par l'étude 23 (art. 5 et annexe) |
| [S16] | Pages de prix : tactill.com/prix-caisse-enregistreuse ; evoliz.com/tarifs ; pennylane.com/fr/tarifs | Prix HT par mois, ce qui est compté, engagement, essai, plateforme agréée comprise ou non ; lues par un outil de lecture, en résumé ; SumUp Caisse Plus (49 € HT) repris de `cahier/9`, étude des sites de caisse, l. 36 |

Le règlement d'exécution (UE) n° 282/2011 (art. 11, 21 et 22 : établissement stable et lieu du preneur) et la doctrine du BOFiP sur les DOM (BOI-TVA-GEO-20-10, lue par AB1 le 09/12/2026) ne sont pas relus : D2 les pose en question au professionnel.

## 9. Pour les pages légales du site public

À copier dans `cahier/9-site-public/pages-legales.md`, sous un titre « Partie 24 · Abonnements ». Mêmes conventions que les parties 2 à 23 : **Page**, **Phrase**, **Source**, **Vient de**. Les crochets sont ce que l'éditeur remplit. Le prix et le prestataire attendent Q24.1 et Q24.4 : rien ne se publie avant l'accord.

### 9.1 Politique de confidentialité

**PC24.1 · Les données de facturation de votre entreprise**
- Page : politique de confidentialité, partie « Les données que nous traitons pour notre propre compte » (à côté des comptes et de la vérification).
- Phrase : « Pour facturer et encaisser votre abonnement, nous traitons l'identité et l'adresse de votre entreprise, le nom de la personne qui signe le mandat ou enregistre la carte, l'historique de vos factures et de vos paiements, et les références de votre moyen de paiement (quatre derniers chiffres, référence du mandat). Nous le faisons pour exécuter notre contrat avec votre entreprise et pour respecter nos obligations comptables et fiscales. Ces données se gardent le temps de l'abonnement, puis dix ans pour nos factures et nos pièces comptables. »
- Source : RGPD, art. 6, 1, b et c [S11] ; Code de commerce, L. 123-22 [S1] ; CNIL, référentiel « gestion des activités commerciales » [S12].
- Vient de : D4, D7.

**PC24.2 · Le prestataire d'encaissement**
- Page : politique de confidentialité, « Nos prestataires ».
- Phrase : « Votre IBAN ou votre carte s'enregistrent sur la page de [prestataire], établissement de paiement agréé, qui encaisse pour nous ; PILIQI n'en voit ni n'en garde le numéro entier. »
- Source : RGPD, art. 6, 1, b [S11].
- Vient de : D4, Q24.4.

### 9.2 Conditions générales : partie « Abonnement »

**CG24.1 · Le prix** : « L'abonnement coûte [prix] HT par établissement ouvert et par mois, tout compris : caisses, comptes, documents, plateforme agréée de facturation électronique, courrier recommandé de la vérification, export de vos données au départ. Le prix en vigueur est sur la page « Abonnements ». » Source : Code civil, art. 1127-1 et 1127-2 [S6] ; Code de commerce, L. 441-1 [S1]. Vient de : Q24.1, D6.

**CG24.2 · Le début et la durée** : « Rien n'est facturé avant la validation de votre société. L'abonnement commence le jour de la validation et dure sans terme fixé. » Source : Code civil, art. 1211 [S6]. Vient de : D6, Q24.2.

**CG24.3 · Les jours comptés** : « Chaque établissement compte pour les jours où il est ouvert, au calendrier de son territoire : un établissement fermé n'est plus compté dès le lendemain de sa fermeture ; rouvert, il l'est de nouveau dès le jour de sa réouverture. » Source : —. Vient de : D1, Q24.9 ; décision S8.

**CG24.4 · La facture et le paiement** : « Chaque mois, le 1er, nous vous adressons, par notre plateforme agréée, la facture du mois écoulé, qui vaut notification du prélèvement : elle est prélevée ou débitée sur votre carte le 15. Vous pouvez aussi la régler par virement. Après un prélèvement rejeté, nous ne prélevons pas de nouveau d'office : vous réglez par carte ou par virement ; une carte refusée est présentée de nouveau sept jours après l'échéance. » Source : CGI, art. 289 et 289 bis [S3] ; Banque de France [S9]. Vient de : D1, D3, D4.

**CG24.5 · Le retard et la suspension** : « Une facture non payée le 15 porte des pénalités de trois fois le taux d'intérêt légal et l'indemnité forfaitaire de 40 € pour frais de recouvrement. Après deux rappels et une mise en demeure restée sans effet, votre société est suspendue le trentième jour après l'échéance : ses établissements passent en lecture seule, vos clôtures de caisse, votre e-reporting, la réception de vos factures et vos téléchargements restent possibles, votre déclaration de TVA se faisant alors hors de PILIQI, et tout reprend dès le paiement confirmé. » Source : Code de commerce, L. 441-10, II, D. 441-5 [S1] ; Code civil, art. 1219 et 1220 [S6]. Vient de : D5, Q24.6, Q24.7.

**CG24.6 · Votre résiliation** : « Vous résiliez à tout moment, en ligne, sans frais ni préavis, à la fin du jour que vous choisissez. Vos données restent consultables et téléchargeables ; leur export complet vous est livré dans les 30 jours. » Source : Code civil, art. 1211 [S6] ; `outillage.md`, l. 73. Vient de : D6, Q24.8.

**CG24.7 · Notre résiliation** : « Après trois mois de suspension pour impayé et une mise en demeure, nous pouvons résoudre l'abonnement. Sans manquement de votre part, nous ne mettons fin à votre abonnement qu'avec un préavis écrit de six mois. » Source : Code civil, art. 1224 à 1226 [S6] ; Code de commerce, L. 442-1, II [S1]. Vient de : D5.

**CG24.8 · Le changement de prix** : « Un nouveau prix vous est annoncé par e-mail trois mois avant son entrée en vigueur ; jusque-là, vous pouvez résilier sans frais. Le prix ne change pas pendant les douze mois qui suivent la validation de votre société. » Source : Code civil, art. 1171 [S6] ; Code de commerce, L. 442-1, I, 2° [S1]. Vient de : D6, Q24.10.

**CG24.9 · Après la fin de l'abonnement** : « La réception des factures électroniques reste obligatoire pour votre société : jusqu'à ce que vous ayez désigné une autre plateforme agréée, et au plus un an, nous continuons de recevoir vos factures, que vous lisez dans PILIQI. Nous gardons nos propres factures dix ans. » Source : CGI, art. 289 bis, III [S3] ; Code de commerce, L. 123-22 [S1]. Vient de : D3, D7, Q24.12.

**CG24.10 · Vos mentions** : « Vous répondez des mentions de vos documents (identité, assurance, conditions de vente) ; PILIQI vous rappelle celles que la loi exige, sans se substituer à vous. [Limitation de la responsabilité de l'éditeur : à écrire par l'éditeur.] » Source : —. Vient de : notes de pilotage, T56.

### 9.3 Mentions légales et cookies

- **ML24.1** : rien de nouveau ; les mentions ML1 (identité, SIREN, n° de TVA de l'éditeur) sont aussi celles de l'en-tête des factures de PILIQI (N24.6), qui doivent être les mêmes.
- **CT24.1** : aucun témoin nouveau. Les pages de PILIQI (N24.3, N24.9) ne chargent rien du prestataire ; sa page pose les siens, sous sa responsabilité.

## 10. La page « Abonnements » du site public, en idées numérotées

À ajouter, dans `cahier/9-site-public/idees-des-pages.md`, au § 8 « Abonnements », à la suite des idées 112 à 119, pour que l'éditeur les accepte une à une ; rien n'est décidé ici. Chaque idée dit l'idée existante qu'elle complète.

- **A24.1** (complète l'idée 113) : en tête, une seule phrase de prix : « [prix] HT par établissement ouvert et par mois, tout compris. » puis, en dessous, le TTC en métropole et en Corse, en Guadeloupe, en Martinique et à La Réunion, et sans TVA en Guyane, à Mayotte, à Saint-Martin, à Saint-Barthélemy et à Saint-Pierre-et-Miquelon.
- **A24.2** (complète l'idée 113) : un calculateur d'affichage seul (aucun appel au serveur) : nombre d'établissements, territoire, jours d'ouverture du mois ; il montre le montant HT et TTC du mois, ligne par ligne, comme la facture.
- **A24.3** (complète l'idée 115) : « Configurez votre société gratuitement pendant que la lettre arrive : rien n'est facturé avant la validation. »
- **A24.4** (complète l'idée 116) : « Un établissement fermé n'est plus compté dès le lendemain de sa fermeture, et de nouveau dès sa réouverture : vous ne payez que les jours où il est ouvert. »
- **A24.5** (complète l'idée 117) : la liste de ce qui est compris : caisse sécurisée et clôtures, factures, devis, avoirs, comptabilité, facture électronique par plateforme agréée, courrier recommandé de la vérification, comptes et caisses sans limite, export complet au départ ; « Aucun frais d'installation, aucun frais de départ. »
- **A24.6** (complète l'idée 118) : « Sans engagement : vous résiliez en ligne, à tout moment, à la fin du jour que vous choisissez. »
- **A24.7** (complète l'idée 119) : « Vous êtes un cabinet d'expertise comptable ? Votre cabinet paie ses propres établissements ; chacun de vos clients paie son abonnement. »
- **A24.8** : le paiement : « Prélèvement SEPA ou carte, le 15 de chaque mois, sur la facture du mois écoulé, que vous recevez le 1er par votre plateforme agréée. »
- **A24.9** : « Une facture impayée ? Nous vous prévenons plusieurs fois avant toute suspension, et vos clôtures de caisse, votre e-reporting et vos téléchargements restent toujours possibles. »
- **A24.10** : « Un nouveau prix vous est annoncé trois mois avant ; vous pouvez partir sans frais. »
- **A24.11** : une question fréquente « Que deviennent mes données si je pars ? », qui renvoie à l'idée 111 (export, attestation, conservation).
- **A24.12** : le lien vers les conditions générales, partie « Abonnement » (CG24.1 à CG24.10), et vers la démonstration publique.

À ne pas écrire :
- un prix avant l'accord de Q24.1, ni « dès », « à partir de », « offre de lancement », « prix barré », un compte à rebours ;
- « essai gratuit » tant que Q24.2 a vaut ;
- « illimité » pour autre chose que les comptes et les caisses ;
- « PILIQI encaisse pour vous » ou « paiement sécurisé par PILIQI » : PILIQI encaisse seulement son abonnement, par son prestataire ;
- le nom du prestataire d'encaissement avant l'accord de Q24.4 ;
- « payé par votre cabinet » tant que Q24.3 a vaut ;
- un prix en dollars, ou un prix TTC seul.
