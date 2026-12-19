import json, os, re

BASE = '/tmp/claude-0/s/776445562285/scratchpad/consolidation'
ORIG = BASE + '/D-travail'
NOUV = BASE + '/nouveau'
JOUR = BASE + '/journal'


def S(*ids, editeur=False):
    m = "(décision de Claude, option recommandée, 19/12/2026, " + ", ".join(ids)
    if editeur:
        m += ", question posée à l'éditeur"
    return m + ")"


def addm(text, m):
    """Ajoute la mention m à la fin de la ligne, avant sa ponctuation finale."""
    for end in (' ;', ' :', '.', ';', ':'):
        if text.endswith(end):
            return text[: -len(end)] + ' ' + m + end
    return text + ' ' + m


def sub(text, old, new):
    assert text.count(old) == 1, (old, text.count(old), text[:80])
    return text.replace(old, new)


class Fichier:
    def __init__(self, nom):
        self.nom = nom
        with open(f'{ORIG}/orig-{nom}', encoding='utf-8') as fh:
            data = fh.read()
        assert data.endswith('\n')
        self.lignes = data[:-1].split('\n')
        self.ops = {}
        self.inserts = {}

    def l(self, n):
        return self.lignes[n - 1]

    def check(self, n, debut):
        assert self.l(n).startswith(debut), (self.nom, n, self.l(n)[:80], debut)

    def rep(self, n, nouvelles, ids, disparait='', debut=None):
        if debut:
            self.check(n, debut)
        if isinstance(nouvelles, str):
            nouvelles = [nouvelles]
        assert n not in self.ops
        self.ops[n] = ('rep', nouvelles, ids, disparait)

    def dele(self, n, ids, disparait, debut=None):
        if debut:
            self.check(n, debut)
        assert n not in self.ops
        self.ops[n] = ('del', None, ids, disparait)

    def ins(self, n, nouvelles, ids):
        if isinstance(nouvelles, str):
            nouvelles = [nouvelles]
        self.inserts.setdefault(n, []).append((nouvelles, ids))

    def build(self):
        out = []
        anciennes = []
        nsa = []
        for i, txt in enumerate(self.lignes, start=1):
            op = self.ops.get(i)
            if op is None:
                out.append(txt)
                anciennes.append({"ligne": i, "etat": "inchangée", "nouvelle": f"{self.nom}:{len(out)}", "S": [], "disparait": ""})
            elif op[0] == 'rep':
                _, nl, ids, disp = op
                first = len(out) + 1
                for k, t in enumerate(nl):
                    out.append(t)
                    if k > 0:
                        nsa.append({"nouvelle": f"{self.nom}:{len(out)}", "S": ids})
                anciennes.append({"ligne": i, "etat": "réécrite", "nouvelle": f"{self.nom}:{first}", "S": ids, "disparait": disp})
            elif op[0] == 'del':
                _, _, ids, disp = op
                anciennes.append({"ligne": i, "etat": "supprimée", "nouvelle": None, "S": ids, "disparait": disp})
            for nl, ids in self.inserts.get(i, []):
                for t in nl:
                    out.append(t)
                    nsa.append({"nouvelle": f"{self.nom}:{len(out)}", "S": ids})
        texte = '\n'.join(out) + '\n'
        os.makedirs(NOUV, exist_ok=True)
        os.makedirs(JOUR, exist_ok=True)
        with open(f'{NOUV}/{self.nom}', 'w', encoding='utf-8') as fh:
            fh.write(texte)
        j = {"fichier": self.nom, "anciennes": anciennes, "nouvelles_sans_ancienne": nsa}
        with open(f'{JOUR}/{self.nom}.json', 'w', encoding='utf-8') as fh:
            json.dump(j, fh, ensure_ascii=False, indent=1)
        return texte
