---
paths:
  - "app/Domain/Cabinets/**/DesignationDuCabinet*"
  - "app/Domain/Cabinets/**/AcceptationInvitation*"
  - "app/Domain/Cabinets/**/ExpertComptableDeclare*"
  - "app/Domain/Cabinets/**/CompteExpertComptable*"
  - "app/Domain/Cabinets/**/AutorisationCabinet*"
  - "app/Domain/Cabinets/**/PartageDossier*"
  - "app/Domain/Cabinets/**/FinDuLien*"
  - "app/Filament/Societe/**/CabinetComptable*"
  - "app/Filament/Societe/**/InvitationCabinet*"
  - "tests/**/CabinetComptable*"
  - "tests/**/InvitationCabinet*"
  - "tests/**/ExpertComptableDeclare*"
  - "database/migrations/*_create_autorisations_cabinet_table.php"
  - "database/migrations/*_create_etablissements_cabinet_table.php"
  - "database/migrations/*_create_liens_cabinet_table.php"
---

# Mon expert-comptable

« Mon expert-comptable » : la société désigne un cabinet ou déclare un expert-comptable, accepte une invitation, règle les cases, les établissements ouverts et les partages, choisit le nombre de membres d'un expert-comptable déclaré, signe la lettre de mission d'un cabinet lié et met fin au lien ; l'envoi de l'invitation et ses tables sont à cabinet/inviter-le-client.

## Boutons qui l’ouvrent

- « Mon expert-comptable » (entrée de menu) : Propriétaire : désigner un cabinet, accepter ou refuser son invitation, déclarer un expert-comptable et créer, suspendre, réactiver, retirer et réintégrer les comptes de ses personnes, régler les huit cases, les établissements et les partages, mettre fin au lien ; administrateur de tous les établissements en lecture seule
- « Invitation de votre cabinet (`/invitation-cabinet/{jeton}`) » (page hors menu) : Société invitée par un cabinet : le propriétaire accepte ou refuse le lien, ou crée sa société
- « Refuser l’invitation (carte de l’« À faire ») » (page hors menu) : Propriétaire

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Envoyer un nouveau lien | E13.2, N13.2 | Envoie un nouveau lien de 7 jours à la personne, pour qu’elle choisisse son mot de passe. | `users` | cabinets.md:86, cabinets.md:87 |
| Retirer | E13.2, N13.2 | Retire le compte d’une personne de l’expert-comptable déclaré. | `users` | cabinets.md:87, equipe-du-cabinet.md:84 |
| Suspendre | E13.2, N13.2 | Suspend le compte et efface son lien en cours. | `users` | cabinets.md:87, equipe-du-cabinet.md:84 |
| Réactiver | N13.2 | Réactive le compte suspendu. | `users` | cabinets.md:87 |
| Réintégrer | E13.2, N13.2 | Réintègre un compte retiré. | `users` | cabinets.md:87, equipe-du-cabinet.md:84 |
| Enregistrer | E13.2, E9.14, F13.19, N13.2, N9.1 | Ouvre la confirmation, qui enregistre les cases, les établissements et les partages. | `autorisations_cabinet`, `etablissements_cabinet`, `liens_cabinet`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `exercices`, `telechargements_documents` | cabinets.md:59, cabinets.md:60, cabinets.md:62, caisse-et-clotures.md:88, isolation-cabinets.md:72 |
| Mettre fin au lien | E13.2, E9.14, F13.19, N13.2, N9.1 | Met fin au lien ou à la déclaration : l’accès du comptable s’arrête aussitôt. | `liens_cabinet`, `dossiers_cabinet`, `relations_dossier`, `users`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | cabinets.md:68, cabinets.md:69, cabinets.md:95, caisse-et-clotures.md:88, comptabilite.md:17 |
| Désigner ce cabinet | E13.2 | Envoie au cabinet vérifié la demande de lien. | `invitations_cabinet` | cabinets.md:55 |
| Corriger et envoyer le lien | N13.2 | Corrige l’adresse du comptable et lui envoie un nouveau lien. | `users` | cabinets.md:87 |
| Envoyer le lien | N13.2 | Crée le compte de la personne ajoutée et lui envoie son lien. | `users` | cabinets.md:78, cabinets.md:86 |
| Réactiver Camille T. | N13.2 | Réactive le compte suspendu. | `users` | cabinets.md:87 |
| Réintégrer Yann G. | N13.2 | Réintègre le compte retiré. | `users` | cabinets.md:87, equipe-du-cabinet.md:84 |
| Retirer Jean P. | N13.2 | Retire le comptable, ce qui met fin à la déclaration s’il n’est pas remplacé. | `users`, `liens_cabinet`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer` | cabinets.md:88, caisse-et-clotures.md:88, comptabilite.md:17 |
| Suspendre Jean P. | N13.2 | Suspend le compte du comptable. | `users` | cabinets.md:87 |
| Refuser l’invitation | N13.5, N24.14 | Refuse l’invitation du cabinet. | `invitations_cabinet` | cabinets.md:47, cabinets.md:52 |
| Accepter l’invitation | N13.5 | Valide la société invitée, en fait la personne propriétaire et fait naître le lien avec « Votre comptable ». | `societes`, `etablissements`, `users`, `fonctions_societe`, `abonnements`, `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `periodes_activite`, `place_documents`, `sirets_etablissements`, `reglages_abonnement` | cabinets.md:47, cabinets.md:50, cabinets.md:52, caisse-et-clotures.md:88 |
| Confirmer | E13.1 | Confirme avec la double authentification les cases, les établissements et les partages. | `autorisations_cabinet`, `etablissements_cabinet`, `liens_cabinet`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `exercices`, `telechargements_documents` | cabinets.md:59, cabinets.md:62, caisse-et-clotures.md:88, isolation-cabinets.md:72 |
| Remplacer | E13.2, N13.2 | Nomme un autre comptable de la déclaration. | `users`, `liens_cabinet` | cabinets.md:88 |
| Déclarer | E13.2 | Déclare l’expert-comptable : il prend la place du cabinet lié ou déclaré. | `liens_cabinet`, `users`, `dossiers_cabinet`, `relations_dossier`, `invitations_cabinet`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements`, `exercices`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `fils_messages`, `telechargements_documents`, `honoraires_a_facturer`, `autorisations_cabinet`, `etablissements_cabinet` | cabinets.md:74, cabinets.md:77, caisse-et-clotures.md:88, comptabilite.md:17, cabinets.md:79 |
| Envoyer l’invitation | E13.2 | Invite par e-mail l’expert-comptable à créer son espace. | — | cabinets.md:73 |
| Ajouter « Votre comptable » et accepter | N24.14 | Ajoute la fonction et accepte la demande de rattachement d’un seul geste. | `fonctions_societe`, `invitations_cabinet`, `liens_cabinet`, `autorisations_cabinet`, `etablissements_cabinet`, `dossiers_cabinet`, `relations_dossier`, `enregistrements_fiscaux`, `tetes_registre_fiscal`, `traces_evenements` | cabinets.md:54, caisse-et-clotures.md:88 |
| Refuser la demande | N24.14 | Refuse la demande de rattachement du cabinet. | `invitations_cabinet` | cabinets.md:53 |
| Retirer Yann G. | N13.2 | Retire le compte d’une personne de l’expert-comptable déclaré. | `users` | cabinets.md:87, equipe-du-cabinet.md:84 |

### Sans effet

- Corriger l’adresse
- Ajouter une personne
- L’inviter à créer son espace
- Déclarer un autre expert-comptable
- Inscrire mon cabinet
- Se connecter
- Continuer
- Télécharger (PDF)
- Lire et signer
- Ajouter cette fonction
- Changer vos fonctions et vos options
- Télécharger

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| E13.2 | `images-module-1d/images-module-13-E13.2-ajouter-une-personne`, `images-module-1d/images-module-13-E13.2-cabinet-comptable-cabinet-lie-verifie`, `images-module-1d/images-module-13-E13.2-cabinet-comptable-expert-comptable-declare`, `images-module-1d/images-module-13-E13.2-declarer-un-autre-expert-comptable`, `images-module-1d/images-module-13-E13.2-designer-un-autre-cabinet`, `images-module-1d/images-module-13-E13.2-fin-du-lien`, `images-module-1d/images-module-13-E13.2-inviter-votre-expert-comptable` | Mon expert-comptable ; Votre expert-comptable déclaré : Cabinet Voisin ; Ce que voit votre expert-comptable ; Établissements que voit votre expert-comptable déclaré* ; Consulter ; Téléchargement des… |
| E9.14 | `images-module-1d/images-module-09-E9.14-liaison-et-partage-facture-electronique` | Mon expert-comptable ; Votre cabinet : Cabinet Exemple ; Établissements que voit votre cabinet* ; Consulter ; Téléchargement des documents par période ; Déclarer votre expert-comptable ; Désigner vot… |
| EM13.1 | `images-module-13/EM13.1-email-invitation-a-creer-l-espace-du-cabinet` |  |
| F13.19 | `images-module-13/F13.19-code-avant-enregistrer-et-fin-du-lien` | Mon expert-comptable ; Votre cabinet : Cabinet Exemple ; Établissements que voit votre cabinet* ; Consulter ; Téléchargement des documents par période ; Déclarer votre expert-comptable ; Désigner vot… |
| N13.2 | `images-module-13/N13.2-fenetre-corriger-adresse-personne-invitee-expert`, `images-module-13/N13.2-fenetre-corriger-adresse-personne-invitee-expert-apres`, `images-module-13/N13.2-nouveau-lien-envoye-personne-expert-comptable-de`, `images-module-13/N13.2-nouveau-lien-envoye-personne-expert-comptable-de-apres`, `images-module-13/N13.2-page-cabinet-comptable-apres-designation-autre-c`, `images-module-13/N13.2-reactivation-personne-expert-comptable-declare-c`, `images-module-13/N13.2-reactivation-personne-expert-comptable-declare-c-apres`, `images-module-13/N13.2-reintegration-personne-retiree-expert-comptable`, `images-module-13/N13.2-reintegration-personne-retiree-expert-comptable-apres`, `images-module-13/N13.2-retrait-personne-expert-comptable-declare-confir`, `images-module-13/N13.2-retrait-personne-expert-comptable-declare-confir-apres`, `images-module-13/N13.2-suspension-personne-expert-comptable-declare-con`, `images-module-13/N13.2-suspension-personne-expert-comptable-declare-con-apres` | Mon expert-comptable ; Votre expert-comptable déclaré : Cabinet Voisin ; Ce que voit votre expert-comptable ; Établissements que voit votre expert-comptable déclaré* ; Consulter ; Téléchargement des… |
| N13.5 | `images-module-13/N13.5-invitation-cabinet-refusee-client-confirmation`, `images-module-13/N13.5-invitation-du-cabinet`, `images-module-13/N13.5-invitation-du-cabinet-adresse-deja-utilisee`, `images-module-13/N13.5-invitation-du-cabinet-cabinet-suspendu`, `images-module-13/N13.5-invitation-du-cabinet-lien-plus-valable`, `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence`, `images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete` | Invitation refusée ; Cabinet Exemple vous invite sur PILIQI ; Votre entreprise ; Vos établissements, choisis par Cabinet Exemple ; Votre compte de propriétaire ; Voie courte ; Voie longue ; Vos fonct… |
| N17.7 | `images-module-1c/images-module-17-N17.7-lettre-de-mission-lecture-par-un-administrateur` | Mon expert-comptable ; Votre cabinet : Cabinet Exemple ; Votre lettre de mission ; Lettre de mission 2028 ; Qui fait quoi ; Le cabinet ; Vous |
| N24.14 | `images-module-24/N24.14-demande-de-rattachement-sans-votre-comptable`, `images-module-24/N24.14-designer-un-cabinet-sans-votre-comptable`, `images-module-24/N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne`, `images-module-24/N24.14-refuser-l-invitation-fenetre` | BOULANGERIE DES QUAIS ; Bonjour E. Collin ; À faire ; Mon expert-comptable ; Ce que vous partagez ; Ce que le cabinet peut faire ; Historique |
| N9.1 | `images-module-09-exemples/N9.1-cabinet-comptable-societe-vu-proprietaire` | Mon expert-comptable ; Votre cabinet : Cabinet Exemple ; Établissements que voit votre cabinet* ; Consulter ; Téléchargement des documents par période ; Déclarer votre expert-comptable ; Désigner vot… |
| WC11 | `images-module-1d/images-module-24-WC11-avis-du-depart-chez-le-client` | MOBILE EXPRESS ; Bonjour S. Haddad ; À faire |

## Boutons qui ouvrent

- « Afficher le mot de passe » (N13.5)
- « i » (N13.5)

## Mène à

- `acces/connexion` : « Me connecter », « Se connecter »
- `acces/inscription` : « Inscrire mon cabinet »
- `cabinet/mission` : « Lire la lettre »
- `site-public/aide-et-contact` : « Aide »
- `site-public/conditions-generales` : « Conditions générales d’utilisation »
- `site-public/mentions-legales` : « Mentions légales »
- `site-public/politique-de-confidentialite` : « Politique de confidentialité »
- `societe/abonnement` : « Lire les conditions de l’abonnement »
- `societe/fonctions-et-options` : « Ajouter cette fonction », « Changer vos fonctions et vos options »
- `societe/tableau-de-bord` : « Annuler », « Fermer », « Refuser l’invitation »
- `societe/verification` : « Accepter l’invitation »

## Tables

- `autorisations_cabinet` : une ligne par case ou par partage que la société accorde à son comptable, cabinet lié ou expert-comptable déclaré ; décocher supprime la ligne.
- `etablissements_cabinet` : une ligne par établissement que la société ouvre à son comptable, quand elle n'ouvre pas tous les établissements, présents et futurs.
- `liens_cabinet` : le lien d'une société avec son cabinet, ou sa déclaration d'un expert-comptable sans cabinet dans PILIQI ; au rattachement, la même ligne passe de la déclaration au lien.

## Lot

- L48, L49, L50, L52

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/cabinets-et-liens`, `commun/cabinet-hors-des-etablissements`, `commun/double-authentification`, `commun/verification-par-courrier`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

<!-- RÈGLES -->
cabinets.md:15
cabinets.md:16
comptes-et-equipe.md:30
