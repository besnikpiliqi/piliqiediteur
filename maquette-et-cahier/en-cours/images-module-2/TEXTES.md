# Textes des écrans du module 2, avec leur source

495 textes distincts : 9 du catalogue (`maquette/demo/messages-fr.json`), 92 repris à l’identique du PILIQI existant (classe indiquée, vérifié dans `app/`, `resources/` et `lang/`), 13 adaptés du PILIQI existant, 381 proposés.

- `cat:<clé>` : le texte de `messages-fr.json`, mot pour mot.
- `pil:<Classe>` : le texte du PILIQI existant, retrouvé mot pour mot dans son code.
- `adapté:<Classe>` : le texte du PILIQI existant dont seuls des mots changent (« établissement » pour « magasin », citation du CIBS, adresse ou nom fictifs, accord) : à relire comme un texte proposé.
- `prop` : texte proposé, à valider par l’éditeur ; ce sont les seuls textes que l’éditeur a à relire.

| Source | Texte | Écrans |
|---|---|---|
| `cat:confirmation.connexion.precedente` | Vous êtes connecté. Dernière connexion : 02/12/2027 à 18:04. | `S1-societe-suspendue` |
| `cat:confirmation.connexion.premiere` | Vous êtes connecté pour la première fois. Choisissez votre propre mot de passe dans votre profil. | `M4-premier-mot-de-passe` |
| `cat:confirmation.etablissement.proprietaire_vend.coche` | Je vends moi-même ici | `L2-lien-vente`, `L2-lien-vente-mot-de-passe` |
| `cat:refus.connexion.impossible` | Ce compte ne peut pas se connecter. | `C5-connexion-compte-ferme` |
| `cat:refus.mot_de_passe.identifiant` | Le mot de passe ne doit être ni votre identifiant, ni le contenir. | `M4-mot-de-passe-refus` |
| `cat:refus.mot_de_passe.incorrect` | Le mot de passe est incorrect. | `L2-lien-vente-mot-de-passe`, `P4-profil-mot-de-passe`, `T5-transmission-mot-de-passe` |
| `cat:refus.mot_de_passe.repete` | Le mot de passe ne doit pas être un seul caractère répété. | `A3-mot-de-passe-refus` |
| `cat:refus.mot_de_passe.suite` | Le mot de passe ne doit pas être une suite de chiffres. | `A3-mot-de-passe-refus`, `M2-nouveau-mot-de-passe-refus` |
| `cat:refus.mot_de_passe.trop_court` | Le mot de passe doit compter au moins 8 caractères. | `A3-inscription-erreurs`, `A3-mot-de-passe-refus` |
| `pil:AccepterLaTransmission` | Votre mot de passe | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `pil:AccepterLaTransmission` | Accepter la propriété | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `pil:AccepterLaTransmission` | Accepter la propriété de la société | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `pil:AccepterLaTransmission` | Transmission de la propriété | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `pil:AccepterLaTransmission` | Vous êtes désormais le propriétaire de la société. | `T3-transmission-acceptee` |
| `pil:AccepterLaTransmissionDeLaProprieteAction` | Votre adresse a changé depuis la demande : demandez au propriétaire un nouveau lien. | `T5-transmission-adresse-changee` |
| `pil:AccepterLaTransmissionDeLaProprieteAction` | La propriété n’a pas pu vous être transmise avec cette adresse : renseignez une autre adresse dans votre profil, puis demandez un nouveau lien. | `T5-transmission-adresse-prise` |
| `pil:AccepterLaTransmissionDeLaProprieteAction::MESSAGE_LIEN` | Ce lien n’est plus valable, ou il ne vous est pas destiné. | `T4-transmission-expiree` |
| `pil:ChoisirSonMotDePasse` | Choisissez votre mot de passe | `M4-premier-mot-de-passe`, `M4-mot-de-passe-refus` |
| `pil:ChoisirSonMotDePasse` | Votre mot de passe est encore votre identifiant : avec les droits de votre compte, choisissez-en un à vous, que vous seul connaîtrez. | `M4-premier-mot-de-passe`, `M4-mot-de-passe-refus` |
| `pil:ChoisirSonMotDePasse` | Votre nouveau mot de passe | `M4-premier-mot-de-passe`, `M4-mot-de-passe-refus` |
| `pil:ChoisirSonMotDePasse` | Au moins 8 caractères ; ni votre identifiant, ni un seul caractère répété, ni une suite de chiffres. | `M4-premier-mot-de-passe` |
| `pil:ChoisirSonMotDePasse` | Confirmez-le | `M4-premier-mot-de-passe`, `M4-mot-de-passe-refus` |
| `pil:ChoisirSonMotDePasse` | Choisir mon mot de passe | `M4-premier-mot-de-passe`, `M4-mot-de-passe-refus` |
| `pil:ChoisirSonMotDePasseParLeLienAction::MESSAGE_LIEN_INVALIDE` | Ce lien n’est plus valable : demandez-en un nouveau. | `M2-lien-invalide` |
| `pil:CodeMagasinLibre` | Le code compte 2 à 10 lettres ou chiffres, sans espace ni tiret. | `L1-lien-code-refuse` |
| `pil:CodeMagasinLibre` | Ce code est déjà utilisé : choisissez-en un autre, par exemple LYON2. | `L1-lien-code-refuse` |
| `pil:ConfirmerInscriptionController` | Choisissez le type d’activité de votre société. | `A1-inscription-type-refus` |
| `pil:ConfirmerInscriptionController` | J’ai compris que ce type d’activité ne pourra plus changer. | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `pil:ConfirmerInscriptionController::MESSAGE_CHOIX_DEFINITIF_A_CONFIRMER` | Cochez la case qui confirme que ce type d’activité ne pourra plus changer. | `L3-lien-case-non-cochee` |
| `pil:ConfirmerInscriptionController::MESSAGE_LIEN_INVALIDE` | Ce lien n’est plus valable. | `L4-lien-invalide` |
| `pil:ConfirmerInscriptionController::MESSAGE_TROP_DE_COURRIERS` | Trop d’inscriptions ont été confirmées depuis cette adresse aujourd’hui : réessayez demain, ce lien reste valable jusqu’à son expiration, ou contactez l’éditeur. | `L3-lien-trop-de-courriers` |
| `pil:ConfirmerNouvelleAdresseAction` | Ce lien se suit en étant connecté au compte auquel il est destiné : connectez-vous avec votre identifiant de connexion et votre mot de passe, puis suivez-le de nouveau. | `P11-adresse-connexion-requise` |
| `pil:Connexion` | Identifiant ou adresse e-mail | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente`, `C4-connexion-poste-non-reconnu`, `C5-connexion-compte-ferme` et 2 autres |
| `pil:Connexion` | Votre identifiant de 8 chiffres ; le propriétaire peut aussi utiliser son adresse e-mail. | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente`, `C4-connexion-poste-non-reconnu`, `C5-connexion-compte-ferme` et 1 autres |
| `pil:Connexion` | Mot de passe | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente`, `C4-connexion-poste-non-reconnu`, `C5-connexion-compte-ferme` et 2 autres |
| `pil:Connexion` | Rester connecté | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente`, `C4-connexion-poste-non-reconnu`, `C5-connexion-compte-ferme` et 1 autres |
| `pil:Connexion` | Se connecter | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente`, `C4-connexion-poste-non-reconnu`, `C5-connexion-compte-ferme` et 1 autres |
| `pil:Connexion` | Identifiant, adresse ou mot de passe incorrect. | `C2-connexion-erreur`, `C4-connexion-poste-non-reconnu` |
| `pil:ControleSirene::MOTIF_AUTRE_ENTREPRISE` | Cet établissement n’est pas rattaché à cette entreprise au répertoire Sirene de l’INSEE. | `L1-lien-nic-refuse` |
| `pil:ControleSirene::MOTIF_ENTREPRISE_CESSEE` | Cette entreprise est cessée au répertoire Sirene de l’INSEE. | `A2-siren-ferme` |
| `pil:ControleSirene::MOTIF_ENTREPRISE_INCONNUE` | Ce SIREN est inconnu du répertoire Sirene de l’INSEE : vérifiez-le. | `A2-siren-inconnu` |
| `pil:ControleSirene::MOTIF_ETABLISSEMENT_FERME` | Cet établissement est fermé au répertoire Sirene de l’INSEE. | `L1-lien-nic-refuse` |
| `pil:ControleSirene::MOTIF_ETABLISSEMENT_INCONNU` | Ce SIRET est inconnu du répertoire Sirene de l’INSEE : vérifiez le NIC. | `L1-lien-nic-refuse` |
| `pil:CreerSocieteAction::MESSAGE_REPERTOIRE_INDISPONIBLE` | Le répertoire Sirene de l’INSEE ne répond pas pour le moment : réessayez dans quelques minutes. | `A2-repertoire-indisponible` |
| `pil:CreerSocieteAction::MESSAGE_SIREN_PRIS` | Ce SIREN ne peut pas être inscrit. S’il s’agit de votre entreprise, le code qui valide son inscription est dans le courrier recommandé envoyé à son représentant légal, à l’adresse de son siège ; vous pouvez aussi contacter l’éditeur. | `A2-siren-pris` |
| `pil:DemandeDeLien::REPONSE` | Si cette adresse est celle d’un propriétaire, un lien vient d’y être envoyé. | `M1-lien-envoye` |
| `pil:DemanderLaTransmissionDeLaProprieteAction` | Ce compte doit d’abord renseigner lui-même son adresse e-mail dans son profil. | `T8-transmission-proposer-refus` |
| `pil:DemanderLaTransmissionDeLaProprieteAction` | Ce compte doit d’abord choisir son propre mot de passe dans son profil. | `T8-transmission-proposer-refus` |
| `pil:DemanderLaTransmissionDeLaProprieteAction` | L’adresse de ce compte est la vôtre : il doit renseigner la sienne dans son profil. | `T8-transmission-proposer-refus` |
| `pil:DemanderLaTransmissionDeLaProprieteAction` | La propriété ne se transmet qu’à un administrateur actif de la société, ou, dans un cabinet d’expertise comptable, à un collaborateur actif. | `T8-transmission-proposer-refus` |
| `pil:DemanderUneNouvelleAdresseAction` | L’inscription de votre société est close : votre compte n’a plus d’adresse de connexion et s’ouvre seulement avec votre identifiant. | `P3-profil-inscription-close` |
| `pil:IdentifiantDeConnexion` | L’identifiant compte 8 chiffres. | `C2-connexion-forme` |
| `pil:InscriptionSociete` | Votre activité | `A1-inscription-type`, `A1-inscription-type-choisi`, `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers`, `A1-inscription-type-refus` |
| `pil:InscriptionSociete` | Inscrire votre société | `A1-inscription-type`, `A1-inscription-type-choisi`, `A1-inscription-type-refus` |
| `pil:InscriptionSociete` | Les 9 chiffres qui identifient votre entreprise au répertoire Sirene de l’INSEE. | `A2-inscription-siren`, `A2-inscription-cabinet`, `A2-siren-pris`, `A2-siren-inconnu`, `A2-siren-ferme`, `A2-cabinet-code` et 3 autres |
| `pil:InscriptionSociete` | SIREN de votre entreprise | `A2-inscription-siren`, `A2-inscription-cabinet`, `A2-siren-pris`, `A2-siren-inconnu`, `A2-siren-ferme`, `A2-cabinet-code` et 3 autres |
| `pil:InscriptionSociete` | Votre adresse e-mail | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `pil:InscriptionSociete` | Votre mot de passe | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-mot-de-passe-refus`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `pil:InscriptionSociete::MESSAGE_NEUTRE` | Si ces informations permettent l’inscription, un e-mail vient d’être envoyé à cette adresse. Le lien est valable 24 heures. | `A4-inscription-envoyee` |
| `pil:ModifierProfil` | Votre identifiant de connexion | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer` et 6 autres |
| `pil:ModifierProfil` | Adresse e-mail de connexion | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer` et 4 autres |
| `pil:ModifierProfil` | Adresse e-mail professionnelle | `P10-profil-expert-comptable` |
| `pil:ModifierProfil` | Profil enregistré | `P3-profil-adresse-lien-envoye` |
| `pil:ModifierProfil` | Cette adresse e-mail ne peut pas être utilisée. | `P3-profil-changer-adresse` |
| `pil:ModifierProfil` | Mot de passe actuel | `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P8-profil-2fa-desactiver` |
| `pil:ModifierProfil` | Nouveau mot de passe | `P4-profil-mot-de-passe` |
| `pil:ModifierProfil` | Au moins 8 caractères ; ni votre identifiant, ni un seul caractère répété, ni une suite de chiffres. | `P4-profil-mot-de-passe` |
| `pil:ModifierProfil` | Adresse e-mail de contact (facultative) | `P9-profil-membre` |
| `pil:ModifierProfil` | Un simple contact : elle ne sert ni à vous connecter, ni à retrouver votre accès, que vous redonne la personne qui gère votre compte. | `P9-profil-membre` |
| `pil:ModifierProfil::AIDE_ADRESSE_EXPERT_COMPTABLE` | Le propriétaire de la société vous envoie à cette adresse un nouveau lien quand il vous redonne l’accès ; elle ne sert pas à vous connecter. Une nouvelle adresse vaut une fois confirmée par le lien qui lui est envoyé. | `P10-profil-expert-comptable` |
| `pil:ModifierProfil::RAPPEL_IDENTIFIANT` | Votre mot de passe est encore votre identifiant : toute personne qui le connaît peut se connecter à votre place. Choisissez-en un à vous ci-dessous. | `P9-profil-membre` |
| `pil:NicValide` | Le NIC compte 5 chiffres : les derniers chiffres du SIRET de l’établissement, après le SIREN. | `L1-lien-nic-refuse` |
| `pil:PageDuLien` | Votre mot de passe est enregistré : vous pouvez vous connecter. | `M2-mot-de-passe-enregistre`, `M3-expert-comptable-identifiant` |
| `pil:PageDuLien` | Choisissez votre nouveau mot de passe. | `M2-nouveau-mot-de-passe`, `M2-nouveau-mot-de-passe-refus`, `M3-expert-comptable-lien` |
| `pil:PageDuLien` | Votre mot de passe | `M2-nouveau-mot-de-passe`, `M2-nouveau-mot-de-passe-refus`, `M3-expert-comptable-lien` |
| `pil:PageDuLien` | Confirmez-le | `M2-nouveau-mot-de-passe`, `M2-nouveau-mot-de-passe-refus`, `M3-expert-comptable-lien` |
| `pil:PageDuLien` | Choisir mon mot de passe | `M2-nouveau-mot-de-passe`, `M2-nouveau-mot-de-passe-refus`, `M3-expert-comptable-lien` |
| `pil:PasUnDomaineReserve` | Cette adresse est une adresse d’exemple : aucun e-mail n’y arrive. Saisissez une vraie adresse. | `A3-inscription-adresse-exemple` |
| `pil:SaisirCodeDeConfirmationAction::MESSAGE_CODE_FAUX` | Ce SIREN et ce code ne correspondent à aucun courrier en cours. | `K2-code-faux` |
| `pil:SaisirCodeDeConfirmationAction::MESSAGE_MOT_DE_PASSE_DE_L_INSCRIPTION` | Ce n’est pas le mot de passe de l’inscription faite avec cette adresse : saisissez-le, ou choisissez une autre adresse. | `K4-code-mot-de-passe` |
| `pil:SaisirCodeDeConfirmationAction::MESSAGE_TROP_DE_SAISIES` | Trop de saisies depuis cette adresse en une heure : réessayez plus tard. | `K3-code-trop-de-saisies` |
| `pil:SaisirCodeDeConfirmationAction::MESSAGE_VALIDATION_IMPOSSIBLE` | Votre société n’a pas pu être validée : l’éditeur a été prévenu et vous contactera. Votre code reste valable. | `K5-code-validation-impossible` |
| `pil:SirenValide` | Ce SIREN n’est pas valide : il compte 9 chiffres, sans espace, et sa clé de contrôle ne correspond pas. | `A2-siren-invalide` |
| `pil:SiretValide` | Ce SIRET n’est pas valide : vérifiez le NIC de l’établissement. | `L1-lien-nic-refuse` |
| `pil:TypeDActivite` | Entreprise | `A1-inscription-type`, `A1-inscription-type-choisi`, `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers`, `A1-inscription-type-refus` |
| `pil:TypeDActivite` | Cabinet d’expertise comptable | `A1-inscription-type`, `A1-inscription-type-choisi`, `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers`, `A1-inscription-type-refus` |
| `pil:VerificationSociete` | Revérifier auprès de l’INSEE | `V2-verification-attente` |
| `pil:VerificationSociete` | Demander un nouveau courrier | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier` |
| `pil:VerificationSociete` | Déposer des pièces pour l’éditeur | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `pil:VerificationSociete` | Un nouveau courrier recommandé, avec un nouveau code, partira au représentant légal de votre entreprise, à l’adresse officielle de son siège ; le code du premier courrier ne vaudra plus. Un seul nouveau courrier peut être demandé. | `V5-nouveau-courrier` |
| `pil:VerificationSociete` | Extrait Kbis ou extrait du registre national des entreprises de moins de trois mois, pièce d’identité du représentant légal. Vos pièces sont chiffrées et effacées dès la décision de l’éditeur, au plus tard 30 jours après leur dépôt. L’éditeur traite votre cas et vous envoie, s’il y a lieu, un nouveau courrier recommandé : seul son code valide la société. | `V7-depot-de-pieces` |
| `pil:VerificationSociete` | Pièce | `V7-depot-de-pieces` |
| `pil:VerificationSociete` | Pièce déposée : l’éditeur est prévenu. | `V8-piece-deposee` |
| `pil:code/saisir.blade` | Adresse e-mail | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe`, `K5-code-validation-impossible` |
| `pil:code/saisir.blade` | Mot de passe | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe`, `K5-code-validation-impossible` |
| `pil:code/saisir.blade` | Valider | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe`, `K5-code-validation-impossible` |
| `pil:code/saisir.blade` | Confirmation du mot de passe (si vous le choisissez maintenant) | `K4-code-mot-de-passe` |
| `pil:code/saisir.blade` | Objet du courrier :  | `K6-code-procedure-editeur` |
| `pil:code/saisir.blade` | . Saisissez le SIREN et le code imprimés sur le courrier recommandé : l’éditeur poursuit ensuite la procédure et vous contacte. | `K6-code-procedure-editeur` |
| `pil:code/saisir.blade` | Le code est reconnu : l’éditeur poursuit la procédure et vous contacte. | `K6-code-procedure-editeur` |
| `pil:lang/passwords::throttled` | Veuillez patienter avant de réessayer. | `M1-lien-attente` |
| `adapté:AccepterLaTransmission` | En confirmant, vous devenez le propriétaire de la société : vous aurez tous les droits dans la société et dans chacun de ses établissements, sauf celui de vendre, et votre adresse l.fontaine@exemple.fr deviendra votre adresse de connexion. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `adapté:ConfirmerInscriptionController` | Un courrier recommandé partira aussitôt au représentant légal de votre entreprise, à l’adresse officielle de son siège, avec le code qui valide l’inscription. Vous serez connecté à l’espace de votre société, que vous pourrez configurer en attendant ce code. | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `adapté:ConfirmerNouvelleAdresseController` | Votre adresse de connexion est désormais c.ferrand.nouvelle@exemple.fr : connectez-vous avec elle. | `P11-adresse-confirmee` |
| `adapté:ConfirmerNouvelleAdresseController` | Votre adresse professionnelle est désormais s.marchetti@exemple.fr : les liens de votre mot de passe y partiront. Vous vous connectez toujours avec votre identifiant. | `P12-adresse-expert-confirmee` |
| `adapté:Connexion` | Si votre mot de passe est encore votre identifiant, connectez-vous depuis un poste reconnu de votre établissement, puis choisissez votre mot de passe dans votre profil. | `C4-connexion-poste-non-reconnu` |
| `adapté:ControleSirene::MOTIF_ACTIVITE_NON_COMPTABLE` | Le code d’activité de cette entreprise au répertoire Sirene n’est pas 69.20Y ni 69.20Z (activités comptables) : elle ne peut pas s’inscrire comme cabinet d’expertise comptable. | `A2-cabinet-code` |
| `adapté:InscriptionSociete::INFORMATION_ASSUJETTI_UNIQUE` | Une société membre d’un assujetti unique (groupe TVA, art. L. 234-2 du CIBS) ne peut pas encore vendre dans PILIQI : elle peut s’inscrire, mais aucune vente, facture, avoir, encaissement ni devis numéroté réel n’y sera possible. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `adapté:ModifierProfil` | Un lien de confirmation, valable 24 heures, vient d’être envoyé à c.ferrand.nouvelle@exemple.fr : votre adresse de connexion ne changera qu’une fois ce lien suivi. | `P3-profil-adresse-lien-envoye` |
| `adapté:TypeDActivite` | Réservé aux cabinets inscrits au tableau de l’Ordre des experts-comptables, dont le code d’activité est 69.20Y ou 69.20Z : l’espace du cabinet pour suivre ses clients, plus ses établissements, où il facture ses honoraires. | `A1-inscription-type`, `A1-inscription-type-choisi`, `A1-inscription-type-refus` |
| `adapté:TypeDActivite::rappelDuChoixDefinitif` | Ce choix se confirme sur la page du lien reçu par e-mail, où il peut encore changer ; il devient définitif à la création de la société : il décide des espaces de PILIQI et ne changera pas, même si votre activité change ensuite. | `A1-inscription-type`, `A1-inscription-type-choisi` |
| `adapté:code/saisir.blade` | Si vous avez inscrit la société, saisissez l’adresse e-mail et le mot de passe de votre inscription : vos comptes restent. Sinon, choisissez votre adresse e-mail et votre mot de passe : vous devenez propriétaire, et les comptes créés avant vous sont retirés de la société ; votre adresse ne servira à vous connecter qu’une fois confirmée par le lien qui lui sera envoyé. | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe`, `K5-code-validation-impossible` |
| `adapté:lang/validation::required` | Le champ adresse e-mail est obligatoire. | `A3-inscription-champs-obligatoires` |
| `adapté:lang/validation::required` | Le champ mot de passe est obligatoire. | `A3-inscription-champs-obligatoires` |
| `prop` | Commerce, artisanat, bâtiment, hôtellerie, restauration, profession libérale, service, agriculture, association assujettie : l’espace de la société et ses établissements, chacun avec ses activités. | `A1-inscription-type`, `A1-inscription-type-choisi`, `A1-inscription-type-refus` |
| `prop` | Un cabinet d’expertise comptable inscrit son SIREN comme toute société ; son code d’activité au répertoire Sirene est contrôlé avant tout courrier. | `A1-inscription-type` |
| `prop` | Quelques minutes : votre entreprise, son propriétaire, puis un lien envoyé par e-mail pour terminer. | `A1-inscription-type`, `A1-inscription-type-choisi`, `A1-inscription-type-refus` |
| `prop` | Si votre société n’est pas un cabinet, revenez à l’étape 1 et choisissez « Entreprise ». | `A2-cabinet-code` |
| `prop` | Ce SIREN est en diffusion partielle : le répertoire ne diffuse ni le nom, ni l’adresse, ni l’enseigne. Vous les saisirez vous-même à l’étape des établissements ; le courrier recommandé partira à l’adresse que le registre national des entreprises donne au représentant légal. | `A2-diffusion-partielle` |
| `prop` | Lu au répertoire Sirene de l’INSEE le 03/12/2027 à 09:12. | `A2-diffusion-partielle` |
| `prop` | Code 69.20Z (NAF rév. 2) : c’est bien celui d’un cabinet d’expertise comptable. | `A2-inscription-cabinet` |
| `prop` | Lu au répertoire Sirene de l’INSEE le 03/12/2027 à 09:12 : données publiques, jamais modifiées par PILIQI. | `A2-inscription-siren`, `A2-inscription-cabinet`, `A2-siren-ferme`, `A2-cabinet-code` |
| `prop` | Lire au répertoire Sirene | `A2-inscription-siren`, `A2-inscription-cabinet`, `A2-siren-pris`, `A2-siren-inconnu`, `A2-siren-ferme`, `A2-cabinet-code` et 3 autres |
| `prop` | Votre entreprise | `A2-inscription-siren`, `A2-inscription-cabinet`, `A2-siren-pris`, `A2-siren-inconnu`, `A2-siren-ferme`, `A2-cabinet-code` et 3 autres |
| `prop` | Entrez votre SIREN : PILIQI lit votre entreprise au répertoire Sirene de l’INSEE, que tout le monde peut consulter. | `A2-inscription-siren`, `A2-inscription-cabinet`, `A2-siren-pris`, `A2-siren-inconnu`, `A2-siren-ferme`, `A2-cabinet-code` et 3 autres |
| `prop` | Cessée le 30/06/2027 : elle ne peut pas s’inscrire. | `A2-siren-ferme` |
| `prop` | Saisir le code du courrier | `A2-siren-pris`, `L4-lien-invalide`, `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe` et 3 autres |
| `prop` | Contacter l’éditeur | `A2-siren-pris`, `S1-societe-suspendue` |
| `prop` | Saisissez une adresse e-mail valide, par exemple prenom.nom@societe.fr. | `A3-inscription-erreurs` |
| `prop` | Les deux mots de passe ne sont pas identiques. | `A3-inscription-erreurs` |
| `prop` | Cochez la case pour accepter les conditions générales d’utilisation. | `A3-inscription-erreurs` |
| `prop` | Cochez la case pour déclarer que vous agissez pour cette entreprise. | `A3-inscription-erreurs` |
| `prop` | Elle reçoit le lien d’inscription, puis sert à vous connecter une fois confirmée. Vous pourrez aussi vous connecter avec votre identifiant de 8 chiffres. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Confirmez-le | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `P4-profil-mot-de-passe`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Au moins 8 caractères | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-mot-de-passe-refus`, `M2-nouveau-mot-de-passe`, `M2-nouveau-mot-de-passe-refus`, `M3-expert-comptable-lien` et 4 autres |
| `prop` | Pas un seul caractère répété | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-mot-de-passe-refus`, `M2-nouveau-mot-de-passe`, `M2-nouveau-mot-de-passe-refus`, `M3-expert-comptable-lien` et 4 autres |
| `prop` | Pas une suite de chiffres | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-mot-de-passe-refus`, `M2-nouveau-mot-de-passe`, `M2-nouveau-mot-de-passe-refus`, `M3-expert-comptable-lien` et 4 autres |
| `prop` | Ce que vous acceptez | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | J’accepte les conditions générales d’utilisation de PILIQI. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Version du 03/12/2027 : la date et la version de votre acceptation sont conservées. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Je déclare agir pour cette entreprise. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Un courrier recommandé partira au représentant légal : seule la saisie de son code valide la société. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | PILIQI traite votre adresse e-mail et votre mot de passe (haché) pour créer votre compte. Vos droits d’accès, de rectification et d’effacement, la durée de conservation et le contact de l’éditeur sont dans la  | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | politique de confidentialité | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Le propriétaire | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-mot-de-passe-refus`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Vous serez le seul propriétaire de la société dans PILIQI : les autres personnes ont des comptes d’administrateur, de responsable, de vendeur ou d’observateur. | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Recevoir le lien d’inscription | `A3-inscription-proprietaire`, `A3-inscription-erreurs`, `A3-inscription-adresse-exemple`, `A3-inscription-champs-obligatoires` |
| `prop` | Le mot de passe suit la règle du mot de passe choisi, partout dans PILIQI. | `A3-mot-de-passe-refus` |
| `prop` | Vérifiez vos e-mails | `A4-inscription-envoyee`, `M1-lien-envoye` |
| `prop` | Ouvrez le lien de l’e-mail | `A4-inscription-envoyee`, `M1-lien-envoye` |
| `prop` | Valable jusqu’à demain, 04/12/2027, à 14:32 | `A4-inscription-envoyee` |
| `prop` | Choisissez vos établissements | `A4-inscription-envoyee` |
| `prop` | Ceux que vous gérez dans PILIQI, et ce que vous y faites | `A4-inscription-envoyee` |
| `prop` | Confirmez : le courrier recommandé part | `A4-inscription-envoyee` |
| `prop` | Au représentant légal, à l’adresse officielle du siège | `A4-inscription-envoyee` |
| `prop` | Saisissez le code du courrier | `A4-inscription-envoyee` |
| `prop` | Il valide la société : valable 30 jours | `A4-inscription-envoyee` |
| `prop` | Rien reçu au bout de quelques minutes ? Regardez vos courriers indésirables, puis  | `A4-inscription-envoyee` |
| `prop` | recommencez la demande | `A4-inscription-envoyee` |
| `prop` | . Le lien ne sert qu’une fois. | `A4-inscription-envoyee` |
| `prop` | Mot de passe oublié ? | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente`, `C4-connexion-poste-non-reconnu`, `C5-connexion-compte-ferme` et 1 autres |
| `prop` | Compte du propriétaire seulement, sur un appareil personnel. Jamais sur un poste reconnu d’un établissement. | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente`, `C4-connexion-poste-non-reconnu`, `C5-connexion-compte-ferme` et 1 autres |
| `prop` | Se connecter | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente`, `C4-connexion-poste-non-reconnu`, `C5-connexion-compte-ferme` et 1 autres |
| `prop` | Avec votre identifiant de 8 chiffres, ou, pour le propriétaire, son adresse e-mail. | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente`, `C4-connexion-poste-non-reconnu`, `C5-connexion-compte-ferme` et 1 autres |
| `prop` | Votre société n’est pas encore dans PILIQI ?  | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente`, `C4-connexion-poste-non-reconnu`, `C5-connexion-compte-ferme` et 1 autres |
| `prop` | Inscrire ma société | `C1-connexion`, `C1-connexion-proprietaire`, `C2-connexion-erreur`, `C3-connexion-attente`, `C4-connexion-poste-non-reconnu`, `C5-connexion-compte-ferme` et 1 autres |
| `prop` | Trop d’essais manqués : patientez 2 minutes avant de réessayer. Votre compte n’est pas bloqué. | `C3-connexion-attente` |
| `prop` | Propriétaire · SAS Maison Ferrand | `D1-2fa-code`, `D2-2fa-code-faux`, `D3-2fa-secours`, `D4-2fa-appareil`, `P1-profil-proprietaire`, `P2-profil-adresse-en-attente` et 8 autres |
| `prop` | Vérifier | `D1-2fa-code`, `D2-2fa-code-faux`, `D3-2fa-secours`, `D4-2fa-appareil` |
| `prop` | Utiliser un code de secours | `D1-2fa-code`, `D2-2fa-code-faux` |
| `prop` | Annuler la connexion | `D1-2fa-code` |
| `prop` | Ouvrez votre application d’authentification et saisissez le code à six chiffres de PILIQI. | `D1-2fa-code`, `D2-2fa-code-faux`, `D4-2fa-appareil` |
| `prop` | Vérification en deux étapes | `D1-2fa-code`, `D2-2fa-code-faux`, `D4-2fa-appareil` |
| `prop` | Ce code n’est pas valable. Il change toutes les 30 secondes : vérifiez que l’heure de votre téléphone est réglée automatiquement, puis saisissez le code affiché. | `D2-2fa-code-faux` |
| `prop` | Code de secours | `D3-2fa-secours` |
| `prop` | Un des dix codes remis à l’activation. Chaque code ne sert qu’une fois. | `D3-2fa-secours` |
| `prop` | Après un code de secours, ajoutez de nouveau votre application depuis votre profil : il vous restera 6 codes de secours. | `D3-2fa-secours` |
| `prop` | Revenir au code de l’application | `D3-2fa-secours` |
| `prop` | Je n’ai plus de code | `D3-2fa-secours` |
| `prop` | Saisissez un des codes de secours gardés lors de l’activation de la double authentification. | `D3-2fa-secours` |
| `prop` | Un code de secours | `D3-2fa-secours` |
| `prop` | Ne plus demander le code sur cet appareil pendant 30 jours | `D4-2fa-appareil` |
| `prop` | Appareil personnel seulement. Vous le retirez à tout moment dans votre profil, sous « Appareils reconnus ». | `D4-2fa-appareil` |
| `prop` | Votre cabinet exige la double authentification | `D5-2fa-obligatoire` |
| `prop` | Les comptes d’un cabinet d’expertise comptable ouvrent les dossiers de ses clients : la double authentification est obligatoire pour s’y connecter. | `D5-2fa-obligatoire` |
| `prop` | Installez une application d’authentification | `D5-2fa-obligatoire`, `P5-profil-2fa-activer` |
| `prop` | Par exemple FreeOTP, Aegis, Google Authenticator ou Microsoft Authenticator, sur votre téléphone. | `D5-2fa-obligatoire` |
| `prop` | Scannez le QR code de PILIQI | `D5-2fa-obligatoire` |
| `prop` | Vous le verrez à l’étape suivante, avec dix codes de secours à garder. | `D5-2fa-obligatoire` |
| `prop` | Saisissez le code à six chiffres | `D5-2fa-obligatoire`, `P5-profil-2fa-activer` |
| `prop` | Il confirme que l’application est bien réglée. | `D5-2fa-obligatoire` |
| `prop` | Activer la double authentification | `D5-2fa-obligatoire` |
| `prop` | Code du courrier (XXXX-XXXX-XXXX) | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe`, `K5-code-validation-impossible`, `K6-code-procedure-editeur` et 6 autres |
| `prop` | Votre compte | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe`, `K5-code-validation-impossible`, `P1-profil-proprietaire` et 11 autres |
| `prop` | Le courrier recommandé | `K1-code-saisie`, `K4-code-mot-de-passe` |
| `prop` | Le code, au format XXXX-XXXX-XXXX, est imprimé sous le QR code du courrier, qui ouvre cette page avec le SIREN déjà rempli. | `K1-code-saisie`, `K4-code-mot-de-passe` |
| `prop` | Saisissez le SIREN et le code imprimés sur le courrier recommandé. La personne qui saisit ce code devient propriétaire de l’inscription de la société. | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe`, `K5-code-validation-impossible` |
| `prop` | Vous n’avez plus le courrier ?  | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe`, `K5-code-validation-impossible` |
| `prop` | Me connecter pour demander un nouveau courrier | `K1-code-saisie`, `K2-code-faux`, `K3-code-trop-de-saisies`, `K4-code-mot-de-passe`, `K5-code-validation-impossible` |
| `prop` | Vous pourrez réessayer à 10:47. | `K3-code-trop-de-saisies` |
| `prop` | récupération de l’accès du propriétaire | `K6-code-procedure-editeur` |
| `prop` | Cochez au moins un établissement : une société naît avec au moins un établissement. | `L1-lien-aucun-etablissement` |
| `prop` | entrepreneur individuel · lu au répertoire Sirene le 03/12/2027 | `L1-lien-avertissement` |
| `prop` | Activité exonérée de TVA : déclarez son motif dans les paramètres fiscaux. Aucune TVA ne s’affichera sur ses documents. | `L1-lien-avertissement` |
| `prop` | Un établissement a toujours, sans case : services, devis, factures, avoirs, paiements, caisse sécurisée et clôtures. Les six cases ouvrent ce que la loi demande en plus. | `L1-lien-avertissement` |
| `prop` | Cave du Quai et Traiteur du Quai : deux codes refusés | `L1-lien-code-refuse` |
| `prop` | Le code est unique dans la société : il entre dans tous les numéros de l’établissement. | `L1-lien-code-refuse` |
| `prop` | diffusion partielle | `L1-lien-diffusion-partielle` |
| `prop` | Établissement non diffusé | `L1-lien-diffusion-partielle` |
| `prop` | Rennes · 74.10Z Activités spécialisées de design : seules la commune et le code d’activité sont publics. | `L1-lien-diffusion-partielle` |
| `prop` | NIC de l’établissement | `L1-lien-diffusion-partielle`, `L1-lien-nic-refuse` |
| `prop` | Les 5 derniers chiffres de votre SIRET. | `L1-lien-diffusion-partielle` |
| `prop` | Adresse de l’établissement | `L1-lien-diffusion-partielle` |
| `prop` | À taper : le répertoire ne la diffuse pas. | `L1-lien-diffusion-partielle` |
| `prop` | Code postal | `L1-lien-diffusion-partielle` |
| `prop` | Commune | `L1-lien-diffusion-partielle` |
| `prop` | Celle du répertoire : elle ne change pas. | `L1-lien-diffusion-partielle` |
| `prop` | Le courrier recommandé part toujours à l’adresse que le registre national des entreprises (INPI) donne au représentant légal, jamais à celle que vous tapez ici. | `L1-lien-diffusion-partielle` |
| `prop` | Établissements actifs de votre SIREN | `L1-lien-etablissements`, `L1-lien-aucun-etablissement`, `L1-lien-diffusion-partielle`, `L1-lien-avertissement` |
| `prop` | Court, unique dans la société : il entre dans tous les numéros de l’établissement. | `L1-lien-etablissements`, `L1-lien-avertissement` |
| `prop` | Ses numéros | `L1-lien-etablissements`, `L1-lien-avertissement` |
| `prop` | Ce que cet établissement fait | `L1-lien-etablissements`, `L1-lien-avertissement` |
| `prop` | Cochées d’après son code d’activité  | `L1-lien-etablissements`, `L1-lien-avertissement` |
| `prop` |  : changez-les si besoin. | `L1-lien-etablissements`, `L1-lien-avertissement` |
| `prop` | Un établissement absent de la liste ?  | `L1-lien-etablissements` |
| `prop` | Saisir un NIC | `L1-lien-etablissements` |
| `prop` | SAS | `L1-lien-etablissements`, `L1-lien-aucun-etablissement`, `L1-lien-nic-refuse`, `L1-lien-code-refuse` |
| `prop` | lu au répertoire Sirene le 03/12/2027 | `L1-lien-etablissements`, `L1-lien-aucun-etablissement`, `L1-lien-nic-refuse`, `L1-lien-code-refuse` |
| `prop` | Choisissez au moins un établissement : une société naît avec au moins un établissement. Les autres se créent ensuite dans l’espace de la société. | `L1-lien-etablissements` |
| `prop` | Vos établissements | `L1-lien-etablissements`, `L1-lien-aucun-etablissement`, `L1-lien-diffusion-partielle`, `L1-lien-avertissement`, `L1-lien-nic-refuse`, `L1-lien-code-refuse` |
| `prop` | Cochez ceux que vous gérez dans PILIQI, un SIRET chacun, et confirmez ce qu’ils font. | `L1-lien-etablissements`, `L1-lien-aucun-etablissement`, `L1-lien-diffusion-partielle`, `L1-lien-avertissement`, `L1-lien-nic-refuse`, `L1-lien-code-refuse` |
| `prop` | Établissements saisis à la main : cinq essais refusés | `L1-lien-nic-refuse` |
| `prop` | Chaque refus dit pourquoi, sous le champ ; rien ne s’enregistre tant qu’un NIC est refusé. | `L1-lien-nic-refuse` |
| `prop` | Autorisations de vente et caisse personnelle dans cet établissement | `L2-lien-vente` |
| `prop` | Cochée, elle vous donne dans cet établissement les autorisations de vente : créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d’avoir, vendre sans stock. | `L2-lien-vente` |
| `prop` | Vos ventes sont à votre nom, comme celles de tout vendeur, et vous avez une caisse personnelle. | `L2-lien-vente` |
| `prop` | Vous la décochez quand votre caisse y est fermée. Aucune vente réelle n’est possible avant la validation de la société. | `L2-lien-vente` |
| `prop` | Votre mot de passe | `L2-lien-vente`, `L2-lien-vente-mot-de-passe`, `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye` et 9 autres |
| `prop` | Redemandé pour cocher « Je vends moi-même ici ». | `L2-lien-vente` |
| `prop` | Votre vente | `L2-lien-vente`, `L2-lien-vente-mot-de-passe`, `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Vendez-vous vous-même dans vos établissements ? Vous pourrez le changer plus tard, un établissement après l’autre. | `L2-lien-vente`, `L2-lien-vente-mot-de-passe` |
| `prop` | Confirmez votre inscription | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Relisez : à la confirmation, votre société et votre compte sont créés. | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Société | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Propriétaire | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | L’adresse sert à se connecter une fois confirmée par un lien. | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Modifier | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Établissements | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | « Je vends moi-même ici » cochée ; décochée à la Cave du Quai | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Confirmer et envoyer le courrier recommandé | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
| `prop` | Un lien d’inscription ne vaut que 24 heures et ne sert qu’une fois. Recommencez votre demande : un nouvel e-mail vous sera envoyé. | `L4-lien-invalide` |
| `prop` | Recommencer l’inscription | `L4-lien-invalide` |
| `prop` | Me connecter | `L4-lien-invalide`, `M2-mot-de-passe-enregistre`, `M3-expert-comptable-identifiant`, `P11-adresse-confirmee`, `P12-adresse-expert-confirmee`, `P11-adresse-connexion-requise` |
| `prop` | Votre société est déjà inscrite et vous attendez un courrier ?  | `L4-lien-invalide` |
| `prop` | Il vaut une heure et ne sert qu’une fois | `M1-lien-envoye` |
| `prop` | Choisissez un nouveau mot de passe | `M1-lien-envoye` |
| `prop` | Toutes vos sessions se ferment | `M1-lien-envoye` |
| `prop` | Reconnectez-vous | `M1-lien-envoye` |
| `prop` | Avec votre identifiant ou votre adresse e-mail | `M1-lien-envoye` |
| `prop` | Rien reçu ? Regardez vos courriers indésirables, puis  | `M1-lien-envoye` |
| `prop` | redemandez un lien | `M1-lien-envoye` |
| `prop` | Adresse e-mail de connexion | `M1-mot-de-passe-oublie`, `M1-lien-attente` |
| `prop` | Celle de votre compte de propriétaire, confirmée par un lien. | `M1-mot-de-passe-oublie`, `M1-lien-attente` |
| `prop` | Envoyer le lien | `M1-mot-de-passe-oublie`, `P3-profil-changer-adresse`, `M1-lien-attente` |
| `prop` | Vous n’êtes pas le propriétaire ? Vous n’avez pas d’adresse de connexion : demandez à votre responsable, ou au propriétaire, de vous redonner l’accès. Personne ne redonne l’accès du propriétaire : s’il n’a plus son adresse, il s’adresse à l’éditeur. | `M1-mot-de-passe-oublie` |
| `prop` | Retour à la connexion | `M1-mot-de-passe-oublie`, `M2-lien-invalide`, `M1-lien-attente` |
| `prop` | Mot de passe oublié | `M1-mot-de-passe-oublie`, `M1-lien-attente` |
| `prop` | Le propriétaire reçoit un lien pour choisir un nouveau mot de passe. | `M1-mot-de-passe-oublie`, `M1-lien-attente` |
| `prop` | Un lien de mot de passe ne sert qu’une fois et expire. Le propriétaire en redemande un ; un autre compte le demande à qui gère son accès. | `M2-lien-invalide` |
| `prop` | Redemander un lien | `M2-lien-invalide` |
| `prop` | Toutes vos sessions ouvertes ont été fermées. Le propriétaire est prévenu du changement. | `M2-mot-de-passe-enregistre` |
| `prop` | Au moins 8 caractères ; ni un seul caractère répété, ni une suite de chiffres. | `M2-nouveau-mot-de-passe`, `M2-nouveau-mot-de-passe-refus` |
| `prop` | Voici votre identifiant de connexion : notez-le, vous ne le recevrez par aucun e-mail. | `M3-expert-comptable-identifiant` |
| `prop` | Votre adresse professionnelle sert à recevoir les liens de votre mot de passe ; elle ne sert jamais à vous connecter. | `M3-expert-comptable-identifiant` |
| `prop` | Le propriétaire de la société Maison Ferrand vous a ouvert un compte d’expert-comptable. Ce lien vaut 7 jours. | `M3-expert-comptable-lien` |
| `prop` | Après avoir choisi votre mot de passe, vous verrez votre identifiant de 8 chiffres : vous vous connecterez avec lui, jamais avec votre adresse e-mail. | `M3-expert-comptable-lien` |
| `prop` | Votre profil | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer` et 6 autres |
| `prop` | Dernière connexion | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer` et 6 autres |
| `prop` | Votre nom | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P6-profil-codes-de-secours` et 4 autres |
| `prop` | Nom | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P6-profil-codes-de-secours` et 4 autres |
| `prop` | Il s’affiche dans les documents que vous signez et au journal d’audit. Un changement de nom ne réécrit aucun document déjà émis. | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P6-profil-codes-de-secours` et 4 autres |
| `prop` | Enregistrer | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P6-profil-codes-de-secours` et 4 autres |
| `prop` | Confirmée par un lien le 12/10/2027. Elle sert à vous connecter et à « Mot de passe oublié ». | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer` et 3 autres |
| `prop` | Changer d’adresse | `P1-profil-proprietaire`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service` et 1 autres |
| `prop` | Mot de passe | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer` et 6 autres |
| `prop` | Modifié le 12/10/2027. Au moins 8 caractères ; ni votre identifiant, ni un seul caractère répété, ni une suite de chiffres. | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer` et 5 autres |
| `prop` | Changer le mot de passe | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer` et 6 autres |
| `prop` | Double authentification : non activée | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P9-profil-membre` et 1 autres |
| `prop` | Proposée à tout compte. Elle est exigée pour donner l’accord sur une déclaration de TVA et pour gérer le lien avec un cabinet. | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P9-profil-membre` et 1 autres |
| `prop` | Double authentification | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P6-profil-codes-de-secours` et 4 autres |
| `prop` | Mettre en service | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P9-profil-membre` et 1 autres |
| `prop` | Poste de la caisse · Lyon · Les Halles | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P6-profil-codes-de-secours` et 3 autres |
| `prop` | Ce poste | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P6-profil-codes-de-secours` et 3 autres |
| `prop` | Reconnu le 02/11/2027 par M. Joseph | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P6-profil-codes-de-secours` et 3 autres |
| `prop` | Poste du bureau · Lyon · Les Halles | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P6-profil-codes-de-secours` et 3 autres |
| `prop` | Reconnu le 14/09/2027 par C. Ferrand | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P6-profil-codes-de-secours` et 3 autres |
| `prop` | Postes reconnus | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P6-profil-codes-de-secours` et 3 autres |
| `prop` | Un poste reconnu est un ordinateur d’un établissement que le propriétaire ou un responsable a reconnu : il permet l’accès avec un identifiant pour mot de passe. Reconnaître ou retirer un poste se fait dans « Postes reconnus » de l’établissement. | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P4-profil-mot-de-passe`, `P5-profil-2fa-activer`, `P6-profil-codes-de-secours` et 3 autres |
| `prop` | Expert-comptable de la société · SAS Maison Ferrand | `P10-profil-expert-comptable` |
| `prop` | Votre adresse est confirmée | `P11-adresse-confirmee`, `P12-adresse-expert-confirmee` |
| `prop` | Confirmer votre nouvelle adresse | `P11-adresse-connexion-requise` |
| `prop` | Une nouvelle adresse attend sa confirmation : c.ferrand.nouvelle@exemple.fr. Le lien, envoyé le 03/12/2027 à 08:15, vaut jusqu’au 04/12/2027 à 08:15 ; l’adresse actuelle reste valable d’ici là. | `P2-profil-adresse-en-attente`, `P3-profil-adresse-lien-envoye` |
| `prop` | Renvoyer le lien | `P2-profil-adresse-en-attente`, `P3-profil-adresse-lien-envoye`, `T9-transmission-en-attente` |
| `prop` | Annuler le changement | `P2-profil-adresse-en-attente`, `P3-profil-adresse-lien-envoye` |
| `prop` | Nouvelle adresse e-mail de connexion | `P3-profil-changer-adresse` |
| `prop` | Un lien de confirmation, valable 24 heures, sera envoyé à la nouvelle adresse ; l’ancienne en est prévenue. Votre adresse ne changera qu’une fois ce lien suivi. | `P3-profil-changer-adresse` |
| `prop` | Changer d’adresse de connexion | `P3-profil-changer-adresse` |
| `prop` | Adresse actuelle : c.ferrand@exemple.fr | `P3-profil-changer-adresse` |
| `prop` | Vos autres sessions se ferment à l’enregistrement, et le propriétaire est prévenu du changement s’il n’est pas à l’origine du changement. | `P4-profil-mot-de-passe` |
| `prop` | FreeOTP, Aegis, Google Authenticator, Microsoft Authenticator : toute application de codes à usage unique convient. | `P5-profil-2fa-activer` |
| `prop` | Scannez ce QR code | `P5-profil-2fa-activer` |
| `prop` | Ou saisissez la clé ci-dessous, si votre application ne lit pas le QR code. | `P5-profil-2fa-activer` |
| `prop` | Clé à saisir à la main | `P5-profil-2fa-activer` |
| `prop` | Celui que l’application affiche maintenant : il confirme que le réglage est bon. | `P5-profil-2fa-activer` |
| `prop` | Ce QR code est fictif, de démonstration : il ne relie aucun compte. | `P5-profil-2fa-activer` |
| `prop` | Activer | `P5-profil-2fa-activer` |
| `prop` | Mettre en service la double authentification | `P5-profil-2fa-activer` |
| `prop` | Compte C. Ferrand | `P5-profil-2fa-activer` |
| `prop` | Gardez ces codes hors de cet ordinateur : chacun ne sert qu’une fois, et ils ne s’afficheront plus. Sans application ni code, l’accès se redonne selon les règles de l’accès redonné. | `P6-profil-codes-de-secours` |
| `prop` | Copier | `P6-profil-codes-de-secours` |
| `prop` | Imprimer | `P6-profil-codes-de-secours` |
| `prop` | Télécharger | `P6-profil-codes-de-secours` |
| `prop` | J’ai gardé ces codes en lieu sûr. | `P6-profil-codes-de-secours` |
| `prop` | Terminer | `P6-profil-codes-de-secours` |
| `prop` | Vos codes de secours | `P6-profil-codes-de-secours` |
| `prop` | La double authentification est en service | `P6-profil-codes-de-secours` |
| `prop` | Double authentification : en service | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Application d’authentification réglée le 03/12/2027. Codes de secours : 10 sur 10 disponibles. | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | En service | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Voir mes codes de secours | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Désactiver | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Appareils de confiance | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Ordinateur personnel · Firefox | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Cet appareil | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Code non redemandé jusqu’au 02/01/2028 · dernière connexion le 02/12/2027 | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Retirer | `P6-profil-codes-de-secours`, `P7-profil-2fa-en-service`, `P8-profil-2fa-desactiver` |
| `prop` | Sans double authentification, votre mot de passe seul protège ce compte. Vous ne pourrez plus donner l’accord de la société sur une déclaration de TVA ni gérer le lien avec un cabinet. | `P8-profil-2fa-desactiver` |
| `prop` | Désactiver la double authentification | `P8-profil-2fa-desactiver` |
| `prop` | Responsable · Lyon · Les Halles | `P9-profil-membre` |
| `prop` | Encore votre identifiant. | `P9-profil-membre` |
| `prop` | Votre société est suspendue | `S1-societe-suspendue` |
| `prop` | Tous vos établissements sont en lecture seule : plus aucune vente ni aucun e-mail aux clients. Vous consultez et téléchargez encore vos documents, vous gérez votre équipe, et vos clôtures, déclarations et preuves continuent jusqu’au bout. | `S1-societe-suspendue` |
| `prop` | Ce qui reste possible | `S1-societe-suspendue` |
| `prop` | Consulter et télécharger vos documents, registres et journaux. | `S1-societe-suspendue` |
| `prop` | Gérer votre équipe et fermer un établissement. | `S1-societe-suspendue` |
| `prop` | Clôturer vos caisses, déposer et faire valider vos déclarations de TVA. | `S1-societe-suspendue` |
| `prop` | Ce qui est arrêté | `S1-societe-suspendue` |
| `prop` | Créer un ticket, une facture, un avoir, un devis numéroté ou un encaissement. | `S1-societe-suspendue` |
| `prop` | Envoyer un e-mail à un client. | `S1-societe-suspendue` |
| `prop` | Créer ou rouvrir un établissement, modifier ses paramètres ou ses activités. | `S1-societe-suspendue` |
| `prop` | Une question sur la suspension ?  | `S1-societe-suspendue` |
| `prop` | Tableau de bord | `S1-societe-suspendue`, `S2-societe-resiliee`, `T3-transmission-acceptee` |
| `prop` | Atelier Morel · SIREN  | `S1-societe-suspendue`, `S2-societe-resiliee` |
| `prop` | Suspendue | `S1-societe-suspendue` |
| `prop` | Votre abonnement est résilié | `S2-societe-resiliee` |
| `prop` | La société reste en lecture seule : documents, registres et journaux se conservent 10 ans et se téléchargent. Aucune vente, aucun e-mail aux clients. | `S2-societe-resiliee` |
| `prop` | Résiliée le 30/11/2027 | `S2-societe-resiliee` |
| `prop` | Télécharger vos documents | `S2-societe-resiliee` |
| `prop` | Tous vos documents restent téléchargeables, période par période. | `S2-societe-resiliee` |
| `prop` | Télécharger les documents | `S2-societe-resiliee` |
| `prop` | Redemandé pour accepter. Il ne doit pas être égal à votre identifiant. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `prop` | Proposée par S. Haddad le 03/12/2027 à 10:05 · valable jusqu’au 04/12/2027 à 10:05 | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `prop` | Il reste 23 h 41 | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `prop` | Propriétaire aujourd’hui | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `prop` | Propriétaire demain | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `prop` | S. Haddad devient administrateur : toutes les autorisations d’établissement sauf celles de vente, toutes celles de la société ; il garde son identifiant et ne se connecte plus qu’avec lui. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `prop` | Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vous vendez. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `prop` | Vous signez les attestations à la main : seul le propriétaire qui a validé la société par le code du courrier les signe dans l’application. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `prop` | Refuser la proposition | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
| `prop` | SAS Mobile Express · SIREN  | `T1-transmission-proposition`, `T2-transmission-refus`, `T3-transmission-acceptee`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte` et 5 autres |
| `prop` | Vous refusez de devenir propriétaire de la société SAS Mobile Express. Rien ne change : S. Haddad reste propriétaire, il en est prévenu, et le lien reçu ne sert plus. | `T2-transmission-refus` |
| `prop` | Je refuse la propriété de la société. | `T2-transmission-refus` |
| `prop` | SAS Mobile Express | `T2-transmission-refus`, `T8-transmission-proposer`, `T8-transmission-proposer-refus` |
| `prop` | Votre adresse de connexion est l.fontaine@exemple.fr. L’ancien propriétaire, S. Haddad, est administrateur. | `T3-transmission-acceptee` |
| `prop` | À faire en tant que propriétaire | `T3-transmission-acceptee` |
| `prop` | Cochez « Je vends moi-même ici » | `T3-transmission-acceptee` |
| `prop` | Dans chaque établissement où vous vendez : elle se décoche à chaque transmission. | `T3-transmission-acceptee` |
| `prop` | Voir les établissements | `T3-transmission-acceptee` |
| `prop` | Signez les attestations à la main | `T3-transmission-acceptee` |
| `prop` | Elles ne se signent pas dans l’application pour un propriétaire par transmission. | `T3-transmission-acceptee` |
| `prop` | Une proposition de transmission vaut 24 heures et ne s’accepte que connecté au compte à qui elle est adressée. Demandez au propriétaire d’en faire une nouvelle. | `T4-transmission-expiree` |
| `prop` | Retour à mon espace | `T4-transmission-expiree` |
| `prop` | Vous ne pouvez pas devenir propriétaire tant que votre mot de passe est votre identifiant. Choisissez d’abord le vôtre dans votre profil, puis revenez à ce lien : il reste valable. | `T6-transmission-mot-de-passe-identifiant` |
| `prop` | La propriété ne peut pas passer maintenant : une caisse personnelle de S. Haddad est encore ouverte. Elle passera dès que toutes ses caisses seront fermées ; le lien reste valable jusqu’au 04/12/2027 à 10:05. | `T7-transmission-caisse-ouverte` |
| `prop` | Administrateur qui devient propriétaire | `T8-transmission-proposer`, `T8-transmission-proposer-refus` |
| `prop` | administrateur de tous les établissements | `T8-transmission-proposer`, `T8-transmission-proposer-refus` |
| `prop` | Pas encore d’adresse e-mail : elle est exigée pour recevoir le lien. | `T8-transmission-proposer` |
| `prop` | Un lien part à l’adresse de L. Fontaine, valable 24 heures. La propriété ne passe que quand il le suit, connecté à son compte ; jusque-là rien ne change et vous pouvez annuler. | `T8-transmission-proposer` |
| `prop` | Envoyer la proposition | `T8-transmission-proposer`, `T8-transmission-proposer-refus` |
| `prop` | Transmettre la propriété | `T8-transmission-proposer`, `T8-transmission-proposer-refus` |
| `prop` | Propriétaire de la société | `T8-transmission-proposer` |
| `prop` | Un seul propriétaire par société, même avec plusieurs associés. | `T8-transmission-proposer` |
| `prop` | Administrateur de tous les établissements | `T8-transmission-proposer-refus` |
| `prop` | administrateur de Fort-de-France | `T8-transmission-proposer-refus` |
| `prop` | Proposition envoyée à L. Fontaine | `T9-transmission-en-attente` |
| `prop` | En attente de son acceptation | `T9-transmission-en-attente` |
| `prop` | Le lien vaut jusqu’au 04/12/2027 à 10:05 | `T9-transmission-en-attente` |
| `prop` | La propriété passe | `T9-transmission-en-attente` |
| `prop` | S. Haddad devient administrateur | `T9-transmission-en-attente` |
| `prop` | Transmission de la propriété | `T9-transmission-en-attente` |
| `prop` | En attente | `T9-transmission-en-attente` |
| `prop` | Une transmission est en attente | `T9-transmission-en-attente` |
| `prop` | Rien ne change tant que L. Fontaine n’a pas suivi le lien : vous restez propriétaire, avec tous vos droits. | `T9-transmission-en-attente` |
| `prop` | Où en est la proposition | `T9-transmission-en-attente` |
| `prop` | Annuler la transmission | `T9-transmission-en-attente` |
| `prop` | Inscription confirmée | `V1-premieres-etapes`, `V2-verification-attente`, `V3-verification-valide`, `V4-verification-expire-bientot`, `V5-nouveau-courrier` |
| `prop` | Brasserie du Quai · 2 établissements, le 03/12/2027 à 09:41 | `V1-premieres-etapes` |
| `prop` | Fait | `V1-premieres-etapes` |
| `prop` | Courrier recommandé envoyé | `V1-premieres-etapes`, `V2-verification-attente`, `V3-verification-valide`, `V4-verification-expire-bientot`, `V5-nouveau-courrier` |
| `prop` | Au représentant légal, à l’adresse officielle du siège, le 03/12/2027 | `V1-premieres-etapes` |
| `prop` | Il valide la société : valable jusqu’au 02/01/2028 | `V1-premieres-etapes` |
| `prop` | Saisir le code | `V1-premieres-etapes`, `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces` et 1 autres |
| `prop` | Vérifier vos établissements | `V1-premieres-etapes` |
| `prop` | Leur contrôle au répertoire Sirene, leurs activités et leur vente | `V1-premieres-etapes` |
| `prop` | À faire | `V1-premieres-etapes` |
| `prop` | Créer votre équipe | `V1-premieres-etapes` |
| `prop` | Administrateurs, responsables, vendeurs et observateurs | `V1-premieres-etapes` |
| `prop` | Choisir le régime de TVA de la société | `V1-premieres-etapes` |
| `prop` | Exigé avant la première vente d’un établissement en métropole | `V1-premieres-etapes` |
| `prop` | Bienvenue dans PILIQI | `V1-premieres-etapes` |
| `prop` | Brasserie du Quai · SIREN  | `V1-premieres-etapes` |
| `prop` | Votre société attend le code de son courrier recommandé | `V1-premieres-etapes` |
| `prop` | Vous la configurez dès maintenant : identité, établissements, équipe, catalogue. Aucune vente, facture, avoir, paiement, devis numéroté, PDF de document ni e-mail à un client n’est possible avant la validation. | `V1-premieres-etapes` |
| `prop` | 03/12/2027 · au nom du représentant légal | `V2-verification-attente` |
| `prop` | Remise contre signature | `V2-verification-attente` |
| `prop` | En attente · le code vaut jusqu’au 02/01/2028 | `V2-verification-attente` |
| `prop` | Saisie du code | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `prop` | Elle valide la société | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `prop` | Où en est votre courrier | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | Destinataire du courrier | `V2-verification-attente`, `V5-nouveau-courrier` |
| `prop` | Président de la SAS Brasserie du Quai | `V2-verification-attente`, `V5-nouveau-courrier` |
| `prop` | Nom lu au registre national des entreprises (INPI) ; adresse officielle du siège. Remise contre signature au destinataire en personne. | `V2-verification-attente`, `V5-nouveau-courrier` |
| `prop` | Le code est à usage unique. Il vaut 30 jours. | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `prop` | Contrôlé au répertoire Sirene | `V2-verification-attente` |
| `prop` | Contrôle en attente | `V2-verification-attente` |
| `prop` | Contrôle des établissements | `V2-verification-attente` |
| `prop` | Chaque établissement est contrôlé au répertoire Sirene avant toute vente. | `V2-verification-attente` |
| `prop` | À partir du  | `V2-verification-attente` |
| `prop` | Un nouveau courrier recommandé | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `prop` | Un seul peut être demandé, au plus tôt 15 jours après le premier : le premier code ne vaut plus. | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier` |
| `prop` | Des pièces pour l’éditeur | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `prop` | Après le nouveau courrier | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V8-piece-deposee` |
| `prop` | L’éditeur traite votre cas à la main, sur pièces ; elles sont effacées dès sa décision. | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `prop` | Le courrier n’arrive pas ? | `V2-verification-attente`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `prop` | En attente du code | `V2-verification-attente` |
| `prop` | Vérification de la société | `V2-verification-attente`, `V3-verification-valide`, `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces` et 1 autres |
| `prop` | Remis au représentant légal | `V3-verification-valide` |
| `prop` | 06/12/2027 | `V3-verification-valide` |
| `prop` | Code saisi : société validée | `V3-verification-valide` |
| `prop` | 06/12/2027 à 10:12 · par É. Garnier | `V3-verification-valide` |
| `prop` | Votre société est validée | `V3-verification-valide` |
| `prop` | Les ventes, factures et encaissements réels sont ouverts dans vos établissements. | `V3-verification-valide` |
| `prop` | Votre courrier | `V3-verification-valide` |
| `prop` | Ce que la validation ouvre | `V3-verification-valide` |
| `prop` | Les tickets, factures, avoirs, paiements et devis numérotés de vos établissements. | `V3-verification-valide` |
| `prop` | Le PDF des documents et leur envoi par e-mail aux clients. | `V3-verification-valide` |
| `prop` | La signature des attestations dans l’application, réservée à vous. | `V3-verification-valide` |
| `prop` | Validée le 06/12/2027 | `V3-verification-valide` |
| `prop` | Code non saisi | `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | Il vaut jusqu’au 05/12/2027, dans 2 jours | `V4-verification-expire-bientot`, `V5-nouveau-courrier` |
| `prop` | Le code de votre courrier expire dans 2 jours | `V4-verification-expire-bientot`, `V5-nouveau-courrier` |
| `prop` | Sans code le 05/12/2027, l’inscription est close et le SIREN libéré. Demandez un nouveau courrier maintenant si le premier n’est pas arrivé. | `V4-verification-expire-bientot`, `V5-nouveau-courrier` |
| `prop` | Possible | `V4-verification-expire-bientot`, `V5-nouveau-courrier`, `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | Expire le 05/12/2027 | `V4-verification-expire-bientot`, `V5-nouveau-courrier` |
| `prop` | Envoyer un nouveau courrier | `V5-nouveau-courrier` |
| `prop` | Demander un nouveau courrier | `V5-nouveau-courrier` |
| `prop` | Garage Lambert · SIREN  | `V5-nouveau-courrier` |
| `prop` | Premier courrier envoyé | `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | 30/10/2027 · son code ne vaut plus | `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | Nouveau courrier envoyé | `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `prop` | 15/11/2027 · le seul permis | `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | Il vaut jusqu’au 15/12/2027 | `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | Déjà demandé | `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `prop` | Le nouveau courrier est parti le 15/11/2027 : aucun autre ne peut être demandé. | `V6-courrier-epuise`, `V7-depot-de-pieces`, `V8-piece-deposee` |
| `prop` | Dernier courrier envoyé | `V6-courrier-epuise`, `V7-depot-de-pieces` |
| `prop` | Extrait Kbis ou extrait du registre national des entreprises | `V7-depot-de-pieces` |
| `prop` | Pièce d’identité du représentant légal | `V7-depot-de-pieces` |
| `prop` | PDF · 212 Ko · prêt à être déposé | `V7-depot-de-pieces` |
| `prop` | Formats acceptés : PDF, JPG, PNG, 10 Mo au plus. Le fichier est contrôlé par un antivirus avant d’être gardé. | `V7-depot-de-pieces` |
| `prop` | Déposer la pièce | `V7-depot-de-pieces` |
| `prop` | Librairie Vasseur · SIREN  | `V7-depot-de-pieces` |
| `prop` | Pièce déposée | `V8-piece-deposee` |
| `prop` | 03/12/2027 · extrait Kbis | `V8-piece-deposee` |
| `prop` | L’éditeur traite votre cas | `V8-piece-deposee` |
| `prop` | Il vous écrit : seul le code d’un courrier valide la société | `V8-piece-deposee` |
| `prop` | Où en est votre dossier | `V8-piece-deposee` |
| `prop` | Pièces déposées | `V8-piece-deposee` |
| `prop` | Cette inscription est close | `X1-inscription-close` |
| `prop` | Le code du courrier recommandé n’a pas été saisi dans les 30 jours : l’inscription de Garage Lambert, SIREN  | `X1-inscription-close` |
| `prop` | , est close le 05/12/2027 et son SIREN est libéré. | `X1-inscription-close` |
| `prop` | Votre compte reste dans l’inscription close : vous ne vous connectez plus qu’avec votre identifiant. | `X1-inscription-close` |
| `prop` | Votre adresse e-mail n’est plus une adresse de connexion : elle peut servir à une nouvelle inscription. | `X1-inscription-close` |
| `prop` | Aucune vente ni aucun document n’a été créé : rien n’est à conserver. | `X1-inscription-close` |
| `prop` | Inscrire la société de nouveau | `X1-inscription-close` |
| `prop` | Me déconnecter | `X1-inscription-close`, `D5-2fa-obligatoire`, `M4-premier-mot-de-passe` |
