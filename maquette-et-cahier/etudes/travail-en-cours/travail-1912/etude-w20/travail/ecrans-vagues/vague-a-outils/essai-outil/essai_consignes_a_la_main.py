"""Essai des consignes à la main, dans un dossier de travail (jamais dans la maquette) :

1. W27i (W/consignes-w27.md) : pour chacune des 14 entrées, copie « avant » octet pour octet, remplacement du texte de
   l'entrée (doit_disparaitre -> doit_apparaitre, une seule occurrence), marques de travail ôtées comme le disent les
   consignes (même fonction que vague_a.py), citations mortes de la bande remplacées (comptabilite.md l. 104 -> l. 51,
   l. 106 -> l. 53 de comptabilite-cloture-banque-et-tresorerie.md), puis la ligne « Changé » proposée ajoutée à la fin
   de la liste de la bande. La porte superposée (--lot W27i) doit ensuite n'avoir, pour W27i, que des lignes d'images
   et de rapport de captures.
2. Tableau des citations mortes de W/consignes-w29.md : appliqué aux pages de ses huit entrées (texte de la maquette),
   il ne doit plus rester aucune citation morte (même lecture que la porte, citations_perimees de vague_a.py).

  python3 -I essai_consignes_a_la_main.py DOSSIER
"""
import importlib.util
import json
import os
import re
import shutil
import sys

DIR = sys.argv[1].rstrip('/') + '/'
OUTIL = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/outils/vague_a.py'
spec = importlib.util.spec_from_file_location('vague_a', OUTIL)
va = importlib.util.module_from_spec(spec)
spec.loader.exec_module(va)
P = va.P

CHANGE_C1_C21 = ("<li><b>Changé</b> · « à partir des Z de caisse » devient « à partir des ventes de chaque journée » : les ventes "
                 "aux particuliers se déclarent par journée, à la date de chaque vente, jamais d'après une clôture ; l'e-reporting "
                 "de la journée recoupe la clôture du jour (facture-electronique.md l. 100 ; caisse-et-clotures.md l. 52).</li>")
CHANGE_C24 = ("<li><b>Changé</b> · « ventes aux particuliers à chaque clôture du jour » devient « ventes aux particuliers de "
              "chaque journée » : les ventes aux particuliers se déclarent par journée, à la date de chaque vente, jamais d'après "
              "une clôture ; l'e-reporting de la journée recoupe la clôture du jour (facture-electronique.md l. 100 ; "
              "caisse-et-clotures.md l. 52).</li>")
CIT_W27 = [('comptabilite.md l. 104', 'comptabilite-cloture-banque-et-tresorerie.md l. 51'),
           ('comptabilite.md l. 106', 'comptabilite-cloture-banque-et-tresorerie.md l. 53')]
CIT_W29 = {
    'W29c-C20': [('(images-module-1/LISEZMOI.md l. 29 à 35)', '(images-module-1/LISEZMOI.md, partie « Données »)')],
    'W29c-C21': [('(images-module-1/LISEZMOI.md l. 29 à 35)', '(images-module-1/LISEZMOI.md, partie « Données »)')],
    'W29c-C22': [('(images-module-1/LISEZMOI.md l. 29 à 35)', '(images-module-1/LISEZMOI.md, partie « Données »)')],
    'W29c-C23': [('(images-module-1/LISEZMOI.md l. 29 à 35)', '(images-module-1/LISEZMOI.md, partie « Données »)')],
    'W29c-C24': [('(images-module-1/LISEZMOI.md l. 29 à 35)', '(images-module-1/LISEZMOI.md, partie « Données »)')],
    'W29f-C2': [('comptabilite.md l. 101', 'comptabilite-cloture-banque-et-tresorerie.md l. 47'),
                ('comptabilite.md l. 103', 'comptabilite-cloture-banque-et-tresorerie.md l. 49'),
                ('comptabilite.md l. 104', 'comptabilite-cloture-banque-et-tresorerie.md l. 51'),
                ('api-et-webhooks.md l. 21', 'api-et-webhooks.md l. 16')],
    'W29f-C4': [('api-et-webhooks.md l. 21', 'api-et-webhooks.md l. 16')],
    'W29i-C21': [('api-et-webhooks.md l. 21', 'api-et-webhooks.md l. 16')],
}


def dans_la_bande(s, fonction):
    m = P['BANDE'].search(s)
    if not m:
        raise SystemExit('bande absente')
    return s[:m.start()] + fonction(m.group(0)) + s[m.end():]


def remplace_citations(bande, table):
    """Remplace chaque citation de la table présente dans la bande ; au moins une doit l'être."""
    faites = 0
    for avant, apres in table:
        faites += bande.count(avant)
        bande = bande.replace(avant, apres)
    if not faites:
        raise SystemExit('aucune citation de la table dans la bande')
    return bande


def ajoute_ligne(bande, ligne):
    fin = max(bande.rfind('</ul>'), bande.rfind('</ol>'))
    if fin < 0:
        raise SystemExit('liste de la bande introuvable')
    if P['n'](ligne) in P['n'](bande):
        raise SystemExit('ligne déjà dans la bande')
    return bande[:fin] + ligne + bande[fin:]


lot = json.load(open(va.W + 'lots/W27i.json', encoding='utf-8'))
print('== 1. W27i, consignes à la main, dans', DIR)
for e in lot['pages_a_corriger']:
    src = va.EC + e['chemin']
    avant = DIR + lot['copies_avant'] + e['chemin'].replace('/', '__')
    os.makedirs(os.path.dirname(avant), exist_ok=True)
    if not os.path.exists(avant):
        shutil.copyfile(src, avant)
    t = open(src, encoding='utf-8').read()
    vieux, neuf = e['doit_disparaitre'][0]['texte'], e['doit_apparaitre'][0]['texte']
    if t.count(vieux) != 1:
        raise SystemExit('%s : « %s » présent %d fois' % (e['id'], vieux, t.count(vieux)))
    t = t.replace(vieux, neuf)
    t = va.ote_marques(t)
    if e['id'] != 'W27i-C24':
        t = dans_la_bande(t, lambda b: remplace_citations(b, CIT_W27))
    t = dans_la_bande(t, lambda b: ajoute_ligne(b, CHANGE_C24 if e['id'] == 'W27i-C24' else CHANGE_C1_C21))
    sortie = DIR + 'ec/' + e['chemin']
    os.makedirs(os.path.dirname(sortie), exist_ok=True)
    open(sortie, 'w', encoding='utf-8').write(t)
    print('  %-10s écrite ; citations mortes : %s ; marques : %s' % (e['id'], va.citations_perimees(t) or 'aucune',
                                                                   va.marques_de_travail(t) or 'aucune'))

print('== 2. tableau des citations mortes de consignes-w29.md')
reste = 0
for l in ['W29c', 'W29f', 'W29i']:
    for e in json.load(open(va.W + 'lots/%s.json' % l, encoding='utf-8'))['pages_a_corriger']:
        if e['id'] not in CIT_W29:
            continue
        t = open(va.EC + e['chemin'], encoding='utf-8').read()
        avant_t = va.citations_perimees(t)
        t = dans_la_bande(t, lambda b: remplace_citations(b, CIT_W29[e['id']]))
        apres_t = va.citations_perimees(t)
        reste += len(apres_t)
        print('  %-9s %s : %d citation(s) morte(s) avant, %d après %s' % (e['id'], e['chemin'], len(avant_t), len(apres_t), apres_t or ''))
print('citations mortes restantes après le tableau :', reste)
