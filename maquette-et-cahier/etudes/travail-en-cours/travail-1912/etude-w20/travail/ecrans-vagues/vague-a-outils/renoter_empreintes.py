"""Renote sur le commit 9e5a6807 les empreintes « avant dessin » de W27 et de W28 qui en diffèrent (questions.md Q8).

Une empreinte ne se renote que si le fichier d'aujourd'hui est, octet pour octet, celui du commit
(`git show 9e5a6807:maquette-et-cahier/en-cours/<chemin>`) ; sinon elle reste et la raison s'écrit.
Forme gardée : json.dumps(ensure_ascii=False, indent=0), mêmes clés dans le même ordre, sans saut de ligne final.
Écrit sous le verrou des portes (verif/porte.lock), une copie d'avant gardée dans
travail/ecrans-vagues/copies-avant/prep-dessin/ (sans jamais l'écraser).

Contrôle aussi travail/ecrans-vagues/empreintes-w29-avant-dessin.json : chaque variante figée des lots de la
vague A (W29a à W29j, W27i ; champ `figees` des pages à corriger) doit y avoir l'empreinte de son fichier
d'aujourd'hui. Ce fichier-là n'est jamais réécrit ici.

Lancer : python3 -I renoter_empreintes.py [--essai]   (--essai : rien n'est écrit)
"""
import fcntl
import hashlib
import json
import os
import shutil
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
MAQ = R + 'maquette'
REV = '9e5a6807'
PREFIXE = 'maquette-et-cahier/en-cours/'
SOURCES = [W + 'travail/W27/empreintes-avant-dessin.json', W + 'travail/W28/empreintes-avant-dessin.json']
W29 = W + 'travail/ecrans-vagues/empreintes-w29-avant-dessin.json'
COPIES = W + 'travail/ecrans-vagues/copies-avant/prep-dessin/'
VERROU = W + 'verif/porte.lock'
LOTS_A = ['W29%s' % x for x in 'abcdefghij'] + ['W27i']


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git(chemin):
    r = subprocess.run(['git', '-C', MAQ, 'show', '%s:%s%s' % (REV, PREFIXE, chemin)], capture_output=True, timeout=120)
    return r.stdout if r.returncode == 0 else None


def forme(d):
    return json.dumps(d, ensure_ascii=False, indent=0)


def main():
    essai = '--essai' in sys.argv
    ok = True
    with open(VERROU, 'a') as verrou:
        fcntl.flock(verrou, fcntl.LOCK_EX)
        for f in SOURCES:
            brut = open(f, encoding='utf-8').read()
            d = json.loads(brut)
            if forme(d) != brut:
                print('%s : forme inattendue, rien n’est écrit' % f)
                ok = False
                continue
            changees = []
            for chemin, notee in d.items():
                g = git(chemin)
                if g is None:
                    print('  %s : absente du commit %s, laissée (%s)' % (chemin, REV, notee[:12]))
                    continue
                if notee == sha(g):
                    continue
                actuel = open(EC + chemin, 'rb').read() if os.path.exists(EC + chemin) else None
                if actuel != g:
                    print('  %s : fichier d’aujourd’hui différent du commit %s, empreinte laissée (%s)' % (chemin, REV, notee[:12]))
                    ok = False
                    continue
                changees.append((chemin, notee, sha(g)))
                d[chemin] = sha(g)
            print('%s : %d empreinte(s) renotée(s)%s' % (f[len(W):], len(changees), ' (essai : rien n’est écrit)' if essai else ''))
            for chemin, a, b in changees:
                print('  %s : %s… → %s…' % (chemin, a[:12], b[:12]))
            if changees and not essai:
                copie = COPIES + f[len(W):].replace('/', '__')
                if not os.path.exists(copie):
                    shutil.copyfile(f, copie)
                nouveau = forme(d)
                assert list(json.loads(nouveau)) == list(json.loads(brut))
                open(f + '.tmp', 'w', encoding='utf-8').write(nouveau)
                os.replace(f + '.tmp', f)
        # variantes figées de la vague A
        notees = json.load(open(W29, encoding='utf-8'))
        figees = sorted({fg for l in LOTS_A for e in json.load(open(W + 'lots/%s.json' % l, encoding='utf-8'))['pages_a_corriger']
                         for fg in e.get('figees', [])})
        mauvaises = []
        for fg in figees:
            if fg not in notees:
                mauvaises.append('%s : sans empreinte' % fg)
            elif notees[fg] != sha(open(EC + fg, 'rb').read()):
                mauvaises.append('%s : empreinte %s… différente du fichier d’aujourd’hui' % (fg, notees[fg][:12]))
        print('empreintes-w29-avant-dessin.json : %d variante(s) figée(s) de la vague A, %d juste(s), %d à revoir'
              % (len(figees), len(figees) - len(mauvaises), len(mauvaises)))
        for m in mauvaises:
            print('  ' + m)
        ok = ok and not mauvaises
    sys.exit(0 if ok else 1)


main()
