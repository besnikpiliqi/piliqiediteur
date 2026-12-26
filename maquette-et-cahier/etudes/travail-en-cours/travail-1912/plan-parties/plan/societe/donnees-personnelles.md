---
paths:
  - "app/Domain/Rgpd/**/ReponseDemande*"
  - "app/Domain/Rgpd/**/ExportPersonne*"
  - "app/Domain/Rgpd/**/Limitation*"
  - "app/Domain/Rgpd/**/RegistreDesTraitements*"
  - "app/Domain/Rgpd/**/AvisDeViolation*"
  - "app/Domain/Rgpd/**/ApresVotreDepart*"
  - "app/Filament/Societe/**/DonneesPersonnelles*"
  - "app/Filament/Societe/**/ApresVotreDepart*"
  - "tests/**/DonneesPersonnelles*"
  - "tests/**/ApresVotreDepart*"
  - "database/migrations/*_create_demandes_personnes_table.php"
  - "database/migrations/*_create_exports_personnes_table.php"
  - "database/migrations/*_create_violations_signalees_table.php"
---

# Données personnelles

Demandes des personnes et leur réponse, export d'une personne, limitation, registres, avis de violation, effacement au bout des dix ans et départ de la société.

## Boutons qui l’ouvrent

- « Données personnelles » (entrée de menu) : Propriétaire et administrateur de tous les établissements
- « Données personnelles (panneau de l’établissement) » (entrée de menu) : Responsable de l’établissement, pour noter une demande
- « Données personnelles (menu de l’espace du cabinet) » (entrée de menu) : Propriétaire du cabinet, pour les données du cabinet
- « Après votre départ » (entrée de menu) : Propriétaire d’une société résiliée, jusqu’à son effacement

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer mon choix | C21b.4, E24.10, N21.8, N21.9 | Enregistre le choix « Effacer maintenant » ou « Garder jusqu’aux délais légaux », avec la double authentification et le nom de la société retapé. | `societes` | donnees-personnelles.md:49 |
| Noter la demande | N21.1, N21.2 | Note la demande de la personne, ses droits, sa date de réception et son canal. | `demandes_personnes` | donnees-personnelles.md:18, donnees-personnelles.md:21 |
| Limiter | N21.3, N21.4 | Met la fiche de la personne en « Utilisation limitée », avec son motif. | `clients` | donnees-personnelles.md:32, catalogue.md:34 |
| Préparer la réponse | N21.3, N21.4 | Fait le PDF de la réponse et note la demande répondue, avec ce qui est fait ou gardé. | `demandes_personnes` | donnees-personnelles.md:22, donnees-personnelles.md:24 |
| Anonymiser les fiches cochées | N21.3 | Confirmé, anonymise les fiches cochées ; une fiche refusée laisse la demande « Faite en partie » avec son motif. | `clients`, `demandes_personnes` | donnees-personnelles.md:30, donnees-personnelles.md:31, catalogue.md:33, catalogue.md:34 |
| Préparer le ZIP | N21.3 | Lance la préparation de l’export de la personne, pour les fiches et les établissements choisis. | `exports_personnes` | donnees-personnelles.md:28, donnees-personnelles.md:59 |
| Préparer de nouveau | N21.3 | Prépare de nouveau un export en échec ou effacé. | `exports_personnes` | donnees-personnelles.md:28, donnees-personnelles.md:59 |
| Envoyer au cabinet | N21.3 | Envoie au cabinet lié ou à l’expert-comptable déclaré le message qui le prévient. | `fils_messages`, `messages` | donnees-personnelles.md:24, echanges-cabinet-client.md:16 |
| Prolonger | N21.3 | La fenêtre confirmée prolonge l’échéance de deux mois au plus, avec son motif. | `demandes_personnes` | donnees-personnelles.md:21 |
| Effacer l’exercice 2016 | N21.6 | Confirmé, donne l’accord : la fonction des effacements vide les données et les fichiers de l’exercice dont le terme est passé, sans supprimer de ligne. | `factures`, `lignes_facture`, `avoirs`, `factures_achat`, `charges`, `pieces_de_charge`, `pieces_fournisseur`, `ecritures`, `lignes_ecriture`, `enregistrements_fiscaux`, `fils_messages`, `messages`, `lectures_fils`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `pieces_deposees`, `documents_remis`, `variables_paie`, `place_documents`, `exercices` | donnees-personnelles.md:48, place-des-documents.md:21 |
| Marquer comme lu | N21.7 | Marque lue l’étape de l’avis, avec son lecteur et l’instant. | `violations_signalees` | donnees-personnelles.md:41 |
| Effacer maintenant | N21.8 | Par le propriétaire, avec la double authentification et le nom de la société retapé, enregistre l’instruction d’effacer, que la fonction des effacements applique. | `societes` | donnees-personnelles.md:49, donnees-personnelles.md:50 |

### Sans effet

- Télécharger l’export complet
- Télécharger le PDF
- Régler maintenant
- Télécharger l’attestation
- Noter une demande
- Télécharger le contrat (PDF)
- Télécharger le registre (PDF)
- Préparer l’export
- Anonymiser
- Prolonger de deux mois
- Prévenir mon cabinet
- Préparer la lettre de prolongation
- Télécharger le ZIP
- Effacer
- Prévenir mon expert-comptable

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C21b.3 | `images-module-22/C21b.3-donnees-personnelles-du-cabinet-conservation` | Données personnelles ; Combien de temps PILIQI garde chaque donnée de votre cabinet ; Vigilance anti-blanchiment : fin de relation |
| C21b.4 | `images-module-22/C21b.4-pdf-attestation-de-depart-garder-jusqu-aux-delais-legaux` | Après votre départ ; Export complet |
| E24.10 | `images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi` | Après votre départ ; Export complet ; Factures de PILIQI |
| EM11 | `images-module-2b/EM11-violation-de-donnees` | Information sur une violation de vos données |
| EM21.1 | `images-module-21/EM21.1-email-demande-qui-echoit` |  |
| EM21.2 | `images-module-21/EM21.2-email-violation-de-donnees` |  |
| EM21.3 | `images-module-21/EM21.3-email-demande-transmise-par-piliqi`, `images-module-21/EM21.3-email-nouveau-sous-traitant` |  |
| EM21.4 | `images-module-21/EM21.4-email-attestation-de-depart` |  |
| N21.1 | `images-module-21/N21.1-contrat-de-sous-traitance`, `images-module-21/N21.1-donnees-personnelles-aucune-demande`, `images-module-21/N21.1-donnees-personnelles-cabinet`, `images-module-1d/images-module-21-N21.1-donnees-personnelles-compte-sans-acces`, `images-module-21/N21.1-donnees-personnelles-demandes`, `images-module-21/N21.1-donnees-personnelles-demandes-ouvertes`, `images-module-21/N21.1-donnees-personnelles-demandes-refusees`, `images-module-21/N21.1-donnees-personnelles-responsable-de-l-etablissement`, `images-module-21/N21.1-donnees-personnelles-societe-en-lecture-seule`, `images-module-21/N21.1-fenetre-noter-demande-espace-cabinet`, `images-module-21/N21.1-fenetre-noter-demande-espace-cabinet-apres`, `images-module-21/N21.1-registre-des-traitements`, `images-module-21/N21.1-sous-traitants-de-piliqi`, `images-module-21/N21.1-sous-traitants-de-piliqi-nouveau-sous-traitant-annonce`, `images-module-1c/images-module-21-N21.1-donnees-personnelles-compte-sans-acces` | Données personnelles ; Contrat de sous-traitance ; Registre des traitements faits dans PILIQI |
| N21.2 | `images-module-21/N21.2-noter-une-demande-aucune-nature`, `images-module-21/N21.2-noter-une-demande-reception-a-venir`, `images-module-21/N21.2-noter-une-demande-reception-le-31-janvier-2028`, `images-module-21/N21.2-noter-une-demande-remplie`, `images-module-21/N21.2-noter-une-demande-transmise-par-piliqi`, `images-module-21/N21.2-noter-une-demande-vide` | Données personnelles |
| N21.3 | `images-module-21/N21.3-anonymiser-refus-facture-due`, `images-module-21/N21.3-demande-echeance-passee`, `images-module-21/N21.3-demande-faite`, `images-module-21/N21.3-demande-faite-en-partie`, `images-module-21/N21.3-demande-introuvable`, `images-module-26c/N21.3-demande-introuvable`, `images-module-21/N21.3-demande-ouverte`, `images-module-21/N21.3-demande-prolongee`, `images-module-21/N21.3-demande-refusee`, `images-module-21/N21.3-donnees-personnelles-atelier-morel-vu-j-morel`, `images-module-21/N21.3-donnees-personnelles-atelier-morel-vu-n-bernard`, `images-module-21/N21.3-export-en-preparation`, `images-module-21/N21.3-export-expire`, `images-module-21/N21.3-export-pret`, `images-module-1d/images-module-21-N21.3-fenetre-limiter`, `images-module-21/N21.3-preparer-l-export`, `images-module-21/N21.3-prevenir-mon-cabinet`, `images-module-21/N21.3-prolonger-de-deux-mois`, `images-module-21/N21.3-prolonger-refuse-apres-l-echeance` | Camille Roux ; La demande ; Rechercher la personne ; Ce que vous faites ; Historique ; Mathieu Lambert ; Nadia Benhamou ; Élodie Marchand |
| N21.4 | `images-module-21/N21.4-pdf-lettre-de-prolongation`, `images-module-21/N21.4-pdf-reponse-a-votre-demande-acces-avec-export`, `images-module-21/N21.4-pdf-reponse-a-votre-demande-faite-en-partie` | Julien Faure ; La demande ; Prolongation ; Rechercher la personne ; Ce que vous faites ; Historique ; Camille Roux ; Élodie Marchand |
| N21.5 | `images-module-21/N21.5-pdf-registre-des-traitements` | Données personnelles ; Registre des traitements faits dans PILIQI |
| N21.6 | `images-module-21/N21.6-conservation`, `images-module-21/N21.6-conservation-aucun-exercice`, `images-module-21/N21.6-effacer-un-exercice`, `images-module-21/N21.6-effacer-un-exercice-annee-fausse`, `images-module-21/N21.6-effacer-un-exercice-code-faux` | Données personnelles ; Combien de temps PILIQI garde chaque donnée ; Exercices clos depuis dix ans |
| N21.7 | `images-module-21/N21.7-avis-de-violation-lu`, `images-module-21/N21.7-avis-de-violation-non-lu`, `images-module-21/N21.7-violations-signalees-aucune`, `images-module-21/N21.7-violations-signalees-liste` | Données personnelles ; Avis du 02/12/2027 ; Étapes ; Mesures prises et contact ; Lecture ; Violations signalées |
| N21.8 | `images-module-21/N21.8-apres-votre-depart-donnees-activite-effacees-il`, `images-module-21/N21.8-apres-votre-depart-export-en-preparation`, `images-module-21/N21.8-apres-votre-depart-export-pret`, `images-module-21/N21.8-effacer-maintenant` | Après votre départ ; Ce qui reste ; Attestation de départ ; Export complet |
| N21.9 | `images-module-21/N21.9-pdf-attestation-de-depart` | Après votre départ ; Export complet |

## Boutons qui ouvrent

- « Demandes » (C21b.3) : N21.1 · Données personnelles : espace comptable
- « Registre des traitements » (C21b.3)
- « Conservation » (C21b.3)
- « Violations signalées » (C21b.3)
- « Sous-traitants de PILIQI » (C21b.3)
- « Contrat de sous-traitance » (C21b.3)
- « Ouvrir la demande » (EM21.1) : N21.3 · Fiche d’une demande : reçue
- « Lire l’avis » (EM21.2) : N21.7 · Violations signalées : un avis non lu
- « Voir les sous-traitants » (EM21.3) : N21.1 · Données personnelles : nouveau sous-traitant annoncé
- « Toutes » (N21.1)
- « Ouvertes » (N21.1)
- « Faites » (N21.1)
- « Refusées » (N21.1)
- « Aperçu » (N21.1) : N21.5 · PDF « Registre des traitements faits dans PILIQI »
- « Retour aux demandes » (N21.3) : N21.1 · Données personnelles : les demandes
- « Rechercher » (N21.3) : N21.3 · Anonymiser : refus pour facture due
- « Voir la réponse » (N21.3) : N21.4 · PDF « Réponse à votre demande » : accès avec l’export joint

## Mène à

- `site-public/politique-de-confidentialite` : « Politique de confidentialité »
- `site-public/sous-traitance` : « Lire la page publique », « Voir la liste publique »

## Tables

- `demandes_personnes` : la demande d'une personne sur ses données, son échéance et sa réponse.
- `exports_personnes` : l'export des données d'une personne, pour sa demande, ou des pièces de paie d'un salarié nommé, préparé en arrière-plan.
- `violations_signalees` : une étape de l'avis d'une violation de données donné à la société, écrite par la fonction de la base des procédures de l'éditeur.

## Lot

- L80, L05

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/a-faire`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
donnees-personnelles.md:16
donnees-personnelles.md:17
donnees-personnelles.md:18
donnees-personnelles.md:19
donnees-personnelles.md:20
donnees-personnelles.md:21
donnees-personnelles.md:22
donnees-personnelles.md:23
donnees-personnelles.md:24
donnees-personnelles.md:25
donnees-personnelles.md:26
donnees-personnelles.md:27
donnees-personnelles.md:28
donnees-personnelles.md:29
donnees-personnelles.md:30
donnees-personnelles.md:31
donnees-personnelles.md:32
donnees-personnelles.md:33
donnees-personnelles.md:34
donnees-personnelles.md:35
donnees-personnelles.md:40
donnees-personnelles.md:41
donnees-personnelles.md:42
donnees-personnelles.md:43
donnees-personnelles.md:44
donnees-personnelles.md:45
donnees-personnelles.md:46
donnees-personnelles.md:47
donnees-personnelles.md:48
donnees-personnelles.md:49
donnees-personnelles.md:50
donnees-personnelles.md:51
donnees-personnelles.md:54
donnees-personnelles.md:56
donnees-personnelles.md:58
donnees-personnelles.md:59
donnees-personnelles.md:60
donnees-personnelles.md:61
donnees-personnelles.md:62
donnees-personnelles.md:64
donnees-personnelles.md:65
donnees-personnelles.md:66
lois-a-relire.md:166
lois-a-relire.md:168
outillage.md:76
