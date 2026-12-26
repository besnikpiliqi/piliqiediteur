"""Lot W27 après l'annulation de l'option « Caisse » (commit e1a783f2) : W27a à W27h retirés, W27i ne garde que
l'e-reporting par journée (facture-electronique.md l. 100 et caisse-et-clotures.md l. 52, propositions W27 qui restent).
Chaque page est vérifiée : le texte à remplacer y est, le texte nouveau n'y est pas ; les variantes au texte différent sont figées."""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from communs import EC, W, vivantes, qui
from norm import lire, n

RETIRE = ("Lot annulé : l'éditeur a retiré l'option « Caisse » (commit e1a783f2, 22/12) ; la caisse reste comprise dans le forfait de tout "
          "établissement. Rien de ce sous-lot ne se dessine. Son contenu d'avant est gardé dans travail/W27/retires/lots/.")
OBJETS = {'W27a': "Site public : la caisse en option (retiré).", 'W27b': "Validation et premières étapes : la caisse proposée à la validation (retiré).",
          'W27c': "Établissements de SAS Maison Ferrand : caisse ajoutée ou non (retiré).", 'W27d': "Abonnement de SAS Mobile Express avec ses caisses (retiré).",
          'W27e': "Factures de PILIQI avec les lignes de caisse (retiré).", 'W27f': "Atelier Morel, formule propre, ce qui ne sert pas (retiré ; « ce qui ne sert pas » attend le lot de la carte, en-attente-carte.md).",
          'W27g': "Espace de l'éditeur : l'option de caisse (retiré).", 'W27h': "Panneau d'un établissement sans caisse (retiré : tout établissement d'une société « Entreprise » a sa caisse)."}
REGLE_VIV = ("Quand une page a une copie dans images-module-1d ou images-module-1c, la page vivante est la copie 1d, sinon la copie 1c ; une autre variante "
             "ne se corrige que si son texte visible est le même que celui de la page vivante ; sinon elle est figée et ne se touche pas (champ « figees »).")
LOTS = {}
for nom, objet in OBJETS.items():
    LOTS[nom] = {'lot': nom, 'objet': objet, 'retire': RETIRE, 'ecrans': [], 'pages_a_corriger': []}

ANC_Z, ANC_TZ, NOUV = "à partir des Z de caisse", "à partir des tickets Z de caisse", "à partir des ventes de chaque journée"
ANC_SP3, NOUV_SP3 = "ventes aux particuliers à chaque clôture du jour", "ventes aux particuliers de chaque journée"
RAISON = ("facture-electronique.md l. 100 (les ventes aux particuliers se déclarent par journée, à la date de chaque vente, jamais d'après le contenu "
          "d'une clôture) et caisse-et-clotures.md l. 52 (le net de la clôture recoupe l'e-reporting de la journée), propositions W27 qui restent")
CHANGE = ("La ligne de l'e-reporting des ventes aux particuliers dit « Transmis automatiquement par la plateforme agréée à partir des ventes de chaque journée » "
          "au lieu de « … à partir des Z de caisse » : l'e-reporting se fait par journée, d'après les ventes à leur date, et la clôture du jour le recoupe. "
          "Rien d'autre ne change.")
out = subprocess.run(['timeout', '60', '/usr/bin/rg', '-l', '--glob', '*.html', 'à partir des (tickets )?Z de caisse|ventes aux particuliers à chaque clôture du jour', EC],
                     capture_output=True, text=True).stdout.split()
trouvees = sorted(p[len(EC):] for p in out if '/depart-' not in p)
def original(p):
    m = re.match(r'images-module-1[cd]/(images-[\w-]+?)-([A-Z].*)$', p)
    return m.group(1) + '/' + m.group(2) if m else p
AVERT, vues, k = [], set(), 0
lot = {'lot': 'W27i', 'objet': "E-reporting par journée : les pages qui disaient l'e-reporting fait « à partir des Z de caisse » (ou « à chaque clôture du jour ») disent « à partir des ventes de chaque journée ».",
       'apres_le_lot': "W26 (s'il touche une de ces pages, W27i se dessine sur la page telle que W26 la laisse)", 'copies_avant': 'travail/W27/avant/W27i/',
       'regle_des_pages_vivantes': REGLE_VIV, 'ecrans': [], 'pages_a_corriger': []}
for orig in sorted({original(p) for p in trouvees}):
    corr, fig = vivantes(orig)
    for p in corr:
        vues.add(p)
        t = lire(EC + p)
        if n(ANC_SP3) in t:
            a, b, ce = ANC_SP3, NOUV_SP3, "« L'e-reporting part de lui-même : ventes aux particuliers à chaque clôture du jour, … » devient « … ventes aux particuliers de chaque journée, … ». Rien d'autre ne change."
        elif n(ANC_TZ) in t:
            a, b, ce = ANC_TZ, NOUV, CHANGE.replace("« … à partir des Z de caisse »", "« … à partir des tickets Z de caisse »")
        else:
            a, b, ce = ANC_Z, NOUV, CHANGE
        assert n(a) in t and n(b) not in t, p
        k += 1
        lot['pages_a_corriger'].append({'id': 'W27i-C%d' % k, 'page': os.path.basename(p)[:-5], 'chemin': p, 'who': qui(p) or '',
            'ce_qui_change': ce, 'raison': RAISON, 'modele': '', 'figees': [f for f in fig], 'doit_disparaitre': [{'texte': n(a)}], 'doit_apparaitre': [{'texte': n(b)}]})
reste = [p for p in trouvees if p not in vues]
lot['exclus'] = [{'chemin': p, 'raison': "variante figée (texte visible différent de la page vivante) : ne se touche pas"} for p in reste]
LOTS['W27i'] = lot
for nom, d in LOTS.items():
    json.dump(d, open(W + 'lots/%s.json' % nom, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('W27i :', len(lot['pages_a_corriger']), 'pages à corriger,', len(lot['exclus']), 'variantes figées laissées ;', len(trouvees), 'pages trouvées')
