---
paths:
  - "resources/views/site-public/mentions-legales*"
  - "tests/Browser/SitePublic/MentionsLegales*"
---

# Mentions légales · site-public

Règles au commit : `84734c3d`.

Page publique des mentions légales du site de PILIQI, ouverte par tout visiteur depuis le pied des pages publiques et par chaque compte depuis le menu du compte (« Informations légales »). Partie témoin de la porte : elle suit chaque forme fixée par `CONSIGNES.md`.

À lire aussi : `commun/site-public.md` (pied et coquille des pages publiques), `commun/developpement-et-securite.md`, `commun/ecrans-et-gestes.md`, `commun/outillage.md`, `commun/organisation.md`.

## 1. Boutons qui ouvrent la partie

- « Mentions légales », lien du pied de chaque page publique : visiteur sans compte, route publique `/mentions-legales`.
- « Informations légales », menu du compte : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet ; même page, ouverte dans un nouvel onglet.

## 2. Règles

### Mentions légales du site

### L88 · Mise en ligne et démonstration publique
- **S276** (source non officielle) · Loi n° 2004-575 du 21/06/2004, art. 1-1 et 19, dans leur version en vigueur (l'art. 1-1 viendrait de la loi n° 2024-449) : mentions légales du site. Règle : `ecrans.md`, « Les mentions légales donnent les mentions ».

## 3. Écrans

N9 · Mentions légales : page `en-cours/images-module-2b/N9-mentions-legales.html`. Un seul état : la page se lit, sans saisie.

| Bouton | Ce qu'il fait | Droit | Écriture | Jeton | Journal |
|---|---|---|---|---|---|
| « Essayer la démonstration » | mène à la démonstration publique (`site-public/demonstration`), par `LienDeLaDemonstration` | aucun | aucune | non | non |
| « Retour à l'accueil » | mène à l'accueil du site public | aucun | aucune | non | non |

Ouverture de la page :

1. La route publique rend la vue des mentions, sans session ni base, les mentions venant de la configuration (`ecrans.md:41`).
2. La vue lit `LienDeLaDemonstration` et montre le bouton « Essayer la démonstration » seulement quand il rend une adresse.

## 4. Données

### Tables de la partie

Aucune : la page n'enregistre rien et ne lit aucune table.

### Tables d'autres parties

#### Tables lues

Aucune.

#### Tables écrites

Aucune.

### Noms partagés

- `LienDeLaDemonstration` · lecture · pris à site-public/demonstration

### Champs des écrans

N9 n'a ni liste, ni tri, ni filtre, ni recherche : aucun index. Chaque mention affichée vient de la configuration du site (éditeur, hébergeur, directeur de la publication), jamais d'une table.

## 5. Droits

| Geste | VI | P | A | R | V | O | EC | M |
|---|---|---|---|---|---|---|---|---|
| Lire les mentions légales | oui | oui | oui | oui | oui | oui | oui | oui |
| « Essayer la démonstration » | oui, quand la démonstration est en ligne | oui, idem | oui, idem | oui, idem | oui, idem | oui, idem | oui, idem | oui, idem |

## 6. Code existant repris

Aucun : `cahier/8` n'a aucune ligne pour cette page.

## 7. Tests

- En navigateur (`tests/Browser/SitePublic/MentionsLegales*`) : la page s'ouvre sans session et montre chaque mention de la loi n° 2004-575 (section 2, « Mentions légales du site ») ; le bouton « Essayer la démonstration » est absent tant que `LienDeLaDemonstration` ne rend rien, présent et menant à la démonstration ensuite ; « Retour à l'accueil » mène à l'accueil.
- Depuis le menu du compte, pour chaque rôle de la section 5 : la même page s'ouvre.

## 8. Lot

Lot de la partie : L110.

La page vient avec la mise en ligne du site public ; elle ne dépend d'aucune table.

### Noms pris et leur lot

- `LienDeLaDemonstration` · L88 · arrive avec L88, ses tests compris ; d'ici là, la page ne montre pas le bouton « Essayer la démonstration », et son test le vérifie.

## 9. Points ouverts

1. Question : la loi citée par section 2, « Mentions légales du site » est notée de source non officielle ; les mentions à donner restent à relire sur sa source avant L110. Recommandation : relire l'article sur Légifrance au début du lot. Option (a), appliquée en attendant : la page donne les mentions que dit `ecrans.md:41`.
