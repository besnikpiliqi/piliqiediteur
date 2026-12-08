# Rapport : naissance de `cahier/6` (module 1) et contrôle C11

Copie de travail : `/tmp/claude-0/s/776445562285/scratchpad/cahier6/copie`, branche `travail-cahier6-module-1`, tête `81432ab8`. Rien n'est commité ni poussé.

## Ce qui est écrit

- `maquette-et-cahier/cahier/6-correspondance-base-maquette.md` (nouveau, 172 Ko), au format du plan, 1.19 :
  - « Lire ce tableau » : les colonnes, les natures et les huit raisons, le nommage des tests.
  - « Compte » : les lignes par partie, par table et par nature.
  - Quatre sections de partie (1, 2, 6 et 12 de `cahier/2`), chacune avec ses tables, le lot de `cahier/5` qui les crée, la classe de leurs tests de PILIQI, puis une ligne par règle : 140 lignes, une par règle des 19 tables en service, aucune ligne regroupant plusieurs règles.
  - « Comportement du serveur de la maquette » : 8 lignes (demande répétée et jeton, E1, E3, E2, aucune sortie d'`id`, N2, session et autorisation relues dans la transaction, refus de la base), chacune avec l'endroit du plan, de `cahier/5` ou « `cahier/5` ne le place pas », ses tests de la maquette et ses tests de PILIQI.
  - « Ce que la maquette ne prouve pas » : 8 points, puis la liste des 11 tests du groupe `concurrence` nommés dans le fichier.
  - « Ce que les règles disent que la base refuse » : 30 phrases citées mot pour mot depuis `/home/user/piliqiediteur/.claude/rules/` et `CLAUDE.md` (24 tenues, 6 écarts).
  - « Démonstration seule ».
  - « Écarts à corriger » : refus sans règle, réactions sans test du geste, phrases sans règle, classements à préciser.
- Le fichier est produit par un générateur du bloc-notes, `/tmp/claude-0/s/776445562285/scratchpad/cahier6/generer_cahier6.py`, hors du dépôt. Avant d'écrire, il vérifie tout le texte :
  - chaque test cité existe sous ce nom exact (noms relevés par `node --test`) ;
  - chaque clé de message est au catalogue ;
  - chaque `table.règle` est dans `SCHEMA` ;
  - chaque phrase est une sous-chaîne exacte du fichier de règles de l'éditeur ;
  - chaque clé `refus.*` et `page.*` du catalogue est classée une seule fois : colonne Message, tenue ailleurs, sans règle, ou hors liste.
- Les tests de PILIQI suivent `cahier/5`, 2.4 et 2.8 : `tests/Feature/<Domaine>/ReglesDeLaBase/<Modèle>Test` · `test_<règle>`, un test par règle, puis les tests des gestes, ceux du groupe `concurrence` marqués. Ils n'existent pas encore.

## Compteurs

- Par partie et par table :
  - partie 1 : 107 lignes (`societes` 10, `regimes_tva_societe` 11, `etablissements` 21, `users` 14, `identifiants` 10, `sirets_etablissements` 7, `periodes_activite` 7, `affectations` 11, `autorisations_affectations` 5, `autorisations_societe` 5, `referentiel_autorisations_etablissement` 2, `referentiel_autorisations_societe` 1, `sequences_documents` 3) ;
  - partie 2 : 24 lignes (`journal_audit` 11, `tetes_journal_audit` 7, `traces_audit` 6) ;
  - partie 6 : 4 lignes (`actions_traitees` 4) ;
  - partie 12 : 5 lignes (`actions_traitees_de_la_societe` 4, `notifications` 1).
- Par nature, 140 en tout :
  - métier : 3 ;
  - structure · précontrôle : 12 ;
  - structure par raison : désignation 23, référence lue 31, valeur du code 15, préparée par le geste 7, figée 3, jamais supprimée 20, hors du module 23, référentiel 3.
- Ces natures transcrivent exactement l'ancienne `REGLES_AU_MESSAGE_GENERIQUE` (137 entrées). La relecture de `cahier/6` par le nouveau `verifier.py` redonne ce dictionnaire à l'identique (`/tmp/claude-0/s/776445562285/scratchpad/cahier6/preuve_equivalence.py` : « égales : True »). L'ancien C6 et le nouveau passent tous deux sur la maquette.
- Par section :
  - comportement du serveur : 8 ;
  - ne prouve pas : 8 points et 11 tests `concurrence` ;
  - phrases : 30 (achats-et-stock 9, cabinets 4, caisse-et-clotures 1, catalogue 1, charges-et-tva 4, comptes-et-equipe 3, societe-et-etablissements 6, CLAUDE.md 2) ;
  - démonstration seule : 6 entrées ;
  - écarts : 45 clés de refus sans règle (plus 6 clés tenues par une règle sans être dans la colonne Message), 14 réactions sans test du geste, 6 phrases sans règle, 7 classements à préciser.

## Écarts et corrections proposées (repris de `cahier/6`)

Chaque écart avec sa correction proposée ; aucun n'est corrigé dans ce fichier.

#### Refus de la maquette sans règle de la base

Les refus de la maquette que tient une règle de la base sont ceux de la colonne Message, et ceux-ci, qu'une règle tient sans être dans la colonne :

- `refus.autorisations.jamais_au_vendeur` : `autorisations_affectations.autorisations_affectations_sans_responsable`, `affectations.affectations_coherentes_avec_le_role`.
- `refus.autorisations.notes_de_frais_de_l_observateur` : `autorisations_affectations.autorisations_affectations_sans_responsable`, `affectations.affectations_coherentes_avec_le_role`.
- `refus.comptes.role_fixe` : `users.users_expert_comptable_de_sa_declaration`.
- `refus.comptes.pas_de_membre_dans_un_cabinet` : `users.users_role_coherent_avec_les_droits`.
- `refus.administrateurs.pas_dans_un_cabinet` : `users.users_role_coherent_avec_les_droits`.
- `refus.autorisations.compte_sans_autorisations` : `users.users_role_coherent_avec_les_droits`, `affectations.affectations_coherentes_avec_le_role`.

Chaque autre clé de refus du catalogue, sauf `refus.base.structure` (erreur technique) et `refus.base.quota` (démonstration seule), n'a pas de règle de la base :

| Clé | Message | Correction proposée |
| --- | --- | --- |
| `refus.etablissements.code_invalide` | Le code de l’établissement compte de 2 à 10 lettres ou chiffres. | contrainte `etablissements_code_forme` : `code ~ '^[A-Z0-9]{2,10}$'` |
| `refus.etablissements.siret_invalide` | Ce SIRET n’est pas valide. | contrainte `etablissements_siret_forme` : `siret ~ '^[0-9]{14}$'` ; la clé de contrôle reste au geste |
| `refus.etablissements.siret_hors_du_siren` | Ce SIRET n’est pas un établissement de votre société : il ne commence pas par son SIREN. | déclencheur `etablissements_siret_du_siren` : le SIRET commence par le SIREN de la société |
| `refus.etablissements.nom_obligatoire` | Le nom de l’établissement est obligatoire. | contrainte `etablissements_nom_non_vide` : `btrim(nom) <> ''` |
| `refus.etablissements.ville_obligatoire` | La ville est obligatoire. | contrainte `etablissements_ville_non_vide` : `btrim(ville) <> ''` |
| `refus.etablissements.adresse_invalide` | L’adresse compte au plus 255 caractères. | aucune règle à ajouter : la longueur est celle du type `varchar(255)` de la colonne, que PostgreSQL tient ; l'écrire dans `cahier/6` |
| `refus.etablissements.mention_obligatoire` | Cette mention est obligatoire et compte au plus 500 caractères. | contrainte `etablissements_mentions_non_vides` : chaque mention non vide, de 500 caractères au plus |
| `refus.etablissements.code_postal_invalide` | Le code postal compte 5 chiffres. | contrainte `etablissements_code_postal_forme` : `code_postal ~ '^[0-9]{5}$'` |
| `refus.etablissements.commune_invalide` | Le code de la commune n’est pas valide. | contrainte `etablissements_code_commune_forme` : un code commune vide, ou de cinq chiffres, ou 2A ou 2B suivi de trois chiffres |
| `refus.etablissements.commune_et_code_postal` | La commune et le code postal ne sont pas dans le même territoire. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (`etablissements_territoire_connu` tient le territoire écrit) |
| `refus.etablissements.email_invalide` | L’adresse e-mail n’est pas valide. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte |
| `refus.etablissements.telephone_invalide` | Le numéro de téléphone n’est pas valide. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte |
| `refus.etablissements.delais_de_relance` | Indiquez de 1 à 5 délais de relance, de 1 à 365 jours, chacun plus long que le précédent. | déclencheur `etablissements_delais_relance_forme` : de 1 à 5 entiers croissants, de 1 à 365 |
| `refus.etablissements.ferme` | Cet établissement est fermé. | déclencheur `etablissements_ferme_en_lecture_seule` : un établissement fermé ne change plus, hors sa réouverture (`cahier/5`, L11) |
| `refus.etablissements.deja_ferme` | Cet établissement est déjà fermé. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (transition sans objet) |
| `refus.etablissements.ne_se_rouvre_pas` | Cet établissement ne se rouvre pas. | déclencheur `etablissements_cede_ne_se_rouvre_pas` : un établissement fermé pour une cession ne revient jamais à « actif » |
| `refus.etablissements.adresse_du_repertoire` | L’adresse, la commune et le code postal de l’établissement sont ceux du répertoire Sirene : ils ne se modifient pas ici. Un déménagement passe par un changement de SIRET. | déclencheur `etablissements_adresse_du_repertoire` : l'adresse, la commune et le code postal ne changent que pour un établissement en diffusion partielle |
| `refus.societe.pas_active` | La société n’est pas active. | gardes du statut de la société, à écrire avec les statuts (module 2) : rien ne se crée ni ne se rouvre dans une société qui n'est pas active |
| `refus.comptes.etablissement_ferme` | Cet établissement est fermé : son équipe ne change plus. | déclencheur `affectations_dans_un_etablissement_ouvert` : l'équipe d'un établissement fermé ne change plus |
| `refus.comptes.nom_obligatoire` | Le nom est obligatoire. | contrainte `users_nom_non_vide` : `btrim(name) <> ''` |
| `refus.comptes.meme_role` | Ce compte a déjà ce rôle. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (transition sans objet) |
| `refus.comptes.deja_retire` | Ce compte est retiré. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (transition sans objet) |
| `refus.comptes.pas_retire` | Ce compte n’est pas retiré. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (transition sans objet) |
| `refus.comptes.pas_suspendu` | Ce compte n’est pas suspendu. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (transition sans objet) |
| `refus.comptes.pas_actif` | Ce compte n’est pas actif. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (état du compte) |
| `refus.comptes.deja_responsable` | Ce compte est déjà responsable de son établissement. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (transition sans objet) |
| `refus.comptes.aucune_nomination_en_attente` | Aucune nomination de ce compte n’attend votre décision. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (transition sans objet) |
| `refus.comptes.pas_un_membre` | Seul un compte d’un établissement peut être nommé responsable. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (chemin du geste) |
| `refus.comptes.nommer_par_son_geste` | Un vendeur ou un observateur devient responsable par « Nommer responsable ». | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (chemin du geste) |
| `refus.comptes.present_obligatoire` | L’accès de ce compte se redonne seulement en sa présence, avec un mot de passe qu’il choisit. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (saisie du geste) |
| `refus.administrateurs.portee_vide` | Choisissez au moins un établissement. | déclencheur différé `users_administrateur_avec_une_portee` : un administrateur a au moins une affectation à la fin de la transaction |
| `refus.administrateurs.parametres_avec_tous` | Seul un administrateur de tous les établissements peut gérer les paramètres de la société. | déclencheur `autorisations_societe_parametres_avec_tous` : `societe.parametres.gerer` seulement pour un administrateur affecté à tous les établissements |
| `refus.mot_de_passe.trop_court` | Le mot de passe doit compter au moins 8 caractères. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (la base ne garde que l'empreinte du mot de passe) |
| `refus.mot_de_passe.identifiant` | Le mot de passe ne doit être ni votre identifiant, ni le contenir. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (la base ne garde que l'empreinte du mot de passe) |
| `refus.mot_de_passe.repete` | Le mot de passe ne doit pas être un seul caractère répété. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (la base ne garde que l'empreinte du mot de passe) |
| `refus.mot_de_passe.suite` | Le mot de passe ne doit pas être une suite de chiffres. | contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte (la base ne garde que l'empreinte du mot de passe) |
| `refus.mot_de_passe.incorrect` | Le mot de passe est incorrect. | contrôle de la connexion : PILIQI le tient par son authentification (`cahier/5`, 2.6 et L07), sans règle de la base, qui ne garde que l'empreinte du mot de passe |
| `refus.autorisation` | Votre compte n’a pas l’autorisation « :autorisation ». | contrôle d'autorisation ou de portée : PILIQI le tient par ses policies et ses scopes (`cahier/5`, L04, L06), sans règle de la base |
| `page.introuvable` | Page introuvable. | contrôle d'autorisation ou de portée : PILIQI le tient par ses policies et ses scopes (`cahier/5`, L04, L06), sans règle de la base |
| `page.pas_ouverte` | Cette page n’est pas ouverte à votre compte. | contrôle d'autorisation ou de portée : PILIQI le tient par ses policies et ses scopes (`cahier/5`, L04, L06), sans règle de la base |
| `refus.connexion.impossible` | Ce compte ne peut pas se connecter. | contrôle de la connexion : PILIQI le tient par son authentification (`cahier/5`, 2.6 et L07), sans règle de la base, qui ne garde que l'empreinte du mot de passe |
| `refus.autorisations.au_dela_des_siennes` | Un responsable ne coche que les autorisations qu’il a lui-même. | contrôle d'autorisation ou de portée : PILIQI le tient par ses policies et ses scopes (`cahier/5`, L04, L06), sans règle de la base |
| `refus.comptes.decision_du_proprietaire` | Le propriétaire a décidé du statut de ce compte : lui seul peut le changer. | contrôle d'autorisation ou de portée : PILIQI le tient par ses policies et ses scopes (`cahier/5`, L04, L06), sans règle de la base |
| `refus.comptes.ni_soi_ni_le_proprietaire` | Ce geste ne vise ni votre propre compte, ni celui du propriétaire. | contrôle d'autorisation ou de portée : PILIQI le tient par ses policies et ses scopes (`cahier/5`, L04, L06), sans règle de la base |
| `refus.comptes.acces_du_proprietaire` | L’accès du propriétaire ne se redonne pas ici. | contrôle d'autorisation ou de portée : PILIQI le tient par ses policies et ses scopes (`cahier/5`, L04, L06), sans règle de la base |

#### Réactions sans test du geste

Ces règles ont leurs tests dans `regles.test.js`, mais aucun test de la maquette ne vérifie ce que le geste écrit :

| Règle | Table | Correction proposée |
| --- | --- | --- |
| `etablissements_societe_id_foreign` | etablissements | ajouter au scénario « établissement : SIRET avec des espaces » la vérification de societe_id, celle du compte connecté. |
| `etablissements_motif_fermeture_connu` | etablissements | ajouter le scénario d'une fermeture au motif forgé (« cession », « autre ») : refus.base.structure, rien d'écrit. |
| `users_societe_id_foreign` | users | ajouter aux scénarios de création d'un compte la vérification de societe_id, celle du compte connecté. |
| `users_societe_id_cree_par_foreign` | users | ajouter aux scénarios de création d'un compte la vérification de cree_par, le compte connecté. |
| `users_societe_id_acces_redonne_par_foreign` | users | ajouter au scénario « accès : les sessions du compte se ferment » la vérification de acces_redonne_par, le compte connecté. |
| `identifiants_societe_id_foreign` | identifiants | ajouter à « l'inscription du jeton et l'identifiant créé gardent le jeton et l'empreinte de la demande » la vérification de societe_id de l'identifiant. |
| `sirets_etablissements_societe_id_foreign` | sirets_etablissements | ajouter au scénario « établissement : SIRET avec des espaces » la vérification de societe_id de la réservation. |
| `periodes_activite_ouverte_par_foreign` | periodes_activite | ajouter aux scénarios de création et de réouverture la vérification de ouverte_par, le compte connecté. |
| `periodes_activite_fermee_par_foreign` | periodes_activite | ajouter au scénario « fermeture : la période d'activité ouverte se ferme » la vérification de fermee_par, le compte connecté. |
| `affectations_societe_id_foreign` | affectations | ajouter aux scénarios de création d'un compte la vérification de societe_id de l'affectation. |
| `affectations_societe_id_nomme_par_foreign` | affectations | ajouter aux scénarios de création et de nomination la vérification de nomme_par, le compte connecté. |
| `autorisations_affectations_autorisation_foreign` | autorisations_affectations | ajouter le scénario d'une case forgée hors du référentiel : refus.base.structure, rien d'écrit. |
| `autorisations_societe_societe_id_foreign` | autorisations_societe | ajouter au scénario « administrateur : paramètres de la société avec l'accès à tous » la vérification de societe_id de l'autorisation. |
| `autorisations_societe_autorisation_foreign` | autorisations_societe | ajouter le scénario d'une autorisation de société forgée hors du référentiel : refus.base.structure, rien d'écrit. |

#### Phrases des règles sans règle de la base

| Fichier | Phrase | Correction proposée |
| --- | --- | --- |
| `achats-et-stock.md` | « Seul un produit suivi en stock a des mouvements : la base refuse tout mouvement d'un article fabriqué ou préparé par l'entreprise » | aucune règle de `cahier/2` ne refuse encore le mouvement de stock d'un article fabriqué ou préparé ; le plan (module 5) ajoute la colonne `suivi_stock` de `produits` et la clé de `mouvements_stock` vers `produits (etablissement_id, id, suivi_stock)`, report des types d'activité (`cahier/5`, 1.2). |
| `cabinets.md` | « Ils ne saisissent rien dans un établissement (ni vente, ni achat, ni fournisseur, ni inventaire, ni produit, ni réglage), et la base le refuse. » | ni produit (`produits`) ni réglage (`etablissements`) n'a de garde de son auteur dans `cahier/2`. |
| `cabinets.md` | « la base refuse une déclaration dans une société qui attend son code » | aucune règle de `cahier/2` ne le dit ; `liens_cabinet_declaration_sans_compte_ouvert`, sans description, est à relire au module 14. |
| `cabinets.md` | « c'est un membre du cabinet ou le propriétaire dont la qualité d'expert-comptable inscrit ou de salarié autorisé est vérifiée et en cours, et la base refuse tout autre, stagiaire et professionnel à accès partiel compris » | la qualité vérifiée et en cours, et le signataire unique du dossier, n'ont pas de règle dans `cahier/2`. |
| `catalogue.md` | « il n'a jamais de stock : la base refuse tout mouvement de stock pour lui » | aucune règle de `cahier/2` ne refuse encore le mouvement de stock d'un article fabriqué ou préparé ; le plan (module 5) ajoute la colonne `suivi_stock` de `produits` et la clé de `mouvements_stock` vers `produits (etablissement_id, id, suivi_stock)`, report des types d'activité (`cahier/5`, 1.2). |
| `charges-et-tva.md` | « la note porte son jeton de demande répétée, s'inscrit au journal d'audit de la société et ne s'efface jamais (la base le garantit) » | la CA3 notée n'a pas encore de table dans `cahier/2` (module 10). |

#### Classements à préciser

| Règles | Constat | Correction proposée |
| --- | --- | --- |
| `users_expert_comptable_de_sa_declaration` | Nature « structure · hors du module » ; or compte.modifier refuse avant elle de changer le rôle de l'expert-comptable (`refus.comptes.role_fixe`), et `cahier/2` dit qu'elle refuse « tout compte qui prend ou quitte le rôle expert_comptable ». | Nature « structure · précontrôle », Message `refus.comptes.role_fixe`. |
| `affectations_un_etablissement_par_membre` | Nature « structure · précontrôle » par `refus.comptes.etablissement_de_l_identifiant` ; ce précontrôle tient la clause de `affectations_coherentes_avec_le_role` sur l'établissement de l'identifiant, et l'unicité elle-même est préparée par le geste, qui supprime l'ancienne affectation avant d'insérer. | `affectations_un_etablissement_par_membre` : « structure · préparée par le geste » ; `affectations_coherentes_avec_le_role` : « structure · précontrôle », avec ses clés. |
| `affectations_coherentes_avec_le_role`, `autorisations_affectations_sans_responsable`, `users_role_coherent_avec_les_droits` | Chacune a plusieurs précontrôles, quand la colonne Message n'en tient qu'une : `affectations_coherentes_avec_le_role`, notée « préparée par le geste », en a quatre (`refus.autorisations.jamais_au_vendeur`, `refus.autorisations.notes_de_frais_de_l_observateur`, `refus.comptes.etablissement_de_l_identifiant`, `refus.autorisations.compte_sans_autorisations`) ; `autorisations_affectations_sans_responsable`, notée par `refus.autorisations.responsable_sans_case`, en a trois (celle-ci, `refus.autorisations.jamais_au_vendeur`, `refus.autorisations.notes_de_frais_de_l_observateur`) ; `users_role_coherent_avec_les_droits`, notée « préparée par le geste », en a trois (`refus.comptes.pas_de_membre_dans_un_cabinet`, `refus.administrateurs.pas_dans_un_cabinet`, `refus.autorisations.compte_sans_autorisations`), et retire aussi d'abord ce qui ne va plus avec le rôle. | La colonne Message accepte une liste de clés de précontrôle, chacune exigée au catalogue et dans le code par C6. |
| `etablissements_delai_paiement_jours_au_moins_0` | Son précontrôle `refus.etablissements.delai_de_paiement` refuse aussi plus de 60 jours, borne qu'aucune règle de la base ne tient. | La contrainte devient `delai_paiement_jours BETWEEN 0 AND 60`, renommée `etablissements_delai_paiement_jours_de_0_a_60`. |
| `sirets_etablissements_siret_reserve` | Le précontrôle ne lit que les SIRET de la société ; au module 2, un SIRET réservé par une autre société recevra `refus.base.structure`, phrase technique pour un refus métier. | Au module 2, un message à cette règle, qui ne dit rien de l'autre société (`CLAUDE.md`, protocole, point 2), ajouté au catalogue. |
| `traces_audit_pkey`, `traces_audit_societe_id_foreign`, `traces_audit_societe_id_entree_audit_id_foreign` | Aucun geste du module 1 n'écrit de trace ; les raisons « désignation » et « référence lue » vaudront quand un geste en écrira. | « structure · hors du module » jusqu'au module qui écrit les traces, ou garder ces raisons ; à trancher à la revue du module 1. |
| `actions_traitees_user_id_foreign`, `periodes_activite_ouverte_par_foreign`, `periodes_activite_fermee_par_foreign`, `journal_audit_auteur_id_foreign` | Clés simples vers `users` : la base accepte un compte d'une autre société ; `controles.test.js` ne le montre que pour `actions_traitees_de_la_societe_user_id_foreign`. | Un test de `controles.test.js` par clé simple vers `users` : la base accepte le compte d'une autre société, son contrôle le trouve. |

## C6 et C11

- Décision prise avec le plan : `REGLES_AU_MESSAGE_GENERIQUE` est retirée de `verifier.py` et devient la lecture de la colonne Nature (et Message) de `cahier/6`. Le plan, 1.16, ligne C6 : « `cahier/6`, une fois écrit, reprend cette liste en nature « structure » ».
  - `RAISONS_DU_MESSAGE_GENERIQUE` reste, en tuple des huit libellés français.
  - Un lecteur commun, `lire_la_correspondance`, lit les sections « Partie <numéro> · <titre> » (lignes de 7 cellules) et la section des phrases (4 cellules), et relève les lignes illisibles.
- C6 reste aussi strict qu'avant. Il échoue pour :
  - une règle en service sans message ni ligne ;
  - une ligne « structure » d'une règle qui a son message ;
  - une ligne « métier » sans son message, ou dont la colonne Message en donne un autre ;
  - un précontrôle dont la clé n'est pas au catalogue, pas écrite par le code, ou générique ;
  - une raison inconnue ;
  - une raison suivie d'un autre message que `refus.base.structure` ;
  - une ligne d'une règle qu'aucune table en service n'a ;
  - `cahier/6` absent.
  - Les contrôles des clés du catalogue ne changent pas.
- C11 échoue pour :
  - `cahier/6` absent : c'est désormais un échec, et non plus une note ;
  - une section absente (« Ce que la maquette ne prouve pas », « Ce que les règles disent que la base refuse », « Démonstration seule ») ;
  - une ligne illisible ;
  - règle vers ligne : une règle en service sans ligne ;
  - ligne vers règle :
    - une ligne d'une règle absente de `SCHEMA` ;
    - une ligne d'une table qui n'est pas en service ;
    - une ligne en double ;
    - une autre sorte que dans `SCHEMA` ;
    - une autre partie que celle de sa table ;
  - dans la section des phrases, une règle nommée absente de `SCHEMA`.
- Le sens « phrase des règles vers ligne de `cahier/6` » n'est pas codé : le `.claude/rules/` de la branche est ancien (`societe-et-magasins.md`, pas de `societe-et-etablissements.md`, et tous les fichiers diffèrent de ceux de l'éditeur). C11 le dit dans `NOTES`, imprimées par `python3 outils/verifier.py`.
- `introspection.js` donne maintenant `parties`, la partie de `cahier/2` de chaque table.
- Limite : C11 prouve les noms des règles. À la construction, rien ne vérifie encore que les tests cités (`` `x.test.js` · « nom » ``) et les noms de PILIQI existent toujours. Le générateur du bloc-notes le vérifie, mais lui seul (question 10).
- Tests (`verifier.test.js`) :
  - le test de C6, réécrit sur des copies changées de `cahier/6` dans un dossier temporaire : la maquette telle quelle, sans échec, puis 10 écarts, chacun un seul échec ;
  - « C11 : la maquette passe ; chaque écart entre cahier/6 et SCHEMA, dans un sens comme dans l'autre, échoue une fois » : la maquette telle quelle, sans échec, la note dans `NOTES`, puis 12 écarts, chacun un seul échec (la ligne illisible en donne deux, l'illisible et la règle sans ligne) ;
  - « C11 : un faux cahier/6 échoue dans les deux sens » : une règle inventée, une phrase qui nomme une règle inventée, et chaque règle en service oubliée, comptée exactement.
- Mutations : `/tmp/claude-0/s/776445562285/scratchpad/cahier6/mutations.py` retire chaque contrôle sur le vrai fichier, lance `verifier.test.js`, puis remet l'original (vérifié identique octet pour octet) :
  - C11, règle vers ligne : 2 tests en échec ;
  - C11, ligne vers règle : 2 tests en échec ;
  - C11, phrases vers `SCHEMA` : 2 tests en échec ;
  - C6, règle sans message ni ligne : 1 test en échec ;
  - C6, « structure » avec son message : 1 test en échec.
  - Au total, 5 mutants, 5 tués.

## Tests

- `node --test 'tests/base/*.test.js'` : 2456 tests (2454 avant), 2456 réussis, 0 en échec.
- `python3 -B maquette/demo/build.py` et `--publique` : pages écrites, contrôles C0 à C15 verts.
- `bash maquette/run-all.sh` : « == TOUT EST VERT », code de sortie 0.
- Aucun `maquette/outils/__pycache__/` créé.

## Fichiers modifiés (sous `maquette-et-cahier/`)

- `cahier/6-correspondance-base-maquette.md` (nouveau).
- `maquette/outils/verifier.py` : docstring, constantes de la correspondance, lecteur de `cahier/6`, C6 et C11 réécrits, `REGLES_AU_MESSAGE_GENERIQUE` retirée.
- `maquette/outils/introspection.js` : `parties`.
- `maquette/tests/base/verifier.test.js` : en-tête, test de C6 réécrit, deux tests de C11.
- `PLAN-BASE-DANS-LE-NAVIGATEUR.md` : lignes C6 et C11 de 1.16 ; 1.19 (Nature, Test de la maquette, nommage des tests de PILIQI, section du serveur, ligne « refus de PostgreSQL », 30 phrases au lieu de 16, section des écarts). 1.9 n'est pas touché.
- `en-cours/MODULE-1.md` : sous la ligne « `cahier/6` (naissance du fichier), `cahier/3`, `cahier/5` », une sous-liste cochée pour `cahier/6`. La ligne parente reste « [ ] », car `cahier/3` et `cahier/5` restent à faire.
- Aucun des fichiers de l'autre agent n'est touché (`serveur.js`, `gestes.js`, `lire.js`, `gestes/m01.js`, leurs tests).

## Questions et recommandations

1. Nommage des tests de PILIQI.
   - Le plan, 1.19, nommait `tests/AuditIntegriteSql` et `tests/Concurrence/EmissionSimultaneeTest`, absents de l'arborescence de `cahier/5`, 2.4.
   - J'ai écrit `tests/Feature/<Domaine>/ReglesDeLaBase/<Modèle>Test` · `test_<règle>`, avec les tests `concurrence` dans `tests/Feature/<Domaine>/<Geste>ConcurrenceTest`, et j'ai mis le plan, 1.19, à jour.
   - Recommandation : l'inscrire dans `cahier/5`, 2.8, et faire écrire ces tests au lot qui crée chaque table.
2. Lots de `cahier/5` postérieurs au module 1.
   - `regimes_tva_societe` (L10, module 3), `sequences_documents` (L21) et `actions_traitees_de_la_societe` (L34) sont en service au module 1, mais `cahier/5` les crée dans des lots plus tardifs.
   - Recommandation : avancer leur création au lot du socle (L03, L04 ou L08), ou noter dans `cahier/5` que leurs tests `ReglesDeLaBase` y naissent.
3. E1, E2, E3, N2 et la relecture de la session et de l'autorisation dans la transaction ne sont placés dans aucun lot de `cahier/5`. Recommandation : les placer en L08 (jetons) et en L04 ou L06.
4. Plan, 1.9, ligne 504 : il cite le test « Rien après la validation », qui n'existe pas sous ce nom. C'est un commentaire de section de `serveur.test.js`. Je ne l'ai pas corrigé, puisque 1.9 est le terrain de l'autre agent. Recommandation : citer les trois tests réels de la section.
5. Sens « phrase des règles vers ligne » de C11 : il attend que la branche porte les règles de l'éditeur à jour. Recommandation : le coder dès qu'elles y sont, en lisant `.claude/rules/` et `CLAUDE.md` de la branche.
6. Refus sans règle de la base (45 clés).
   - Recommandation : écrire dans `cahier/2` les 17 contraintes, déclencheurs ou gardes proposés, au module de leur table : formes du code, du SIRET, du code postal et du code de commune ; SIRET du SIREN ; textes non vides ; délais de relance ; établissement fermé en lecture seule ; cession sans réouverture ; adresse du répertoire ; équipe d'un établissement fermé ; portée d'un administrateur ; paramètres avec l'accès à tous ; statut de la société.
   - Les 27 autres restent des contrôles du geste, de la connexion ou d'autorisation, inscrits comme tels dans `cahier/6` si l'éditeur l'accepte.
7. Classements (« Classements à préciser ») : ce sont des propositions. `cahier/6` garde la transcription actuelle pour l'équivalence.
   - `users_expert_comptable_de_sa_declaration` en précontrôle `refus.comptes.role_fixe`.
   - Une colonne Message à plusieurs clés de précontrôle.
   - `affectations_un_etablissement_par_membre` en « préparée par le geste ».
   - La borne de 60 jours du délai de paiement en base.
   - Un message au module 2 pour un SIRET réservé par une autre société, qui ne dit rien de cette société.
   - Les raisons de `traces_audit`.
   - Un test de `controles.test.js` par clé simple vers `users` (la base accepte le compte d'une autre société).
8. Phrases des règles sans règle de la base :
   - articles fabriqués : aucune règle de stock dans `cahier/2`, le plan la met au module 5 ;
   - CA3 notée : pas de table, module 10 ;
   - déclaration d'un expert-comptable dans une société qui attend son code : module 14 ;
   - qualité vérifiée du signataire d'un dossier ;
   - garde de l'auteur pour les produits et les réglages d'un établissement contre un compte de cabinet.
   - Recommandation : les écrire dans `cahier/2`, au module de leur thème.
   - `credits_de_tva_d_une_societe_au_reel` n'a pas de description dans `cahier/2` : elle doit dire qu'elle refuse la société membre d'un assujetti unique.
9. Précontrôle classé « structure » : je suis le plan, 1.16 (ligne C6). La définition de 1.19 (« structure » = aucun geste ne l'atteint) reste vraie, puisque le geste refuse avant la règle. Le plan, 1.19, le dit maintenant.
10. Noms des tests cités dans `cahier/6` : C11 vérifie les règles, mais pas, à la construction, que chaque test de la maquette cité existe encore sous son nom. Un test renommé par un module suivant laisserait donc `cahier/6` dépasser sans bruit. Il y a deux choix, au coordinateur ou à l'éditeur :
    - ajouter à C11 la vérification des noms des tests cités, d'après la sortie de `node --test` ou une lecture des fichiers de tests ;
    - mettre le générateur (`generer_cahier6.py`) sous `maquette/outils/` et le relancer à chaque changement.
