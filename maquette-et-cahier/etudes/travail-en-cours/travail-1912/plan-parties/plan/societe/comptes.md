---
paths:
  - "app/Domain/Authorization/**/AutorisationSociete*"
  - "app/Domain/Authorization/**/RoleSociete*"
  - "app/Domain/Tenancy/**/CompteSociete*"
  - "app/Domain/Tenancy/**/TransmissionPropriete*"
  - "app/Domain/Tenancy/**/NominationAdministrateur*"
  - "app/Filament/Societe/**/Comptes*"
  - "app/Filament/Societe/**/TransmettreLaPropriete*"
  - "tests/**/ComptesSociete*"
  - "tests/**/TransmissionDeLaPropriete*"
  - "database/migrations/*_create_autorisations_societe_table.php"
  - "database/migrations/*_create_transmissions_propriete_table.php"
  - "database/migrations/*_create_users_table.php"
---

# Comptes

Comptes de la société : création, rôles, autorisations, suspension, retrait et réintégration, nomination d'un administrateur et son alerte, transmission de la propriété.

## Boutons qui l’ouvrent

- « Comptes » (entrée de menu) : Propriétaire et chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée, chaque geste selon ses autorisations : comptes de la société, rôles et autorisations ; route `/societe/{uuid}/societe/comptes`. À ne pas confondre avec l’onglet « Comptes » du dossier (comptabilité)
- « Transmettre la propriété » (page hors menu) : Propriétaire, puis l’administrateur actif qui suit le lien de 24 heures et confirme
- « Nomination gardée ou annulée (carte de l’« À faire ») » (page hors menu) : Propriétaire

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Redonner l’accès | E4.13, N4.13 | Confirmé, renouvelle le mot de passe du compte et ferme ses sessions. | `users`, `sessions` | connexion-et-securite.md:80, connexion-et-securite.md:81, connexion-et-securite.md:82 |
| Modifier sa portée et ses autorisations de société | E4.13, N4.13 | La fenêtre enregistre la portée et les cases de l’administrateur, refusées si elles ont changé depuis son ouverture. | `affectations`, `autorisations_affectations`, `autorisations_societe` | comptes-et-equipe.md:37, comptes-et-equipe.md:95 |
| Changer de rôle | E4.13, N4.13 | Confirmé, change le rôle du compte, qui garde son identifiant et son historique. | `users`, `affectations`, `autorisations_affectations`, `autorisations_societe` | comptes-et-equipe.md:76, comptes-et-equipe.md:78, comptes-et-equipe.md:85 |
| Suspendre | E4.13, N4.13 | Confirmé, suspend le compte et ferme ses sessions. | `users`, `sessions` | comptes-et-equipe.md:86 |
| Retirer de la société | E4.13, N4.13 | Confirmé, retire le compte de la société et ferme ses sessions. | `users`, `sessions` | comptes-et-equipe.md:75, comptes-et-equipe.md:86 |
| Descendre | E9.8, N10.3, N26.2, N5.9 | Bouton de la page du fond : descend une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Retirer | E9.8, N10.3, N26.2, N5.9 | Bouton de la page du fond : retire une carte de graphique et garde le choix (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Monter | E9.8, N10.3, N26.2, N5.9 | Bouton de la page du fond : monte une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | tableau-de-bord.md:79 |
| Envoyer la proposition | N4.13, T8 | Enregistre la proposition de transmission et envoie son lien de 24 heures à l’administrateur choisi. | `transmissions_propriete` | comptes-et-equipe.md:102, comptes-et-equipe.md:104, comptes-et-equipe.md:106 |
| Créer l’administrateur | N9.10 | Crée le compte de l’administrateur, avec son identifiant, sa portée et ses cases. | `users`, `affectations`, `autorisations_affectations`, `autorisations_societe` | comptes-et-equipe.md:37, comptes-et-equipe.md:89 |
| Refuser la proposition | T1, T2, T5, T6, T7 | La personne choisie refuse : la proposition tombe et le propriétaire est prévenu. | `transmissions_propriete` | comptes-et-equipe.md:102 |
| Accepter la propriété | T1, T2, T5, T6, T7 | La propriété passe : le compte devient propriétaire, l’ancien devient administrateur, et le journal des événements de chaque établissement le note. | `transmissions_propriete`, `users`, `affectations`, `autorisations_affectations`, `autorisations_societe`, `clotures_caisse_personnelles`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `recuperations_propriete`, `codes_confirmation` | comptes-et-equipe.md:103, comptes-et-equipe.md:104, comptes-et-equipe.md:107 |
| Annuler la transmission | T9 | Annule la proposition en attente. | `transmissions_propriete` | comptes-et-equipe.md:104 |
| Renvoyer le lien | T9 | Renvoie à la même adresse un lien neuf, valable jusqu’à la même heure. | `transmissions_propriete` | comptes-et-equipe.md:104 |
| Enregistrer (dirigeant non salarié) | E21.2 | Déclare qu’un compte est dirigeant non salarié, ou ne l’est plus : ses notes de frais vont au compte des dirigeants. | `users` | comptabilite.md:49, comptabilite.md:50 |
| Réintégrer | E21.2 | Réintègre un compte retiré, dans la limite des comptes de l’abonnement. | `users` | comptes-et-equipe.md:75, comptes-et-equipe.md:86 |
| Réactiver | E21.2 | Réactive un compte suspendu, dans la limite des comptes de l’abonnement. | `users` | comptes-et-equipe.md:86 |

### Sans effet

- Créer un administrateur N
- Transmettre la propriété
- Modifier la portée et les autorisations de société L. Fontaine · Administrateur Accès aux…
- Attribuer
- Corriger
- Noter une CA3

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E21.2 | `images-module-1d/images-module-21-E21.2-101-comptes-colonne-paie`, `images-module-1d/images-module-21-E21.2-101-comptes-colonne-paie-administrateur-d-une-selection`, `images-module-1d/images-module-21-E21.2-comptes-suspendus-et-retires`, `images-module-1d/images-module-21-E21.2-fiche-compte-dirigeant-non-salarie` | Comptes ; J. Masson ; Notes de frais |
| E4.13 | `images-module-1d/images-module-04-E4.13-101-comptes-portee-et-autorisations-de-societe` | L. Fontaine ; Établissements ; Autorisations de société |
| E9.10 | `images-module-1d/images-module-09-E9.10-comptes-autorisations-facture-electronique` | Comptes |
| E9.8 | `images-module-1d/images-module-09-E9.8-a-faire-nomination-deja-decidee` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| EM06 | `images-module-2b/EM06-transmission-proposition` | Le propriétaire de la SAS Mobile Express vous propose la propriété |
| EM06b | `images-module-2b/EM06b-transmission-refus` | L. Fontaine a refusé la propriété |
| EM06c | `images-module-2b/EM06c-transmission-acceptation` | L. Fontaine a accepté la propriété |
| N10.3 | `images-module-10/N10.3-annulation-nomination-administrateur`, `images-module-10/N10.3-nomination-administrateur-gardee` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| N21.1 | `images-module-21/N21.1-comptes-lebrun-mobile-vu-n-lebrun` | Comptes |
| N21.3 | `images-module-21/N21.3-comptes-atelier-morel-vu-j-morel`, `images-module-21/N21.3-comptes-atelier-morel-vu-n-bernard-administrateu`, `images-module-21/N21.3-comptes-societe-vu-c-lemoine-administrateur-tous`, `images-module-21/N21.3-comptes-troc-multimedia-vu-j-masson` | Comptes |
| N26.2 | `images-module-26/N26.2-annulation-nomination-responsable-administrateur`, `images-module-26/N26.2-nomination-responsable-gardee-proprietaire` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Ma démonstration ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société |
| N26.22 | `images-module-26b/N26.22-administration-societe-cabinet-page-comptes` | Comptes |
| N4.13 | `images-module-04/N4.13-changement-role-administrateur-fontaine-fenetre`, `images-module-04/N4.13-fiche-administrateur-apres-enregistrement-sa-por`, `images-module-04/N4.13-retrait-compte-administrateur-fontaine-societe-c`, `images-module-04/N4.13-suspension-compte-administrateur-fontaine-confir`, `images-module-04/N4.13-transmission-propriete-societe-administrateur-fo` | L. Fontaine ; Établissements ; Autorisations de société |
| N5.9 | `images-module-24/N5.9-annulation-nomination-administrateur`, `images-module-24/N5.9-nomination-administrateur-gardee` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| N9.10 | `images-module-21/N9.10-fenetre-creer-administrateur`, `images-module-21/N9.10-fenetre-creer-administrateur-apres` | Comptes |
| T1 | `images-module-1d/images-module-2-T1-transmission-proposition`, `images-module-1c/images-module-2-T1-transmission-proposition` | Accepter la propriété de la société ; Transmission de la propriété |
| T2 | `images-module-1d/images-module-2-T2-transmission-refus`, `images-module-1c/images-module-2-T2-transmission-refus` | Accepter la propriété de la société ; Transmission de la propriété |
| T3 | `images-module-1d/images-module-2-T3-transmission-acceptee` | Tableau de bord ; À faire en tant que propriétaire |
| T4 | `images-module-2/T4-transmission-expiree` | Ce lien n’est plus valable, ou il ne vous est pas destiné. |
| T5 | `images-module-1d/images-module-2-T5-transmission-adresse-changee`, `images-module-1d/images-module-2-T5-transmission-adresse-prise`, `images-module-1d/images-module-2-T5-transmission-mot-de-passe`, `images-module-1c/images-module-2-T5-transmission-adresse-changee`, `images-module-1c/images-module-2-T5-transmission-adresse-prise`, `images-module-1c/images-module-2-T5-transmission-mot-de-passe` | Accepter la propriété de la société ; Transmission de la propriété |
| T6 | `images-module-1d/images-module-2-T6-transmission-mot-de-passe-identifiant`, `images-module-1c/images-module-2-T6-transmission-mot-de-passe-identifiant` | Accepter la propriété de la société ; Transmission de la propriété |
| T7 | `images-module-1d/images-module-2-T7-transmission-caisse-ouverte`, `images-module-1c/images-module-2-T7-transmission-caisse-ouverte` | Accepter la propriété de la société ; Transmission de la propriété |
| T8 | `images-module-1d/images-module-2-T8-transmission-proposer`, `images-module-1d/images-module-2b-T8-transmission-proposer-refus-v2` | Transmettre la propriété ; Propriétaire de la société |
| T9 | `images-module-1d/images-module-2b-T9-transmission-en-attente-v2` | Transmission de la propriété ; Où en est la proposition |

## Boutons qui ouvrent

- « i » (E21.2)
- « Fiche » (E21.2) : E9.10 · Comptes et rôles
- « Comptes » (E21.2) : N21.3 · Comptes · PILIQI
- « Voir la proposition » (EM06) : T1 · Transmission de la propriété
- « Voir les chiffres » (N10.3)
- « Membres et équipes » (N26.22)
- « Afficher le mot de passe » (N4.13)

## Mène à

- `acces/connexion` : « Déconnexion »
- `etablissement/equipe-de-l-etablissement` : « Redonner l’accès »
- `etablissement/tableau-de-bord` : « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur… », « Voir les chiffres »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »
- `societe/cabinet-comptable` : « Cabinet Exemple »
- `societe/charges` : « Corriger »
- `societe/declaration-ca3` : « Noter une CA3 »
- `societe/facture-electronique` : « Attribuer », « Voir »
- `societe/tableau-de-bord` : « Refuser la proposition », « Retour à mon espace », « Voir la liste », « Voir les chiffres »
- `societe/ventes` : « 10 », « Voir »

## Tables

- `autorisations_societe` : une ligne par autorisation de société cochée à un administrateur ; décocher supprime la ligne.
- `transmissions_propriete` : une demande de transmission de la propriété, du propriétaire ou d'un transfert forcé de l'éditeur, et son issue.
- `users` : un compte d'une société, avec son identifiant de connexion, son mot de passe, sa double authentification et ses préférences.

## Lot

- L04, L12, L47

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/double-authentification`, `commun/lecture-seule-et-fermeture`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
comptes-et-equipe.md:16
comptes-et-equipe.md:17
comptes-et-equipe.md:18
comptes-et-equipe.md:32
comptes-et-equipe.md:33
comptes-et-equipe.md:34
comptes-et-equipe.md:35
comptes-et-equipe.md:36
comptes-et-equipe.md:37
comptes-et-equipe.md:38
comptes-et-equipe.md:39
comptes-et-equipe.md:40
comptes-et-equipe.md:41
comptes-et-equipe.md:42
comptes-et-equipe.md:43
comptes-et-equipe.md:44
comptes-et-equipe.md:45
comptes-et-equipe.md:46
comptes-et-equipe.md:47
comptes-et-equipe.md:48
comptes-et-equipe.md:56
comptes-et-equipe.md:57
comptes-et-equipe.md:58
comptes-et-equipe.md:59
comptes-et-equipe.md:60
comptes-et-equipe.md:61
comptes-et-equipe.md:62
comptes-et-equipe.md:63
comptes-et-equipe.md:64
comptes-et-equipe.md:65
comptes-et-equipe.md:66
comptes-et-equipe.md:67
comptes-et-equipe.md:68
comptes-et-equipe.md:69
comptes-et-equipe.md:76
comptes-et-equipe.md:77
comptes-et-equipe.md:78
comptes-et-equipe.md:79
comptes-et-equipe.md:80
comptes-et-equipe.md:81
comptes-et-equipe.md:82
comptes-et-equipe.md:83
comptes-et-equipe.md:84
comptes-et-equipe.md:85
comptes-et-equipe.md:86
comptes-et-equipe.md:87
comptes-et-equipe.md:88
comptes-et-equipe.md:89
comptes-et-equipe.md:90
comptes-et-equipe.md:91
comptes-et-equipe.md:95
comptes-et-equipe.md:96
comptes-et-equipe.md:97
comptes-et-equipe.md:98
comptes-et-equipe.md:99
comptes-et-equipe.md:100
comptes-et-equipe.md:101
comptes-et-equipe.md:102
comptes-et-equipe.md:103
comptes-et-equipe.md:104
comptes-et-equipe.md:105
comptes-et-equipe.md:106
comptes-et-equipe.md:107
comptes-et-equipe.md:108
