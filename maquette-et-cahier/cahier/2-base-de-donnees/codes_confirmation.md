# codes_confirmation

- Niveau : Société
- Partie : societe/verification
- Reprend : `database/migrations/2026_10_02_100013_create_codes_confirmation_table.php`
- Rôle : un courrier recommandé et son code à usage unique, pour vérifier la société, qui le demande en s'abonnant, ou pour une procédure de l'éditeur.
- Règles : inscription-et-verification.md:25-31,33,35,37,39,43,59, connexion-et-securite.md:27,37, isolation-et-lectures.md:70, administration-de-l-editeur.md:49,50, emails-audit-fichiers.md:110,111,112, conservation-et-effacements.md:33,51
- Lecture : société où `motif = 'verification'` — le courrier d'une libération nomme l'entreprise dont le SIREN ou le SIRET a été pris, que la société n'apprend jamais ; celui d'une récupération part au représentant légal sans que la société le sache, qui apprend la procédure, son code saisi, par `recuperations_propriete` ; sans opérateur dans le contexte, ces lignes ne s'écrivent que par `saisir_le_code_d_une_procedure`, `suivre_un_courrier` et `clore_une_recuperation`
- Droits : ajouter, modifier (code_hache, voie, reference_envoi, envoye_le, expire_le, remis_le, retourne_le, utilise_le, saisi_par_id, saisi_par_nom, procedure_faite_le, annule_le)
- Formulaire : reference_envoi
- Conservation : cinq ans après la fin de la relation ou la clôture de l'inscription (`societes.verification_conservee_jusqu_au`), puis supprimé par la fonction des effacements ; le code d'une récupération se supprime avec sa procédure si le terme de celle-ci vient avant ; l'empreinte du code se vide trente jours après son usage, son remplacement ou sa fin

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| motif | liste(verification, liberation_siren, liberation_siret, recuperation) | non | — | vérification de la société, libération d'un SIREN ou d'un SIRET pris à tort, ou récupération et transfert forcé de la propriété |
| recuperation_id | → recuperations_propriete | oui | — | procédure de récupération ou de transfert forcé que ce code fait avancer |
| siren | texte(9,9) | non | — | SIREN de l'entreprise à qui part le courrier, saisi sur la page du code |
| siret | texte(14,14) | oui | — | SIRET à libérer |
| destinataire | texte(1,255) | non | — | représentant légal à qui la lettre est adressée ; pour une personne morale dirigeante, à l'attention de son représentant |
| denomination | texte(1,255) | non | — | dénomination imprimée sur la lettre |
| adresse | texte(1,255) | non | — | voie du siège |
| complement_adresse | texte(1,255) | oui | — | complément de cette adresse |
| code_postal | texte(1,10) | non | — | code postal du siège |
| ville | texte(1,100) | non | — | commune du siège |
| source_adresse | liste(rne, sirene, extrait) | non | — | registre national des entreprises, répertoire Sirene, ou extrait déposé et examiné par l'éditeur ; la lettre le dit |
| diffusion_partielle | booléen | non | false | unité en diffusion partielle : avant la validation, la page ne montre que le destinataire et la commune |
| code_hache | texte(1,255) | oui | — | secret : empreinte argon2id du code, avec son propre sel ; vidée trente jours après son terme |
| voie | liste(interface, guichet) | non | interface | par l'interface de La Poste, ou au guichet par l'éditeur quand elle refuse l'adresse |
| reference_envoi | texte(1,100) | oui | — | numéro du recommandé |
| envoye_le | instant | oui | — | départ de la lettre ; vide tant que La Poste ne l'a pas acceptée |
| expire_le | instant | oui | — | fin du code, trente jours après le départ |
| remis_le | instant | oui | — | avis de réception : remise contre signature |
| retourne_le | instant | oui | — | lettre revenue sans avoir été remise |
| utilise_le | instant | oui | — | saisie du bon code |
| saisi_par_id | → users | oui | — | pour une vérification : compte de la personne qui a saisi le code, devenue propriétaire |
| saisi_par_nom | texte(1,255) | oui | — | son nom à cet instant |
| procedure_faite_le | instant | oui | — | libération faite par l'éditeur sur la preuve de ce code |
| annule_le | instant | oui | — | remplacement par un nouveau courrier, clôture de l'inscription ou abandon de la procédure |
| demande_par_id | → users | oui | — | propriétaire qui a demandé ce courrier ; vide pour un courrier de l'éditeur |

- Unique : `codes_confirmation_un_actif` : (societe_id, motif, siret) où `utilise_le IS NULL AND annule_le IS NULL` nuls égaux
- Contrôle : `codes_confirmation_siren_forme` : `siren ~ '^[0-9]{9}$'` — neuf chiffres
- Contrôle : `codes_confirmation_siret_a_liberer` : `(motif = 'liberation_siret') = (siret IS NOT NULL) AND (siret IS NULL OR (siret ~ '^[0-9]{14}$' AND left(siret, 9) = siren))` — le SIRET de l'entreprise à qui part le courrier
- Contrôle : `codes_confirmation_procedure_visee` : `(motif = 'recuperation') = (recuperation_id IS NOT NULL)` — une récupération a sa procédure
- Contrôle : `codes_confirmation_envoi_entier` : `num_nonnulls(envoye_le, expire_le, reference_envoi) IN (0, 3) AND (expire_le IS NULL OR expire_le > envoye_le)` — une lettre partie a son numéro et la fin de son code
- Contrôle : `codes_confirmation_suivi_apres_envoi` : `num_nonnulls(remis_le, retourne_le) <= 1 AND (num_nonnulls(remis_le, retourne_le, utilise_le) = 0 OR envoye_le IS NOT NULL)` — remise, retournée ou en chemin
- Contrôle : `codes_confirmation_code_a_envoyer` : `code_hache IS NOT NULL OR envoye_le IS NOT NULL OR annule_le IS NOT NULL` — une lettre qui attend son départ a son code
- Contrôle : `codes_confirmation_une_issue` : `num_nonnulls(utilise_le, annule_le) <= 1 AND (utilise_le IS NULL OR (utilise_le >= envoye_le AND utilise_le <= expire_le))` — un code sert une fois, à temps, ou s'annule
- Contrôle : `codes_confirmation_saisie_entiere` : `(motif = 'verification' AND utilise_le IS NOT NULL) = (saisi_par_id IS NOT NULL) AND (saisi_par_id IS NULL) = (saisi_par_nom IS NULL)` — par qui et quand la société a été vérifiée
- Contrôle : `codes_confirmation_procedure_prouvee` : `procedure_faite_le IS NULL OR (motif IN ('liberation_siren', 'liberation_siret') AND utilise_le IS NOT NULL)` — une libération suit la saisie de son code
- Index : (societe_id, motif, created_at DESC, id DESC) — page « Vérification » : courriers de la société, le dernier d'abord
- Index : (siren, motif) où `utilise_le IS NULL AND annule_le IS NULL` — page du code : codes actifs du SIREN saisi, lus par sa fonction avant tout contexte
- Index : (envoye_le) où `voie = 'interface' AND envoye_le IS NOT NULL AND remis_le IS NULL AND retourne_le IS NULL` — tâche qui suit la remise de chaque lettre
- Index : (expire_le) où `utilise_le IS NULL AND annule_le IS NULL` — tâche qui clôt une inscription sans code et abandonne une procédure
- Index : (utilise_le) où `motif IN ('liberation_siren', 'liberation_siret') AND utilise_le IS NOT NULL AND procedure_faite_le IS NULL` — file « À traiter » de l'éditeur : codes saisis dont la libération reste à faire
- Index : (societe_id, expire_le) où `code_hache IS NOT NULL` — tâche qui vide les empreintes trente jours après leur terme
- Figé : toujours : motif, recuperation_id, siren, siret, destinataire, denomination, adresse, complement_adresse, code_postal, ville, source_adresse, diffusion_partielle, demande_par_id — une lettre ne se réécrit pas
- Figé : quand `envoye_le IS NOT NULL` : voie, reference_envoi, envoye_le, expire_le — un départ est définitif
- Figé : quand `remis_le IS NOT NULL OR retourne_le IS NOT NULL` : remis_le, retourne_le — l'avis de réception est une preuve
- Figé : quand `utilise_le IS NOT NULL OR annule_le IS NOT NULL` : utilise_le, saisi_par_id, saisi_par_nom, annule_le — une issue est définitive
- Figé : quand `code_hache IS NULL` : code_hache — une empreinte vidée ne revient pas
- Figé : quand `procedure_faite_le IS NOT NULL` : procedure_faite_le — un code ne prouve qu'une libération
