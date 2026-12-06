---
paths:
  - "**/*{Demonstration,Demo}*"
  - "**/*{Demonstration,Demo}*/**"
---
# Copie de démonstration

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Façon de travailler

- Démonstrations : seulement à la demande de l'éditeur, ni montrer le logiciel qui tourne, ni travail sur le site de démonstration. Le code de la démonstration reste tel quel ; la tâche « Bases modèles de la démonstration » de la CI ne tourne qu'à la main.

## Décisions de l'éditeur

- Copie de démonstration : une base PostgreSQL par copie.
  - Une société modèle fictive par type d'activité (« Commerce ou atelier », « Services, sans vente d'articles », « Cabinet d'expertise comptable »), remplie par le semis (vraies actions, fournisseurs factices) avec les cas de son type. Chaque nuit, le site de démonstration refait ces trois bases modèles, et seulement elles, jamais une copie ; chacune ne sert qu'avec zéro problème d'isolation et son registre fiscal vérifié.
  - Une base modèle ne contient jamais une société qu'aucun compte de la copie ne peut ouvrir : Maison Ferrand seule (avec son magasin de Fort-de-France, à l'heure et aux taux de la Martinique), Conseil Vasseur seule, ou le cabinet Martin et ses clients, qui ne s'ouvrent que depuis son espace. Un geste qui relie deux sociétés de types différents y devient son équivalent dans une seule société (Maison Ferrand y déclare son expert-comptable au lieu d'être liée au cabinet).
  - Chaque société d'une base modèle a son régime de TVA et sa réponse au crédit de TVA de départ ; Maison Ferrand montre un crédit reporté : aucune étape de la TVA ne bloque une démonstration.
  - Le propriétaire d'une société, cabinet compris, avant comme après la validation, son adresse de connexion confirmée, crée sa démonstration depuis la carte « Ma démonstration » : PostgreSQL copie la base modèle du type de sa société, sans aucun choix (CREATE DATABASE … TEMPLATE …).
  - La copie vit sur un site séparé, même code, en mode « démonstration » (PILIQI_SITE), servi sur son propre domaine, jamais un sous-domaine du site réel, par sa propre machine et son propre serveur PostgreSQL en production.
  - Chaque société ne voit que son type : aucun écran, aucun e-mail ni aucun message de la démonstration ou de la carte ne parle des autres types d'activité ni de leurs démonstrations.
  - Une seule copie à la fois, supprimée en entier (DROP DATABASE) 30 jours après sa création, au calendrier de Paris, avec « Recommencer à zéro » pendant le mois (même lien, même date de fin) et une nouvelle copie ensuite. Avant toute suppression, l'archive signée de sa caisse est gardée six ans hors de toute base.
  - Un seul lien par société, tenu par le propriétaire, qui le donne à qui il veut et le renouvelle (l'ancien cesse de marcher dès que le site de démonstration l'a reçu, avec toutes les visites ouvertes, celles du bouton comprises ; la copie reste) :
    - 256 bits tirés au hasard, placés après « # » pour n'être jamais envoyés par le navigateur au serveur, dont le site réel ne garde que l'empreinte ;
    - il peut rester dans l'historique du navigateur et chez une messagerie qui réécrit les liens, ce que les textes disent ;
    - il s'affiche une seule fois, à sa création et à son renouvellement, et part alors par e-mail à l'adresse de connexion confirmée ;
    - à la première visite, il est échangé contre un témoin du site de démonstration et l'adresse se réécrit sans lui, avec `Referrer-Policy: no-referrer` ;
    - qui a le lien entre sans se connecter ; « Ouvrir ma démonstration » entre par un billet signé d'une minute, sans le lien.
  - Identité entièrement fictive : jamais le nom, le SIREN ni aucune donnée de la vraie société ; le répertoire Sirene factice du site de démonstration ne connaît que les SIREN fictifs du semis.
  - En haut de chaque page de la copie, le bandeau « Vous êtes : » change de compte d'un clic, sans mot de passe, parmi les seuls comptes de la société de la copie :
    - propriétaire, administrateur sans vente, administrateur qui vend, responsable, vendeur, observateur et expert-comptable déclaré ; dans la copie d'un cabinet : propriétaire du cabinet et collaborateurs, les clients ne se voyant que depuis l'espace du cabinet ; et tout compte créé dans la copie, comme en vrai ;
    - il affiche le mot de passe de démonstration que redemandent les gestes qui le redemandent ;
    - passer sur un compte, c'est agir en son nom, et toutes les règles restent celles du vrai logiciel, y compris « le propriétaire ne vend jamais ».
  - Tous les comptes d'une base modèle ont le mot de passe de démonstration de ce modèle, tiré à sa construction. La connexion, l'inscription, « Mot de passe oublié » et l'API y sont fermées.
  - Aucun e-mail ne part : la page « E-mails qui seraient partis » de la copie les montre, chacun décidé par les règles d'envoi du vrai logiciel.
  - Une copie au-delà de sa place (trois fois son modèle au départ) passe en lecture seule, que « Recommencer à zéro » libère.
  - Clés de signature propres à la démonstration, jamais celles de la caisse réelle ni du journal d'audit réel ; documents marqués « Démonstration — sans valeur » ; seulement les fournisseurs factices, hors l'antivirus ClamAV, local ; ni adresse IP ni navigateur enregistrés.
  - Les tâches du calendrier des magasins tournent dans chaque copie.
  - Une société close ou révoquée perd sa copie aussitôt, comme une société dont une autre personne saisit le code du courrier ; une société suspendue ou résiliée la garde jusqu'à sa date, sans en recréer ni la remettre à zéro.
  - Chaque geste s'inscrit au journal d'audit de la société, catégorie « gestion des accès », sans le lien ni son empreinte.
