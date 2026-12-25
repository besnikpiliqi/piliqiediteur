---
paths:
  - "resources/views/site-public/aide-et-contact*"
  - "app/Http/Controllers/SitePublic/AideEtContact*"
  - "tests/Feature/SitePublic/AideEtContact*"
  - "tests/Browser/SitePublic/AideEtContact*"
  - "**/*{AideEtContact,DemandeDeRecuperationPublique}*"
  - "**/*{AideEtContact,DemandeDeRecuperationPublique}*/**"
---

# Aide et contact

Page publique « Aide et contact » (SP10 : en-cours/site-public/SP10-aide-et-contact.html, absente du relevé ; N13 ; E21.5 « Exercer mes droits » ; E25.5-aide-et-contact-demande), adresse e-mail et adresse postale de l’éditeur, sans formulaire sur la page ; N13-aide-et-contact-recuperation est la même page, sans formulaire, ouverte avec l’objet « Récupération de l’accès du propriétaire ». Le formulaire de la demande de récupération ou de transfert est la page à part E25.5-aide-et-contact-formulaire, ouverte par « Faire la demande » : il écrit demandes_recuperation et pieces_demande_recuperation par l’action de editeur/recuperations. « Écrire à l’éditeur » du menu du compte est dans commun/menu-du-compte ; les pages d’aide, dans site-public/aide.

## Boutons qui l’ouvrent

- « Aide et contact (pied du site public, lien « Aide » des pages de connexion et des e-mails) » (page publique) : visiteur, propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet
- « Aide et contact (menu du compte de l’espace du cabinet, nouvel onglet ; chaque « Contacter l’éditeur ») » (entrée de menu) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet
- « Faire la demande (formulaire de la récupération ou du transfert) » (page hors menu) : visiteur, propriétaire, représentant légal

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Envoyer la demande | E25.5 | Enregistre la demande de récupération ou de transfert et ses pièces chiffrées (action de `editeur/recuperations`), avec la même réponse, que le SIREN soit inscrit ou non. | `demandes_recuperation`, `pieces_demande_recuperation` | ADM48 |

### Sans effet

- Se connecter
- Faire la demande
- Inscrire ma société

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E25.5 | `images-module-1d/images-module-25-E25.5-aide-et-contact-formulaire` | Demander la récupération ou le transfert ; Votre demande ; Après l’envoi ; Ce qui se passe ensuite ; Dans cette page ; Pages légales |
| N13 | `images-module-2b/N13-aide-et-contact` | Aide et contact ; Les cas les plus fréquents ; Nous écrire |
| SP10 | `site-public/SP10-aide-et-contact` | Une question ? Une personne vous répond ; Par e-mail ; Par courrier ; L’aide, tout de suite ; Les réponses, avant de nous écrire ; Commencez par 14 jours gratuits |

## Boutons qui ouvrent

- « Aller au contenu » (E25.5)
- « Menu » (E25.5)
- « Votre demande » (E25.5)
- « Après l’envoi » (E25.5)
- « Ce qui se passe ensuite » (E25.5)
- « Aide » (N13) : N13 · Aide et contact

## Mène à

- `acces/connexion` : « P PILIQI », « PPILIQI », « Se connecter »
- `acces/inscription` : « Inscrire ma société »
- `site-public/conditions-generales` : « Conditions générales », « Conditions générales d’utilisation »
- `site-public/cookies-et-traceurs` : « Cookies et traceurs », « « Cookies et traceurs » »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »

## Tables

- Aucune à elle.

## Lot

- L108, L84

## Fichiers communs

- `commun/site-public`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/outillage`, `commun/organisation`, `commun/emails-audit-et-fichiers`, `commun/isolation`, `commun/conservation`, `commun/fichiers-recus-et-place`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
