"""Passe C : mesure de chaque texte visé par les règles de la passe dans tous ses états (outils/etats.js : repos, survol, focus,
appui ; clair et sombre ; 1 280 px), sur la page du commit de base et sur la page que palette_c.py calcule depuis lui. Rien n'est
écrit dans la maquette : les pages se posent dans passe-c/tmp/, effacé après chaque lot.

Usage : python3 -I outils/etats.py [--base <commit>] [--sortie <fichier.json>] (--tout | <page> [<page> …])
  --tout : toutes les pages de la liste (--galeries-des-lots-v), hors galeries (pages à leur place, pages à part, copies)
Variables : LOT (pages par lot, 120), PROCS (processus Chromium, 4).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

PC = '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/'
sys.path.insert(0, PC)
sys.path.insert(0, PC + 'outils')
import palette_c as C  # noqa: E402
import mesurer  # noqa: E402

JS = PC + 'outils/etats.js'
LOT = int(os.environ.get('LOT', '120'))
PROCS = int(os.environ.get('PROCS', '4'))
PREFIXES = (':root[data-theme="dark"] ', ':root:not([data-theme="light"]) ')


def selecteurs():
    """Sélecteurs des éléments que les règles de la passe visent (préfixe sombre ôté ; « :hover » ôté), sans « body »."""
    out = []
    for rg in C.REGLES:
        sels = [rg['sel']] + [s for s, d in rg['autres']]
        if rg['apres'] and not rg['apres'].startswith('@'):
            sels.append(rg['apres'].split('{')[0])
        for s in sels:
            for p in PREFIXES:
                if s.startswith(p):
                    s = s[len(p):]
            s = s.replace(':hover', '')
            if s != 'body' and '[style=' not in s and s not in out:
                out.append(s)
    return out


def option(nom, defaut):
    if nom in sys.argv:
        i = sys.argv.index(nom)
        v = sys.argv[i + 1]
        del sys.argv[i:i + 2]
        return v
    return defaut


def main():
    base_commit = option('--base', 'c88b3302')
    sortie = option('--sortie', PC + 'tmp/etats.json')
    L, _ = C.option_lots_v(['--galeries-des-lots-v'], C.liste())
    origine = {x['page']: x['origine'] for x in L['a_part']}
    origine.update({x['copie']: x['source'] for x in L['copies']})
    if '--tout' in sys.argv:
        pages = sorted(set(L['en_place']) | set(origine))
    else:
        pages = sys.argv[1:]
    base = C.git(base_commit)
    ps_suiv = {x['page']: x for x in C.pages_suivies()['suivies']}
    sels = selecteurs()
    res = {}
    t0 = time.time()
    for i in range(0, len(pages), LOT):
        lot = pages[i:i + LOT]
        a_ecrire, sig, _, _ = C.calculer(L, base, set(lot), ps_suiv)
        d = tempfile.mkdtemp(dir=PC + 'tmp/') + '/'
        try:
            items = []
            for rel in lot:
                if rel not in a_ecrire:
                    continue
                o = origine.get(rel, rel)
                fa, fb = d + 'p/' + rel, d + 'a/' + o
                for f, txt, r in ((fa, a_ecrire[rel][0], rel), (fb, base(o), o)):
                    os.makedirs(os.path.dirname(f), exist_ok=True)
                    with open(f, 'w', encoding='utf-8') as h:
                        h.write(txt)
                    mesurer.lier_ressources(r, txt, d + ('p/' if f == fa else 'a/'))
                items.append([rel, fa, fb, sels])
            parts = [items[k::PROCS] for k in range(PROCS)]
            jobs = []
            for k, part in enumerate(parts):
                if part:
                    lf, sf = d + 'liste-%d.json' % k, d + 'sortie-%d.json' % k
                    json.dump(part, open(lf, 'w', encoding='utf-8'))
                    jobs.append((lf, sf))

            def lancer(j):
                r = subprocess.run(['node', JS, j[0], j[1]], capture_output=True, text=True,
                                   env=dict(os.environ, NODE_PATH=mesurer.NODE_PATH))
                if r.returncode != 0:
                    raise RuntimeError('etats.js : ' + (r.stderr or r.stdout)[-600:])
                return json.load(open(j[1], encoding='utf-8'))
            with ThreadPoolExecutor(len(jobs)) as ex:
                for r in ex.map(lancer, jobs):
                    res.update(r)
        finally:
            shutil.rmtree(d, ignore_errors=True)
        print('  états : %d / %d pages (%.0f s)' % (len(res), len(pages), time.time() - t0), flush=True)
    with open(sortie, 'w', encoding='utf-8') as f:
        json.dump({'base': base_commit, 'selecteurs': sels, 'etats': res}, f, ensure_ascii=False)
    print('écrit : %s (%d pages)' % (sortie, len(res)))


if __name__ == '__main__':
    main()
