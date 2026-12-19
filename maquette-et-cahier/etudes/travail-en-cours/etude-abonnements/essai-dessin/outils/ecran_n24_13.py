"""Essai : écran nouveau N24.13-passer-a-l-annee-fenetre, ébauche faite pour essayer la porte (pas le dessin final) : bande vidée,
« Nouvel écran » puis la ligne du plan ; fenêtre « Passer à l'année » avec les textes de nouveaux_ecrans, posée en tête de l'écran.
Usage : python3 -I ecran_n24_13.py <dossier en-cours de la copie>"""
import html
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = os.path.abspath(sys.argv[1]) + '/'
if os.path.normpath(EC).startswith(os.path.normpath(R + 'maquette')):
    raise SystemExit('copie hors de la maquette seulement')
REL = 'images-module-24/N24.13-passer-a-l-annee-fenetre.html'
PLAN = json.load(open(R + 'etude-abonnements/plan.json', encoding='utf-8'))
x = next(p for p in PLAN['lots']['AB1'] if p['page'] == REL)
n = next(p for p in PLAN['nouveaux_ecrans'] if p['page'] == REL)
t = open(EC + REL, encoding='utf-8').read()
m = re.search(r'(<ul class="annotation__liste">)(.*?)(</ul></aside>)', t, re.S)
premiere = re.search(r'première ligne de bande « Nouvel écran · (.*?) », puis', x['facon_texte']).group(1)
lis = '<li><b class="marque marque--nouveau">Nouvel écran</b> · %s</li>' % premiere
for ch in x['changements']:
    lab, reste = ch['bande'].split(' · ', 1)
    lis += '<li><b>%s</b> · %s</li>' % (lab, reste)
t = t[:m.start(2)] + lis + t[m.end(2):]
tx = n['textes']
fen = ('<section aria-label="%s" class="p24-carte"><div class="p24-carte__tete"><div class="p24-carte__id"><div><h2>%s</h2></div></div></div>'
       % (html.escape(tx[0]), html.escape(tx[0]))
       + ''.join('<p class="p24-sous">%s</p>' % html.escape(s) for s in tx[1:5])
       + '<label class="p24-sous">%s <input type="text" inputmode="numeric" autocomplete="one-time-code"></label>' % html.escape(tx[5])
       + '<div class="p24-btns"><a class="bouton bouton--secondaire" href="#">%s</a><a class="bouton bouton--principal" href="#">%s</a></div></section>'
       % (html.escape(tx[6]), html.escape(tx[7])))
cle = '<div class="lx-page"><div class="p24-sec">'
if t.count(cle) != 1:
    raise SystemExit('emplacement introuvable')
t = t.replace(cle, cle + fen)
open(EC + REL, 'w', encoding='utf-8').write(t)
print('écrit :', REL)
