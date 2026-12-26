---
paths:
  - "app/Domain/Authorization/**/AutorisationSociete*"
  - "app/Domain/Authorization/**/RoleSociete*"
  - "app/Domain/Tenancy/**/CompteSociete*"
  - "app/Domain/Tenancy/**/TransmissionPropriete*"
  - "app/Domain/Tenancy/**/NominationAdministrateur*"
  - "app/Filament/Societe/**/Comptes*"
  - "app/Filament/Societe/**/TransmettreLaPropriete*"
  - "tests/**/ComptesSociete*"
  - "tests/**/TransmissionDeLaPropriete*"
  - "database/migrations/*_create_autorisations_societe_table.php"
  - "database/migrations/*_create_transmissions_propriete_table.php"
  - "database/migrations/*_create_users_table.php"
  - "app/Policies/MembrePolicy.php"
  - "tests/Feature/Societe/{Administrateurs,ChangementDeRole,Membres,RenouvellementDAcces}*"
  - "tests/Feature/Authorization/**"
---

# Comptes

Comptes de la société : création, rôles, autorisations, suspension, retrait et réintégration, nomination d'un administrateur et son alerte, transmission de la propriété.

## Boutons qui l’ouvrent

- « Comptes » (entrée de menu) : Propriétaire et chaque administrateur, de tous les établissements ou d’une sélection, sur les établissements de sa portée, chaque geste selon ses autorisations : comptes de la société, rôles et autorisations ; route `/societe/{uuid}/societe/comptes`. À ne pas confondre avec l’onglet « Comptes » du dossier (comptabilité)
- « Transmettre la propriété » (page hors menu) : Propriétaire, puis l’administrateur actif qui suit le lien de 24 heures et confirme
- « Nomination gardée ou annulée (carte de l’« À faire ») » (page hors menu) : Propriétaire

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Redonner l’accès | E4.13, N4.13 | Confirmé, renouvelle le mot de passe du compte et ferme ses sessions. | `users`, `sessions` | CNX80, CNX81, CNX82 |
| Modifier sa portée et ses autorisations de société | E4.13, N4.13 | La fenêtre enregistre la portée et les cases de l’administrateur, refusées si elles ont changé depuis son ouverture. | `affectations`, `autorisations_affectations`, `autorisations_societe` | CEQ37, CEQ95 |
| Changer de rôle | E4.13, N4.13 | Confirmé, change le rôle du compte, qui garde son identifiant et son historique. | `users`, `affectations`, `autorisations_affectations`, `autorisations_societe` | CEQ76, CEQ78, CEQ85 |
| Suspendre | E4.13, N4.13 | Confirmé, suspend le compte et ferme ses sessions. | `users`, `sessions` | CEQ86 |
| Retirer de la société | E4.13, N4.13 | Confirmé, retire le compte de la société et ferme ses sessions. | `users`, `sessions` | CEQ75, CEQ86 |
| Descendre | E9.8, N10.3, N26.2, N5.9 | Bouton de la page du fond : descend une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | TDB79 |
| Retirer | E9.8, N10.3, N26.2, N5.9 | Bouton de la page du fond : retire une carte de graphique et garde le choix (action du tableau de bord). | `users` | TDB79 |
| Monter | E9.8, N10.3, N26.2, N5.9 | Bouton de la page du fond : monte une carte de graphique et garde l’ordre (action du tableau de bord). | `users` | TDB79 |
| Envoyer la proposition | N4.13, T8 | Enregistre la proposition de transmission et envoie son lien de 24 heures à l’administrateur choisi. | `transmissions_propriete` | CEQ102, CEQ104, CEQ106 |
| Créer l’administrateur | N9.10 | Crée le compte de l’administrateur, avec son identifiant, sa portée et ses cases. | `users`, `affectations`, `autorisations_affectations`, `autorisations_societe` | CEQ37, CEQ89 |
| Refuser la proposition | T1, T2, T5, T6, T7 | La personne choisie refuse : la proposition tombe et le propriétaire est prévenu. | `transmissions_propriete` | CEQ102 |
| Accepter la propriété | T1, T2, T5, T6, T7 | La propriété passe : le compte devient propriétaire, l’ancien devient administrateur, et le journal des événements de chaque établissement le note. | `transmissions_propriete`, `users`, `affectations`, `autorisations_affectations`, `autorisations_societe`, `clotures_caisse_personnelles`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `recuperations_propriete`, `codes_confirmation` | CEQ103, CEQ104, CEQ107 |
| Annuler la transmission | T9 | Annule la proposition en attente. | `transmissions_propriete` | CEQ104 |
| Renvoyer le lien | T9 | Renvoie à la même adresse un lien neuf, valable jusqu’à la même heure. | `transmissions_propriete` | CEQ104 |
| Enregistrer (dirigeant non salarié) | E21.2 | Déclare qu’un compte est dirigeant non salarié, ou ne l’est plus : ses notes de frais vont au compte des dirigeants. | `users` | CPT49, CPT50 |
| Réintégrer | E21.2 | Réintègre un compte retiré, qui compte de nouveau dans l’abonnement. | `users` | CEQ75, CEQ86, AFO38 |
| Réactiver | E21.2 | Réactive un compte suspendu. | `users` | CEQ86, AFO38 |

### Sans effet

- Créer un administrateur N
- Transmettre la propriété
- Modifier la portée et les autorisations de société L. Fontaine · Administrateur Accès aux…
- Attribuer
- Corriger
- Noter une CA3

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E21.2 | `images-module-1d/images-module-21-E21.2-101-comptes-colonne-paie`, `images-module-1d/images-module-21-E21.2-101-comptes-colonne-paie-administrateur-d-une-selection`, `images-module-1d/images-module-21-E21.2-comptes-suspendus-et-retires`, `images-module-1d/images-module-21-E21.2-fiche-compte-dirigeant-non-salarie`, `images-module-1d/images-module-21-E21.2-fenetre-reactiver-un-compte`, `images-module-1d/images-module-21-E21.2-fenetre-reintegrer-un-compte` | Comptes ; J. Masson ; Notes de frais |
| E4.13 | `images-module-1d/images-module-04-E4.13-101-comptes-portee-et-autorisations-de-societe` | L. Fontaine ; Établissements ; Autorisations de société |
| E9.10 | `images-module-1d/images-module-09-E9.10-comptes-autorisations-facture-electronique` | Comptes |
| E9.8 | `images-module-1d/images-module-09-E9.8-a-faire-nomination-deja-decidee` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| EM06 | `images-module-2b/EM06-transmission-proposition` | Le propriétaire de la SAS Mobile Express vous propose la propriété |
| EM06b | `images-module-2b/EM06b-transmission-refus` | L. Fontaine a refusé la propriété |
| EM06c | `images-module-2b/EM06c-transmission-acceptation` | L. Fontaine a accepté la propriété |
| N10.3 | `images-module-10/N10.3-annulation-nomination-administrateur`, `images-module-10/N10.3-nomination-administrateur-gardee` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| N21.1 | `images-module-21/N21.1-comptes-lebrun-mobile-vu-n-lebrun` | Comptes |
| N21.3 | `images-module-21/N21.3-comptes-atelier-morel-vu-j-morel`, `images-module-21/N21.3-comptes-atelier-morel-vu-n-bernard-administrateu`, `images-module-21/N21.3-comptes-societe-vu-c-lemoine-administrateur-tous`, `images-module-21/N21.3-comptes-troc-multimedia-vu-j-masson` | Comptes |
| N26.2 | `images-module-26/N26.2-annulation-nomination-responsable-administrateur`, `images-module-26/N26.2-nomination-responsable-gardee-proprietaire` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Ma démonstration ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société |
| N26.22 | `images-module-26b/N26.22-administration-societe-cabinet-page-comptes` | Comptes |
| N4.13 | `images-module-04/N4.13-changement-role-administrateur-fontaine-fenetre`, `images-module-04/N4.13-fiche-administrateur-apres-enregistrement-sa-por`, `images-module-04/N4.13-retrait-compte-administrateur-fontaine-societe-c`, `images-module-04/N4.13-suspension-compte-administrateur-fontaine-confir`, `images-module-04/N4.13-transmission-propriete-societe-administrateur-fo` | L. Fontaine ; Établissements ; Autorisations de société |
| N5.9 | `images-module-24/N5.9-annulation-nomination-administrateur`, `images-module-24/N5.9-nomination-administrateur-gardee` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire ; Chiffre d’affaires HT par mois ; TVA à payer par mois (estimation) ; Chiffre d’affaires par établissement ; Vérification de la société ; Mon expert-comp… |
| N9.10 | `images-module-21/N9.10-fenetre-creer-administrateur`, `images-module-21/N9.10-fenetre-creer-administrateur-apres` | Comptes |
| T1 | `images-module-1d/images-module-2-T1-transmission-proposition`, `images-module-1c/images-module-2-T1-transmission-proposition` | Accepter la propriété de la société ; Transmission de la propriété |
| T2 | `images-module-1d/images-module-2-T2-transmission-refus`, `images-module-1c/images-module-2-T2-transmission-refus` | Accepter la propriété de la société ; Transmission de la propriété |
| T3 | `images-module-1d/images-module-2-T3-transmission-acceptee` | Tableau de bord ; À faire en tant que propriétaire |
| T4 | `images-module-2/T4-transmission-expiree` | Ce lien n’est plus valable, ou il ne vous est pas destiné. |
| T5 | `images-module-1d/images-module-2-T5-transmission-adresse-changee`, `images-module-1d/images-module-2-T5-transmission-adresse-prise`, `images-module-1d/images-module-2-T5-transmission-mot-de-passe`, `images-module-1c/images-module-2-T5-transmission-adresse-changee`, `images-module-1c/images-module-2-T5-transmission-adresse-prise`, `images-module-1c/images-module-2-T5-transmission-mot-de-passe` | Accepter la propriété de la société ; Transmission de la propriété |
| T6 | `images-module-1d/images-module-2-T6-transmission-mot-de-passe-identifiant`, `images-module-1c/images-module-2-T6-transmission-mot-de-passe-identifiant` | Accepter la propriété de la société ; Transmission de la propriété |
| T7 | `images-module-1d/images-module-2-T7-transmission-caisse-ouverte`, `images-module-1c/images-module-2-T7-transmission-caisse-ouverte` | Accepter la propriété de la société ; Transmission de la propriété |
| T8 | `images-module-1d/images-module-2-T8-transmission-proposer`, `images-module-1d/images-module-2b-T8-transmission-proposer-refus-v2` | Transmettre la propriété ; Propriétaire de la société |
| T9 | `images-module-1d/images-module-2b-T9-transmission-en-attente-v2` | Transmission de la propriété ; Où en est la proposition |

## Boutons qui ouvrent

- « i » (E21.2)
- « Fiche » (E21.2) : E9.10 · Comptes et rôles
- « Comptes » (E21.2) : N21.3 · Comptes · PILIQI
- « Voir la proposition » (EM06) : T1 · Transmission de la propriété
- « Voir les chiffres » (N10.3)
- « Membres et équipes » (N26.22)
- « Afficher le mot de passe » (N4.13)

## Mène à

- `acces/connexion` : « Déconnexion »
- `etablissement/equipe-de-l-etablissement` : « Redonner l’accès »
- `etablissement/tableau-de-bord` : « 2 brouillons de facture · 1 devis qui expire · 1 achat à valider · 1 pièce du fournisseur… », « Voir les chiffres »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »
- `societe/cabinet-comptable` : « Cabinet Exemple »
- `societe/charges` : « Corriger »
- `societe/declaration-ca3` : « Noter une CA3 »
- `societe/facture-electronique` : « Attribuer », « Voir »
- `societe/tableau-de-bord` : « Refuser la proposition », « Retour à mon espace », « Voir la liste », « Voir les chiffres »
- `societe/ventes` : « 10 », « Voir »

## Tables

- `autorisations_societe` : une ligne par autorisation de société cochée à un administrateur ; décocher supprime la ligne.
- `transmissions_propriete` : une demande de transmission de la propriété, du propriétaire ou d'un transfert forcé de l'éditeur, et son issue.
- `users` : un compte d'une société, avec son identifiant de connexion, son mot de passe, sa double authentification et ses préférences.

## Lot

- L04, L12, L47

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/double-authentification`, `commun/lecture-seule-et-fermeture`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Comptes et équipe

- [CEQ16] Comptes et équipe : un compte appartient pour toujours à une seule société et n'en change jamais.
  - [CEQ17] Les comptes d'un cabinet d'expertise comptable appartiennent au cabinet et ne lisent d'un client, depuis l'espace du cabinet, que ce que le lien de leur cabinet ouvre, sans jamais ouvrir un de ses établissements ; les comptes du comptable qu'une société déclare et des membres qu'il ajoute appartiennent à cette société (voir « Cabinets d'expertise comptable »).
  - [CEQ18] Une personne qui rejoint une autre société y reçoit un nouveau compte ; son ancien compte reste dans l'ancienne société avec tout son historique, et celle-ci le suspend ou le retire comme elle l'entend.
  - [CEQ32] Propriétaire : une société a un seul propriétaire, même quand elle a plusieurs associés ou cogérants, les autres étant administrateurs ; il supervise et contrôle la société et chacun de ses établissements ; il y a tous les droits sans qu'aucune autorisation ne lui soit demandée, vente comprise, et coche celles des autres comptes ; dans les règles, « un compte autorisé à vendre » (« à encaisser », « à y facturer ») le comprend toujours.
    - [CEQ33] Vente : dans chaque établissement de sa société, hors d'un établissement d'un cabinet, il a d'office, sans case ni geste, les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, vendre sans stock) et une caisse personnelle, comme celle de tout vendeur ; ses ventes et ses encaissements sont à son nom et comptent au tableau de bord « Vendeurs ».
    - [CEQ34] Dans un établissement d'un cabinet d'expertise comptable, il a d'office l'autorisation « Facturer » (créer et émettre une facture, enregistrer un encaissement), sans ticket, bon d'avoir, vente sans stock ni caisse personnelle (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (« Facturer » : décision de Claude).
    - [CEQ35] Il contre-passe un paiement saisi par erreur, le bon paiement étant enregistré, comme tout encaissement, par lui-même ou par un compte autorisé à vendre dans cet établissement ; il envoie et relance un document émis, clôture la journée et ferme la caisse d'un vendeur, hors d'un établissement d'un cabinet, qui n'a ni caisse ni bouton de clôture (voir « Caisse et clôtures ») ; il fait les avoirs et les devis ; il note les preuves d'exonération et les bordereaux de détaxe.
    - [CEQ36] Les règles qui valent pour tous (lecture seule, validation de la société, documents émis, clôtures) s'appliquent à lui comme aux autres.
  - [CEQ37] Administrateurs : seul le propriétaire les crée et les gère ; il choisit l'accès de chacun à tous les établissements, présents et futurs, ou à une sélection d'établissements, et coche ses autorisations. Un administrateur supervise et gère.
    - [CEQ38] Il ne vend pas, sauf si le propriétaire lui coche les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, vendre sans stock), qui ne sont jamais précochées pour lui, pas même pour l'ancien propriétaire devenu administrateur à la transmission de la propriété ; sans elles, il n'a pas de caisse personnelle.
    - [CEQ39] S'il y est autorisé, il contre-passe un paiement saisi par erreur, envoie ou relance une facture ou un avoir déjà émis, fixe le prix de référence d'un service au catalogue, clôture la journée et ferme la caisse d'un vendeur, hors d'un établissement d'un cabinet, qui n'a ni caisse ni bouton de clôture (voir « Caisse et clôtures »).
    - [CEQ40] Il ne crée ni ne gère jamais les vendeurs et les observateurs, sauf pour nommer responsable l'un d'eux dans son établissement, s'il y est autorisé, et pour leur redonner l'accès dans les établissements de sa portée, si le propriétaire l'y autorise (« redonner l'accès aux vendeurs et aux observateurs »).
    - [CEQ41] Il ne nomme et ne retire les responsables que si le propriétaire lui en a donné l'autorisation (« nommer et retirer les responsables »), et seulement dans les établissements auxquels il a accès, où il peut aussi créer le compte d'un responsable, dont il connaît alors le premier mot de passe, et redonner l'accès à un responsable ; il y reconnaît et retire aussi les postes (voir « Connexion et sécurité des comptes », « Postes reconnus »).
      - [CEQ42] Le propriétaire est prévenu de chaque compte qu'il crée.
      - [CEQ43] Sa nomination prend effet aussitôt ; le propriétaire en est prévenu et peut l'annuler en un clic ou la garder, chaque geste inscrit au journal d'audit, la nomination restant dans l'« À faire » de l'espace de la société jusqu'à l'un d'eux ; l'administrateur peut annuler sa propre nomination faite par erreur.
        - [CEQ44] Dans l'« À faire » de l'espace de la société, elle se montre au propriétaire seul, en carte « En attente » du groupe « Équipe » : « <compte> a été nommé responsable de <établissement> par <administrateur> le JJ/MM/AAAA : la nomination a pris effet. », le jour au calendrier du territoire de l'établissement, puis « Gardez-la, ou annulez-la : <compte> redevient <rôle d'avant>, avec ses autorisations d'avant. Votre choix est inscrit au journal d'audit. », avec les boutons « Annuler la nomination » et « Garder », chacun suivant la garde de son geste (images acceptées). La carte envoie la nomination qu'elle a lue : une nomination déjà décidée, ou refaite depuis, est refusée sans rien écrire.
    - [CEQ45] Autorisé à gérer les établissements, il modifie le nom de ceux de sa portée, les ferme et les rouvre, même avec l'accès à une sélection d'établissements ; seul un administrateur qui a l'accès à tous les établissements, ainsi autorisé, en crée et change leur code, leur SIRET ou l'établissement principal ; seul le propriétaire cède un établissement.
    - [CEQ46] Autorisé à créer les établissements (avec l'accès à tous les établissements), il coche aussi les activités de chaque établissement, comme le propriétaire (voir « Société et établissements ») ; un responsable ne les coche jamais.
    - [CEQ47] Il ne suspend, ne réactive ni ne rétrograde jamais un responsable ; il peut seulement retirer de la société le compte d'un responsable d'un établissement de sa portée, s'il est autorisé à nommer et retirer les responsables, et le réintégrer, sauf si le propriétaire l'a retiré ; il ne touche jamais au propriétaire ni à un autre administrateur, dont il ne voit pas la fiche (« Page introuvable. »).
  - [CEQ48] Expert-comptable de la société : seul le propriétaire le déclare ; il gère les comptes de ses personnes, et le comptable déclaré crée et gère ceux de ses membres (décision de l'éditeur ; voir « Équipe et dossiers du cabinet », « Équipe de l'expert-comptable déclaré ») ; aucun administrateur ni responsable ne les voit ni ne les touche.
  - [CEQ56] « Tableau de bord : voir les graphiques », autorisation de la famille « commune » du référentiel : jamais précochée ; seul le propriétaire la coche, à un administrateur (dans l'espace de la société, sur sa portée, et dans le panneau de ses établissements) ou à un responsable (dans le panneau de son établissement), chaque geste inscrit au journal d'audit comme toute autorisation.
  - [CEQ57] « Charges : ajouter », autorisation de la famille « commune » : jamais précochée ; seul le propriétaire la coche, à un administrateur, qui voit et ajoute alors les charges de « Toute la société » et celles des établissements de sa portée où elle est cochée, ou à un responsable, qui voit et ajoute celles de son établissement, jamais à un vendeur ni à un observateur (la base le refuse).
    - [CEQ58] Ni l'un ni l'autre ne valide jamais une charge, et aucun compte de la société ne reçoit « Charges : voir, ajouter, saisir et valider », réservée au cabinet lié et à l'expert-comptable déclaré (voir « Charges et TVA »).
  - [CEQ59] « Charges : déposer mes notes de frais », autorisation d'établissement de la famille « commune » : cochée d'office dans le modèle du vendeur, que le propriétaire ou le responsable de l'établissement décoche à son gré ; le vendeur dépose ses notes de frais et ne voit que les siennes, sans TVA ni validation ; « Charges : ajouter » reste interdite au vendeur, et l'observateur n'a jamais de charges.
  - [CEQ60] « Articles fabriqués : créer et modifier », autorisation d'établissement de la famille « commune », présente dans tout établissement, hors celui d'un cabinet d'expertise comptable : créer, modifier, archiver et restaurer les articles fabriqués ou préparés par l'entreprise (voir « Clients, produits, fournisseurs ») ; le propriétaire et les responsables de l'établissement l'ont toujours ; jamais précochée pour les autres, à qui le propriétaire la coche, et un responsable aux vendeurs et observateurs de son établissement ; jamais à un compte d'un cabinet ni à un expert-comptable de la société chez un client.
  - [CEQ61] « Clients : exporter la liste », autorisation d'établissement de la famille « commune » : jamais précochée ; le propriétaire et les responsables de l'établissement l'ont toujours ; le bouton « Exporter » de la liste des clients suit cette garde (décision de Claude, option recommandée).
  - [CEQ62] « Livre de police : inscrire un rachat », autorisation d'établissement du référentiel, dans un établissement « Objets d'occasion » : jamais précochée, cochée par le propriétaire ou un administrateur de tous les établissements, jamais par un responsable ; ouvrir le livre de police d'un établissement, et saisir ou changer le récépissé de la préfecture et l'ancien livre papier, se font par le propriétaire et les administrateurs de tous les établissements, chaque saisie inscrite au journal d'audit, le responsable et les vendeurs de l'établissement les lisant sans les changer ; clore un livre de police reste au propriétaire.
  - [CEQ63] « Achats : saisir la TVA à la main », autorisation d'établissement de la famille « articles » du référentiel ; qui l'a d'office, et à qui elle ne se donne jamais : voir « Prix et TVA des achats » (décision de Claude).
  - [CEQ64] Finances, TVA de la société, « Échanges » et « Mon expert-comptable » s'ouvrent au propriétaire et à l'administrateur de tous les établissements, selon sa portée, jamais à un administrateur d'une sélection d'établissements (hors « Rémunérations », ci-dessous), à un responsable, à un vendeur ni à un observateur ; les autres comptes ne voient que la TVA déductible de leurs seules charges, et le chiffre clé de la TVA à payer d'un établissement ne se montre pas au responsable.
    - [CEQ65] Parmi les finances, « Rémunérations » et les pièces de paie ne s'ouvrent qu'au propriétaire et à l'administrateur qui a aussi l'autorisation « Paie » : celui de tous les établissements, parmi les finances ; celui d'une sélection, seule page des finances qu'il ouvre, pour les seuls établissements employeurs de sa portée (décision de Claude, option recommandée) ; « Charges » n'est pas au nombre de ces finances : elle s'ouvre à tout administrateur coché « Charges : ajouter », dans sa portée (ci-dessus) (décision de Claude, option recommandée) ; jamais au seul titre des finances ni de « Paie » (décision de Claude).
    - [CEQ66] Dans « Mon expert-comptable » et « Échanges », l'administrateur de tous les établissements lit ce que voit le propriétaire, hors la paie sans l'autorisation « Paie », et jamais le foyer fiscal d'un dirigeant ; seul le propriétaire accepte le lien, règle ses cases et ses partages, y met fin et donne l'accord de la société sur une CA3 (voir « Cabinets d'expertise comptable » et « Charges et TVA ») (décision de Claude, option recommandée).
  - [CEQ109] « Tenir la comptabilité », autorisation de société : jamais précochée, seul le propriétaire la coche, à un administrateur de tous les établissements, quand la société a « Comptabilité ». Il fait alors les gestes de CPT19 comme le propriétaire, et en reçoit les « À faire » ; dans les règles, « qui tient la comptabilité » et « le propriétaire qui tient la comptabilité » le comprennent. Restent au propriétaire et à l'expert-comptable : arrêter les comptes, clôturer l'exercice et produire le FEC ; au propriétaire seul : le choix de la tenue (décision de l'éditeur ; tous les établissements, FEC et tenue : décision de Claude).
    - [CEQ110] Elle est sans effet dans un exercice « Tenue par mon expert-comptable » ou « Tenue hors de PILIQI », et tombe quand il perd l'accès à tous les établissements ; un cabinet d'expertise comptable ne l'a pas (décision de Claude).
      - [CEQ67] « Mon expert-comptable » et « Échanges » sont les mêmes pages avec un cabinet lié, un expert-comptable déclaré ou sans comptable, ouvertes aux mêmes comptes.
      - [CEQ68] Dans l'un et l'autre, seul le propriétaire écrit au comptable, répond à ses demandes et aux questions du dossier, dépose et retire un dépôt ; l'administrateur de tous les établissements les lit sans écrire (« Seul le propriétaire répond aux demandes du cabinet. ») ; un échange « Paie » ne se lit que par le propriétaire et les comptes qui ont l'autorisation « Paie » (voir « Échanges entre le comptable et la société ») (décision de Claude).
    - [CEQ69] Répond à une question du comptable sur une pièce tout compte de la société qui voit cette pièce ; un compte ne voit que les questions des pièces qu'il voit.
  - [CEQ76] Changement de rôle : il garde le compte, son identifiant et son historique ; seuls son rôle et ses autorisations changent.
    - [CEQ77] Un vendeur devient responsable de son établissement ou administrateur ; un administrateur qui devient membre l'est dans l'établissement de son identifiant, choisi par le propriétaire la première fois parmi les établissements ouverts et définitif ensuite ; un compte d'expert-comptable de la société ne change jamais de rôle de société, et aucun compte ne devient expert-comptable de la société.
    - [CEQ78] Passages permis, et rien d'autre, la base refusant tout autre changement (décision de Claude, option recommandée) :
      - [CEQ79] par le propriétaire :
        - [CEQ80] vendeur ou observateur vers l'autre rôle, vers responsable de son établissement ou vers administrateur ;
        - [CEQ81] responsable vers vendeur ou observateur de son établissement, ou vers administrateur ;
        - [CEQ82] administrateur vers responsable, vendeur ou observateur de l'établissement de son identifiant ;
      - [CEQ83] par un responsable : vendeur vers observateur, et l'inverse, dans son établissement ;
      - [CEQ84] par un administrateur autorisé à nommer les responsables : vendeur ou observateur d'un établissement de sa portée vers responsable.
    - [CEQ85] Il s'inscrit au journal d'audit avec l'ancien et le nouveau rôle, la date et son auteur.
  - [CEQ86] Suspension et retrait : la suspension ou le retrait d'un compte ferme aussitôt toutes ses sessions, qui ne reviennent pas à sa réactivation ou à sa réintégration (la personne se reconnecte) ; un compte suspendu ou retiré par le propriétaire n'est réactivé ou réintégré que par le propriétaire, sa décision tenant même après une transmission de la propriété ; un compte qu'il a suspendu ne se retire de la société que par le propriétaire.
    - [CEQ87] Un compte retiré garde son rôle et son établissement ; le réintégrer suit les règles de la création de ce rôle.
    - [CEQ88] Personne ne modifie ses propres droits ni ceux du propriétaire.
  - [CEQ89] Une demande de création répétée après une réponse perdue ne crée jamais un second compte.
  - [CEQ90] Les comptes d'un établissement cédé ou fermé définitivement sont gardés.
  - [CEQ91] L'historique garde le nom de chaque personne tel qu'il était au moment de chaque opération.
  - [CEQ95] « Rôle et autorisations » et « Modifier la portée et les autorisations de société » envoient les cases lues à leur ouverture, la seconde aussi la portée lue (l'accès à tous les établissements et les établissements de la sélection) : si elles ont changé depuis (un autre onglet, une autre personne), l'enregistrement est refusé sans rien écrire ni défaire : « Ces autorisations ont changé depuis l'ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir leur état. »
  - [CEQ96] Gestes réservés au propriétaire : connecter la plateforme agréée, céder un établissement, consulter le journal d'audit, donner l'accord de la société sur une déclaration de TVA préparée par son comptable (voir « Charges et TVA ») et transmettre la propriété ; les gestes de la vérification : saisir le code du courrier, demander un nouveau courrier, déposer des pièces et, dans un cabinet, déclarer son inscription au tableau de l'Ordre.
    - [CEQ97] Déconnecter la plateforme agréée et reprendre son accord formel lui sont aussi réservés, mot de passe redemandé, avec le nom de la société retapé pour la déconnexion (voir « Facture électronique (SUPER PDP) ») (décision de Claude).
    - [CEQ98] Lui sont aussi réservés, avec la double authentification, l'enregistrement, le changement et le retrait des comptes de paiement des impôts de la société, le choix du compte et du montant de chaque télérèglement dans son accord sur une CA3, et la signature, dans « Mon expert-comptable », de la lettre de mission de son cabinet lié (voir « Déclaration de TVA », « Équipe et dossiers du cabinet ») (comptes de paiement : décision de Claude ; lettre de mission : décision de Claude, option recommandée).
    - [CEQ99] Lui sont aussi réservés, avec la double authentification, la connexion, la reconnexion et la coupure du compte Stripe de la société et de celui d'un établissement, dans « Intégrations » de l'espace de la société : ni un administrateur ni un responsable ne les font ; les liens de paiement se créent et se retirent par les comptes autorisés à encaisser dans l'établissement (voir « Intégrations et paiement en ligne ») (décision de Claude, option recommandée).
    - [CEQ100] Lui sont aussi réservés, avec la double authentification, la confirmation et le refus du compte bancaire d'un fournisseur saisi par un administrateur, que ce dernier enregistre ou change seulement s'il est coché « Gérer les fournisseurs de la société » (voir « Clients, produits, fournisseurs ») (décision de Claude, option recommandée).
    - [CEQ101] Lui sont aussi réservés, avec la double authentification, jamais depuis un poste reconnu : ajouter, changer ou retirer le moyen de paiement de l'abonnement, régler une facture de PILIQI due, changer les fonctions, les options, le nombre de factures ou le paiement (chaque mois ou à l'année), annuler un retrait à venir, résilier l'abonnement, annuler une résiliation à venir et le réactiver ; l'administrateur qui a accès à tous les établissements lit l'abonnement et les factures de PILIQI sans rien y faire (voir « Abonnements ») (décision de Claude, option recommandée).
  - [CEQ102] Transmission de la propriété : le propriétaire la transmet depuis l'espace de sa société, tant que son inscription n'est pas close, et en redonnant son mot de passe, à un administrateur actif (dans un cabinet d'expertise comptable, à un membre du cabinet actif, aux mêmes conditions), sans preuve de qualité de représentant, qui a choisi son propre mot de passe et renseigné lui-même son adresse e-mail, différente de l'adresse de connexion de tout propriétaire. La personne à qui la propriété est proposée peut la refuser : rien ne change, le propriétaire en est prévenu et la proposition tombe, notée refusée avec son instant.
    - [CEQ103] Dans une entreprise, elle attend que toutes les caisses personnelles du propriétaire soient fermées (une caisse vide se fermant d'elle-même : voir « Caisse et clôtures »). Dans toute société, cabinet compris, quand elle passe, le nouveau propriétaire vend d'office dans chaque établissement (dans un cabinet, y facture), sans rien cocher, et garde la caisse qu'il avait déjà ouverte ; elle s'inscrit au journal des événements de chaque établissement, avec le nom de l'ancien et du nouveau propriétaire, sans nommer aucun autre établissement. Elle verrouille d'abord la ligne de la société, avant toute autre écriture ; chaque vente (ticket ou facture), encaissement ou ouverture de caisse du compte du propriétaire relit d'abord, avant toute autre écriture, sous un verrou partagé de cette ligne posé par une fonction de la base faite pour cela (voir « Tables de la base », « Verrous »), qu'il en est encore le propriétaire, et les gestes des autres comptes ne prennent pas ce verrou ; ainsi aucun geste de l'ancien propriétaire ne passe après elle, chaque paire avec son test du groupe `concurrence` (caisse gardée : décision de Claude, option recommandée ; verrou et journal : décision de Claude).
    - [CEQ104] Un lien part à cette adresse, valable 24 heures ; la propriété ne passe que quand cet administrateur le suit, connecté à son compte, et confirme en redonnant son mot de passe, après avoir lu ce qui change pour lui et pour l'ancien propriétaire ; jusque-là rien ne change et le propriétaire peut annuler. Cette adresse devient alors son adresse de connexion.
    - [CEQ105] Personne ne devient propriétaire avec un mot de passe égal à son identifiant.
    - [CEQ106] « Transmettre la propriété » ne se montre que pour un administrateur actif. La demande se contrôle dans cet ordre, chaque refus avec son message : le propriétaire ; l'inscription non close ; un autre compte, administrateur de la société, actif ; aucun autre champ que le compte et le mot de passe ; le mot de passe redonné, saisi puis juste (« Le mot de passe est incorrect. ») ; le mot de passe choisi par l'administrateur ; son adresse e-mail renseignée, différente de l'adresse de connexion de tout propriétaire, des autres sociétés comprises, sans rien en dire (un seul message pour tous ces cas : « L'adresse e-mail de cet administrateur ne peut pas devenir une adresse de connexion : il doit en renseigner une autre. ») ; les caisses personnelles du propriétaire fermées.
    - [CEQ107] L'ancien propriétaire devient administrateur, avec toutes les autorisations d'établissement sauf celles de vente et toutes celles de la société (dans un cabinet, membre du cabinet, qui garde ses rôles, reçoit la consultation de chaque dossier où il n'en a aucun et, dans les établissements du cabinet, toutes les autorisations d'établissement sauf « Facturer »), garde son identifiant et ne se connecte plus qu'avec lui.
    - [CEQ108] Sans le propriétaire, la propriété ne passe à un autre compte que par le transfert forcé de l'éditeur, que le compte désigné accepte comme une transmission (voir « Administration de l'éditeur ») (décision de Claude).
