"""Défaut 3 de travail/plan-finitions/verification-1.md : ôte les accents graves autour des citations des textes du
découpage (decoupage/*.json), seule forme admise fichier.md:N (CONSIGNES.md, « Citations »). Un segment de code dont
tout le contenu est une citation (fichier.md:N, cahier/2/<table>.md:N ou :N) est remplacé par ce contenu ; rien
d'autre ne change (un nom de partie ou de table entre accents graves reste tel quel). Les fichiers sont relus et
réécrits dans leur forme (json, indent=1, ensure_ascii=False, fin de ligne), ce qui les redonne octet pour octet quand
rien n'y change. Écrit seulement dans <racine>/decoupage/.

Usage : python3 -I oter_accents_des_citations.py [<racine>]
"""
import glob
import json
import os
import re
import sys

P = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/outils')
import plan_commun as pc  # noqa: E402

RE_CONTENU = re.compile(r'(?:(?:cahier/2/)?[a-z0-9][a-z0-9_-]*\.md)?:\d+')


def oter(texte, compte):
    segs = pc.segments_de_code(texte)
    out, i = [], 0
    for a, z in segs:
        k = 0
        while texte[a + k] == '`':
            k += 1
        contenu = texte[a + k:z - k]
        if RE_CONTENU.fullmatch(contenu):
            out.append(texte[i:a])
            out.append(contenu)
            compte['id' if '.md' in contenu else 'abregee'] += 1
            i = z
    out.append(texte[i:])
    return ''.join(out)


def parcourir(x, compte):
    if isinstance(x, str):
        return oter(x, compte)
    if isinstance(x, list):
        return [parcourir(v, compte) for v in x]
    if isinstance(x, dict):
        return {k: parcourir(v, compte) for k, v in x.items()}
    return x


for f in sorted(glob.glob(f'{P}/decoupage/*.json')):
    brut = open(f, encoding='utf-8').read()
    d = json.loads(brut)
    assert brut == json.dumps(d, ensure_ascii=False, indent=1) + '\n', f'{f} : forme json inattendue'
    compte = {'id': 0, 'abregee': 0}
    neuf = json.dumps(parcourir(d, compte), ensure_ascii=False, indent=1) + '\n'
    if neuf != brut:
        open(f, 'w', encoding='utf-8').write(neuf)
    print(f'{os.path.basename(f)} : {compte["id"]} identifiant(s) et {compte["abregee"]} :N ôtés de leurs accents graves'
          + ('' if neuf != brut else ' (fichier inchangé)'))
