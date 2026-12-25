---
paths:
  - "app/Domain/CaisseSecurisee/**"
  - "app/Domain/Facturation/**/*{Registre,Archive,Integrite,AttestationEditeur}*"
  - "app/Filament/App/**/*{Registre,Archive,Integrite,AttestationEditeur}*"
  - "app/Policies/*{Registre,Archive,Integrite,AttestationEditeur}*"
  - "tests/**/*{Registre,Archive,Integrite,AttestationEditeur}*"
  - "database/migrations/*_create_archives_fiscales_table.php"
  - "database/migrations/*_create_enregistrements_fiscaux_table.php"
  - "database/migrations/*_create_tetes_registre_fiscal_table.php"
  - "database/migrations/*_create_traces_evenements_table.php"
---

# Caisse sécurisée

Registre signé et journal des événements de l’établissement (route `caisse-securisee`) : suites signées et chaînées, contrôle d’intégrité, archives fiscales, attestation de l’éditeur (table `attestations_editeur`).

## Boutons qui l’ouvrent

- « Caisse sécurisée » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable, observateur, propriétaire d’un cabinet (établissement du cabinet). Accès : selon les autorisations d’établissement cochées (« Comptes et équipe »).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Signer le volet 2 | E25.9, F25.10, N25.9, N6.7 | Confirmé par le mot de passe, signe le volet 2 de l’attestation dans PILIQI. | `attestations_editeur` | CAC118 |
| Vérifier l’intégrité | E26.5, E6.8, N26.20, N6.10 | Recalcule empreintes et signatures et n’écrit que l’alerte d’une rupture. | `alertes_editeur` | CAC120 |
| Vérifier l’archive | N6.6 | Recalcule l’archive signée et n’écrit que l’alerte d’une rupture. | `alertes_editeur` | CAC120 |
| Choisir un fichier | N6.7 | Dépose le volet 2 signé à la main, après ses contrôles. | `fichiers_en_controle`, `attestations_editeur` | CAC118 |

### Sans effet

- Télécharger l’attestation (PDF)
- Exporter le journal (CSV)
- Exporter le journal (XLSX)
- Télécharger
- Restituer au format de l’administration
- Télécharger le volet 2 signé

## Tâches

- `archives_fiscales` : archive signée, produite à la clôture d’un exercice de l’établissement (`CAC66`).
- `enregistrements_fiscaux` : écrite par les gestes de la caisse, des paiements, des factures, des avoirs et des clôtures (`CAC120`).
- `tetes_registre_fiscal` : écrite avec chaque ligne du registre, par les mêmes gestes (`CAC120`).
- `traces_evenements` : écrite avec chaque événement du registre, par les gestes qui l’inscrivent (`CAC87`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E25.9 | `images-module-1d/images-module-25-E25.9-attestation-version-majeure-et-signataire` | Attestation de la caisse sécurisée ; Attestation individuelle de l’éditeur ; Attestations de cet établissement ; Volet 2 · signature du représentant légal ; Ce que dit la loi |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-registre-telephone` | Caisse sécurisée |
| E6.8 | `images-module-1d/images-module-06-E6.8-registre-attestation-et-archives`, `images-module-1d/images-module-06-E6.8-registre-chaine-rompue`, `images-module-1d/images-module-06-E6.8-registre-export-xlsx`, `images-module-1d/images-module-06-E6.8-registre-fiche-d-une-ligne`, `images-module-1d/images-module-06-E6.8-registre-nouveaux-evenements` | Caisse sécurisée |
| EM25.11 | `images-module-25/EM25.11-email-ip-nouvelle`, `images-module-25/EM25.11-email-rupture-de-chaine`, `images-module-25/EM25.11-email-ticket-z-non-signe` |  |
| F25.10 | `images-module-25/F25.10-attestation-version-majeure` | Attestation de la caisse sécurisée ; Attestation individuelle de l’éditeur ; Volet 2 · signature du représentant légal ; Ce que dit la loi |
| N25.9 | `images-module-25/N25.9-pdf-attestation-individuelle-editeur-version-maj` | Attestation de la caisse sécurisée ; Attestation individuelle de l’éditeur ; Attestations de cet établissement ; Volet 2 · signature du représentant légal ; Ce que dit la loi |
| N26.20 | `images-module-26/N26.20-caisse-securisee-panneau-etablissement-vue-fonta`, `images-module-26/N26.20-caisse-securisee-panneau-etablissement-vue-s-had` | Caisse sécurisée |
| N6.10 | `images-module-06/N6.10-caisse-securisee-etablissement-montreuil-vu-s-ha` | Caisse sécurisée |
| N6.6 | `images-module-06/N6.6-archives-de-la-caisse`, `images-module-06/N6.6-archives-echec`, `images-module-06/N6.6-archives-vide`, `images-module-06/N6.6-fichier-archive-signee-exercice-clos` | Archives de la caisse |
| N6.7 | `images-module-06/N6.7-attestation-a-signer`, `images-module-06/N6.7-attestation-signee`, `images-module-06/N6.7-attestation-signee-a-la-main`, `images-module-06/N6.7-pdf-attestation-editeur-etablissement`, `images-module-06/N6.7-pdf-volet-2-signe-attestation` | Attestation de la caisse sécurisée ; Attestation individuelle de l’éditeur ; Volet 2 · signature du représentant légal ; Ce que dit la loi |

## Boutons qui ouvrent

- « Caisse sécurisée » (E25.9) : E6.8 · Caisse sécurisée
- « Afficher le mot de passe » (E25.9)
- « Afficher » (E26.5) : E6.8 · Caisse sécurisée
- « Attestation » (E6.8) : N6.7 · Attestation de la caisse sécurisée
- « Archives » (E6.8) : N6.6 · Archives de la caisse

## Mène à

- `editeur/connexion` : « Ouvrir l’espace de l’éditeur »
- `etablissement/factures` : « TK-MTR-2027-008192 »
- `etablissement/inventaire-d-ouverture` : « Afficher »

## Tables

- `archives_fiscales` : l'archive signée d'un exercice clos de la caisse.
- `enregistrements_fiscaux` : une ligne du registre signé de l'établissement, numérotée et chaînée dans sa suite.
- `tetes_registre_fiscal` : la dernière ligne de chaque suite du registre signé d'un établissement, ligne que verrouille le geste qui en ajoute une.
- `traces_evenements` : l'adresse IP et le navigateur d'un événement du registre signé, rangés à part de son contenu signé.

## Lot

- L20, L26

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/versions-des-regles-fiscales`, `commun/journee-de-caisse`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Caisse et clôtures

- Caisse et clôtures (CAC16) :
  - [CAC17] Tout établissement, cabinet d'expertise comptable compris, a la caisse sécurisée, ses clôtures et son ticket Z (dans un établissement d'un cabinet, sa clôture du jour, faite d'elle-même à minuit et montrée dans « Clôtures »), même quand la loi ne l'exige pas : société dispensée par la loi (franchise en base, remboursement forfaitaire agricole, opérations toutes exonérées), société qui facture toutes ses ventes à des professionnels, société dont tous les paiements de toutes les ventes passent directement par un établissement de crédit (tolérance du BOFiP, qui tombe au premier paiement reçu autrement), établissement de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon, où la TVA ne s'applique pas ; les factures payées par des particuliers y passent comme les tickets.
  - [CAC86] Journal des événements :
    - [CAC87] S'inscrivent : l'abandon d'une vente, chaque ligne retirée, chaque baisse du prix d'une ligne avant validation (du prix d'avant sa saisie au prix saisi), et chaque clôture du jour avec son numéro et ses totaux ; s'y inscrivent aussi chaque addition provisoire imprimée, chaque table abandonnée à la clôture du jour et chaque ligne tracée d'un séjour en cours (décision de Claude, option recommandée).
    - [CAC88] JET 130 : l'ouverture ou le retrait des pièces de l'établissement à l'expert-comptable de la société (lien d'un cabinet ou déclaration), avec l'identifiant du lien ou de la déclaration (voir « Cabinets d'expertise comptable ») ; la source de ce numéro, le référentiel du journal des événements, se vérifie au lot qui le code (décision de Claude, option recommandée).
    - [CAC89] Les simples gestes d'écran (recherches, ajouts de lignes, ouvertures de fenêtres, chiffres en cours de frappe) ne s'y inscrivent pas.
  - [CAC113] Attestation :
    - [CAC114] Une attestation de l'éditeur par établissement et par version majeure de PILIQI, valable pour les versions mineures de sa racine, même pour plusieurs établissements d'une même société, établie au nom du représentant légal de l'éditeur, qui en signe le modèle une fois par version majeure, avec la date de la validation de la société, ou de la création de l'établissement dans une société validée, pour date d'acquisition, délivrée d'elle-même à cette date et à chaque version majeure, l'ancienne restant téléchargeable (BOI-TVA-DECLA-30-10-30, § 370 à 390 ; voir « Administration de l'éditeur ») (version majeure, représentant légal, date d'acquisition : décision de Claude).
    - [CAC115] C'est une attestation individuelle, conforme au modèle de l'administration ; PILIQI dit partout « caisse sécurisée » (au menu d'un établissement d'un cabinet, « Registre sécurisé »), jamais « certifiée ». Le site public, les aides et les écrans disent ce qui prouve la caisse, l'attestation individuelle de l'éditeur et la loi qui la reconnaît, sans parler de certificat (décision de l'éditeur).
    - [CAC116] L'attestation ne couvre que ce qui est enregistré dans PILIQI : un autre outil qui encaisse lui-même des particuliers a ses propres obligations (CGI, art. 286, I, 3° bis ; BOI-TVA-DECLA-30-10-30, § 40 et 280) (décision de Claude, option recommandée).
    - [CAC117] L'attestation et les aides citent, pour l'obligation de la caisse, l'art. L. 216-40 du CIBS (ancien art. 286, I, 3° bis du CGI) et, pour la preuve par l'attestation, les art. 286, I, 3° bis et 1770 duodecies du CGI, dans leur rédaction issue de la loi n° 2026-103 du 19/02/2026 et, pour l'art. 286, de la loi n° 2026-534 du 25/06/2026 ; dans un établissement de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon, où cette obligation, qui suit la TVA, ne vaut pas, les aides ne disent jamais que la loi y impose la caisse sécurisée.
    - [CAC118] Le volet 2 de chacune est signé par le représentant légal de la société ou son mandataire, dans l'application par le propriétaire qui a validé la société en saisissant le code du courrier recommandé envoyé au nom du représentant légal, ou à la main ; un propriétaire devenu propriétaire par transmission signe à la main.
- [CAC120] Registre signé (décision de Claude, option recommandée) : il tient six suites, chacune numérotée sans trou et chaînée par l'empreinte de sa ligne précédente : tickets, factures, avoirs, paiements, clôtures, événements ; sa liste les montre ensemble, dans l'ordre de leurs horodatages, et son pied compte la somme des six. La loi (CGI, art. 286, I, 3° bis ; CIBS, art. L. 216-40) demande l'inaltérabilité, la sécurisation, la conservation et l'archivage, pas un nombre de suites. Chaque suite reçoit : « tickets », les tickets ; « factures », toutes les factures, d'acompte, de situation et rectificatives comprises ; « avoirs », tous les avoirs ; « paiements », tout mouvement d'argent ou de crédit (paiement, contre-passation, remboursement noté, crédit d'avoir utilisé, dépôt de garantie reçu, rendu ou gardé, indemnité, paiement d'un rachat, règlement d'un déposant) ; « clôtures », les tickets Z et les clôtures du mois et de l'exercice ; « événements », chaque ligne du journal des événements. Un reçu (RP, RR, RAC, IND) est le PDF de son mouvement, pas une ligne de plus (décision de Claude, option recommandée). « Afficher », sur une ligne du registre, ouvre sa fiche, lue par son uuid dans l'établissement actif, sans rien écrire : suite, numéro, horodatage, opérateur, document désigné par son numéro, avec un lien vers sa fiche pour qui la lit, empreinte entière, empreinte de la ligne précédente et signature entière (décision de Claude, option recommandée). « Vérifier l'intégrité », sur le registre, et la vérification d'une archive signée recalculent les empreintes et les signatures sans rien écrire d'autre que l'alerte d'une rupture, et disent « Chaîne vérifiée le JJ/MM/AAAA à HH:MM : intacte. » ou « La chaîne est rompue à l'enregistrement n° [N] : PILIQI en recherche la cause, rien n'est à faire de votre côté. », pour une archive « Cette archive ne se vérifie pas : PILIQI en recherche la cause, rien n'est à faire de votre côté. », l'éditeur l'apprenant par ses alertes, jamais par l'écran (voir « Écrans », « Une alerte d'intégrité »).

### Lois à relire avant leur lot · [LOI62] L20 · Registre signé et journal des événements

- [LOI64] **S073** (source non officielle) · CIBS, L. 216-40, et CGI, art. 1770 duodecies, dans leur version au 01/01/2027, loi n° 2026-534 du 25/06/2026 et son décret d'application (JO), BOI-TVA-DECLA-30-10-30 et BOI-LETTRE-000242 : l'attestation individuelle de l'éditeur vaut-elle encore après le 31/12/2026, ou seul le certificat d'un organisme accrédité ? Jusqu'au 31/12/2026, elle est confirmée (loi n° 2026-103, art. 125 ; ACTU-2026-00073), sans date de fin connue au 25/12/2026. L. 216-40 est le numéro de l'ordonnance n° 2026-671 ; l'art. 286 du CGI reste en vigueur (ordonnance n° 2025-1247, art. 15 ; BOI-RES-TVA-000253, § 2.1 et 2.3) ; l'art. 1770 duodecies réécrit et le LPF, L. 80 O, ne nomment que le « certificat ». Règles : « Caisse et clôtures », « Une attestation de l'éditeur par établissement » et « Les données archivées de la caisse ». Aussi L26. Sans attestation dans le texte lu, l'éditeur choisit entre un certificat (NF 525 ou équivalent) et dire aux sociétés que PILIQI ne couvre plus cette preuve.
