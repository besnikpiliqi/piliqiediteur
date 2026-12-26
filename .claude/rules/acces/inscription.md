---
paths:
  - "app/Domain/Tenancy/**/*Inscription*"
  - "app/Integrations/Sirene/**"
  - "routes/web.php"
  - "tests/Feature/Inscription/**"
  - "tests/Browser/Inscription/**"
  - "**/*{Inscription,DemandeInscription,ConditionsGenerales,TypeActivite,Sirene}*"
  - "**/*{Inscription,DemandeInscription,ConditionsGenerales,TypeActivite,Sirene}*/**"
  - "database/migrations/*_create_demandes_inscription_table.php"
  - "tests/Feature/Integrations/Inpi*"
---

# Inscription d’une société

Demande du lien (SIREN, type d’activité, adresse et mot de passe du propriétaire, deux cases des conditions générales et de la politique de confidentialité, anti-robot), refus d’après le répertoire Sirene, lien valable 24 heures, page du lien (établissements, NIC, vente, confirmation, courriers), « Commencer l’essai gratuit », qui crée la société et son propriétaire sans courrier ni moyen de paiement, accusé de réception, essai gratuit de quatorze jours, ses e-mails, l’espace bloqué à sa fin, « Quitter PILIQI », clôture de l’inscription et page « Inscription close » avec son menu du compte. Tables : demandes_inscription ; le courrier et son premier code partent au paiement de l’abonnement (societe/abonnement) ou à « Demander le courrier » d’un cabinet (cabinet/verification) ; crée societes, etablissements, users du propriétaire. Les règles des conditions générales (CEQ21-25) sont dans commun/conditions-generales ; leurs versions et leurs acceptations n’ont pas encore de table dans cahier/2 (remarques, « Points ouverts — acces/inscription »). L’inscription par le lien d’invitation d’un cabinet (CEQ30) est dans societe/cabinet-comptable, qui a ses écrans N13.5 ; la saisie du code du courrier (K1–K6) est dans societe/verification. E-mails : EM01 (lien), EM02 (accusé), EM07 (clôture), et ceux de l’essai (trois jours avant sa fin, le jour où l’espace se bloque, sept jours avant la clôture).

## Boutons qui l’ouvrent

- « Inscrire ma société » (page publique) : visiteur (site public, page de connexion)
- « Lien d’inscription reçu par e-mail (/inscription/{jeton}) » (page hors menu) : futur propriétaire
- « Inscription close (page seule d’un compte d’une inscription close) » (page hors menu) : propriétaire d’une inscription close
- « Votre essai gratuit est terminé (page seule d’un compte d’une société dont l’essai est fini sans abonnement) » (page hors menu) : chaque compte de la société ; « S’abonner » et « Quitter PILIQI » au propriétaire seul

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Commencer l’essai gratuit | L3 | Crée la société avec sa place à zéro, ses établissements et le compte du propriétaire, note le dernier jour de l’essai et consomme la demande ; aucun courrier ne part et le SIREN n’est pas pris. | `societes`, `etablissements`, `periodes_activite`, `users`, `cabinets`, `demandes_inscription`, `place_documents`, `verifications_societe`, `echanges_interfaces` | CEQ29, CEQ31, INS81, INS87, EAF45 |
| Quitter PILIQI | N24.11, X2 | Fenêtre avec la double authentification et le nom retapé, au propriétaire seul : clôt l’inscription aussitôt ; ses données s’effacent 30 jours après. | `societes`, `users`, `sessions` | INS48, INS86, CEQ101, EAF110 |
| Recevoir le lien d’inscription | A3 | Garde la demande avec la version des conditions acceptée et envoie à l’adresse un lien de 24 heures. | `demandes_inscription` | CEQ19, CEQ20, INS19 |

### Sans effet

- Saisir un NIC
- Se connecter
- Continuer
- Lire au répertoire Sirene
- Saisir le code du courrier
- Télécharger (PDF)
- Continuer mon inscription
- Modifier
- Recommencer l’inscription
- Télécharger mes données
- Télécharger

## Tâches

- `societes` : la tâche de l’essai gratuit envoie les e-mails (trois jours avant la fin, le jour où l’espace se bloque, sept jours avant la clôture), bloque l’espace à la fin de l’essai et clôt l’inscription trente jours après. (INS48, INS85, INS86)

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| A1 | `images-module-2/A1-inscription-type`, `images-module-2/A1-inscription-type-choisi`, `images-module-2/A1-inscription-type-refus` | Inscrire votre société ; Votre activité |
| A2 | `images-module-2/A2-cabinet-code`, `images-module-2b/A2-diffusion-partielle-v2`, `images-module-2/A2-inscription-cabinet`, `images-module-2/A2-inscription-siren`, `images-module-2/A2-repertoire-indisponible`, `images-module-2/A2-siren-ferme`, `images-module-2/A2-siren-inconnu`, `images-module-2/A2-siren-invalide`, `images-module-2/A2-siren-metier-de-la-sante`, `images-module-2/A2-siren-pris` | Votre entreprise ; BOUTIQUE LEMOINE ; Entrepreneur individuel ; CABINET DELMAS EXPERTISE ; BRASSERIE DU QUAI ; ATELIER ROCHE |
| A3 | `images-module-2/A3-inscription-adresse-exemple`, `images-module-2b/A3-inscription-anti-robot-echec`, `images-module-1d/images-module-2b-A3-inscription-anti-robot-en-cours`, `images-module-2/A3-inscription-champs-obligatoires`, `images-module-2/A3-inscription-erreurs`, `images-module-2b/A3-inscription-proprietaire-v2`, `images-module-2b/A3-mot-de-passe-refus-v2` | Le propriétaire ; Ce que vous acceptez ; Voie courte ; Voie longue |
| A4 | `images-module-2/A4-inscription-envoyee` | Vérifiez vos e-mails |
| EM | `images-module-1d/images-module-2-EM-abonnement-courrier-parti`, `images-module-1d/images-module-2-EM-essai-finit-dans-trois-jours`, `images-module-1d/images-module-2-EM-essai-termine`, `images-module-1d/images-module-2-EM-inscription-close-dans-sept-jours` | Votre paiement est reçu, votre courrier est parti ; Votre essai gratuit finit dans trois jours ; Votre essai gratuit est terminé ; Votre inscription sera close dans sept jours |
| EM01 | `images-module-2b/EM01-lien-inscription` | Confirmez votre inscription dans PILIQI |
| EM02 | `images-module-2b/EM02-accuse-de-reception` | Votre société est créée dans PILIQI |
| EM07 | `images-module-2b/EM07-inscription-close` | L’inscription de la SARL Garage Lambert est close |
| L1 | `images-module-2/L1-lien-aucun-etablissement`, `images-module-2b/L1-lien-avertissement-v2`, `images-module-2/L1-lien-code-refuse`, `images-module-2b/L1-lien-diffusion-partielle-v2`, `images-module-2/L1-lien-etablissements`, `images-module-2/L1-lien-nic-refuse` | Vos établissements ; Établissements actifs de votre SIREN ; Cave du Quai et Traiteur du Quai : deux codes refusés ; Établissements saisis à la main : cinq essais refusés |
| L3 | `images-module-2/L3-lien-case-non-cochee`, `images-module-2/L3-lien-confirmation`, `images-module-2/L3-lien-trop-de-courriers` | Confirmez votre inscription ; Votre activité |
| L4 | `images-module-2/L4-lien-invalide` | Ce lien n’est plus valable. |
| X1 | `images-module-1d/images-module-2-X1-inscription-close`, `images-module-1d/images-module-2-X1-inscription-close-apres-l-essai`, `images-module-2/X1-inscription-close-menu-du-compte`, `images-module-2/X1-inscription-close-telecharger-mes-donnees` | Inscription close le 05/12/2027 ; Inscription close le 02/11/2027 |
| X2 | `images-module-1d/images-module-2-X2-essai-termine-administrateur`, `images-module-1d/images-module-2-X2-essai-termine-proprietaire`, `images-module-1d/images-module-2-X2-quitter-piliqi` | Votre essai gratuit est terminé |

## Boutons qui ouvrent

- « Afficher le mot de passe » (A3)
- « i » (A3)
- « recommencez la demande » (A4) : A3 · Inscription · le propriétaire (v2)
- « S’abonner » (EM) : X2 · Votre essai gratuit est terminé · propriétaire · PILIQI
- « Commencer l’essai gratuit » (L3)

## Mène à

- `acces/connexion` : « P PILIQI », « Se connecter »
- `acces/profil` : « Télécharger mes données », « Votre profil »
- `site-public/aide-et-contact` : « Aide », « Aide et contact », « Contacter l’éditeur »
- `site-public/conditions-generales` : « Conditions générales d’utilisation », « Télécharger (PDF) »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité », « politique de confidentialité »
- `societe/abonnement` : « S’abonner »
- `societe/tableau-de-bord` : « Commencer l’essai gratuit »
- `societe/verification` : « Ouvrir la page « Vérification » »

## Tables

- `demandes_inscription` : une demande d'inscription d'une société qui attend que son lien soit suivi, avant toute société.

## Lot

- L09, L46, L48, L04

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/vitesse-et-tables-de-totaux`, `commun/emails-audit-et-fichiers`, `commun/outillage`, `commun/organisation`, `commun/conservation`, `commun/demandes-repetees`, `commun/conditions-generales`, `commun/verification-par-courrier`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

### Inscription et vérification de la société

- Vérification de la société (INS18) :
  - [INS19] Une société s'inscrit avec son SIREN, son type d'activité et l'adresse e-mail et le mot de passe de son propriétaire, rien de plus.
  - [INS20] Refus à l'inscription, d'après la catégorie juridique et le code d'activité lus au répertoire Sirene, chacun avec sa raison :
    - [INS21] une personne morale de droit public soumise au droit administratif (catégorie de niveau I « 7 » : commune, établissement public administratif), dont les recettes passent par un comptable public et la comptabilité publique, que PILIQI ne tient pas ; une personne morale de droit public soumise au droit commercial (niveau I « 4 » : établissement public industriel et commercial, régie) est acceptée ;
    - [INS22] un assujetti unique à la TVA (catégorie « 2800 »).
    - [INS94] un métier de la santé : ses comptes portent des données de santé, que seul un hébergeur certifié peut garder pour un autre (CSP, L. 1111-8), et PILIQI ne l'est pas ; le refus vient avant que rien ne soit créé : « PILIQI ne reçoit pas les métiers de la santé : leurs comptes portent des données de santé, qu'un hébergeur certifié doit garder. » (décision de l'éditeur).
      - [INS95] Codes d'activité refusés, marqués dans la table des codes (OUT49) : divisions 86 (médecins, dentistes, infirmiers, kinésithérapeutes, psychologues, ostéopathes, laboratoires, cliniques, ambulances) et 87 (hébergement médicalisé ou social), classe 88.10 (aide aux personnes âgées ou handicapées), 88.91B et 88.91J (accueil d'enfants handicapés), 47.73 (pharmacies), 47.74 (articles médicaux, opticiens de la NAF 2025), 47.78A (opticiens de la NAF rév. 2) et 32.50 (prothèses et matériel médical). Tout autre code s'inscrit, vétérinaires, coiffeurs, soins de beauté et salles de sport compris (décision de l'éditeur ; prothèses, hébergement social et enfants handicapés : décision de Claude).
      - [INS96] La société dont le code est refusé ne s'inscrit pas ; un établissement dont le code l'est ne se coche pas. La même garde vaut à l'invitation d'une société par un cabinet, à la création d'un établissement et au changement de son SIRET. Un de ces codes lu plus tard à une revérification suit INS58, sans rien fermer (décision de l'éditeur ; revérification : décision de Claude).
  - [INS23] PILIQI garde la date de création de l'entreprise lue au répertoire Sirene, relue à chaque revérification, sans rien changer d'enregistré (décision de Claude ; elle borne la dernière CA12, voir « TVA exigible et régimes de TVA »).
  - [INS47] Clôture de l'inscription :
    - [INS48] Sans abonnement 30 jours après la fin de l'essai, par « Quitter PILIQI », sans code 30 jours après son dernier courrier (INS39), hors des pièces qui attendent encore la décision de l'éditeur, ou par la procédure de l'éditeur, pour un refus ou pour un type d'activité choisi par erreur, à la demande de son propriétaire, l'inscription est close et le SIREN libéré.
    - [INS49] L'adresse de son propriétaire cesse alors d'être une adresse de connexion, ce qu'un e-mail sans l'identifiant annonce à cette adresse : ce compte ne se connecte plus qu'avec son identifiant, l'adresse peut servir à une nouvelle inscription, et la propriété de l'inscription close ne se transmet plus (une transmission en attente s'annule).
    - [INS50] Connecté, un compte d'une inscription close ne voit qu'une page « Inscription close le JJ/MM/AAAA », avec « Télécharger mes données », « Votre profil » et « Déconnexion » (décision de Claude, option recommandée).
- [INS64] Type d'activité de la société : à l'inscription, un menu sans valeur par défaut fait choisir le type d'activité de la société.
  - [INS65] Les types, dans cet ordre :
    - [INS66] « Entreprise » : toute entreprise de France (commerce, artisanat, bâtiment, hôtellerie, restauration, professions libérales, services, agriculture, associations assujetties), avec l'espace de la société et ses établissements, chacun avec ses activités ;
    - [INS67] « Cabinet d'expertise comptable » : la même chose, plus l'espace du cabinet ; code d'activité 69.20Y (NAF 2025) ou 69.20Z (NAF rév. 2) contrôlé avant tout courrier (voir « Cabinets d'expertise comptable »).
  - [INS68] Le choix se confirme sur la page du lien d'inscription, où il peut encore changer et où une case dit qu'il sera définitif ; il le devient à la création de la société : aucun écran ni aucune procédure de l'éditeur ne le change, d'aucun type vers aucun autre, et la base refuse toute modification.
  - [INS69] Une inscription faite avec un mauvais type se clôt par « Quitter PILIQI », faute d'abonnement ou de code, ou par la procédure de l'éditeur ; comme toute clôture d'une inscription, cela libère son SIREN et l'adresse de connexion de son propriétaire, dont le compte reste dans l'inscription close : la même personne s'inscrit de nouveau avec le bon type, sous un autre compte.
  - [INS70] Une société invitée par un cabinet est du type « Entreprise », jamais « Cabinet d'expertise comptable ».
  - [INS71] Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, sans aucune activité, et y facture ses honoraires à ses seuls clients liés avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; sa page du lien d'inscription ne montre ni activité, ni caisse, ni étape de vente, son propriétaire facturant d'office dans chaque établissement du cabinet, et qui facture dans ces établissements suit « Cabinets d'expertise comptable » et « Comptes et équipe » (décision de l'éditeur, précisée par Claude, option recommandée).
  - [INS72] Factures et mentions, caisse sécurisée, clôtures, e-reporting et archivage valent pour tout établissement, cabinet compris.
  - [INS73] Le type ne se lit que pour la société courante ou celle de l'établissement courant, hors les lectures d'un cabinet d'expertise comptable listées dans « Produit » (type de chacun de ses clients liés, type de la société qui tient un SIREN qu'il invite, jamais montré, hors le refus d'inviter le SIREN d'un cabinet inscrit) ; le mot « établissement » reste celui de tous les écrans.
- [INS80] Essai gratuit (quatorze jours gratuits, démonstration pour voir PILIQI, courrier au seul paiement de l'abonnement, espace bloqué ensuite, à s'abonner ou à partir : décision de l'éditeur ; le reste : décision de Claude, option recommandée) :
  - [INS81] Il commence à la création de la société, au bouton « Commencer l'essai gratuit » du récapitulatif, et dure jusqu'au soir du quatorzième jour qui suit, au calendrier du siège, sans courrier, sans moyen de paiement et sans aucun appel à un service que l'éditeur paie à l'acte (envoi recommandé, vérification d'une société par la plateforme agréée). Une société invitée par un cabinet, validée dès son acceptation, n'a pas d'essai.
  - [INS82] Pendant l'essai, la société ouvre la démonstration de son type, entreprise ou cabinet, pour voir PILIQI tel qu'il est en service (voir « Démonstration : la maquette, réservée aux sociétés inscrites »), et prépare son espace comme toute société avant la validation ; ses premières étapes disent les jours qui restent, avec « Voir la démonstration », « S'abonner » et, au propriétaire, « Quitter PILIQI ».
  - [INS83] « S'abonner », au propriétaire seul, pendant l'essai ou après, montre le forfait, les fonctions et les options choisis, « Chaque mois » ou « À l'année », le prix à payer HT et TTC, le destinataire et l'adresse du courrier, et la case des conditions générales ; la société paie aussitôt son premier mois ou son année, par carte ou par prélèvement, et le paiement réussi prend le SIREN, fait partir le courrier et met fin à l'essai (décision de l'éditeur). La société se prépare encore en attendant son code, et ce qu'elle a payé commence le jour où il est saisi (voir « Abonnements »).
  - [INS84] Un cabinet d'expertise comptable, qui a PILIQI gratuit, a les mêmes quatorze jours, pour demander le courrier qui le valide ; « Demander le courrier » y tient lieu de « S'abonner », sans prix ni moyen de paiement. Le site, l'inscription, les e-mails et la page bloquée lui disent ce délai ainsi, « Vous avez 14 jours pour demander le courrier qui valide votre cabinet. », jamais comme un essai gratuit ni « sans engagement » (décision de l'éditeur).
  - [INS85] Un essai ne devient jamais un abonnement de lui-même. Fini sans abonnement, il bloque l'espace : chaque compte n'y voit qu'une page « Votre essai gratuit est terminé » (dans un cabinet, « Vos 14 jours sont terminés »), avec « Télécharger mes données », « Votre profil » et « Déconnexion », et le propriétaire « S'abonner » (dans un cabinet, « Demander le courrier ») et « Quitter PILIQI » ; ce geste rouvre l'espace tel qu'il était.
  - [INS86] « Quitter PILIQI », au propriétaire seul, pendant l'essai ou après, clôt l'inscription aussitôt. Un e-mail prévient le propriétaire trois jours avant la fin de l'essai, le jour où l'espace se bloque et sept jours avant la clôture.
  - [INS87] Un essai n'empêche ni l'inscription ni l'invitation par un cabinet du même SIREN, et les codes de ses établissements ne comptent pas parmi ceux déjà portés sous ce SIREN. L'invitation d'un cabinet reçue à l'adresse de connexion du propriétaire d'un essai du même SIREN clôt cet essai dans la transaction de son acceptation, la page le disant avant : « Votre essai gratuit prendra fin : ce que vous y avez préparé ne sera pas repris. »
  - [INS88] Premier paiement (décision de Claude, option recommandée) :
    - [INS89] Sa facture part le jour où il réussit, avant la validation, pour « un mois » ou « douze mois, à compter de la saisie du code » ; les choix payés ne changent plus avant la validation, et un établissement ou un compte ajouté d'ici là se facture le jour de la validation, comme une hausse en cours d'année. Les premières étapes et la page « Vérification » montrent l'étape « Premier mois payé », ou « Année payée », avec son montant TTC et son jour.
    - [INS90] Le premier mois va du jour de la validation à la veille du même quantième du mois suivant et suit les règles de l'année payée, sans ses 15 % de moins (hausse, retrait, jours payés et non servis) ; les jours d'après se paient sur la facture de leur mois civil.
    - [INS91] Une carte paie aussitôt ; un prélèvement réussit quand la banque l'a réglé, quelques jours après : jusque-là, la page dit « Paiement en cours : votre courrier part dès qu'il est reçu. », l'espace reste ouvert et « S'abonner » ne se montre plus. Un paiement refusé ne prend pas le SIREN et n'envoie rien ; la société recommence.
    - [INS92] Un paiement dont le SIREN vient d'être pris par une autre société est rendu aussitôt en entier, sans facture, avec le refus du SIREN déjà pris.
    - [INS93] Le premier paiement ne se rembourse pas quand le code n'est pas saisi, quelle qu'en soit la raison : la société écrit à l'éditeur, qui suit son courrier avec elle. L'écran qui paie, la page « Vérification », la page « Inscription close » et leurs e-mails le disent (décision de l'éditeur). Une inscription que l'éditeur refuse lui-même rend ce paiement en entier, par un avoir, sur le moyen qui l'a payé (C. civ., art. 1229 et 1352).

### Comptes et équipe

- Comptes et équipe (CEQ16) :
  - [CEQ19] Inscription d'une société : par un lien envoyé à l'adresse de son propriétaire, valable 24 heures.
    - [CEQ20] La demande du lien porte deux cases non cochées, obligatoires : « J'accepte les conditions générales d'utilisation de PILIQI », lisibles avant (PILIQI garde la version acceptée, l'instant, la société et la personne), et « Je déclare agir pour cette entreprise », simple déclaration dont la preuve reste le courrier recommandé ; au-dessus du bouton, une information courte sur les données personnelles (responsable du traitement, finalités, base légale, durées, droits, contact) renvoie à la politique de confidentialité.
    - [CEQ26] Données personnelles (décision de Claude) : l'éditeur est responsable du traitement des comptes, de la connexion, de la double authentification, de la vérification de la société, de la preuve des conditions acceptées et du journal d'audit de ces gestes, et sous-traitant de la société pour les données de son activité, sous le contrat de sous-traitance, avec les demandes des personnes et les registres que tient « Données personnelles » (renvoi : décision de Claude).
      - [CEQ27] Une information courte, qui renvoie à la politique de confidentialité (responsable, finalités, bases légales, durées, droits, réclamation à la CNIL), figure sur la page du propriétaire à l'inscription, sur la page du code du courrier, sur la page et dans l'e-mail du lien de l'expert-comptable de la société, à la première connexion d'un compte créé par la société, où elle dit aussi que ses gestes et ses connexions s'inscrivent au journal d'audit de la société, que lit le propriétaire, et combien de temps ils s'y gardent (décision de Claude), et à la mise en service de la double authentification.
      - [CEQ28] Les droits s'exercent depuis la page « Aide et contact » ou par courrier à l'éditeur, avec une réponse dans le mois, et chacun télécharge les données de son compte depuis son profil (voir « Connexion et sécurité des comptes », « Télécharger mes données ») ; l'effacement ne touche ni ce que la loi oblige à garder ni la preuve d'un contrat en cours. Durées de conservation : voir « E-mails, journal d'audit, téléchargements, fichiers reçus ».
    - [CEQ29] Avant le bouton qui crée la société, un récapitulatif permet de revoir et de corriger chaque donnée ; aussitôt après, un e-mail en accuse réception (société créée, dernier jour de l'essai gratuit, liens de la démonstration et de « S'abonner ») ; un autre accuse réception de l'abonnement (prix, courrier parti, lien de la page « Vérification »).
    - [CEQ31] Après ce lien, le propriétaire arrive dans l'espace de sa société, sur une liste d'étapes (mettre en service la double authentification, faite dès sa première connexion sur l'écran de mise en service, qui passe avant toute autre page (voir « Connexion et sécurité des comptes ») ; voir la démonstration ; payer son abonnement, ce qui fait partir le courrier recommandé ; saisir son code ; ajouter l'équipe), sa société étant née avec les établissements qu'il a choisis sur la page de ce lien (voir « Société et établissements ») ; le propriétaire d'un cabinet d'expertise comptable arrive dans l'espace du cabinet, sur la liste du cabinet (voir « Cabinets d'expertise comptable »).
