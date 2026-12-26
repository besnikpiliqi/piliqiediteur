"""Tour 3 des finitions W26 : cas des clics réels (clics.js) sur les pages qui ne sont plus figées (« inert » retiré), dans
chaque partie qui les sert (manifeste de publie-tout). Le clic doit se faire (page non figée) :
  - les sept pages du lot : l'entrée de menu « Dossiers » et l'onglet « Synthèse » ;
  - les vingt-cinq pages d'avant le lot : « Rechercher » de l'en-tête (servi en lien « a.srch » quand la décision du
    moteur le relie, en bouton sinon) et, quand la page entière était figée, la première entrée du menu qui n'est pas
    celle de la page et l'onglet « Synthèse » quand la page en a un.
Ce qui est attendu de chaque clic vient de la décision finale du moteur pour l'élément : « ailleurs » pour un lien
(« page » ou « hors »), « sur place (affichage) » pour un geste d'affichage, que le clic se fait sans rien ouvrir.
Écrit cas.json ici."""
import json
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
ICI = R + 'etude-w20/travail/W26/finitions-tour3/clics/'
MAN = R + 'maquette-cliquable/publie-tout/manifeste.json'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
sys.path.insert(0, R + 'etude-w20/travail/W26/finitions/')
import finitions as FIN  # noqa: E402
sys.path.insert(0, R + 'maquette-cliquable/moteur/')
import decisions  # noqa: E402

LOT = ['R18.1-onglets-paie-0702-sarah-v', 'R18.1-onglets-role-sans-acces-conseil-0702-sarah-v',
       'R18.1-onglets-role-sans-acces-juridique-0702-sarah-v', 'N17.12-fec-produit-dossier-telechargement-etat-fec-prod',
       'N17.12-fec-produit-remis-societe-etat-fec-remis', 'N17.12-mois-novembre-fige-confirmation-etat-fige',
       'N17.12-saisie-ecriture-formulaire-nouvelle-ecriture-apres']
ENTETE_SEUL = set(FIN.B6_AVANT_LOT_ENTETE_NU + FIN.B6_AVANT_LOT_ENTETE_VIDE)
AVANT_LOT = {c.split('/')[1][:-5]: c for c in FIN.B6_AVANT_LOT}


def premiere_entree(chemin):
    """Texte de la première entrée du menu de la page qui n'est pas allumée."""
    h = open(EC + chemin, encoding='utf-8').read()
    for m in re.finditer(r'<button class="ni"[^>]*>(?:(?!</button>).)*?<span class="nl">([^<]+)</span>', h, re.S):
        return m.group(1).strip()
    return None


FINALS, INV = {}, {}


def charger(nn):
    if nn not in FINALS:
        inv, dec = decisions.charger(nn)
        FINALS[nn] = decisions.fusionner(inv, dec)[0]
        INV[nn] = {p['page']: p for p in inv['pages']}


def elements(nn, page, zone, texte, classe):
    charger(nn)
    return [e for e in INV[nn][page]['elements'] if e['zone'] == zone and (texte is None or e['libelle'].strip() == texte)
            and (classe is None or classe in (e.get('classes') or []))]


def a_element(nn, page, zone, texte, classe):
    """Vrai si l'inventaire de la page a cet élément."""
    return bool(elements(nn, page, zone, texte, classe))


def attendu(nn, page, zone, texte, classe):
    """« ailleurs » si la décision finale de l'élément est un lien, « sur place (action) » sinon."""
    els = elements(nn, page, zone, texte, classe)
    if not els:
        raise SystemExit('%s:%s : élément « %s » (%s) absent de l’inventaire' % (nn, page, texte or classe, zone))
    a = FINALS[nn][page][els[0]['i']]['action']
    return 'ailleurs' if a in ('page', 'hors') else 'sur place (%s)' % a


man = json.load(open(MAN, encoding='utf-8'))
cas = []
for nn, p in man['parties'].items():
    for x in p['pages']:
        if x[0] in LOT:
            cas.append(['Dossiers (menu)', nn, x[0], 'a.ni, button.ni', 'Dossiers', 0,
                        attendu(nn, x[0], 'menu', 'Dossiers', None)])
            cas.append(['Synthèse (onglet)', nn, x[0], 'a.filtre, button.filtre', 'Synthèse', 0,
                        attendu(nn, x[0], 'contenu', 'Synthèse', 'filtre')])
        elif x[0] in AVANT_LOT:
            c = AVANT_LOT[x[0]]
            cas.append(['Rechercher (en-tête)', nn, x[0], 'a.srch, button.srch', None, 0,
                        attendu(nn, x[0], 'entete', None, 'srch')])
            if c not in ENTETE_SEUL:
                t = premiere_entree(c)
                if t:
                    cas.append(['%s (menu)' % t, nn, x[0], 'a.ni, button.ni', t, 0, attendu(nn, x[0], 'menu', t, None)])
                # l'onglet « Synthèse » des pages entièrement figées qui en ont un (vérification du tour 2 : deux « Synthèse »
                # non cliquables, N20.1-fil-comptable-clos et N20.1-relance-envoyee-demande-comptable)
                if a_element(nn, x[0], 'contenu', 'Synthèse', 'filtre'):
                    cas.append(['Synthèse (onglet)', nn, x[0], 'a.filtre, button.filtre', 'Synthèse', 0,
                                attendu(nn, x[0], 'contenu', 'Synthèse', 'filtre')])
trouvees = sorted({c[2] for c in cas})
toutes = LOT + sorted(AVANT_LOT)
json.dump(cas, open(ICI + 'cas.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(cas), 'cas ;', len(trouvees), 'pages sur', len(toutes), ';', 'non servies :', sorted(set(toutes) - set(trouvees)))
