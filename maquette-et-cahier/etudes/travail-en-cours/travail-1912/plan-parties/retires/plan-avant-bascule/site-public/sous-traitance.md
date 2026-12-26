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

<!-- RÈGLES -->
donnees-personnelles.md:37
donnees-personnelles.md:38
donnees-personnelles.md:39
