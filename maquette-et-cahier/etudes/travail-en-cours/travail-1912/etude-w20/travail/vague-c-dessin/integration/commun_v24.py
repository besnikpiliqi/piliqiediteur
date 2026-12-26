"""Version 24 : chemins, ancien état (archive d'avant), table de la vague C, pages parties et leurs remplaçantes."""
import csv
import difflib
import json
import os
import re
import sys
import tarfile

R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/'
I = W + 'travail/vague-c-dessin/integration/'
MC = R + 'maquette-cliquable/'
MOT = MC + 'moteur/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
AV = MC + 'sauvegardes-moteur/vague-c/json-avant.tar.gz'
sys.path.insert(0, MOT)
import commun  # noqa: E402
import decisions  # noqa: E402

PARTS = open(MC + 'parties-finies.txt').read().split()
_TAR = None


def avant(nom, defaut=None):
    """JSON d'avant, `nom` relatif à moteur/."""
    global _TAR
    if _TAR is None:
        t = tarfile.open(AV)
        # lecture dans l'ordre de l'archive : revenir en arrière dans un gzip la relit depuis le début
        _TAR = {}
        for m in t:
            if m.isfile():
                _TAR[m.name] = t.extractfile(m).read()
    if nom not in _TAR:
        return defaut
    return json.loads(_TAR[nom])


def lire(f, defaut=None):
    if not os.path.isfile(f):
        return defaut
    with open(f, encoding='utf-8') as h:
        return json.load(h)


def ecrire(f, d, indent=1):
    with open(f, 'w', encoding='utf-8') as h:
        json.dump(d, h, ensure_ascii=False, indent=indent)


def table():
    return list(csv.DictReader(open(W + 'travail/ecrans-vagues/vague-c-table.tsv', encoding='utf-8'),
                               delimiter='\t', quoting=csv.QUOTE_NONE))


def rel_ec(f):
    return os.path.relpath(f, EC)


def sources_presentes(nn):
    """{page: chemin} des sources présentes (sources.json n'est récrit que par construire.py)."""
    _, pg = commun.galerie(nn)
    src, _ = commun.sources(nn, pg)
    return {n: f for n, (_, f) in src.items()}


def pages_nouveau():
    """{(nn, page): page d'inventaire} de l'état présent."""
    out = {}
    for nn in PARTS:
        for p in lire(MOT + 'parties/%s/inventaire.json' % nn)['pages']:
            out[(nn, p['page'])] = p
    return out


def pages_avant():
    out = {}
    for nn in PARTS:
        for p in avant('parties/%s/inventaire.json' % nn)['pages']:
            out[(nn, p['page'])] = p
    return out


ACCUEIL_CAB = ('26b', 'F26.22-R13.1-accueil-proprietaire')
# remplaçantes posées à la main : page « modèle » de la table, accueil pour le menu de référence d'un cabinet
FIXEES = {
    ('13', 'R13.1-accueil-proprietaire'): ACCUEIL_CAB,
    ('13', 'R13.3-dossiers-proprietaire'): ('26b', 'F26.22-R13.3-dossiers-proprietaire'),
    ('03', 'R3.5-menu-du-cabinet-version-des-regles'): ACCUEIL_CAB,
    ('21', 'R21.1-menu-du-cabinet-donnees-personnelles'): ACCUEIL_CAB,
    ('25', 'R25.2-menu-du-cabinet-assistance-de-piliqi'): ACCUEIL_CAB,
    ('15', 'R15.1-echanges-consultation'): ('15', 'R15.1-echanges-du-dossier'),
}


class Remplacements:
    def __init__(self):
        self.neuf = pages_nouveau()
        self.vieux = pages_avant()
        self.parties_pages = sorted(k for k in self.vieux if k not in self.neuf)
        self.src_v = {}
        for nn in PARTS:
            for n, f in avant('parties/%s/sources.json' % nn).items():
                self.src_v[(nn, n)] = rel_ec(f)
        self.src_n = {}
        for nn in PARTS:
            for n, f in sources_presentes(nn).items():
                self.src_n.setdefault(rel_ec(f), (nn, n))
        rows = table()
        self.vers = {}
        self.variantes = {}
        for r in rows:
            chemins = [r['page_vivante']] + r['variantes_a_corriger'].split() + r['variantes_figees'].split()
            for c in chemins:
                self.variantes.setdefault(c, []).extend(chemins)
            if r['sorte'] == 'retirer':
                m = re.search(r'Lien à porter vers : (images-[^\s"]+?\.html)', r['quoi_faire'])
                if m:
                    for c in chemins:
                        self.vers[c] = m.group(1)
        self.comment = {}
        self.carte = {k: self._resoudre(k) for k in self.parties_pages}
        for k, v in FIXEES.items():
            assert k in self.carte, k
            assert v is None or v in self.neuf, v
            self.carte[k] = v
            self.comment[k] = 'fixée'

    def _page_de_chemin(self, c):
        """Page présente du moteur qui sert ce fichier, ou une de ses variantes."""
        for x in [c] + self.variantes.get(c, []):
            if x in self.src_n:
                return self.src_n[x]
        return None

    def _resoudre(self, k):
        c = self.vers.get(self.src_v.get(k))
        vus = set()
        while c and c not in vus:
            vus.add(c)
            p = self._page_de_chemin(c)
            if p and p[0] != commun.PARTIE_ROLES:
                self.comment[k] = 'table'
                return p
            c2 = self.vers.get(c)
            if not c2:
                break
            c = c2
        p = self._proche(k)
        self.comment[k] = 'proche' if p else 'aucune'
        return p

    def _proche(self, k):
        """Page présente la plus proche : même partie, même compte, même écran de préférence, titre et nom ressemblants."""
        v = self.vieux[k]
        nn = k[0]
        cands = [(kk, p) for kk, p in self.neuf.items()
                 if kk[0] == nn and commun.meme_compte(p['compte'], v['compte']) and p['ecran'] == v['ecran']]
        if not cands:
            cands = [(kk, p) for kk, p in self.neuf.items()
                     if p['ecran'] == v['ecran'] and commun.meme_compte(p['compte'], v['compte']) and kk[0] != commun.PARTIE_ROLES]
        if not cands:
            return None

        def note(x):
            kk, p = x
            return (difflib.SequenceMatcher(None, k[1], kk[1]).ratio()
                    + difflib.SequenceMatcher(None, v['titre'], p['titre']).ratio()
                    - (0.3 if p['a_fenetre'] and not v['a_fenetre'] else 0))
        return max(sorted(cands), key=note)[0]

    def resoudre(self, nn, page):
        """(mm, page) présente pour la cible (nn, page) ; None si rien."""
        if (nn, page) in self.neuf:
            return nn, page
        return self.carte.get((nn, page))
