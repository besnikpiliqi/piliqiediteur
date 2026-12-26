---
paths:
  - "app/Filament/Editeur/Pages/Auth/**"
  - "config/auth.php"
  - "tests/Feature/Editeur/Connexion/**"
  - "tests/Browser/Editeur/Connexion/**"
  - "**/*{SessionEditeur,CleSecuriteEditeur,ConnexionEditeur}*"
  - "**/*{SessionEditeur,CleSecuriteEditeur,ConnexionEditeur}*/**"
  - "database/migrations/*_create_adresses_ip_editeur_table.php"
  - "database/migrations/*_create_cles_securite_editeur_table.php"
  - "database/migrations/*_create_sessions_editeur_table.php"
---

# Connexion de l’opérateur

Connexion par identifiant, mot de passe et code de l’application ou clé de sécurité, première connexion depuis l’invitation (engagement et avis de journalisation), échec, compte suspendu, mot de passe à changer, trop d’essais, session expirée (N25.1), déconnexion (F26.21). Tables : sessions_editeur, cles_securite_editeur. Ses règles (administration-de-l-editeur.md:21, 23-26) sont dans commun/espace-de-l-editeur, avec le bloc « Opérateurs ».

## Boutons qui l’ouvrent

- « Connexion de l’opérateur (sous-domaine de l’éditeur) » (page hors menu) : administrateur de l’éditeur, opérateur, compte limité à l’approbation
- « Déconnexion (menu du compte de l’opérateur) » (entrée de menu) : administrateur de l’éditeur, opérateur

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Se connecter | N25.1 | Vérifie l’identifiant, le mot de passe et le second facteur, ouvre la session de l’opérateur et note la connexion ; un échec compte un essai. | `sessions_editeur`, `operateurs_editeur`, `cles_securite_editeur` | administration-de-l-editeur.md:24, administration-de-l-editeur.md:25, administration-de-l-editeur.md:26 |
| Changer le mot de passe | N25.1, N26.21 | Enregistre le nouveau mot de passe, avec le code de l’application, et ouvre la session. | `operateurs_editeur`, `sessions_editeur` | administration-de-l-editeur.md:26, administration-de-l-editeur.md:27 |
| J’accepte | N25.1 | Note l’acceptation datée de l’engagement de confidentialité et de l’avis de journalisation ; le compte s’ouvre. | `operateurs_editeur`, `sessions_editeur` | administration-de-l-editeur.md:23 |
| Continuer | N25.1 | Depuis l’invitation, enregistre le mot de passe choisi puis la double authentification, avant l’engagement. | `operateurs_editeur` | administration-de-l-editeur.md:23 |
| Déconnexion | F26.21 | Ferme la session de l’opérateur. | `sessions_editeur` | administration-de-l-editeur.md:26, ecrans.md:79 |
| Enregistrer | N26.21 | Enregistre le nom de l’opérateur, sans réécrire aucune ligne du journal de l’éditeur. | `operateurs_editeur` | administration-de-l-editeur.md:23 |
| Ajouter la clé | N26.21 | Enregistre une clé de sécurité, une fois touchée, avec son nom. | `cles_securite_editeur` | administration-de-l-editeur.md:25 |
| Retirer | N26.21 | Confirmé avec le second facteur, retire une clé de sécurité. | `cles_securite_editeur` | administration-de-l-editeur.md:25 |
| Déconnecter | N26.21 | Ferme la session ouverte sur un autre appareil. | `sessions_editeur` | administration-de-l-editeur.md:26 |
| Déconnecter tous les autres appareils | N26.21 | Ferme toutes les autres sessions de l’opérateur. | `sessions_editeur` | administration-de-l-editeur.md:26 |

### Sans effet

- Utiliser le code de l’application
- Ajouter une clé de sécurité
- Changer d’application

## Tâches

- `adresses_ip_editeur` : écrite à l’approbation d’un geste à deux de `editeur/operateurs`, et par la commande du serveur.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| F26.21 | `images-module-26/F26.21-deconnexion-espace-de-l-editeur` | Tableau de bord ; À traiter ; Alertes ; Aujourd’hui |
| N25.1 | `images-module-25/N25.1-connexion-cle-de-securite`, `images-module-25/N25.1-connexion-compte-suspendu`, `images-module-25/N25.1-connexion-echec`, `images-module-25/N25.1-connexion-formulaire`, `images-module-25/N25.1-connexion-mot-de-passe-a-changer`, `images-module-25/N25.1-connexion-premiere-connexion-avis`, `images-module-25/N25.1-connexion-premiere-connexion-invitation`, `images-module-25/N25.1-connexion-session-expiree`, `images-module-25/N25.1-connexion-trop-d-essais` | Clé de sécurité ; Espace de l’éditeur ; Code à six chiffres ; Changer le mot de passe ; Dernière étape ; Bienvenue dans l’espace de l’éditeur |
| N26.21 | `images-module-1d/images-module-26-N26.21-fenetre-ajouter-une-cle-de-securite`, `images-module-1d/images-module-26-N26.21-profil-cles-de-securite` | Votre profil ; Votre compte ; Votre nom ; Adresse e-mail ; Mot de passe ; Double authentification ; Vos appareils et connexions ; Connectés maintenant |

## Boutons qui ouvrent

- « Déconnexion » (F26.21) : N25.1 · Connexion de l’opérateur : session fermée
- « P PILIQI » (N25.1) : N25.1 · Connexion de l’opérateur : formulaire
- « Afficher le mot de passe » (N25.1)

## Mène à

- `editeur/a-traiter` : « Ouvrir « À traiter » »
- `editeur/journal-de-l-editeur` : « Ouvrir le journal »
- `editeur/societes` : « Ouvrir la société »
- `editeur/statistiques` : « Ouvrir les statistiques »
- `editeur/tableau-de-bord` : « Changer le mot de passe », « J’accepte », « Se connecter »
- `site-public/conditions-generales` : « Conditions générales d’utilisation »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »

## Tables

- `adresses_ip_editeur` : une adresse IP, ou une plage, d'où l'espace de l'éditeur s'ouvre ; toute autre adresse reçoit « Page introuvable. » ; avant toute session, la liste en vigueur se lit par sa fonction de la base, à chaque demande.
- `cles_securite_editeur` : une clé de sécurité FIDO2 d'un opérateur, second facteur de sa connexion ; à la connexion, avant tout opérateur de session, elle se lit et avance son compteur par la fonction de la base de la connexion.
- `sessions_editeur` : les sessions ouvertes de l'espace de l'éditeur, à part de celles des sociétés.

## Lot

- L84, L87

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/demandes-repetees`, `commun/conservation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

<!-- RÈGLES -->
