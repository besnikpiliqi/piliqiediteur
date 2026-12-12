#!/usr/bin/env python3
"""Assemble la page d'essai : styles et coque des écrans de la partie 9, puis l'écran à manipuler."""
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
SOURCE = Path('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-09/N9.4-facture-recue-a-traiter.html')
SORTIE = ICI / 'apercu' / 'factures-recues-essai.html'

s = SOURCE.read_text(encoding='utf-8')
tete = s[:s.index('<body')]
styles = ''.join(m.group(0) for m in re.finditer(r'<style id="[^"]+">.*?</style>', tete, flags=re.S))
if styles.count('<style') != 6:
    sys.exit('styles inattendus : %d' % styles.count('<style'))

corps = s[s.index('<body'):]
entete = re.search(r'<header class="top">.*?</header>', corps, flags=re.S).group(0)
menu = re.search(r'<nav aria-label="Menu principal" class="side" id="side">.*?</nav>', corps, flags=re.S).group(0)

# Le menu « Achats » n'a plus d'entrée « Factures reçues » (décision de l'éditeur du 12/12/2026).
avant = len(menu)
menu = re.sub(r'<div class="ajout ajout--menu ajout--sans-marge" data-etiquette="Ajout">.*?</div>', '', menu, flags=re.S)
if len(menu) == avant or 'Factures reçues' in menu:
    sys.exit('entrée « Factures reçues » non retirée')
menu = menu.replace('class="ni on"', 'class="ni"')
cible = 'class="ni" data-a="go" data-r=\'{"v":"m","g":"MTR","t":"achats"}\''
if menu.count(cible) != 1:
    sys.exit('entrée « Factures d’achat » introuvable')
menu = menu.replace(cible, 'class="ni on" aria-current="page" data-a="go" data-r=\'{"v":"m","g":"MTR","t":"achats"}\'')

modele = (ICI / 'modele.html').read_text(encoding='utf-8')
for cle, val in (('{{STYLES}}', styles), ('{{ENTETE}}', entete), ('{{MENU}}', menu)):
    if modele.count(cle) != 1:
        sys.exit('repère absent : ' + cle)
    modele = modele.replace(cle, val)

SORTIE.parent.mkdir(exist_ok=True)
SORTIE.write_text(modele, encoding='utf-8')
print(SORTIE, len(modele.encode('utf-8')), 'octets')
