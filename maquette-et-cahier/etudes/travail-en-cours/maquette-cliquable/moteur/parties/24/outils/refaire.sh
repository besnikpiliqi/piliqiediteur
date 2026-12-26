cd /tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur
python3 -I parties/24/outils/generer.py >/dev/null
cp parties/24/decisions.json parties/24/outils/decisions.avant-reprise.json
python3 -I parties/24/outils/reprise.py 24 | tail -1
# sortie du générateur et de la reprise : déjà dans l'ordre de l'inventaire courant, w16_realigne ne doit pas la déplacer (lot W24)
python3 -I - <<'P'
import json
f='parties/24/decisions.json'
d=json.load(open(f))
for e in d['elements']:
    e.setdefault('w16','généré')
json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
P
python3 -I parties/24/outils/w14.py
python3 -I ../outils/w16_realigne.py 24 >/dev/null
python3 -I parties/24/outils/w16.py
python3 -I ../../etude-w20/outils/integrer.py appliquer 24 >/dev/null
python3 -I construire.py 24 2>&1 | tail -3
python3 -I verifier.py 24 2>&1 | tail -8
