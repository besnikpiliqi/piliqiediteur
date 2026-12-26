import json, os, re, shutil
R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
B = W + 'travail/W29-proprietaire-vend/W29c-travail/corr/avant-correction/'
RETIRE = 'Retiré · rien : tout l’écran d’origine est gardé.'
LI = '<li><b>Retiré</b> · rien : tout l’écran d’origine est gardé.</li>'
REMISES = ('W29c-C20', 'W29c-C21', 'W29c-C22', 'W29c-C23', 'W29c-C24')

# 1. le fichier du lot
p = W + 'lots/W29c.json'
brut = open(p, encoding='utf-8', newline='').read()
shutil.copy2(p, B + 'W29c.json')
lot = json.loads(brut)
assert json.dumps(lot, ensure_ascii=False, indent=1) == brut
par_id = {e['id']: e for e in lot['pages_a_corriger']}
for i in REMISES:
    e = par_id[i]
    assert e['bande_doit_disparaitre'] == [], i
    e['bande_doit_disparaitre'] = [{'texte': RETIRE, 'consigne': 'la ligne entière « Retiré · rien … » s’efface : le bloc de la vente s’ôte du formulaire, la nouvelle ligne « Changé » le dit'}]
e = par_id['W29c-C18']
ajout = ('Barre courte (vue à 390 px) : à l’étape 2 sur 3, le deuxième trait est fait, comme sur les autres pages de la même étape ; '
         'la classe « ajout--pleine », restée seule sans « ajout », s’ôte.')
assert ajout not in e['ce_qui_change']
e['ce_qui_change'].append(ajout)
open(p, 'w', encoding='utf-8', newline='').write(json.dumps(lot, ensure_ascii=False, indent=1))


# 2. les sept pages
def remplace(s, vieux, neuf, quoi):
    assert s.count(vieux) == 1, (quoi, s.count(vieux), vieux)
    return s.replace(vieux, neuf)


def page(i, paires):
    c = par_id[i]['chemin']
    shutil.copy2(EC + c, B + c.replace('/', '__'))
    s = open(EC + c, encoding='utf-8', newline='').read()
    for v, n in paires:
        s = remplace(s, v, n, i)
    open(EC + c, 'w', encoding='utf-8', newline='').write(s)
    print(i, c)


T = '<span class="etapes-court__trait"></span>'
F = '<span class="etapes-court__trait etapes-court__trait--fait"></span>'
page('W29c-C18', [('<span class="etapes-court__barre">' + F + T + T + '</span>', '<span class="etapes-court__barre">' + F + F + T + '</span>'),
                  ('<div class="ajout--pleine" style="margin-top: 26px;">', '<div style="margin-top: 26px;">')])
page('W29c-C19', [('<div class="ajout--sans-marge" style="margin-top: 26px;">', '<div>')])
for i in REMISES:
    c = par_id[i]['chemin']
    s = open(EC + c, encoding='utf-8', newline='').read()
    ligne = LI + ('\n' if LI + '\n' in s else '')
    page(i, [(ligne, '')])
