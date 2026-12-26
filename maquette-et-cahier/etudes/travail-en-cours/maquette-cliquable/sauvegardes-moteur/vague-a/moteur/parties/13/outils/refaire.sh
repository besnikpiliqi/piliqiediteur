cd /tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur
python3 -I parties/13/outils/generer.py
python3 -I - <<'P'
import json
f='parties/13/decisions.json'
d=json.load(open(f))
cl=[]
for e in d['elements']:
    c=e.pop('classe',None)
    if c: cl.append([e['page'],e['index'],c])
    # sortie du générateur : déjà dans l'ordre de l'inventaire courant, w16_realigne ne doit pas la déplacer (lot W24)
    e['w16']='généré'
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
json.dump(cl,open('parties/13/outils/classes.json','w'))
P
python3 -I parties/13/outils/w15.py
python3 -I ../outils/w16_realigne.py 13 >/dev/null
python3 -I parties/13/outils/w16.py
python3 -I ../../etude-w20/outils/integrer.py appliquer 13 >/dev/null
python3 -I construire.py 13 2>&1 | tail -15
python3 -I verifier.py 13 2>&1 | tail -40
