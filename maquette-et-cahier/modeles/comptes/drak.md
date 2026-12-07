# Dr A. K. · Médecin généraliste

Compte `drak` de la maquette · espace société et établissements. Dans la maquette : « Qui regarde » → Dr A. K..

## Ses droits

Tels que la maquette les calcule (`PER`, `RIGHTS` et `RK` dans `app-core.js` et `app-cab.js` pour le cabinet ; `CROLE` et `scope()` dans `app-fin.js`, `droitsEtab()` dans `app-etab.js` pour la société et les établissements).

- **Rôle dans la société** : Propriétaire
- **Société** : finances : oui · TVA : oui · page Cabinet comptable : oui · donner son accord : oui · charges : toutes · stock : tous les établissements

## Son menu, dans l’ordre

**Menu de la société**

- Tableau de bord
- *Finances*
  - Trésorerie
  - Impôts et taxes
- *Activité*
  - Recettes
  - Dépenses
- *Mon cabinet*
  - Vue d’ensemble
  - Liaison et partage
- *La société*
  - Identité et paramètres fiscaux
  - Comptes et rôles
  - Journal d’audit

## Ses écrans, tels qu’il les voit

Quand l’écran est identique pour toutes les personnes qui y ont accès, l’image est celle de la galerie (son numéro est indiqué). Quand ce compte voit autre chose (son nom, ses seuls documents, des boutons en moins…), l’image est la sienne.

### Tableau de bord — Bonjour Docteur

Menu de la société · route `{"v":"acc"}` · **vue propre à ce compte** (comparer avec l’écran 075)

<img src="drak/01-bonjour-docteur.webp" width="760" alt="Bonjour Docteur">

### Trésorerie

Menu de la société › Finances · route `{"v":"fin","t":"treso"}` · identique à l’écran 082 de la galerie

<img src="../ecrans/societe/082-tresorerie.webp" width="760" alt="Trésorerie">

### Impôts et taxes

Menu de la société › Finances · route `{"v":"fin","t":"impots"}` · identique à l’écran 083 de la galerie

<img src="../ecrans/societe/083-impots-et-taxes.webp" width="760" alt="Impôts et taxes">

### Recettes

Menu de la société › Activité · route `{"v":"ventes"}` · **vue propre à ce compte** (comparer avec l’écran 086)

<img src="drak/04-recettes.webp" width="760" alt="Recettes">

### Dépenses

Menu de la société › Activité · route `{"v":"achats"}` · **vue propre à ce compte** (comparer avec l’écran 087)

<img src="drak/05-depenses.webp" width="760" alt="Dépenses">

### Vue d’ensemble

Menu de la société › Mon cabinet · route `{"v":"mc","t":"over"}` · **vue propre à ce compte** (comparer avec l’écran 088)

<img src="drak/06-vue-d-ensemble.webp" width="760" alt="Vue d’ensemble">

### Liaison et partage

Menu de la société › Mon cabinet · route `{"v":"mc","t":"liaison"}` · **vue propre à ce compte** (comparer avec l’écran 099)

<img src="drak/07-liaison-et-partage.webp" width="760" alt="Liaison et partage">

### Identité et paramètres fiscaux

Menu de la société › La société · route `{"v":"soc","t":"id"}` · identique à l’écran 100 de la galerie

<img src="../ecrans/societe/100-identite-et-parametres-fiscaux.webp" width="760" alt="Identité et paramètres fiscaux">

### Comptes et rôles

Menu de la société › La société · route `{"v":"soc","t":"roles"}` · **vue propre à ce compte** (comparer avec l’écran 101)

<img src="drak/09-comptes-et-roles.webp" width="760" alt="Comptes et rôles">

### Journal d’audit

Menu de la société › La société · route `{"v":"soc","t":"audit"}` · identique à l’écran 102 de la galerie

<img src="../ecrans/societe/102-journal-d-audit.webp" width="760" alt="Journal d’audit">

## Ce qui lui est refusé

Rien, dans son espace.
