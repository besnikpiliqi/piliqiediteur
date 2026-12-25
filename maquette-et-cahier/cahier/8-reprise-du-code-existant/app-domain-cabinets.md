# Code existant : `app/Domain/Cabinets`

57 fichiers : 39 à garder, 16 à adapter, 2 à remplacer, 0 à retirer. Méthode, sorts et totaux : `0-index.md`.

| Fichier | Sort | Lot | Ce qui change |
| --- | --- | --- | --- |
| `app/Domain/Cabinets/Actions/AccepterLInvitationAction.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L48 : rien d'autre : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/AccepterLaDemandeDeLienAction.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (17 occurrences) · L48 : rien d'autre : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/AjouterUnExpertComptableAction.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/ChoisirLeMotDePasseDeLExpertComptableAction.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/ConfierDesClientsAction.php` | remplacer | L48 | remplacé par `app/Domain/Cabinets/Actions/ComposerLEquipeDuDossierAction.php` : le propriétaire donne à chaque membre un rôle sur un dossier (`cahier/2-base-de-donnees/equipes_dossier.md`), écran 219 « Équipe et droits » |
| `app/Domain/Cabinets/Actions/ConstaterLInscriptionALOrdreAction.php` | garder | L46 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/CorrigerLAdresseDeLExpertComptableAction.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/CreerCollaborateurAction.php` | adapter | L47 | crée un compte `membre_cabinet` (`cahier/2-base-de-donnees/users.md`) ; le membre choisit son mot de passe sur l'écran du propriétaire (« Cabinets d'expertise comptable ») |
| `app/Domain/Cabinets/Actions/DeclarerSonExpertComptableAction.php` | adapter | L50 | L01 : « magasin » → « établissement » · L50 : la déclaration n'ouvre plus aucun établissement au compte de l'expert-comptable (« Cabinets d'expertise comptable », « Le cabinet hors des établissements de son client » : aucun compte d'un cabinet ni de l'expert-comptable déclaré n'ouvre le panneau d'un établissement d'un client) : il a les huit cases et lit les pièces sur « Ventes et achats » de l'espace de la société (« Cabinets d'expertise comptable ») |
| `app/Domain/Cabinets/Actions/DesignerUnCabinetAction.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L48 : rien d'autre : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/InviterSonCabinetACreerSonEspaceAction.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/InviterUneEntrepriseAction.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/MettreFinAuLienAction.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (5 occurrences) · L70 : rien d'autre : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/RattacherUneDeclarationAction.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (20 occurrences) · L50 : rien d'autre : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/RefuserLInscriptionALOrdreAction.php` | garder | L46 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/RefuserLInvitationAction.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/RefuserLaDemandeDeLienAction.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/ReglerLesAutorisationsDuCabinetAction.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (16 occurrences) · L49 : rien d'autre : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/RepondreAUneDemandeDeLien.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/RetirerLInscriptionALOrdreAction.php` | garder | L46 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/RetirerLInvitationAction.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/RetirerLaDemandeDeLienAction.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Actions/VerifierLOrdreAction.php` | garder | L46 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Enums/EtatDuLien.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Enums/EtatInvitation.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Enums/MotifDeFinDuLien.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Enums/OrigineDuLien.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Enums/ResultatDInvitation.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Enums/VoieDeVerificationOrdre.php` | garder | L46 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Exceptions/CabinetNonVerifieException.php` | garder | L46 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Exceptions/InvitationInvalideException.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Exceptions/LienDeLExpertComptableInvalideException.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Jobs/PrevenirLesClientsDuCabinet.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Jobs/RattacherLesDeclarationsDuSiren.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Jobs/RattacherUneDeclaration.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Jobs/RendreCaduquesLesInvitationsDuSiren.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Listeners/RattacherLesDeclarationsDuCabinetValide.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Mail/CompteDExpertComptableFermeMail.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Mail/DemandeDeRattachementMail.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Mail/InvitationACreerUnEspaceMail.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Mail/InvitationDuCabinetMail.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Mail/LienDuMotDePasseDeLExpertComptableMail.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (1 occurrence) · L50 : rien d'autre : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Models/Cabinet.php` | garder | L46 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Models/ClientConfie.php` | remplacer | L48 | remplacé par `app/Domain/Cabinets/Models/EquipeDossier.php` : la ligne vise le dossier, lié ou au lien terminé, et porte le rôle de la personne sur ce dossier (`cahier/2-base-de-donnees/equipes_dossier.md` ; « Cabinets d'expertise comptable », équipe du cabinet) |
| `app/Domain/Cabinets/Models/CompteExpertComptable.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Models/InvitationCabinet.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Models/LienCabinet.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (38 occurrences) · L48 : rien d'autre : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Notifications/AvisDuCabinet.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Notifications/AvisDuCabinetEnFile.php` | garder | L48 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Services/AccesDesCabinets.php` | adapter | L49 | L01 : « magasin » → « établissement » · L49 : reste la seule porte de lecture d'un cabinet chez un client, filtrée par le lien, ses huit cases et ses établissements ouverts (`etablissements_cabinet`) ; ne mène plus jamais au panneau d'un établissement (« Cabinets d'expertise comptable », « Le cabinet hors des établissements de son client » : aucun compte d'un cabinet ni de l'expert-comptable déclaré n'ouvre le panneau d'un établissement d'un client) ; retire l'accès de l'expert-comptable déclaré aux établissements |
| `app/Domain/Cabinets/Services/EnvoiDesLiensDesCabinets.php` | adapter | L01 | L01 : retire la mention de l'ancien site de démonstration, remplacé par la maquette (décision de l'éditeur du 07/12/2026, « Démonstration : la maquette, réservée aux sociétés inscrites ») · L48 : rien d'autre : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Services/EnvoiDesLiensDesExpertsComptables.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Services/ExpertsComptablesDeclares.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (19 occurrences) · L50 : rien d'autre : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Services/RechercheDesCabinets.php` | garder | L50 | rien : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Services/TableauDeBordDesClients.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (30 occurrences) · L48 : rien d'autre : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Support/GardesDesCabinets.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (144 occurrences) · L49 : rien d'autre : il suit déjà la maquette et les règles |
| `app/Domain/Cabinets/Support/IdentiteDansLeJournal.php` | adapter | L01 | L01 : « magasin » → « établissement » dans les classes, les colonnes (`magasin_id` → `etablissement_id`), les textes et les commentaires (13 occurrences) · L51 : rien d'autre : il suit déjà la maquette et les règles |
