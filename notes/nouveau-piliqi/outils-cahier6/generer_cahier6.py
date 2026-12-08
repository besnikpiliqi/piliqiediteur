"""Écrit cahier/6-correspondance-base-maquette.md depuis les données de la maquette (schéma, cas de regles.test.js,
classement des règles de verifier.py avant son déplacement, noms des tests relevés par node --test, catalogue des
messages, règles de l'éditeur) et vérifie, sur le texte entier, chaque nom qu'il cite."""
import json
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).parent
COPIE = ICI / 'copie' / 'maquette-et-cahier'
SORTIE = COPIE / 'cahier' / '6-correspondance-base-maquette.md'
REGLES_DE_L_EDITEUR = pathlib.Path('/home/user/piliqiediteur/.claude/rules')
CLAUDE_MD = pathlib.Path('/home/user/piliqiediteur/CLAUDE.md')

SCHEMA = json.loads((ICI / 'schema.json').read_text(encoding='utf-8'))
CAS = json.loads((ICI / 'cas.json').read_text(encoding='utf-8'))
ANCIEN = json.loads((ICI / 'dict.json').read_text(encoding='utf-8'))
NOMS = json.loads((ICI / 'noms.json').read_text(encoding='utf-8'))
CATALOGUE = json.loads((COPIE / 'maquette' / 'demo' / 'messages-fr.json').read_text(encoding='utf-8'))

ERREURS = []

LIBELLES = {
    'designation': 'désignation',
    'reference_lue': 'référence lue',
    'valeur_du_code': 'valeur du code',
    'prepare_par_le_geste': 'préparée par le geste',
    'figee': 'figée',
    'jamais_supprime': 'jamais supprimée',
    'hors_module': 'hors du module',
    'referentiel': 'référentiel',
}

EXPLICATIONS = [
    ('désignation', "clé primaire, uuid, ou unicité (societe_id, id) ou (etablissement_id, id) qui porte les clés composées : la base les remplit, aucune saisie ne les atteint."),
    ('référence lue', "clé étrangère : le geste n'écrit que des lignes lues dans la portée de sa session (une autre est introuvable avant l'écriture), ou le compte et la société de la session."),
    ('valeur du code', "valeur que le code calcule, tire ou prend dans une liste fermée, jamais saisie telle quelle ; une valeur forgée hors de la liste est refusée avant l'écriture, en erreur de structure, le détail à la console."),
    ('préparée par le geste', "le geste fait d'abord ce que la règle exige (il retire les cases ou les affectations qui la heurteraient, supprime avant d'insérer, n'ajoute que ce qui manque) ; ses propres refus viennent avant."),
    ('figée', "colonne que le code écrit une seule fois : aucun geste ne la change."),
    ('jamais supprimée', "suppression, vidage ou modification d'une ligne en ajout seul : aucun geste ne le fait, la base le refuse en défense."),
    ('hors du module', "colonne ou table qu'aucun geste du module atteint n'écrit : le module qui l'écrira donnera son message ou son contrôle, et changera la ligne."),
    ('référentiel', "référentiel écrit par sa migration de création, qu'aucun geste n'écrit."),
]

PARTIES = {
    1: 'Partie 1 · Socle : sociétés, établissements, comptes',
    2: "Partie 2 · Vérification de la société et journal d'audit",
    6: 'Partie 6 · Caisse et ventes',
    12: 'Partie 12 · Tableau de bord, téléchargements, notifications',
}

# table : (domaine de PILIQI, classe de son modèle ou de sa table, lot de cahier/5 qui la crée)
META = {
    'societes': ('Tenancy', 'Societe', 'L03'),
    'regimes_tva_societe': ('Tva', 'RegimeTvaSociete', 'L10'),
    'etablissements': ('Tenancy', 'Etablissement', 'L03'),
    'users': ('Authorization', 'User', 'L04'),
    'identifiants': ('Authorization', 'Identifiant', 'L04'),
    'sirets_etablissements': ('Tenancy', 'SiretEtablissement', 'L11'),
    'periodes_activite': ('Tenancy', 'PeriodeActivite', 'L11'),
    'affectations': ('Authorization', 'Affectation', 'L04'),
    'autorisations_affectations': ('Authorization', 'AutorisationAffectation', 'L04'),
    'autorisations_societe': ('Authorization', 'AutorisationSociete', 'L04'),
    'referentiel_autorisations_etablissement': ('Authorization', 'ReferentielAutorisationsEtablissement', 'L04'),
    'referentiel_autorisations_societe': ('Authorization', 'ReferentielAutorisationsSociete', 'L04'),
    'sequences_documents': ('Facturation', 'SequenceDocument', 'L21'),
    'journal_audit': ('Audit', 'EntreeAudit', 'L05'),
    'tetes_journal_audit': ('Audit', 'TeteJournalAudit', 'L05'),
    'traces_audit': ('Audit', 'TraceAudit', 'L05'),
    'actions_traitees': ('Tenancy', 'ActionTraitee', 'L08'),
    'actions_traitees_de_la_societe': ('Tenancy', 'ActionTraiteeDeLaSociete', 'L34'),
    'notifications': ('Notifications', 'Notification', 'L08'),
}

SORTES = {'unicité', 'clé', 'contrôle', 'déclencheur'}

# ---------------------------------------------------------------------------------------------------------------------
# Les tests de la maquette cités : chacun vérifié contre les noms relevés par node --test
# ---------------------------------------------------------------------------------------------------------------------


def t(fichier, nom):
    if nom not in NOMS.get(fichier, []):
        ERREURS.append(f'test absent : {fichier} · {nom}')
    return f'`{fichier}` · « {nom} »'


def sc(nom):
    return t('gestes.test.js', f'scénario : {nom}')


IDENTITE = t('moteur.test.js', "la colonne identité se tire du compteur : jamais donnée à l'insertion")
UUID_TIRE = t('donnees-fictives.test.js', "chaque ligne d'une table à uuid donne le sien, tiré du secret : le même secret, les mêmes ; un autre secret, aucun en commun")
HORS_PORTEE_SOCIETE = t('isolation.test.js', 'gestes hors de la portée : P@societe')
HORS_PORTEE_RESPONSABLE = t('isolation.test.js', 'gestes hors de la portée : R@A1')
SANS_SUPPRESSION = t('declencheurs.test.js', 'sansSuppression : la suppression et le vidage sont refusés ; la modification passe')
AJOUT_SEUL = t('declencheurs.test.js', "ajoutSeul : la modification, la suppression et le vidage sont refusés ; l'insertion passe")
EFFACEMENT = t('declencheurs.test.js', 'effacementApresExpiration : suppression à expire_le atteinte, pas une milliseconde avant ; ni modification ni vidage')
EFFACEMENT_DU_JOURNAL = t('declencheurs.test.js', "effacementApresExpiration, option du journal d'audit : une entrée de la vérification s'efface à la fin de la conservation de sa société")
VIDAGE_VISE = t('moteur.test.js', "vider une table visée par une clé d'une autre table est refusé, avant ses déclencheurs ; une autre se vide")
FIGEE = t('declencheurs.test.js', 'figee sans option : la pose passe ; ensuite ni changement ni effacement, la même valeur passe')
FIGEE_POSEE_SI = t('declencheurs.test.js', "figee, option poseeSeulementSi : la pose n'est permise que si l'option le dit, à l'insertion comme à la modification")
FIGEE_REMPLACABLE = t('declencheurs.test.js', "figee, option remplacableTantQue : remplaçable tant que l'option le dit, jamais effacée")
REFERENTIELS = t('referentiels.test.js', 'referentiels.js a exactement les référentiels de cahier/2 en service')
JETON_MEME_COMPTE = t('jetons.test.js', 'même jeton, même contenu, même compte : le résultat enregistré, sans rien écrire')
JETON_AUTRE_CONTENU = t('jetons.test.js', "même jeton, autre contenu : refusé, rien n'est écrit")
JETON_AUTRE_COMPTE = t('jetons.test.js', 'même jeton, même contenu, autre compte de la société : refusé')
JETON_AUTRE_GESTE = t('jetons.test.js', 'même jeton, autre geste : refusé')
JETON_DU_MONDE = t('jetons.test.js', "le jeton d'une demande déjà traitée du monde : refusé dans sa société, libre dans une autre")
JETON_REFUSE_LIBRE = t('jetons.test.js', "un refusé n'inscrit pas son jeton : la demande corrigée passe avec le même jeton")
JETON_DEUX_ONGLETS = t('persistance.test.js', 'deux onglets : le même jeton en même temps crée un seul compte')
JETON_INSCRIT = t('jetons.test.js', "l'inscription du jeton et l'identifiant créé gardent le jeton et l'empreinte de la demande")
JETON_ETABLISSEMENT_REJEU = t('jetons.test.js', "jeton d'établissement : rejeu dans l'établissement, sans rien écrire")
JETON_ETABLISSEMENT_A1_A2 = t('jetons.test.js', "jeton d'établissement : celui d'une demande de A1 est refusé dans A1, libre dans A2")
JETON_ETABLISSEMENT_MEME_COMPTE = t('jetons.test.js', "jeton d'établissement : le même compte, dans un autre établissement, n'y retrouve pas sa demande")
REJEU_SANS_SECOND_COMPTE = t('jetons.test.js', "rejeu sans changement, pour chaque type d'auteur : le résultat enregistré, identifiant compris, sans rien écrire ni créer un second compte")
CHAINE_DU_JOURNAL = t('session.test.js', "connexion.demonstration : chaque inscription au journal d'audit suit la précédente de sa chaîne")
HMAC_DU_JOURNAL = t('donnees-fictives.test.js', "la chaîne du journal d'audit se recalcule par HMAC (clé « piliqi-demonstration ») et ses têtes la terminent")
FICTIVES_PASSENT = t('donnees-fictives.test.js', "toutes les lignes passent le moteur avec ses déclencheurs, et le moteur les relit à l'identique")
NOTIFICATION_LUE = t('lectures-permises.test.js', 'une notification écrite par un geste nomme son destinataire par le nom polymorphe « utilisateur », et il la lit et la marque lue')
NUMEROS = t('moteur.test.js', 'numéros de document : suivis, par clé, sans trou après une annulation')
REINTEGRE_PAR_L_ADMINISTRATEUR = sc("statut : un responsable réintégré par l'administrateur qui l'a retiré, autorisé à nommer et retirer les responsables")
REINTEGRE_DANS_SA_SELECTION = sc('statut : un responsable retiré par un autre administrateur autorisé, réintégré par un administrateur autorisé dans sa sélection')
SIRET_AVEC_DES_ESPACES = sc('établissement : SIRET avec des espaces')
SANS_L_ACCES_A_TOUS = sc("administrateur : sans l'accès à tous, les paramètres de la société partent")


def regles_cites(table, regle):
    """Les tests de regles.test.js d'une règle : chacun de ses cas refusés, ou celui qui dit qu'aucune écriture ne
    l'atteint seule."""
    cas = CAS[table][regle]
    if cas['sans_refus'] is not None:
        return [t('regles.test.js', f'{table}.{regle} : aucune écriture ne l\'atteint seule ({cas["sans_refus"]})')]
    return [t('regles.test.js', f'{table}.{regle} refuse : {refusee["titre"]}') for refusee in cas['refusees']]


# ---------------------------------------------------------------------------------------------------------------------
# Les tests de PILIQI : leur nom suit cahier/5, 2.4 et 2.8 ; ils n'existent pas encore
# ---------------------------------------------------------------------------------------------------------------------

CONCURRENCE = []


def p(domaine, classe, methode, concurrence=False):
    texte = f'`tests/Feature/{domaine}/{classe}Test` · `{methode}`'
    if concurrence:
        texte += ' (groupe `concurrence`)'
        if texte not in CONCURRENCE:
            CONCURRENCE.append(texte)
    return texte


CREER_ETABLISSEMENT = ('Tenancy', 'CreerUnEtablissement')
MODIFIER_ETABLISSEMENT = ('Tenancy', 'ModifierUnEtablissement')

# ---------------------------------------------------------------------------------------------------------------------
# Chaque règle : sa réaction, les tests de la maquette qui vérifient la réaction du geste (en plus de regles.test.js),
# les tests de PILIQI des gestes (en plus de celui de la vraie base) et, quand la réaction n'a pas de test du geste,
# la correction proposée
# ---------------------------------------------------------------------------------------------------------------------

R = {}


def r(table, regle, reaction, maquette=(), piliqi=(), sans_test=None):
    R[(table, regle)] = {'reaction': reaction, 'maquette': list(maquette), 'piliqi': list(piliqi), 'sans_test': sans_test}


# --- societes ---
r('societes', 'societes_pkey', "Aucun geste n'écrit l'id d'une société : le moteur le tire de son compteur ; aucun geste du module 1 ne crée de société (l'inscription arrive au module 2).", [IDENTITE])
r('societes', 'societes_uuid_unique', "L'uuid d'une société se tire du secret de la base ; aucun geste ne le saisit, et un geste qui en reçoit un ne fait que le lire dans sa portée.", [UUID_TIRE])
r('societes', 'societes_siren_unique', "Aucun geste du module 1 n'écrit le SIREN d'une société. L'inscription du module 2 refusera un SIREN déjà pris par un message qui ne dit rien d'autre ; le SIREN d'une inscription close ou d'une société révoquée reste libre (unicité partielle).", [], [p('Inscription', 'InscrireUneSociete', 'test_siren_deja_pris_refuse_sans_rien_dire_d_autre'), p('Inscription', 'InscrireUneSocieteConcurrence', 'test_deux_inscriptions_du_meme_siren', True)])
r('societes', 'societes_types_de_charge_habituels_liste', "Aucun geste du module 1 n'écrit les types de charge habituels ; les données fictives n'y mettent qu'une liste. Le module 10 (charges) écrira le geste et son contrôle.", [FICTIVES_PASSENT])
r('societes', 'societes_code_activite_et_nomenclature', "Aucun geste du module 1 n'écrit le code d'activité de la société ; il viendra du répertoire Sirene, avec sa nomenclature, à l'inscription (module 2).", [FICTIVES_PASSENT])
r('societes', 'societes_statut_connu', "Aucun geste du module 1 ne change le statut d'une société ; les données fictives n'écrivent que des statuts de la liste. Le geste qui le changera l'écrira depuis une liste fermée du code.", [FICTIVES_PASSENT])
r('societes', 'societes_sans_suppression_delete', "Aucun geste ne supprime une société ; la base le refuse en défense.", [SANS_SUPPRESSION])
r('societes', 'societes_sans_suppression_truncate', "Aucun geste ne vide la table. Comme dans PostgreSQL, le vidage d'une table que visent les clés d'autres tables est refusé avant ses déclencheurs : aucune écriture n'atteint ce déclencheur seul.", [VIDAGE_VISE, SANS_SUPPRESSION])
r('societes', 'societes_type_d_activite_connu_et_fixe', "Le type s'écrit une fois, à la création de la société (données fictives ; inscription au module 2) ; aucun geste ne le change, d'aucun type vers aucun autre.", [FICTIVES_PASSENT])
r('societes', 'societes_verification_conservee_jusqu_au_figee', "Aucun geste du module 1 ne pose la date de conservation de la vérification, qui ne se pose que sur une société révoquée ou résiliée ; la vérification arrive au module 2.", [FIGEE_POSEE_SI])

# --- regimes_tva_societe ---
HORS_REGIME = "Aucun geste du module 1 n'écrit de régime de TVA ; le module 3 écrira le choix du régime daté, en ajout seul, "
r('regimes_tva_societe', 'regimes_tva_societe_pkey', "Le moteur tire l'id de son compteur ; aucun geste du module 1 n'écrit de régime de TVA (module 3).", [IDENTITE])
r('regimes_tva_societe', 'regimes_tva_societe_societe_id_id_unique', "Unicité qui porte les clés composées vers la table, impliquée par la clé primaire : aucune écriture ne l'atteint seule.")
r('regimes_tva_societe', 'regimes_tva_societe_societe_id_date_effet_unique', HORS_REGIME + "une seule date d'effet par jour pour la société.")
r('regimes_tva_societe', 'regimes_tva_societe_societe_id_foreign', HORS_REGIME + "dans la société de la session.")
r('regimes_tva_societe', 'regimes_tva_societe_societe_id_saisi_par_foreign', HORS_REGIME + "au nom du compte connecté.")
r('regimes_tva_societe', 'regimes_tva_societe_regime_connu', HORS_REGIME + "parmi les cinq régimes d'une liste fermée.")
r('regimes_tva_societe', 'regimes_tva_societe_rythme_du_reel', HORS_REGIME + "avec un rythme de CA3 au réel normal seulement.")
r('regimes_tva_societe', 'regimes_tva_societe_debits_au_reel', HORS_REGIME + "l'option pour les débits au réel normal et au régime simplifié agricole seulement.")
r('regimes_tva_societe', 'regimes_tva_societe_ajout_seul_delete', "Table en ajout seul : aucun geste ne supprime un régime ; la base le refuse en défense.", [AJOUT_SEUL])
r('regimes_tva_societe', 'regimes_tva_societe_ajout_seul_truncate', "Table en ajout seul : aucun geste ne la vide ; la base le refuse en défense.", [AJOUT_SEUL])
r('regimes_tva_societe', 'regimes_tva_societe_ajout_seul_update', "Table en ajout seul : aucun geste ne modifie un régime ; un changement est une ligne nouvelle, datée.", [AJOUT_SEUL])

# --- etablissements ---
r('etablissements', 'etablissements_pkey', "Le moteur tire l'id de son compteur à la création (etablissement.creer) ; un geste désigne un établissement par son uuid, jamais par son id.", [IDENTITE])
r('etablissements', 'etablissements_uuid_unique', "L'uuid d'un nouvel établissement se tire du secret de la base ; aucun geste ne le saisit.", [UUID_TIRE])
r('etablissements', 'etablissements_societe_id_code_unique',
  "etablissement.creer, et etablissement.modifier dans l'espace de la société, écrivent le code en majuscules sans contrôle préalable : la base refuse un code déjà pris dans la société, et la réponse donne son message et la règle, rien n'étant écrit. Un administrateur d'une sélection ne change jamais le code : il reçoit le même refus d'autorisation, que le code soit pris ou libre.",
  [sc('établissement : code déjà pris'), sc('établissement : code déjà pris, en minuscules'), sc("paramètres : le code d'un autre établissement"),
   t('gestes.test.js', "le code d'un établissement : un administrateur d'une sélection reçoit le même refus, code pris, inchangé ou libre, sans rien écrire"),
   t('serveur.test.js', 'une règle de la base du catalogue : sa clé, sa règle et ses paramètres')],
  [p(*CREER_ETABLISSEMENT, 'test_code_deja_pris_dans_la_societe'), p(*MODIFIER_ETABLISSEMENT, 'test_code_d_un_autre_etablissement'),
   p('Tenancy', 'CreerUnEtablissementConcurrence', 'test_deux_creations_du_meme_code', True)])
r('etablissements', 'etablissements_societe_id_id_unique', "Unicité qui porte les clés composées vers les établissements, impliquée par la clé primaire : aucune écriture ne l'atteint seule.")
r('etablissements', 'etablissements_un_principal_par_societe', "etablissement.creer pose est_etablissement_principal à vrai pour le premier établissement de la société seulement ; aucun geste ne le change ensuite. Deux créations simultanées passent l'une après l'autre dans la file du serveur.", [SIRET_AVEC_DES_ESPACES], [p('Tenancy', 'CreerUnEtablissementConcurrence', 'test_deux_premiers_etablissements_en_meme_temps', True)])
r('etablissements', 'etablissements_siret_par_societe',
  "etablissement.creer relit les SIRET réservés de la société avant l'écriture : un SIRET que porte encore un établissement de la société reçoit le message de cette règle ; sans ce contrôle, la base refuserait par la même règle, avec le même message. Le même SIRET dans une autre société reste permis par cette règle.",
  [sc('établissement : SIRET déjà dans la société'), sc('établissement : un autre SIRET')],
  [p(*CREER_ETABLISSEMENT, 'test_siret_deja_dans_la_societe'), p('Tenancy', 'CreerUnEtablissementConcurrence', 'test_deux_creations_du_meme_siret', True)])
r('etablissements', 'etablissements_societe_id_foreign', "etablissement.creer écrit la société du compte connecté, jamais une société reçue de la demande.", [],
  sans_test="ajouter au scénario « établissement : SIRET avec des espaces » la vérification de societe_id, celle du compte connecté.")
r('etablissements', 'etablissements_prix_du_devis_de_depannage', "Aucun geste du module 1 n'écrit le prix du devis de dépannage ; le module qui écrit les devis l'écrira, avec son contrôle.")
r('etablissements', 'etablissements_delai_paiement_jours_au_moins_0',
  "etablissement.modifier refuse, avant l'écriture, un délai de paiement qui n'est pas un entier de 0 à 60 jours ; etablissement.creer écrit le délai par défaut de PILIQI. Le plafond de 60 jours n'a pas de règle en base (« Écarts à corriger »).",
  [sc('paramètres : délai de paiement de -1 jour'), sc('paramètres : délai de paiement de 0 jour'), sc('paramètres : délai de paiement de 60 jours'),
   sc('paramètres : délai de paiement de 61 jours'), sc('paramètres : délai de paiement non entier')],
  [p(*MODIFIER_ETABLISSEMENT, 'test_delai_de_paiement_aux_bornes')])
r('etablissements', 'etablissements_territoire_connu',
  "etablissement.creer lit le territoire à la commune, à défaut au code postal, et refuse avant l'écriture un lieu hors des territoires de PILIQI (Monaco, Nouvelle-Calédonie, Polynésie, Wallis-et-Futuna) ; la valeur écrite vient toujours de la liste du code.",
  [sc('établissement : Monaco'), sc('établissement : Nouvelle-Calédonie'), sc('établissement : commune de Polynésie'), sc('établissement : Saint-Pierre-et-Miquelon')],
  [p(*CREER_ETABLISSEMENT, 'test_territoire_hors_de_piliqi')])
r('etablissements', 'etablissements_code_activite_et_nomenclature', "Aucun geste du module 1 n'écrit le code d'activité d'un établissement ; il viendra du répertoire Sirene, avec sa nomenclature (module 2).")
r('etablissements', 'etablissements_occasion_avec_articles',
  "etablissement.creer et etablissement.activites écrivent les activités cochées sans contrôle préalable : la base refuse « Objets d'occasion » sans « Revente d'articles », et la réponse donne son message, rien n'étant écrit.",
  [sc("établissement : objets d'occasion sans revente d'articles"), sc("établissement : objets d'occasion avec revente d'articles"), sc("activités : objets d'occasion sans revente d'articles")],
  [p(*CREER_ETABLISSEMENT, 'test_objets_d_occasion_sans_revente_d_articles'), p('Tenancy', 'CocherLesActivites', 'test_objets_d_occasion_sans_revente_d_articles')])
r('etablissements', 'etablissements_numero_enregistrement_a_13_chiffres', "Aucun geste du module 1 n'écrit le numéro d'enregistrement d'un hébergement ; le module 8 (hébergement) l'écrira, avec son contrôle.")
r('etablissements', 'etablissements_statut_connu', "etablissement.fermer écrit « ferme », etablissement.rouvrir « actif », etablissement.creer le défaut : des valeurs du code, jamais saisies.", [sc('société suspendue : un établissement se ferme')])
r('etablissements', 'etablissements_motif_fermeture_connu', "etablissement.fermer n'accepte que « temporaire » ou « cessation » (un autre motif est une saisie forgée, refusée avant l'écriture en erreur de structure, le détail à la console) ; etablissement.rouvrir efface le motif et refuse de rouvrir un établissement fermé pour un autre motif.", [sc('réouverture : un établissement cédé')],
  sans_test="ajouter le scénario d'une fermeture au motif forgé (« cession », « autre ») : refus.base.structure, rien d'écrit.")
r('etablissements', 'etablissements_sans_suppression_delete', "Aucun geste ne supprime un établissement : il se ferme. La base le refuse en défense.", [SANS_SUPPRESSION])
r('etablissements', 'etablissements_sans_suppression_truncate', "Aucun geste ne vide la table. Comme dans PostgreSQL, le vidage d'une table que visent les clés d'autres tables est refusé avant ses déclencheurs : aucune écriture n'atteint ce déclencheur seul.", [VIDAGE_VISE, SANS_SUPPRESSION])
r('etablissements', 'etablissements_siret_libere_le_figee', "Aucun geste du module 1 ne libère le SIRET d'un établissement (changement de SIRET, cession) : la date de libération n'est écrite que par les données fictives.", [FIGEE])
r('etablissements', 'etablissements_territoire_figee',
  "etablissement.modifier, pour un établissement en diffusion partielle, relit le territoire de la nouvelle commune ou du nouveau code postal et refuse, avant l'écriture, un autre territoire ; hors diffusion partielle, l'adresse ne se modifie pas (`refus.etablissements.adresse_du_repertoire`).",
  [sc('paramètres : déménagement dans un autre territoire, en diffusion partielle'), sc('paramètres : déménagement en Corse, en diffusion partielle'), FIGEE_REMPLACABLE],
  [p(*MODIFIER_ETABLISSEMENT, 'test_demenagement_dans_un_autre_territoire')])
r('etablissements', 'etablissements_activite_gardee_par_ses_documents', "Le déclencheur ne lit encore aucune table : aucun document n'existe au module 1. Chaque module qui met en service une table qu'il lit l'y ajoute (modules 5, 6, 8 et 12), avec le message du refus.", [t('declencheurs.test.js', "etablissements_activite_gardee_par_ses_documents : une lecture inscrite par un module garde l'activité")])
r('etablissements', 'etablissements_activites_gardees_par_les_autorisations',
  "etablissement.activites retire d'abord, dans la même transaction, les cases d'articles et le livre de police qui n'ont plus d'objet, sur les affectations de cet établissement et, quand plus aucun établissement de la société ne coche l'activité, sur les affectations à tous les établissements ; puis il décoche.",
  [sc("activités : décocher les objets d'occasion retire le livre de police"), sc("activités : décocher la revente retire les cases d'articles")],
  [p('Tenancy', 'CocherLesActivites', 'test_decocher_retire_les_cases_sans_objet')])

# --- users ---
r('users', 'users_pkey', "Le moteur tire l'id de son compteur (compte.creer, administrateur.creer) ; un geste désigne un compte par son uuid, jamais par son id.", [IDENTITE])
r('users', 'users_uuid_unique', "L'uuid d'un nouveau compte se tire du secret de la base ; aucun geste ne le saisit.", [UUID_TIRE])
r('users', 'users_nouvelle_adresse_jeton_hache_unique', "Aucun geste du module 1 ne change l'adresse de connexion d'un propriétaire ; le changement d'adresse arrive avec le profil (module 2).")
r('users', 'users_societe_id_id_unique', "Unicité qui porte les clés composées vers les comptes, impliquée par la clé primaire : aucune écriture ne l'atteint seule.")
r('users', 'users_un_proprietaire_par_societe', "Aucun geste du module 1 ne crée de propriétaire ni ne transmet la propriété : le propriétaire de chaque société vient des données fictives. L'inscription (module 2) et la transmission de la propriété l'écriront.", [FICTIVES_PASSENT], [p('Authorization', 'TransmettreLaPropriete', 'test_un_seul_proprietaire_apres_la_transmission')])
r('users', 'users_adresse_de_connexion', "Aucun geste du module 1 n'écrit l'adresse de connexion d'un propriétaire ; l'inscription et le profil (module 2) l'écriront, unique dans tout le logiciel.")
r('users', 'users_societe_id_foreign', "compte.creer et administrateur.creer écrivent la société du compte connecté, jamais une société reçue de la demande.", [],
  sans_test="ajouter aux scénarios de création d'un compte la vérification de societe_id, celle du compte connecté.")
r('users', 'users_societe_id_cree_par_foreign', "Le créateur écrit est le compte connecté, de la même société.", [],
  sans_test="ajouter aux scénarios de création d'un compte la vérification de cree_par, le compte connecté.")
r('users', 'users_societe_id_acces_redonne_par_foreign', "compte.redonner_acces écrit le compte connecté, de la même société.", [],
  sans_test="ajouter au scénario « accès : les sessions du compte se ferment » la vérification de acces_redonne_par, le compte connecté.")
r('users', 'users_societe_id_statut_change_par_foreign', "Les gestes de statut (suspendre, réactiver, retirer, réintégrer) écrivent le compte connecté, de la même société.", [REINTEGRE_PAR_L_ADMINISTRATEUR, REINTEGRE_DANS_SA_SELECTION])
r('users', 'users_statut_connu', "compte.suspendre, compte.reactiver, compte.retirer et compte.reintegrer écrivent « suspendu », « actif » ou « retire » : des valeurs du code, jamais saisies.", [REINTEGRE_PAR_L_ADMINISTRATEUR, sc("statut : la session d'un compte suspendu ne tient plus")])
r('users', 'users_expert_comptable_de_sa_declaration',
  "Aucun geste du module 1 ne crée ni ne déclare d'expert-comptable (module 14). compte.modifier refuse avant l'écriture de changer le rôle de l'expert-comptable (`refus.comptes.role_fixe`).",
  [sc("rôle : celui de l'expert-comptable"), t('declencheurs.test.js', "users_expert_comptable_de_sa_declaration : la déclaration qui n'est plus en attente refuse le compte")],
  [p('Authorization', 'ModifierUnCompte', 'test_role_de_l_expert_comptable_fixe')])
r('users', 'users_role_coherent_avec_les_droits',
  "compte.modifier retire d'abord, dans la même transaction, les cases, les affectations et les autorisations de société qui ne vont plus avec le nouveau rôle, puis écrit le rôle ; compte.creer refuse un membre dans un cabinet (`refus.comptes.pas_de_membre_dans_un_cabinet`), administrateur.creer un administrateur dans un cabinet (`refus.administrateurs.pas_dans_un_cabinet`).",
  [sc("rôle : un vendeur devient administrateur, son identifiant garde son établissement"), sc("rôle : un administrateur devient membre, l'établissement choisi la première fois"), sc('création : un vendeur dans un cabinet')],
  [p('Authorization', 'ModifierUnCompte', 'test_changement_de_role_retire_ce_qui_ne_va_plus'), p('Authorization', 'CreerUnCompte', 'test_aucun_membre_dans_un_cabinet')])
r('users', 'users_sessions_fermees_sans_retour',
  "Chaque suspension, retrait et accès redonné augmente numero_des_sessions dans la même écriture ; aucun geste ne le baisse ; une session dont le numéro n'est plus celui du compte ne tient plus.",
  [sc('accès : les sessions du compte se ferment'),
   t('fermeture-des-sessions.test.js', 'retirer un compte suspendu ferme de nouveau ; le réintégrer ne rouvre rien'),
   t('fermeture-des-sessions.test.js', 'un rejeu du même geste ne ferme pas deux fois, et la déconnexion ne change pas le numéro'),
   t('donnees-fictives.test.js', 'numero_des_sessions : 0 pour un compte actif, au moins 1 pour un compte suspendu ou retiré')],
  [p('Authorization', 'FermetureDesSessions', 'test_suspension_retrait_et_acces_redonne_ferment_les_sessions')])

# --- identifiants ---
r('identifiants', 'identifiants_pkey', "Le moteur tire l'id de son compteur ; aucun geste ne le saisit.", [IDENTITE])
r('identifiants', 'identifiants_identifiant_unique',
  "L'identifiant se tire du secret de la base, jamais de la demande ; un tirage déjà pris ou trivial est écarté avant l'insertion et le tirage suivant ne se prédit pas. Deux créations simultanées passent l'une après l'autre dans la file du serveur.",
  [t('jetons.test.js', "l'identifiant de connexion se tire du secret de la base, jamais de la demande"),
   t('persistance.test.js', "deux onglets : deux créations en même temps prennent des identifiants différents, dans l'ordre"),
   t('donnees-fictives.test.js', 'un identifiant de connexion est unique dans tout le logiciel')],
  [p('Authorization', 'IdentifiantDeConnexionConcurrence', 'test_deux_tirages_du_meme_identifiant', True)])
r('identifiants', 'identifiants_user_id_unique', "compte.creer et administrateur.creer écrivent un seul identifiant, pour le compte qu'ils créent ; un rejeu n'en écrit pas d'autre.", [REJEU_SANS_SECOND_COMPTE])
r('identifiants', 'identifiants_societe_id_jeton_de_creation_unique',
  "Le serveur contrôle le jeton avant l'action, dans actions_traitees_de_la_societe : le même jeton avec un autre contenu, un autre compte ou un autre geste est refusé ; le même, du même compte, rend le résultat enregistré sans rien écrire. L'identifiant garde le jeton de sa création.",
  [JETON_AUTRE_CONTENU, JETON_AUTRE_COMPTE, JETON_AUTRE_GESTE, JETON_DU_MONDE, JETON_INSCRIT, JETON_DEUX_ONGLETS],
  [p('Tenancy', 'DemandesRepetees', 'test_meme_jeton_autre_contenu_refuse'), p('Authorization', 'CreerUnCompteConcurrence', 'test_demande_repetee_ne_cree_qu_un_compte', True)])
r('identifiants', 'identifiants_societe_id_foreign', "compte.creer et administrateur.creer écrivent la société du compte connecté.", [],
  sans_test="ajouter à « l'inscription du jeton et l'identifiant créé gardent le jeton et l'empreinte de la demande » la vérification de societe_id de l'identifiant.")
r('identifiants', 'identifiants_societe_id_user_id_foreign', "L'identifiant vise le compte que le même geste vient de créer, dans la même société.", [JETON_INSCRIT])
r('identifiants', 'identifiants_societe_id_etablissement_id_foreign', "L'établissement écrit est celui de la création ou celui que compte.modifier lit dans la portée de la session ; un établissement hors de la portée est introuvable avant l'écriture.", [sc("création : dans un établissement d'une autre société"), HORS_PORTEE_SOCIETE, HORS_PORTEE_RESPONSABLE])
r('identifiants', 'identifiants_forme', "Le tirage donne huit chiffres, sans zéro en tête ; aucun geste ne saisit l'identifiant.", [t('jetons.test.js', "l'identifiant de connexion se tire du secret de la base, jamais de la demande")])
r('identifiants', 'garde_identifiants', "Aucun geste ne change ni ne supprime un identifiant ; compte.modifier ne pose l'établissement que s'il était vide, une seule fois.", [sc("rôle : un vendeur devient administrateur, son identifiant garde son établissement"), sc("rôle : un administrateur devient membre, l'établissement choisi la première fois")])
r('identifiants', 'garde_identifiants_vidage', "Aucun geste ne vide la table ; la base le refuse en défense.")

# --- sirets_etablissements ---
r('sirets_etablissements', 'sirets_etablissements_pkey', "Le moteur tire l'id de son compteur ; aucun geste ne le saisit.", [IDENTITE])
r('sirets_etablissements', 'sirets_etablissements_siret_reserve',
  "etablissement.creer relit les SIRET réservés de la société avant l'écriture : celui que garde l'historique d'un établissement de la société est refusé, avec le nom de cet établissement. Un SIRET réservé par une autre société n'existe qu'après la clôture d'une inscription (module 2) : la base le refuserait alors par cette règle, sans message à elle (« Écarts à corriger »).",
  [sc("établissement : SIRET réservé à l'historique d'un établissement de la société")],
  [p(*CREER_ETABLISSEMENT, 'test_siret_reserve_a_l_historique'), p(*CREER_ETABLISSEMENT, 'test_siret_reserve_par_une_autre_societe_refuse_sans_rien_dire'),
   p('Tenancy', 'CreerUnEtablissementConcurrence', 'test_deux_creations_du_meme_siret', True)])
r('sirets_etablissements', 'sirets_etablissements_un_actuel', "etablissement.creer écrit une seule ligne actuelle pour le nouvel établissement ; aucun geste du module 1 ne change ni ne libère un SIRET.", [SIRET_AVEC_DES_ESPACES])
r('sirets_etablissements', 'sirets_etablissements_societe_id_foreign', "etablissement.creer écrit la société du compte connecté.", [],
  sans_test="ajouter au scénario « établissement : SIRET avec des espaces » la vérification de societe_id de la réservation.")
r('sirets_etablissements', 'sirets_etablissements_societe_id_etablissement_id_foreign', "La réservation vise l'établissement que le même geste vient de créer, dans la même société.", [SIRET_AVEC_DES_ESPACES])
r('sirets_etablissements', 'sirets_etablissements_sans_suppression_delete', "Aucun geste ne supprime une réservation ; la base le refuse en défense.", [SANS_SUPPRESSION])
r('sirets_etablissements', 'sirets_etablissements_sans_suppression_truncate', "Aucun geste ne vide la table ; la base le refuse en défense.", [SANS_SUPPRESSION])

# --- periodes_activite ---
r('periodes_activite', 'periodes_activite_pkey', "Le moteur tire l'id de son compteur ; aucun geste ne le saisit.", [IDENTITE])
r('periodes_activite', 'periodes_activite_une_ouverte',
  "etablissement.rouvrir refuse, avant d'ouvrir une période, un établissement qui n'est pas fermé ; etablissement.fermer ferme la période ouverte ; etablissement.creer n'en ouvre qu'une, et seulement dans une société validée.",
  [sc('réouverture : un établissement ouvert'), sc("fermeture : la période d'activité ouverte se ferme"), SIRET_AVEC_DES_ESPACES],
  [p('Tenancy', 'RouvrirUnEtablissement', 'test_etablissement_ouvert_refuse')])
r('periodes_activite', 'periodes_activite_etablissement_id_foreign', "La période vise l'établissement du geste, lu dans la portée de la session.", [HORS_PORTEE_SOCIETE, HORS_PORTEE_RESPONSABLE])
r('periodes_activite', 'periodes_activite_ouverte_par_foreign', "ouverte_par est le compte connecté.", [],
  sans_test="ajouter aux scénarios de création et de réouverture la vérification de ouverte_par, le compte connecté.")
r('periodes_activite', 'periodes_activite_fermee_par_foreign', "fermee_par est le compte connecté.", [],
  sans_test="ajouter au scénario « fermeture : la période d'activité ouverte se ferme » la vérification de fermee_par, le compte connecté.")
r('periodes_activite', 'periodes_activite_sans_suppression_delete', "Aucun geste ne supprime une période ; la base le refuse en défense.", [SANS_SUPPRESSION])
r('periodes_activite', 'periodes_activite_sans_suppression_truncate', "Aucun geste ne vide la table ; la base le refuse en défense.", [SANS_SUPPRESSION])

# --- affectations ---
r('affectations', 'affectations_pkey', "Le moteur tire l'id de son compteur ; aucun geste ne le saisit.", [IDENTITE])
r('affectations', 'affectations_uuid_unique', "L'uuid d'une affectation se tire du secret de la base ; aucun geste ne le saisit.", [UUID_TIRE])
r('affectations', 'affectations_user_id_etablissement_id_unique', "administrateur.portee, administrateur.creer et compte.modifier suppriment d'abord les affectations d'avant, puis insèrent la nouvelle portée, chaque établissement une seule fois.", [SANS_L_ACCES_A_TOUS], [p('Authorization', 'PorteeDUnAdministrateur', 'test_changement_de_portee_supprime_puis_insere')])
r('affectations', 'affectations_une_globale', "La portée « tous les établissements » s'écrit en une seule affectation sans établissement, après la suppression des affectations d'avant.", [sc("administrateur : paramètres de la société avec l'accès à tous")], [p('Authorization', 'PorteeDUnAdministrateur', 'test_tous_les_etablissements_en_une_affectation')])
r('affectations', 'affectations_un_etablissement_par_membre',
  "compte.modifier garde un membre dans l'établissement de son identifiant (`refus.comptes.etablissement_de_l_identifiant` avant l'écriture) et supprime son ancienne affectation avant d'en insérer une ; compte.creer n'en écrit qu'une.",
  [sc('rôle : un ancien membre redevient membre dans un autre établissement'), sc("rôle : un ancien membre redevient membre dans l'établissement de son identifiant")],
  [p('Authorization', 'ModifierUnCompte', 'test_membre_reste_dans_l_etablissement_de_son_identifiant')])
r('affectations', 'affectations_societe_id_foreign', "Les gestes des comptes écrivent la société du compte connecté.", [],
  sans_test="ajouter aux scénarios de création d'un compte la vérification de societe_id de l'affectation.")
r('affectations', 'affectations_societe_id_nomme_par_foreign', "nomme_par est le compte connecté, de la même société.", [],
  sans_test="ajouter aux scénarios de création et de nomination la vérification de nomme_par, le compte connecté.")
r('affectations', 'affectations_societe_id_user_id_foreign', "Le compte affecté est lu dans la portée de la session (introuvable sinon, avant l'écriture) ou vient d'être créé par le même geste.", [HORS_PORTEE_SOCIETE, HORS_PORTEE_RESPONSABLE])
r('affectations', 'affectations_societe_id_etablissement_id_foreign', "L'établissement est lu dans la portée de la session ; un établissement d'une autre société ou hors de la portée est introuvable avant l'écriture.", [sc("création : dans un établissement d'une autre société"), sc("administrateur : un établissement d'une autre société")])
r('affectations', 'affectations_coherentes_avec_le_role',
  "Les gestes des comptes retirent d'abord les cases et les affectations qui ne vont plus avec le nouveau rôle, puis écrivent le rôle ; ils contrôlent avant l'écriture les cases d'un rôle (`refus.autorisations.jamais_au_vendeur`, `refus.autorisations.notes_de_frais_de_l_observateur`) et l'établissement d'un membre (`refus.comptes.etablissement_de_l_identifiant`) ; le propriétaire et l'expert-comptable n'ont pas d'affectation (`refus.autorisations.compte_sans_autorisations`).",
  [sc('rôle : un responsable redevient vendeur'), sc('cases : les graphiques à un vendeur'), sc("cases : l'ajout des charges à un vendeur"), sc("cases : les notes de frais d'un observateur"), sc("cases : l'expert-comptable n'en a pas")],
  [p('Authorization', 'CocherLesAutorisations', 'test_cases_jamais_au_vendeur_ni_a_l_observateur'), p('Authorization', 'ModifierUnCompte', 'test_changement_de_role_retire_ce_qui_ne_va_plus')])
r('affectations', 'affectations_etablissement_jamais_change', "Aucun geste ne modifie l'établissement d'une affectation : un changement de portée supprime puis insère.", [SANS_L_ACCES_A_TOUS])

# --- autorisations_affectations ---
r('autorisations_affectations', 'autorisations_affectations_pkey', "autorisations.cocher et les gestes des comptes n'ajoutent que les cases qui manquent et retirent celles qui ne sont plus cochées : une case n'est jamais écrite deux fois.", [sc('cases : une case commune sans activité')], [p('Authorization', 'CocherLesAutorisations', 'test_recocher_n_ajoute_que_ce_qui_manque')])
r('autorisations_affectations', 'autorisations_affectations_affectation_id_foreign', "La case vise l'affectation du compte lu dans la portée de la session, ou celle que le même geste vient d'écrire.", [sc("cases : d'un vendeur, dans un autre établissement que le sien"), sc("cases : d'un administrateur, là où il n'est pas affecté")])
r('autorisations_affectations', 'autorisations_affectations_autorisation_foreign', "Une clé hors du référentiel est une saisie forgée, refusée avant l'écriture en erreur de structure, le détail à la console.", [],
  sans_test="ajouter le scénario d'une case forgée hors du référentiel : refus.base.structure, rien d'écrit.")
r('autorisations_affectations', 'autorisations_affectations_sans_responsable',
  "Les gestes qui cochent refusent avant l'écriture : sur un responsable, toute case autre que les trois que le propriétaire coche seul (`refus.autorisations.responsable_sans_case`) ; les graphiques et l'ajout des charges sur un vendeur ou un observateur (`refus.autorisations.jamais_au_vendeur`) ; les notes de frais sur un observateur (`refus.autorisations.notes_de_frais_de_l_observateur`).",
  [sc('cases : un responsable, hors de celles du propriétaire'), sc('cases : un responsable, celles du propriétaire'), sc('cases : les graphiques à un vendeur'), sc("cases : les notes de frais d'un observateur"), sc("création : l'ajout des charges à un observateur")],
  [p('Authorization', 'CocherLesAutorisations', 'test_responsable_seulement_les_cases_du_proprietaire'), p('Authorization', 'CocherLesAutorisations', 'test_cases_jamais_au_vendeur_ni_a_l_observateur')])
r('autorisations_affectations', 'autorisations_d_articles_seulement_avec_des_articles',
  "Les gestes qui cochent refusent avant l'écriture une case d'articles là où « Revente d'articles » n'est pas cochée, et le livre de police sans « Objets d'occasion » ; etablissement.activites retire ces cases quand l'activité se décoche.",
  [sc("cases : une case d'articles sans « Revente d'articles »"), sc("création : une case d'articles là où l'activité n'est pas cochée"), sc("cases : le livre de police d'un administrateur, sans « Objets d'occasion »"), sc('cases : une case commune sans activité')],
  [p('Authorization', 'CocherLesAutorisations', 'test_case_d_articles_sans_revente_d_articles')])

# --- autorisations_societe ---
r('autorisations_societe', 'autorisations_societe_pkey', "administrateur.creer, administrateur.portee et autorisations.cocher n'ajoutent que les autorisations de société qui manquent et retirent celles qui partent : aucune n'est écrite deux fois.", [SANS_L_ACCES_A_TOUS], [p('Authorization', 'CocherLesAutorisations', 'test_autorisation_de_societe_jamais_en_double')])
r('autorisations_societe', 'autorisations_societe_societe_id_foreign', "Les gestes écrivent la société du compte connecté.", [],
  sans_test="ajouter au scénario « administrateur : paramètres de la société avec l'accès à tous » la vérification de societe_id de l'autorisation.")
r('autorisations_societe', 'autorisations_societe_societe_id_user_id_foreign', "L'administrateur est lu dans la portée de la session (introuvable sinon, avant l'écriture) ou vient d'être créé par le même geste.", [HORS_PORTEE_SOCIETE])
r('autorisations_societe', 'autorisations_societe_autorisation_foreign', "Une clé hors du référentiel des autorisations de société est une saisie forgée, refusée avant l'écriture en erreur de structure.", [],
  sans_test="ajouter le scénario d'une autorisation de société forgée hors du référentiel : refus.base.structure, rien d'écrit.")
r('autorisations_societe', 'autorisations_societe_administrateur_seul',
  "administrateur.portee refuse, avant l'écriture, un compte qui n'est pas administrateur ; compte.modifier retire les autorisations de société d'un administrateur qui devient membre.",
  [sc("administrateur : la portée d'un vendeur"), sc("rôle : un administrateur devient membre, l'établissement choisi la première fois")],
  [p('Authorization', 'PorteeDUnAdministrateur', 'test_compte_qui_n_est_pas_administrateur')])

# --- référentiels ---
REFERENTIEL = "Lignes écrites par la migration de création (base/referentiels.js, égales à la liste « - Lignes : » de cahier/2, C14) ; aucun geste n'écrit un référentiel."
r('referentiel_autorisations_etablissement', 'referentiel_autorisations_etablissement_pkey', REFERENTIEL, [REFERENTIELS, t('referentiels.test.js', 'referentiel_autorisations_etablissement : les lignes de cahier/2, dans le même ordre')])
r('referentiel_autorisations_etablissement', 'referentiel_autorisations_etablissement_famille_connue', REFERENTIEL, [REFERENTIELS])
r('referentiel_autorisations_societe', 'referentiel_autorisations_societe_pkey', REFERENTIEL, [REFERENTIELS, t('referentiels.test.js', 'referentiel_autorisations_societe : les lignes de cahier/2, dans le même ordre')])

# --- sequences_documents ---
SEQUENCES = "Aucun document numéroté n'existe au module 1 : aucun geste n'écrit la table. tx.numeroSuivant la lit et l'incrémente dans la transaction de chaque document numéroté (premier document au module 5 de la maquette, L21 de PILIQI)."
r('sequences_documents', 'sequences_documents_pkey', SEQUENCES, [NUMEROS])
r('sequences_documents', 'sequences_documents_unique', SEQUENCES, [NUMEROS], [p('Facturation', 'NumerotationConcurrence', 'test_deux_documents_en_meme_temps_prennent_deux_numeros', True)])
r('sequences_documents', 'sequences_documents_etablissement_id_foreign', SEQUENCES, [NUMEROS])

# --- journal_audit ---
r('journal_audit', 'journal_audit_pkey', "Le moteur tire l'id de son compteur ; O.auditer, appelé dans la transaction de chaque geste, ne le saisit pas.", [IDENTITE])
r('journal_audit', 'journal_audit_uuid_unique', "O.auditer tire l'uuid de l'entrée du secret de la base ; il entre dans son contenu chaîné.", [UUID_TIRE])
r('journal_audit', 'journal_audit_societe_id_id_unique', "Unicité qui porte les clés composées vers le journal, impliquée par la clé primaire : aucune écriture ne l'atteint seule.")
r('journal_audit', 'journal_audit_sequence_etablissement', "O.auditer prend la séquence suivante de la tête de la chaîne de l'établissement, dans la transaction du geste ; deux gestes passent l'un après l'autre dans la file du serveur.", [HMAC_DU_JOURNAL], [p('Audit', 'InscrireAuJournalConcurrence', 'test_deux_inscriptions_dans_la_meme_chaine', True)])
r('journal_audit', 'journal_audit_sequence_societe', "O.auditer prend la séquence suivante de la tête de la chaîne de la société, dans la transaction du geste ; deux gestes passent l'un après l'autre dans la file du serveur.", [CHAINE_DU_JOURNAL, HMAC_DU_JOURNAL], [p('Audit', 'InscrireAuJournalConcurrence', 'test_deux_inscriptions_dans_la_meme_chaine', True)])
r('journal_audit', 'journal_audit_societe_id_foreign', "O.auditer écrit la société du geste, celle de la session.", [CHAINE_DU_JOURNAL])
r('journal_audit', 'journal_audit_auteur_id_foreign', "O.auditer écrit le compte connecté, ou aucun auteur pour un événement du système.", [REINTEGRE_PAR_L_ADMINISTRATEUR])
r('journal_audit', 'journal_audit_societe_id_etablissement_id_foreign', "O.auditer écrit l'établissement du geste, lu dans la portée de la session, dans la même société.", [REINTEGRE_PAR_L_ADMINISTRATEUR])
r('journal_audit', 'journal_audit_effacement_apres_expiration_delete', "Aucun geste n'efface une entrée ; l'effacement après expiration est une procédure planifiée qui n'existe pas encore dans la maquette. La base le refuse avant la date.", [EFFACEMENT, EFFACEMENT_DU_JOURNAL], [p('Audit', 'EffacementDesEntrees', 'test_effacement_a_l_expiration_pas_une_milliseconde_avant')])
r('journal_audit', 'journal_audit_effacement_apres_expiration_truncate', "Aucun geste ne vide le journal. Comme dans PostgreSQL, le vidage d'une table que visent les clés d'autres tables est refusé avant ses déclencheurs : aucune écriture n'atteint ce déclencheur seul.", [VIDAGE_VISE, EFFACEMENT])
r('journal_audit', 'journal_audit_effacement_apres_expiration_update', "Aucun geste ne modifie une entrée ; la base le refuse en défense.", [EFFACEMENT])

# --- tetes_journal_audit ---
r('tetes_journal_audit', 'tetes_journal_audit_pkey', "Le moteur tire l'id de son compteur ; O.auditer ne le saisit pas.", [IDENTITE])
r('tetes_journal_audit', 'tetes_journal_audit_etablissement', "O.auditer relit la tête de la chaîne de l'établissement et ne la crée que si elle manque, puis la met à jour.", [HMAC_DU_JOURNAL])
r('tetes_journal_audit', 'tetes_journal_audit_societe', "O.auditer relit la tête de la chaîne de la société et ne la crée que si elle manque, puis la met à jour.", [CHAINE_DU_JOURNAL, HMAC_DU_JOURNAL])
r('tetes_journal_audit', 'tetes_journal_audit_societe_id_foreign', "O.auditer écrit la société du geste.", [CHAINE_DU_JOURNAL])
r('tetes_journal_audit', 'tetes_journal_audit_societe_id_etablissement_id_foreign', "O.auditer écrit l'établissement du geste, dans la même société.", [HMAC_DU_JOURNAL])
r('tetes_journal_audit', 'tetes_journal_audit_sans_suppression_delete', "Aucun geste ne supprime une tête ; la base le refuse en défense.", [SANS_SUPPRESSION])
r('tetes_journal_audit', 'tetes_journal_audit_sans_suppression_truncate', "Aucun geste ne vide la table ; la base le refuse en défense.", [SANS_SUPPRESSION])

# --- traces_audit ---
r('traces_audit', 'traces_audit_pkey', "Une trace par entrée du journal ; aucun geste du module 1 n'écrit de trace (les données fictives seules en portent).", [FICTIVES_PASSENT])
r('traces_audit', 'traces_audit_societe_id_foreign', "Aucun geste du module 1 n'écrit de trace ; celles des données fictives sont dans la société de leur entrée.", [FICTIVES_PASSENT])
r('traces_audit', 'traces_audit_societe_id_entree_audit_id_foreign', "Aucun geste du module 1 n'écrit de trace ; celles des données fictives visent une entrée de la même société.", [FICTIVES_PASSENT])
r('traces_audit', 'traces_audit_effacement_apres_expiration_delete', "Aucun geste n'efface une trace ; l'effacement au bout d'un an est une procédure planifiée qui n'existe pas encore dans la maquette. La base le refuse avant la date.", [EFFACEMENT], [p('Audit', 'EffacementDesTraces', 'test_trace_effacee_au_bout_d_un_an_jour_pour_jour')])
r('traces_audit', 'traces_audit_effacement_apres_expiration_truncate', "Aucun geste ne vide la table ; la base le refuse en défense.", [EFFACEMENT])
r('traces_audit', 'traces_audit_effacement_apres_expiration_update', "Aucun geste ne modifie une trace ; la base le refuse en défense.", [EFFACEMENT])

# --- actions_traitees ---
r('actions_traitees', 'actions_traitees_pkey', "Le moteur tire l'id de son compteur ; le serveur inscrit le jeton sans le saisir.", [IDENTITE])
r('actions_traitees', 'actions_traitees_etablissement_id_jeton_unique',
  "Le serveur contrôle le jeton d'établissement avant l'action : le même jeton avec un autre contenu, un autre compte ou un autre geste est refusé ; le même rend le résultat enregistré sans rien écrire ; le jeton d'un autre établissement reste libre. Aucun geste du catalogue du module 1 ne porte de jeton d'établissement (le premier arrive avec les ventes, module 6) : les tests le vérifient par un geste d'essai.",
  [JETON_ETABLISSEMENT_REJEU, JETON_ETABLISSEMENT_A1_A2, JETON_ETABLISSEMENT_MEME_COMPTE],
  [p('Tenancy', 'DemandesRepetees', 'test_jeton_d_un_etablissement_libre_dans_un_autre'), p('Tenancy', 'DemandesRepeteesConcurrence', 'test_deux_demandes_au_meme_jeton_n_ecrivent_qu_une_fois', True)])
r('actions_traitees', 'actions_traitees_etablissement_id_foreign', "Le serveur inscrit l'établissement de la session.", [JETON_ETABLISSEMENT_REJEU, JETON_ETABLISSEMENT_A1_A2])
r('actions_traitees', 'actions_traitees_user_id_foreign', "Le serveur inscrit le compte connecté. La clé est simple : la base accepterait un compte d'une autre société, que le contrôle de l'isolation trouve.", [JETON_ETABLISSEMENT_REJEU])

# --- actions_traitees_de_la_societe ---
r('actions_traitees_de_la_societe', 'actions_traitees_de_la_societe_pkey', "Le moteur tire l'id de son compteur ; le serveur inscrit le jeton sans le saisir.", [IDENTITE])
r('actions_traitees_de_la_societe', 'actions_traitees_de_la_societe_societe_id_jeton_unique',
  "Le serveur contrôle le jeton de société avant l'action (compte.creer, administrateur.creer) : le même jeton avec un autre contenu, un autre compte ou un autre geste est refusé ; le même, du même compte, rend le résultat enregistré sans rien écrire ; le jeton d'une autre société reste libre.",
  [JETON_MEME_COMPTE, JETON_AUTRE_CONTENU, JETON_AUTRE_COMPTE, JETON_AUTRE_GESTE, JETON_DU_MONDE, JETON_DEUX_ONGLETS],
  [p('Tenancy', 'DemandesRepetees', 'test_jeton_d_une_societe_libre_dans_une_autre'), p('Tenancy', 'DemandesRepeteesConcurrence', 'test_deux_demandes_au_meme_jeton_n_ecrivent_qu_une_fois', True)])
r('actions_traitees_de_la_societe', 'actions_traitees_de_la_societe_societe_id_foreign', "Le serveur inscrit la société de la session.", [JETON_INSCRIT])
r('actions_traitees_de_la_societe', 'actions_traitees_de_la_societe_user_id_foreign',
  "Le serveur inscrit le compte connecté. La clé est simple : la base accepterait un compte d'une autre société, que le contrôle de l'isolation trouve.",
  [JETON_INSCRIT, t('controles.test.js', "un compte d'une autre société dans la clé simple de actions_traitees_de_la_societe : la base l'accepte, son contrôle le trouve")])

# --- notifications ---
r('notifications', 'notifications_pkey', "L'id d'une notification est un uuid que O.prevenir tire du secret de la base, une notification par destinataire (LP-16) ; notification.lue la désigne par cet uuid, lu dans la portée de son seul destinataire.", [NOTIFICATION_LUE, sc("notification : forgée d'un autre type")])


# ---------------------------------------------------------------------------------------------------------------------
# Les lignes des règles
# ---------------------------------------------------------------------------------------------------------------------

def cellule(texte):
    if '|' in texte or '\n' in texte:
        ERREURS.append(f'caractère interdit dans une cellule : {texte[:80]}')
    return texte


def ligne(cellules):
    return '| ' + ' | '.join(cellule(x) for x in cellules) + ' |'


COMPTE_PAR_NATURE = {}
CLES_DE_LA_COLONNE = set()


def ligne_de_regle(table, regle, sorte):
    cle = f'{table}.{regle}'
    propre = f'refus.{table}.{regle}'
    raison = ANCIEN['regles'].get(cle)
    if raison is None:
        if propre not in CATALOGUE:
            ERREURS.append(f'{cle} : ni raison ni message')
        nature, message = 'métier', propre
    elif isinstance(raison, list):
        nature, message = 'structure · précontrôle', raison[1]
    else:
        nature, message = f'structure · {LIBELLES[raison]}', 'refus.base.structure'
    COMPTE_PAR_NATURE[nature] = COMPTE_PAR_NATURE.get(nature, 0) + 1
    CLES_DE_LA_COLONNE.add(message)
    donnees = R.get((table, regle))
    if donnees is None:
        ERREURS.append(f'{cle} : réaction absente')
        donnees = {'reaction': '', 'maquette': [], 'piliqi': [], 'sans_test': None}
    maquette = regles_cites(table, regle) + donnees['maquette']
    domaine, classe, _ = META[table]
    piliqi = [f'`tests/Feature/{domaine}/ReglesDeLaBase/{classe}Test` · `test_{regle}`'] + donnees['piliqi']
    return ligne([f'`{regle}`', table, f'{sorte} · {nature}', donnees['reaction'], f'`{message}`', ' ; '.join(maquette), ' ; '.join(piliqi)])


def tables_de(partie):
    return [table for table in SCHEMA['tables'] if SCHEMA['parties'][table] == partie]


def sections_des_parties():
    lignes = []
    compte = {}
    for partie in (1, 2, 6, 12):
        tables = tables_de(partie)
        lignes += [f'## {PARTIES[partie]}', '']
        lignes += ["Tables en service, avec le lot de PILIQI qui les crée (`cahier/5`, 3.2) et la classe des tests de leurs règles :", '']
        for table in tables:
            domaine, classe, lot = META[table]
            lignes.append(f'- `{table}` : {lot}, `tests/Feature/{domaine}/ReglesDeLaBase/{classe}Test`, {len(SCHEMA["regles"][table])} règles.')
        lignes += ['', '| Règle | Table | Nature | Réaction de la maquette | Message | Test de la maquette | Test de PILIQI |', '| --- | --- | --- | --- | --- | --- | --- |']
        for table in tables:
            for regle, sorte in SCHEMA['regles'][table]:
                lignes.append(ligne_de_regle(table, regle, sorte))
                compte[table] = compte.get(table, 0) + 1
        lignes.append('')
    voulues = {(table, regle) for table in SCHEMA['tables'] for regle, _ in SCHEMA['regles'][table]}
    for cle in R:
        if cle not in voulues:
            ERREURS.append(f'réaction pour une règle absente : {cle}')
    return lignes, compte


# ---------------------------------------------------------------------------------------------------------------------
# Comportement du serveur, ce que la maquette ne prouve pas, démonstration seule
# ---------------------------------------------------------------------------------------------------------------------

def section_du_serveur():
    lignes = ['## Comportement du serveur de la maquette', '',
              "Règles du serveur de la maquette (`base/serveur.js`) qui ne sont pas des règles de la base mais que PILIQI doit tenir de même. Le plan les décrit pour la maquette (`PLAN-BASE-DANS-LE-NAVIGATEUR.md`, 1.9) ; la colonne « Où » dit où `cahier/5` les place pour PILIQI, et « Écarts à corriger » ce qu'il n'y place pas encore.", '',
              '| Comportement | Où | Test de la maquette | Test de PILIQI |', '| --- | --- | --- | --- |']
    rangs = [
        ("Demande répétée : même jeton, même contenu, même compte et même geste rendent le résultat enregistré, sans rien écrire ; un autre contenu, un autre compte ou un autre geste reçoivent `refus.jeton.autre_demande` ; le jeton d'une autre société ou d'un autre établissement reste libre ; un refus n'inscrit pas son jeton.",
         "plan, 1.9, étape 6 ; `cahier/5`, L08 (« jetons »)",
         [JETON_MEME_COMPTE, JETON_AUTRE_CONTENU, JETON_AUTRE_COMPTE, JETON_AUTRE_GESTE, JETON_DU_MONDE, JETON_ETABLISSEMENT_A1_A2, JETON_REFUSE_LIBRE, JETON_DEUX_ONGLETS],
         [p('Tenancy', 'DemandesRepetees', 'test_meme_jeton_meme_contenu_rend_le_resultat_enregistre'), p('Tenancy', 'DemandesRepetees', 'test_meme_jeton_autre_contenu_refuse'),
          p('Tenancy', 'DemandesRepetees', 'test_meme_jeton_autre_compte_refuse'), p('Tenancy', 'DemandesRepetees', 'test_jeton_d_une_societe_libre_dans_une_autre'),
          p('Tenancy', 'DemandesRepetees', 'test_un_refus_n_inscrit_pas_son_jeton'), p('Tenancy', 'DemandesRepeteesConcurrence', 'test_deux_demandes_au_meme_jeton_n_ecrivent_qu_une_fois', True)]),
        ("Le rejeu se contrôle comme une demande neuve : tout contrôle de l'auteur est dans la cible ; l'action d'un geste à jeton ne lit aucun droit de son auteur ; un auteur qui a perdu un droit ou sa portée reçoit exactement la réponse d'une demande neuve (E1).",
         "plan, 1.9, « Ce que contrôle la cible » ; `cahier/5` ne le place pas",
         [t('jetons.test.js', "E1 : chaque droit qu'exige la cible d'un geste à jeton a son scénario de rejeu qui le retire"),
          t('jetons.test.js', "E1 : l'action d'un geste à jeton ne lit aucun droit de son auteur (affectation, case, autorisation de société), ni par tx ni par ses lectures ; elle lève, sans rien écrire"),
          t('jetons.test.js', "rejeu après la perte du droit : le refus de la demande neuve, sans l'identifiant du compte créé"),
          t('jetons.test.js', 'rejeu après la perte de la portée : introuvable, comme la demande neuve, sans rien rendre du compte'),
          t('verifier.test.js', "C9 (E1) : l'action d'un geste à jeton ne contrôle jamais son auteur, ni directement ni par une fonction du fichier ; sans jeton, ou dans la cible, c'est permis")],
         [p('Tenancy', 'DemandesRepetees', 'test_rejeu_d_un_auteur_qui_a_perdu_son_droit_recoit_la_reponse_d_une_demande_neuve'), p('Tenancy', 'DemandesRepetees', 'test_rejeu_d_un_auteur_hors_de_sa_portee_est_introuvable')]),
        ("Lecture seule : les contrôles du serveur, la cible et le rejeu tournent dans une transaction en lecture seule, comme une transaction `READ ONLY` de PostgreSQL ; une écriture, un numéro ou un tirage y est refusé sans qu'aucun compteur n'avance (E3).",
         "plan, 1.9, « Ce que contrôle la cible » ; `cahier/5` ne le place pas",
         [t('jetons.test.js', 'E3 : les contrôles et la cible se font en lecture seule ; une cible ou une autorisation qui écrit, numérote ou tire est refusée, sans rien écrire ni avancer'),
          t('jetons.test.js', "E3 : le rejeu n'écrit jamais, même par la transaction que la cible lui a laissée ; aucun compteur ni tirage n'avance"),
          t('jetons.test.js', "E3 : la cible ne rend que des données : ni transaction, ni fonction, ni lecteur, ni objet qui n'est pas simple")],
         [p('Tenancy', 'DemandesRepetees', 'test_rejeu_en_lecture_seule_n_ecrit_rien_ni_n_avance_de_sequence')]),
        ("Forme de la réponse : un geste à jeton déclare les champs de sa réponse ; seuls ces champs sortent, à la demande neuve comme au rejeu, et chaque référence se relit dans la portée de la session (E2).",
         "plan, 1.9, « Ce que contrôle la cible » ; `cahier/5` ne le place pas",
         [t('jetons.test.js', "E2 : seuls les champs de la forme sortent, à la demande neuve comme au rejeu ; un autre champ est une erreur du code qui n'écrit rien et laisse le jeton libre"),
          t('jetons.test.js', 'E2 : chaque geste à jeton du catalogue déclare la forme de sa réponse, et aucun autre'),
          t('jetons.test.js', "E2 : une référence de la réponse se relit dans la portée de la session ; une ligne que l'auteur ne voit pas rend Introuvable, à la demande neuve comme au rejeu, sans rien d'elle")],
         [p('Tenancy', 'ReponseDesGestes', 'test_seuls_les_champs_declares_sortent'), p('Tenancy', 'ReponseDesGestes', 'test_une_reference_se_relit_dans_la_portee')]),
        ("Aucune sortie d'`id` : une ligne se désigne par son uuid, dans les données comme dans la réponse ; une réponse qui porterait une clé `id`, `*_id`, une colonne secrète ou une clé symbole est refusée, rien n'étant écrit.",
         "plan, 1.9 ; `cahier/5`, 2.5 (le locataire et chaque fiche par leur uuid)",
         [t('serveur.test.js', "un résultat qui porterait un id, une clé « *_id » ou une colonne secrète : refus.base.structure, rien d'écrit, détail à la console"),
          t('serveur.test.js', "une confirmation qui porterait un id, ou qui lève : refus.base.structure, et rien n'est écrit (la réponse se vérifie avant la validation)"),
          t('session.test.js', "la session des écrans (Session.courante, Session.portee) désigne le compte, la société et l'établissement par leur uuid, jamais par un id")],
         [p('Tenancy', 'DesignationParUuid', 'test_aucune_reponse_ne_porte_d_id'), p('Tenancy', 'DesignationParUuid', 'test_un_id_dans_l_adresse_ne_designe_rien')]),
        ("Session écrite avant la validation, lue après : un geste qui change la session l'écrit avant de valider sa transaction ; tant qu'elle n'est pas validée, l'onglet lit la session d'avant ; une transaction annulée remet la session d'avant (N2).",
         "plan, 1.9, étapes 6 et 7 ; `cahier/5` ne le place pas",
         [t('session.test.js', "N2 a : tant que sa transaction n'est pas validée, la session écrite ne se lit pas ; IndexedDB plein, la connexion est refusée et la session d'avant revient"),
          t('serveur.test.js', "la session s'écrit avant la validation : un stockage qui refuse d'écrire annule toute la connexion, et le refus dit vrai"),
          t('serveur.test.js', "une validation qui échoue après l'écriture de la session remet la session d'avant")],
         [p('Authorization', 'SessionEtTransaction', 'test_la_session_ne_change_qu_apres_la_validation'), p('Authorization', 'SessionEtTransaction', 'test_une_transaction_annulee_garde_la_session_d_avant')]),
        ("Session et autorisation relues dans la transaction : un compte suspendu ou une case décochée entre le contrôle et l'écriture font refuser le geste.",
         "plan, 1.9, étape 6 ; `cahier/5` ne le place pas",
         [t('serveur.test.js', "la session se relit dans la transaction : un compte suspendu entre le contrôle et l'écriture est introuvable"),
          t('serveur.test.js', "l'autorisation se relit dans la transaction : une case décochée entre le contrôle et l'écriture refuse")],
         [p('Authorization', 'DroitsDansLaTransactionConcurrence', 'test_case_decochee_entre_le_controle_et_l_ecriture_refuse', True), p('Authorization', 'DroitsDansLaTransactionConcurrence', 'test_compte_suspendu_entre_le_controle_et_l_ecriture_refuse', True)]),
        ("Refus de la base : une règle du catalogue rend sa clé `refus.<table>.<règle>`, sa règle et ses paramètres ; une règle hors du catalogue rend `refus.base.structure`, le détail à la console seulement.",
         "plan, 1.9, étape 9, et 1.10",
         [t('serveur.test.js', 'une règle de la base du catalogue : sa clé, sa règle et ses paramètres'),
          t('serveur.test.js', "une règle de la base absente du catalogue (le SIREN d'une autre société) : refus.base.structure, détail à la console seulement")],
         [p('Tenancy', 'RefusDeLaBase', 'test_regle_du_catalogue_rend_son_message'), p('Tenancy', 'RefusDeLaBase', 'test_regle_hors_du_catalogue_rend_le_message_generique')]),
    ]
    for comportement, ou, maquette, piliqi in rangs:
        lignes.append(ligne([comportement, ou, ' ; '.join(maquette), ' ; '.join(piliqi)]))
    lignes.append('')
    return lignes


def section_ne_prouve_pas():
    lignes = ['## Ce que la maquette ne prouve pas', '',
              '| Point | Ce que fait la maquette | Test de PILIQI |', '| --- | --- | --- |']
    rangs = [
        ("Le refus de PostgreSQL lui-même, pour chaque règle de ce tableau.",
         "Un seul moteur applique les règles déclarées dans `SCHEMA`, tirées de `cahier/2` (C1) ; `regles.test.js` atteint chaque règle.",
         "Chaque ligne des parties ci-dessus : `tests/Feature/<Domaine>/ReglesDeLaBase/<Modèle>Test` · `test_<règle>`, un test par règle, sur PostgreSQL 18."),
        ("La sécurité du serveur : CSRF, sessions (régénération à la connexion, expiration), limites de débit des routes publiques et des essais de connexion.",
         "Sans objet : la fonction serveur de la maquette est dans la page.",
         ' ; '.join([p('Authorization', 'SecuriteDuServeur', 'test_requete_sans_jeton_csrf_refusee'), p('Authorization', 'SecuriteDuServeur', 'test_session_regeneree_a_la_connexion'), p('Authorization', 'Connexion', 'test_limite_de_debit_des_essais_de_connexion')])),
        ("La concurrence entre deux vrais postes : PostgreSQL ne fait pas passer les demandes l'une après l'autre.",
         "La file d'un onglet et la transaction d'IndexedDB font passer les gestes l'un après l'autre (`persistance.test.js`, deux onglets).",
         "Le groupe `concurrence` : chaque test marqué (groupe `concurrence`) dans ce fichier."),
        ("La vraie signature : le journal d'audit est chaîné par HMAC avec la clé publique « piliqi-demonstration » ; la clé de production et la caisse sécurisée viennent à l'étape 15.",
         "La chaîne se recalcule et ses têtes la terminent.",
         ' ; '.join([p('Audit', 'ChaineDuJournal', 'test_empreinte_avec_la_cle_de_production_et_son_identifiant'), p('CaisseSecurisee', 'RegistreSigne', 'test_signature_du_registre_avec_la_cle_de_production')])),
        ("La copie du catalogue des messages : `lang/fr.json` de PILIQI est la copie de `demo/messages-fr.json`.",
         "`messages.test.js` tient le catalogue de la maquette ; C6 le compare au code et à ce tableau.",
         '`tests/Unit/CatalogueDesMessagesTest` · `test_lang_fr_egale_le_catalogue_de_la_maquette`'),
        ("`app:verifier-isolation` : la vérification nocturne de toute la base, par Laravel et par SQL.",
         "`controles.test.js` rejoue sur le moteur les requêtes de « Contrôles par table » de `cahier/2` pour les tables du module 1.",
         p('Tenancy', 'VerifierIsolation', 'test_chaque_defaut_plante_est_trouve_et_nomme')),
        ("Les effacements à l'échéance : jetons des demandes répétées après 30 jours, traces techniques après un an, entrées du journal d'audit à leur date.",
         "Le planificateur ne les fait pas encore ; les déclencheurs refusent l'effacement avant la date (`declencheurs.test.js`).",
         ' ; '.join([p('Tenancy', 'EffacementDesJetons', 'test_jeton_efface_au_trentieme_jour_pas_au_vingt_neuvieme'), p('Audit', 'EffacementDesTraces', 'test_trace_effacee_au_bout_d_un_an_jour_pour_jour'), p('Audit', 'EffacementDesEntrees', 'test_effacement_a_l_expiration_pas_une_milliseconde_avant')])),
        ("La fermeture des sessions à la requête suivante : PILIQI compare le numéro des sessions de la session Laravel à celui du compte à chaque requête.",
         "Le serveur compare le numéro à chaque appel (`fermeture-des-sessions.test.js`).",
         p('Authorization', 'FermetureDesSessions', 'test_session_au_numero_perime_deconnectee_a_la_requete_suivante')),
    ]
    for point, maquette, piliqi in rangs:
        lignes.append(ligne([point, maquette, piliqi]))
    lignes += ['', 'Les tests du groupe `concurrence` nommés dans ce fichier :', '']
    lignes += [f'- {texte}' for texte in CONCURRENCE]
    lignes.append('')
    return lignes


def section_demonstration():
    return ['## Démonstration seule', '',
            "Ce qui n'existe que dans la maquette, sans règle de la base ni test de PILIQI :", '',
            "- `Demonstration.comptes()` : la lecture de tous les comptes fictifs pour « Qui regarde » ; C7 la refuse à tout écran hors de `demonstration.js`.",
            f"- `connexion.demonstration` : la connexion sans mot de passe par le bandeau ({t('session.test.js', 'connexion.demonstration : chaque compte arrive dans son espace')}) ; PILIQI n'a que sa connexion (L07).",
            "- `__piliqi.lire` : l'accès des tests à la base, dans le mode test de la page de travail seulement.",
            f"- Les données fictives (`demo/fictif/`), l'enregistrement dans IndexedDB et « Réinitialiser » ({t('persistance.test.js', '« Réinitialiser » : tout repart du monde, l\'autre onglet relit tout, aucun identifiant ne revient')}).",
            "- Les messages `demonstration.memoire_seule`, `demonstration.pas_encore`, `demonstration.reinitialisee`, `demonstration.remise_a_zero.illisible`, `demonstration.remise_a_zero.version` et `refus.base.quota` (IndexedDB plein).",
            "- La clé publique « piliqi-demonstration » du journal d'audit.", '']


# ---------------------------------------------------------------------------------------------------------------------
# Ce que les règles de l'éditeur disent que la base refuse
# ---------------------------------------------------------------------------------------------------------------------

def phrase(fichier, extrait):
    chemin = CLAUDE_MD if fichier == 'CLAUDE.md' else REGLES_DE_L_EDITEUR / fichier
    texte = chemin.read_text(encoding='utf-8')
    if extrait not in texte:
        ERREURS.append(f'phrase absente de {fichier} : {extrait[:80]}')
    return extrait


AUTEURS_DE_L_ETABLISSEMENT = ['mouvements_stock.mouvements_stock_auteur_de_l_etablissement', 'factures_achat.factures_achat_auteur_de_l_etablissement', 'avoirs_fournisseur.avoirs_fournisseur_auteur_de_l_etablissement', 'pieces_fournisseur.pieces_fournisseur_auteur_de_l_etablissement', 'inventaires_ouverture.inventaires_ouverture_auteur_de_l_etablissement', 'rachats.rachats_auteur_de_l_etablissement', 'livres_police.livres_police_auteur_de_l_etablissement', 'mentions_rachat.mentions_rachat_auteur_de_l_etablissement', 'presentations_livre.presentations_livre_auteur_de_l_etablissement']
GARDES_DE_VENTE = ['factures.garde_vente_factures', 'paiements.garde_vente_paiements', 'enregistrements_fiscaux.garde_vente_enregistrements_fiscaux']
GRAND_LIVRE = ['mouvements_stock.mouvements_stock_justifies', 'mouvements_stock.mouvements_stock_auteur_du_document', 'mouvements_stock.mouvements_stock_ajout_seul_update', 'mouvements_stock.mouvements_stock_ajout_seul_delete', 'mouvements_stock.mouvements_stock_ajout_seul_truncate', 'produits.produits_stock_par_le_grand_livre']
RACHATS_AJOUT_SEUL = ['rachats.rachats_ajout_seul_update', 'rachats.rachats_ajout_seul_delete', 'rachats.rachats_ajout_seul_truncate']

ECART_FABRIQUES = "écart : aucune règle de `cahier/2` ne refuse encore le mouvement de stock d'un article fabriqué ou préparé ; le plan (module 5) ajoute la colonne `suivi_stock` de `produits` et la clé de `mouvements_stock` vers `produits (etablissement_id, id, suivi_stock)`, report des types d'activité (`cahier/5`, 1.2)"

# (fichier, extrait exact, règles, état) ; un état qui commence par « écart » renvoie à « Écarts à corriger ».
PHRASES = [
    ('achats-et-stock.md', "chaque mouvement désigne le document de son établissement qui le justifie (vente émise, avoir émis, facture d'achat ou inventaire d'ouverture validé, avoir fournisseur émis, cession, objet inscrit au livre de police, pièce de correction d'un rachat et, avec la partie 7 de la base de données, contrat de dépôt et restitution d'un invendu), dans la limite de ses lignes, au nom de qui a fait ce document ; la base refuse tout autre mouvement et toute autre écriture du stock",
     GRAND_LIVRE, 'tenue'),
    ('achats-et-stock.md', "Seul un produit suivi en stock a des mouvements : la base refuse tout mouvement d'un article fabriqué ou préparé par l'entreprise",
     [], ECART_FABRIQUES),
    ('achats-et-stock.md', "Un objet racheté entre au grand livre une seule fois, par son inscription au livre de police (unique en base)",
     ['mouvements_stock.mouvements_stock_objet_rachete_id_unique'], 'tenue'),
    ('achats-et-stock.md', "D'ici l'étape 7, la base refuse tout ajustement sans document.",
     ['mouvements_stock.mouvements_stock_justifies'], 'tenue'),
    ('achats-et-stock.md', "Une ligne inscrite ne se modifie ni ne s'efface, ce que la base refuse, hors l'effacement de l'identité ci-dessous",
     RACHATS_AJOUT_SEUL, 'tenue'),
    ('achats-et-stock.md', "La base ne permet sur la ligne que cet effacement, par une seule fonction, inscrite au journal d'audit",
     ['rachats.rachats_ajout_seul_update'], 'tenue'),
    ('achats-et-stock.md', "une inscription au-delà est refusée par la base, même sous des inscriptions simultanées",
     ['rachats.rachats_lot_dans_son_total'], 'tenue'),
    ('achats-et-stock.md', "chaque objet racheté devient un produit d'occasion, lié à son objet (unique en base)",
     ['produits.produits_objet_rachete_id_unique'], 'tenue'),
    ('achats-et-stock.md', "un produit d'occasion, de l'inventaire d'ouverture compris, a un stock de 0 ou 1, ce que la base tient",
     ['produits.produits_stock_d_un_objet'], 'tenue'),
    ('cabinets.md', "Ils ne saisissent rien dans un établissement (ni vente, ni achat, ni fournisseur, ni inventaire, ni produit, ni réglage), et la base le refuse.",
     AUTEURS_DE_L_ETABLISSEMENT + ['fournisseurs.fournisseurs_jamais_ecrits_par_un_comptable'] + GARDES_DE_VENTE,
     "écart : ni produit (`produits`) ni réglage (`etablissements`) n'a de garde de son auteur dans `cahier/2`"),
    ('cabinets.md', "La base n'accepte pour un cabinet ou pour l'expert-comptable déclaré d'une société que les huit cases de leur référentiel, dont « Charges : voir, ajouter, saisir et valider », qu'aucun compte de la société ne reçoit jamais ; elle refuse toute autre autorisation pour eux, toute écriture de leurs comptes dans une table d'un établissement du client, et toute vente ou tout encaissement au nom d'un compte d'un cabinet dans un établissement d'un client ou d'un compte d'expert-comptable de la société.",
     ['autorisations_cabinet.autorisations_cabinet_autorisation_foreign', 'autorisations_affectations.autorisations_affectations_autorisation_foreign', 'users.users_role_coherent_avec_les_droits'] + AUTEURS_DE_L_ETABLISSEMENT + GARDES_DE_VENTE, 'tenue'),
    ('cabinets.md', "la base refuse une déclaration dans une société qui attend son code",
     [], "écart : aucune règle de `cahier/2` ne le dit ; `liens_cabinet_declaration_sans_compte_ouvert`, sans description, est à relire au module 14"),
    ('cabinets.md', "c'est un membre du cabinet ou le propriétaire dont la qualité d'expert-comptable inscrit ou de salarié autorisé est vérifiée et en cours, et la base refuse tout autre, stagiaire et professionnel à accès partiel compris",
     ['equipes_dossier.equipes_dossier_d_un_compte_du_cabinet'], "écart : la qualité vérifiée et en cours, et le signataire unique du dossier, n'ont pas de règle dans `cahier/2`"),
    ('caisse-et-clotures.md', "la base ne permet sur elle que cet effacement, par une seule fonction, journalisée",
     ['rachats.rachats_ajout_seul_update'], 'tenue'),
    ('catalogue.md', "il n'a jamais de stock : la base refuse tout mouvement de stock pour lui",
     [], ECART_FABRIQUES),
    ('charges-et-tva.md', "Validée, elle ne se modifie ni ne s'efface jamais, ni sa pièce (la base le garantit)",
     ['charges.charges_validee_figee', 'charges.charges_validee_jamais_effacee', 'pieces_de_charge.pieces_de_charge_jamais_modifiees', 'pieces_de_charge.pieces_de_charge_effacees_avant_la_validation'], 'tenue'),
    ('charges-et-tva.md', "une déclaration ne s'efface jamais (la base le garantit)",
     ['credits_de_tva.credits_de_tva_sans_suppression_delete', 'credits_de_tva.credits_de_tva_sans_suppression_truncate'], 'tenue'),
    ('charges-et-tva.md', "Une société membre d'un assujetti unique n'en a pas, le représentant du groupe déclarant sa TVA (la base le refuse aussi).",
     ['credits_de_tva.credits_de_tva_d_une_societe_au_reel'], "tenue, sans description dans `cahier/2` : sa description doit dire qu'elle refuse la société membre d'un assujetti unique (module 10)"),
    ('charges-et-tva.md', "la note porte son jeton de demande répétée, s'inscrit au journal d'audit de la société et ne s'efface jamais (la base le garantit)",
     [], "écart : la CA3 notée n'a pas encore de table dans `cahier/2` (module 10)"),
    ('comptes-et-equipe.md', "hors les graphiques du tableau de bord, qui ne se cochent jamais à un vendeur ni à un observateur (la base le refuse)",
     ['autorisations_affectations.autorisations_affectations_sans_responsable', 'affectations.affectations_coherentes_avec_le_role'], 'tenue'),
    ('comptes-et-equipe.md', "seul le propriétaire la coche, à un administrateur, qui voit et ajoute alors les charges de « Toute la société » et celles des établissements de sa portée où elle est cochée, ou à un responsable, qui voit et ajoute celles de son établissement, jamais à un vendeur ni à un observateur (la base le refuse).",
     ['autorisations_affectations.autorisations_affectations_sans_responsable', 'affectations.affectations_coherentes_avec_le_role'], 'tenue'),
    ('comptes-et-equipe.md', "la base refuse toute autre vente et tout autre encaissement en leur nom.",
     GARDES_DE_VENTE, 'tenue'),
    ('societe-et-etablissements.md', "Tant que le régime de TVA de la société n'est pas choisi, PILIQI refuse de même toute opération commerciale réelle d'un établissement d'un territoire de la TVA, la base aussi",
     ['devis.garde_regime_tva_devis', 'enregistrements_fiscaux.garde_regime_tva_enregistrements_fiscaux'], 'tenue'),
    ('societe-et-etablissements.md', "aucun écran ni aucune procédure de l'éditeur ne le change, d'aucun type vers aucun autre, et la base refuse toute modification.",
     ['societes.societes_type_d_activite_connu_et_fixe'], 'tenue'),
    ('societe-et-etablissements.md', "une case ne se décoche plus dès qu'un document de l'établissement en dépend, ce que la base garantit.",
     ['etablissements.etablissements_activite_gardee_par_ses_documents'], 'tenue'),
    ('societe-et-etablissements.md', "« Objets d'occasion », qui exige « Revente d'articles » (contrainte en base)",
     ['etablissements.etablissements_occasion_avec_articles'], 'tenue'),
    ('societe-et-etablissements.md', "décocher l'une de ces cases retire, dans le même geste, les autorisations qui n'y ont plus d'objet, ce que la base garantit.",
     ['etablissements.etablissements_activites_gardees_par_les_autorisations', 'autorisations_affectations.autorisations_d_articles_seulement_avec_des_articles'], 'tenue'),
    ('societe-et-etablissements.md', "la base refuse ses produits suivis en stock, factures d'achat, avoirs fournisseur et inventaires d'ouverture.",
     ['produits.produits_seulement_avec_des_articles', 'factures_achat.factures_achat_seulement_avec_des_articles', 'avoirs_fournisseur.avoirs_fournisseur_seulement_avec_des_articles', 'inventaires_ouverture.inventaires_ouverture_seulement_avec_des_articles'], 'tenue'),
    ('CLAUDE.md', "la base refuse toute vente et tout encaissement du propriétaire dans un établissement où la case n'était pas cochée au moment de la vente, d'un compte d'un cabinet dans un établissement d'un client et d'un expert-comptable de la société",
     GARDES_DE_VENTE, 'tenue'),
    ('CLAUDE.md', "le grand livre du stock est en ajout seul, chaque mouvement désigne le document de son établissement qui le justifie, et la base refuse tout autre mouvement et toute autre écriture du stock, tout ajustement sans document compris",
     GRAND_LIVRE, 'tenue'),
]


def section_des_phrases():
    lignes = ["## Ce que les règles disent que la base refuse", '',
              "Chaque phrase de `.claude/rules/` et de `CLAUDE.md` (copies de l'éditeur) qui dit que la base refuse, garantit, tient ou n'accepte que quelque chose, citée mot pour mot, avec les règles de `cahier/2` qui la tiennent (`table.règle`). Une phrase sans règle est une correction à faire dans `cahier/2`, dans le module de son thème (« Écarts à corriger »). C11 vérifie que chaque règle nommée existe dans `SCHEMA`.", '',
              '| Fichier | Phrase | Règles de `cahier/2` | État |', '| --- | --- | --- | --- |']
    for fichier, extrait, regles, etat in PHRASES:
        phrase(fichier, extrait)
        cellule_regles = ' ; '.join(f'`{nom}`' for nom in regles) if regles else 'aucune'
        lignes.append(ligne([f'`{fichier}`', f'« {extrait} »', cellule_regles, etat]))
    lignes.append('')
    return lignes


# ---------------------------------------------------------------------------------------------------------------------
# Écarts à corriger
# ---------------------------------------------------------------------------------------------------------------------

# Clés de refus que tient une règle de la base sans être dans la colonne Message.
TENUES_AILLEURS = {
    'refus.autorisations.jamais_au_vendeur': ['autorisations_affectations.autorisations_affectations_sans_responsable', 'affectations.affectations_coherentes_avec_le_role'],
    'refus.autorisations.notes_de_frais_de_l_observateur': ['autorisations_affectations.autorisations_affectations_sans_responsable', 'affectations.affectations_coherentes_avec_le_role'],
    'refus.comptes.role_fixe': ['users.users_expert_comptable_de_sa_declaration'],
    'refus.comptes.pas_de_membre_dans_un_cabinet': ['users.users_role_coherent_avec_les_droits'],
    'refus.administrateurs.pas_dans_un_cabinet': ['users.users_role_coherent_avec_les_droits'],
    'refus.autorisations.compte_sans_autorisations': ['users.users_role_coherent_avec_les_droits', 'affectations.affectations_coherentes_avec_le_role'],
}

GESTE = "contrôle du geste : aucune règle ; l'écrire comme tel dans `cahier/6` si l'éditeur l'accepte"
AUTORISATION = "contrôle d'autorisation ou de portée : PILIQI le tient par ses policies et ses scopes (`cahier/5`, L04, L06), sans règle de la base"
AUTHENTIFICATION = "contrôle de la connexion : PILIQI le tient par son authentification (`cahier/5`, 2.6 et L07), sans règle de la base, qui ne garde que l'empreinte du mot de passe"

# Clés de refus de la maquette sans règle de la base, et la correction proposée.
SANS_REGLE = [
    ('refus.etablissements.code_invalide', "contrainte `etablissements_code_forme` : `code ~ '^[A-Z0-9]{2,10}$'`"),
    ('refus.etablissements.siret_invalide', "contrainte `etablissements_siret_forme` : `siret ~ '^[0-9]{14}$'` ; la clé de contrôle reste au geste"),
    ('refus.etablissements.siret_hors_du_siren', "déclencheur `etablissements_siret_du_siren` : le SIRET commence par le SIREN de la société"),
    ('refus.etablissements.nom_obligatoire', "contrainte `etablissements_nom_non_vide` : `btrim(nom) <> ''`"),
    ('refus.etablissements.ville_obligatoire', "contrainte `etablissements_ville_non_vide` : `btrim(ville) <> ''`"),
    ('refus.etablissements.adresse_invalide', "aucune règle à ajouter : la longueur est celle du type `varchar(255)` de la colonne, que PostgreSQL tient ; l'écrire dans `cahier/6`"),
    ('refus.etablissements.mention_obligatoire', "contrainte `etablissements_mentions_non_vides` : chaque mention non vide, de 500 caractères au plus"),
    ('refus.etablissements.code_postal_invalide', "contrainte `etablissements_code_postal_forme` : `code_postal ~ '^[0-9]{5}$'`"),
    ('refus.etablissements.commune_invalide', "contrainte `etablissements_code_commune_forme` : un code commune vide, ou de cinq chiffres, ou 2A ou 2B suivi de trois chiffres"),
    ('refus.etablissements.commune_et_code_postal', GESTE + " (`etablissements_territoire_connu` tient le territoire écrit)"),
    ('refus.etablissements.email_invalide', GESTE),
    ('refus.etablissements.telephone_invalide', GESTE),
    ('refus.etablissements.delais_de_relance', "déclencheur `etablissements_delais_relance_forme` : de 1 à 5 entiers croissants, de 1 à 365"),
    ('refus.etablissements.ferme', "déclencheur `etablissements_ferme_en_lecture_seule` : un établissement fermé ne change plus, hors sa réouverture (`cahier/5`, L11)"),
    ('refus.etablissements.deja_ferme', GESTE + " (transition sans objet)"),
    ('refus.etablissements.ne_se_rouvre_pas', "déclencheur `etablissements_cede_ne_se_rouvre_pas` : un établissement fermé pour une cession ne revient jamais à « actif »"),
    ('refus.etablissements.adresse_du_repertoire', "déclencheur `etablissements_adresse_du_repertoire` : l'adresse, la commune et le code postal ne changent que pour un établissement en diffusion partielle"),
    ('refus.societe.pas_active', "gardes du statut de la société, à écrire avec les statuts (module 2) : rien ne se crée ni ne se rouvre dans une société qui n'est pas active"),
    ('refus.comptes.etablissement_ferme', "déclencheur `affectations_dans_un_etablissement_ouvert` : l'équipe d'un établissement fermé ne change plus"),
    ('refus.comptes.nom_obligatoire', "contrainte `users_nom_non_vide` : `btrim(name) <> ''`"),
    ('refus.comptes.meme_role', GESTE + " (transition sans objet)"),
    ('refus.comptes.deja_retire', GESTE + " (transition sans objet)"),
    ('refus.comptes.pas_retire', GESTE + " (transition sans objet)"),
    ('refus.comptes.pas_suspendu', GESTE + " (transition sans objet)"),
    ('refus.comptes.pas_actif', GESTE + " (état du compte)"),
    ('refus.comptes.deja_responsable', GESTE + " (transition sans objet)"),
    ('refus.comptes.aucune_nomination_en_attente', GESTE + " (transition sans objet)"),
    ('refus.comptes.pas_un_membre', GESTE + " (chemin du geste)"),
    ('refus.comptes.nommer_par_son_geste', GESTE + " (chemin du geste)"),
    ('refus.comptes.present_obligatoire', GESTE + " (saisie du geste)"),
    ('refus.administrateurs.portee_vide', "déclencheur différé `users_administrateur_avec_une_portee` : un administrateur a au moins une affectation à la fin de la transaction"),
    ('refus.administrateurs.parametres_avec_tous', "déclencheur `autorisations_societe_parametres_avec_tous` : `societe.parametres.gerer` seulement pour un administrateur affecté à tous les établissements"),
    ('refus.mot_de_passe.trop_court', GESTE + " (la base ne garde que l'empreinte du mot de passe)"),
    ('refus.mot_de_passe.identifiant', GESTE + " (la base ne garde que l'empreinte du mot de passe)"),
    ('refus.mot_de_passe.repete', GESTE + " (la base ne garde que l'empreinte du mot de passe)"),
    ('refus.mot_de_passe.suite', GESTE + " (la base ne garde que l'empreinte du mot de passe)"),
    ('refus.mot_de_passe.incorrect', AUTHENTIFICATION),
    ('refus.autorisation', AUTORISATION),
    ('page.introuvable', AUTORISATION),
    ('page.pas_ouverte', AUTORISATION),
    ('refus.connexion.impossible', AUTHENTIFICATION),
    ('refus.autorisations.au_dela_des_siennes', AUTORISATION),
    ('refus.comptes.decision_du_proprietaire', AUTORISATION),
    ('refus.comptes.ni_soi_ni_le_proprietaire', AUTORISATION),
    ('refus.comptes.acces_du_proprietaire', AUTORISATION),
]

HORS_DES_ECARTS = {'refus.base.structure', 'refus.base.quota'}

CLASSEMENTS = [
    ("`users_expert_comptable_de_sa_declaration`", "Nature « structure · hors du module » ; or compte.modifier refuse avant elle de changer le rôle de l'expert-comptable (`refus.comptes.role_fixe`), et `cahier/2` dit qu'elle refuse « tout compte qui prend ou quitte le rôle expert_comptable ».", "Nature « structure · précontrôle », Message `refus.comptes.role_fixe`."),
    ("`affectations_un_etablissement_par_membre`", "Nature « structure · précontrôle » par `refus.comptes.etablissement_de_l_identifiant` ; ce précontrôle tient la clause de `affectations_coherentes_avec_le_role` sur l'établissement de l'identifiant, et l'unicité elle-même est préparée par le geste, qui supprime l'ancienne affectation avant d'insérer.", "`affectations_un_etablissement_par_membre` : « structure · préparée par le geste » ; `affectations_coherentes_avec_le_role` : « structure · précontrôle », avec ses clés."),
    ("`affectations_coherentes_avec_le_role`, `autorisations_affectations_sans_responsable`, `users_role_coherent_avec_les_droits`", "Chacune a plusieurs précontrôles, quand la colonne Message n'en tient qu'une : `affectations_coherentes_avec_le_role`, notée « préparée par le geste », en a quatre (`refus.autorisations.jamais_au_vendeur`, `refus.autorisations.notes_de_frais_de_l_observateur`, `refus.comptes.etablissement_de_l_identifiant`, `refus.autorisations.compte_sans_autorisations`) ; `autorisations_affectations_sans_responsable`, notée par `refus.autorisations.responsable_sans_case`, en a trois (celle-ci, `refus.autorisations.jamais_au_vendeur`, `refus.autorisations.notes_de_frais_de_l_observateur`) ; `users_role_coherent_avec_les_droits`, notée « préparée par le geste », en a trois (`refus.comptes.pas_de_membre_dans_un_cabinet`, `refus.administrateurs.pas_dans_un_cabinet`, `refus.autorisations.compte_sans_autorisations`), et retire aussi d'abord ce qui ne va plus avec le rôle.", "La colonne Message accepte une liste de clés de précontrôle, chacune exigée au catalogue et dans le code par C6."),
    ("`etablissements_delai_paiement_jours_au_moins_0`", "Son précontrôle `refus.etablissements.delai_de_paiement` refuse aussi plus de 60 jours, borne qu'aucune règle de la base ne tient.", "La contrainte devient `delai_paiement_jours BETWEEN 0 AND 60`, renommée `etablissements_delai_paiement_jours_de_0_a_60`."),
    ("`sirets_etablissements_siret_reserve`", "Le précontrôle ne lit que les SIRET de la société ; au module 2, un SIRET réservé par une autre société recevra `refus.base.structure`, phrase technique pour un refus métier.", "Au module 2, un message à cette règle, qui ne dit rien de l'autre société (`CLAUDE.md`, protocole, point 2), ajouté au catalogue."),
    ("`traces_audit_pkey`, `traces_audit_societe_id_foreign`, `traces_audit_societe_id_entree_audit_id_foreign`", "Aucun geste du module 1 n'écrit de trace ; les raisons « désignation » et « référence lue » vaudront quand un geste en écrira.", "« structure · hors du module » jusqu'au module qui écrit les traces, ou garder ces raisons ; à trancher à la revue du module 1."),
    ("`actions_traitees_user_id_foreign`, `periodes_activite_ouverte_par_foreign`, `periodes_activite_fermee_par_foreign`, `journal_audit_auteur_id_foreign`", "Clés simples vers `users` : la base accepte un compte d'une autre société ; `controles.test.js` ne le montre que pour `actions_traitees_de_la_societe_user_id_foreign`.", "Un test de `controles.test.js` par clé simple vers `users` : la base accepte le compte d'une autre société, son contrôle le trouve."),
]


def section_des_ecarts():
    lignes = ['## Écarts à corriger', '',
              "Chaque écart avec sa correction proposée ; aucun n'est corrigé dans ce fichier.", '',
              '### Refus de la maquette sans règle de la base', '',
              "Les refus de la maquette que tient une règle de la base sont ceux de la colonne Message, et ceux-ci, qu'une règle tient sans être dans la colonne :", '']
    for cle, regles in TENUES_AILLEURS.items():
        lignes.append(f'- `{cle}` : ' + ', '.join(f'`{nom}`' for nom in regles) + '.')
    lignes += ['', "Chaque autre clé de refus du catalogue, sauf `refus.base.structure` (erreur technique) et `refus.base.quota` (démonstration seule), n'a pas de règle de la base :", '',
               '| Clé | Message | Correction proposée |', '| --- | --- | --- |']
    for cle, correction in SANS_REGLE:
        if cle not in CATALOGUE:
            ERREURS.append(f'clé absente du catalogue : {cle}')
            continue
        lignes.append(ligne([f'`{cle}`', CATALOGUE[cle], correction]))
    lignes += ['', '### Réactions sans test du geste', '',
               "Ces règles ont leurs tests dans `regles.test.js`, mais aucun test de la maquette ne vérifie ce que le geste écrit :", '',
               '| Règle | Table | Correction proposée |', '| --- | --- | --- |']
    for (table, regle), donnees in R.items():
        if donnees['sans_test'] is not None:
            lignes.append(ligne([f'`{regle}`', table, donnees['sans_test']]))
    lignes += ['', '### Phrases des règles sans règle de la base', '',
               '| Fichier | Phrase | Correction proposée |', '| --- | --- | --- |']
    for fichier, extrait, regles, etat in PHRASES:
        if etat.startswith('écart'):
            lignes.append(ligne([f'`{fichier}`', f'« {extrait} »', etat[len('écart : '):] + '.']))
    lignes += ['', '### Classements à préciser', '',
               '| Règles | Constat | Correction proposée |', '| --- | --- | --- |']
    for regles, constat, correction in CLASSEMENTS:
        lignes.append(ligne([regles, constat, correction]))
    lignes.append('')
    return lignes


def verifier_les_cles_de_refus():
    classees = CLES_DE_LA_COLONNE | set(TENUES_AILLEURS) | {cle for cle, _ in SANS_REGLE} | HORS_DES_ECARTS
    for cle in CATALOGUE:
        if cle.startswith(('refus.', 'page.')) and cle not in classees:
            ERREURS.append(f'clé de refus non classée : {cle}')
    for cle in classees:
        if cle not in CATALOGUE:
            ERREURS.append(f'clé classée absente du catalogue : {cle}')
    vues = [cle for cle, _ in SANS_REGLE]
    for cle in set(vues):
        if vues.count(cle) > 1 or cle in CLES_DE_LA_COLONNE or cle in TENUES_AILLEURS:
            ERREURS.append(f'clé classée deux fois : {cle}')


# ---------------------------------------------------------------------------------------------------------------------
# L'en-tête et le compte
# ---------------------------------------------------------------------------------------------------------------------

def entete(compte):
    total = sum(compte.values())
    lignes = ['# Correspondance entre la base et la maquette', '', '8 décembre 2026', '',
              f"Ce tableau relie chaque règle que la base de PILIQI garantit (`cahier/2` : unicités, clés étrangères, contraintes, déclencheurs) à la réaction de la maquette, au test de la maquette qui la vérifie et au test de PILIQI qui vérifiera le refus de la vraie base (`CLAUDE.md`, « Feuille de route » ; `PLAN-BASE-DANS-LE-NAVIGATEUR.md`, 1.19). Il naît au module 1, avec les {total} règles des {len(compte)} tables en service (`maquette/demo/base/tables-en-service.json`) ; chaque module qui met une table en service y ajoute ses règles, et chaque changement de la maquette ou de la base le met à jour.",
              '',
              "`maquette/outils/verifier.py` le lit à chaque construction (plan, 1.16) : C11 le compare à `SCHEMA` dans les deux sens et vérifie chaque règle nommée dans « Ce que les règles disent que la base refuse » ; C6 lit la colonne Message de chaque règle d'une table en service.",
              '', '## Lire ce tableau', '',
              "- **Règle** : le nom de la règle dans `cahier/2` et dans `SCHEMA`.",
              "- **Table** : sa table.",
              "- **Nature** : sa sorte (unicité, clé, contrôle ou déclencheur), puis :",
              "  - « métier » : un geste l'atteint ; la maquette montre son message, `refus.<table>.<règle>` ;",
              "  - « structure · précontrôle » : le geste refuse avant l'écriture, avec le message de la colonne Message, et la règle reste la défense de la base ;",
              "  - « structure · <raison> » : aucun geste ne l'atteint ; un refus qui viendrait quand même (code faux, saisie forgée) montre la phrase générique `refus.base.structure`, le détail à la console. Les raisons :"]
    lignes += [f'    - {libelle} : {explication}' for libelle, explication in EXPLICATIONS]
    lignes += ["  - Un précontrôle est classé « structure » : aucun geste n'atteint la règle, puisque le geste refuse avant elle (plan, 1.16, C6 : « `cahier/6`, une fois écrit, reprend cette liste en nature « structure » »).",
               "- **Réaction de la maquette** : le geste refusé ou le calcul qui évite la règle, au module 1.",
               "- **Message** : la clé du catalogue que montre le refus ; C6 exige `refus.<table>.<règle>` au catalogue pour une règle « métier », la clé d'un précontrôle au catalogue et dans le code, `refus.base.structure` pour une autre règle « structure », et refuse une règle « structure » qui a son propre message.",
               "- **Test de la maquette** : le fichier de `maquette/tests/base/` et le nom exact du test, tel que `node --test` l'écrit (« scénario : <nom> » est un scénario de `gestes.test.js`). Chaque règle a ses tests de `regles.test.js`, un par cas refusé, ou celui qui dit qu'aucune écriture ne l'atteint seule ; suivent ceux qui vérifient la réaction du geste.",
               "- **Test de PILIQI** : le nom du test de PILIQI, dans l'arborescence de `cahier/5` (2.4 et 2.8) : `tests/Feature/<Domaine>/ReglesDeLaBase/<Modèle>Test` · `test_<règle>` vérifie le refus de PostgreSQL, un test par règle ; suivent les tests des gestes, et ceux du groupe `concurrence` sont marqués. Ces tests n'existent pas encore : leur nom est une commande du plan de construction, écrite par le lot qui crée la table ou le geste.",
               '', '## Compte', '',
               f"{total} règles, une ligne chacune :", '']
    for partie in (1, 2, 6, 12):
        tables = tables_de(partie)
        lignes.append(f"- {PARTIES[partie]} : {sum(compte[table] for table in tables)} règles ; " + ', '.join(f'`{table}` {compte[table]}' for table in tables) + '.')
    lignes += ['', 'Par nature :', '']
    ordre = ['métier', 'structure · précontrôle'] + [f'structure · {libelle}' for libelle, _ in EXPLICATIONS]
    for nature in ordre:
        lignes.append(f'- {nature} : {COMPTE_PAR_NATURE.get(nature, 0)}.')
    lignes.append('')
    return lignes


# ---------------------------------------------------------------------------------------------------------------------
# La vérification du texte entier
# ---------------------------------------------------------------------------------------------------------------------

PREFIXES = ('refus.', 'page.', 'demonstration.', 'autorisation.', 'confirmation.', 'avertissement.', 'notification.')
EXTENSIONS = ('.md', '.js', '.json', '.py', '.sh', '.html')
NOMS_DES_REGLES = {nom for regles in SCHEMA['regles'].values() for nom, _ in regles}
PROPOSEES = set()


def verifier_le_texte(texte):
    """Chaque test cité existe sous ce nom exact, chaque clé de message est au catalogue, chaque `table.règle` est dans
    SCHEMA ; les noms de règle proposés (absents de SCHEMA) sont relevés pour la relecture."""
    for trouve in re.finditer(r'`([a-z-]+\.test\.js)` · « ', texte):
        fichier, reste = trouve.group(1), texte[trouve.end():]
        if not any(reste.startswith(nom + ' »') for nom in NOMS.get(fichier, [])):
            ERREURS.append(f'texte : test absent : {fichier} · {reste[:100]}')
    for jeton in re.findall(r'`([^`]+)`', texte):
        if jeton.endswith(EXTENSIONS):
            continue
        if jeton.startswith(PREFIXES) and re.fullmatch(r'[a-z_.]+', jeton) and jeton not in CATALOGUE:
            ERREURS.append(f'texte : clé de message absente du catalogue : {jeton}')
        trouve = re.fullmatch(r'([a-z_0-9]+)\.([a-z_0-9]+)', jeton)
        if trouve and trouve.group(1) in SCHEMA['regles']:
            if trouve.group(2) not in {nom for nom, _ in SCHEMA['regles'][trouve.group(1)]}:
                ERREURS.append(f'texte : règle absente de SCHEMA : {jeton}')
        if re.fullmatch(r'[a-z0-9]+(_[a-z0-9]+)+', jeton) and jeton not in NOMS_DES_REGLES and jeton not in SCHEMA['regles']:
            if any(jeton.startswith(table + '_') for table in SCHEMA['regles']):
                PROPOSEES.add(jeton)


if __name__ == '__main__':
    corps, compte = sections_des_parties()
    texte = '\n'.join(entete(compte) + corps + section_du_serveur() + section_ne_prouve_pas() + section_des_phrases() + section_demonstration() + section_des_ecarts()).rstrip('\n') + '\n'
    verifier_les_cles_de_refus()
    verifier_le_texte(texte)
    if ERREURS:
        print('\n'.join(ERREURS))
        sys.exit(1)
    SORTIE.write_text(texte, encoding='utf-8')
    print('écrit', SORTIE, sum(compte.values()), 'lignes de règles')
    print(json.dumps(compte, ensure_ascii=False))
    print(json.dumps(COMPTE_PAR_NATURE, ensure_ascii=False))
    print('noms de règles proposés (absents de SCHEMA, voulus) :', sorted(PROPOSEES))
