---
paths:
  - "app/Domain/Tenancy/**"
  - "app/Filament/App/**/*Poste*"
  - "app/Policies/*Poste*"
  - "tests/**/*Poste*"
  - "database/migrations/*_create_postes_reconnus_table.php"
---

# Postes reconnus

Postes reconnus de l’établissement (route `postes-reconnus`) : reconnaître ce navigateur, retirer un poste et fermer ses sessions, retrait d’office après 13 mois.

## Boutons qui l’ouvrent

- « Postes reconnus » (entrée de menu) : Menus de la maquette : propriétaire, administrateur, responsable ; jamais dans un établissement d’un cabinet. Accès : propriétaire, responsable de l’établissement et administrateur autorisé à nommer et retirer les responsables (« Connexion et sécurité des comptes »).
- « Postes reconnus (lien du profil) » (page hors menu) : Propriétaire, responsable de l’établissement et administrateur autorisé à nommer et retirer les responsables, depuis leur profil ; le profil ne montre les postes qu’en lecture

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Retirer | E26.5, N26.20, PR1, PR2, PR3, PR4, PR5 | Confirmé, retire le poste et ferme les sessions ouvertes depuis lui, sauf celle de qui retire. | `postes_reconnus`, `sessions` | CNX77, CNX78 |
| Reconnaître ce navigateur | PR1, PR3, PR5 | Confirmé, reconnaît ce navigateur sous le nom saisi. | `postes_reconnus` | CNX76, CNX78 |

### Sans effet

- Reconnaître ce navigateur Nom du poste * Ne reconnaissez qu’un ordinateur de l’établissem…
- Reconnaître ce navigateur Nom du poste * Un poste de l’établissement porte déjà ce nom :…
- Reconnaître ce navigateur Nom du poste * Le nom du poste tient en 60 caractères au plus.…
- Reconnaître ce navigateur Nom du poste * Saisissez le nom du poste. Ne reconnaissez qu’un…
- Retirer le poste « Comptoir arrière » ? Ce poste n’ouvrira plus aucun compte dont le mot…
- Retirer le poste « Caisse 1 » ? Ce poste n’ouvrira plus aucun compte dont le mot de passe…
- Retirer le poste « Comptoir arrière » ? Ce poste est déjà retiré. Ce poste n’ouvrira plus…

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E26.5 | `images-module-1d/images-module-26-E26.5-liste-postes-telephone` | Postes reconnus |
| N26.20 | `images-module-26/N26.20-postes-reconnus-panneau-etablissement-vue-s-hadd` | Postes reconnus |
| PR1 | `images-module-1d/images-module-2c-PR1-postes-reconnus-administrateur`, `images-module-2c/PR1-postes-reconnus-bulle`, `images-module-2c/PR1-postes-reconnus-proprietaire`, `images-module-2c/PR1-postes-reconnus-responsable`, `images-module-2c/PR1-postes-reconnus-vide` | Postes reconnus ; Aucun poste reconnu : ces comptes ne peuvent pas se connecter. |
| PR2 | `images-module-2c/PR2-postes-reconnus-telephone-v2` | Postes reconnus |
| PR3 | `images-module-1d/images-module-2c-PR3-reconnaitre`, `images-module-1d/images-module-2c-PR3-reconnaitre-bulle`, `images-module-1d/images-module-2c-PR3-reconnaitre-refus-deja-pris`, `images-module-1d/images-module-2c-PR3-reconnaitre-refus-long`, `images-module-1d/images-module-2c-PR3-reconnaitre-refus-vide` | Postes reconnus |
| PR4 | `images-module-2c/PR4-retirer`, `images-module-2c/PR4-retirer-ce-navigateur`, `images-module-2c/PR4-retirer-deja-retire` | Postes reconnus |
| PR5 | `images-module-2c/PR5-lecture-seule-cede`, `images-module-2c/PR5-lecture-seule-suspendu` | Postes reconnus |

## Boutons qui ouvrent

- « i » (PR1)

## Mène à

- `etablissement/equipe-de-l-etablissement` : « Voir l’équipe »

## Tables

- `postes_reconnus` : un navigateur reconnu d'un établissement, seul endroit où un compte s'ouvre avec son identifiant pour mot de passe.

## Lot

- L07

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/outillage`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Connexion et sécurité des comptes

- Premier mot de passe (CNX68) :
  - [CNX75] Témoin d'un poste reconnu (décision de Claude) : exempté de consentement, il ne sert que la connexion et sa sécurité ; il dure 13 mois et se renouvelle à chaque connexion réussie depuis ce poste ; chaque poste retient sa dernière connexion ; un poste sans connexion depuis 13 mois est retiré d'office par PILIQI, au journal d'audit, et sa liste le montre « Retiré d'office » ; la ligne d'un poste retiré s'efface 1 an après son retrait, le journal d'audit gardant les gestes.
  - [CNX76] Postes reconnus : le propriétaire, un responsable de l'établissement et un administrateur autorisé à nommer et retirer les responsables, dans les établissements de sa portée, reconnaissent et retirent les postes ; la page « Postes reconnus » s'ouvre à eux et, parmi les comptes qui attendent un poste, ne montre à cet administrateur que les responsables ; chaque reconnaissance et chaque retrait s'inscrivent au journal d'audit. Un établissement d'un cabinet d'expertise comptable n'a pas de postes reconnus, aucun de ses comptes n'ayant son identifiant pour mot de passe (décision de Claude, option recommandée).
    - [CNX77] Retirer un poste ferme, dans la même transaction, toutes les sessions ouvertes depuis ce poste, quel que soit le compte, sauf celle de qui retire ; chaque session retient le poste par lequel elle s'est ouverte, par son uuid, jamais par son jeton ; la fenêtre « Retirer » le dit : « Les sessions ouvertes depuis ce poste se ferment, sauf la vôtre. ». Une session ne retient qu'un poste d'un établissement de la portée de son compte, et la fenêtre ne dit ni combien de sessions se ferment ni lesquelles (décision de Claude).
    - [CNX78] « Retirer » est toujours permis, même dans un établissement en lecture seule ; « Reconnaître ce navigateur » est permis tant que l'équipe de l'établissement se gère (suspension, fermeture temporaire, résiliation), et refusé dans un établissement cédé ou fermé pour cessation, par « Cet établissement est fermé : aucun navigateur ne s'y reconnaît plus. » (décision de Claude).
