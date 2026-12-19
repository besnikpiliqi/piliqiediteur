# Moteur : applique un plan à un fichier d'origine, écrit le nouveau fichier et son journal.
import json, sys, os
BASE = '/tmp/claude-0/s/776445562285/scratchpad/consolidation'
ORIG = BASE + '/groupeC/orig-'
NEW = BASE + '/nouveau/'
JOUR = BASE + '/journal/'

def M(*S, editeur=False):
    s = ', '.join(S)
    if editeur:
        return f"(décision de Claude, option recommandée, 19/12/2026, {s}, question posée à l'éditeur)"
    return f"(décision de Claude, option recommandée, 19/12/2026, {s})"

class Plan:
    def __init__(self, fichier):
        self.f = fichier
        with open(ORIG + fichier, encoding='utf-8') as h:
            self.lignes = h.read().split('\n')
        if self.lignes[-1] == '':
            self.lignes.pop(); self.fin_nl = True
        else:
            self.fin_nl = False
        self.rep = {}   # n -> (texte, S, disparait)
        self.dele = {}  # n -> (S, disparait, remplacee_par)
        self.ins = {}   # n -> [(texte, S)]  insérées après l'ancienne ligne n
    def L(self, n):
        return self.lignes[n-1]
    def sub(self, n, paires, S, disp=''):
        t = self.rep[n][0] if n in self.rep else self.L(n)
        Sx = self.rep[n][1] if n in self.rep else []
        dx = self.rep[n][2] if n in self.rep else ''
        for old, new in paires:
            c = t.count(old)
            assert c == 1, (self.f, n, old, c)
            t = t.replace(old, new)
        self.rep[n] = (t, Sx + [s for s in S if s not in Sx], (dx + ' ; ' + disp).strip(' ;') if disp else dx)
    def full(self, n, texte, S, disp=''):
        self.rep[n] = (texte, S, disp)
    def supprimer(self, n, S, disp='', par=None):
        self.dele[n] = (S, disp, par)
    def ajouter(self, apres, texte, S):
        self.ins.setdefault(apres, []).append((texte, S))
    def construire(self):
        sortie = []
        anciennes = []
        nouvelles = []
        for i, l in enumerate(self.lignes, start=1):
            if i in self.dele:
                S, disp, par = self.dele[i]
                anciennes.append({"ligne": i, "etat": "supprimée", "nouvelle": None, "S": S, "disparait": disp, **({"remplacee_par": par} if par else {})})
            elif i in self.rep:
                t, S, disp = self.rep[i]
                assert t != l, (self.f, i)
                sortie.append(t)
                anciennes.append({"ligne": i, "etat": "réécrite", "nouvelle": f"{self.f}:{len(sortie)}", "S": S, "disparait": disp})
            else:
                sortie.append(l)
                anciennes.append({"ligne": i, "etat": "inchangée", "nouvelle": f"{self.f}:{len(sortie)}", "S": [], "disparait": ""})
            for t, S in self.ins.get(i, []):
                sortie.append(t)
                nouvelles.append({"nouvelle": f"{self.f}:{len(sortie)}", "S": S})
        carte = {a['ligne']: a['nouvelle'] for a in anciennes if a['nouvelle']}
        for a in anciennes:
            if 'remplacee_par' in a:
                par = a.pop('remplacee_par')
                if isinstance(par, int):
                    par = carte[par]
                a['disparait'] = a['disparait'] + ' ; repris à ' + par
        texte = '\n'.join(sortie) + ('\n' if self.fin_nl else '')
        with open(NEW + self.f, 'w', encoding='utf-8') as h:
            h.write(texte)
        j = {"fichier": self.f, "anciennes": anciennes, "nouvelles_sans_ancienne": nouvelles}
        with open(JOUR + self.f + '.json', 'w', encoding='utf-8') as h:
            json.dump(j, h, ensure_ascii=False, indent=1)
        # contrôles
        nouv = texte.split('\n')
        if self.fin_nl: nouv = nouv[:-1]
        assert len(anciennes) == len(self.lignes)
        for a in anciennes:
            if a['nouvelle']:
                k = int(a['nouvelle'].split(':')[1])
                if a['etat'] == 'inchangée':
                    assert nouv[k-1] == self.lignes[a['ligne']-1]
                else:
                    assert nouv[k-1] == self.rep[a['ligne']][0]
        couvert = {int(a['nouvelle'].split(':')[1]) for a in anciennes if a['nouvelle']} | {int(x['nouvelle'].split(':')[1]) for x in nouvelles}
        assert couvert == set(range(1, len(nouv)+1)), (self.f, sorted(set(range(1,len(nouv)+1)) - couvert))
        print(self.f, 'lignes', len(self.lignes), '->', len(nouv), '| réécrites', len(self.rep), '| supprimées', len(self.dele), '| ajoutées', len(nouvelles))
