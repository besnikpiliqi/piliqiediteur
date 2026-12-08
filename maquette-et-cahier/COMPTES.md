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

## Les 17 comptes de la maquette

« Vues propres » : le nombre d'écrans que ce compte voit autrement que l'image de la galerie. « Refusés » : le nombre d'écrans de son espace qui lui affichent « Accès refusé ».

| Compte | Nom | Rôle | Espace | Menu (entrées) | Vues propres | Refusés | Page |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `claire` | Claire D. | Expert-comptable associée | cabinet | 21 | 0 | 0 | [ouvrir](modeles/comptes/claire.md) |
| `paul` | Paul R. | Chef de mission | cabinet | 18 | 4 | 3 | [ouvrir](modeles/comptes/paul.md) |
| `ines` | Inès B. | Collaboratrice comptable | cabinet | 18 | 12 | 3 | [ouvrir](modeles/comptes/ines.md) |
| `sarah` | Sarah V. | Gestionnaire de paie | cabinet | 8 | 6 | 4 | [ouvrir](modeles/comptes/sarah.md) |
| `marc` | Marc L. | Juriste | cabinet | 14 | 10 | 3 | [ouvrir](modeles/comptes/marc.md) |
| `jmorel` | J. Morel | Président · SAS Atelier Morel | société et établissements | 24 | 0 | 0 | [ouvrir](modeles/comptes/jmorel.md) |
| `srenaud` | S. Renaud | Gérant · SARL Hôtel des Tilleuls | société et établissements | 23 | 13 | 0 | [ouvrir](modeles/comptes/srenaud.md) |
| `drak` | Dr A. K. | Médecin généraliste | société et établissements | 10 | 6 | 0 | [ouvrir](modeles/comptes/drak.md) |
| `nlebrun` | N. Lebrun | Propriétaire · SAS Lebrun Mobile | société et établissements | 50 | 26 | 2 | [ouvrir](modeles/comptes/nlebrun.md) |
| `shaddad` | S. Haddad | Propriétaire · SAS Mobile Express | société et établissements | 50 | 25 | 2 | [ouvrir](modeles/comptes/shaddad.md) |
| `lfontaine` | L. Fontaine | Administrateur, tous les établissements · Mobile Express | société et établissements | 47 | 24 | 5 | [ouvrir](modeles/comptes/lfontaine.md) |
| `hperrin` | H. Perrin | Responsable de l'établissement de Montreuil | société et établissements | 27 | 0 | 0 | [ouvrir](modeles/comptes/hperrin.md) |
| `tgirard` | T. Girard | Vendeur · établissement de Vincennes | société et établissements | 12 | 0 | 15 | [ouvrir](modeles/comptes/tgirard.md) |
| `jmasson` | J. Masson | Propriétaire · SARL Troc Multimédia | société et établissements | 50 | 31 | 2 | [ouvrir](modeles/comptes/jmasson.md) |
| `cferrand` | C. Ferrand | Propriétaire · SAS Maison Ferrand | société et établissements | 48 | 22 | 3 | [ouvrir](modeles/comptes/cferrand.md) |
| `lferrand` | L. Ferrand | Administrateur, une partie des établissements (Fort-de-France) | société et établissements | 30 | 18 | 8 | [ouvrir](modeles/comptes/lferrand.md) |
| `mjoseph` | M. Joseph | Responsable de l'établissement des Halles (Lyon) | société et établissements | 26 | 0 | 1 | [ouvrir](modeles/comptes/mjoseph.md) |
