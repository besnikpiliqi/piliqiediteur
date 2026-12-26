"""Vérifie les lieux fichier.md:N que la porte donne en C11, C12 et C22, contre les fichiers de sortie/ d'une racine.

Usage : python3 -I -B verifier_lieux.py RACINE SORTIE_PORTE [SORTIE_PORTE_AVANT]

1. Contenu : pour chaque lieu d'un message C11, C12 ou C22 de SORTIE_PORTE, la ligne N du fichier de sortie/ (en-tête
   compris, numérotée depuis 1) porte bien ce que dit le message :
   - C22 : le terme retiré, cité entre « » dans le message ;
   - C12 : « :n » de la règle citée (fichier:n du message) ;
   - C11 : une citation de la forme refusée que nomme le message (accents graves, `fichier.md`:N, :N, plage,
     fichier sans ligne, ou nom.md:n inconnu).
2. Décalage (avec SORTIE_PORTE_AVANT) : chaque ligne C11, C12 ou C22 de l'ancienne sortie, ses lieux décalés du nombre
   de lignes d'en-tête de leur fichier, compté ici sans l'outil (lignes jusqu'au second « --- », puis lignes vides),
   est identique à la ligne de même rang de la nouvelle ; toutes les autres lignes sont identiques, aux chemins près.
Sort en 1 au premier écart de 2, et dit le nombre de lieux justes et faux pour 1.
"""
import glob
import os
import re
import sys

sys.dont_write_bytecode = True
RACINE, SORTIE = sys.argv[1], sys.argv[2]
AVANT = sys.argv[3] if len(sys.argv) > 3 else None


def fichier_de(nom):
    """Chemin du fichier de sortie/ nommé nom (une seule partie le porte)."""
    trouves = glob.glob(f'{RACINE}/sortie/*/{glob.escape(nom)}')
    if len(trouves) != 1:
        raise SystemExit(f'fichier {nom} : {len(trouves)} trouvé(s) dans {RACINE}/sortie')
    return trouves[0]


def lignes_d_entete(chemin):
    """Lignes d'en-tête comptées sans l'outil : « --- » en ligne 1, jusqu'au « --- » suivant, puis lignes vides."""
    ls = open(chemin, encoding='utf-8').read().split('\n')
    if not ls or ls[0] != '---':
        return 0
    k = 1
    while k < len(ls) and ls[k] != '---':
        k += 1
    if k >= len(ls):
        return 0
    k += 1
    while k < len(ls) and ls[k] == '':
        k += 1
    return k


def ligne(nom, n):
    ls = open(fichier_de(nom), encoding='utf-8').read().split('\n')
    return ls[n - 1] if 1 <= n <= len(ls) else None


RE_LIEU = re.compile(r'([A-Za-z0-9_.-]+\.md):(\d+)')
FORMES = {
    'identifiant entre accents graves': lambda l: '`' in l and re.search(r'\.md:\d+', l),
    'fichier et ligne séparés': lambda l: re.search(r'\.md`:\d+', l),
    'ligne sans son fichier': lambda l: re.search(r'(^|[ (,;–-])`?:\d+', l),
    'plage': lambda l: re.search(r':\d+`?\s*[–-]\s*`?:?\d+', l),
    'fichier de thème nommé sans ligne': lambda l: re.search(r'[a-z0-9-]+\.md(?!:\d)', l),
}


def lieux_et_attendus(msg):
    """[(fichier, n, test)] des lieux d'un message C11, C12 ou C22, test(l) disant si la ligne l est juste."""
    out = []
    if '[C22]' in msg:
        terme = re.search(r'« ([^»]+) »', msg).group(1)
        reste = msg.split(' fois : ', 1)[1]
        for f, n in RE_LIEU.findall(reste):
            out.append((f, int(n), lambda l, t=terme: t in l))
    elif '[C12]' in msg:
        m = re.search(r' : (\S+):(\d+) \(([^()]+\.md):(\d+)\)$', msg)
        cite_n = m.group(2)
        out.append((m.group(3), int(m.group(4)), lambda l, c=cite_n: f':{c}' in l))
    elif '[C11]' in msg:
        if 'fichier inconnu' in msg:
            for nom, n, f, k in re.findall(r'([A-Za-z0-9_.-]+\.md):(\d+) \(([A-Za-z0-9_.-]+\.md):(\d+)\)', msg):
                out.append((f, int(k), lambda l, c=f'{nom}:{n}': c in l))
        else:
            forme = next(k for k in FORMES if k in msg)
            reste = msg.split(' : ', 1)[1]
            for f, n in RE_LIEU.findall(reste):
                out.append((f, int(n), FORMES[forme]))
    return out


def messages(chemin):
    return [l.rstrip('\n') for l in open(chemin, encoding='utf-8') if re.search(r'\[C1[12]\]|\[C22\]', l)]


justes, faux = 0, []
for msg in messages(SORTIE):
    for f, n, test in lieux_et_attendus(msg):
        l = ligne(f, n)
        if l is not None and test(l):
            justes += 1
        else:
            faux.append(f'{f}:{n} ({msg[:60]}…) : {repr(l)[:120] if l is not None else "ligne absente"}')
print(f'{SORTIE} : {justes} lieu(x) juste(s), {len(faux)} faux')
for x in faux[:40]:
    print('  FAUX', x)
if len(faux) > 40:
    print(f'  … (+{len(faux) - 40})')

if AVANT:
    va, vn = open(AVANT, encoding='utf-8').read().split('\n'), open(SORTIE, encoding='utf-8').read().split('\n')
    if len(va) != len(vn):
        raise SystemExit(f'ÉCART : {len(va)} lignes avant, {len(vn)} après')
    decalees = 0
    for a, b in zip(va, vn):
        if re.search(r'\[C1[12]\]|\[C22\]', a):
            def decaler(m):
                return f'{m.group(1)}:{int(m.group(2)) + lignes_d_entete(fichier_de(m.group(1)))}'
            if '[C12]' in a:
                a2 = re.sub(r'\(([A-Za-z0-9_.-]+\.md):(\d+)\)$', lambda m: '(' + decaler(m) + ')', a)
            elif '[C11]' in a and 'fichier inconnu' in a:
                a2 = re.sub(r'\(([A-Za-z0-9_.-]+\.md):(\d+)\)', lambda m: '(' + decaler(m) + ')', a)
            else:
                tete, reste = a.split(' fois : ' if '[C22]' in a else ' : ', 1)
                a2 = tete + (' fois : ' if '[C22]' in a else ' : ') + RE_LIEU.sub(decaler, reste)
            if a2 != b:
                raise SystemExit(f'ÉCART de décalage :\n  avant décalé : {a2[:300]}\n  nouveau      : {b[:300]}')
            decalees += 1
        elif re.sub(r'/racines/[a-z]+/', '/R/', a) != re.sub(r'/racines/[a-z]+/', '/R/', b):
            raise SystemExit(f'ÉCART hors C11, C12, C22 :\n  {a[:200]}\n  {b[:200]}')
    print(f'décalage : {decalees} ligne(s) C11, C12 ou C22 égales à l’ancienne décalée de l’en-tête de leur fichier ; '
          'toutes les autres lignes identiques')
sys.exit(1 if faux else 0)
