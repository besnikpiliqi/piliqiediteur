"""Pour chaque page ajoutée par W26 (hors index) : titre, h1, onglet ou entrée actif, annotation."""
import re
import sys

import lxml.html

M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier'
L = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/pages-nouvelles-hors-releve.txt'
ESP = re.compile(r'\s+')


def net(t, n=200):
    return ESP.sub(' ', t or '').strip()[:n]


for chemin in open(L, encoding='utf-8').read().split():
    if chemin.endswith('/index.html'):
        continue
    root = lxml.html.parse(f'{M}/{chemin}').getroot()
    titre = net(''.join(root.xpath('//title//text()')))
    h1 = [net(h.text_content(), 120) for h in root.xpath('//main//h1|//body//h1')][:2]
    actifs = []
    for e in root.xpath('//*[@aria-current="page" or @aria-selected="true" or @aria-current="true"]'):
        actifs.append(net(e.text_content(), 60))
    ann = [net(a.text_content(), 400) for a in root.xpath('//aside[contains(@class,"annotation")]')]
    print('##', chemin)
    print('  titre :', titre)
    print('  h1    :', h1)
    print('  actifs:', actifs[:6])
    print('  annot :', ann[:1])
