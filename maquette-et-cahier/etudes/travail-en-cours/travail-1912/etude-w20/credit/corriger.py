"""Crédit de TVA de départ (règle de l'éditeur du 20/12/2026, declaration-de-tva.md l. 15 et 19).

Au tableau de bord de la société (et sur toute page dessinée sur ce fond : « À faire », « Bonjour », bandeaux,
menus, fenêtres), le message du crédit n'est qu'une ligne de l'« À faire » tant qu'aucun crédit n'est indiqué,
et ne s'y montre plus une fois indiqué : il se lit et se change sur la page TVA.

Sur chaque page de la liste (pages de la maquette cliquable, hors la page TVA et ses fenêtres) :
  - le bloc `piliqi-credit__message` est ôté, quel que soit son état ;
  - dans la carte « TVA à payer », la pastille « Crédit de départ : … » et le lien « Indiquer ou voir le crédit
    de TVA » sont ôtés ;
  - une fois le crédit indiqué (bloc à vérifier ou vérifié), la ligne de l'« À faire » qui parle du crédit
    saisi est ôtée ; tant qu'il ne l'est pas (bloc à saisir), la ligne « credit_de_tva_a_indiquer » et l'étape
    « Votre TVA avant PILIQI » restent.
Les pages E (originales de la maquette unique) ne sont touchées que par leur page à part de images-module-1d.

Usage : python3 -I corriger.py essai|ecrire
"""
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad'
EC = R + '/maquette/maquette-et-cahier/en-cours/'
LISTE = R + '/etude-w20/travail/credit-maquette.json'
GARDE = re.compile(r'^(TVA ·|TVA de la société|TVA du mois|Accord sur)')


def fin_de_div(t, debut):
    """Indice juste après la balise </div> qui ferme la <div ouverte à `debut`."""
    prof = 0
    for m in re.compile(r'<div\b|</div>').finditer(t, debut):
        prof += 1 if m.group(0) == '<div' else -1
        if prof == 0:
            return m.end()
    raise ValueError('div non fermée à %d' % debut)


def oter_div(t, motif):
    """Ôte chaque <div …> dont la balise ouvrante correspond à `motif` ; rend (texte, nombre)."""
    n = 0
    while True:
        m = re.search(motif, t)
        if not m:
            return t, n
        debut = t.rfind('<div', 0, m.end())
        if debut < 0 or t.find('>', debut) < m.start():
            raise ValueError('motif hors d\'une balise <div : %s' % motif)
        t = t[:debut] + t[fin_de_div(t, debut):]
        n += 1


def oter_li(t, motif):
    n = 0
    while True:
        m = re.search(motif, t)
        if not m:
            return t, n
        debut = t.rfind('<li', 0, m.end())
        prof, fin = 0, None
        for x in re.compile(r'<li\b|</li>').finditer(t, debut):
            prof += 1 if x.group(0) == '<li' else -1
            if prof == 0:
                fin = x.end()
                break
        if fin is None:
            raise ValueError('li non fermé')
        t = t[:debut] + t[fin:]
        n += 1


def corriger(t):
    etats = set(re.findall(r'data-message-de-la-tva="([^"]*)"', t))
    rap = {'etats': sorted(etats)}
    t, rap['bloc'] = oter_div(t, r'<div class="piliqi-credit__message[^"]*" data-message-de-la-tva="[^"]*"')
    t, rap['pastille'] = oter_div(t, r'<div class="pa"><span class="fi-badge [a-z]+">Crédit de départ :')
    n0 = len(re.findall(r'<button class="fi-lk" data-a="chcredgo">Indiquer ou voir le crédit de TVA</button>', t))
    t = t.replace('<button class="fi-lk" data-a="chcredgo">Indiquer ou voir le crédit de TVA</button>', '')
    rap['lien'] = n0
    rap['ligne_a_faire'] = 0
    if etats and etats <= {'a_verifier', 'verifie', 'non_verifie'}:
        t, rap['ligne_a_faire'] = oter_li(t, r'<li data-a-faire="credit[^"]*"')
    return t, rap


def main(mode):
    res = json.load(open(LISTE, encoding='utf8'))
    total = {}
    for nn, page, chem, st, titre, sp, compte, origine in res:
        if GARDE.match(titre):
            continue
        if origine != '1d' and page.startswith('E'):
            print('ARRÊT : page originale sans page à part :', nn, page)
            sys.exit(2)
        f = EC + chem
        t = open(f, encoding='utf8').read()
        t2, rap = corriger(t)
        reste = re.findall(r'data-message-de-la-tva|Crédit de départ :|Indiquer ou voir le crédit de TVA', t2)
        print(nn, page[:55], rap, 'reste' if reste else '')
        for k, v in rap.items():
            if isinstance(v, int):
                total[k] = total.get(k, 0) + v
        if mode == 'ecrire' and t2 != t:
            open(f, 'w', encoding='utf8').write(t2)
    print('total', total)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'essai')
