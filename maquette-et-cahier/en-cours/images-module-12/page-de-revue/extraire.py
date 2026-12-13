"""Lit l'index et les pages de images-module-12 et écrit donnees.json."""
import html
import json
import os
import re
import sys

DOSSIER = sys.argv[1]
s = open(os.path.join(DOSSIER, 'index.html'), encoding='utf-8').read()


def txt(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()


GENERIQUE = ('Ajout · l’écran existant garde son aspect', 'Ajout · seule la partie encadrée est nouvelle', 'Correction proposée · ce qui est faux sur l’écran existant, et non manquant')
POINT = re.compile(r'^(Ajout|Nouveau|Correction proposée|Contradiction|Décision de l’éditeur du 12/12/2026|D\d+|R\d+|F12\.\d+) · ')
IDS = {'Écrans nouveaux': 'g-nouveaux', 'Ajouts aux écrans existants': 'g-ajouts', 'Corrections proposées': 'g-corrections', 'Contradictions': 'g-contradictions'}
morceaux = re.split(r'<h2 class="groupe">(.*?)</h2>', s)
groupes = []
for i in range(1, len(morceaux), 2):
    titre, corps = txt(morceaux[i]), morceaux[i + 1]
    ecrans = []
    for em in re.finditer(r'<section class="ecran" id="([^"]+)">(.*?)</section>', corps, re.S):
        eid, b = em.group(1), em.group(2)
        h3 = txt(re.search(r'<h3>(.*?)</h3>', b, re.S).group(1))
        marque = txt(re.search(r'<span class="etiquette">(.*?)</span>', b).group(1))
        marque = 'Nouvel écran' if marque == 'Nouveau' else marque
        desc = re.search(r'<p>(.*?)<a href=', b, re.S)
        phrase = txt(desc.group(1)) if desc else ''
        page = open(os.path.join(DOSSIER, eid + '.html'), encoding='utf-8').read()
        m = re.search(r'<ul class="annotation__liste">(.*?)</ul>', page, re.S)
        lis = [txt(x) for x in re.findall(r'<li>(.*?)</li>', m.group(1), re.S)] if m else []
        points, qpoints, notes, qs = [], [], [], []
        for l in lis:
            if l.startswith(GENERIQUE):
                continue
            mc = re.match(r'^C12\.(\d+), proposition a : (.*)$', l)
            if mc:
                cle = 'C12.' + mc.group(1)
                if cle not in qs:
                    qs.append(cle)
                qpoints.append(cle + ', choix par défaut a : ' + mc.group(2).split(' Cette page va contre')[0])
                continue
            mq = re.match(r'^(Q12\.\d+)', l)
            if mq:
                if mq.group(1) not in qs:
                    qs.append(mq.group(1))
                if 'choix par défaut' in l:
                    qpoints.append(l)
                else:
                    notes.append(l)
            elif POINT.match(l):
                points.append(l)
            else:
                notes.append(l)
        if notes:
            phrase = (phrase + ' ' + ' '.join(notes)).strip()
        assert points, eid
        ecrans.append(dict(id=eid, titre=h3, marque=marque, q=qs, phrase=phrase, orig=None,
                           points=points, qpoints=qpoints))
    groupes.append(dict(id=IDS[titre], titre=titre, ecrans=ecrans))
json.dump(groupes, open('donnees.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(groupes), sum(len(g['ecrans']) for g in groupes),
      sum(len(e['points']) for g in groupes for e in g['ecrans']),
      sum(len(e['qpoints']) for g in groupes for e in g['ecrans']))
