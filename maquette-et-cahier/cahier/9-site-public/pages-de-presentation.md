# Pages de présentation du site public de PILIQI : notes

Décision de l'éditeur du 09/12/2026 (`nouveau-piliqi.md`) : chaque étude de module note ici ce que les clients peuvent faire dans son module et pourquoi PILIQI les sert bien, en phrases prêtes pour la page, chacune avec sa règle d'origine. Le site public ne promet que ce que PILIQI fait en production. Rien ne se rédige d'ici là : l'accueil, ce que fait PILIQI et pour qui, les abonnements, la sécurité et la conformité, l'aide et le contact se rédigent depuis ce fichier, au complet, à l'étape 15, leurs idées acceptées une à une et leur image acceptée par l'éditeur.

Une phrase « conditionnelle » ne s'écrit que si l'éditeur retient l'option dite.

## Module 2 · Inscription, vérification, connexion et double authentification

Notes de l'étude de complétude du module 2 (09/12/2026). Les questions Q1 à Q11 citées sont celles de cette étude, posées à l'éditeur.

Chaque phrase est prête pour la page. Elle ne dit que ce que les règles tiennent, et chacune porte sa règle d'origine. Les phrases conditionnelles ne s'écrivent que si l'éditeur retient l'option dite.

**Inscription**

- « Pour inscrire votre entreprise, il suffit de son SIREN, de votre adresse e-mail et d'un mot de passe. »
  - Règle : `inscription-et-verification.md` (« Une société s'inscrit avec son SIREN, son type d'activité et l'adresse e-mail et le mot de passe de son propriétaire, rien de plus »).
- « PILIQI lit votre entreprise au répertoire Sirene de l'INSEE et vous propose ses établissements actifs. »
  - Règle : `inscription-et-verification.md` (« PILIQI contrôle par API que l'entreprise existe et est active au répertoire Sirene ») et `societe-et-etablissements.md` (liste des établissements actifs).

**Vérification par courrier**

- « Votre SIREN n'appartient qu'à votre société dans PILIQI. »
  - Règle : `inscription-et-verification.md` (« un SIREN n'appartient qu'à une seule société dans tout PILIQI »).
- « Quand vous inscrivez vous-même votre société, seul le code d'un courrier recommandé, envoyé à son représentant légal à l'adresse officielle du siège et remis contre signature, la valide. »
  - Règle : `inscription-et-verification.md` (« Courrier recommandé », « Validation » ; l'autre voie, l'invitation d'un cabinet d'expertise comptable vérifié, valide sans courrier, d'où « vous-même »).
- « Pendant que le courrier arrive, vous configurez déjà votre société : établissements, équipe, catalogue. »
  - Règle : `inscription-et-verification.md` (« La société se configure… »).
- « Rien de réel ne part avant la validation : ni facture, ni e-mail à un client. »
  - Règle : `inscription-et-verification.md` (« Avant la validation, aucune opération commerciale réelle… »).
- « Le courrier n'arrive pas ? Un nouveau courrier se demande 15 jours après le premier, puis l'éditeur traite votre cas à la main. »
  - Règle : `inscription-et-verification.md` (« Un seul nouveau courrier peut être demandé, au plus tôt 15 jours après le premier… »).

**Comptes et connexion**

- « Chaque personne de votre équipe a son propre compte, avec ses droits, et se connecte avec son identifiant de 8 chiffres. »
  - Règle : `comptes-et-equipe.md` (rôles, identifiant).
- « Vos vendeurs n'ont pas besoin d'adresse e-mail : leur premier mot de passe, remis en main propre, ne sert que depuis un poste reconnu de l'établissement, jusqu'à ce qu'ils choisissent le leur. »
  - Règle : `comptes-et-equipe.md` (« Premier mot de passe », postes reconnus).
- « Après des essais manqués, PILIQI fait patienter, sans jamais bloquer votre compte pour de bon. »
  - Règle : `comptes-et-equipe.md` (« Les essais de connexion manqués font attendre, jamais bloquer pour de bon »).
- « Chaque connexion vous montre la date de la précédente. »
  - Règle : `comptes-et-equipe.md` (« À chaque connexion, la personne voit la date de sa connexion précédente »).
- « Un compte suspendu ou retiré est aussitôt déconnecté partout. »
  - Règle : `comptes-et-equipe.md` (« la suspension ou le retrait d'un compte ferme aussitôt toutes ses sessions »).
- À n'écrire qu'une fois la règle inscrite (M16) : « Changer votre mot de passe ferme vos autres sessions. »
  - Code : `app/Domain/Tenancy/Actions/ChangerSonMotDePasseAction.php` ; aucune règle ne le dit encore.
- « Propriétaire, vous retrouvez un mot de passe oublié par un lien envoyé à votre adresse, valable une heure, qui ne sert qu'une fois. »
  - Règle : `comptes-et-equipe.md` (« Liens envoyés par e-mail » ; l'adresse d'un autre compte « ne sert jamais à se connecter ni à retrouver un accès »).

**Double authentification**

- « La double authentification se met en service avec l'application de votre choix (FreeOTP, Aegis, Google Authenticator, Microsoft Authenticator…), et vous donne dix codes de secours. »
  - Règle : `comptes-et-equipe.md` (« Double authentification ») ; noms des applications : images acceptées de la double authentification (P5).
- « Elle est obligatoire pour tout compte d'un cabinet d'expertise comptable. »
  - Règle : `comptes-et-equipe.md` (« obligatoire pour tout compte d'un cabinet »).
- « Sur votre appareil personnel, si vous le demandez, PILIQI ne vous demande plus le code pendant 30 jours ; il le redemande toujours pour une signature, l'accord sur une déclaration de TVA ou le lien avec un cabinet. »
  - Règle : `comptes-et-equipe.md` (« Ne plus demander le code sur cet appareil pendant 30 jours »).

**Propriété et hébergement**

- « La propriété de votre société se transmet à un administrateur, qui l'accepte ou la refuse ; si elle est refusée, rien ne change et vous en êtes prévenu. »
  - Règle : `comptes-et-equipe.md` (« Transmission de la propriété »).
- « Vos données et leurs sauvegardes sont hébergées en France, chez Scaleway. »
  - Règle : `outillage.md` (« hébergement en France, chez Scaleway (Scaleway SAS, Paris), pour les données comme pour les sauvegardes (décision de l'éditeur du 12/12/2026) ») et (« Le site public le dit pour rassurer les sociétés »). La phrase va sur la page « Sécurité et données » et sur l'accueil (idées 99 et 100 de `idees-des-pages.md`).

**Conditionnelles**

- Si l'éditeur répond Q1 par a : « La double authentification est obligatoire pour le propriétaire et les administrateurs. »
  - Règle : Q1.
- Si l'éditeur répond Q3 par a : « Votre profil montre les appareils connectés à votre compte et vos dernières connexions ; un clic déconnecte tous les autres appareils. »
  - Règle : Q3 ; table `connexions`.
- Si l'éditeur répond Q4 par a : « Une connexion depuis un appareil jamais vu ? PILIQI vous prévient par e-mail. »
  - Règle : Q4.
- Si l'éditeur répond Q10 par a : « Vos données se téléchargent depuis votre profil. »
  - Règle : Q10.
