"""Liste les fichiers de la publication à envoyer : ceux dont le contenu (sha256) a changé depuis la dernière publication.

Usage :  python3 -I a_publier.py <dossier>            écrit la liste JSON (pour `files`) sur la sortie
         python3 -I a_publier.py <dossier> --publie   après une publication réussie : retient l'état envoyé
L'état envoyé est gardé dans <dossier>/../etat-publie-<nom du dossier>.json (hors du dossier, que assembler.py vide).
"""
import hashlib
import json
import os
import sys


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    dest = os.path.abspath(sys.argv[1])
    etat_p = os.path.join(os.path.dirname(dest), 'etat-publie-%s.json' % os.path.basename(dest))
    fichiers = [x['path'] for x in json.load(open(os.path.join(dest, 'fichiers.json'), encoding='utf8'))]
    courant = {f: sha(os.path.join(dest, f)) for f in fichiers}
    if '--publie' in sys.argv:
        ancien = json.load(open(etat_p, encoding='utf8')) if os.path.isfile(etat_p) else {}
        ancien.update(courant)
        with open(etat_p, 'w', encoding='utf8') as o:
            json.dump(ancien, o, indent=0, sort_keys=True)
        print('état publié retenu : %d fichiers' % len(ancien))
        return
    ancien = json.load(open(etat_p, encoding='utf8')) if os.path.isfile(etat_p) else {}
    envoi = [{'path': f} for f in fichiers if ancien.get(f) != courant[f]]
    print(json.dumps(envoi, ensure_ascii=False))


if __name__ == '__main__':
    main()
