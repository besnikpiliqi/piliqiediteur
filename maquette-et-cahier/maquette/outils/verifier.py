"""Les contrôles de chaque construction de la maquette (plan, 1.16 : C0 à C18 ; C17, la reprise du code existant,
cahier/8-reprise-du-code-existant/ et sa liste de référence figée ; C18, l'état des lieux des tests existants de PILIQI,
cahier/7-tests-de-piliqi/tests-existants/0-index.md).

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
- LECTURES_PERMISES_DE_LA_REGLE (C10) : le nombre d'entrées feuilles de la section « Seules lectures permises ».

La nature et le message de chaque règle d'une table en service (C6) sont dans cahier/6-correspondance-base-maquette.md
(plan, 1.19), que C11 compare à SCHEMA dans les deux sens."""
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import types

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import generer_schema  # noqa: E402
import registre_cahier7  # noqa: E402

TABLES_ATTENDUES = 189
MODULE_ATTEINT = 1
CLES_DE_S_MIGREES = ()
MODULES_AUX_ECRANS_REBRANCHES = ()
MODULE_DE_LA_FIN_DES_TRANSITIONS = 18
GESTES_A_JETON = ('compte.creer', 'administrateur.creer')
LECTURES_PERMISES_DE_LA_REGLE = 65
PLAFOND_DE_LA_PAGE = 8 * 1024 * 1024
REGISTRES = ('A', 'F', 'I', 'CH')
MARQUES = ('affichage(', 'ecrit(', 'reprendreLaMarque(')

# cahier/6-correspondance-base-maquette.md (plan, 1.19 ; C6 et C11) : une section « Partie <numéro> · <titre> » par partie de
# cahier/2, une ligne par règle d'une table en service. La nature d'une règle est sa sorte, puis « métier » (un geste
# l'atteint et montre son message refus.<table>.<règle>), « structure · précontrôle » (le geste refuse avant elle par la
# clé de la colonne Message, que C6 exige au catalogue et dans le code) ou « structure · <raison> » (aucun geste ne
# l'atteint ; un refus qui viendrait quand même montre refus.base.structure). Les raisons, expliquées dans « Lire ce
# tableau » de cahier/6, sont celles de RAISONS_DU_MESSAGE_GENERIQUE (I3 de la revue du module 1 : « Une erreur métier
# s'affiche partout en alerte claire, en français, qui dit pourquoi le geste est refusé », ecrans.md).
CORRESPONDANCE = '6-correspondance-base-maquette.md'
SORTES_DE_LA_CORRESPONDANCE = {'unicites': 'unicité', 'cles': 'clé', 'controles': 'contrôle', 'declencheurs': 'déclencheur'}
RAISONS_DU_MESSAGE_GENERIQUE = ('désignation', 'référence lue', 'valeur du code', 'préparée par le geste', 'figée', 'jamais supprimée', 'hors du module', 'référentiel')
ENTETE_DES_REGLES = ('Règle', 'Table', 'Nature', 'Réaction de la maquette', 'Message', 'Test de la maquette', 'Test de PILIQI')
ENTETE_DES_PHRASES = ('Fichier', 'Phrase', 'Règles de `cahier/2`', 'État')
SECTION_DES_PHRASES = 'Ce que les règles disent que la base refuse'
# Les clés de refus et de page du catalogue qu'aucune règle de la base ne tient (C6 : chacune classée une fois, ici ou
# dans la colonne Message d'une règle) : un contrôle du geste, du serveur, de l'autorisation ou de la connexion, ou la
# longueur que tient le type de la colonne.
SECTION_HORS_DE_LA_BASE = 'Contrôles hors de la base'
SECTION_DU_TYPE = 'Tenues par le type de leur colonne'
ENTETE_HORS_DE_LA_BASE = ('Clé', 'Ce qui le tient', 'Test de la maquette', 'Test de PILIQI')
ENTETE_DU_TYPE = ('Clé', 'Colonne et type', 'Test de la maquette', 'Test de PILIQI')
PREFIXES_CLASSES = ('refus.', 'page.')
SECTIONS_DE_LA_CORRESPONDANCE = ('Ce que la maquette ne prouve pas', SECTION_DES_PHRASES, SECTION_HORS_DE_LA_BASE, SECTION_DU_TYPE, 'Démonstration seule')
# Les tests que cite cahier/6, « `fichier.test.js` · « nom » », chacun tel que node --test l'écrit (C11). Un nom écrit en
# toutes lettres se lit dans son fichier ; un nom composé par un gabarit se recompose ici depuis les mêmes données que
# le test : les cas de regles.test.js (introspection), les scénarios de gestes.test.js et les clés qu'éprouve
# cles-de-la-societe.test.js (generer_schema.portee_de_la_cle). Chaque gabarit doit être, tel quel, dans son fichier.
CITATION_D_UN_TEST = re.compile(r'`([a-z0-9-]+\.test\.js)` · « (.+?) »(?= ; `|\s*\||\)(?:\s?[;.,]|$)|$)')
TITRE_ECRIT = re.compile(r'(?<![\w$.])(?:t\.)?test\(\s*(?:\'((?:[^\'\\\n]|\\.)*)\'|"((?:[^"\\\n]|\\.)*)"|`((?:[^`\\]|\\.)*)`)')
GABARITS_DE_REGLES = {
    'refusees': ('`${table}.${regle} refuse : ${refusee.titre}`', '{table}.{regle} refuse : {titre}'),
    'permises': ('`${table}.${regle} permet : ${permise.titre}`', '{table}.{regle} permet : {titre}'),
}
GABARIT_SANS_REFUS = ('`${table}.${regle} : aucune écriture ne l\'atteint seule (${cas.sans_refus})`', '{table}.{regle} : aucune écriture ne l\'atteint seule ({titre})')
GABARIT_DES_SCENARIOS = '`scénario : ${nom}`'
GABARIT_DES_CLES = '`${table}.${cle.nom} : la ligne ${portee === \'societe\' ? \'d\\\'une autre société\' : \'d\\\'un autre établissement\'} est refusée par la base`'
TITRE_D_UNE_CLE = {'societe': '{table}.{cle} : la ligne d\'une autre société est refusée par la base',
                   'etablissement': '{table}.{cle} : la ligne d\'un autre établissement est refusée par la base'}
FICHIER_DES_CLES = 'cles-de-la-societe.test.js'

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
        'regles': maquette.parent.parent / '.claude' / 'rules',
        'claude': maquette.parent.parent / 'CLAUDE.md',
        'depot': maquette.resolve().parent.parent,
        'tests': maquette.parent.parent / 'tests',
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
    message = generer_schema.controle_c1(c['cahier'] / '2-base-de-donnees', c['base'] / 'schema.js')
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


def regles_en_service(donnees):
    """Chaque règle d'une table en service : (table, règle, sorte au sens de cahier/6)."""
    return [(table, regle, sorte) for table in donnees['tables_en_service'] for cle, sorte in SORTES_DE_LA_CORRESPONDANCE.items() for regle in donnees['regles'][table][cle]]


def cellules(ligne):
    """Les cellules d'une ligne de tableau « | a | b | » ; aucune cellule de cahier/6 ne contient de « | »."""
    return [cellule.strip() for cellule in ligne.strip()[1:-1].split('|')]


def ligne_de_regle(valeurs):
    """Une ligne de règle de cahier/6, ou la raison pour laquelle elle est illisible."""
    if len(valeurs) != len(ENTETE_DES_REGLES):
        return None, f'{len(valeurs)} cellules au lieu de {len(ENTETE_DES_REGLES)}'
    regle = re.fullmatch(r'`([a-z_0-9]+)`', valeurs[0])
    table = re.fullmatch(r'[a-z_0-9]+', valeurs[1])
    nature = re.fullmatch(r'(unicité|clé|contrôle|déclencheur) · (?:métier|structure · (.+))', valeurs[2])
    messages = [re.fullmatch(r'`([a-z_0-9.]+)`', morceau) for morceau in valeurs[4].split(' ; ')]
    if regle is None or table is None:
        return None, 'la règle s\'écrit `nom`, suivie du nom de sa table'
    if nature is None:
        return None, 'la nature s\'écrit « <sorte> · métier » ou « <sorte> · structure · <raison> », la sorte étant unicité, clé, contrôle ou déclencheur'
    if any(message is None for message in messages):
        return None, 'le message s\'écrit `clé`, ou, pour un précontrôle, `clé` ; `clé`'
    return {'regle': regle.group(1), 'table': valeurs[1], 'sorte': nature.group(1), 'raison': nature.group(2),
            'messages': [message.group(1) for message in messages], 'tests': valeurs[5]}, None


def ligne_hors_de_la_base(valeurs, entete):
    """Une ligne des sections des clés qu'aucune règle de la base ne tient, ou la raison pour laquelle elle est illisible."""
    if len(valeurs) != len(entete):
        return None, f'{len(valeurs)} cellules au lieu de {len(entete)}'
    cle = re.fullmatch(r'`((?:refus|page)\.[a-z_0-9.]+)`', valeurs[0])
    if cle is None:
        return None, 'la clé s\'écrit `refus.…` ou `page.…`'
    return {'cle': cle.group(1)}, None


def ligne_de_phrase(valeurs):
    """Une ligne de la section des phrases de cahier/6, ou la raison pour laquelle elle est illisible."""
    if len(valeurs) != len(ENTETE_DES_PHRASES):
        return None, f'{len(valeurs)} cellules au lieu de {len(ENTETE_DES_PHRASES)}'
    if valeurs[2] == 'aucune':
        return {'fichier': valeurs[0], 'regles': []}, None
    regles = [re.fullmatch(r'`([a-z_0-9]+)\.([a-z_0-9]+)`', morceau) for morceau in valeurs[2].split(' ; ')]
    if any(trouve is None for trouve in regles):
        return None, 'les règles s\'écrivent `table.règle`, séparées par « ; », ou « aucune »'
    return {'fichier': valeurs[0], 'regles': [(trouve.group(1), trouve.group(2)) for trouve in regles]}, None


def lire_la_correspondance(c):
    """Lit cahier/6 ; rend None s'il n'existe pas, sinon les lignes des règles (sections « Partie <numéro> · <titre> », chacune avec
    sa partie), celles de la section des phrases, celles des clés qu'aucune règle ne tient (SECTION_HORS_DE_LA_BASE et
    SECTION_DU_TYPE), les tests cités dans tout le fichier, les titres des sections et les lignes illisibles, chaque
    ligne avec son numéro dans le fichier."""
    chemin = c['cahier'] / CORRESPONDANCE
    if not chemin.is_file():
        return None
    lu = {'regles': [], 'phrases': [], 'hors_de_la_base': [], 'citations': [], 'sections': [], 'illisibles': []}
    section = None
    sections_hors_de_la_base = {SECTION_HORS_DE_LA_BASE: ENTETE_HORS_DE_LA_BASE, SECTION_DU_TYPE: ENTETE_DU_TYPE}
    for numero, ligne in enumerate(lire(chemin).splitlines(), start=1):
        lu['citations'] += [{'numero': numero, 'fichier': fichier, 'nom': nom} for fichier, nom in CITATION_D_UN_TEST.findall(ligne)]
        if ligne.startswith('## '):
            titre = ligne[3:].strip()
            lu['sections'].append(titre)
            partie = re.match(r'Partie (\d+) · ', titre)
            if partie:
                section = ('partie', int(partie.group(1)))
            elif titre == SECTION_DES_PHRASES:
                section = ('phrases', None)
            elif titre in sections_hors_de_la_base:
                section = ('hors_de_la_base', titre)
            else:
                section = None
            continue
        if section is None or not ligne.startswith('|'):
            continue
        valeurs = cellules(ligne)
        if all(re.fullmatch(r':?-{3,}:?', valeur) for valeur in valeurs):
            continue
        if section[0] == 'phrases':
            if tuple(valeurs) == ENTETE_DES_PHRASES:
                continue
            lue, raison = ligne_de_phrase(valeurs)
            cible = 'phrases'
        elif section[0] == 'hors_de_la_base':
            entete = sections_hors_de_la_base[section[1]]
            if tuple(valeurs) == entete:
                continue
            lue, raison = ligne_hors_de_la_base(valeurs, entete)
            cible = 'hors_de_la_base'
        else:
            if tuple(valeurs) == ENTETE_DES_REGLES:
                continue
            lue, raison = ligne_de_regle(valeurs)
            cible = 'regles'
        if lue is None:
            lu['illisibles'].append((numero, raison))
        else:
            lue['numero'] = numero
            lue['partie'] = section[1]
            lu[cible].append(lue)
    return lu


def c6_messages(c):
    """Chaque clé de message utilisée est au catalogue, et l'inverse. Chaque règle d'une table en service a son message
    refus.<table>.<règle> ou une ligne « structure » dans cahier/6, jamais les deux : « métier » exige ce message au
    catalogue et dans la colonne Message ; « structure · précontrôle », une ou plusieurs clés de refus du catalogue que
    le code écrit ; « structure · <raison> », une raison de RAISONS_DU_MESSAGE_GENERIQUE et refus.base.structure. Une
    ligne pour une règle qu'aucune table en service n'a échoue aussi. Chaque clé refus.… ou page.… du catalogue est
    classée une fois : dans la colonne Message d'une ou de plusieurs règles, ou sur une seule ligne des sections des
    clés qu'aucune règle ne tient, jamais aux deux ; une ligne de ces sections nomme une clé du catalogue."""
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
    lu = lire_la_correspondance(c)
    if lu is None:
        echecs.append(f'C6 : cahier/{CORRESPONDANCE} n\'existe pas ; C6 y lit la nature et le message de chaque règle d\'une table en service (plan, 1.19)')
        return echecs
    lignes = {}
    for ligne in lu['regles']:
        lignes.setdefault((ligne['table'], ligne['regle']), ligne)
    existantes = set()
    for table, regle, _ in regles_en_service(donnees):
        existantes.add((table, regle))
        propre = f'refus.{table}.{regle}'
        a_son_message = propre in catalogue
        ligne = lignes.get((table, regle))
        if ligne is None:
            if not a_son_message:
                echecs.append(f'C6 : la règle {regle} de {table} n\'a ni message {propre} ni ligne dans cahier/6 ; écrire son message, ou contrôler avant l\'écriture avec un message et l\'y noter « structure · précontrôle », ou y écrire pourquoi aucun geste ne l\'atteint')
            continue
        ou = f'cahier/6, ligne {ligne["numero"]}'
        raison = ligne['raison']
        donne = ' ; '.join(ligne['messages'])
        if raison is None:
            if not a_son_message:
                echecs.append(f'C6 : la règle {regle} de {table} est « métier » ({ou}) et n\'a pas son message {propre} dans demo/messages-fr.json ; l\'y écrire, ou noter la règle « structure »')
            elif ligne['messages'] != [propre]:
                echecs.append(f'C6 : la règle {regle} de {table} est « métier » ({ou}) et sa colonne Message donne {donne} ; y écrire {propre}')
        elif a_son_message:
            echecs.append(f'C6 : la règle {regle} de {table} a son message {propre} et est « structure » ({ou}) ; la noter « métier », ou retirer son message')
        elif raison == 'précontrôle':
            for message in ligne['messages']:
                if message == 'refus.base.structure' or message not in catalogue or message not in messages['ecrites']:
                    echecs.append(f'C6 : le précontrôle de la règle {regle} de {table} ({ou}) refuse par {message}, absente du catalogue ou du code, ou générique ; écrire le message du précontrôle, ou corriger la ligne')
        elif raison not in RAISONS_DU_MESSAGE_GENERIQUE:
            echecs.append(f'C6 : la raison « {raison} » de la règle {regle} de {table} ({ou}) n\'est ni « précontrôle » ni l\'une de RAISONS_DU_MESSAGE_GENERIQUE')
        elif ligne['messages'] != ['refus.base.structure']:
            echecs.append(f'C6 : la règle {regle} de {table} est « structure · {raison} » ({ou}) et sa colonne Message donne {donne} ; y écrire refus.base.structure')
    for (table, regle), ligne in sorted(lignes.items()):
        if (table, regle) not in existantes:
            echecs.append(f'C6 : cahier/6 (ligne {ligne["numero"]}) donne une nature à la règle {regle} de {table}, qui n\'est la règle d\'aucune table en service ; retirer la ligne')
    echecs += classement_des_cles(catalogue, lu)
    return echecs


def classement_des_cles(catalogue, lu):
    """C6 : chaque clé refus.… ou page.… du catalogue est classée une fois dans cahier/6 (voir c6_messages)."""
    echecs = []
    des_regles = {message for ligne in lu['regles'] for message in ligne['messages']}
    hors = {}
    for ligne in lu['hors_de_la_base']:
        hors.setdefault(ligne['cle'], []).append(ligne['numero'])
    for cle in sorted(k for k in catalogue if k.startswith(PREFIXES_CLASSES)):
        numeros = hors.get(cle, [])
        if cle not in des_regles and not numeros:
            echecs.append(f'C6 : la clé {cle} du catalogue n\'est classée nulle part dans cahier/6 : ni dans la colonne Message d\'une règle, ni dans « {SECTION_HORS_DE_LA_BASE} » ou « {SECTION_DU_TYPE} » ; l\'y classer')
        elif cle in des_regles and numeros:
            echecs.append(f'C6 : la clé {cle} est le message d\'une règle et a aussi sa ligne hors de la base dans cahier/6 (ligne {numeros[0]}) ; ne la classer qu\'une fois')
        elif len(numeros) > 1:
            echecs.append(f'C6 : la clé {cle} a {len(numeros)} lignes hors de la base dans cahier/6 (lignes {", ".join(map(str, numeros))}) ; n\'en garder qu\'une')
    for cle, numeros in sorted(hors.items()):
        if cle not in catalogue:
            echecs.append(f'C6 : cahier/6 (ligne {numeros[0]}) classe la clé {cle}, absente de demo/messages-fr.json ; corriger son nom, ou retirer la ligne')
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
# que seul l'accès des tests lit et remet (troisième contrôle) ; Demonstration hors de .etat, .prete, .bandeau, .compteDe (l'uuid du compte d'un nom, qui lève quand deux comptes le portent), .cleDuJeuDeDepart et .compteDuJeuDeDepart (la clé de démonstration d'un compte du jeu de départ et l'inverse : « Voir comme », le parcours guidé, S.per) et .reinitialiser (le bouton « Réinitialiser »), et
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
    (re.compile(r'(?<![\w$])Demonstration\b(?!\s*(?:\.\s*(?:etat|prete|bandeau|comptes|compteDe|cleDuJeuDeDepart|compteDuJeuDeDepart|reinitialiser)\b|\[))'), 'Demonstration'),
    (re.compile(r'(?<![\w$])GESTES\b(?!\s*\.\s*(?:definition|noms|ESPACES|declarer)\b)'), 'GESTES'),
)


# Ce qu'aucun fichier de demo/ ne fait (C7, quatrième contrôle, défaut 4 de la correction 3) : prendre une partie du
# dépôt de la base (__base) par un nom calculé, entre crochets (__base['mo' + 'teur']), qu'aucun autre motif de C7 ne
# verrait ; une partie de __base se nomme toujours en clair (__base.nom).
INTERDIT_DE_C7_PARTOUT = (re.compile(r'(?<![\w$.])__base\s*(?:\?\.\s*)?\['), '__base[')

# Ce qu'un fichier des gestes (base/gestes.js, base/gestes/*.js) ne nomme jamais (C7, second contrôle) : le moteur,
# même par __base.moteur() ; __base par un nom calculé (__base[…]) ; __base comme une valeur (un alias, une
# déstructuration, Object.values(__base)…), par où un nom calculé l'atteindrait plus loin. Un geste lit par la
# transaction (tx) dans sa cible et son action, et par ses outils (la portée de la session) dans son rejeu, qui ne
# reçoit pas la transaction ; une lecture du moteur se ferait hors de la transaction et hors de toute portée, et une
# écriture du moteur, même différée, hors de tout geste.
INTERDITS_DE_C7_AUX_GESTES = (
    (re.compile(r'(?<![\w$])moteur\b'), 'moteur'),
    INTERDIT_DE_C7_PARTOUT,
    (re.compile(r'(?<![\w$.])__base\b(?!\s*(?:\.\s*[A-Za-z_$]|\?\.\s*[A-Za-z_$]|\[|\?\.\s*\[))'), '__base comme une valeur'),
)


def c7_lectures_directes(c):
    """Aucun écran ne lit la base sans portée : les app-*.js ne nomment rien de INTERDITS_DE_C7 ni de
    INTERDITS_DE_C7_AUX_ECRANS ; demonstration.js ne nomme rien de INTERDITS_DE_C7 hors de Demonstration.comptes et de
    __piliqi.lire, ses deux seules lectures directes permises ; aucun fichier des gestes ne nomme rien de
    INTERDITS_DE_C7_AUX_GESTES ; aucun autre fichier de demo/ (base/, fictif/, demonstration.js) ne prend une partie de
    __base par un nom calculé (INTERDIT_DE_C7_PARTOUT)."""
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
    motif, nom = INTERDIT_DE_C7_PARTOUT
    for chemin in sorted(c['demo'].rglob('*.js')):
        if chemin in fichiers_des_gestes or (chemin.parent == c['demo'] and chemin.name.startswith('app-')):
            continue
        propre = sans_commentaires_ni_chaines(lire(chemin))
        nom_court = chemin.relative_to(c['demo']).as_posix()
        for trouve in motif.finditer(propre):
            echecs.append(f'C7 : {nom_court}:{numero_de_ligne(propre, trouve.start())} nomme « {nom} » : une partie de __base se nomme en clair (__base.nom), jamais par un nom calculé, qu\'aucun contrôle ne verrait')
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

# Un gestionnaire posé en attribut d'une balise d'un gabarit HTML (onsubmit="…", onclick='…', onsubmit=return…,
# ONCLICK="…") : il échappe à ecouter, donc à toute marque ; seuls les écouteurs de ecouter(cible, événement,
# gestionnaire marqué) sont permis (M4 de la revue). La balise : « < », son nom, puis un blanc, « / » ou « > » (une
# comparaison « i<n) » n'en est pas une) ; ses attributs vont jusqu'au « > » qui la ferme, une expression ${…} du gabarit
# comprise, même quand elle contient un « > » (m3 de la revue) ; l'attribut on… a sa valeur entre guillemets ou sans
# guillemets, en minuscules ou en majuscules, comme HTML les accepte. Avant lui : un blanc, « / » (<svg/onload=…>) ou une
# valeur entre guillemets qui vient de se fermer (title="x"onclick=…), que HTML lit comme deux attributs (défaut 6 de la
# relecture de la correction 4) ; « on…= » dans une valeur (data-y="onglet=1") n'est pas un attribut.
ECOUTEUR_EN_LIGNE = re.compile(
    r'<[a-z][a-z0-9-]*(?=[\s/>])'
    r'(?:[^<>`$]|\$(?!\{)|\$\{(?:[^{}]|\{[^{}]*\})*\})*?'
    r'(?:\s|/|=\s*"[^"]*"|=\s*\'[^\']*\')(on[a-z]{3,})\s*=\s*(?:["\']|[^\s"\'=<>`]+)',
    re.IGNORECASE)


def sans_commentaires(texte):
    """Le même texte, de même longueur et mêmes sauts de ligne, avec chaque commentaire (/* … */ et // …) à blanc ; les
    chaînes et les gabarits restent, pour y lire les balises HTML."""
    def blanchir(trouve):
        return ''.join(c if c == '\n' else ' ' for c in trouve.group(0))
    return re.sub(r'/\*.*?\*/|(?<![:\w])//[^\n]*', blanchir, texte, flags=re.DOTALL)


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
        brut = sans_commentaires(lire(chemin))
        for trouve in ECOUTEUR_EN_LIGNE.finditer(brut):
            echecs.append(f'C9 : {chemin.name}:{numero_de_ligne(brut, trouve.start(1))} pose un gestionnaire en attribut {trouve.group(1)}= dans un gabarit HTML ; le brancher par ecouter(cible, evenement, gestionnaire marqué)')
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
    if len(plan) != LECTURES_PERMISES_DE_LA_REGLE:
        echecs.append(f'C10 : la table des lectures permises du plan (1.7) a {len(plan)} lignes ; la règle isolation-et-lectures.md en a {LECTURES_PERMISES_DE_LA_REGLE} (LECTURES_PERMISES_DE_LA_REGLE) : une ligne par entrée feuille de la règle')
    regle = entrees_de_la_regle(c)
    if regle is None:
        echecs.append('C10 : la section « Seules lectures permises » est introuvable dans .claude/rules/isolation-et-lectures.md')
    elif regle != LECTURES_PERMISES_DE_LA_REGLE:
        echecs.append(f'C10 : la règle isolation-et-lectures.md a maintenant {regle} entrées feuilles de lectures permises (verifier.py en attend {LECTURES_PERMISES_DE_LA_REGLE}) ; reporter l\'entrée dans la table du plan (1.7) et dans une fonction LP, puis mettre LECTURES_PERMISES_DE_LA_REGLE à jour')
    return echecs


def _sans_echappements(texte):
    """Le texte d'une chaîne JavaScript sans ses échappements (\\' → ', \\\\ → \\)."""
    return re.sub(r'\\(.)', r'\1', texte)


def _motif_d_un_gabarit(gabarit):
    """Le motif des noms que compose un gabarit JavaScript `…${x}…` : chaque ${…} vaut un texte non vide."""
    return re.compile('.+'.join(re.escape(_sans_echappements(morceau)) for morceau in re.split(r'\$\{[^}]*\}', gabarit)), re.S)


def tables_de_la_structure(donnees):
    """Les tables de SCHEMA (introspection) comme generer_schema les lit : nom, niveau, colonnes et clés."""
    return {nom: types.SimpleNamespace(nom=nom, niveau=table['niveau'], colonnes=set(table['colonnes']), cles=table['cles'])
            for nom, table in donnees['structure'].items()}


def cles_eprouvees(donnees):
    """Les clés des tables en service qu'éprouve cles-de-la-societe.test.js : (table, clé, nom de son test)."""
    tables = tables_de_la_structure(donnees)
    eprouvees = []
    for nom in donnees['tables_en_service']:
        for cle in tables[nom].cles:
            portee = generer_schema.portee_de_la_cle(tables[nom], cle, tables[cle['table']])
            if portee is not None:
                eprouvees.append((nom, cle['nom'], TITRE_D_UNE_CLE[portee].format(table=nom, cle=cle['nom'])))
    return eprouvees


def _gabarit_qui_nomme(gabarit):
    """Vrai si le gabarit écrit au moins une lettre hors de ses ${…} : un gabarit qui n'écrit que de la ponctuation
    (« ${type} : ${attendu} ») compose n'importe quel nom et n'en désigne aucun."""
    return re.search(r'[^\W\d_]', re.sub(r'\$\{[^}]*\}', '', gabarit)) is not None


def noms_des_tests(c, donnees):
    """Les noms des tests de tests/base/, par fichier : { 'noms': noms exacts, 'motifs': motifs des gabarits }, et les
    échecs des gabarits que cahier/6 suppose et qui ne sont plus dans leur fichier. regles.test.js et
    cles-de-la-societe.test.js n'ont que des noms exacts, recomposés depuis les cas et depuis les clés ; dans
    gestes.test.js, le gabarit « scénario : ${nom} » ne vaut pas motif : il compose « scénario : <nom> » pour chaque
    nom de SCENARIOS, écrit (nom exact) ou composé par un gabarit (motif). Un gabarit qui n'écrit aucune lettre hors de
    ses ${…} ne vaut pas motif non plus."""
    textes = {chemin.name: lire(chemin) for chemin in sorted((c['maquette'] / 'tests' / 'base').glob('*.test.js'))}
    echecs = []
    noms = {}
    scenarios_recomposes = GABARIT_DES_SCENARIOS.strip('`')
    for fichier, texte in textes.items():
        ecrits = [''.join(groupes) for groupes in TITRE_ECRIT.findall(texte)]
        noms[fichier] = {'noms': {_sans_echappements(nom) for nom in ecrits if '${' not in nom},
                         'motifs': [_motif_d_un_gabarit(nom) for nom in ecrits
                                    if '${' in nom and _gabarit_qui_nomme(nom) and not (fichier == 'gestes.test.js' and nom == scenarios_recomposes)]}

    def gabarit(fichier, attendu):
        if attendu not in textes.get(fichier, ''):
            echecs.append(f'C11 : le gabarit {attendu} n\'est plus dans tests/base/{fichier}, et cahier/6 cite les tests qu\'il compose ; le remettre, ou changer verifier.py avec lui')

    for attendu, _ in (*GABARITS_DE_REGLES.values(), GABARIT_SANS_REFUS):
        gabarit('regles.test.js', attendu)
    regles = {'noms': {nom for nom in noms.get('regles.test.js', {'noms': set()})['noms']}, 'motifs': []}
    for table in donnees['tables_en_service']:
        for regle, cas in (donnees['cas'].get(table) or {}).items():
            for sorte, (_, modele) in GABARITS_DE_REGLES.items():
                regles['noms'] |= {modele.format(table=table, regle=regle, titre=titre) for titre in cas[sorte]}
            if cas['sans_refus'] is not None:
                regles['noms'].add(GABARIT_SANS_REFUS[1].format(table=table, regle=regle, titre=cas['sans_refus']))
    noms['regles.test.js'] = regles
    gabarit(FICHIER_DES_CLES, GABARIT_DES_CLES)
    noms[FICHIER_DES_CLES] = {'noms': noms.get(FICHIER_DES_CLES, {'noms': set()})['noms'] | {titre for _, _, titre in cles_eprouvees(donnees)}, 'motifs': []}
    gabarit('gestes.test.js', GABARIT_DES_SCENARIOS)
    bloc = re.search(r'^const SCENARIOS = \[\n(.*?)^\];', textes.get('gestes.test.js', ''), re.M | re.S)
    if bloc is not None:
        scenarios = re.findall(r"^\s*\[\s*(?:'((?:[^'\\\n]|\\.)*)'|`((?:[^`\\]|\\.)*)`)\s*,", bloc.group(1), re.M)
        scenarios += re.findall(r"^\s+()`((?:[^`\\]|\\.)*\$\{(?:[^`\\]|\\.)*)`\s*,", bloc.group(1), re.M)
        for ecrit, compose in scenarios:
            if compose:
                noms['gestes.test.js']['motifs'].append(_motif_d_un_gabarit('scénario : ' + compose))
            else:
                noms['gestes.test.js']['noms'].add('scénario : ' + _sans_echappements(ecrit))
    return noms, echecs


def c11_correspondance(c):
    """cahier/6 (plan, 1.19) a ses sections, et une ligne par règle d'une table en service ; chacune de ses lignes est
    lisible et nomme, une seule fois, une règle de SCHEMA d'une table en service, avec sa sorte, dans la section de la
    partie de sa table ; chaque règle que nomme la section « Ce que les règles disent que la base refuse » est dans
    SCHEMA. Chaque test cité (« `fichier.test.js` · « nom » ») existe sous ce nom (noms_des_tests) ; chaque clé
    qu'éprouve cles-de-la-societe.test.js cite son test sur la ligne de sa règle ; chaque ligne des sections des clés
    qu'aucune règle ne tient est lisible. Le sens « phrase des règles → ligne de cahier/6 » attend des règles à jour sur
    la branche (NOTES)."""
    lu = lire_la_correspondance(c)
    if lu is None:
        return [f'C11 : cahier/{CORRESPONDANCE} n\'existe pas ; l\'écrire (plan, 1.19), une ligne par règle de chaque table en service']
    echecs = []
    donnees = introspection(c)
    for numero, raison in lu['illisibles']:
        echecs.append(f'C11 : la ligne {numero} de cahier/6 est illisible : {raison}')
    for titre in SECTIONS_DE_LA_CORRESPONDANCE:
        if titre not in lu['sections']:
            echecs.append(f'C11 : cahier/6 n\'a pas de section « {titre} » (plan, 1.19) ; l\'écrire')
    voulues = {(table, regle): sorte for table, regle, sorte in regles_en_service(donnees)}
    toutes = {(table, regle): sorte for table, definition in donnees['regles'].items() for cle, sorte in SORTES_DE_LA_CORRESPONDANCE.items() for regle in definition[cle]}
    vues = {}
    for ligne in lu['regles']:
        table, regle, numero = ligne['table'], ligne['regle'], ligne['numero']
        if (table, regle) in vues:
            echecs.append(f'C11 : la règle {regle} de {table} a deux lignes dans cahier/6 (lignes {vues[(table, regle)]} et {numero}) ; n\'en garder qu\'une')
            continue
        vues[(table, regle)] = numero
        if (table, regle) not in toutes:
            echecs.append(f'C11 : cahier/6 (ligne {numero}) nomme la règle {regle} de {table}, absente de SCHEMA ; corriger son nom, ou retirer la ligne')
        elif (table, regle) not in voulues:
            echecs.append(f'C11 : cahier/6 (ligne {numero}) a une ligne pour la règle {regle} de {table}, table qui n\'est pas en service ; retirer la ligne, ou mettre la table en service')
        else:
            if ligne['sorte'] != toutes[(table, regle)]:
                echecs.append(f'C11 : la règle {regle} de {table} est « {toutes[(table, regle)]} » dans SCHEMA et « {ligne["sorte"]} » dans cahier/6 (ligne {numero}) ; corriger sa nature')
            if ligne['partie'] != donnees['parties'][table]:
                echecs.append(f'C11 : la règle {regle} de {table} est dans la section de la partie {ligne["partie"]} de cahier/6 (ligne {numero}), et sa table dans la partie {donnees["parties"][table]} de cahier/2 ; l\'y déplacer')
    for table, regle in sorted(set(voulues) - set(vues)):
        echecs.append(f'C11 : la règle {regle} de {table} n\'a pas de ligne dans cahier/6 ; l\'y écrire, dans la section de la partie {donnees["parties"][table]}')
    for ligne in lu['phrases']:
        for table, regle in ligne['regles']:
            if (table, regle) not in toutes:
                echecs.append(f'C11 : la phrase de {ligne["fichier"]} (cahier/6, ligne {ligne["numero"]}) nomme la règle {regle} de {table}, absente de SCHEMA ; corriger son nom, ou écrire la règle dans cahier/2')
    noms, gabarits = noms_des_tests(c, donnees)
    echecs += gabarits
    for citation in lu['citations']:
        connus = noms.get(citation['fichier'])
        if connus is None:
            echecs.append(f'C11 : cahier/6 (ligne {citation["numero"]}) cite {citation["fichier"]}, qui n\'est pas un fichier de tests/base/ ; corriger son nom')
        elif citation['nom'] not in connus['noms'] and not any(motif.fullmatch(citation['nom']) for motif in connus['motifs']):
            echecs.append(f'C11 : cahier/6 (ligne {citation["numero"]}) cite le test « {citation["nom"]} » de {citation["fichier"]}, qui n\'existe pas ; écrire son nom tel que node --test l\'écrit')
    lignes = {(ligne['table'], ligne['regle']): ligne for ligne in lu['regles']}
    for table, cle, titre in cles_eprouvees(donnees):
        ligne = lignes.get((table, cle))
        if ligne is not None and f'`{FICHIER_DES_CLES}` · « {titre} »' not in ligne['tests']:
            echecs.append(f'C11 : la clé {cle} de {table} est éprouvée par {FICHIER_DES_CLES} ; sa ligne de cahier/6 (ligne {ligne["numero"]}) ne cite pas « {titre} » ; l\'y citer')
    NOTES.append('C11 : le sens « phrase des règles → ligne de cahier/6 » (plan, 1.16) attend que la branche porte les règles de l\'éditeur à jour (.claude/rules/ de la branche date d\'avant leur réécriture) ; cahier/6 cite chaque phrase mot pour mot depuis ces règles.')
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
                elif not cas_de_la_regle['refusees'] and cas_de_la_regle['sans_refus'] is None:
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
    fichiers = generer_schema.lire_dossier(c['cahier'] / '2-base-de-donnees')
    for table, lignes in sorted(lignes_de_la_page.items()):
        attendues = generer_schema.lignes_du_referentiel(fichiers, table)
        if json.dumps(attendues, sort_keys=True, ensure_ascii=False) != json.dumps(lignes, sort_keys=True, ensure_ascii=False):
            echecs.append(f'C14 : les lignes de {table} dans base/referentiels.js ne sont pas la liste « - Lignes : » du fichier {table}.md de cahier/2-base-de-donnees ; relire les deux (la liste du fichier de la table fait foi)')
    return echecs


def c15_taille(html):
    taille = len(html.encode('utf-8'))
    if taille > PLAFOND_DE_LA_PAGE:
        return [f'C15 : la page pèse {taille} octets, plus de {PLAFOND_DE_LA_PAGE} (8 Mo : la moitié du plafond d\'un artifact, pour la place des modules suivants) ; alléger les données fictives ou le code']
    return []


def c16_cahier_des_tests(c):
    """C16 : le registre et les entrées de cahier/7-tests-de-piliqi/ contre les règles de l'éditeur et cahier/6
    (0-lire-ce-cahier.md, « Le contrôle C16 ») ; les fichiers des modules pas encore écrits vont dans NOTES."""
    echecs, notes = registre_cahier7.controler(c['regles'], c['claude'], c['cahier'])
    NOTES.extend(notes)
    return echecs


# ---------------------------------------------------------------------------------------------------------------------
# C17 : la reprise du code existant (cahier/8-reprise-du-code-existant/, décision de l'éditeur du 08/12/2026).
# ---------------------------------------------------------------------------------------------------------------------

REPRISE = '8-reprise-du-code-existant'
INDEX_DE_LA_REPRISE = '0-index.md'
LISTE_FIGEE = '0-liste-de-reference.txt'
ENTETE_DE_LA_LISTE_FIGEE = '# Commit du code : '
HORS_DE_LA_REPRISE = ('maquette-et-cahier/', '.claude/', 'notes/')
FICHIERS_HORS_DE_LA_REPRISE = ('CLAUDE.md',)
LIGNE_DE_LA_REPRISE = re.compile(r'^\| `([^`]+)` \| ')
# Tant que le code n'a pas commencé, C17 compare aussi la liste figée à « git ls-files » : une différence dit qu'un
# fichier du code a changé sans que cahier/8 le suive. Le premier lot du code (L01, cahier/5) passe cette constante à
# True : la comparaison s'arrête, et chaque lot coche dans cahier/8 les fichiers qu'il a traités.
LE_CODE_A_COMMENCE = False


def lire_la_liste_figee(dossier):
    """La liste de référence de cahier/8, figée dans cahier/8-reprise-du-code-existant/0-liste-de-reference.txt : un
    chemin par ligne, trié, sans doublon, sous un en-tête de lignes en « # » dont l'une dit le commit du code d'où la
    liste vient. Rend (liste ou None si le fichier est absent ou vide, échecs)."""
    chemin = pathlib.Path(dossier) / LISTE_FIGEE
    if not chemin.is_file():
        return None, [f'C17 : la liste de référence figée cahier/{REPRISE}/{LISTE_FIGEE} est absente ; elle tient les chemins du code existant, triés, un par ligne, sous un en-tête qui dit le commit du code']
    entete = []
    liste = []
    echecs = []
    for numero, ligne in enumerate(lire(chemin).splitlines(), 1):
        if not ligne.strip():
            continue
        if ligne.startswith('#'):
            entete.append(ligne)
            continue
        if ligne != ligne.strip():
            echecs.append(f'C17 : {LISTE_FIGEE}, ligne {numero} : le chemin « {ligne} » a des espaces en tête ou en queue')
        liste.append(ligne.strip())
    if not any(ligne.startswith(ENTETE_DE_LA_LISTE_FIGEE) and len(ligne) > len(ENTETE_DE_LA_LISTE_FIGEE) for ligne in entete):
        echecs.append(f'C17 : {LISTE_FIGEE} : l\'en-tête ne dit pas le commit du code d\'où la liste vient (une ligne « {ENTETE_DE_LA_LISTE_FIGEE}… »)')
    if not liste:
        echecs.append(f'C17 : {LISTE_FIGEE} ne contient aucun chemin')
        return None, echecs
    if liste != sorted(set(liste)):
        doublons = sorted({f for f in liste if liste.count(f) > 1})
        echecs.append(f'C17 : {LISTE_FIGEE} n\'est pas triée, ou nomme deux fois un même chemin' + (f' ({", ".join(doublons)})' if doublons else ''))
    return liste, echecs


def fichiers_du_depot(depot):
    """Les fichiers que git suit à la racine du dépôt, hors maquette-et-cahier/, .claude/, notes/ et CLAUDE.md, triés.
    Git absent ou dossier hors d'un dépôt : RuntimeError, que verifier() rend en échec."""
    try:
        sortie = subprocess.run(['git', '-C', str(depot), 'ls-files', '-z'], capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError) as erreur:
        raise RuntimeError(f'C17 : la comparaison de la liste figée de cahier/{REPRISE}/ au dépôt se lit par « git ls-files » à la racine du dépôt ({depot}), qui a échoué : {erreur}') from erreur
    return sorted(f for f in sortie.decode('utf-8').split('\0')
                  if f and not f.startswith(HORS_DE_LA_REPRISE) and f not in FICHIERS_HORS_DE_LA_REPRISE)


def lignes_de_la_reprise(dossier):
    """Chaque fichier cité en première colonne d'un tableau de cahier/8 (hors 0-index.md) : {fichier: [« partie.md, ligne N »]}."""
    cites = {}
    for partie in sorted(pathlib.Path(dossier).glob('*.md')):
        if partie.name == INDEX_DE_LA_REPRISE:
            continue
        for numero, ligne in enumerate(lire(partie).splitlines(), 1):
            trouve = LIGNE_DE_LA_REPRISE.match(ligne)
            if trouve:
                cites.setdefault(trouve.group(1), []).append(f'{partie.name}, ligne {numero}')
    return cites


def controler_la_reprise(liste, dossier):
    """C17, première partie, sur la liste figée et un dossier de cahier/8 : chaque chemin de la liste y a exactement
    une ligne, et chaque chemin cité est dans la liste."""
    dossier = pathlib.Path(dossier)
    if not dossier.is_dir():
        return [f'C17 : cahier/{REPRISE}/ absent ; chaque fichier du code existant y a sa ligne (décision de l\'éditeur du 08/12/2026)']
    cites = lignes_de_la_reprise(dossier)
    reference = set(liste)
    echecs = []
    for fichier in liste:
        lieux = cites.get(fichier, [])
        if not lieux:
            echecs.append(f'C17 : `{fichier}` absent de cahier/{REPRISE}/ ; lui écrire sa ligne (sort, lot, ce qui change) dans la partie de son dossier')
        elif len(lieux) > 1:
            echecs.append(f'C17 : `{fichier}` cité {len(lieux)} fois dans cahier/{REPRISE}/ ({" ; ".join(lieux)}) ; une seule ligne par fichier')
    for fichier, lieux in sorted(cites.items()):
        if fichier not in reference:
            echecs.append(f'C17 : `{fichier}`, cité dans cahier/{REPRISE}/ ({" ; ".join(lieux)}), n\'est pas dans la liste figée {LISTE_FIGEE} ; corriger son chemin ou retirer sa ligne')
    return echecs


def comparer_au_depot(liste, du_depot):
    """C17, seconde partie, tant que le code n'a pas commencé : la liste figée et les fichiers du dépôt sont les mêmes."""
    echecs = []
    dans_le_depot = set(du_depot)
    figee = set(liste)
    conseil = f'un fichier du code a changé sans que cahier/{REPRISE}/ le suive ; si le code a commencé (L01), passer LE_CODE_A_COMMENCE à True dans outils/verifier.py'
    for fichier in sorted(figee - dans_le_depot):
        echecs.append(f'C17 : `{fichier}`, dans la liste figée, n\'est plus un fichier du dépôt ; {conseil}')
    for fichier in sorted(dans_le_depot - figee):
        echecs.append(f'C17 : `{fichier}`, fichier du dépôt, n\'est pas dans la liste figée ; {conseil}')
    return echecs


def c17_reprise_du_code_existant(c):
    """C17 : chaque chemin de la liste de référence figée (cahier/8-reprise-du-code-existant/0-liste-de-reference.txt)
    a exactement une ligne dans cahier/8, et chaque chemin cité par cahier/8 est dans la liste ; tant que le code n'a
    pas commencé (LE_CODE_A_COMMENCE), la liste est aussi celle de « git ls-files » (0-index.md, « Méthode »)."""
    dossier = c['cahier'] / REPRISE
    if not dossier.is_dir():
        return controler_la_reprise([], dossier)
    liste, echecs = lire_la_liste_figee(dossier)
    if liste is None:
        return echecs
    echecs += controler_la_reprise(liste, dossier)
    if LE_CODE_A_COMMENCE:
        NOTES.append(f'C17 : le code a commencé : la liste figée n\'est plus comparée à « git ls-files » ; chaque lot coche dans cahier/{REPRISE}/ les fichiers qu\'il a traités')
    else:
        echecs += comparer_au_depot(liste, fichiers_du_depot(c['depot']))
    return echecs


# ---------------------------------------------------------------------------------------------------------------------
# C18 : les tests du PILIQI existant (tests/ à la racine du dépôt) et leur état des lieux,
# cahier/7-tests-de-piliqi/tests-existants/ (0-index.md de ce dossier).
# ---------------------------------------------------------------------------------------------------------------------

TESTS_EXISTANTS = 'tests-existants'
INDEX_DES_TESTS_EXISTANTS = '0-index.md'
SORTS_DES_TESTS_EXISTANTS = ('garder', 'adapter', 'remplacer', 'retirer')
MODULE_DES_TESTS_GENERAUX = 'tests généraux'
DOSSIERS_DES_SUITES = ('Unit', 'Feature', 'Browser')
SUFFIXE_DES_TESTS = 'Test.php'
JETONS_PHP = re.compile(
    r'(?P<heredoc><<<[ \t]*(?P<q>[\'"]?)(?P<id>[A-Za-z_]\w*)(?P=q)\r?\n(?:.*?\n)??[ \t]*(?P=id)(?!\w))'
    r'|(?P<bloc>/\*.*?\*/)'
    r'|(?P<ligne>(?://|#(?!\[))[^\n]*)'
    r'|(?P<simple>\'(?:[^\'\\]|\\.)*\')'
    r'|(?P<double>"(?:[^"\\]|\\.)*")'
    r'|(?P<gabarit>`(?:[^`\\]|\\.)*`)',
    re.S,
)
CLASSE_PHP = re.compile(r'(?<![\w$>:\\])((?:(?:abstract|final|readonly)\s+)*)(class|trait|interface|enum)\s+([A-Za-z_]\w*)([^{;]*)\{')
FONCTION_PHP = re.compile(r'(?<![\w$>:\\])function\s*&?\s*([A-Za-z_]\w*)\s*\(')
APPEL_PEST = re.compile(r'(?<![\w$>:\\])(test|it)\s*\(')
NAMESPACE_PHP = re.compile(r'^\s*namespace\s+([\w\\]+)\s*;', re.M)
IMPORT_PHP = re.compile(r'^\s*use\s+([\w\\]+)(?:\s+as\s+(\w+))?\s*;', re.M)
CHAMP_D_UNE_ENTREE_EXISTANTE = re.compile(r'^- \*\*([^*]+)\*\*\s*:?\s*(.*)$')
TITRE_D_UN_TEST_EXISTANT = re.compile(r'^## (?:`(?P<methode>[^`]+)`|« (?P<pest>.+) »)\s*$')
CHAMP_DES_TESTS_REPRIS = 'Tests existants repris'
CITATION_D_UN_TEST_EXISTANT = re.compile(r'^  - `(?P<fichier>tests/[^`]+)` · (?:`(?P<methode>[^`]+)`|« (?P<pest>.+) »)\s*$')


def masquer_php(source):
    """Le texte PHP où les commentaires et le contenu des chaînes sont mis à blanc (longueur et sauts de ligne gardés) :
    les accolades, les parenthèses et les mots qui restent sont ceux du code."""
    morceaux = []
    position = 0
    for m in JETONS_PHP.finditer(source):
        morceaux.append(source[position:m.start()])
        texte = m.group(0)
        if m.group('bloc') is not None or m.group('ligne') is not None or m.group('heredoc') is not None:
            morceaux.append(re.sub(r'[^\n]', ' ', texte))
        else:
            morceaux.append(texte[0] + re.sub(r'[^\n]', ' ', texte[1:-1]) + texte[-1])
        position = m.end()
    morceaux.append(source[position:])
    return ''.join(morceaux)


def accolades_php(masque):
    """(positions, profondeurs après chacune, accolade fermante de chaque ouvrante)."""
    positions, apres, fermantes, pile = [], [], {}, []
    profondeur = 0
    for m in re.finditer(r'[{}]', masque):
        if m.group(0) == '{':
            profondeur += 1
            pile.append(m.start())
        else:
            profondeur -= 1
            if pile:
                fermantes[pile.pop()] = m.start()
        positions.append(m.start())
        apres.append(profondeur)
    return positions, apres, fermantes


def profondeur_php(accolades, position):
    import bisect
    positions, apres, _ = accolades
    i = bisect.bisect_left(positions, position) - 1
    return apres[i] if i >= 0 else 0


def fermante_php(masque, ouvrante):
    """La parenthèse (ou le crochet, l'accolade) qui ferme celle d'`ouvrante`, None si le texte s'arrête avant."""
    paires = {'(': ')', '[': ']', '{': '}'}
    pile = []
    for i in range(ouvrante, len(masque)):
        car = masque[i]
        if car in paires:
            pile.append(paires[car])
        elif car in ')]}':
            if not pile or pile[-1] != car:
                return None
            pile.pop()
            if not pile:
                return i
    return None


def chaine_php(source, position):
    """La chaîne littérale qui commence à `position` (après des blancs), sans interpolation : sa valeur, ou None."""
    m = re.compile(r'\s*(\'(?:[^\'\\]|\\.)*\'|"(?:[^"\\$]|\\.)*")\s*[,)]').match(source, position)
    if not m:
        return None
    brut = m.group(1)
    if brut[0] == "'":
        return brut[1:-1].replace("\\'", "'").replace('\\\\', '\\')
    return brut[1:-1].replace('\\"', '"').replace('\\$', '$').replace('\\\\', '\\')


def structure_php(source):
    """Le nom de l'espace, les imports, les classes (nom, sorte, abstraite, parent, méthodes) et les tests Pest de
    premier niveau d'un fichier PHP de tests/."""
    masque = masquer_php(source)
    acc = accolades_php(masque)
    espace = NAMESPACE_PHP.search(masque)
    fichier = {'namespace': espace.group(1) if espace else '', 'imports': {}, 'classes': [], 'pest': []}
    for m in IMPORT_PHP.finditer(masque):
        if profondeur_php(acc, m.start()) == 0:
            complet = m.group(1).lstrip('\\')
            fichier['imports'][m.group(2) or complet.split('\\')[-1]] = complet
    occupees = []
    for m in CLASSE_PHP.finditer(masque):
        if re.search(r'new\s*$', masque[max(0, m.start() - 10):m.start()]):
            continue
        ouvrante = m.end() - 1
        fermante = acc[2].get(ouvrante)
        if fermante is None:
            continue
        parent = re.search(r'\bextends\s+([\w\\]+)', m.group(4))
        classe = {'nom': m.group(3), 'sorte': m.group(2), 'abstraite': 'abstract' in m.group(1).split(),
                  'parent': parent.group(1) if parent else None, 'methodes': []}
        niveau = profondeur_php(acc, ouvrante + 1)
        for f in FONCTION_PHP.finditer(masque, ouvrante + 1, fermante):
            if profondeur_php(acc, f.start()) != niveau:
                continue
            borne = max(masque.rfind(';', ouvrante, f.start()), masque.rfind('}', ouvrante, f.start()), masque.rfind('{', ouvrante, f.start()))
            entete_masque = masque[borne + 1:f.start()]
            entete = source[borne + 1:f.start()]
            par = masque.index('(', f.end() - 1)
            fin_par = fermante_php(masque, par)
            k = fin_par + 1 if fin_par is not None else len(masque)
            while k < len(masque) and masque[k] not in '{;':
                k += 1
            classe['methodes'].append({
                'nom': f.group(1),
                'ligne': source.count('\n', 0, f.start()) + 1,
                'modificateurs': re.findall(r'\b(public|protected|private|static|abstract)\b', entete_masque),
                'attribut_test': re.search(r'#\[\s*(?:[\w\\]*\\)?Test\s*[\](]', entete) is not None,
                'corps': k < len(masque) and masque[k] == '{',
            })
        fichier['classes'].append(classe)
        occupees.append((m.start(), fermante))
    for m in APPEL_PEST.finditer(masque):
        if profondeur_php(acc, m.start()) != 0 or any(a <= m.start() <= b for a, b in occupees):
            continue
        avant = masque[max(0, m.start() - 400):m.start()].rstrip()
        if avant and avant[-1] not in ';{}' and not avant.endswith('<?php'):
            continue
        fichier['pest'].append({'nom': chaine_php(source, masque.index('(', m.start()) + 1), 'ligne': source.count('\n', 0, m.start()) + 1})
    return fichier


def nom_complet_php(nom, fichier):
    nom = nom.lstrip('\\')
    premier = nom.split('\\')[0]
    if premier in fichier['imports']:
        return fichier['imports'][premier] + nom[len(premier):]
    return (fichier['namespace'] + '\\' + nom).lstrip('\\') if fichier['namespace'] else nom


def tests_existants(dossier_tests):
    """Chaque test que lance la suite de PILIQI, comme phpunit.xml la lance : dans tests/Unit, tests/Feature et
    tests/Browser, les fichiers en Test.php ; PHPUnit : chaque méthode publique, non statique, avec un corps, d'une
    classe non abstraite qui hérite de TestCase, dont le nom commence par test (ou marquée #[Test]) ; Pest : chaque
    appel test( ou it( de premier niveau. Rend (tests, problèmes) : chaque test est (fichier depuis la racine du dépôt,
    nom, ligne, sorte), un problème est un test Pest sans nom littéral."""
    dossier_tests = pathlib.Path(dossier_tests)
    structures = {}
    classes = {}
    for chemin in sorted(dossier_tests.rglob('*.php')):
        relatif = 'tests/' + chemin.relative_to(dossier_tests).as_posix()
        structure = structure_php(chemin.read_text(encoding='utf-8'))
        structures[relatif] = structure
        for classe in structure['classes']:
            classes[nom_complet_php(classe['nom'], structure)] = (classe, structure)

    def herite_de_testcase(classe, structure, vus=()):
        parent = classe['parent']
        if not parent:
            return False
        complet = nom_complet_php(parent, structure)
        if complet in classes and complet not in vus:
            return herite_de_testcase(*classes[complet], vus + (complet,))
        return complet.split('\\')[-1] == 'TestCase'

    tests = []
    problemes = []
    for relatif, structure in structures.items():
        morceaux = relatif.split('/')
        if len(morceaux) < 3 or morceaux[1] not in DOSSIERS_DES_SUITES or not relatif.endswith(SUFFIXE_DES_TESTS):
            continue
        for classe in structure['classes']:
            if classe['sorte'] != 'class' or classe['abstraite'] or not herite_de_testcase(classe, structure):
                continue
            for methode in classe['methodes']:
                mods = methode['modificateurs']
                if not methode['corps'] or 'static' in mods or 'private' in mods or 'protected' in mods or 'abstract' in mods:
                    continue
                if methode['nom'].startswith('test') or methode['attribut_test']:
                    tests.append((relatif, methode['nom'], methode['ligne'], 'phpunit'))
        for appel in structure['pest']:
            if appel['nom'] is None:
                problemes.append(f'C18 : {relatif}, ligne {appel["ligne"]} : un test Pest sans nom littéral ; l\'état des lieux ne peut pas le désigner')
                continue
            tests.append((relatif, appel['nom'], appel['ligne'], 'pest'))
    return tests, problemes


def chemin_miroir(relatif):
    """tests/Feature/Achats/XTest.php → Feature/Achats/XTest.md ; un fichier qui n'est pas du PHP garde son extension
    et prend .md (tests/Fixtures/a.json → Fixtures/a.json.md)."""
    sans_tests = relatif[len('tests/'):]
    return sans_tests[:-len('.php')] + '.md' if sans_tests.endswith('.php') else sans_tests + '.md'


def lire_un_etat_des_lieux(chemin):
    """Les entrées d'un fichier de tests-existants/ : son titre, son « Sort du fichier », et chaque titre « ## » (une
    méthode `nom`, un test Pest « description ») avec ses champs ; le contenu des blocs ~~~~~ (les assertions) n'est
    jamais lu comme un titre ni un champ."""
    titre = None
    fichier = {}
    entrees = []
    entree = None
    dans_un_bloc = False
    with open(chemin, encoding='utf-8') as lignes:
        for numero, ligne in enumerate(lignes, start=1):
            ligne = ligne.rstrip('\n')
            if ligne.startswith('~~~~~'):
                dans_un_bloc = not dans_un_bloc
                continue
            if dans_un_bloc:
                continue
            if titre is None and ligne.startswith('# '):
                m = re.match(r'^# `(tests/[^`]+)`\s*$', ligne)
                titre = m.group(1) if m else ''
                continue
            m = TITRE_D_UN_TEST_EXISTANT.match(ligne)
            if m:
                entree = {'nom': m.group('methode') if m.group('methode') is not None else m.group('pest'), 'pest': m.group('pest') is not None, 'ligne': numero, 'champs': {}}
                entrees.append(entree)
                continue
            if ligne.startswith('#'):
                entree = None
                continue
            m = CHAMP_D_UNE_ENTREE_EXISTANTE.match(ligne)
            if m:
                (entree['champs'] if entree is not None else fichier).setdefault(m.group(1).strip(), m.group(2).strip())
    return titre, fichier, entrees


def cles_d_un_fichier_du_cahier(chemin):
    if not chemin.exists():
        return None
    return {m.group(1) for m in (registre_cahier7.ENTREE.match(l) for l in chemin.read_text(encoding='utf-8').split('\n')) if m}


def citations_des_tests_repris(chemin):
    """Les citations du champ « Tests existants repris » des entrées d'un fichier de cahier/7 écrit : une sous-puce
    par test existant que l'entrée reprend, sur une seule ligne, « - `tests/X.php` · `méthode` » pour une méthode
    PHPUnit, « - `tests/X.php` · « description » » pour un test Pest. Rend [(clé de l'entrée, numéro de ligne, fichier
    de tests/, nom, pest)] ; une sous-puce qui n'a pas cette forme rend (clé, numéro, None, texte de la ligne, False)."""
    citations = []
    entree = None
    dans_le_champ = False
    for numero, ligne in enumerate(chemin.read_text(encoding='utf-8').split('\n'), start=1):
        m = registre_cahier7.ENTREE.match(ligne)
        if m:
            entree, dans_le_champ = m.group(1), False
            continue
        if ligne.startswith('#'):
            entree, dans_le_champ = None, False
            continue
        if entree is None:
            continue
        champ = CHAMP_D_UNE_ENTREE_EXISTANTE.match(ligne)
        if champ:
            dans_le_champ = champ.group(1).strip() == CHAMP_DES_TESTS_REPRIS
            continue
        if not dans_le_champ or not ligne.strip():
            continue
        if not ligne.startswith('  '):
            dans_le_champ = False
            continue
        c = CITATION_D_UN_TEST_EXISTANT.match(ligne)
        if c is None:
            citations.append((entree, numero, None, ligne.strip(), False))
        elif c.group('pest') is not None:
            citations.append((entree, numero, c.group('fichier'), c.group('pest'), True))
        else:
            citations.append((entree, numero, c.group('fichier'), c.group('methode'), False))
    return citations


def c18_tests_existants(c):
    """C18 : chaque test de tests/ (PHPUnit et Pest, comme phpunit.xml les lance) a exactement une entrée dans
    cahier/7-tests-de-piliqi/tests-existants/, au chemin miroir de son fichier, et chaque entrée désigne un test qui
    existe ; chaque fichier de tests/ a son fichier miroir, avec son « Sort du fichier » ; chaque entrée a un sort et un
    module ; pour un module dont le fichier de cahier/7 est écrit (et pour les tests généraux), chaque entrée « garder »,
    « adapter » ou « remplacer » cite une clé de ce fichier ; pour un module dont le fichier attend, sa clé est « à
    reprendre par le module N ».

    Le lien se vérifie aussi dans l'autre sens, par le champ « Tests existants repris » des entrées des fichiers de
    cahier/7 écrits : chaque test « garder », « adapter » ou « remplacer » d'un module écrit est cité par exactement une
    entrée, celle que nomme sa clé ; chaque citation a la forme d'une citation, désigne un test de tests/ (« description »
    pour un test Pest, `méthode` pour PHPUnit), une seule fois dans son entrée, jamais un test « retirer », et l'état
    des lieux de ce test nomme en retour l'entrée qui le cite. Un test dont l'état des lieux a déjà échoué n'est pas
    rapproché une seconde fois."""
    echecs = []
    dossier_tests = c['tests']
    dossier_cahier7 = c['cahier'] / registre_cahier7.DOSSIER_DU_CAHIER_DES_TESTS
    dossier = dossier_cahier7 / TESTS_EXISTANTS
    if not dossier_tests.exists():
        return [f'C18 : le dossier {dossier_tests} des tests existants est introuvable']
    if not dossier.exists():
        return [f'C18 : {dossier} n\'existe pas ; l\'état des lieux des tests existants s\'y écrit, un fichier par fichier de tests/']
    tests, problemes = tests_existants(dossier_tests)
    echecs += problemes
    existants = {(relatif, nom): sorte for relatif, nom, _, sorte in tests}
    fiches = {}
    attendus = {}
    for relatif, nom, ligne, sorte in tests:
        attendus.setdefault(chemin_miroir(relatif), {})[nom] = (relatif, ligne, sorte)
    fichiers = sorted('tests/' + p.relative_to(dossier_tests).as_posix() for p in dossier_tests.rglob('*') if p.is_file())
    miroirs = {chemin_miroir(f): f for f in fichiers}
    for md in sorted(p.relative_to(dossier).as_posix() for p in dossier.rglob('*.md')):
        if md == INDEX_DES_TESTS_EXISTANTS:
            continue
        if md not in miroirs:
            echecs.append(f'C18 : {TESTS_EXISTANTS}/{md} ne désigne aucun fichier de tests/ ; le retirer, ou corriger son chemin')
    cles = {'tests généraux': cles_d_un_fichier_du_cahier(dossier_cahier7 / registre_cahier7.TESTS_GENERAUX)}
    for numero, nom in registre_cahier7.FICHIERS_DES_MODULES.items():
        cles[str(numero)] = cles_d_un_fichier_du_cahier(dossier_cahier7 / nom)
    for md, relatif in sorted(miroirs.items()):
        chemin = dossier / md
        if not chemin.exists():
            echecs.append(f'C18 : {relatif} n\'a pas son état des lieux {TESTS_EXISTANTS}/{md}')
            continue
        titre, fichier, entrees = lire_un_etat_des_lieux(chemin)
        if titre != relatif:
            echecs.append(f'C18 : {TESTS_EXISTANTS}/{md} ne s\'ouvre pas sur le titre « # `{relatif}` »')
        sort_du_fichier = fichier.get('Sort du fichier', '').split(' ')[0].rstrip('.,;:')
        if sort_du_fichier not in SORTS_DES_TESTS_EXISTANTS:
            echecs.append(f'C18 : {TESTS_EXISTANTS}/{md} n\'a pas de « Sort du fichier » parmi {", ".join(SORTS_DES_TESTS_EXISTANTS)}')
        methodes = attendus.get(md, {})
        vues = {}
        for entree in entrees:
            endroit = f'{TESTS_EXISTANTS}/{md}, ligne {entree["ligne"]}'
            if entree['nom'] in vues:
                echecs.append(f'C18 : {endroit} : {entree["nom"]} a deux entrées (lignes {vues[entree["nom"]]} et {entree["ligne"]}) ; n\'en garder qu\'une')
                fiches.pop((relatif, entree['nom']), None)
                continue
            vues[entree['nom']] = entree['ligne']
            if entree['nom'] not in methodes:
                echecs.append(f'C18 : {endroit} : l\'entrée {entree["nom"]} ne désigne aucun test de {relatif} ; corriger son nom, ou la retirer')
                continue
            juste = True
            if entree['pest'] != (methodes[entree['nom']][2] == 'pest'):
                echecs.append(f'C18 : {endroit} : {entree["nom"]} s\'écrit « ## `nom` » pour une méthode PHPUnit, « ## « description » » pour un test Pest')
                juste = False
            champs = entree['champs']
            sort = champs.get('Sort', '').split(' ')[0].rstrip('.,;:')
            module = champs.get('Module', '').rstrip('.').strip()
            cle = champs.get('Clé', '').rstrip('.').strip()
            if sort not in SORTS_DES_TESTS_EXISTANTS:
                echecs.append(f'C18 : {endroit} : {entree["nom"]} n\'a pas de sort parmi {", ".join(SORTS_DES_TESTS_EXISTANTS)}')
                juste = False
            if module not in cles:
                echecs.append(f'C18 : {endroit} : {entree["nom"]} n\'a pas de module (1 à 19, ou « {MODULE_DES_TESTS_GENERAUX} »)')
                continue
            if 'Clé' not in champs:
                echecs.append(f'C18 : {endroit} : {entree["nom"]} n\'a pas de champ « Clé »')
                continue
            fichier_du_module = registre_cahier7.TESTS_GENERAUX if module == MODULE_DES_TESTS_GENERAUX else registre_cahier7.FICHIERS_DES_MODULES[int(module)]
            if sort in ('garder', 'adapter', 'remplacer'):
                if cles[module] is None:
                    attendue = f'à reprendre par le module {module}'
                    if cle != attendue:
                        echecs.append(f'C18 : {endroit} : {entree["nom"]} est du module {module}, dont le fichier de cahier/7 n\'est pas écrit ; sa clé s\'écrit « {attendue} »')
                        juste = False
                elif cle not in cles[module]:
                    echecs.append(f'C18 : {endroit} : {entree["nom"]} ({sort}) cite la clé « {cle} », qui n\'est pas une entrée de {fichier_du_module} ; y citer l\'entrée qui le reprend')
                    juste = False
            if juste:
                fiches[(relatif, entree['nom'])] = {'endroit': endroit, 'sort': sort, 'cle': cle, 'fichier': fichier_du_module, 'ecrit': cles[module] is not None}
        for nom, (rel, ligne, sorte) in sorted(methodes.items()):
            if nom not in vues:
                echecs.append(f'C18 : le test {nom} ({rel}, ligne {ligne}) n\'a pas d\'entrée dans {TESTS_EXISTANTS}/{md}')
    echecs += c18_tests_repris(dossier_cahier7, existants, fiches)
    return echecs


def c18_tests_repris(dossier_cahier7, existants, fiches):
    """C18, l'autre sens : le champ « Tests existants repris » des entrées de chaque fichier de cahier/7 écrit,
    rapproché de l'état des lieux (`fiches` : les tests dont l'état des lieux n'a pas échoué, avec leur sort, leur clé
    et le fichier de leur module)."""
    echecs = []
    citations = []
    for nom in registre_cahier7.FICHIERS_DU_CAHIER:
        chemin = dossier_cahier7 / nom
        if chemin.exists():
            citations += [(nom,) + citation for citation in citations_des_tests_repris(chemin)]
    citants = {}
    for fichier, cle, numero, relatif, nom, pest in citations:
        if relatif is not None and (relatif, nom) in existants and (fichier, cle) not in citants.setdefault((relatif, nom), []):
            citants[(relatif, nom)].append((fichier, cle))
    deja = {}
    for fichier, cle, numero, relatif, nom, pest in citations:
        endroit = f'{fichier}, ligne {numero}'
        if relatif is None:
            echecs.append(f'C18 : {endroit} : « {nom} » n\'est pas une citation de « {CHAMP_DES_TESTS_REPRIS} » ; une par ligne, « - `tests/….php` · `méthode` » pour PHPUnit, « - `tests/….php` · « description » » pour Pest')
            continue
        designe = f'{relatif} · {nom}'
        if (relatif, nom) not in existants:
            echecs.append(f'C18 : {endroit} : l\'entrée {cle} cite {designe}, qui n\'est pas un test de tests/ ; corriger la citation, ou la retirer')
            continue
        if pest != (existants[(relatif, nom)] == 'pest'):
            echecs.append(f'C18 : {endroit} : {designe} se cite « `méthode` » pour une méthode PHPUnit, « « description » » pour un test Pest')
            continue
        if (fichier, cle, relatif, nom) in deja:
            echecs.append(f'C18 : {endroit} : l\'entrée {cle} cite deux fois {designe} (lignes {deja[(fichier, cle, relatif, nom)]} et {numero}) ; n\'en garder qu\'une')
            continue
        deja[(fichier, cle, relatif, nom)] = numero
        fiche = fiches.get((relatif, nom))
        if fiche is None:
            continue
        if fiche['sort'] == 'retirer':
            echecs.append(f'C18 : {endroit} : l\'entrée {cle} cite {designe}, que son état des lieux ({fiche["endroit"]}) retire ; un test retiré n\'est repris par aucune entrée')
            continue
        if (fiche['fichier'], fiche['cle']) != (fichier, cle) and not (fiche['ecrit'] and len(citants[(relatif, nom)]) > 1):
            echecs.append(f'C18 : {endroit} : l\'entrée {cle} cite {designe}, dont l\'état des lieux ({fiche["endroit"]}) nomme la clé « {fiche["cle"]} » ({fiche["fichier"]}) ; la citation va dans l\'entrée que nomme sa clé')
    for (relatif, nom), fiche in sorted(fiches.items()):
        if fiche['sort'] not in ('garder', 'adapter', 'remplacer') or not fiche['ecrit']:
            continue
        par = citants.get((relatif, nom), [])
        if not par:
            echecs.append(f'C18 : {fiche["endroit"]} : {nom} ({fiche["sort"]}) n\'est cité par aucune entrée ; l\'entrée {fiche["cle"]} de {fiche["fichier"]} le cite dans « {CHAMP_DES_TESTS_REPRIS} »')
        elif len(par) > 1:
            echecs.append(f'C18 : {fiche["endroit"]} : {nom} est cité par {len(par)} entrées ({" ; ".join(f"{f} · {k}" for f, k in par)}) ; seule l\'entrée de sa clé, {fiche["cle"]}, le cite')
    return echecs


def verifier(maquette, html, publique=False):
    """Lance C0 à C18 ; rend la liste des messages d'échec (vide quand tout passe). `NOTES` dit ce qui attend encore."""
    c = chemins(maquette)
    del NOTES[:]
    echecs = []
    for controle in (c0_fichiers_de_la_page, c1_schema):
        echecs += controle(c)
    if echecs:
        return echecs
    try:
        for controle in (c2_compte_des_tables, c3_tables_en_service, c4_declencheurs, c5_cascades, c6_messages, c7_lectures_directes, c7_mode_strict, c8_cles_de_s, c9_gestes, c10_lectures_permises, c11_correspondance, c12_refus_testes, c13_numeros, c14_referentiels, c16_cahier_des_tests, c17_reprise_du_code_existant, c18_tests_existants):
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
