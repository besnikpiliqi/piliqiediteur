"""Décisions à la main des boutons « hors » (W20, 20/12/2026) : écrit travail/reste-hors-decisions.json depuis hors/hors.json."""
import json, os, collections
ICI = os.path.dirname(os.path.abspath(__file__))
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/'
o = json.load(open(os.path.join(ICI, 'hors.json'), encoding='utf8'))
inv = {}


def el(x):
    if x['nn'] not in inv:
        inv[x['nn']] = {p['page']: p for p in json.load(open(M + x['nn'] + '/inventaire.json', encoding='utf8'))['pages']}
    return inv[x['nn']][x['page']]['elements'][x['i']]


JP = 'JP Jean P. Expert-comptable · Cabinet Voisin'
FEN = 'E14.1-fenetre-ajouter-une-charge-expert-comptable-declare'
MENU = 'E14.1-menu-du-compte-expert-comptable-declare'
out, compte = [], collections.Counter()


def ajoute(x, decision, raison, cible=None, cible_hors=None, sorte=''):
    d = {'partie': x['nn'], 'page': x['page'], 'index': x['i'], 'libelle': x['libelle'], 'decision': decision, 'raison': raison}
    if cible:
        d['cible'] = cible
    if cible_hors:
        d['cible_hors'] = cible_hors
    out.append(d)
    compte[sorte] += 1


for x in o:
    e = el(x)
    lab = x['libelle']
    if lab == 'Déconnexion' and x['zone'] == 'menu' and x['nn'] == '25' and x['sorte'] == 'editeur':
        ajoute(x, 'page', '« Déconnexion » de l’opérateur : la page de connexion de l’opérateur', cible='N25.1-connexion-formulaire', sorte='deconnexion-25')
    elif lab == 'Déconnexion' and x['zone'] == 'contenu' and x['sorte'] not in ('editeur', '') and x['nn'] != '2b':
        ajoute(x, 'hors', '« Déconnexion » : la page de connexion de PILIQI', cible_hors='2b:C1-connexion-v2', sorte='deconnexion-contenu')
    elif (e.get('href') or '').startswith('mailto:'):
        ajoute(x, 'sans_effet', 'adresse e-mail : ouvre la messagerie de l’appareil, hors de PILIQI, sans écran de PILIQI', sorte='courriel')
    elif e.get('data_a') == 'chcase':
        ajoute(x, 'affichage', 'case du tableau « type de charge × mois » : ouvre ses charges dans la liste de la page et choisit le mois (charges-et-tva.md l. 25)', sorte='case-charges')
    elif x['compte'] == JP and (e.get('data_a') == 'chadd' or lab == 'Ajouter une charge'):
        raison = 'case vide ou « Ajouter une charge » : la fenêtre d’ajout d’une charge de l’expert-comptable déclaré (W20u, charges-et-tva.md l. 19, 25)'
        if x['nn'] == '14':
            ajoute(x, 'page', raison, cible=FEN, sorte='ajout-charge-ec')
        else:
            ajoute(x, 'hors', raison, cible_hors='14:' + FEN, sorte='ajout-charge-ec')
    elif x['compte'] == JP and lab == JP and x['zone'] == 'entete':
        raison = 'bouton du compte : le menu du compte de l’expert-comptable déclaré (W20u, ecrans.md l. 74)'
        if x['nn'] == '14':
            ajoute(x, 'page', raison, cible=MENU, sorte='menu-du-compte-ec')
        else:
            ajoute(x, 'hors', raison, cible_hors='14:' + MENU, sorte='menu-du-compte-ec')
# carte de la société ou de l'établissement en haut du menu, dont l'entrée d'accueil qui la suit mène à une page de la
# même partie : la même page (les autres cartes sont reliées par relier.py)
import re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import decisions as _dec
CARTE = re.compile(r'SIREN|^[A-Z]{2} .+ · [A-Z]{3}$', re.I)
ACCUEIL = re.compile(r'^(Bonjour|Tableau de bord|Accueil)$')
finals = {}
deja = {(d['partie'], d['page'], d['index']) for d in out}
for x in o:
    if x['zone'] != 'menu' or not CARTE.search(x['libelle']) or (x['nn'], x['page'], x['i']) in deja:
        continue
    if x['nn'] not in finals:
        i_, d_ = _dec.charger(x['nn'])
        finals[x['nn']] = _dec.fusionner(i_, d_)[0]
    els = inv[x['nn']][x['page']]['elements'] if x['nn'] in inv else None
    if els is None:
        el(x)
        els = inv[x['nn']][x['page']]['elements']
    suite = [s for s in els[x['i'] + 1:x['i'] + 3] if s['zone'] == 'menu' and ACCUEIL.match(s['libelle'].strip())]
    if not suite:
        continue
    f = finals[x['nn']][x['page']][suite[0]['i']]
    if f.get('action') == 'page' and f.get('cible'):
        ajoute(x, 'page', 'carte en haut du menu : la page de l’entrée « %s » qui la suit' % suite[0]['libelle'].strip(), cible=f['cible'], sorte='carte-dans-la-partie')
json.dump(out, open(os.path.join(ICI, '..', 'reste-hors-decisions.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(out), dict(compte))
