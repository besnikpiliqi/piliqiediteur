"""Vague B : ôte du moteur la page retirée N5.13 « formule légère ». Ses éléments et ceux de w20.json sont déjà ôtés par
reindexer_wb.py ; ici : le bouton qui y menait mène à la page N5.13 qui reste (la proposition, fenêtre ouverte) et les liens
de la page retirée sortent de _reliure.json. Idempotent. Usage : python3 -I retrait_n513.py"""
import json
import os

MOT = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/'
RESTE = 'N5.13-proposer-depuis-le-stock-bas'
RETIREE = RESTE + '-formule-legere'


def reecrire(f, faire):
    brut = open(f, encoding='utf-8').read()
    d = json.loads(brut)
    n = faire(d)
    for ind in (1, 2, None, 0, 4):
        for fin in ('', '\n'):
            if json.dumps(json.loads(brut), ensure_ascii=False, indent=ind) + fin == brut:
                open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=ind) + fin)
                return n
    raise SystemExit('mise en forme non reconnue : ' + f)


def cibles(entrees):
    n = 0
    for x in entrees:
        if x.get('cible') == RETIREE:
            x['cible'] = RESTE
            x['raison'] = 'Vague B : la page « formule légère » est retirée, le bouton montre la proposition, fenêtre ouverte'
            n += 1
    return n


print('decisions', reecrire(MOT + 'parties/05/decisions.json', lambda d: cibles(d['elements']) + cibles(d.get('regles', []))))
print('w20', reecrire(MOT + 'parties/05/w20.json', lambda d: cibles(d['entrees'])))


def reliure(d):
    n = 0
    for p, pages in d['liens'].items():
        if p == '05' and RETIREE in pages:
            del pages[RETIREE]
            n += 1
        for els in pages.values():
            for i, c in list(els.items()):
                if RETIREE in c:
                    els[i] = c.replace(RETIREE, RESTE)
                    n += 1
    return n


print('reliure', reecrire(MOT + '_reliure.json', reliure))
