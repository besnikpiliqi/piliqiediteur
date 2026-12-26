"""Essai de la vérification 5 bis de la porte (outils/verif_5bis.py) hors de la maquette : chaque page est calculée par un
palette_c.py depuis un commit de la maquette (rien n'est écrit dans la maquette), mesurée dans Chromium (outils/mesurer.py) contre
la page d'avant (la page du commit, ou l'origine d'une page à part), puis vérifiée par la même fonction que la porte.

Usage :
  python3 -I outils/essai_5bis.py [--base <commit>] [--palette <palette_c.py>] [--liste <passe-c-liste.json>]
                                  [--sortie <fichier.json>] <page> [<page> …]
  --base     commit de la maquette (par défaut c88b3302)
  --palette  palette_c.py qui calcule les pages (par défaut celui de la passe ; tmp/palette_c.avant-teinte-300.py pour le cas
             refusé : la passe d'avant la correction de la teinte 300)
  --liste    liste figée de ce palette_c.py (par défaut passe-c-liste.json)
  --sortie   mesure écrite en JSON (par défaut tmp/essai-5bis-mesure.json)
Sortie : le nombre de problèmes de la vérification 5 bis puis chacun ; code 0 si aucun, 1 sinon.
"""
import importlib.util
import json
import os
import sys

PC = '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/'
sys.path.insert(0, PC)
sys.path.insert(0, PC + 'outils')
import palette_c as C  # noqa: E402
import mesurer  # noqa: E402
import verif_5bis  # noqa: E402


def option(nom, defaut):
    if nom in sys.argv:
        i = sys.argv.index(nom)
        val = sys.argv[i + 1]
        del sys.argv[i:i + 2]
        return val
    return defaut


base_commit = option('--base', 'c88b3302')
palette = option('--palette', PC + 'palette_c.py')
chemin_liste = option('--liste', PC + 'passe-c-liste.json')
sortie = option('--sortie', PC + 'tmp/essai-5bis-mesure.json')
pages = sys.argv[1:]
if not pages:
    sys.exit('aucune page')

if os.path.abspath(palette) == os.path.abspath(PC + 'palette_c.py'):
    M = C
else:
    spec = importlib.util.spec_from_file_location('palette_essaye', palette)
    M = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(M)

with open(chemin_liste, encoding='utf-8') as f:
    L = json.load(f)
L, _ = M.option_lots_v(['--galeries-des-lots-v'], L)
base = M.git(base_commit)
ps_suiv = {x['page']: x for x in M.pages_suivies()['suivies']}
ORIGINE = {x['page']: x['origine'] for x in L['a_part']}

a_ecrire, sig, _, _ = M.calculer(L, base, set(pages), ps_suiv)
if sig:
    print('signalements de palette_c.py : ' + '; '.join(sig)[:400])
sans = [p for p in pages if p not in a_ecrire]
if sans:
    sys.exit('pages que ce palette_c.py ne change pas : ' + ', '.join(sans))


def fournir(rel):
    o = ORIGINE.get(rel, rel)
    return a_ecrire[rel][0], o, base(o)


mes = mesurer.mesurer_par(pages, fournir, journal=False)
with open(sortie, 'w', encoding='utf-8') as f:
    json.dump(mes, f, ensure_ascii=False)
pb = verif_5bis.problemes(pages, mes, ORIGINE)
print('vérification 5 bis (palette %s, base %s) : %d pages mesurées, %d problèmes' % (os.path.basename(palette), base_commit,
                                                                                   len(mes), len(pb)))
for p in pb:
    print('  ' + p)
sys.exit(1 if pb else 0)
