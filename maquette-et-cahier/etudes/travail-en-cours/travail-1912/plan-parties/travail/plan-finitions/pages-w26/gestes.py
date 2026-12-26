"""Boutons et liens du contenu (main et fenêtres) de chaque page rangée, hors menu, en-tête et annotation."""
import csv
import re
from collections import Counter

import lxml.html

M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier'
ICI = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-finitions/pages-w26'


def net(t):
    return re.sub(r'\s+', ' ', t or '').strip()


rows = [r for r in csv.DictReader(open(f'{ICI}/rangement.tsv', encoding='utf-8'), delimiter='\t') if r['partie'] != 'hors']
sortie = []
for r in rows:
    root = lxml.html.parse(f"{M}/{r['chemin']}").getroot()
    for x in root.xpath('//aside[contains(@class,"annotation")]|//script|//style|//template'):
        x.drop_tree()
    zones = root.xpath('//main') + root.xpath('//dialog|//*[@role="dialog"]|//*[@role="alertdialog"]')
    vus = []
    for z in zones:
        for b in z.xpath('.//button|.//a|.//input[@type="submit" or @type="button"]'):
            if any(a.tag == 'nav' for a in b.iterancestors()):
                continue
            t = net(b.text_content()) or net(b.get('aria-label') or b.get('value') or b.get('title') or '')
            if t and t not in vus:
                vus.append(t)
    sortie.append((r['chemin'], r['partie'], vus))
with open(f'{ICI}/gestes-des-pages.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['chemin', 'partie', 'boutons et liens du contenu'])
    for c, p, v in sortie:
        w.writerow([c, p, ' | '.join(v)])
c = Counter(' | '.join(v) for _, _, v in sortie)
for k, n in c.most_common():
    print(n, '×', k[:300])
