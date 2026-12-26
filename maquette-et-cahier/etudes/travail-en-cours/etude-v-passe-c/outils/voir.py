"""Lecture d'une page de la maquette pour l'étude de la passe C (rien n'est écrit) : ses <style> sans les polices, ou les règles
dont le sélecteur suit une expression, ou un extrait du HTML autour d'un motif.

Usage : python3 -I voir.py <page> [--commit 9d3c173b] [--regles <expr>] [--html <motif> [--n 600]] [--styles]
"""
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
DEPOT = R + 'maquette'
PREF = 'maquette-et-cahier/en-cours/'


def arg(nom, d=None):
    for i, a in enumerate(sys.argv):
        if a == nom and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return d


def lire(rel, commit):
    if commit == 'travail':
        return open(DEPOT + '/' + PREF + rel, encoding='utf-8').read()
    return subprocess.run(['git', '-C', DEPOT, 'show', '%s:%s%s' % (commit, PREF, rel)], capture_output=True, text=True, check=True).stdout


def styles(t):
    out = []
    for m in re.finditer(r'(<style\b[^>]*>)(.*?)</style>', t, re.S):
        s = re.sub(r'url\(data:[^)]*\)', 'url(data:…)', m.group(2))
        s = re.sub(r'@font-face\{[^}]*\}', '', s)
        out.append((m.group(1), s))
    return out


def regles(t, expr):
    rx = re.compile(expr)
    for tete, s in styles(t):
        # règles simples et règles dans @media (un niveau)
        for m in re.finditer(r'(@media[^{]*\{)((?:[^{}]*\{[^{}]*\})*)\s*\}|([^{}@]+)\{([^{}]*)\}', s):
            if m.group(1):
                for r in re.finditer(r'([^{}]+)\{([^{}]*)\}', m.group(2)):
                    if rx.search(r.group(1)):
                        print('%s %s %s{%s}' % (tete, m.group(1).strip(), r.group(1).strip(), r.group(2).strip()))
            elif rx.search(m.group(3)):
                print('%s %s{%s}' % (tete, m.group(3).strip(), m.group(4).strip()))


def main():
    page = sys.argv[1]
    t = lire(page, arg('--commit', '9d3c173b'))
    if arg('--regles'):
        regles(t, arg('--regles'))
    if arg('--html'):
        n = int(arg('--n', '600'))
        t2 = re.sub(r'<style\b.*?</style>', '<style>…</style>', t, flags=re.S)
        t2 = re.sub(r'<svg\b.*?</svg>', '<svg/>', t2, flags=re.S)
        for m in list(re.finditer(re.escape(arg('--html')), t2))[:3]:
            print('…' + t2[max(0, m.start() - n // 3):m.start() + n] + '…\n')
    if '--styles' in sys.argv:
        for tete, s in styles(t):
            print(tete, len(s))
            print(s)


if __name__ == '__main__':
    main()
