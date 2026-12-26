"""Finitions W26 : index des pages du cabinet par (compte, dossier, onglet actif), lu dans les inventaires du moteur.
Une page « bonne » pour un onglet : même compte, même dossier, l'onglet du libellé actif, aucune fenêtre ouverte, pas un état
d'après un geste (nom de page), pas une page d'erreur ; tests de relecture-finale/outils/onglets_absolus.py."""
import json, os, re, sys, collections
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/'
sys.path.insert(0, M)
import commun  # noqa: E402

ONG = ['Synthèse', 'Fiche', 'Pièces', 'Ventes et achats', 'Charges', 'Banque', 'Écritures', 'Comptes', 'TVA', 'Contrôles',
       'Paie et DSN', 'Juridique', 'Conseil et IS', 'Mission', 'Échanges']
APRES = re.compile(r'apres|-apres|validee|note|ajoutee|supprimee|corrigee|produit|remis|fige|depot-note|etat-', re.I)
ERREUR = re.compile(r'introuvable|non-ouverte|non-autorise|erreur-|refus')


def actif(p):
    for e in p['elements']:
        cl = e.get('classes') or []
        if e['libelle'] in ONG and ('filtre--actif' in cl or ('tab' in cl and 'on' in cl) or 'on' in cl):
            return e['libelle']
    return None


def dossier(p):
    for x in p.get('menu_actif') or []:
        m = re.match(r'(\d{4}) ', x)
        if m:
            return m.group(1)
    return None


def parties():
    return sorted(d for d in os.listdir(M + 'parties') if os.path.isfile(M + 'parties/%s/inventaire.json' % d))


def charger():
    pages = {}
    for nn in parties():
        inv = json.load(open(M + 'parties/%s/inventaire.json' % nn, encoding='utf-8'))
        for p in inv['pages']:
            pages[nn + ':' + p['page']] = p
    return pages


def bonnes(pages, servies=None):
    """(compte normalisé, dossier, onglet) -> [clé 'NN:page', …] des pages bonnes, dans l'ordre des parties et des pages."""
    idx = collections.OrderedDict()
    for k, p in pages.items():
        if p.get('sp') != 'cab' or p['a_fenetre']:
            continue
        nn, pg = k.split(':', 1)
        if servies is not None and pg not in servies.get(nn, ()):
            continue
        if APRES.search(pg) or ERREUR.search(pg):
            continue
        d, o = dossier(p), actif(p)
        if d and o:
            idx.setdefault((commun.norm(p['compte']), d, o), []).append(k)
    return idx


if __name__ == '__main__':
    pages = charger()
    idx = bonnes(pages)
    comptes = sorted({c for c, _, _ in idx})
    for c in comptes:
        print('==', c)
        for (cc, d, o), ks in sorted(idx.items()):
            if cc == c and o == 'Synthèse':
                print('  ', d, o, ks[:3])
