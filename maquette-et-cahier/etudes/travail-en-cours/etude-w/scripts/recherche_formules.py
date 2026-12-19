"""Recherche, sur toute la maquette (hors depart-* et essai-factures-recues/), des pages dont l'écran parle du prix de
l'abonnement ou des formules, aujourd'hui (étude W). Sortie : ../o-recherche-formules.txt"""
import json
import os
import re
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w/scripts')
from lire import lire, ecran, EC
from facons import facon
MOTIF = re.compile(r'Prix fictif|49,00 € HT|58,80 €|53,17 €|Un seul prix|un seul prix|par établissement ouvert|par établissement et par mois|'
                   r'par établissement compté|formule Légère|formule Étendue|formule Complète|Légère|Étendue, 29|Établissements comptés|'
                   r'tout compris|54,00 € HT|Espace du cabinet\s+\d|limite de factures|factures au-delà')
D = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/etudes/formules/pages-a-redessiner.json', encoding='utf-8'))
BROUILLON = {p['page'] for e in D['ecrans'] for p in e['pages']}
out = []
for racine, dirs, fichiers in os.walk(EC):
    for f in fichiers:
        if not f.endswith('.html') or f.startswith('depart-') or f == 'index.html':
            continue
        rel = os.path.relpath(os.path.join(racine, f), EC)
        if rel.startswith('essai-factures-recues/'):
            continue
        s = ecran(lire(rel))
        ms = sorted({m.group(0) for m in MOTIF.finditer(s)})
        if ms:
            ex = []
            for m in MOTIF.finditer(s):
                ex.append(s[max(0, m.start() - 90):m.start() + 130])
                if len(ex) >= 2:
                    break
            out.append((rel, ms, rel in BROUILLON, facon(rel)[1], ex))
out.sort()
with open('/tmp/claude-0/s/776445562285/scratchpad/etude-w/o-recherche-formules.txt', 'w', encoding='utf-8') as o:
    o.write('Recherche du 15/12/2026 sur l’arbre de travail : %d pages ; dans la liste des brouillons : %d ; hors liste : %d\n'
            % (len(out), sum(1 for x in out if x[2]), sum(1 for x in out if not x[2])))
    for rel, ms, b, fa, ex in out:
        o.write('%s | %s | %s | façon %s\n' % (rel, 'brouillon' if b else 'HORS LISTE', ', '.join(ms), fa))
        for e in ex:
            o.write('    · %s\n' % e)
