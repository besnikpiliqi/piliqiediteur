"""Compte les éléments cliqués avec succès (départ, élément) dans les relevés de clics, liens à part des boutons,
et compare essai.html et page.html (arrivée, rôle, fenêtre, bulle sans les accents mal décodés)."""
import json
import re
import sys

D = sys.argv[1]
lots = ['', 'b-', 'c-']
el_ok = {}
cas_total = 0
ecarts = []
for l in lots:
    e = json.load(open(D + '/clics-' + l + 'essai.json', encoding='utf8'))
    p = json.load(open(D + '/clics-' + l + 'page.json', encoding='utf8'))
    cas_total += len(e)
    for a, b in zip(e, p):
        ka = (a['depart'], tuple(a['etapes']))
        if (a['depart'], a['arrivee'], a['role_apres'], a['fenetre_apres'], bool(a['bulle'])) != (b['depart'], b['arrivee'], b['role_apres'], b['fenetre_apres'], bool(b['bulle'])):
            ecarts.append((a['depart'], a['arrivee'], b['arrivee']))
        for et in a['etapes']:
            m = re.match(r'clic ok : (A|BUTTON) « (.*?) » href=(\S+) essai=(\S+)', et)
            if m:
                el_ok[(a['depart'], m.group(1), m.group(2), m.group(3))] = m.group(4)
liens = [k for k in el_ok if k[0] and k[1] == 'A']
boutons = [k for k in el_ok if k[1] == 'BUTTON']
print('cas joués par page servie :', cas_total)
print('éléments distincts cliqués avec succès :', len(el_ok), '; liens <a href> :', len(liens), '; boutons :', len(boutons))
print('boutons :', sorted(set(el_ok[k] for k in boutons)))
print('écarts essai/page :', len(ecarts), ecarts[:5])
