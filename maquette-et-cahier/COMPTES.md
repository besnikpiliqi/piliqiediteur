# Les comptes : qui voit quoi, et pourquoi

Cette page sépare la maquette **compte par compte**, pour que la logique des rôles puisse être reproduite à l'identique.

Chaque compte a sa page dans `modeles/comptes/` :

- ses droits, tels que la maquette les calcule ;
- son menu exact, dans l'ordre ;
- chaque écran tel qu'il le voit ;
- les écrans qui lui sont refusés.

Quand un écran est le même pour tous ceux qui y ont accès, la page renvoie à l'image de la galerie. Quand le compte voit autre chose, la page montre sa propre image : boutons en moins, ses seuls documents, graphiques absents, etc. La comparaison porte sur la structure (intertitres, boutons, colonnes, champs), pas sur les données.

Dans la maquette, on change de compte avec « Qui regarde ». Dans PILIQI, chaque compte est un vrai utilisateur : ses droits viennent de son rôle, de ses autorisations (`PermissionRegistry`) et des policies.

## La logique, en bref

### Trois espaces, jamais mélangés

| Espace | Panneau de PILIQI | Qui y entre |
| --- | --- | --- |
| Cabinet | `cabinet` | les comptes du cabinet comptable |
| Société | `societe` | le propriétaire et les administrateurs de la société |
| Établissement | `app` | les comptes d'un établissement, ainsi que le propriétaire et les administrateurs qui y ont accès |

**Le cabinet n'entre jamais dans un établissement.** Il voit la comptabilité de son client par le lien (dossier → « Ventes et achats », « Pièces », etc.), selon les huit cases que le client a cochées.

### Les comptes d'une société qui a des établissements

Les valeurs viennent de `CROLE` (`app-fin.js`) et de `droitsEtab()` (`app-etab.js`).

| Rôle | Où | Ce qu'il fait | Ce qu'il ne fait pas |
| --- | --- | --- | --- |
| **Propriétaire** (un seul par société) | toute la société, tous les établissements | tout : finances, TVA, page « Cabinet comptable », accord donné au cabinet, toutes les charges, tout le stock, graphiques, équipe | **il ne vend jamais** : pas de caisse |
| **Administrateur, tous les établissements** | tous les établissements | comme le propriétaire, et ses droits de société (gérer les établissements, nommer les responsables, régler les paramètres, redonner un accès) sont cochés un par un | il ne donne pas l'accord au cabinet ; il ne vend pas |
| **Administrateur, une partie des établissements** | seulement ses établissements | les établissements qu'on lui a confiés : leurs charges, leur stock | ni les finances, ni la TVA, ni le cabinet de la société ; il ne vend pas |
| **Responsable d'un établissement** | son établissement | vend ; voit tous les documents de l'établissement ; remises ; achats et leur validation ; paramètres ; équipe (créer des comptes) ; charges de l'établissement ; clôture de caisse | rien en dehors de son établissement ; pas de graphiques sauf autorisation |
| **Vendeur** | son établissement | vend et encaisse avec sa caisse personnelle (« Ma caisse ») ; clients ; devis ; ses factures | ne voit que ses propres factures ; pas d'achats, de fournisseurs, de paramètres, d'équipe, de téléchargements, de graphiques ni de clôture |
| **Observateur** | son établissement | consulte les fiches et les documents | ne vend rien, n'écrit rien |

Pour les comptes d'un établissement, les autorisations sont des cases (47 dans PILIQI, `AUT` dans `app-auts.js`). Chaque rôle part d'un modèle (`MODELE_AUT` : vendeur, observateur), et le responsable a tout. Trois cases sont réservées au propriétaire : télécharger les documents, voir les graphiques du tableau de bord, ajouter les charges.

### Les sociétés sans établissement dans PILIQI

Le dirigeant d'une société sans établissement dans PILIQI (par exemple une SAS de menuiserie, un hôtel, un médecin) a seulement l'espace société. Il y trouve :

- ses ventes, ses achats, sa banque, ses finances (charges, TVA, trésorerie, impôts…) ;
- l'échange avec son cabinet, dans le groupe « Mon cabinet » du menu : vue d'ensemble, à faire, messages, documents, déclarations, paie, juridique, mission, liaison ;
- sa société (identité, comptes et rôles, journal d'audit).

Le cabinet travaille alors sur les pièces et la banque. Ce point est encore ouvert : voir [ETAT.md](ETAT.md), question 12.

### Les comptes du cabinet

Droits par personne : `RIGHTS` dans `app-core.js`, avec leurs libellés dans `RK` (`app-cab.js`). La valeur 2 veut dire modifier, la valeur 1 consulter.

| Droit | Expert-comptable associée | Chef de mission | Collaboratrice | Gestionnaire de paie | Juriste |
| --- | --- | --- | --- | --- | --- |
| Production comptable | modifier | modifier | modifier | — | — |
| Télétransmission (EDI) | consulter | consulter | — | — | — |
| Signature des missions | consulter | — | — | — | — |
| Paie et DSN | modifier | consulter | — | modifier | — |
| Juridique | modifier | consulter | — | — | modifier |
| Inviter un client | consulter | consulter | — | — | — |
| Publier un conseil | consulter | consulter | — | — | — |
| Gérer l'équipe | consulter | — | — | — | — |

Chacun ne voit que les dossiers de son équipe (« Gérer l'équipe » d'un dossier), et seulement les onglets de ses droits. La matrice complète des rôles du cabinet est au chapitre 2 du cahier ([cahier/1-cahier-des-charges.md](cahier/1-cahier-des-charges.md), « Utilisateurs, rôles et droits »). Les tables qui portent ces droits sont dans les Parties 1 et 2 de [cahier/2-base-de-donnees/](cahier/2-base-de-donnees/0-index.md) ([partie 1](cahier/2-base-de-donnees/partie-01-socle.md), [partie 2](cahier/2-base-de-donnees/partie-02-verification-et-audit.md)) :

- `affectations` et `autorisations_affectations` ;
- `autorisations_societe` ;
- `liens_cabinet` et `autorisations_cabinet` ;
- `clients_confies`.

## Les 29 comptes de la maquette

Produit par `maquette/outils/comptes.js` d'après la base de la démonstration (Demonstration.comptes()), sans image. « Écrans » : les écrans que le menu du compte ouvre. « Refusés » : les écrans de ses pairs qui lui répondent par une page de refus.

| Compte | Nom | Rôle | Espace | Menu (entrées) | Écrans | Refusés | Page |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `jmorel` | J. Morel | proprietaire | société et établissements | 27 | 25 | 0 | [ouvrir](modeles/comptes/jmorel.md) |
| `srenaud` | S. Renaud | proprietaire | société et établissements | 26 | 24 | 0 | [ouvrir](modeles/comptes/srenaud.md) |
| `drak` | Dr A. K. | proprietaire | société et établissements | 13 | 11 | 0 | [ouvrir](modeles/comptes/drak.md) |
| `nlebrun` | N. Lebrun | proprietaire | société et établissements | 50 | 50 | 0 | [ouvrir](modeles/comptes/nlebrun.md) |
| `ybernard` | Y. Bernard | membre · responsable | société et établissements | 54 | 27 | 0 | [ouvrir](modeles/comptes/ybernard.md) |
| `spetit` | S. Petit | membre · vendeur | société et établissements | 22 | 11 | 0 | [ouvrir](modeles/comptes/spetit.md) |
| `shaddad` | S. Haddad | proprietaire | société et établissements | 50 | 50 | 0 | [ouvrir](modeles/comptes/shaddad.md) |
| `lfontaine` | L. Fontaine | administrateur | société et établissements | 47 | 47 | 0 | [ouvrir](modeles/comptes/lfontaine.md) |
| `hperrin` | H. Perrin | membre · responsable | société et établissements | 54 | 27 | 0 | [ouvrir](modeles/comptes/hperrin.md) |
| `tgirard` | T. Girard | membre · vendeur | société et établissements | 24 | 12 | 0 | [ouvrir](modeles/comptes/tgirard.md) |
| `kbenali` | K. Benali | membre · responsable | société et établissements | 54 | 27 | 0 | [ouvrir](modeles/comptes/kbenali.md) |
| `amorin` | A. Morin | membre · vendeur | société et établissements | 22 | 11 | 0 | [ouvrir](modeles/comptes/amorin.md) |
| `rdiallo` | R. Diallo | membre · vendeur | société et établissements | 22 | 11 | 0 | [ouvrir](modeles/comptes/rdiallo.md) |
| `jmasson` | J. Masson | proprietaire | société et établissements | 50 | 50 | 0 | [ouvrir](modeles/comptes/jmasson.md) |
| `cguerin` | C. Guérin | membre · vendeur | société et établissements | 22 | 11 | 0 | [ouvrir](modeles/comptes/cguerin.md) |
| `lrobin` | L. Robin | membre · observateur | société et établissements | 25 | 25 | 0 | [ouvrir](modeles/comptes/lrobin.md) |
| `cferrand` | C. Ferrand | proprietaire | société et établissements | 48 | 48 | 0 | [ouvrir](modeles/comptes/cferrand.md) |
| `lferrand` | L. Ferrand | administrateur | société et établissements | 30 | 30 | 0 | [ouvrir](modeles/comptes/lferrand.md) |
| `mjoseph` | M. Joseph | membre · responsable | société et établissements | 52 | 26 | 0 | [ouvrir](modeles/comptes/mjoseph.md) |
| `plucien` | P. Lucien | membre · responsable | société et établissements | 52 | 26 | 0 | [ouvrir](modeles/comptes/plucien.md) |
| `jmarierose` | J. Marie-Rose | membre · vendeur | société et établissements | 22 | 11 | 0 | [ouvrir](modeles/comptes/jmarierose.md) |
| `droux` | D. Roux | membre · vendeur | société et établissements | 22 | 11 | 0 | [ouvrir](modeles/comptes/droux.md) |
| `avidal` | A. Vidal | membre · observateur | société et établissements | 25 | 25 | 0 | [ouvrir](modeles/comptes/avidal.md) |
| `lmarchand` | L. Marchand | proprietaire | société et établissements | 4 | 4 | 0 | [ouvrir](modeles/comptes/lmarchand.md) |
| `claire` | Claire D. | proprietaire | cabinet | 21 | 21 | 0 | [ouvrir](modeles/comptes/claire.md) |
| `paul` | Paul R. | membre_cabinet | cabinet | 18 | 18 | 0 | [ouvrir](modeles/comptes/paul.md) |
| `ines` | Inès B. | membre_cabinet | cabinet | 18 | 18 | 0 | [ouvrir](modeles/comptes/ines.md) |
| `sarah` | Sarah V. | membre_cabinet | cabinet | 8 | 8 | 0 | [ouvrir](modeles/comptes/sarah.md) |
| `marc` | Marc L. | membre_cabinet | cabinet | 14 | 14 | 0 | [ouvrir](modeles/comptes/marc.md) |
