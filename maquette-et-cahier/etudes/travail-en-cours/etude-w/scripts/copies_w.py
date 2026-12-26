"""Refait les copies d'un lot du plan W (W1, W1b, W2, W3, W6), comme etude-abonnements/scripts/copies_ab.py.

La base est le commit 7464d804 (passe C) ; la porte (verif/porte-lot-w.py --base 7464d804) compare chaque copie à ce même commit.
Dans le plan W réduit, seul W3 a des copies (les deux pages à part de R26.1).

Usage :
  python3 -I copies_w.py W3 [--essai] [--dans <dossier>] [--base <commit>]
  (--base, ajouté le 19/12/2026 pour les lots W7 et W8 : python3 -I copies_w.py W7 --base 150ac2d5 ; sans lui, 7464d804)

Pour chaque copie du lot (etude-w/plan.json, façon « copie », source lue dans « copie identique de … ») : le HTML de sa
source tel qu'il est maintenant (écran corrigé) ; dans sa bande, les <li> de la copie au commit de base, tels quels,
suivis des <li> nouveaux de la source (ceux qui ne sont pas dans la bande de la source au commit de base) ; le <title> et la
description de la copie gardés. --essai n'écrit rien ; --dans <dossier> lit et écrit dans une copie de EC hors de la maquette (essai).
Le script écrit dans la maquette : il se lance pendant le dessin du lot, quand toutes les sources du lot sont finies ; les quatre images de chaque copie se recapturent ensuite.
"""
import json
import os
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
DEPOT = R + 'maquette'
PREF = 'maquette-et-cahier/en-cours/'
EC = DEPOT + '/' + PREF
BASE = '7464d804'
PLAN = R + 'etude-w/plan.json'
ASIDE = re.compile(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', re.S)
UL = re.compile(r'(<ul\b[^>]*>)(.*?)(</ul>)', re.S)
TITRE = re.compile(r'<title>.*?</title>', re.S)
META = re.compile(r'<meta\b[^>]*name="description"[^>]*>|<meta\b[^>]*content="[^"]*"[^>]*name="description"[^>]*>')


def lis(txt):
    a = ASIDE.search(txt)
    if not a:
        return []
    m = UL.search(a.group(0))
    return re.findall(r'<li\b.*?</li>', m.group(2), re.S) if m else []


def base(rel):
    r = subprocess.run(['git', '-C', DEPOT, 'show', BASE + ':' + PREF + rel], capture_output=True, text=True)  # BASE : voir main()
    if r.returncode != 0:
        raise SystemExit('page absente du commit %s : %s' % (BASE, rel))
    return r.stdout


def copies_du_lot(lot):
    plan = json.load(open(PLAN, encoding='utf-8'))
    if lot not in plan['lots']:
        raise SystemExit('lot inconnu : %s' % lot)
    out = []
    for p in plan['lots'][lot]:
        if p['facon'] == 'copie':
            m = re.search(r'copie identique de (images-[^ ,]+\.html)', p['facon_texte'])
            if not m:
                raise SystemExit('source introuvable dans la façon de %s' % p['page'])
            out.append((p['page'], m.group(1)))
    return out


def main():
    args = sys.argv[1:]
    racine = EC
    if '--dans' in args:
        i = args.index('--dans')
        racine = os.path.abspath(args[i + 1]) + '/'
        del args[i:i + 2]
        if os.path.normpath(racine).startswith(os.path.normpath(DEPOT)):
            raise SystemExit('--dans : une copie hors de la maquette')
    if '--base' in args:
        global BASE
        i = args.index('--base')
        BASE = args[i + 1]
        del args[i:i + 2]
    essai = '--essai' in args
    lot = next((a for a in args if re.fullmatch(r'W\d+b?', a)), None)
    if lot is None:
        raise SystemExit('usage : copies_w.py W<n> [--essai] [--dans <dossier>] [--base <commit>]')
    copies = copies_du_lot(lot)
    ecrits = []
    for copie, source in copies:
        vieux = base(copie)
        src_avant = base(source)
        src = open(racine + source, encoding='utf-8').read()
        deja = {re.sub(r'\s+', ' ', x) for x in lis(src_avant)}
        nouveaux = [x for x in lis(src) if re.sub(r'\s+', ' ', x) not in deja]
        if not nouveaux:
            raise SystemExit('%s : sa source %s n’a encore aucune ligne de bande nouvelle (source pas finie ?) ; rien n’est écrit'
                             % (copie, source))
        a = ASIDE.search(vieux)
        m = UL.search(a.group(0))
        bande = a.group(0)[:m.start(2)] + m.group(2).rstrip() + ''.join(nouveaux) + a.group(0)[m.end(2):]
        neuf = ASIDE.sub(lambda _: bande, src, count=1)
        t = TITRE.search(vieux)
        if t:
            neuf = TITRE.sub(lambda _: t.group(0), neuf, count=1)
        mc = META.search(vieux)
        if mc and META.search(neuf):
            neuf = META.sub(lambda _: mc.group(0), neuf, count=1)
        print('%s ← %s : %d ligne(s) nouvelle(s) de la source' % (copie, source, len(nouveaux)))
        ecrits.append((copie, neuf))
    if essai:
        print('essai : rien n’est écrit')
        return
    for copie, neuf in ecrits:
        with open(racine + copie, 'w', encoding='utf-8') as f:
            f.write(neuf)
    print('écrit : %d copies du lot %s dans %s' % (len(ecrits), lot, racine))


if __name__ == '__main__':
    main()
