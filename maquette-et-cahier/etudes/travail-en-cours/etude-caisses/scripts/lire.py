"""Outil de l'étude des caisses : lit les vues (écran sans la bande) de toutes les pages de la maquette (copies comprises),
par les copies des contrôles de etude-caisses/controles (cache propre). Usage : python3 -I lire.py <regex> [--main]"""
import os, re, sys, json
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-caisses/controles')
import commun as c

def toutes():
    rels = c.lister(None)
    return c.vues(None, rels, quiet=True)

if __name__ == '__main__':
    V = toutes()
    rx = re.compile(sys.argv[1])
    for p in sorted(V):
        m = c.ns(V[p].get('main', '') or '')
        if rx.search(m):
            print(p)
