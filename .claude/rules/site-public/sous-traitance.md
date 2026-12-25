---
paths:
  - "resources/views/site-public/sous-traitance*"
  - "app/Domain/Rgpd/**"
  - "tests/Browser/SitePublic/SousTraitance*"
  - "**/*{SousTraitant,SousTraitance}*"
  - "**/*{SousTraitant,SousTraitance}*/**"
  - "database/migrations/*_create_sous_traitants_ulterieurs_table.php"
---

# Contrat de sous-traitance et sous-traitants de PILIQI

Pages publiques du contrat de sous-traitance (annexe des conditions générales) et de la liste des sous-traitants ultérieurs, changement annoncé (N21.10). Table : sous_traitants_ulterieurs.

## Boutons qui l’ouvrent

- « Contrat de sous-traitance et sous-traitants de PILIQI » (page publique) : visiteur, propriétaire

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

### Sans effet

- Se connecter
- Inscrire ma société

## Tâches

- `sous_traitants_ulterieurs` : écrite par une migration, sans écran ; PILIQI la lit seulement.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N21.10 | `images-module-21/N21.10-contrat-de-sous-traitance-page-publique`, `images-module-21/N21.10-sous-traitants-de-piliqi-page-publique`, `images-module-21/N21.10-sous-traitants-de-piliqi-page-publique-changement-annonce` | Contrat de sous-traitance ; Objet et durée ; Instructions et confidentialité ; Sous-traitants ultérieurs ; Aide ; Fin du contrat ; Audits ; Dans cette page |

## Boutons qui ouvrent

- « Aller au contenu » (N21.10)
- « Menu » (N21.10)
- « liste publiée » (N21.10) : N21.10 · Sous-traitants de PILIQI
- « Objet » (N21.10)
- « Instructions » (N21.10)
- « Sous-traitants » (N21.10)
- « Aide » (N21.10)
- « Fin du contrat » (N21.10)
- « Audits » (N21.10)
- « La liste » (N21.10)
- « Changements annoncés » (N21.10)
- « Ce qui n’est pas un sous-traitant » (N21.10)

## Mène à

- `acces/connexion` : « PPILIQI », « Se connecter »
- `acces/inscription` : « Inscrire ma société »
- `site-public/conditions-generales` : « Conditions générales »
- `site-public/cookies-et-traceurs` : « Cookies et traceurs », « « Cookies et traceurs » »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »

## Tables

- `sous_traitants_ulterieurs` : un sous-traitant ultérieur de PILIQI, avec la date de son annonce et celles de son service ; la liste publique se lit d'ici.

## Lot

- L80, L110

## Fichiers communs

- `commun/site-public`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/outillage`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`

## Règles

### Données personnelles

- [DPE37] Contrat de sous-traitance (décision de Claude) : annexe des conditions générales, acceptée avec elles par le propriétaire, à l'inscription et à chaque version ; il reprend les clauses types de la décision d'exécution (UE) 2021/915, autorisation générale des sous-traitants ultérieurs (clause 7.7, option 2) ; leur liste est publique (nom, service, lieu des données), versionnée et datée, et tout ajout ou remplacement s'annonce trente jours avant, par e-mail au propriétaire et dans son « À faire », la société pouvant s'y opposer et résilier sans frais (RGPD, art. 28, § 2 et 3).
  - [DPE38] PILIQI n'a aucun sous-traitant ultérieur hors de l'Union européenne, et un service qui garderait des données hors de France se soumet d'abord à l'éditeur (voir « Outillage ») : l'hébergeur et ses sauvegardes (voir « Outillage »), le prestataire d'e-mail et le partenaire de la télétransmission de la CA3 ; la plateforme agréée est un destinataire que la société désigne par son accord formel, jamais un sous-traitant de PILIQI ; l'antivirus tourne sur les serveurs de PILIQI.
  - [DPE39] Stripe, prestataire du paiement d'une facture par un lien, est, comme la plateforme agréée, un destinataire que la société choisit sous son propre contrat, responsable de ses traitements, jamais un sous-traitant de PILIQI ni sur leur liste ; le compte Stripe de plateforme de l'éditeur sert à connecter le compte de la société, à y agir pour elle, à recevoir, sans aucune donnée du payeur, la commission que Stripe retient pour PILIQI sur chaque paiement (voir « Commission du paiement en ligne ») et à encaisser les abonnements à PILIQI (ADM73, ABO55) (commission retenue par Stripe : décision de l'éditeur ; aucune donnée du payeur : décision de Claude, option recommandée) ; la politique de confidentialité le dit (voir « Intégrations et paiement en ligne ») (RGPD, art. 4, 7° à 9°, et 28). La politique de confidentialité, et la mention que la page d'un lien de paiement lie, disent des traceurs de Stripe : leur finalité, la lutte contre la fraude au paiement par carte ; les données lues (appareil, navigateur, activité sur la page, adresse IP) ; leurs noms et durées (voir « Écrans ») ; leur destinataire, Stripe, qui déclare n'en faire que la lutte contre la fraude et la sécurité, avec les liens vers sa politique de confidentialité et ses réglages des témoins ; leurs responsables, l'éditeur de PILIQI, qui sert la page, et Stripe, conjointement (CNIL, lignes directrices du 17/09/2020, § 38) ; les droits de la personne (décision de Claude). Avant la mise en production, l'éditeur relit l'avenant de protection des données de Stripe Connect ; s'il fait de Stripe un sous-traitant de PILIQI, la question revient à l'éditeur (décision de Claude, option recommandée).
