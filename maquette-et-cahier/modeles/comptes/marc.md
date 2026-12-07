# Marc L. · Juriste

Compte `marc` de la maquette · espace cabinet. Dans la maquette : « Qui regarde » → Marc L..

## Ses droits

Tels que la maquette les calcule (`PER`, `RIGHTS` et `RK` dans `app-core.js` et `app-cab.js` pour le cabinet ; `CROLE` et `scope()` dans `app-fin.js`, `droitsEtab()` dans `app-etab.js` pour la société et les établissements).

- **Droits au cabinet (2 = modifier, 1 = consulter)** : Production comptable : non · Télétransmission (EDI) : non · Signature des missions : non · Paie et DSN : non · Juridique : modifier · Inviter un client : non · Publier un conseil : non · Gérer l’équipe : non

## Son menu, dans l’ordre

**Menu du cabinet**

- Tableau de bord
- Vérification
- Clients
- Télécharger les documents
- *Proposé · cahier des charges*
  - Juridique
  - Échéancier
  - Messagerie
- *Clients*
  - 0427 Atelier Morel
  - 0512 Hôtel des Tilleuls
  - 0633 Lebrun Mobile
  - 0641 Mobile Express
  - 0702 Maison Ferrand
- *Cabinet*
  - Collaborateurs et droits
  - Veille et mises à jour

## Ses écrans, tels qu’il les voit

Quand l’écran est identique pour toutes les personnes qui y ont accès, l’image est celle de la galerie (son numéro est indiqué). Quand ce compte voit autre chose (son nom, ses seuls documents, des boutons en moins…), l’image est la sienne.

### Tableau de bord — Cabinet Exemple

Menu du cabinet · route `{"v":"c","t":"dash"}` · **vue propre à ce compte** (comparer avec l’écran 209)

<img src="marc/01-cabinet-exemple.webp" width="760" alt="Cabinet Exemple">

### Vérification — Vérification du cabinet

Menu du cabinet · route `{"v":"c","t":"verif"}` · identique à l’écran 211 de la galerie

<img src="../ecrans/cabinet/211-verification-du-cabinet.webp" width="760" alt="Vérification du cabinet">

### Clients

Menu du cabinet · route `{"v":"c","t":"clients"}` · **vue propre à ce compte** (comparer avec l’écran 213)

<img src="marc/03-clients.webp" width="760" alt="Clients">

### Télécharger les documents

Menu du cabinet · route `{"v":"c","t":"dl"}` · identique à l’écran 214 de la galerie

<img src="../ecrans/cabinet/214-telecharger-les-documents.webp" width="760" alt="Télécharger les documents">

### Juridique

Menu du cabinet › Proposé · cahier des charges · route `{"v":"jur"}` · identique à l’écran 229 de la galerie

<img src="../ecrans/cabinet/229-juridique.webp" width="760" alt="Juridique">

### Échéancier

Menu du cabinet › Proposé · cahier des charges · route `{"v":"ech"}` · **vue propre à ce compte** (comparer avec l’écran 217)

<img src="marc/06-echeancier.webp" width="760" alt="Échéancier">

### Messagerie

Menu du cabinet › Proposé · cahier des charges · route `{"v":"msgs"}` · **vue propre à ce compte** (comparer avec l’écran 218)

<img src="marc/07-messagerie.webp" width="760" alt="Messagerie">

### 0427 Atelier Morel — SAS Atelier Morel

Menu du cabinet › Clients · route `{"v":"dos","d":"0427","t":"juridique"}` · **vue propre à ce compte** (comparer avec l’écran 223)

<img src="marc/08-sas-atelier-morel.webp" width="760" alt="SAS Atelier Morel">

### 0512 Hôtel des Tilleuls — SARL Hôtel des Tilleuls

Menu du cabinet › Clients · route `{"v":"dos","d":"0512","t":"juridique"}` · **vue propre à ce compte** (comparer avec l’écran 224)

<img src="marc/09-sarl-hotel-des-tilleuls.webp" width="760" alt="SARL Hôtel des Tilleuls">

### 0633 Lebrun Mobile — SAS Lebrun Mobile

Menu du cabinet › Clients · route `{"v":"dos","d":"0633","t":"juridique"}` · **vue propre à ce compte** (comparer avec l’écran 225)

<img src="marc/10-sas-lebrun-mobile.webp" width="760" alt="SAS Lebrun Mobile">

### 0641 Mobile Express — SAS Mobile Express

Menu du cabinet › Clients · route `{"v":"dos","d":"0641","t":"juridique"}` · **vue propre à ce compte** (comparer avec l’écran 226)

<img src="marc/11-sas-mobile-express.webp" width="760" alt="SAS Mobile Express">

### 0702 Maison Ferrand — SAS Maison Ferrand

Menu du cabinet › Clients · route `{"v":"dos","d":"0702","t":"juridique"}` · **vue propre à ce compte** (comparer avec l’écran 228)

<img src="marc/12-sas-maison-ferrand.webp" width="760" alt="SAS Maison Ferrand">

### Collaborateurs et droits — Équipe et droits

Menu du cabinet › Cabinet · route `{"v":"team"}` · **vue propre à ce compte** (comparer avec l’écran 219)

<img src="marc/13-equipe-et-droits.webp" width="760" alt="Équipe et droits">

### Veille et mises à jour

Menu du cabinet › Cabinet · route `{"v":"params"}` · identique à l’écran 220 de la galerie

<img src="../ecrans/cabinet/220-veille-et-mises-a-jour.webp" width="760" alt="Veille et mises à jour">

## Ce qui lui est refusé

Ces écrans affichent « Accès refusé » pour ce compte, et n’apparaissent pas dans son menu : Collaborateurs · Identité du cabinet · Journal d’audit.
