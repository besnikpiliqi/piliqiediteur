---
paths:
  - "resources/views/site-public/aide/**"
  - "app/Http/Controllers/SitePublic/Aide/**"
  - "tests/Feature/SitePublic/Aide/**"
  - "tests/Browser/SitePublic/Aide/**"
  - "**/*{PageAide,PagesAide}*"
  - "**/*{PageAide,PagesAide}*/**"
---

# L’aide : questions et réponses

Aide publique du site, pour qui n’est pas encore inscrit ou ne peut plus entrer dans son compte : les questions d’un visiteur et leurs réponses, par rubrique, avec une recherche faite dans le navigateur, sans appel au serveur ni traceur : SP14 (questions et réponses, recherche sans réponse, page introuvable), et deux pages pas à pas, SP15 « Émettre les factures répétées » et SP16 « Enregistrer un paiement reçu » (en-cours/site-public/). Comment se servir du logiciel est dans `commun/aide-du-logiciel`. Aucune table : les textes viennent de `cahier/9-site-public/questions-de-l-aide.json`. ECR42 et ECR43 sont dans `commun/ecrans-et-gestes`.

## Boutons qui l’ouvrent

- « Chercher ma réponse » et « Voir toutes les réponses » (page « Aide et contact ») (page publique) : visiteur, propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| SP14 | `site-public/SP14-aide`, `site-public/SP14-aide-page-introuvable`, `site-public/SP14-aide-recherche-sans-reponse` | Une question ? La réponse est ici ; Découvrir PILIQI ; S’inscrire et commencer ; Prix et abonnement ; Entrer dans votre compte ; Votre métier ; La caisse ; Paiement par lien ; Facture électronique ; TVA et comptabilité ; Votre comptable ; Vos données ; Vous ne trouvez pas ? ; Cette page d’aide n’existe pas |
| SP15 | `site-public/SP15-aide-emettre-les-factures-repetees` | Émettre les factures répétées ; Pas à pas ; Créez le modèle répété ; Choisissez la période de la prestation ; Relisez le brouillon ; Émettez depuis « À émettre » ; Suspendre, arrêter, revoir ; Dans c… |
| SP16 | `site-public/SP16-aide-enregistrer-un-paiement-recu` | Enregistrer un paiement reçu ; Pas à pas ; Choisissez le mode ; Indiquez la date de réception ; Restez dans les bornes ; Imputez le paiement ; La date, les espèces, les corrections ; Dans cette page |

## Tables

- Aucune à elle.

## Lot

- L108

## Fichiers communs

- `commun/site-public`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/outillage`, `commun/organisation`

## Règles

### Écrans · Les questions et les réponses de l'aide

- [ECR107] L'aide publique ne répond qu'aux questions d'un visiteur : découvrir PILIQI, s'inscrire, ses prix, entrer dans son compte, ce qu'il fait pour son métier, la loi et ses données, des dizaines de questions avec ses mots, rangées en onze rubriques ; pour se servir du logiciel, elle dit que l'aide de chaque page est dans le logiciel (décision de l'éditeur). La réponse dit d'abord ce qu'il en est, puis quoi faire et comment, en 95 mots au plus, avec les noms exacts des menus et des boutons, et mène, s'il le faut, à la page du site qui en dit plus.
- [ECR108] La recherche comprend un mot comme une question entière, sans tenir compte des accents ni des majuscules ; elle montre d'abord les réponses qui portent le plus de ces mots, la première ouverte, et rien de ce qui est écrit ne quitte le navigateur. Sans réponse, elle le dit et propose « Écrire à une personne », qui mène aux adresses de « Aide et contact » (décision de Claude, option recommandée).
- [ECR109] Chaque réponse a sa propre adresse, qui ne change jamais et l'ouvre : la page « Aide et contact » ou un e-mail peut y mener (décision de Claude, option recommandée).
- [ECR110] Les textes ont une seule source, `cahier/9-site-public/questions-de-l-aide.json`, que le code reprend telle quelle : chaque réponse y porte les numéros des règles qui la prouvent, jamais affichés. Une règle qui change fait réécrire, dans le même travail, chaque réponse qui porte son numéro (décision de Claude, option recommandée).
- [ECR111] Une réponse ne dit jamais une protection interne de PILIQI, un accès de l'éditeur, un rôle ou un droit, ni un point que l'éditeur n'a pas tranché (décision de l'éditeur).
