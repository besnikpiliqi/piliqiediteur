---
paths:
  - "app/Filament/Editeur/Resources/Recuperation*/**"
  - "tests/Feature/Editeur/Recuperations/**"
  - "tests/Browser/Editeur/Recuperations/**"
  - "**/*{DemandeRecuperation,RecuperationPropriete,PieceDemandeRecuperation,Opposition}*"
  - "**/*{DemandeRecuperation,RecuperationPropriete,PieceDemandeRecuperation,Opposition}*/**"
  - "database/migrations/*_create_demandes_recuperation_table.php"
  - "database/migrations/*_create_pieces_demande_recuperation_table.php"
  - "database/migrations/*_create_recuperations_propriete_table.php"
---

# Récupération de l’accès du propriétaire et transfert forcé

Demande reçue depuis « Aide et contact » (le formulaire public E25.5 est dans site-public/aide-et-contact, qui l’écrit par l’action de cette partie), pièces, courrier recommandé et son code, opposition de sept jours et sa page « Je m’oppose » (N25.20, vue de la société et vue du propriétaire du cabinet, arrêtée, terminée), ouverte par l’e-mail, l’« À faire » et la cloche de la société et par l’« À faire » de l’accueil du cabinet, double authentification redemandée, décision à deux, récupération ou transfert forcé par invitation, e-mails EM25 à EM25.7. Tables : demandes_recuperation, pieces_demande_recuperation, recuperations_propriete.

## Boutons qui l’ouvrent

- « Récupérations » (entrée de menu) : administrateur de l’éditeur, opérateur
- « Plus de code : les étapes de la récupération (côté propriétaire) » (page hors menu) : propriétaire
- « Je m’oppose : page d’opposition à une récupération ou à un transfert (e-mail, « À faire » et cloche de la société ; « À faire » de l’accueil du cabinet) » (page hors menu) : propriétaire et administrateurs de tous les établissements de la société ; propriétaire du cabinet, pour la société de son cabinet (« À faire » de l’accueil du cabinet) ; pendant les sept jours de la procédure, connecté, double authentification redemandée

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Valider | E25.6 | Le code juste du courrier est noté, l’opposition de sept jours s’ouvre et la société est prévenue ; il ne connecte personne. | `codes_confirmation`, `recuperations_propriete` | ADM49, ADM50 |
| Je m’oppose | EM25.5, N25.20 | Avec la double authentification redemandée, l’opposition arrête la procédure ; la société et le demandeur sont prévenus. | `recuperations_propriete` | ADM50 |
| Confirmer mon adresse | EM25.7 | La nouvelle adresse, confirmée par son lien, devient l’adresse de connexion du propriétaire, sa double authentification repart de zéro, ses appareils de confiance sont retirés, ses sessions fermées et la procédure finit. | `recuperations_propriete`, `users`, `codes_de_secours`, `appareils_de_confiance`, `sessions` | ADM51 |
| Envoyer le courrier | N25.9 | Rapproche la demande de la société, ouvre la procédure et fait partir le courrier et son code au représentant légal. | `demandes_recuperation`, `recuperations_propriete`, `codes_confirmation` | ADM48, ADM49 |
| Refuser | N25.9 | Refuse la demande avec son motif, envoyé au demandeur. | `demandes_recuperation` | ADM48 |
| Préparer la décision | N25.9 | Prépare la récupération ou le transfert forcé ; à l’approbation d’un second opérateur, le lien de confirmation part, ou la propriété est proposée au compte désigné, créé au besoin. | `gestes_a_deux`, `recuperations_propriete`, `users`, `transmissions_propriete`, `affectations` | ADM30, ADM51, ADM52 |
| Envoyer un nouveau courrier | N25.9 | Fait partir au représentant légal un nouveau courrier avec un nouveau code. | `codes_confirmation` | ADM49, INS33 |

### Sans effet

- Écrire à l’éditeur
- Annuler la connexion
- Se connecter
- Revenir au code de l’application
- Ouvrir dans la page

## Tâches

- `demandes_recuperation`, `pieces_demande_recuperation` : écrites par la demande du formulaire public de `site-public/aide-et-contact`, par la fonction de la base `ranger_une_demande_de_recuperation`.

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E25.4 | `images-module-25/E25.4-plus-de-code-proprietaire-les-etapes` | Vous n’avez plus de code |
| E25.6 | `images-module-25/E25.6-code-du-courrier-recuperation-code-reconnu` | Saisir le code du courrier |
| EM25 | `images-module-25/EM25-courrier-recommande-recuperation`, `images-module-25/EM25-courrier-recommande-transfert` | Lettre recommandée avec avis de réception ; Récupération de l’accès du propriétaire ; Si cette demande vient de vous ; Si vous n’avez rien demandé ; Vos données (RGPD, art. 14) ; Transfert de la prop… |
| EM25.4 | `images-module-25/EM25.4-email-courrier-recommande-part`, `images-module-25/EM25.4-email-recue`, `images-module-25/EM25.4-email-refusee` |  |
| EM25.5 | `images-module-25/EM25.5-email-recuperation`, `images-module-25/EM25.5-email-transfert` |  |
| EM25.6 | `images-module-25/EM25.6-email-la-procedure-est-arretee-par-une-opposition` |  |
| EM25.7 | `images-module-25/EM25.7-email-confirmez-votre-adresse-de-connexion`, `images-module-25/EM25.7-email-l-acces-du-proprietaire-a-ete-rendu`, `images-module-25/EM25.7-email-la-propriete-de-la-societe-a-change` |  |
| F25.1 | `images-module-25/F25.1-plus-de-code-proprietaire-le-code-du-courrier` | Vous n’avez plus de code |
| N25.20 | `images-module-1d/images-module-25-N25.20-opposition-arretee-par-un-autre-compte`, `images-module-25/N25.20-opposition-cabinet`, `images-module-25/N25.20-opposition-en-cours`, `images-module-1d/images-module-25-N25.20-opposition-en-cours-administrateur`, `images-module-25/N25.20-opposition-opposee`, `images-module-25/N25.20-opposition-opposee-vue-proprietaire-cabinet-clai`, `images-module-25/N25.20-opposition-terminee`, `images-module-25/N25.20-opposition-transfert-en-cours`, `images-module-1c/images-module-25-N25.20-opposition-arretee-par-un-autre-compte`, `images-module-1c/images-module-25-N25.20-opposition-en-cours-administrateur` | S’opposer à une récupération de l’accès du propriétaire ; Procédure arrêtée ; Opposition ; Procédure terminée ; S’opposer à un transfert de la propriété |
| N25.9 | `images-module-25/N25.9-piece-demandeur-ouverte-dans-page-kbis-piece-ide`, `images-module-25/N25.9-recuperation-a-decider`, `images-module-25/N25.9-recuperation-abandonnee`, `images-module-25/N25.9-recuperation-arretee-par-une-opposition`, `images-module-25/N25.9-recuperation-close-propriete-transmise`, `images-module-25/N25.9-recuperation-courrier-envoye`, `images-module-25/N25.9-recuperation-decidee`, `images-module-25/N25.9-recuperation-decision-refusee-proprietaire-change`, `images-module-25/N25.9-recuperation-opposition-en-cours`, `images-module-25/N25.9-recuperation-recue`, `images-module-25/N25.9-recuperation-refusee`, `images-module-25/N25.9-recuperation-transfert-compte-existant`, `images-module-25/N25.9-recuperation-transfert-compte-nouveau`, `images-module-25/N25.9-recuperations-liste` | Récupération de l’accès du propriétaire ; Déroulement ; Pièces du demandeur ; Comparaison au registre national des entreprises ; Décision ; Ce que verra la société ; Courrier recommandé ; Transfert f… |
| N8 | `images-module-2b/N8-courrier-recommande-recuperation` |  |

## Boutons qui ouvrent

- « Ouvrir dans la page » (N25.9) : N25.9 · Pièce du demandeur · extrait Kbis · PILIQI

## Mène à

- `acces/connexion` : « Annuler la connexion », « P PILIQI », « Revenir au code de l’application », « Se connecter »
- `editeur/connexion` : « Déconnexion »
- `site-public/aide-et-contact` : « Écrire à l’éditeur »
- `site-public/conditions-generales` : « Conditions générales d’utilisation »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »

## Tables

- `demandes_recuperation` : une demande de récupération de l'accès du propriétaire ou de transfert forcé, reçue de la page publique ; la fonction de la base qui la range ne lit aucune société et ne rend que son uuid.
- `pieces_demande_recuperation` : une pièce chiffrée jointe à une demande de récupération ou de transfert forcé, écrite par la fonction de la base qui range la demande et ouverte dans la page par un opérateur, jamais téléchargée.
- `recuperations_propriete` : la procédure de l'éditeur, de la demande rapprochée d'une société à l'accès rendu ou à la propriété transférée ; la saisie du code du courrier, sans compte, l'opposition, la confirmation de l'adresse par son lien, l'acceptation de la propriété, l'abandon à son terme et la clôture par une transmission du propriétaire s'écrivent chacun par sa fonction de la base, et la liste de l'éditeur se lit par la sienne.

## Lot

- L84

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/espace-de-l-editeur`, `commun/demandes-repetees`, `commun/conservation`, `commun/double-authentification`, `commun/verification-par-courrier`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

### Administration de l'éditeur

- [ADM47] Récupération de l'accès du propriétaire et transfert forcé de la propriété (décision de Claude) :
  - [ADM48] La demande se fait depuis « Aide et contact », avec un extrait Kbis (ou un avis de situation au répertoire Sirene) de moins de trois mois, une pièce d'identité et, s'il le faut, un mandat. Chaque réponse au demandeur est la même, que le SIREN soit inscrit ou non : « Votre demande est reçue. L'éditeur l'examine sous dix jours. », puis le refus avec son motif, ou « Votre demande est recevable : si une société de ce SIREN utilise PILIQI, un courrier recommandé part à son représentant légal, au siège inscrit au registre. ». Les pièces se gardent chiffrées et s'effacent 30 jours après la décision des deux opérateurs, l'abandon ou la clôture de la procédure (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Pièces d'une demande de récupération ») (décision de Claude, option recommandée).
  - [ADM49] Le courrier recommandé part comme celui de la vérification (voir « Inscription et vérification de la société ») ; son code se saisit dans les 30 jours, sinon la procédure s'abandonne ; un code juste ne connecte personne.
  - [ADM50] Dès le code saisi, le propriétaire et chaque administrateur de tous les établissements sont prévenus (e-mail, « À faire », cloche) ; chacun peut s'opposer pendant sept jours de 24 heures, connecté, double authentification redemandée ; une opposition arrête la procédure, la société et le demandeur prévenus sans dire qui s'est opposé.
  - [ADM51] Après sept jours, deux opérateurs décident. La récupération change l'adresse de connexion par un lien de confirmation valable 24 heures, remet à zéro la double authentification, retire les appareils de confiance, ferme les sessions. Le transfert forcé propose la propriété au compte que le représentant légal désigne : un administrateur actif, sinon un compte nouveau d'administrateur créé par une invitation pour la personne qu'il nomme (décision de Claude, option recommandée) ; la propriété ne passe, comme à une transmission, que quand ce compte l'accepte avec son propre mot de passe, différent de son identifiant, sa double authentification en service et son adresse contrôlée avec le message unique de « Comptes et équipe » ; l'ancien propriétaire devient administrateur comme à une transmission, dont le transfert reprend aussi l'attente de la caisse personnelle du propriétaire, s'il en a une ouverte qui n'est pas vide (une caisse vide se ferme d'elle-même : voir « Caisse et clôtures »), jusqu'à sa fermeture par qui ferme la caisse d'un vendeur, par la clôture du jour ou à son minuit (au compte désigné : « La caisse personnelle du propriétaire est encore ouverte : vous accepterez la propriété quand elle sera fermée, au plus tard à la fin de la journée. »), le verrou de la ligne de la société et l'inscription au journal des événements de chaque établissement (voir « Comptes et équipe », « Transmission de la propriété ») (caisse : décision de Claude, option recommandée).
    - [ADM52] L'invitation de ce compte nouveau part à l'adresse e-mail que donne le représentant légal et vaut 7 jours ; la personne choisit son mot de passe par ce lien (jamais l'identifiant), met en service sa double authentification, puis accepte la propriété ; le compte naît administrateur de tous les établissements, sans autorisation de vente, et compte dans les comptes de l'abonnement ; dans un cabinet, il naît membre du cabinet, sans rôle ; sans acceptation, il est retiré à l'expiration (décision de Claude, option recommandée).
  - [ADM53] Une seule procédure en cours par société. Une transmission de la propriété faite par le propriétaire pendant elle la clôt, sans suite ; la décision des deux opérateurs refuse une société dont le propriétaire a changé depuis la demande.

### Administration de l'éditeur · Lectures permises hors portée

- [ADM95] La page d'opposition et ses e-mails ne lisent que la procédure en cours de la société du compte connecté, par uuid, sans le nom du demandeur.
- [ADM96] La demande de récupération ne lit, à sa réception, aucune société : elle se range et reçoit la même réponse, dans le même délai, que le SIREN soit inscrit ou non ; seul un opérateur la rapproche ensuite d'une société.
