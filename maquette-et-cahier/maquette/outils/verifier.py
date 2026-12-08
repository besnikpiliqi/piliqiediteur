"""Les contrôles de chaque construction de la maquette (plan, 1.16 : C1 à C15).

build.py appelle verifier.verifier() avant d'écrire la page ; chaque contrôle rend la liste de ses échecs, chacun un
message qui dit quoi corriger. Les contrôles qui lisent la page chargée (tables, moteur, messages, gestes, référentiels,
numéros, cas de refus) passent par outils/introspection.js, qui charge la base comme les tests Node ; les autres lisent
les sources. Un contrôle qui n'a encore rien à contrôler le dit dans NOTES (build.py ne les imprime pas, run-all.sh
et les tests de la maquette les lisent) au lieu de passer en silence.

Les constantes en tête sont ce que « chaque module complète » (plan, 1.16) :
- TABLES_ATTENDUES (C2) : le nombre de tables de cahier/2 que le dernier module a noté ;
- MODULE_ATTEINT : le dernier module livré ;
- CLES_DE_S_MIGREES (C8) : les clés de S dont les écrans sont rebranchés sur les tables ;
- MODULES_AUX_ECRANS_REBRANCHES (C9) : les modules dont les écrans n'écrivent plus par un geste de transition ;
- GESTES_A_JETON (C9) : les gestes qui portent un jeton (paiements-et-avoirs.md) ;
- LECTURES_PERMISES_DE_LA_REGLE (C10) : le nombre d'entrées feuilles de la section « Seules lectures permises » ;
- REGLES_AU_MESSAGE_GENERIQUE (C6) : chaque règle d'une table en service qui n'a pas son message refus.<table>.<règle>,
  avec la raison pour laquelle aucun geste ne montre la phrase générique (refus.base.structure) à sa place."""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import generer_schema  # noqa: E402

TABLES_ATTENDUES = 189
MODULE_ATTEINT = 1
CLES_DE_S_MIGREES = ()
MODULES_AUX_ECRANS_REBRANCHES = ()
MODULE_DE_LA_FIN_DES_TRANSITIONS = 18
GESTES_A_JETON = ('compte.creer', 'administrateur.creer')
LECTURES_PERMISES_DE_LA_REGLE = 53
PLAFOND_DE_LA_PAGE = 8 * 1024 * 1024
REGISTRES = ('A', 'F', 'I', 'CH')
MARQUES = ('affichage(', 'ecrit(', 'reprendreLaMarque(')

# Les raisons pour lesquelles une règle de la base n'a pas de message à elle (C6, I3 de la revue du module 1) : aucun
# geste ne l'atteint, ou le geste refuse avant elle avec son propre message (« Une erreur métier s'affiche partout en
# alerte claire, en français, qui dit pourquoi le geste est refusé », ecrans.md).
RAISONS_DU_MESSAGE_GENERIQUE = {
    'designation': 'clé primaire, uuid ou unicité (…, id) qui porte les clés composées : la base les remplit, aucune saisie ne les atteint',
    'reference_lue': 'clé étrangère : le geste n\'écrit que des lignes lues dans la portée de sa session (une autre est introuvable avant l\'écriture) ou le compte de la session',
    'valeur_du_code': 'valeur que le code calcule, tire ou prend dans une liste fermée, jamais saisie telle quelle (une valeur forgée hors de la liste est refusée avant l\'écriture, en erreur de structure détaillée à la console)',
    'prepare_par_le_geste': 'le geste fait d\'abord ce que la règle exige (il retire les cases ou les affectations qui la heurteraient, n\'ajoute que ce qui manque) ; ses propres refus viennent avant',
    'figee': 'colonne que le code écrit une seule fois : aucun geste ne la change',
    'jamais_supprime': 'suppression, vidage ou modification d\'une ligne en ajout seul : aucun geste ne le fait, la base le refuse en défense',
    'hors_module': 'colonne ou table qu\'aucun geste du module atteint n\'écrit : le module qui l\'écrira donnera son message ou son contrôle',
    'referentiel': 'référentiel écrit par sa migration, qu\'aucun geste n\'écrit',
}

# Chaque règle sans message, et sa raison ; ('precontrole', clé) : le geste contrôle avant l'écriture et refuse avec ce
# message, que C6 exige au catalogue et dans le code.
REGLES_AU_MESSAGE_GENERIQUE = {
    'societes.societes_pkey': 'designation',
    'societes.societes_uuid_unique': 'designation',
    'societes.societes_siren_unique': 'hors_module',
    'societes.societes_types_de_charge_habituels_liste': 'hors_module',
    'societes.societes_code_activite_et_nomenclature': 'hors_module',
    'societes.societes_statut_connu': 'hors_module',
    'societes.societes_sans_suppression_delete': 'jamais_supprime',
    'societes.societes_sans_suppression_truncate': 'jamais_supprime',
    'societes.societes_type_d_activite_connu_et_fixe': 'figee',
    'societes.societes_verification_conservee_jusqu_au_figee': 'hors_module',
    'regimes_tva_societe.regimes_tva_societe_pkey': 'designation',
    'regimes_tva_societe.regimes_tva_societe_societe_id_id_unique': 'designation',
    'regimes_tva_societe.regimes_tva_societe_societe_id_date_effet_unique': 'hors_module',
    'regimes_tva_societe.regimes_tva_societe_societe_id_foreign': 'hors_module',
    'regimes_tva_societe.regimes_tva_societe_societe_id_saisi_par_foreign': 'hors_module',
    'regimes_tva_societe.regimes_tva_societe_regime_connu': 'hors_module',
    'regimes_tva_societe.regimes_tva_societe_rythme_du_reel': 'hors_module',
    'regimes_tva_societe.regimes_tva_societe_debits_au_reel': 'hors_module',
    'regimes_tva_societe.regimes_tva_societe_ajout_seul_delete': 'jamais_supprime',
    'regimes_tva_societe.regimes_tva_societe_ajout_seul_truncate': 'jamais_supprime',
    'regimes_tva_societe.regimes_tva_societe_ajout_seul_update': 'jamais_supprime',
    'etablissements.etablissements_pkey': 'designation',
    'etablissements.etablissements_uuid_unique': 'designation',
    'etablissements.etablissements_societe_id_id_unique': 'designation',
    'etablissements.etablissements_un_principal_par_societe': 'valeur_du_code',
    'etablissements.etablissements_societe_id_foreign': 'reference_lue',
    'etablissements.etablissements_prix_du_devis_de_depannage': 'hors_module',
    'etablissements.etablissements_delai_paiement_jours_au_moins_0': ('precontrole', 'refus.etablissements.delai_de_paiement'),
    'etablissements.etablissements_territoire_connu': ('precontrole', 'refus.etablissements.territoire_hors_de_piliqi'),
    'etablissements.etablissements_code_activite_et_nomenclature': 'hors_module',
    'etablissements.etablissements_numero_enregistrement_a_13_chiffres': 'hors_module',
    'etablissements.etablissements_statut_connu': 'valeur_du_code',
    'etablissements.etablissements_motif_fermeture_connu': 'valeur_du_code',
    'etablissements.etablissements_sans_suppression_delete': 'jamais_supprime',
    'etablissements.etablissements_sans_suppression_truncate': 'jamais_supprime',
    'etablissements.etablissements_siret_libere_le_figee': 'hors_module',
    'etablissements.etablissements_territoire_figee': ('precontrole', 'refus.etablissements.territoire_change'),
    'etablissements.etablissements_activite_gardee_par_ses_documents': 'hors_module',
    'etablissements.etablissements_activites_gardees_par_les_autorisations': 'prepare_par_le_geste',
    'users.users_pkey': 'designation',
    'users.users_uuid_unique': 'designation',
    'users.users_nouvelle_adresse_jeton_hache_unique': 'hors_module',
    'users.users_societe_id_id_unique': 'designation',
    'users.users_un_proprietaire_par_societe': 'hors_module',
    'users.users_adresse_de_connexion': 'hors_module',
    'users.users_societe_id_foreign': 'reference_lue',
    'users.users_societe_id_cree_par_foreign': 'reference_lue',
    'users.users_societe_id_acces_redonne_par_foreign': 'reference_lue',
    'users.users_societe_id_statut_change_par_foreign': 'reference_lue',
    'users.users_statut_connu': 'valeur_du_code',
    'users.users_expert_comptable_de_sa_declaration': 'hors_module',
    'users.users_role_coherent_avec_les_droits': 'prepare_par_le_geste',
    'users.users_sessions_fermees_sans_retour': 'valeur_du_code',
    'identifiants.identifiants_pkey': 'designation',
    'identifiants.identifiants_identifiant_unique': 'valeur_du_code',
    'identifiants.identifiants_user_id_unique': 'valeur_du_code',
    'identifiants.identifiants_societe_id_jeton_de_creation_unique': ('precontrole', 'refus.jeton.autre_demande'),
    'identifiants.identifiants_societe_id_foreign': 'reference_lue',
    'identifiants.identifiants_societe_id_user_id_foreign': 'reference_lue',
    'identifiants.identifiants_societe_id_etablissement_id_foreign': 'reference_lue',
    'identifiants.identifiants_forme': 'valeur_du_code',
    'identifiants.garde_identifiants': 'figee',
    'identifiants.garde_identifiants_vidage': 'jamais_supprime',
    'sirets_etablissements.sirets_etablissements_pkey': 'designation',
    'sirets_etablissements.sirets_etablissements_siret_reserve': ('precontrole', 'refus.etablissements.siret_reserve'),
    'sirets_etablissements.sirets_etablissements_un_actuel': 'valeur_du_code',
    'sirets_etablissements.sirets_etablissements_societe_id_foreign': 'reference_lue',
    'sirets_etablissements.sirets_etablissements_societe_id_etablissement_id_foreign': 'reference_lue',
    'sirets_etablissements.sirets_etablissements_sans_suppression_delete': 'jamais_supprime',
    'sirets_etablissements.sirets_etablissements_sans_suppression_truncate': 'jamais_supprime',
    'periodes_activite.periodes_activite_pkey': 'designation',
    'periodes_activite.periodes_activite_une_ouverte': ('precontrole', 'refus.etablissements.pas_ferme'),
    'periodes_activite.periodes_activite_etablissement_id_foreign': 'reference_lue',
    'periodes_activite.periodes_activite_ouverte_par_foreign': 'reference_lue',
    'periodes_activite.periodes_activite_fermee_par_foreign': 'reference_lue',
    'periodes_activite.periodes_activite_sans_suppression_delete': 'jamais_supprime',
    'periodes_activite.periodes_activite_sans_suppression_truncate': 'jamais_supprime',
    'affectations.affectations_pkey': 'designation',
    'affectations.affectations_uuid_unique': 'designation',
    'affectations.affectations_user_id_etablissement_id_unique': 'prepare_par_le_geste',
    'affectations.affectations_une_globale': 'prepare_par_le_geste',
    'affectations.affectations_un_etablissement_par_membre': ('precontrole', 'refus.comptes.etablissement_de_l_identifiant'),
    'affectations.affectations_societe_id_foreign': 'reference_lue',
    'affectations.affectations_societe_id_nomme_par_foreign': 'reference_lue',
    'affectations.affectations_societe_id_user_id_foreign': 'reference_lue',
    'affectations.affectations_societe_id_etablissement_id_foreign': 'reference_lue',
    'affectations.affectations_coherentes_avec_le_role': 'prepare_par_le_geste',
    'affectations.affectations_etablissement_jamais_change': 'figee',
    'autorisations_affectations.autorisations_affectations_pkey': 'prepare_par_le_geste',
    'autorisations_affectations.autorisations_affectations_affectation_id_foreign': 'reference_lue',
    'autorisations_affectations.autorisations_affectations_autorisation_foreign': 'valeur_du_code',
    'autorisations_affectations.autorisations_affectations_sans_responsable': ('precontrole', 'refus.autorisations.responsable_sans_case'),
    'autorisations_affectations.autorisations_d_articles_seulement_avec_des_articles': ('precontrole', 'refus.autorisations.sans_objet_ici'),
    'autorisations_societe.autorisations_societe_pkey': 'prepare_par_le_geste',
    'autorisations_societe.autorisations_societe_societe_id_foreign': 'reference_lue',
    'autorisations_societe.autorisations_societe_societe_id_user_id_foreign': 'reference_lue',
    'autorisations_societe.autorisations_societe_autorisation_foreign': 'valeur_du_code',
    'autorisations_societe.autorisations_societe_administrateur_seul': ('precontrole', 'refus.administrateurs.pas_un_administrateur'),
    'referentiel_autorisations_etablissement.referentiel_autorisations_etablissement_pkey': 'referentiel',
    'referentiel_autorisations_etablissement.referentiel_autorisations_etablissement_famille_connue': 'referentiel',
    'referentiel_autorisations_societe.referentiel_autorisations_societe_pkey': 'referentiel',
    'sequences_documents.sequences_documents_pkey': 'hors_module',
    'sequences_documents.sequences_documents_unique': 'hors_module',
    'sequences_documents.sequences_documents_etablissement_id_foreign': 'hors_module',
    'journal_audit.journal_audit_pkey': 'designation',
    'journal_audit.journal_audit_uuid_unique': 'designation',
    'journal_audit.journal_audit_societe_id_id_unique': 'designation',
    'journal_audit.journal_audit_sequence_etablissement': 'valeur_du_code',
    'journal_audit.journal_audit_sequence_societe': 'valeur_du_code',
    'journal_audit.journal_audit_societe_id_foreign': 'reference_lue',
    'journal_audit.journal_audit_auteur_id_foreign': 'reference_lue',
    'journal_audit.journal_audit_societe_id_etablissement_id_foreign': 'reference_lue',
    'journal_audit.journal_audit_effacement_apres_expiration_delete': 'jamais_supprime',
    'journal_audit.journal_audit_effacement_apres_expiration_truncate': 'jamais_supprime',
    'journal_audit.journal_audit_effacement_apres_expiration_update': 'jamais_supprime',
    'tetes_journal_audit.tetes_journal_audit_pkey': 'designation',
    'tetes_journal_audit.tetes_journal_audit_etablissement': 'valeur_du_code',
    'tetes_journal_audit.tetes_journal_audit_societe': 'valeur_du_code',
    'tetes_journal_audit.tetes_journal_audit_societe_id_foreign': 'reference_lue',
    'tetes_journal_audit.tetes_journal_audit_societe_id_etablissement_id_foreign': 'reference_lue',
    'tetes_journal_audit.tetes_journal_audit_sans_suppression_delete': 'jamais_supprime',
    'tetes_journal_audit.tetes_journal_audit_sans_suppression_truncate': 'jamais_supprime',
    'traces_audit.traces_audit_pkey': 'designation',
    'traces_audit.traces_audit_societe_id_foreign': 'reference_lue',
    'traces_audit.traces_audit_societe_id_entree_audit_id_foreign': 'reference_lue',
    'traces_audit.traces_audit_effacement_apres_expiration_delete': 'jamais_supprime',
    'traces_audit.traces_audit_effacement_apres_expiration_truncate': 'jamais_supprime',
    'traces_audit.traces_audit_effacement_apres_expiration_update': 'jamais_supprime',
    'actions_traitees.actions_traitees_pkey': 'designation',
    'actions_traitees.actions_traitees_etablissement_id_jeton_unique': ('precontrole', 'refus.jeton.autre_demande'),
    'actions_traitees.actions_traitees_etablissement_id_foreign': 'reference_lue',
    'actions_traitees.actions_traitees_user_id_foreign': 'reference_lue',
    'actions_traitees_de_la_societe.actions_traitees_de_la_societe_pkey': 'designation',
    'actions_traitees_de_la_societe.actions_traitees_de_la_societe_societe_id_jeton_unique': ('precontrole', 'refus.jeton.autre_demande'),
    'actions_traitees_de_la_societe.actions_traitees_de_la_societe_societe_id_foreign': 'reference_lue',
    'actions_traitees_de_la_societe.actions_traitees_de_la_societe_user_id_foreign': 'reference_lue',
    'notifications.notifications_pkey': 'designation',
}

NOTES = []


def chemins(maquette):
    maquette = pathlib.Path(maquette)
    return {
        'maquette': maquette,
        'demo': maquette / 'demo',
        'base': maquette / 'demo' / 'base',
        'cahier': maquette.parent / 'cahier',
        'plan': maquette.parent / 'PLAN-BASE-DANS-LE-NAVIGATEUR.md',
        'regle': maquette.parent.parent / '.claude' / 'rules' / 'isolation-et-lectures.md',
    }


def lire(chemin):
    return pathlib.Path(chemin).read_text(encoding='utf-8')


# ---------------------------------------------------------------------------------------------------------------------
# Lecture du JavaScript : commentaires et chaînes mis à blanc, le code d'une expression `${…}` gardé.
# ---------------------------------------------------------------------------------------------------------------------

AVANT_UNE_EXPRESSION_REGULIERE = set('(,=:[!&|?{};+-*%<>~^')
MOTS_AVANT_UNE_EXPRESSION_REGULIERE = ('return', 'typeof', 'case', 'in', 'of', 'delete', 'void', 'throw', 'new', 'else', 'do')


def sans_commentaires_ni_chaines(texte):
    """Le même texte, de même longueur et mêmes sauts de ligne, avec chaque commentaire et chaque contenu de chaîne ou de
    gabarit remplacé par des espaces ; le code d'un `${…}` reste, et les guillemets des chaînes aussi."""
    sortie = []
    i = 0
    n = len(texte)
    pile = []  # accolades ouvertes : 'code' ou 'gabarit' (retour au gabarit à la fermeture d'un `${`)
    dernier_significatif = ''

    def blanchir(segment):
        return ''.join(c if c == '\n' else ' ' for c in segment)

    def mot_precedent():
        reste = ''.join(sortie).rstrip()
        trouve = re.search(r'([A-Za-z_$][\w$]*)$', reste)
        return trouve.group(1) if trouve else ''

    def lire_un_gabarit(debut):
        """Lit un gabarit à partir du caractère qui suit l'ouvrant ou la fermeture d'un `${`, jusqu'à la fin du gabarit
        (rend l'index après la dernière « ` ») ou jusqu'à un `${` (rend l'index après lui, avec une marque)."""
        j = debut
        while j < n:
            c = texte[j]
            if c == '\\':
                sortie.append('  ' if texte[j + 1:j + 2] != '\n' else ' \n')
                j += 2
            elif c == '`':
                sortie.append('`')
                return j + 1, False
            elif c == '$' and texte[j + 1:j + 2] == '{':
                sortie.append('${')
                return j + 2, True
            else:
                sortie.append('\n' if c == '\n' else ' ')
                j += 1
        return j, False

    while i < n:
        c = texte[i]
        suivant = texte[i + 1:i + 2]
        if c == '/' and suivant == '/':
            fin = texte.find('\n', i)
            fin = n if fin < 0 else fin
            sortie.append(blanchir(texte[i:fin]))
            i = fin
        elif c == '/' and suivant == '*':
            fin = texte.find('*/', i + 2)
            fin = n if fin < 0 else fin + 2
            sortie.append(blanchir(texte[i:fin]))
            i = fin
        elif c in '\'"':
            j = i + 1
            while j < n and texte[j] != c and texte[j] != '\n':
                j += 2 if texte[j] == '\\' else 1
            sortie.append(c + blanchir(texte[i + 1:j]) + (c if j < n and texte[j] == c else ''))
            i = j + 1
            dernier_significatif = c
        elif c == '`':
            sortie.append('`')
            i, ouvre = lire_un_gabarit(i + 1)
            if ouvre:
                pile.append('gabarit')
            dernier_significatif = '`'
        elif c == '{':
            pile.append('code')
            sortie.append(c)
            i += 1
            dernier_significatif = c
        elif c == '}':
            sortie.append(c)
            i += 1
            if pile and pile.pop() == 'gabarit':
                i, ouvre = lire_un_gabarit(i)
                if ouvre:
                    pile.append('gabarit')
            dernier_significatif = '}'
        elif c == '/':
            reguliere = dernier_significatif == '' or dernier_significatif in AVANT_UNE_EXPRESSION_REGULIERE or mot_precedent() in MOTS_AVANT_UNE_EXPRESSION_REGULIERE
            if reguliere:
                j = i + 1
                dans_une_classe = False
                while j < n and texte[j] != '\n':
                    if texte[j] == '\\':
                        j += 2
                        continue
                    if texte[j] == '[':
                        dans_une_classe = True
                    elif texte[j] == ']':
                        dans_une_classe = False
                    elif texte[j] == '/' and not dans_une_classe:
                        break
                    j += 1
                sortie.append('/' + blanchir(texte[i + 1:j]) + '/')
                i = j + 1
                dernier_significatif = '/'
            else:
                sortie.append(c)
                i += 1
                dernier_significatif = c
        else:
            sortie.append(c)
            i += 1
            if not c.isspace():
                dernier_significatif = c
    return ''.join(sortie)


def corps_entre_accolades(texte, ouverture):
    """Le texte de l'accolade ouverte à l'index `ouverture` (de `{` à son `}` apparié), sur un texte déjà mis à blanc."""
    profondeur = 0
    for i in range(ouverture, len(texte)):
        if texte[i] == '{':
            profondeur += 1
        elif texte[i] == '}':
            profondeur -= 1
            if profondeur == 0:
                return texte[ouverture:i + 1]
    return texte[ouverture:]


def numero_de_ligne(texte, index):
    return texte.count('\n', 0, index) + 1


# ---------------------------------------------------------------------------------------------------------------------
# Introspection de la page chargée
# ---------------------------------------------------------------------------------------------------------------------

_introspection = {}


def introspection(c):
    cle = str(c['maquette'])
    if cle not in _introspection:
        try:
            resultat = subprocess.run(['node', str(c['maquette'] / 'outils' / 'introspection.js')], capture_output=True, text=True, cwd=c['maquette'], timeout=120)
        except FileNotFoundError:
            raise RuntimeError('verifier.py a besoin de node (les tests de la maquette aussi) : node est introuvable')
        if resultat.returncode != 0:
            raise RuntimeError('outils/introspection.js a échoué : ' + (resultat.stderr.strip() or resultat.stdout.strip())[:2000])
        _introspection[cle] = json.loads(resultat.stdout)
    return _introspection[cle]


# ---------------------------------------------------------------------------------------------------------------------
# Les contrôles
# ---------------------------------------------------------------------------------------------------------------------

def c0_fichiers_de_la_page(c):
    """Chaque fichier de base/ et de fictif/ est dans fichiers-de-la-page.json, et chaque fichier de la liste existe."""
    echecs = []
    liste = json.loads(lire(c['demo'] / 'fichiers-de-la-page.json'))
    declares = set(liste['base']) | set(liste['fictif']) | set(liste['demonstration'])
    for fichier in sorted(declares):
        if not (c['demo'] / fichier).is_file():
            echecs.append(f'C0 : {fichier} est dans fichiers-de-la-page.json et n\'existe pas ; le créer ou le retirer de la liste')
    for dossier in ('base', 'fictif'):
        for chemin in sorted((c['demo'] / dossier).rglob('*.js')):
            relatif = chemin.relative_to(c['demo']).as_posix()
            if relatif not in declares:
                echecs.append(f'C0 : {relatif} n\'est pas dans fichiers-de-la-page.json, la page ne le chargerait pas ; l\'y ajouter à sa place (plan, 1.2)')
    return echecs


def c1_schema(c):
    message = generer_schema.controle_c1(c['cahier'] / '2-base-de-donnees.md', c['base'] / 'schema.js')
    return [f'C1 : {message}'] if message else []


def c2_compte_des_tables(c):
    nombre = len(introspection(c)['tables'])
    if nombre != TABLES_ATTENDUES:
        return [f'C2 : la maquette a {nombre} tables et verifier.py en attend {TABLES_ATTENDUES} ; si cahier/2 a changé voulu, mettre TABLES_ATTENDUES à {nombre} dans outils/verifier.py et le dire dans le compte rendu du module']
    return []


def c3_tables_en_service(c):
    echecs = []
    en_service = json.loads(lire(c['base'] / 'tables-en-service.json'))
    tables = set(introspection(c)['tables'])
    for table in sorted(set(en_service)):
        if table not in tables:
            echecs.append(f'C3 : la table {table} de tables-en-service.json n\'existe pas dans SCHEMA ; la corriger ou la retirer')
    for table in sorted({t for t in en_service if en_service.count(t) > 1}):
        echecs.append(f'C3 : la table {table} est deux fois dans tables-en-service.json')
    return echecs


def c4_declencheurs(c):
    echecs = []
    donnees = introspection(c)
    for ecart in donnees['ecarts_au_registre']:
        echecs.append(f'C4 : {ecart} ; corriger le registre (base/declencheurs/) ou cahier/2')
    if donnees['moteur']['erreur'] is not None:
        echecs.append(f'C4 : le moteur refuse de démarrer sur les tables en service : {donnees["moteur"]["erreur"]}')
    return echecs


def c5_cascades(c):
    return [f'C5 : la clé {cle} est en cascade dans une table en service ; PILIQI n\'a aucune cascade (retirer « ; en cascade » de cahier/2 et faire retirer les lignes filles par l\'action)' for cle in introspection(c)['cascades']]


def c6_messages(c):
    """Chaque clé de message utilisée est au catalogue, et l'inverse ; chaque règle d'une table en service a son message
    refus.<table>.<règle> ou une raison dans REGLES_AU_MESSAGE_GENERIQUE, jamais les deux ; chaque règle de la liste
    existe ; le message d'un précontrôle est au catalogue et dans le code."""
    echecs = []
    donnees = introspection(c)
    messages = donnees['messages']
    catalogue = set(messages['catalogue'])
    usage = set(messages['ecrites']) | set(messages['familles'])
    regles = set(messages['regles_de_la_base'])
    for cle in sorted(usage - catalogue):
        echecs.append(f'C6 : la clé de message {cle} est utilisée et absente de demo/messages-fr.json ; l\'y ajouter')
    for cle in sorted(catalogue - usage - regles):
        echecs.append(f'C6 : la clé de message {cle} est dans demo/messages-fr.json et aucun code ne l\'utilise ; la retirer ou écrire le code qui s\'en sert')
    existantes = set()
    for table in donnees['tables_en_service']:
        definition = donnees['regles'][table]
        for sorte in ('unicites', 'cles', 'controles', 'declencheurs'):
            for regle in definition[sorte]:
                nom = f'{table}.{regle}'
                existantes.add(nom)
                a_son_message = f'refus.{table}.{regle}' in catalogue
                listee = nom in REGLES_AU_MESSAGE_GENERIQUE
                if a_son_message and listee:
                    echecs.append(f'C6 : la règle {regle} de {table} a son message refus.{table}.{regle} et figure dans REGLES_AU_MESSAGE_GENERIQUE ; la retirer de la liste')
                elif not a_son_message and not listee:
                    echecs.append(f'C6 : la règle {regle} de {table} n\'a ni message refus.{table}.{regle} ni raison dans REGLES_AU_MESSAGE_GENERIQUE (outils/verifier.py) ; écrire son message, ou contrôler avant l\'écriture avec un message et l\'y inscrire en précontrôle, ou y écrire pourquoi aucun geste ne l\'atteint')
    for nom, raison in sorted(REGLES_AU_MESSAGE_GENERIQUE.items()):
        if nom not in existantes:
            echecs.append(f'C6 : la règle {nom} de REGLES_AU_MESSAGE_GENERIQUE n\'est la règle d\'aucune table en service ; la retirer de la liste')
        if isinstance(raison, tuple):
            if len(raison) != 2 or raison[0] != 'precontrole':
                echecs.append(f'C6 : la raison de {nom} est (\'precontrole\', clé du message) ou une clé de RAISONS_DU_MESSAGE_GENERIQUE')
            elif raison[1] not in catalogue or raison[1] not in messages['ecrites']:
                echecs.append(f'C6 : le précontrôle de {nom} refuse par {raison[1]}, absente du catalogue ou du code ; l\'écrire, ou corriger la liste')
        elif raison not in RAISONS_DU_MESSAGE_GENERIQUE:
            echecs.append(f'C6 : la raison « {raison} » de {nom} n\'est pas dans RAISONS_DU_MESSAGE_GENERIQUE')
    return echecs


# Ce qu'un écran (app-*.js) ne nomme jamais (C7) : le moteur et la base sans portée, et tout ce qui les ouvre autrement
# (F4 et m5 de la revue du module 1, F4 du second contrôle) : la liste des comptes de toutes les sociétés, l'accès des
# tests, les données fictives, la persistance, la fabrique des moteurs, les déclencheurs, la déclaration d'un geste, les
# stockages de la base et de la session ; l'accès calculé à un nom global (globalThis[…], window[…], self[…],
# Reflect.…) ; le code fait d'un texte (Function(…), eval, même pris comme une valeur ((0, eval)(…)), import(…)
# dynamique, constructor, setTimeout ou setInterval d'un texte) ; la fenêtre prise comme une valeur (self, window ou
# globalThis hors d'un accès à un membre nommé, top, parent, frames, opener, defaultView, window.window…, et this, qui
# la donne hors d'une méthode : au premier niveau d'un script, même strict, et dans une flèche qui y est écrite), qui
# ouvrirait tout le reste par un alias ; le compteur du serveur (__appelsServeur, remettreLeCompteur, serveur.appels),
# que seul l'accès des tests lit et remet (troisième contrôle) ; Demonstration hors de .etat, .prete, .bandeau, .compteDe (l'uuid du compte d'un nom : « Voir comme » et le parcours guidé) et .reinitialiser (le bouton « Réinitialiser »), et
# GESTES hors de .definition, .noms et .ESPACES, ce qui refuse aussi leurs alias et leurs déstructurations. La page
# construite enferme de plus la base dans une fermeture (build.py) : ces noms n'y sont pas globaux ; C7 garde les
# écrans de les chercher. Chaque app-*.js commence de plus par 'use strict' (c7_mode_strict).
INTERDITS_DE_C7 = (
    (re.compile(r'(?<![\w$.])moteur\b'), 'moteur'),
    (re.compile(r'SCHEMA\s*\.\s*tables'), 'SCHEMA.tables'),
    (re.compile(r'(?<![\w$.])tx\.'), 'tx.'),
    (re.compile(r'(?<![\w$.])__base\b'), '__base'),
)
INTERDITS_DE_C7_AUX_ECRANS = (
    (re.compile(r'(?<![\w$])Demonstration\s*(\.\s*comptes\b|\[)'), 'Demonstration.comptes'),
    (re.compile(r'(?<![\w$])__piliqi\b'), '__piliqi'),
    (re.compile(r'(?<![\w$.])FICTIF\b'), 'FICTIF'),
    (re.compile(r'(?<![\w$.])Persistance\b'), 'Persistance'),
    (re.compile(r'(?<![\w$.])Moteur\b'), 'Moteur'),
    (re.compile(r'(?<![\w$.])DECLENCHEURS\b'), 'DECLENCHEURS'),
    (re.compile(r'(?<![\w$])GESTES\s*\.\s*declarer\b'), 'GESTES.declarer'),
    (re.compile(r'(?<![\w$])sessionStorage\b'), 'sessionStorage'),
    (re.compile(r'(?<![\w$])indexedDB\b'), 'indexedDB'),
    (re.compile(r'(?<![\w$.])Session\s*\.\s*brancherStockage\b'), 'Session.brancherStockage'),
    (re.compile(r'(?<![\w$.])globalThis\s*\['), 'globalThis['),
    (re.compile(r'(?<![\w$.])window\s*\['), 'window['),
    (re.compile(r'(?<![\w$.])self\s*\['), 'self['),
    (re.compile(r'(?<![\w$.])Reflect\s*\.'), 'Reflect.'),
    (re.compile(r'(?<![\w$.])Function\s*\('), 'Function('),
    (re.compile(r'(?<![\w$.])eval\s*\('), 'eval('),
    (re.compile(r'(?<![\w$.])eval\b(?!\s*\()'), 'eval'),
    (re.compile(r'(?<![\w$.])import\s*\('), 'import('),
    (re.compile(r'(?<![\w$.])this\b'), 'this'),
    (re.compile(r'(?<![\w$])(?:__appelsServeur|remettreLeCompteur)\b'), 'le compteur du serveur'),
    (re.compile(r'(?<![\w$])serveur\s*\.\s*appels\b'), 'le compteur du serveur'),
    (re.compile(r'(?<![\w$])constructor\b'), 'constructor'),
    (re.compile(r'(?<![\w$.])(?:setTimeout|setInterval)\s*\(\s*[\'"`]'), 'setTimeout ou setInterval d\'un texte'),
    (re.compile(r'(?<![\w$])defaultView\b'), 'defaultView'),
    (re.compile(r'(?<![\w$.])(?:self|window|globalThis)\b(?!\s*(?:\.\s*[A-Za-z_$]|\[))'), 'la fenêtre comme une valeur'),
    (re.compile(r'(?<![\w$.])(?:self|window|globalThis)\s*\.\s*(?:self|window|globalThis|top|parent|frames|opener)\b'), 'la fenêtre comme une valeur'),
    (re.compile(r'(?<![\w$.])(?:top|parent|frames|opener)\b'), 'la fenêtre comme une valeur'),
    (re.compile(r'(?<![\w$])Demonstration\b(?!\s*(?:\.\s*(?:etat|prete|bandeau|comptes|compteDe|reinitialiser)\b|\[))'), 'Demonstration'),
    (re.compile(r'(?<![\w$])GESTES\b(?!\s*\.\s*(?:definition|noms|ESPACES|declarer)\b)'), 'GESTES'),
)


# Ce qu'un fichier des gestes (base/gestes.js, base/gestes/*.js) ne nomme jamais (C7, second contrôle) : le moteur,
# même par __base.moteur(). Un geste lit par la transaction (tx) dans sa cible et son action, et par ses outils (la
# portée de la session) dans son rejeu, qui ne reçoit pas la transaction ; une lecture du moteur se ferait hors de la
# transaction et hors de toute portée.
INTERDITS_DE_C7_AUX_GESTES = (
    (re.compile(r'(?<![\w$])moteur\b'), 'moteur'),
)


def c7_lectures_directes(c):
    """Aucun écran ne lit la base sans portée : les app-*.js ne nomment rien de INTERDITS_DE_C7 ni de
    INTERDITS_DE_C7_AUX_ECRANS ; demonstration.js ne nomme rien de INTERDITS_DE_C7 hors de Demonstration.comptes et de
    __piliqi.lire, ses deux seules lectures directes permises ; aucun fichier des gestes ne nomme rien de
    INTERDITS_DE_C7_AUX_GESTES."""
    echecs = []
    fichiers_des_gestes = [c['demo'] / 'base' / 'gestes.js', *sorted((c['demo'] / 'base' / 'gestes').glob('*.js'))]
    for chemin in fichiers_des_gestes:
        if not chemin.is_file():
            continue
        propre = sans_commentaires_ni_chaines(lire(chemin))
        nom_court = chemin.relative_to(c['demo'] / 'base').as_posix()
        for motif, nom in INTERDITS_DE_C7_AUX_GESTES:
            for trouve in motif.finditer(propre):
                echecs.append(f'C7 : {nom_court}:{numero_de_ligne(propre, trouve.start())} nomme « {nom} » : un geste lit par la transaction dans sa cible et son action, et par ses outils dans son rejeu ; il ne lit jamais le moteur hors de la transaction ni de la portée')
    for chemin in sorted(c['demo'].glob('app-*.js')):
        propre = sans_commentaires_ni_chaines(lire(chemin))
        for motif, nom in INTERDITS_DE_C7 + INTERDITS_DE_C7_AUX_ECRANS:
            for trouve in motif.finditer(propre):
                echecs.append(f'C7 : {chemin.name}:{numero_de_ligne(propre, trouve.start())} nomme « {nom} » : un écran lit les tables par Lire et LP et écrit par serveur (base/lire.js, base/lectures-permises.js) ; il ne touche jamais le moteur, la base ni ce qui les ouvre sans portée')
    demonstration = c['demo'] / 'demonstration.js'
    propre = sans_commentaires_ni_chaines(lire(demonstration))
    autorises = []
    trouve = re.search(r'function comptes\(\)\s*\{', propre)
    if trouve:
        corps = corps_entre_accolades(propre, trouve.end() - 1)
        autorises.append((trouve.end() - 1, trouve.end() - 1 + len(corps)))
    for trouve in re.finditer(r'(?m)^\s*lire:\s*\(table, filtre = \{\}\)\s*=>[^\n]*$', propre):
        autorises.append((trouve.start(), trouve.end()))
    for motif, nom in INTERDITS_DE_C7:
        for trouve in motif.finditer(propre):
            if not any(debut <= trouve.start() < fin for debut, fin in autorises):
                echecs.append(f'C7 : demonstration.js:{numero_de_ligne(propre, trouve.start())} nomme « {nom} » hors de Demonstration.comptes et de __piliqi.lire, les deux seules lectures directes permises')
    return echecs


MODE_STRICT_EN_TETE = re.compile(r'\A\s*(?:(?://[^\n]*(?:\n|\Z)|/\*.*?\*/)\s*)*([\'"])use strict\1\s*;', re.S)


def c7_mode_strict(c):
    """Chaque app-*.js commence par la directive 'use strict' (seuls des commentaires la précèdent) : les écrans se
    lisent en mode strict, quel que soit l'ordre de APP_JS, et une fonction n'y reçoit jamais la fenêtre pour this
    (troisième contrôle, F4)."""
    echecs = []
    for chemin in sorted(c['demo'].glob('app-*.js')):
        if not MODE_STRICT_EN_TETE.match(lire(chemin)):
            echecs.append(f'C7 : {chemin.name} ne commence pas par \'use strict\' : un écran se lit en mode strict, où une fonction ne reçoit jamais la fenêtre pour this')
    return echecs


def c8_cles_de_s(c):
    echecs = []
    for chemin in sorted(c['demo'].glob('app-*.js')):
        texte = sans_commentaires_ni_chaines(lire(chemin))
        brut = lire(chemin)
        for cle in CLES_DE_S_MIGREES:
            for motif in (re.compile(rf'(?<![\w$.])S\.{re.escape(cle)}\b'), re.compile(rf'(?<![\w$.])S\[\s*[\'"]{re.escape(cle)}[\'"]\s*\]')):
                source = brut if '[' in motif.pattern else texte
                for trouve in motif.finditer(source):
                    echecs.append(f'C8 : {chemin.name}:{numero_de_ligne(source, trouve.start())} lit ou écrit S.{cle}, remplacée par ses tables ; lire par Lire/LP, écrire par serveur')
    if not CLES_DE_S_MIGREES:
        NOTES.append('C8 : aucune clé de S n\'est encore migrée (les écrans du module 1 ne sont pas rebranchés) ; la liste CLES_DE_S_MIGREES se complète avec leur rebranchement.')
    return echecs


DEFINITION_DE_REGISTRE = re.compile(r'(?m)^([ \t]*)(A|F|I|CH)(\.[A-Za-z_]\w*|\[\'[^\']+\'\])\s*=\s*(?!=)(.*)$')
ALIAS_DE_REGISTRE = re.compile(r'^(A|F|I|CH)(\.[A-Za-z_]\w*|\[\'[^\']+\'\])\s*;')
ECRIT_AVEC_SON_GESTE = re.compile(r"ecrit\(\s*'([^']+)'")


def registres_marques(c):
    """(définitions, échecs) : chaque définition d'un gestionnaire des registres A, F, I, CH, avec sa marque."""
    definitions = []
    echecs = []
    for chemin in sorted(c['demo'].glob('app-*.js')):
        propre = sans_commentaires_ni_chaines(lire(chemin))
        brut = lire(chemin)
        for trouve in DEFINITION_DE_REGISTRE.finditer(propre):
            indentation, registre, cle, suite = trouve.groups()
            premier_niveau = indentation == ''
            ligne = numero_de_ligne(propre, trouve.start())
            texte = brut[trouve.start(4):trouve.start(4) + 400]
            if not premier_niveau and not ('mclose' in cle):
                continue
            nom = cle[1:] if cle.startswith('.') else cle[2:-2]
            marque = None
            for debut in MARQUES:
                if suite.startswith(debut):
                    marque = debut[:-1]
            geste = None
            if marque == 'ecrit':
                trouve_geste = ECRIT_AVEC_SON_GESTE.match(texte)
                geste = trouve_geste.group(1) if trouve_geste else None
            if marque is None and ALIAS_DE_REGISTRE.match(suite):
                marque = 'alias'
            definitions.append({'fichier': chemin.name, 'ligne': ligne, 'registre': registre, 'cle': nom, 'marque': marque, 'geste': geste})
    for chemin in sorted(c['demo'].glob('app-*.js')):
        propre = sans_commentaires_ni_chaines(lire(chemin))
        for trouve in re.finditer(r'(?<![\w$.])(A|F|I|CH)\[\s*[a-z]\w*\s*\]\s*=\s*(.*)', propre):
            if not trouve.group(2).startswith(MARQUES):
                echecs.append(f'C9 : {chemin.name}:{numero_de_ligne(propre, trouve.start())} enregistre une fonction de {trouve.group(1)} par une clé calculée sans la marquer (affichage, ecrit ou reprendreLaMarque)')
        for trouve in re.finditer(r'(?m)^Object\.assign\(\s*(A|F|I|CH)\s*,', propre):
            echecs.append(f'C9 : {chemin.name}:{numero_de_ligne(propre, trouve.start())} enregistre des fonctions de {trouve.group(1)} par Object.assign, sans les marquer ; les enregistrer une à une, marquées')
    return definitions, echecs


MARQUES_D_UN_ECOUTEUR = MARQUES + ('aiguillage(',)
ECRITURE_DANS_S = re.compile(r'(?<![\w$.])(?:delete\s+)?S(?:\s*\.\s*[A-Za-z_$][\w$]*|\s*\[[^\]]*\])*\s*(?:=(?!=)|\+=|-=|\*=|/=|\+\+|--|\.\s*(?:push|splice|pop|shift|unshift|sort|reverse|fill)\s*\()')
ECOUTEUR_EN_PROPRIETE = re.compile(r'\.\s*on(?:click|dblclick|change|input|submit|reset|key(?:down|up|press)|pointer[a-z]+|mouse[a-z]+|touch[a-z]+|drag[a-z]*|drop|focus(?:in|out)?|blur|scroll|resize|load|unload|pagehide|pageshow|beforeunload|visibilitychange|message|hashchange|popstate)\s*=(?!=)')


def corps_entre_parentheses(texte, ouverture):
    """Le texte de la parenthèse ouverte à l'index `ouverture` (de `(` à son `)` appariée), sur un texte déjà mis à blanc."""
    profondeur = 0
    for i in range(ouverture, len(texte)):
        if texte[i] in '([{':
            profondeur += 1
        elif texte[i] in ')]}':
            profondeur -= 1
            if profondeur == 0:
                return texte[ouverture:i + 1]
    return texte[ouverture:]


def arguments_d_un_appel(texte, ouverture):
    """Les arguments de l'appel dont la parenthèse s'ouvre à `ouverture`, découpés aux virgules de premier niveau."""
    corps = corps_entre_parentheses(texte, ouverture)[1:-1]
    arguments = []
    profondeur = 0
    debut = 0
    for i, caractere in enumerate(corps):
        if caractere in '([{':
            profondeur += 1
        elif caractere in ')]}':
            profondeur -= 1
        elif caractere == ',' and profondeur == 0:
            arguments.append(corps[debut:i].strip())
            debut = i + 1
    arguments.append(corps[debut:].strip())
    return arguments


def c9_ecouteurs(c):
    """(décompte, échecs) : chaque écouteur d'événement des app-*.js se branche par ecouter(cible, événement,
    gestionnaire), avec un gestionnaire marqué (affichage, ecrit, reprendreLaMarque, aiguillage), ou un nom ou un
    gestionnaire de registre ainsi marqué ; addEventListener n'apparaît que dans la définition d'ecouter, aucun
    gestionnaire ne se pose en propriété on… ; un aiguillage n'écrit rien dans S."""
    echecs = []
    fichiers = [(chemin, sans_commentaires_ni_chaines(lire(chemin))) for chemin in sorted(c['demo'].glob('app-*.js'))]
    marques_nommees = set()
    for _, propre in fichiers:
        for trouve in re.finditer(r'(?<![\w$.])([A-Za-z_$][\w$]*)\s*=\s*(?:affichage|ecrit|reprendreLaMarque|aiguillage)\(', propre):
            marques_nommees.add(trouve.group(1))
    decompte = {'ecouter': 0}
    definition = None
    for chemin, propre in fichiers:
        trouve = re.search(r'(?<![\w$.])function\s+ecouter\s*\(', propre)
        if trouve:
            accolade = propre.index('{', trouve.end())
            definition = (chemin.name, accolade, accolade + len(corps_entre_accolades(propre, accolade)))
    if definition is None:
        echecs.append('C9 : aucun app-*.js ne définit function ecouter(cible, evenement, gestionnaire, options), par où passe tout écouteur d\'événement')
    for chemin, propre in fichiers:
        for trouve in re.finditer(r'addEventListener\s*\(', propre):
            dedans = definition is not None and definition[0] == chemin.name and definition[1] <= trouve.start() < definition[2]
            if not dedans:
                echecs.append(f'C9 : {chemin.name}:{numero_de_ligne(propre, trouve.start())} branche un écouteur par addEventListener ; le brancher par ecouter(cible, evenement, gestionnaire marqué)')
        for trouve in ECOUTEUR_EN_PROPRIETE.finditer(propre):
            echecs.append(f'C9 : {chemin.name}:{numero_de_ligne(propre, trouve.start())} pose un gestionnaire en propriété on… ; le brancher par ecouter(cible, evenement, gestionnaire marqué)')
        for trouve in re.finditer(r'(?<![\w$.])ecouter\s*\(', propre):
            if re.search(r'function\s+$', propre[max(0, trouve.start() - 12):trouve.start()]):
                continue
            decompte['ecouter'] += 1
            arguments = arguments_d_un_appel(propre, trouve.end() - 1)
            endroit = f'{chemin.name}:{numero_de_ligne(propre, trouve.start())}'
            if len(arguments) < 3:
                echecs.append(f'C9 : {endroit} ecouter( reçoit la cible, l\'événement et le gestionnaire marqué')
                continue
            gestionnaire = arguments[2]
            marque = next((m[:-1] for m in MARQUES_D_UN_ECOUTEUR if gestionnaire.startswith(m)), None)
            if marque is None and re.fullmatch(r'[A-Za-z_$][\w$]*', gestionnaire) and gestionnaire in marques_nommees:
                marque = 'nom'
            if marque is None and re.fullmatch(r'(?:A|F|I|CH)(?:\.[A-Za-z_$][\w$]*|\[\s*\])', gestionnaire):
                marque = 'registre'
            if marque is None:
                echecs.append(f'C9 : {endroit} ecouter( reçoit un gestionnaire non marqué ; l\'envelopper dans affichage(…), ecrit(\'geste\', …) ou aiguillage(…) (il ne fait qu\'appeler le gestionnaire marqué d\'un registre)')
                continue
            decompte[marque] = decompte.get(marque, 0) + 1
            if marque == 'aiguillage':
                corps = corps_entre_parentheses(propre, trouve.end() - 1 + propre[trouve.end() - 1:].index('aiguillage(') + len('aiguillage'))
                for ecriture in ECRITURE_DANS_S.finditer(corps):
                    echecs.append(f'C9 : {endroit} un aiguillage écrit dans S (« {ecriture.group(0).strip()} ») ; mettre l\'écriture dans un gestionnaire marqué ecrit(\'geste\', …) d\'un registre, que l\'aiguillage appelle')
    return decompte, echecs


def transitions_declarees(c):
    texte = lire(c['base'] / 'gestes' / 'transitions.js')
    bloc = re.search(r'const CLES = Object\.freeze\(\{(.*?)\}\);', texte, re.S)
    return {cle: int(module) for cle, module in re.findall(r'^\s+([a-z_]+):\s*(\d+),', bloc.group(1), re.M)} if bloc else {}


# Ce qui, dans l'action d'un geste à jeton, contrôle son auteur (C9, troisième contrôle, E1) : un refus d'autorisation,
# une lecture des droits ou du rôle de l'auteur (auteur, moi ou outils.moi passés à __base.droits.peut, .dans,
# .deLaSociete, ou à __base.comptes.roleDans, .affectationDans, par leurs alias), la session ou les autorisations des
# écrans. Ces contrôles vont dans la cible, que le serveur refait avant le rejeu ; l'action, que le rejeu ne refait pas,
# n'en garde aucun. Le serveur lève de plus quand l'action lit un droit de son auteur (base/serveur.js).
AUTEUR_DANS_UN_APPEL = r'\(\s*[^,()]+,\s*(?:auteur|moi|outils\s*\.\s*moi)\b'


def marqueurs_de_l_auteur(propre):
    """Les motifs, nommés, d'un contrôle de l'auteur dans un fichier des gestes mis à blanc, avec les alias qu'il donne
    à __base.droits et à __base.comptes."""
    def alias_de(partie):
        noms = re.findall(rf'(?<![\w$.])(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=\s*__base\s*\.\s*{partie}\b', propre)
        return '|'.join([rf'__base\s*\.\s*{partie}', *(re.escape(nom) for nom in noms)])
    return (
        (re.compile(r'(?<![\w$.])RefusAutorisation\b'), 'RefusAutorisation'),
        (re.compile(rf'(?<![\w$.])(?:{alias_de("droits")})\s*\.\s*(?:peut|dans|deLaSociete)\s*{AUTEUR_DANS_UN_APPEL}'), 'les droits de l\'auteur'),
        (re.compile(rf'(?<![\w$.])(?:{alias_de("comptes")})\s*\.\s*(?:roleDans|affectationDans)\s*{AUTEUR_DANS_UN_APPEL}'), 'le rôle de l\'auteur'),
        (re.compile(r'(?<![\w$.])(?:__base\s*\.\s*session|Session|Autorisations)\s*\.'), 'la session ou les autorisations des écrans'),
    )


def fonctions_locales(propre):
    """{ nom: (debut, corps) } des fonctions déclarées par « function nom(…) { … } » dans un texte mis à blanc."""
    fonctions = {}
    for trouve in re.finditer(r'(?<![\w$.])function\s+([A-Za-z_$][\w$]*)\s*\(', propre):
        parametres = corps_entre_parentheses(propre, trouve.end() - 1)
        accolade = propre.find('{', trouve.end() - 1 + len(parametres))
        if accolade >= 0:
            fonctions[trouve.group(1)] = (trouve.start(), corps_entre_accolades(propre, accolade))
    return fonctions


def proprietes_de_premier_niveau(propre, ouverture):
    """{ nom: (debut, fin) } des propriétés de l'objet littéral dont l'accolade s'ouvre à `ouverture` (texte mis à
    blanc) : chacune de son nom à la virgule ou à l'accolade qui la ferme ; une propagation (...x) n'en est pas une."""
    fin_de_l_objet = ouverture + len(corps_entre_accolades(propre, ouverture)) - 1
    proprietes = {}
    profondeur = 0
    debut = ouverture + 1
    for i in range(ouverture + 1, fin_de_l_objet + 1):
        caractere = propre[i]
        fin_d_une_propriete = i == fin_de_l_objet or (caractere == ',' and profondeur == 0)
        if fin_d_une_propriete:
            nom = re.match(r'\s*(?:async\s+)?([A-Za-z_$][\w$]*)\s*[:(]', propre[debut:i])
            if nom:
                proprietes[nom.group(1)] = (debut + nom.start(1), i)
            debut = i + 1
        elif caractere in '([{':
            profondeur += 1
        elif caractere in ')]}':
            profondeur -= 1
    return proprietes


def c9_controles_dans_l_action(c):
    """Aucune action d'un geste à jeton (base/gestes/*.js) ne contrôle son auteur, ni directement ni par une fonction du
    même fichier qui le fait (de proche en proche) : la définition du geste s'écrit sur place, en objet littéral, pour que
    ce contrôle la lise."""
    echecs = []
    for chemin in sorted((c['demo'] / 'base' / 'gestes').glob('*.js')):
        brut = lire(chemin)
        propre = sans_commentaires_ni_chaines(brut)
        nom_court = chemin.relative_to(c['demo'] / 'base').as_posix()
        marqueurs = marqueurs_de_l_auteur(propre)
        fonctions = fonctions_locales(propre)
        signalees = {nom for nom, (_, corps) in fonctions.items() if any(motif.search(corps) for motif, _ in marqueurs)}
        while True:
            nouvelles = {nom for nom, (_, corps) in fonctions.items() if nom not in signalees
                         and any(re.search(rf'(?<![\w$.]){re.escape(autre)}\s*\(', corps) for autre in signalees)}
            if not nouvelles:
                break
            signalees |= nouvelles
        for trouve in re.finditer(r'(?<![\w$.])GESTES\s*\.\s*declarer\s*\(', propre):
            arguments = arguments_d_un_appel(propre, trouve.end() - 1)
            endroit = f'{nom_court}:{numero_de_ligne(propre, trouve.start())}'
            debut_du_nom = re.compile(r'\s*').match(propre, trouve.end()).end()
            fin_du_nom = debut_du_nom + len(arguments[0])
            nom_brut = brut[debut_du_nom:fin_du_nom]
            if len(arguments) < 2 or not arguments[1].startswith('{'):
                echecs.append(f'C9 : {endroit} GESTES.declarer({nom_brut}, …) : la définition d\'un geste s\'écrit sur place, en objet littéral, pour que C9 lise son action')
                continue
            proprietes = proprietes_de_premier_niveau(propre, propre.index('{', propre.index(',', fin_du_nom)))
            if 'jeton' not in proprietes or not re.search(r'jeton\s*:\s*([\'"])(?:etablissement|societe)\1', brut[slice(*proprietes['jeton'])]):
                continue
            if 'action' not in proprietes:
                continue
            debut, fin = proprietes['action']
            texte = propre[debut:fin]
            reference = re.fullmatch(r'action\s*:\s*([A-Za-z_$][\w$]*)\s*', texte)
            if reference and reference.group(1) in fonctions:
                debut, corps = fonctions[reference.group(1)]
                texte = corps
                debut = propre.index(corps, debut)
            constats = [(m.start(), nom) for motif, nom in marqueurs for m in motif.finditer(texte)]
            constats += [(m.start(), f'{m.group(1)}, qui contrôle l\'auteur') for m in re.finditer(r'(?<![\w$.])([A-Za-z_$][\w$]*)\s*\(', texte) if m.group(1) in signalees]
            for position, nom in sorted(constats):
                echecs.append(f'C9 : {nom_court}:{numero_de_ligne(propre, debut + position)} l\'action du geste à jeton {nom_brut} contrôle son auteur (« {nom} ») : ce contrôle va dans sa cible, que le serveur refait avant le rejeu (plan, 1.9)')
    return echecs


def c9_gestes(c):
    definitions, echecs = registres_marques(c)
    echecs += c9_ecouteurs(c)[1]
    echecs += c9_controles_dans_l_action(c)
    gestes = {geste['nom']: geste for geste in introspection(c)['gestes']}
    transitions = transitions_declarees(c)
    for definition in definitions:
        endroit = f'{definition["fichier"]}:{definition["ligne"]}'
        nom = f'{definition["registre"]}.{definition["cle"]}'
        if definition['marque'] is None:
            echecs.append(f'C9 : {endroit} {nom} n\'est pas marquée : l\'envelopper dans affichage(…) (elle ne change que l\'affichage) ou ecrit(\'geste\', …) (elle change des données) ; plan 1.9')
        elif definition['marque'] == 'ecrit':
            geste = definition['geste']
            if geste is None:
                echecs.append(f'C9 : {endroit} {nom} : ecrit( reçoit le nom du geste en premier argument, entre apostrophes')
            elif geste not in gestes:
                echecs.append(f'C9 : {endroit} {nom} : le geste {geste} n\'est pas au catalogue (base/gestes.js, base/gestes/) ; le déclarer ou en nommer un qui l\'est')
            elif geste.startswith('transition.'):
                cle = geste[len('transition.'):]
                module = transitions.get(cle)
                if module is None:
                    echecs.append(f'C9 : {endroit} {nom} : le geste de transition {geste} n\'est pas dans base/gestes/transitions.js')
                elif module in MODULES_AUX_ECRANS_REBRANCHES:
                    echecs.append(f'C9 : {endroit} {nom} : le geste de transition {geste} appartient au module {module}, dont les écrans sont rebranchés ; le remplacer par le vrai geste')
    for cle, module in sorted(transitions.items()):
        if module > MODULE_DE_LA_FIN_DES_TRANSITIONS:
            echecs.append(f'C9 : base/gestes/transitions.js : la transition {cle} attend le module {module}, au-delà du module {MODULE_DE_LA_FIN_DES_TRANSITIONS} où plus aucun geste de transition ne reste')
        if f'transition.{cle}' not in gestes:
            echecs.append(f'C9 : la transition {cle} de base/gestes/transitions.js n\'est pas au catalogue des gestes')
    for nom in GESTES_A_JETON:
        if nom not in gestes:
            echecs.append(f'C9 : le geste {nom} est dans la liste des gestes à jeton de verifier.py et absent du catalogue')
        elif gestes[nom]['jeton'] is None:
            echecs.append(f'C9 : le geste {nom} doit porter un jeton (paiements-et-avoirs.md) et n\'en déclare pas')
    return echecs


def lectures_permises_du_plan(c):
    """Les lignes « | LP-NN | … | module | » du plan : { numéro: module }."""
    lignes = {}
    for ligne in lire(c['plan']).splitlines():
        trouve = re.match(r'^\|\s*LP-(\d{2})\s*\|.*\|\s*(\d+)[^|]*\|\s*$', ligne)
        if trouve:
            numero = int(trouve.group(1))
            if numero in lignes:
                lignes[numero] = None
            else:
                lignes[numero] = int(trouve.group(2))
    return lignes


def entrees_de_la_regle(c):
    """Le nombre d'entrées feuilles de la section « Seules lectures permises » de isolation-et-lectures.md."""
    lignes = lire(c['regle']).split('\n')
    debut = next((i for i, ligne in enumerate(lignes) if ligne.startswith('- Seules lectures permises')), None)
    if debut is None:
        return None
    fin = debut + 1
    while fin < len(lignes) and (lignes[fin].startswith('  ') or lignes[fin] == ''):
        fin += 1
    puces = [(len(ligne) - len(ligne.lstrip()), ligne) for ligne in lignes[debut + 1:fin] if ligne.lstrip().startswith('- ')]
    return sum(1 for rang, (indentation, _) in enumerate(puces) if rang + 1 == len(puces) or puces[rang + 1][0] <= indentation)


def c10_lectures_permises(c):
    echecs = []
    plan = lectures_permises_du_plan(c)
    if sorted(plan) != list(range(1, len(plan) + 1)) or any(module is None for module in plan.values()):
        echecs.append('C10 : la table des lectures permises du plan (1.7) doit numéroter LP-01 à LP-NN sans trou ni doublon')
    marques = re.findall(r'/\* LP-(\d{2}) \*/', lire(c['base'] / 'lectures-permises.js'))
    doubles = sorted({m for m in marques if marques.count(m) > 1})
    for numero in doubles:
        echecs.append(f'C10 : base/lectures-permises.js marque LP-{numero} plus d\'une fois')
    attendues = {numero for numero, module in plan.items() if module is not None and module <= MODULE_ATTEINT}
    trouvees = {int(m) for m in marques}
    for numero in sorted(trouvees - set(plan)):
        echecs.append(f'C10 : base/lectures-permises.js marque LP-{numero:02d}, absente de la table du plan (1.7)')
    for numero in sorted(attendues - trouvees):
        echecs.append(f'C10 : LP-{numero:02d} est du module {plan[numero]} (livré) et n\'a pas de fonction /* LP-{numero:02d} */ dans base/lectures-permises.js')
    for numero in sorted(trouvees - attendues):
        if numero in plan:
            echecs.append(f'C10 : base/lectures-permises.js a la fonction LP-{numero:02d}, que le plan donne au module {plan[numero]} (pas encore livré)')
    regle = entrees_de_la_regle(c)
    if regle is None:
        echecs.append('C10 : la section « Seules lectures permises » est introuvable dans .claude/rules/isolation-et-lectures.md')
    elif regle != LECTURES_PERMISES_DE_LA_REGLE:
        echecs.append(f'C10 : la règle isolation-et-lectures.md a maintenant {regle} entrées feuilles de lectures permises (verifier.py en attend {LECTURES_PERMISES_DE_LA_REGLE}) ; reporter l\'entrée dans la table du plan (1.7) et dans une fonction LP, puis mettre LECTURES_PERMISES_DE_LA_REGLE à jour')
    return echecs


def lignes_de_correspondance(chemin):
    lignes = []
    for ligne in lire(chemin).splitlines():
        trouve = re.match(r'^\|\s*`([^`]+)`\s*\|\s*([a-z_0-9]+)\s*\|\s*([^|]*?)\s*\|', ligne)
        if trouve:
            lignes.append({'regle': trouve.group(1), 'table': trouve.group(2), 'nature': trouve.group(3)})
    return lignes


def c11_correspondance(c):
    cahier_6 = c['cahier'] / '6-correspondance-base-maquette.md'
    if not cahier_6.is_file():
        NOTES.append('C11 : cahier/6-correspondance-base-maquette.md n\'est pas encore écrit ; le contrôle attend sa naissance (plan, 1.19).')
        return []
    echecs = []
    donnees = introspection(c)
    ecrites = {(ligne['table'], ligne['regle']) for ligne in lignes_de_correspondance(cahier_6)}
    voulues = set()
    for table in donnees['tables_en_service']:
        definition = donnees['regles'][table]
        for sorte in ('unicites', 'cles', 'controles', 'declencheurs'):
            for regle in definition[sorte]:
                voulues.add((table, regle))
    for table, regle in sorted(voulues - ecrites):
        echecs.append(f'C11 : la règle {regle} de {table} n\'a pas de ligne dans cahier/6')
    toutes = {(table, regle) for table, definition in donnees['regles'].items() for sorte in ('unicites', 'cles', 'controles', 'declencheurs') for regle in definition[sorte]}
    for table, regle in sorted(ecrites - toutes):
        echecs.append(f'C11 : cahier/6 nomme la règle {regle} de {table}, absente de SCHEMA')
    return echecs


def c12_refus_testes(c):
    echecs = []
    donnees = introspection(c)
    for table in donnees['tables_en_service']:
        cas = donnees['cas'][table]
        if cas is None:
            echecs.append(f'C12 : tests/base/cas/{table}.js n\'existe pas : la table est en service et ses règles n\'ont aucun cas de refus')
            continue
        definition = donnees['regles'][table]
        for sorte in ('unicites', 'cles', 'controles', 'declencheurs'):
            for regle in definition[sorte]:
                cas_de_la_regle = cas.get(regle)
                if cas_de_la_regle is None:
                    echecs.append(f'C12 : la règle {regle} de {table} n\'est pas dans tests/base/cas/{table}.js ; y écrire un cas refusé (ou sans_refus, avec sa raison)')
                elif cas_de_la_regle['refusees'] == 0 and cas_de_la_regle['sans_refus'] is None:
                    echecs.append(f'C12 : la règle {regle} de {table} n\'a aucun cas refusé dans tests/base/cas/{table}.js ; en écrire un (ou sans_refus, avec sa raison)')
    return echecs


def c13_numeros(c):
    echecs = []
    donnees = introspection(c)
    fictifs = donnees['numeros_fictifs']
    listes = {genre: [entree['valeur'] for entree in fictifs[genre]] for genre in ('siren', 'siret', 'iban')}
    for genre in ('siren', 'siret', 'iban'):
        for valeur, valide in donnees['numeros_valides'][genre]:
            if not valide:
                echecs.append(f'C13 : le {genre.upper()} {valeur} de fictif/numeros-fictifs.json a une clé fausse ; le remplacer par un numéro valide qu\'aucune entreprise ne porte')
        doubles = sorted({v for v in listes[genre] if listes[genre].count(v) > 1})
        for valeur in doubles:
            echecs.append(f'C13 : le {genre.upper()} {valeur} est deux fois dans fictif/numeros-fictifs.json')
    for siret, rattache in donnees['siret_de_chaque_siren']:
        if not rattache:
            echecs.append(f'C13 : le SIRET {siret} de fictif/numeros-fictifs.json ne commence par aucun SIREN de la liste')
    for ligne in donnees['numeros_des_lignes']:
        genre = 'siren' if 'siren' in ligne['colonne'] else 'siret' if 'siret' in ligne['colonne'] else 'iban'
        if ligne['valeur'] not in listes[genre]:
            echecs.append(f'C13 : {ligne["table"]}.{ligne["colonne"]} (ligne {ligne["rang"] + 1} de fictif/) porte {ligne["valeur"]}, absent de fictif/numeros-fictifs.json ; l\'y inscrire après l\'avoir vérifié')
    seed = lire(c['demo'] / 'seed.json')
    for genre, motif in (('siren', r'"[a-z_]*siren[a-z_]*"\s*:\s*"([0-9 ]+)"'), ('siret', r'"[a-z_]*siret[a-z_]*"\s*:\s*"([0-9 ]+)"'), ('iban', r'"[a-z_]*iban[a-z_]*"\s*:\s*"([A-Z0-9 ]+)"')):
        for valeur in re.findall(motif, seed):
            if valeur.replace(' ', '') not in listes[genre]:
                echecs.append(f'C13 : seed.json porte le {genre.upper()} {valeur}, absent de fictif/numeros-fictifs.json')
    for nom, motif in (('app-core.js', r"siren:\s*'([0-9 ]{9,11})'"), ('app-fin.js', r"siren:\s*'([0-9 ]{9,11})'"), ('app-cabr.js', r"SIREN_CAB\s*=\s*'([0-9 ]{9,11})'")):
        for trouve in re.finditer(motif, lire(c['demo'] / nom)):
            valeur = trouve.group(1).replace(' ', '')
            if valeur not in listes['siren']:
                echecs.append(f'C13 : {nom} porte le SIREN {trouve.group(1)} d\'un dossier de la maquette, absent de fictif/numeros-fictifs.json')
    return echecs


def c14_referentiels(c):
    echecs = []
    lignes_de_la_page = introspection(c)['referentiels']
    texte = lire(c['cahier'] / '2-base-de-donnees.md')
    for table, lignes in sorted(lignes_de_la_page.items()):
        attendues = generer_schema.lignes_du_referentiel(texte, table)
        if json.dumps(attendues, sort_keys=True, ensure_ascii=False) != json.dumps(lignes, sort_keys=True, ensure_ascii=False):
            echecs.append(f'C14 : les lignes de {table} dans base/referentiels.js ne sont pas la liste « - Lignes : » de cahier/2 ; relire les deux (la liste de cahier/2 fait foi)')
    return echecs


def c15_taille(html):
    taille = len(html.encode('utf-8'))
    if taille > PLAFOND_DE_LA_PAGE:
        return [f'C15 : la page pèse {taille} octets, plus de {PLAFOND_DE_LA_PAGE} (8 Mo : la moitié du plafond d\'un artifact, pour la place des modules suivants) ; alléger les données fictives ou le code']
    return []


def verifier(maquette, html, publique=False):
    """Lance C0 à C15 ; rend la liste des messages d'échec (vide quand tout passe). `NOTES` dit ce qui attend encore."""
    c = chemins(maquette)
    del NOTES[:]
    echecs = []
    for controle in (c0_fichiers_de_la_page, c1_schema):
        echecs += controle(c)
    if echecs:
        return echecs
    try:
        for controle in (c2_compte_des_tables, c3_tables_en_service, c4_declencheurs, c5_cascades, c6_messages, c7_lectures_directes, c7_mode_strict, c8_cles_de_s, c9_gestes, c10_lectures_permises, c11_correspondance, c12_refus_testes, c13_numeros, c14_referentiels):
            echecs += controle(c)
    except RuntimeError as erreur:
        echecs.append(f'Contrôles : {erreur}')
    echecs += c15_taille(html)
    return echecs


if __name__ == '__main__':
    dossier = pathlib.Path(__file__).resolve().parent.parent
    resultat = verifier(dossier, '')
    for echec in resultat:
        print(echec)
    for note in NOTES:
        print('note :', note)
    sys.exit(1 if resultat else 0)
