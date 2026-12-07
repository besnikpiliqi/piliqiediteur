# Sarah V. · Gestionnaire de paie

Compte `sarah` de la maquette · espace cabinet. Dans la maquette : « Qui regarde » → Sarah V..

## Ses droits

Tels que la maquette les calcule (`PER`, `RIGHTS` et `RK` dans `app-core.js` et `app-cab.js` pour le cabinet ; `CROLE` et `scope()` dans `app-fin.js`, `droitsEtab()` dans `app-etab.js` pour la société et les établissements).

- **Droits au cabinet (2 = modifier, 1 = consulter)** : Production comptable : non · Télétransmission (EDI) : non · Signature des missions : non · Paie et DSN : modifier · Juridique : non · Inviter un client : non · Publier un conseil : non · Gérer l’équipe : non

## Son menu, dans l’ordre

**Menu du cabinet**

- Tableau de bord
- Vérification
- Clients
- *Proposé · cahier des charges*
  - Paie · Atelier Morel
  - Échéancier social
  - Messagerie
- *Cabinet*
  - Collaborateurs et droits
  - Veille et mises à jour

## Ses écrans, tels qu’il les voit

Quand l’écran est identique pour toutes les personnes qui y ont accès, l’image est celle de la galerie (son numéro est indiqué). Quand ce compte voit autre chose (son nom, ses seuls documents, des boutons en moins…), l’image est la sienne.

### Tableau de bord — Cabinet Exemple

Menu du cabinet · route `{"v":"c","t":"dash"}` · **vue propre à ce compte** (comparer avec l’écran 209)

<img src="sarah/01-cabinet-exemple.webp" width="760" alt="Cabinet Exemple">

### Vérification — Vérification du cabinet

Menu du cabinet · route `{"v":"c","t":"verif"}` · identique à l’écran 211 de la galerie

<img src="../ecrans/cabinet/211-verification-du-cabinet.webp" width="760" alt="Vérification du cabinet">

### Clients

Menu du cabinet · route `{"v":"c","t":"clients"}` · **vue propre à ce compte** (comparer avec l’écran 213)

<img src="sarah/03-clients.webp" width="760" alt="Clients">

### Paie · Atelier Morel — SAS Atelier Morel

Menu du cabinet › Proposé · cahier des charges · route `{"v":"dos","d":"0427","t":"paie"}` · **vue propre à ce compte** (comparer avec l’écran 222)

<img src="sarah/04-sas-atelier-morel.webp" width="760" alt="SAS Atelier Morel">

### Échéancier social — Échéancier

Menu du cabinet › Proposé · cahier des charges · route `{"v":"ech"}` · **vue propre à ce compte** (comparer avec l’écran 217)

<img src="sarah/05-echeancier.webp" width="760" alt="Échéancier">

### Messagerie

Menu du cabinet › Proposé · cahier des charges · route `{"v":"msgs"}` · **vue propre à ce compte** (comparer avec l’écran 218)

<img src="sarah/06-messagerie.webp" width="760" alt="Messagerie">

### Collaborateurs et droits — Équipe et droits

Menu du cabinet › Cabinet · route `{"v":"team"}` · **vue propre à ce compte** (comparer avec l’écran 219)

<img src="sarah/07-equipe-et-droits.webp" width="760" alt="Équipe et droits">

### Veille et mises à jour

Menu du cabinet › Cabinet · route `{"v":"params"}` · identique à l’écran 220 de la galerie

<img src="../ecrans/cabinet/220-veille-et-mises-a-jour.webp" width="760" alt="Veille et mises à jour">

## Ce qui lui est refusé

Ces écrans affichent « Accès refusé » pour ce compte, et n’apparaissent pas dans son menu : Collaborateurs · Identité du cabinet · Télécharger les documents · Journal d’audit.
