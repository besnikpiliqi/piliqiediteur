---
paths:
  - "app/Domain/Facturation/**/*{LienDuDevis,ReponseDuDevis,ReponseAuDevis,RepondreAuDevis}*"
  - "app/Filament/App/**/*{LienDuDevis,ReponseDuDevis,ReponseAuDevis,RepondreAuDevis}*"
  - "app/Policies/*{LienDuDevis,ReponseDuDevis,ReponseAuDevis,RepondreAuDevis}*"
  - "tests/**/*{LienDuDevis,ReponseDuDevis,ReponseAuDevis,RepondreAuDevis}*"
  - "app/Http/Controllers/**/*Devis*"
  - "resources/views/**/*lien-du-devis*"
  - "resources/views/**/*reponse-du-devis*"
  - "resources/views/devis/reponse*"
  - "database/migrations/*_create_liens_des_devis_table.php"
---

# Lien du devis

Page publique du lien d’un devis envoyé : lecture du devis et de son PDF, acceptation en deux temps ou refus, confirmation, rétractation en ligne d’un particulier, et ses états (expiré, retiré, remplacé, inconnu, société suspendue).

## Boutons qui l’ouvrent

- « Lien du devis » (page hors menu) : Le client qui a reçu le lien du devis, sans compte ni session (route publique `/devis/{jeton}`, `cahier/5` § 2.5).

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Refuser le devis | N7.1 | Enregistre le refus du client, une seule fois. | `liens_des_devis`, `devis` | `DVS40`, `DVS43` |
| Accepter le devis avec obligation de paiement | N7.1 | Enregistre l’acceptation avec ses traces et envoie au client le devis signé ; pour un contrat de location proposé par le lien, le signe. | `liens_des_devis`, `devis`, `contrats_location`, `sequences_documents`, `envois_documents` | `DVS40`, `DVS41`, `DVS47`, `HCL114` |
| Confirmer la rétractation | N7.1 | Enregistre la rétractation du particulier et lui envoie l’accusé de réception. | `liens_des_devis`, `devis`, `envois_documents` | `DVS45` |

### Sans effet

- Télécharger le devis signé (PDF)
- Vérifier ma réponse
- Modifier ma réponse
- Télécharger le devis (PDF)
- Renoncer au contrat ici

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N7.1 | `images-module-07/N7.1-lien-devis-accepte`, `images-module-07/N7.1-lien-devis-email-en-echec`, `images-module-07/N7.1-lien-devis-expire`, `images-module-07/N7.1-lien-devis-inconnu`, `images-module-07/N7.1-lien-devis-particulier`, `images-module-07/N7.1-lien-devis-professionnel`, `images-module-07/N7.1-lien-devis-recapitulatif`, `images-module-07/N7.1-lien-devis-refuse`, `images-module-07/N7.1-lien-devis-remplace-par-un-envoi`, `images-module-07/N7.1-lien-devis-reponse-incomplete`, `images-module-07/N7.1-lien-devis-retire`, `images-module-07/N7.1-lien-devis-societe-suspendue`, `images-module-07/N7.1-pdf-des-la-premiere-visite`, `images-module-07/N7.1-retractation-adresse-invalide`, `images-module-07/N7.1-retractation-delai-passe`, `images-module-07/N7.1-retractation-en-ligne`, `images-module-07/N7.1-retractation-formulaire`, `images-module-07/N7.1-retractation-pas-de-droit`, `images-module-07/N7.1-retractation-recue`, `images-module-07/N7.1-retractation-societe-suspendue` | Votre devis signé ; Votre droit de rétractation ; Votre devis ; Comment ça marche ; Votre réponse ; Vérifiez votre réponse ; Conservez ce devis ; Renoncer au contrat |

## Mène à

- `etablissement/factures` : « Télécharger le devis (PDF) », « Télécharger le devis signé (PDF) »
- `site-public/aide-et-contact` : « Aide »
- `site-public/conditions-generales` : « Conditions générales d’utilisation »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »

## Tables

- `liens_des_devis` : lien de réponse d'un envoi de devis ou de contrat de location, réponse du client en ligne ou notée par l'établissement, et rétractation, chacune écrite une seule fois.

## Lot

- L25, L97

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/lien-du-devis`, `commun/documents-de-vente`, `commun/demandes-repetees`, `commun/calcul-des-ventes`, `commun/lecture-seule-et-fermeture`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
