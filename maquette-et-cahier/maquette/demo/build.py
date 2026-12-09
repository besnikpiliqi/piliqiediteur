"""Construit la page de la maquette (plan, 1.2 et 1.16).

    python3 maquette/demo/build.py             écrit maquette/piliqi-demo.html
    python3 maquette/demo/build.py --publique  écrit maquette/piliqi-demo-publique.html : la démonstration publique, sans
                                               les menus « Proposé · cahier des charges », les encadrés « Écran
                                               proposé » (demonstration.md) ; l'administration de l'éditeur, qui
                                               n'existe pas encore dans la maquette, s'y retirera à sa naissance

La page a quatre scripts, dans cet ordre : SEED ; PUBLIQUE ; la base fermée ; les app-*.js. La base fermée réunit,
dans une seule fonction appelée tout de suite, la base (constantes JSON, puis les fichiers de base/ dans l'ordre de
fichiers-de-la-page.json), les données fictives (fictif/), le scellement du catalogue des gestes (GESTES.sceller) et la
démonstration (demonstration.js) : ses noms internes (__base, Moteur, SCHEMA, DECLENCHEURS, FICTIF, Persistance,
Onglets, Empreinte…) ne sont pas globaux, et seuls les NOMS_PUBLICS sortent de la fermeture, ceux des écrans et des
tests en navigateur ; l'Horloge n'en sort que par maintenant, jourUtc et avancer (que seul le mode test permet), les
services simulés par la seule liste des établissements actifs d'un SIREN (Services.insee.etablissements), et le
serveur par son appel et serveur.appels() (une copie gelée du compteur) : le compteur ne se remet à zéro que par
window.__piliqi.compteur.remettre. window.__piliqi, l'accès des tests, n'existe qu'en mode test de la page de travail
(demonstration.js). Les tests de la
base (Node) chargent les mêmes fichiers un par un (tests/base/charger.js) et scellent le catalogue de même.
Les contrôles C0 et C15 de outils/verifier.py (les seuls depuis les décisions de l'éditeur du 09/12/2026 : la maquette
ne sert qu'aux écrans) tournent avant l'écriture : au premier échec, la construction s'arrête avec un message qui dit
quoi corriger, et rien n'est écrit."""
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True
ici = pathlib.Path(__file__).parent
maquette = ici.parent
sys.path.insert(0, str(maquette / 'outils'))
import verifier  # noqa: E402

PUBLIQUE = '--publique' in sys.argv[1:]
inconnus = [argument for argument in sys.argv[1:] if argument != '--publique']
if inconnus:
    print('option inconnue :', ' '.join(inconnus), '(seule --publique existe)', file=sys.stderr)
    sys.exit(2)

APP_CSS = ['app.css', 'app2.css', 'app3.css', 'app4.css', 'app5.css', 'app6.css', 'app-m1.css']
APP_JS = ['app-core.js', 'app-session.js', 'app-ui.js', 'app-cab.js', 'app-cab2.js', 'app-soc.js', 'app-fin.js', 'app-fin2.js', 'app-fin3.js', 'app-fin4.js', 'app-real.js', 'app-real2.js', 'app-real3.js', 'app-auts.js', 'app-real4.js', 'app-etab.js', 'app-etab2.js', 'app-vente.js', 'app-clients.js', 'app-listes.js', 'app-cabr.js', 'app-cabr2.js', 'app-cabcli.js', 'app-livre.js', 'app-dash.js', 'app-refonte.js', 'app-compta.js', 'app-zip.js', 'app-occasion.js', 'app-m1.js', 'app-init.js']
DECLARATION_DE_PREMIER_NIVEAU = re.compile(r'^(?:const|let|var|class|function\*?|async function)\s+([A-Za-z_$][\w$]*)', re.MULTILINE)
# Les seuls noms de la base fermée qui restent globaux : les erreurs, la façade du catalogue des gestes (d'un geste, son
# nom et ses espaces, jamais ses fonctions : avant, qui lit le répertoire Sirene, cible, action, rejouer, confirmation),
# la façade du serveur (son appel et la lecture du compteur), les lectures (Lire, LP), les autorisations, la session des
# écrans, les messages, la démonstration, la façade de l'Horloge et celle des services simulés (la liste des
# établissements de la société de la session, sans argument), la recherche, et le calendrier des territoires (gelé, sans
# donnée : le jour qu'un instant donne au territoire d'un établissement, comme la classe Calendrier de PILIQI que lit une
# vue ; la carte de la nomination de l'« À faire » en date le jour).
FACADES = {'GESTES': 'GESTES_DES_ECRANS', 'Horloge': 'HORLOGE_DES_ECRANS', 'serveur': 'SERVEUR_DES_ECRANS', 'Services': 'SERVICES_DES_ECRANS'}
NOMS_PUBLICS = ('ErreurTechnique', 'RefusBase', 'RefusMetier', 'RefusAutorisation', 'Introuvable', 'GESTES', 'serveur',
                'Lire', 'LP', 'Autorisations', 'Session', 'Messages', 'Demonstration', 'Horloge', 'Services', 'Recherche',
                'Calendrier')


def lire(chemin):
    return chemin.read_text(encoding='utf-8')


def json_en_ligne(valeur):
    """Du JSON qu'une balise script peut porter : jamais de « </ » qui la fermerait."""
    return json.dumps(valeur, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def constantes(nom, chemin):
    return f'const {nom} = Object.freeze({json_en_ligne(json.loads(lire(chemin)))});'


def noms_de_premier_niveau(texte):
    return set(DECLARATION_DE_PREMIER_NIVEAU.findall(texte))


def echouer(message):
    print(message, file=sys.stderr)
    sys.exit(1)


liste = json.loads(lire(ici / 'fichiers-de-la-page.json'))
fichiers_de_la_base = [lire(ici / fichier) for fichier in liste['base']]
fichiers_fictifs = [lire(ici / fichier) for fichier in liste['fictif']]
fichiers_de_la_demonstration = [lire(ici / fichier) for fichier in liste['demonstration']]

base_js = '\n'.join([
    constantes('MESSAGES_FR', ici / 'messages-fr.json'),
    constantes('TABLES_EN_SERVICE', ici / 'base' / 'tables-en-service.json'),
    constantes('NUMEROS_FICTIFS', ici / 'fictif' / 'numeros-fictifs.json'),
    *fichiers_de_la_base,
])
fictif_js = '\n'.join(fichiers_fictifs)
demonstration_js = '\n'.join(fichiers_de_la_demonstration)
css = '\n'.join(lire(ici / fichier) for fichier in APP_CSS)
js = '\n'.join(lire(ici / fichier) for fichier in APP_JS)
seed = json.loads(lire(ici / 'seed.json'))
seed_js = json_en_ligne(seed)

for nom, texte in (('la base', base_js), ('les données fictives', fictif_js), ('la démonstration', demonstration_js), ('les app-*.js', js)):
    if '</script' in texte.lower():
        echouer(f'{nom} : une balise « </script » fermerait le script de la page ; l\'écrire autrement')

noms_de_la_base = noms_de_premier_niveau(base_js) | noms_de_premier_niveau(fictif_js) | noms_de_premier_niveau(demonstration_js)
absents = sorted(set(NOMS_PUBLICS) - noms_de_la_base)
if absents:
    echouer('un nom public de la base fermée n\'est déclaré par aucun fichier de base/, fictif/ ni demonstration.js : ' + ', '.join(absents))
collisions = sorted(set(NOMS_PUBLICS) & noms_de_premier_niveau(js))
if collisions:
    echouer('un nom public de la base fermée est déclaré aussi par les app-*.js, ce qui arrêterait la page (« Identifier has '
            'already been declared ») : ' + ', '.join(collisions) + ' ; renommer celui des app-*.js')

base_fermee_js = '\n'.join([
    f'const {{ {", ".join(NOMS_PUBLICS)} }} = (() => {{',
    base_js,
    fictif_js,
    'GESTES.sceller();',
    demonstration_js,
    'const HORLOGE_DES_ECRANS = Object.freeze({ maintenant: Horloge.maintenant, jourUtc: Horloge.jourUtc, avancer: Horloge.avancer });',
    'const SERVEUR_DES_ECRANS = Object.freeze(Object.assign((geste, donnees, options) => serveur(geste, donnees, options), { appels: serveur.appels }));',
    'return Object.freeze({ ' + ', '.join(f'{nom}: {FACADES[nom]}' if nom in FACADES else nom for nom in NOMS_PUBLICS) + ' });',
    '})();',
])

fonts = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
html = f'''<title>Piliqi Maquette unique</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="Maquette unique de Piliqi : l’espace du cabinet et l’espace de la société, sept clients dont quatre commerces, création de clients de tout type, rôles, charges, TVA et registres, aux règles 2027.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}">
<style>
{css}
</style>
<div id="app"><noscript><p style="padding:24px">Cette démonstration a besoin de JavaScript.</p></noscript></div>
<aside id="tour" aria-label="Parcours guidé"></aside>
<div id="pop"></div>
<div id="modal"></div>
<div id="toasts" role="status" aria-live="polite"></div>
<script>
const SEED = {seed_js};
</script>
<script>
const PUBLIQUE = {'true' if PUBLIQUE else 'false'};
</script>
<script>
{base_fermee_js}
</script>
<script>
{js}
</script>
'''

echecs = verifier.verifier(maquette, html, publique=PUBLIQUE)
if echecs:
    for echec in echecs:
        print(echec, file=sys.stderr)
    print(f'La construction s\'arrête : {len(echecs)} contrôle(s) en échec, rien n\'est écrit.', file=sys.stderr)
    sys.exit(1)

sortie = maquette / ('piliqi-demo-publique.html' if PUBLIQUE else 'piliqi-demo.html')
sortie.write_text(html, encoding='utf-8')
print('written', sortie, len(html.encode('utf-8')), 'bytes')
