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
- LECTURES_PERMISES_DE_LA_REGLE (C10) : le nombre d'entrées feuilles de la section « Seules lectures permises »."""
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
LISTE_BLANCHE_DE_C7_DANS_DEMONSTRATION = ('comptes', 'lire')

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
    echecs = []
    donnees = introspection(c)['messages']
    catalogue = set(donnees['catalogue'])
    usage = set(donnees['ecrites']) | set(donnees['familles'])
    regles = set(donnees['regles_de_la_base'])
    for cle in sorted(usage - catalogue):
        echecs.append(f'C6 : la clé de message {cle} est utilisée et absente de demo/messages-fr.json ; l\'y ajouter')
    for cle in sorted(catalogue - usage - regles):
        echecs.append(f'C6 : la clé de message {cle} est dans demo/messages-fr.json et aucun code ne l\'utilise ; la retirer ou écrire le code qui s\'en sert')
    cahier_6 = c['cahier'] / '6-correspondance-base-maquette.md'
    if cahier_6.is_file():
        structure = {ligne['regle'] for ligne in lignes_de_correspondance(cahier_6) if ligne['nature'].endswith('structure')}
        donnees_globales = introspection(c)
        for table in donnees_globales['tables_en_service']:
            definition = donnees_globales['regles'][table]
            for sorte in ('unicites', 'cles', 'controles', 'declencheurs'):
                for regle in definition[sorte]:
                    if f'refus.{table}.{regle}' not in catalogue and regle not in structure:
                        echecs.append(f'C6 : la règle {regle} de {table} n\'a ni message refus.{table}.{regle} ni mention « structure » dans cahier/6')
    else:
        NOTES.append('C6 : les règles d\'une table en service sans message attendent cahier/6 (mention « structure »), pas encore écrit.')
    return echecs


def c7_lectures_directes(c):
    echecs = []
    interdits = (
        (re.compile(r'(?<![\w$.])moteur\b'), 'moteur'),
        (re.compile(r'SCHEMA\.tables'), 'SCHEMA.tables'),
        (re.compile(r'(?<![\w$.])tx\.'), 'tx.'),
        (re.compile(r'(?<![\w$.])__base\b'), '__base'),
    )
    for chemin in sorted(c['demo'].glob('app-*.js')):
        propre = sans_commentaires_ni_chaines(lire(chemin))
        for motif, nom in interdits:
            for trouve in motif.finditer(propre):
                echecs.append(f'C7 : {chemin.name}:{numero_de_ligne(propre, trouve.start())} nomme « {nom} » : un écran lit les tables par Lire et LP et écrit par serveur (base/lire.js, base/lectures-permises.js) ; il ne touche jamais le moteur')
    demonstration = c['demo'] / 'demonstration.js'
    propre = sans_commentaires_ni_chaines(lire(demonstration))
    autorises = []
    trouve = re.search(r'function comptes\(\)\s*\{', propre)
    if trouve:
        corps = corps_entre_accolades(propre, trouve.end() - 1)
        autorises.append((trouve.end() - 1, trouve.end() - 1 + len(corps)))
    for trouve in re.finditer(r'(?m)^\s*lire:\s*\(table, filtre = \{\}\)\s*=>[^\n]*$', propre):
        autorises.append((trouve.start(), trouve.end()))
    for motif, nom in interdits[1:]:
        for trouve in motif.finditer(propre):
            if not any(debut <= trouve.start() < fin for debut, fin in autorises):
                echecs.append(f'C7 : demonstration.js:{numero_de_ligne(propre, trouve.start())} nomme « {nom} » hors de Demonstration.comptes et de __piliqi.lire, les deux seules lectures directes permises')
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


DEFINITION_DE_REGISTRE = re.compile(r'(?m)^(\s*)(A|F|I|CH)(\.[A-Za-z_]\w*|\[\'[^\']+\'\])\s*=\s*(?!=)(.*)$')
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


def transitions_declarees(c):
    texte = lire(c['base'] / 'gestes' / 'transitions.js')
    bloc = re.search(r'const CLES = Object\.freeze\(\{(.*?)\}\);', texte, re.S)
    return {cle: int(module) for cle, module in re.findall(r'^\s+([a-z_]+):\s*(\d+),', bloc.group(1), re.M)} if bloc else {}


def c9_gestes(c):
    definitions, echecs = registres_marques(c)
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
        for controle in (c2_compte_des_tables, c3_tables_en_service, c4_declencheurs, c5_cascades, c6_messages, c7_lectures_directes, c8_cles_de_s, c9_gestes, c10_lectures_permises, c11_correspondance, c12_refus_testes, c13_numeros, c14_referentiels):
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
