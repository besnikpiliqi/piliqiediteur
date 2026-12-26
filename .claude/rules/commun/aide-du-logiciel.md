---
paths:
  - "resources/aide/**"
  - "app/Filament/Pages/Aide/**"
  - "app/Domain/Aide/**"
  - "tests/Feature/AideDuLogiciel/**"
  - "tests/Browser/AideDuLogiciel/**"
  - "**/*AideDuLogiciel*"
  - "**/*AideDuLogiciel*/**"
---

# Aide du logiciel

La page « Aide et contact » de l’espace de la société, du panneau d’un établissement et de l’espace comptable (N26.23) : comment se servir de PILIQI, page par page, avec les questions qu’un client se pose et leurs réponses, une recherche faite dans le navigateur et, au pied, « Écrire à l’éditeur ». L’aide publique, pour qui n’est pas encore inscrit ou ne peut plus entrer, est dans `site-public/aide` ; le menu du compte qui ouvre cette page, dans `commun/menu-du-compte`.

## Boutons qui l’ouvrent

- « Aide et contact » (menu du compte, nouvel onglet) : propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, membres du cabinet
- « En savoir plus » (bulle d’un écran, nouvel onglet) : propriétaire, administrateur, responsable, vendeur, observateur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

### Sans effet

- Effacer la recherche
- Importer la banque et classer chaque ligne
- Déclarer votre TVA
- Clôturer l’exercice
- Faire sa comptabilité pas à pas Le guide que lit aussi votre client : quoi faire à chaque…
- Écrire à l’éditeur

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N26.23 | `images-module-1d/images-module-26-N26.23-aide-comptable`, `images-module-1d/images-module-26-N26.23-aide-comptable-guide`, `images-module-1d/images-module-26-N26.23-aide-etablissement`, `images-module-1d/images-module-26-N26.23-aide-etablissement-reponses-d-une-page`, `images-module-1d/images-module-26-N26.23-aide-etablissement-reponse-date-d-un-paiement`, `images-module-1d/images-module-26-N26.23-aide-etablissement-recherche`, `images-module-1d/images-module-26-N26.23-aide-etablissement-sans-reponse`, `images-module-1d/images-module-26-N26.23-aide-etablissement-vendeur`, `images-module-1d/images-module-26-N26.23-aide-societe`, `images-module-1d/images-module-26-N26.23-aide-societe-recherche`, `images-module-1d/images-module-26-N26.23-guide-comptabilite`, `images-module-1d/images-module-26-N26.23-guide-ajouter-une-charge`, `images-module-1d/images-module-26-N26.23-guide-recherche-d-un-champ` | Que voulez-vous faire ? ; Questions fréquentes ; Vous étiez sur « … » ; une carte par page du menu ; les réponses d’une page ; les réponses d’une recherche ; Aucune réponse ; Vous ne trouvez pas ? |

## Boutons qui ouvrent

- « Un mot ou une question » (N26.23) : la recherche, sur place
- « Voir les réponses », la carte d’une page, « Toutes les pages », une question (N26.23) : sur place
- « Ouvrir « … » » (N26.23) : la page du logiciel dont parle la réponse
- « Écrire à l’éditeur » (N26.23) : la messagerie de l’appareil

## Tables

- Aucune à elle : rien de ce qui est cherché ou lu ne s’enregistre.

## Lot

- L108

## Fichiers communs

- `commun/isolation`, `commun/ecrans-et-gestes`, `commun/coquille-des-ecrans`, `commun/menu-du-compte`, `commun/fonctions-de-la-societe`, `commun/vitesse-et-tables-de-totaux`, `commun/developpement-et-securite`, `commun/organisation`

## Règles

### Écrans · L'aide du logiciel

- [ECR112] « Aide et contact » du menu du compte ouvre l'aide du logiciel dans un nouvel onglet, la page en cours et sa saisie restant ouvertes ; elle montre d'abord les questions de la page d'où l'on vient (décision de Claude, option recommandée).
- [ECR113] L'aide est rangée comme le menu : une carte par page, montrée seulement si cette page est au menu du compte (rôle, autorisations, activités de l'établissement, fonctions de la société), et « Connexion et mot de passe » et « Votre profil » pour tous ; une page sans entrée de menu suit la garde de la page qui l'ouvre. Le serveur n'envoie que les questions de ces cartes, et la recherche ne lit qu'elles (décision de Claude, option recommandée).
- [ECR114] Dans le panneau d'un établissement, l'aide ne montre que les questions de l'établissement : aucune ne parle d'un autre établissement ni d'une page de la société, aucun lien n'y mène.
- [ECR115] Une réponse dit d'abord ce qu'il en est, puis quoi faire, en étapes numérotées s'il le faut, en 95 mots au plus, avec les noms exacts des menus et des boutons ; elle dit l'autorisation ou la fonction qu'il faut. Elle ne dit jamais une protection interne de PILIQI, un accès de l'éditeur ni un point que l'éditeur n'a pas tranché (décision de l'éditeur).
- [ECR116] La recherche suit ECR108 et comprend aussi les mots proches (« employé » et « salarié », « supprimer » et « retirer ») et les mots rares avant les mots courants. Sans réponse, elle le dit et propose « Toutes les pages » ; « Écrire à l'éditeur » (ECR76) reste au pied de l'aide, où une personne répond.
- [ECR117] Les textes ont une seule source, `cahier/10-aide-du-logiciel/questions.json`, que le code reprend telle quelle : chaque réponse y porte sa page, les boutons qu'elle explique et les numéros des règles qui la prouvent, jamais affichés. Chaque bouton qui enregistre a une réponse qui l'explique, ou la raison écrite de son absence ; une règle ou un bouton qui change fait réécrire, dans le même travail, chaque réponse qui le porte, et un écran nouveau apporte les siennes (décision de Claude, option recommandée).
- [ECR118] Chaque réponse a sa propre adresse, qui ne change jamais et l'ouvre : le « En savoir plus » d'une bulle ou un e-mail y mène ; « Ouvrir « … » » mène de la réponse à la page dont elle parle (décision de Claude, option recommandée).
- [ECR119] L'aide de l'espace de la société et celle de l'espace comptable portent le guide « Faire sa comptabilité pas à pas », pour qui voit les pages de la comptabilité, que la société ait un comptable ou non : ses chapitres suivent l'ordre du travail (avant de commencer, au fil des jours, chaque mois, les impôts et la paie, en fin d'année), puis « Selon votre activité » et « À garder sous la main » (les mots de la comptabilité, quelle écriture pour quelle opération). Chaque chapitre dit qui fait le travail sans comptable et avec lui, et mène à sa page (décision de l'éditeur).
- [ECR120] Un chapitre explique chaque champ de l'écran, sous son libellé exact : quoi écrire, où le trouver, un exemple et l'erreur à éviter ; puis des repères, des exemples chiffrés avec leur écriture équilibrée, et la suite. Il est écrit pour une personne qui n'est pas comptable, et la limite de mots d'ECR115 ne s'y applique pas. La recherche trouve chaque champ et mène à lui, mis en évidence dans son chapitre (décision de l'éditeur).
- [ECR121] Les textes du guide sont dans `cahier/10-aide-du-logiciel/guide-comptabilite.json` et suivent ECR117 : un champ de saisie d'une page de la comptabilité que le guide n'explique pas, ou un libellé qui n'est plus celui de l'écran, fait échouer la CI ; chaque chapitre porte les numéros des règles qui le prouvent, et aucun seuil, taux, date ni compte n'y vient d'ailleurs (décision de Claude, option recommandée).
- [ECR122] Dans l'espace comptable, du cabinet lié comme de l'expert-comptable déclaré, l'aide montre ce guide et les questions qui valent pour tous (connexion, profil, contact). Ouverte depuis un dossier, elle mène à ses onglets ; ouverte d'ailleurs, à « Portefeuille » ; jamais à une page de l'espace de la société (décision de Claude, d'après la décision de l'éditeur qu'un comptable a cette aide).
- [ECR123] L'aide répond par ses questions et leurs réponses : aucune intelligence artificielle ne répond à un client, et PILIQI ne vend aucune assistance. Le site et l'aide disent d'abord l'aide, puis « Écrire à l'éditeur » (décision de l'éditeur).
