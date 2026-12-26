<?php

namespace App\Domain\Tenancy\Enums;

use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Actions\ModifierLesParametresDuMagasinAction;
use App\Domain\Tenancy\Models\Societe;
use Filament\Support\Contracts\HasLabel;

/**
 * Les actions qui s'inscrivent au journal d'audit d'une société (voir
 * JournalAudit), chacune dans sa catégorie (voir categorie()) et avec les
 * seuls champs qu'elle retient (voir champsAudites()) : jamais un mot de
 * passe, un jeton, un secret ni un code.
 */
enum ActionAuditee: string implements HasLabel
{
    case SocieteInscrite = 'societe_inscrite';
    case IdentiteModifiee = 'identite_modifiee';
    case ParametresFiscauxModifies = 'parametres_fiscaux_modifies';
    case VerificationEnregistree = 'verification_enregistree';
    case PieceDeposee = 'piece_deposee';
    case PieceEffacee = 'piece_effacee';
    case PiecesConsultees = 'pieces_consultees';
    case PieceDeVerificationRefusee = 'piece_de_verification_refusee';
    case PieceDeVerificationBloquee = 'piece_de_verification_bloquee';
    case CodeEnvoye = 'code_envoye';
    case CodeSaisi = 'code_saisi';
    case CodeAnnule = 'code_annule';
    case SocieteValidee = 'societe_validee';
    case InscriptionClose = 'inscription_close';
    case SocieteRevoquee = 'societe_revoquee';
    case SirenExamine = 'siren_examine';
    case SirenCorrige = 'siren_corrige';
    case ActiviteDuCabinetControlee = 'activite_du_cabinet_controlee';
    case OrdreDemande = 'ordre_demande';
    case OrdreVerifie = 'ordre_verifie';
    case OrdreRefuse = 'ordre_refuse';
    case OrdreRetire = 'ordre_retire';
    case OrdreARefaire = 'ordre_a_refaire';
    case MagasinCree = 'magasin_cree';
    case MagasinModifie = 'magasin_modifie';
    case ParametresDuMagasinModifies = 'parametres_du_magasin_modifies';
    case SiretChange = 'siret_change';
    case MagasinFerme = 'magasin_ferme';
    case MagasinCede = 'magasin_cede';
    case MagasinRouvert = 'magasin_rouvert';
    case TerritoireCorrige = 'territoire_corrige';
    case SiretLibere = 'siret_libere';
    case CessionAnnulee = 'cession_annulee';
    case TicketZNonSigneRetire = 'ticket_z_non_signe_retire';
    case FinExerciceChangee = 'fin_exercice_changee';
    case EtablissementPrincipalChoisi = 'etablissement_principal_choisi';
    case MembreCree = 'membre_cree';
    case AdministrateurCree = 'administrateur_cree';
    case AdministrateurModifie = 'administrateur_modifie';
    case RoleDeSocieteChange = 'role_de_societe_change';
    case CollaborateurCree = 'collaborateur_cree';
    case ClientsConfiesModifies = 'clients_confies_modifies';
    case InvitationEnvoyee = 'invitation_envoyee';
    case InvitationRetiree = 'invitation_retiree';
    case InvitationAcceptee = 'invitation_acceptee';
    case InvitationRefusee = 'invitation_refusee';
    case InvitationCaduque = 'invitation_caduque';
    case LienDemande = 'lien_demande';
    case LienRefuse = 'lien_refuse';
    case DemandeDeLienRetiree = 'demande_de_lien_retiree';
    case DemandeDeLienExpiree = 'demande_de_lien_expiree';
    case LienActive = 'lien_active';
    case LienTermine = 'lien_termine';
    case AutorisationsDuCabinetModifiees = 'autorisations_du_cabinet_modifiees';
    case ExpertComptableDeclare = 'expert_comptable_declare';
    case ExpertComptableCree = 'expert_comptable_cree';
    case ExpertComptableRattache = 'expert_comptable_rattache';
    case AdresseDExpertComptableChangee = 'adresse_d_expert_comptable_changee';
    case EspaceCabinetSuggere = 'espace_cabinet_suggere';
    case DroitsModifies = 'droits_modifies';
    case ResponsableNomme = 'responsable_nomme';
    case ResponsableRetire = 'responsable_retire';
    case NominationAnnulee = 'nomination_annulee';
    case CompteSuspendu = 'compte_suspendu';
    case CompteReactive = 'compte_reactive';
    case CompteRetire = 'compte_retire';
    case CompteReintegre = 'compte_reintegre';
    case AccesRedonne = 'acces_redonne';
    case PremiereConnexion = 'premiere_connexion';
    case ConnexionDepuisLeBandeau = 'connexion_depuis_le_bandeau';
    case IdentifiantConsulte = 'identifiant_consulte';
    case TransmissionDemandee = 'transmission_demandee';
    case TransmissionAnnulee = 'transmission_annulee';
    case DemonstrationCreee = 'demonstration_creee';
    case DemonstrationOuverteParLeBouton = 'demonstration_ouverte_par_le_bouton';
    case LienDeDemonstrationRenouvele = 'lien_de_demonstration_renouvele';
    case DemonstrationRecommencee = 'demonstration_recommencee';
    case DemonstrationTerminee = 'demonstration_terminee';
    case ProprieteTransferee = 'propriete_transferee';
    case ProprieteReprise = 'propriete_reprise';
    case AdresseDeConnexionChangee = 'adresse_de_connexion_changee';
    case AdresseDeConnexionRetiree = 'adresse_de_connexion_retiree';
    case VenteSansStock = 'vente_sans_stock';
    case FactureAchatValidee = 'facture_achat_validee';
    case FactureAchatModifiee = 'facture_achat_modifiee';
    case EcartsDuFournisseurConfirmes = 'ecarts_du_fournisseur_confirmes';
    case TvaAVerifierPosee = 'tva_a_verifier_posee';
    case TvaAVerifierLevee = 'tva_a_verifier_levee';
    case AvoirFournisseurEmis = 'avoir_fournisseur_emis';
    case PieceDuFournisseurJointe = 'piece_du_fournisseur_jointe';
    case PieceDuFournisseurRetiree = 'piece_du_fournisseur_retiree';
    case PieceDuFournisseurRefusee = 'piece_du_fournisseur_refusee';
    case PieceDuFournisseurBloquee = 'piece_du_fournisseur_bloquee';
    case PieceDuFournisseurManquantePosee = 'piece_du_fournisseur_manquante_posee';
    case PieceDuFournisseurManquanteLevee = 'piece_du_fournisseur_manquante_levee';
    case DocumentsTelecharges = 'documents_telecharges';
    case InventaireOuvertureValide = 'inventaire_ouverture_valide';
    case FournisseurCree = 'fournisseur_cree';
    case FournisseurModifie = 'fournisseur_modifie';
    case FournisseurArchive = 'fournisseur_archive';
    case FournisseurRestaure = 'fournisseur_restaure';
    case AvoirDeRegularisationEmis = 'avoir_de_regularisation_emis';
    case FactureRectificativeEmise = 'facture_rectificative_emise';
    case ExonerationNonProuveeRegularisee = 'exoneration_non_prouvee_regularisee';
    case DevisAccepteEnLigne = 'devis_accepte_en_ligne';
    case DevisRefuseEnLigne = 'devis_refuse_en_ligne';
    case LienDuDevisRetire = 'lien_du_devis_retire';
    case VisaDeDetaxeNote = 'visa_de_detaxe_note';
    case NominationGardee = 'nomination_gardee';
    case EcartSireneVerifie = 'ecart_sirene_verifie';
    case ChargeDeposee = 'charge_deposee';
    case ChargeSaisie = 'charge_saisie';
    case ChargeValidee = 'charge_validee';
    case ChargeRenvoyee = 'charge_renvoyee';
    case ChargeCorrigee = 'charge_corrigee';
    case ChargeSupprimee = 'charge_supprimee';
    case PieceDeChargeDeposee = 'piece_de_charge_deposee';
    case PieceDeChargeRefusee = 'piece_de_charge_refusee';
    case PieceDeChargeBloquee = 'piece_de_charge_bloquee';
    case TypeDeChargeAjoute = 'type_de_charge_ajoute';
    case TypeDeChargeArchive = 'type_de_charge_archive';
    case TypeDeChargeRestaure = 'type_de_charge_restaure';
    case TypeDeChargeSupprime = 'type_de_charge_supprime';
    case TypesDeChargeHabituelsChoisis = 'types_de_charge_habituels_choisis';
    case EtatDesChargesTelecharge = 'etat_des_charges_telecharge';
    case SeuilDuTrimestrielVerifie = 'seuil_du_trimestriel_verifie';
    case CreditDeTvaDeclare = 'credit_de_tva_declare';
    case CreditDeTvaModifie = 'credit_de_tva_modifie';
    case CreditDeTvaConfirme = 'credit_de_tva_confirme';
    case CreditDeTvaCorrige = 'credit_de_tva_corrige';

    /**
     * Les mots qui, dans un nom de champ (entre ses traits de soulignement,
     * voir JournalAudit), désignent ce qui ne s'inscrit jamais au journal :
     * un mot de passe, un jeton, un secret, un code de confirmation.
     */
    public const CHAMPS_INTERDITS = ['password', 'mot_de_passe', 'remember_token', 'jeton', 'token', 'secret', 'code_confirmation'];

    public function getLabel(): string
    {
        return match ($this) {
            self::SocieteInscrite => 'Société inscrite',
            self::IdentiteModifiee => 'Identité de la société modifiée',
            self::ParametresFiscauxModifies => 'Paramètres fiscaux modifiés',
            self::VerificationEnregistree => 'Vérification enregistrée',
            self::PieceDeposee => 'Pièce déposée pour l\'éditeur',
            self::PieceEffacee => 'Pièce effacée',
            self::PiecesConsultees => 'Pièces consultées par l\'éditeur',
            self::PieceDeVerificationRefusee => 'Pièce pour l\'éditeur refusée par ses contrôles',
            self::PieceDeVerificationBloquee => 'Pièce pour l\'éditeur bloquée par l\'antivirus',
            self::CodeEnvoye => 'Code de confirmation envoyé',
            self::CodeSaisi => 'Code de confirmation saisi',
            self::CodeAnnule => 'Code de confirmation annulé',
            self::SocieteValidee => 'Société validée',
            self::InscriptionClose => 'Inscription close',
            self::SocieteRevoquee => 'Société révoquée par l\'éditeur',
            self::SirenExamine => 'SIREN examiné par l\'éditeur',
            self::SirenCorrige => 'SIREN corrigé par l\'éditeur',
            self::ActiviteDuCabinetControlee => 'Code d\'activité du cabinet contrôlé',
            self::OrdreDemande => 'Vérification de l\'inscription à l\'Ordre demandée',
            self::OrdreVerifie => 'Inscription à l\'Ordre vérifiée',
            self::OrdreRefuse => 'Inscription à l\'Ordre refusée',
            self::OrdreRetire => 'Radiation de l\'Ordre constatée par l\'éditeur',
            self::OrdreARefaire => 'Inscription à l\'Ordre à vérifier de nouveau',
            self::MagasinCree => 'Magasin créé',
            self::MagasinModifie => 'Magasin modifié',
            self::ParametresDuMagasinModifies => 'Paramètres du magasin modifiés',
            self::SiretChange => 'SIRET du magasin changé',
            self::MagasinFerme => 'Magasin fermé',
            self::MagasinCede => 'Magasin cédé après sa fermeture',
            self::MagasinRouvert => 'Magasin rouvert',
            self::TerritoireCorrige => 'Territoire du magasin corrigé par l\'éditeur',
            self::SiretLibere => 'SIRET du magasin libéré par l\'éditeur',
            self::CessionAnnulee => 'Cession du magasin annulée par l\'éditeur',
            self::TicketZNonSigneRetire => 'Ticket Z non signé retiré par l\'éditeur',
            self::FinExerciceChangee => 'Date de clôture de l\'exercice changée par l\'éditeur',
            self::EtablissementPrincipalChoisi => 'Établissement principal indiqué',
            self::MembreCree => 'Compte créé',
            self::AdministrateurCree => 'Administrateur créé',
            self::AdministrateurModifie => 'Administrateur modifié',
            self::RoleDeSocieteChange => 'Rôle de société changé',
            self::CollaborateurCree => 'Collaborateur du cabinet créé',
            self::ClientsConfiesModifies => 'Clients confiés à un collaborateur modifiés',
            self::InvitationEnvoyee => 'Invitation d\'un client envoyée',
            self::InvitationRetiree => 'Invitation d\'un client retirée',
            self::InvitationAcceptee => 'Invitation du cabinet acceptée',
            self::InvitationRefusee => 'Invitation du cabinet refusée',
            self::InvitationCaduque => 'Invitation du cabinet devenue caduque',
            self::LienDemande => 'Rattachement à un cabinet demandé',
            self::LienRefuse => 'Rattachement à un cabinet refusé',
            self::DemandeDeLienRetiree => 'Demande de rattachement retirée',
            self::DemandeDeLienExpiree => 'Demande de rattachement expirée',
            self::LienActive => 'Lien avec un cabinet actif',
            self::LienTermine => 'Lien avec un cabinet terminé',
            self::AutorisationsDuCabinetModifiees => 'Autorisations du cabinet modifiées',
            self::ExpertComptableDeclare => 'Expert-comptable déclaré par le SIREN de son cabinet',
            self::ExpertComptableCree => 'Compte d\'expert-comptable de la société créé',
            self::ExpertComptableRattache => 'Expert-comptable rattaché à son cabinet : comptes de la société fermés',
            self::AdresseDExpertComptableChangee => 'Adresse d\'un expert-comptable de la société changée',
            self::EspaceCabinetSuggere => 'Expert-comptable invité à créer l\'espace de son cabinet',
            self::DroitsModifies => 'Droits modifiés',
            self::ResponsableNomme => 'Responsable nommé',
            self::ResponsableRetire => 'Responsable retiré',
            self::NominationAnnulee => 'Nomination d\'un responsable annulée',
            self::CompteSuspendu => 'Compte suspendu',
            self::CompteReactive => 'Compte réactivé',
            self::CompteRetire => 'Compte retiré de la société',
            self::CompteReintegre => 'Compte réintégré',
            self::AccesRedonne => 'Accès redonné',
            self::PremiereConnexion => 'Première connexion',
            self::ConnexionDepuisLeBandeau => 'Connexion depuis le bandeau de la démonstration',
            self::IdentifiantConsulte => 'Identifiant affiché à un administrateur',
            self::TransmissionDemandee => 'Transmission de la propriété demandée',
            self::TransmissionAnnulee => 'Transmission de la propriété annulée',
            self::DemonstrationCreee => 'Démonstration créée',
            self::DemonstrationOuverteParLeBouton => 'Démonstration ouverte depuis le compte',
            self::LienDeDemonstrationRenouvele => 'Lien de la démonstration renouvelé',
            self::DemonstrationRecommencee => 'Démonstration remise à zéro',
            self::DemonstrationTerminee => 'Démonstration terminée',
            self::ProprieteTransferee => 'Propriété transférée',
            self::ProprieteReprise => 'Propriété reprise par le code du courrier',
            self::AdresseDeConnexionChangee => 'Adresse de connexion changée',
            self::AdresseDeConnexionRetiree => 'Adresse de connexion retirée à la clôture de l\'inscription',
            self::VenteSansStock => 'Vente au-delà du stock',
            self::FactureAchatValidee => 'Facture d\'achat validée',
            self::FactureAchatModifiee => 'Facture d\'achat validée corrigée',
            self::EcartsDuFournisseurConfirmes => 'Écart avec le document du fournisseur confirmé',
            self::TvaAVerifierPosee => 'Marque « TVA à vérifier » posée',
            self::TvaAVerifierLevee => 'Marque « TVA à vérifier » levée',
            self::AvoirFournisseurEmis => 'Avoir fournisseur émis',
            self::PieceDuFournisseurJointe => 'Pièce du fournisseur jointe',
            self::PieceDuFournisseurRetiree => 'Pièce du fournisseur retirée',
            self::PieceDuFournisseurRefusee => 'Pièce du fournisseur refusée par ses contrôles',
            self::PieceDuFournisseurBloquee => 'Pièce du fournisseur bloquée par l\'antivirus',
            self::PieceDuFournisseurManquantePosee => 'Marque « pièce du fournisseur manquante » posée',
            self::PieceDuFournisseurManquanteLevee => 'Marque « pièce du fournisseur manquante » levée',
            self::DocumentsTelecharges => 'Documents téléchargés par période',
            self::InventaireOuvertureValide => 'Inventaire d\'ouverture validé',
            self::FournisseurCree => 'Fournisseur créé',
            self::FournisseurModifie => 'Fournisseur modifié',
            self::FournisseurArchive => 'Fournisseur archivé',
            self::FournisseurRestaure => 'Fournisseur restauré',
            self::AvoirDeRegularisationEmis => 'Avoir de régularisation émis après la correction du SIREN',
            self::FactureRectificativeEmise => 'Facture rectificative émise après la correction du SIREN',
            self::ExonerationNonProuveeRegularisee => 'Exonération non prouvée régularisée à la TVA française',
            self::DevisAccepteEnLigne => 'Devis accepté en ligne par le client',
            self::DevisRefuseEnLigne => 'Devis refusé en ligne par le client',
            self::LienDuDevisRetire => 'Lien de réponse d\'un devis retiré',
            self::VisaDeDetaxeNote => 'Visa d\'un bordereau de détaxe noté',
            self::NominationGardee => 'Nomination d\'un responsable gardée par le propriétaire',
            self::EcartSireneVerifie => 'Écart relevé au répertoire Sirene vérifié',
            self::ChargeDeposee => 'Charge déposée',
            self::ChargeSaisie => 'Chiffres d\'une charge écrits',
            self::ChargeValidee => 'Charge validée',
            self::ChargeRenvoyee => 'Charge renvoyée au client',
            self::ChargeCorrigee => 'Charge validée corrigée',
            self::ChargeSupprimee => 'Charge supprimée',
            self::PieceDeChargeDeposee => 'Pièce d\'une charge déposée',
            self::PieceDeChargeRefusee => 'Pièce d\'une charge refusée par ses contrôles',
            self::PieceDeChargeBloquee => 'Pièce d\'une charge bloquée par l\'antivirus',
            self::TypeDeChargeAjoute => 'Type de charge ajouté',
            self::TypeDeChargeArchive => 'Type de charge archivé',
            self::TypeDeChargeRestaure => 'Type de charge restauré',
            self::TypeDeChargeSupprime => 'Type de charge supprimé',
            self::TypesDeChargeHabituelsChoisis => 'Types de charge habituels choisis',
            self::EtatDesChargesTelecharge => 'État des charges téléchargé',
            self::SeuilDuTrimestrielVerifie => 'Régime de TVA vérifié après le dépassement du seuil du trimestriel',
            self::CreditDeTvaDeclare => 'Crédit de TVA d\'une déclaration indiqué',
            self::CreditDeTvaModifie => 'Crédit de TVA d\'une déclaration modifié par le propriétaire',
            self::CreditDeTvaConfirme => 'Crédit de TVA d\'une déclaration vérifié par le comptable',
            self::CreditDeTvaCorrige => 'Crédit de TVA d\'une déclaration corrigé par le comptable',
        };
    }

    public function categorie(): CategorieAudit
    {
        return match ($this) {
            self::VerificationEnregistree, self::PieceDeposee, self::PieceEffacee, self::PiecesConsultees, self::PieceDeVerificationRefusee, self::PieceDeVerificationBloquee,
            self::CodeEnvoye, self::CodeSaisi, self::CodeAnnule, self::SocieteValidee, self::InscriptionClose,
            self::ActiviteDuCabinetControlee, self::OrdreDemande, self::OrdreVerifie, self::OrdreRefuse, self::OrdreRetire,
            self::OrdreARefaire, self::EcartSireneVerifie => CategorieAudit::Verification,
            self::MembreCree, self::AdministrateurCree, self::AdministrateurModifie, self::RoleDeSocieteChange, self::CollaborateurCree, self::DroitsModifies,
            self::ResponsableNomme, self::ResponsableRetire, self::NominationAnnulee, self::NominationGardee, self::CompteSuspendu, self::CompteReactive, self::CompteRetire,
            self::CompteReintegre, self::AccesRedonne, self::PremiereConnexion, self::ConnexionDepuisLeBandeau, self::IdentifiantConsulte, self::TransmissionDemandee,
            self::TransmissionAnnulee, self::ProprieteTransferee, self::ProprieteReprise, self::AdresseDeConnexionChangee,
            self::AdresseDeConnexionRetiree, self::ClientsConfiesModifies, self::InvitationEnvoyee, self::InvitationRetiree,
            self::InvitationAcceptee, self::InvitationRefusee, self::InvitationCaduque, self::LienDemande, self::LienRefuse,
            self::DemandeDeLienRetiree, self::DemandeDeLienExpiree, self::LienActive, self::LienTermine,
            self::AutorisationsDuCabinetModifiees, self::ExpertComptableDeclare, self::ExpertComptableCree, self::ExpertComptableRattache,
            self::AdresseDExpertComptableChangee, self::DemonstrationCreee, self::DemonstrationOuverteParLeBouton, self::LienDeDemonstrationRenouvele,
            self::DemonstrationRecommencee, self::DemonstrationTerminee => CategorieAudit::Acces,
            default => CategorieAudit::Operations,
        };
    }

    /**
     * Les seuls champs que l'action retient dans ses anciennes et nouvelles
     * valeurs. Le code court d'un magasin (voir CodeMagasin), qui n'a rien
     * de secret, s'y écrit « code_magasin ».
     *
     * @return list<string>
     */
    public function champsAudites(): array
    {
        return match ($this) {
            // Le type d'activité choisi, et le code d'activité lu au
            // répertoire Sirene à la confirmation avec sa nomenclature,
            // enregistrés nulle part ailleurs sur la société (sauf, pour un
            // cabinet d'expertise comptable, sur sa ligne de vérification,
            // voir Cabinet) ; son origine : « inscription », la société
            // s'inscrit elle-même.
            self::SocieteInscrite => ['siren', 'type_activite', 'code_activite', 'nomenclature_activite', 'raison_sociale', 'forme_juridique', 'proprietaire', 'origine'],
            self::IdentiteModifiee => Societe::CHAMPS_DE_L_IDENTITE,
            self::ParametresFiscauxModifies => ['regime_tva', 'option_debits_tva', 'mois_fin_exercice', 'membre_assujetti_unique'],
            self::VerificationEnregistree => ['type', 'resultat', 'fournisseur', 'siret'],
            // Le type de la pièce, son nom réécrit et l'empreinte du fichier
            // conservé ; le nom tel que reçu, l'empreinte et la taille du
            // fichier reçu (une photo se réenregistre, voir
            // ControleDesFichiers), jamais son contenu.
            self::PieceDeposee => ['type_piece', 'nom', 'empreinte', 'nom_recu', 'empreinte_recue', 'taille_recue'],
            // Un fichier refusé pour une raison de sécurité (voir
            // RaisonDuRefus::estDeSecurite()) : sa raison, ce qu'un PDF
            // contient ou la menace trouvée, le nom tel que reçu, l'empreinte
            // et la taille du fichier reçu, jamais son contenu.
            self::PieceDeVerificationRefusee => ['type_piece', 'raison', 'detail', 'nom_recu', 'empreinte_recue', 'taille_recue'],
            // Une pièce que l'antivirus reconnaît comme une menace à sa
            // consultation par l'éditeur : gardée, plus jamais servie.
            self::PieceDeVerificationBloquee => ['type_piece', 'nom', 'empreinte', 'menace'],
            self::PieceEffacee => ['type_piece', 'motif'],
            self::PiecesConsultees => ['pieces'],
            self::CodeEnvoye => ['motif', 'source_adresse', 'reference_envoi'],
            self::CodeSaisi => ['motif', 'resultat', 'tentatives'],
            self::CodeAnnule => ['motif', 'raison'],
            // La preuve qui valide la société (voir PreuveDeValidation), le
            // propriétaire qui l'a donnée, les SIRET de ses magasins mis en
            // activité et, pour une invitation acceptée, le cabinet qui l'a
            // envoyée (son identifiant, son SIREN et sa dénomination).
            self::SocieteValidee => ['preuve', 'proprietaire', 'sirets', 'cabinet'],
            self::InscriptionClose => ['motif'],
            // Le statut de la société avant et après sa révocation par la
            // procédure de l'éditeur, et les SIRET de ses magasins libérés
            // au registre des SIRET réservés (voir RevoquerSocieteAction).
            self::SocieteRevoquee => ['statut', 'sirets_liberes'],
            // Le SIREN de l'entité correcte, la décision motivée de l'examen
            // (voir DecisionExamenSiren) et le résumé des documents émis
            // concernés, quel que soit leur nombre : l'instant avant lequel
            // ils ont été émis, leur nombre, leur premier et leur dernier
            // numéro par magasin et par type, et l'empreinte de leur liste
            // (voir ExaminerSirenAction).
            self::SirenExamine => ['siren_correct', 'decision', 'documents_emis_avant', 'documents', 'empreinte_des_documents'],
            // Le SIREN, le n° de TVA et le SIRET de chaque magasin qui en
            // change, par son code, avant et après la correction (voir
            // CorrigerSirenAction).
            self::SirenCorrige => ['siren', 'numero_tva', 'sirets'],
            // Le code d'activité d'un cabinet lu au répertoire Sirene, sa
            // nomenclature, et le résultat : « concluant » (69.20Z en NAF
            // rév. 2), « a_controler » (code absent ou d'une autre
            // nomenclature, contrôlé ensuite par l'éditeur),
            // « autre_activite » (un autre code en NAF rév. 2, lu après la
            // correction de son SIREN, qui ne se contrôle pas) ou
            // « controle_par_l_editeur » (voir Cabinet).
            self::ActiviteDuCabinetControlee => ['code_activite', 'nomenclature', 'resultat'],
            // Le n° d'inscription au tableau de l'Ordre et le conseil
            // régional déclarés, la voie de la vérification (voir
            // VoieDeVerificationOrdre), ou le motif d'un refus.
            self::OrdreDemande => ['numero_ordre', 'conseil_regional'],
            self::OrdreVerifie => ['voie', 'numero_ordre', 'conseil_regional'],
            // Le motif d'un refus, de la radiation constatée par l'éditeur
            // (voir RetirerLInscriptionALOrdreAction), ou de la vérification
            // remise à faire par la correction du SIREN (voir
            // CorrigerSirenAction).
            self::OrdreRefuse, self::OrdreRetire, self::OrdreARefaire => ['motif'],
            self::MagasinCree, self::MagasinModifie => ['nom', 'code_magasin', 'siret', 'adresse', 'complement_adresse', 'code_postal', 'ville', 'pays', 'territoire', 'etablissement_verifie'],
            // Ce qu'une page de paramètres du magasin a corrigé (voir
            // ModifierLesParametresDuMagasinAction).
            self::ParametresDuMagasinModifies => ModifierLesParametresDuMagasinAction::tousLesParametres(),
            self::SiretChange => ['siret', 'adresse', 'complement_adresse', 'code_postal', 'ville', 'territoire', 'etablissement_verifie'],
            // Pour une cession, l'indication d'établissement principal
            // retirée, s'il la portait, la valeur hors taxe du stock sorti
            // au coût moyen, le nombre de produits sortis et ceux restés en
            // stock négatif, sans mouvement (voir FermerMagasinAction) ; la
            // cession d'un magasin déjà fermé change son seul motif de
            // fermeture, de l'ancien à la cession.
            self::MagasinFerme => ['statut', 'motif', 'est_etablissement_principal', 'valeur_stock_sorti_ht', 'produits_sortis', 'produits_en_stock_negatif'],
            self::MagasinCede => ['motif', 'est_etablissement_principal', 'valeur_stock_sorti_ht', 'produits_sortis', 'produits_en_stock_negatif'],
            self::MagasinRouvert => ['statut', 'territoire', 'etablissement_verifie'],
            // Le territoire mal lu au répertoire Sirene, avant et après sa
            // correction par la procédure de l'éditeur (voir
            // CorrigerLeTerritoireAction).
            self::TerritoireCorrige => ['territoire'],
            // Le SIRET libéré d'un magasin, le motif de sa libération et,
            // pour un territoire mal lu, le territoire du magasin, qui ne
            // change pas, et celui où le répertoire Sirene situe son
            // établissement (voir LibererLeSiretAction et
            // LibererUnSiretSaisiParErreurAction).
            self::SiretLibere => ['siret', 'motif', 'territoire', 'territoire_lu'],
            // Le motif de fermeture du magasin avant et après l'annulation
            // de sa cession par la procédure de l'éditeur, le nombre de
            // produits rentrés en stock et la valeur hors taxe de ce stock,
            // au coût de leur sortie (voir AnnulerCessionAction).
            self::CessionAnnulee => ['motif', 'produits_rentres', 'valeur_stock_rentre_ht'],
            // Le ticket Z que rien ne signait, retiré par la procédure de
            // l'éditeur : son numéro, sa journée et les documents qu'on y
            // avait rattachés, détachés avant son retrait (voir
            // RetirerUnTicketZNonSigneAction).
            self::TicketZNonSigneRetire => ['numero', 'journee', 'documents_detaches'],
            // Le mois de fin d'exercice et la fin de l'exercice en cours,
            // avant et après le changement légal de la date de clôture, le
            // jour de la décision, l'organe qui l'a prise et, s'il y en a
            // un, l'expert-comptable consulté (voir
            // ChangerFinExerciceAction).
            self::FinExerciceChangee => ['mois_fin_exercice', 'fin_exercice_en_cours', 'decision_du', 'organe_de_la_decision', 'duree_validee_par'],
            self::EtablissementPrincipalChoisi => ['etablissement_principal'],
            // Les droits de chaque compte touché, avant et après, avec son
            // nom au moment de l'opération, son rôle de société et ses rôles
            // de magasin (voir JournalDesDroits).
            self::MembreCree, self::AdministrateurCree, self::AdministrateurModifie, self::RoleDeSocieteChange, self::CollaborateurCree, self::DroitsModifies,
            self::ResponsableNomme, self::ResponsableRetire, self::NominationAnnulee, self::CompteSuspendu, self::CompteReactive, self::CompteRetire,
            self::CompteReintegre, self::ProprieteTransferee, self::ProprieteReprise, self::ClientsConfiesModifies => ['droits'],
            // Le SIREN invité, jamais l'adresse à laquelle part le lien
            // (« sans donnée personnelle inutile ») ; pour une invitation
            // acceptée, la société créée ; pour une invitation devenue
            // caduque, sa raison.
            self::InvitationEnvoyee, self::InvitationRetiree, self::InvitationRefusee => ['siren'],
            self::InvitationAcceptee => ['siren', 'client'],
            self::InvitationCaduque => ['siren', 'raison'],
            // Le cabinet et le client du lien (identifiant, SIREN et
            // dénomination ; au journal d'un cabinet, pour une demande qui
            // n'est pas devenue un lien actif, le SIREN seul du client, voir
            // IdentiteDansLeJournal), son origine (voir OrigineDuLien), son
            // motif de fin (voir MotifDeFinDuLien), les autorisations d'une
            // demande acceptée sur la page de rattachement (« par_defaut »
            // ou « ajustees ») et les droits des comptes du cabinet touchés
            // dans les magasins du client (voir JournalDesDroits).
            self::LienDemande => ['cabinet', 'client', 'origine'],
            self::LienRefuse, self::DemandeDeLienRetiree, self::DemandeDeLienExpiree => ['cabinet', 'client'],
            self::LienActive => ['cabinet', 'client', 'origine', 'autorisations', 'magasins', 'droits'],
            self::LienTermine => ['cabinet', 'client', 'motif', 'droits'],
            self::AutorisationsDuCabinetModifiees => ['cabinet', 'autorisations', 'magasins', 'droits'],
            // L'identité déclarée du cabinet (son SIREN et la dénomination
            // lue au répertoire), jamais l'adresse ni l'identifiant d'une
            // personne.
            self::ExpertComptableDeclare => ['cabinet', 'autorisations', 'magasins', 'droits'],
            self::ExpertComptableCree, self::ExpertComptableRattache => ['cabinet', 'droits'],
            self::AdresseDExpertComptableChangee => ['compte'],
            // Si l'e-mail a pu partir ; l'adresse de l'expert-comptable
            // invité ne s'écrit pas.
            self::EspaceCabinetSuggere => ['envoye'],
            // Le compte (son identifiant technique et son nom au moment de
            // l'opération), jamais son identifiant de connexion, qui serait
            // son mot de passe tant qu'il ne l'a pas changé ; pour un accès
            // redonné, si la personne était présente.
            // Pour la connexion depuis le bandeau « Vous êtes : » d'une copie
            // du site de démonstration, le compte choisi.
            self::PremiereConnexion, self::ConnexionDepuisLeBandeau, self::IdentifiantConsulte, self::AdresseDeConnexionChangee, self::AdresseDeConnexionRetiree => ['compte'],
            self::AccesRedonne => ['compte', 'mode'],
            // L'administrateur à qui la propriété est proposée ; pour un
            // lien renvoyé, la mention qu'il l'a été.
            self::TransmissionDemandee => ['destinataire', 'lien_renvoye'],
            self::TransmissionAnnulee => ['destinataire'],
            self::DemonstrationCreee => ['repere', 'type_d_activite', 'fin'],
            self::DemonstrationOuverteParLeBouton, self::DemonstrationRecommencee => ['repere'],
            self::LienDeDemonstrationRenouvele => ['repere', 'generation'],
            self::DemonstrationTerminee => ['repere', 'cause'],
            // Le numéro de la vente et, pour chaque produit qu'elle a fait
            // passer sous zéro, sa référence, son stock avant la vente et
            // la quantité vendue (voir EmettreFactureAction).
            self::VenteSansStock => ['vente', 'produits'],
            // Le numéro de la facture d'achat, le n° de la facture du
            // fournisseur, ses totaux, la base, la TVA retenue et la TVA
            // calculée de chaque taux, sa marque « TVA à vérifier » et, pour
            // chaque ligne, la référence, la quantité, le PU HT, le HT
            // retenu et sa TVA ; ni le fournisseur ni les notes, qui restent
            // sur la facture (voir ValiderFactureAchatAction). La correction
            // d'une facture validée retient, de ces champs et de sa date et
            // de son escompte, ceux qu'elle change, avant et après (voir
            // ModifierFactureAchatAction) : la TVA d'une facture déjà
            // déclarée ne se réécrit jamais sans trace (art. 271, II-3 du
            // CGI).
            self::FactureAchatValidee => ['facture_achat', 'numero_fournisseur', 'total_ht', 'total_tva', 'total_ttc', 'taux', 'tva_a_verifier', 'lignes'],
            self::FactureAchatModifiee => ['numero_fournisseur', 'date_facture', 'escompte_pourcentage', 'total_ht', 'total_tva', 'total_ttc', 'taux', 'tva_a_verifier', 'lignes'],
            // Le document du fournisseur (sa nature, notre numéro, son n°
            // chez le fournisseur) et, pour chaque taux confirmé, la base,
            // la TVA saisie, la TVA calculée, leur écart et chaque ligne hors
            // tolérance (sa référence, son HT saisi, son HT calculé, leur
            // écart), en centimes (voir TvaDuFournisseur).
            self::EcartsDuFournisseurConfirmes => ['document', 'ecarts'],
            self::TvaAVerifierPosee, self::TvaAVerifierLevee => ['document'],
            // Le numéro de l'avoir fournisseur, celui de la facture d'achat
            // qu'il crédite, le n° de l'avoir du fournisseur, ses totaux, la
            // base, la TVA retenue et la TVA calculée de chaque taux, sa
            // marque « TVA à vérifier » et, pour chaque ligne, la référence
            // et la quantité retournées (voir EmettreAvoirFournisseurAction).
            self::AvoirFournisseurEmis => ['avoir', 'facture_achat', 'numero_fournisseur', 'total_ht', 'total_tva', 'total_ttc', 'taux', 'tva_a_verifier', 'lignes'],
            // Le document du fournisseur (sa nature, notre numéro, son n°
            // chez le fournisseur), le nom réécrit du fichier conservé et son
            // empreinte SHA-256, et, à l'ajout, le nom tel que reçu,
            // l'empreinte et la taille du fichier reçu (une photo se
            // réenregistre, voir ControleDesFichiers), jamais son contenu
            // (voir PiecesDuFournisseur) ; un fichier refusé pour une raison
            // de sécurité : le document visé (aucun à la saisie), la raison,
            // ce qu'un PDF contient ou la menace trouvée, et le fichier reçu ;
            // une pièce bloquée par l'antivirus à son téléchargement : la
            // menace ; la marque « pièce du fournisseur manquante », le seul
            // document.
            self::PieceDuFournisseurJointe => ['document', 'nom', 'empreinte', 'nom_recu', 'empreinte_recue', 'taille_recue'],
            self::PieceDuFournisseurRetiree => ['document', 'nom', 'empreinte'],
            self::PieceDuFournisseurRefusee => ['document', 'raison', 'detail', 'nom_recu', 'empreinte_recue', 'taille_recue'],
            self::PieceDuFournisseurBloquee => ['document', 'nom', 'empreinte', 'menace'],
            self::PieceDuFournisseurManquantePosee, self::PieceDuFournisseurManquanteLevee => ['document'],
            // Le téléchargement des documents par période qu'un compte a
            // préparé (voir PreparerLeTelechargementDesDocumentsJob) : les
            // codes des magasins dont il a reçu des documents, la période,
            // les types, l'origine des achats demandés et s'ils n'étaient
            // demandés que marqués « pièce du fournisseur manquante », le
            // nombre de documents et le format ; jamais un document ni un
            // tiers.
            self::DocumentsTelecharges => ['magasins', 'charges_de_la_societe', 'toutes_les_charges', 'du', 'au', 'types', 'origine', 'piece_manquante_seulement', 'nombre_documents', 'format'],
            // Le numéro de l'inventaire d'ouverture, la valeur hors taxe du
            // stock qu'il fait entrer et, pour chaque ligne, la référence du
            // produit, la quantité inventoriée, si elle est entrée en stock
            // (suivi_stock : un produit qui ne suit pas son stock ne reçoit
            // que son coût de départ, sans valeur de stock), son coût
            // unitaire HT et si la validation a créé le produit (voir
            // ValiderInventaireOuvertureAction).
            self::InventaireOuvertureValide => ['inventaire', 'valeur_ht', 'lignes'],
            // Une fiche de fournisseur, de la société : son identité et ses
            // coordonnées à la création et à chaque modification (voir
            // Fournisseur::CHAMPS_AUDITES), son nom et son SIRET à
            // l'archivage et à la restauration.
            self::FournisseurCree, self::FournisseurModifie => Fournisseur::CHAMPS_AUDITES,
            self::FournisseurArchive, self::FournisseurRestaure => ['nom', 'siret'],
            // Le numéro de l'avoir de régularisation, celui de la facture
            // qu'il régularise, le SIREN correct de la société et son total
            // TTC, en centimes ; pour une facture rectificative, son numéro,
            // celui de la facture qu'elle rectifie et son total TTC (voir
            // RegularisationDUneFacture).
            self::AvoirDeRegularisationEmis => ['avoir', 'facture', 'siren_correct', 'total_ttc'],
            self::FactureRectificativeEmise => ['facture', 'facture_rectifiee', 'total_ttc'],
            // La vente exonérée dont la preuve de sortie manque, son avoir
            // de régularisation, sa facture rectificative à la TVA
            // française, son TTC et sa TVA, en centimes (voir
            // RegularisationDUneExoneration).
            self::ExonerationNonProuveeRegularisee => ['facture', 'avoir', 'facture_rectificative', 'total_ttc', 'total_tva'],
            self::DevisAccepteEnLigne => ['devis', 'signataire', 'reference', 'debut_avant_la_fin_du_delai_de_retractation', 'empreinte_du_devis'],
            self::DevisRefuseEnLigne => ['devis', 'motif', 'empreinte_du_devis'],
            self::LienDuDevisRetire => ['devis'],
            // Le visa d'un bordereau de détaxe : le numéro du ticket, celui du
            // bordereau qui fait foi et le jour du visa (voir
            // NoterLeVisaDuBordereauAction).
            self::VisaDeDetaxeNote => ['ticket', 'bordereau', 'date_visa'],
            // La nomination d'un responsable par un administrateur que le
            // propriétaire garde : le compte nommé et l'administrateur qui
            // l'a nommé (voir GarderUneNominationAction).
            self::NominationGardee => ['compte', 'nomme_par'],
            // L'écart relevé au répertoire Sirene dit vérifié : son motif et
            // l'instant où il a été relevé (voir VerifierUnEcartSireneAction).
            self::EcartSireneVerifie => ['motif', 'signale_le'],
            // Une charge de la société (décision de l'éditeur du 14/11/2026,
            // lot CHARGES) : avant et après chaque geste, ce qu'en dit
            // ChargesDeLaSociete::valeurs() ; le mot d'un renvoi et le motif
            // d'une correction, et qui a validé.
            self::ChargeDeposee, self::ChargeSaisie, self::ChargeValidee, self::ChargeRenvoyee, self::ChargeCorrigee, self::ChargeSupprimee => [
                'charge', 'etat', 'magasin', 'type', 'fournisseur', 'numero_piece', 'date_piece', 'date_paiement', 'mois_tva',
                'fournisseur_hors_france', 'vehicule_utilitaire', 'note', 'lignes', 'total_ht', 'total_tva', 'total_ttc',
                'total_tva_deductible', 'tva_a_verifier', 'validee_par', 'motif',
            ],
            // La pièce d'une charge : la charge, le nom et l'empreinte de la
            // pièce (de celle qu'elle remplace, en ancienne valeur), et, au
            // dépôt et au refus, le nom tel que reçu, l'empreinte et la
            // taille du fichier reçu (voir PiecesDesCharges).
            self::PieceDeChargeDeposee => ['charge', 'piece', 'nom_recu', 'empreinte_recue', 'taille_recue'],
            self::PieceDeChargeRefusee => ['charge', 'raison', 'detail', 'nom_recu', 'empreinte_recue', 'taille_recue'],
            self::PieceDeChargeBloquee => ['charge', 'piece', 'menace'],
            // Un type de charge de la société, et les types de la liste de
            // PILIQI qu'elle coche « habituels ».
            self::TypeDeChargeAjoute, self::TypeDeChargeArchive, self::TypeDeChargeRestaure, self::TypeDeChargeSupprime => ['type', 'nature'],
            self::TypesDeChargeHabituelsChoisis => ['types'],
            // L'état des charges téléchargé (voir EtatDesCharges) : ce qu'il
            // couvre, ses filtres et son format, jamais son contenu.
            self::EtatDesChargesTelecharge => ['periode', 'vue', 'magasin', 'format', 'nombre_charges'],
            // « C'est vérifié » sur le dépassement du seuil du réel normal
            // trimestriel (voir SeuilDuTrimestriel) : l'année, le régime
            // de la société et le chiffre d'affaires HT de l'année lu dans
            // PILIQI, en centimes.
            self::SeuilDuTrimestrielVerifie => ['annee', 'regime_tva', 'chiffre_d_affaires_ht'],
            // Le crédit de TVA d'une déclaration faite hors de PILIQI (lot
            // TVA27, voir CreditDeTva) : sa période, sa cadence, son solde
            // en centimes (négatif pour un crédit, 0 sans crédit), son état
            // de vérification, qui l'a vérifié et le motif d'une correction.
            self::CreditDeTvaDeclare, self::CreditDeTvaModifie, self::CreditDeTvaConfirme, self::CreditDeTvaCorrige => ['credit', 'periode', 'cadence', 'solde', 'verifie', 'verifie_par', 'motif'],
        };
    }
}
