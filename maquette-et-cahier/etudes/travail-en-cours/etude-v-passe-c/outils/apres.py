"""Passe C : mesure, dans Chromium, des pages telles que la passe les laisse (calculées depuis le commit de la liste, jamais écrites
dans EC), avant et après, à 1 280 et 390 px, en clair et en sombre (outils/mesure.js : alertes « contraste » de cap.js, textes dont
la couleur change, fenêtre et bande).

Usage : python3 -I apres.py [--avec-lots-v | --galeries-des-lots-v] [--seulement <regex>] [--sortie mesure/mesure-apres.json] [--depuis <commit>]
                          [--tel-quel]
  --depuis   commit d'où les pages se lisent (par défaut celui de la liste) ; --tel-quel : pages mesurées sans la passe
Écrit : la sortie (mesures des pages changées, avec « <variante>:diff ») ; en cours, <sortie>.partiel (reprise d'une mesure\ncoupée, effacé à la fin) ; rien d'autre hors de passe-c/tmp/ (effacé).
"""
import json
import os
import re
import sys

PC = '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/'
sys.path.insert(0, PC)
sys.path.insert(0, PC + 'outils')
import palette_c as C  # noqa: E402
import mesurer  # noqa: E402


def main():
    a = sys.argv[1:]
    L = C.liste()
    L, _ = C.option_lots_v(a, L)
    seul = a[a.index('--seulement') + 1] if '--seulement' in a else None
    sortie = PC + (a[a.index('--sortie') + 1] if '--sortie' in a else 'mesure/mesure-apres.json')
    depuis = a[a.index('--depuis') + 1] if '--depuis' in a else L['commit']
    tel_quel = '--tel-quel' in a
    g = C.git(depuis)
    ps_suiv = {x['page']: x for x in C.pages_suivies()['suivies']}
    noms = list(L['en_place']) + list(L['galeries']) + [x['page'] for x in L['a_part']] + [x['copie'] for x in L['copies']]
    if seul:
        noms = [n for n in noms if re.search(seul, n)]
    origine = {x['page']: x['origine'] for x in L['a_part']}
    facon = {}
    sig_tout = []

    def fournir(rel):
        if tel_quel:
            facon[rel] = 'telle quelle'
            return g(rel), None, None
        a_ecrire, sig, _, _ = C.calculer(L, g, {rel}, ps_suiv)
        sig_tout.extend(sig)
        if rel not in a_ecrire:
            facon[rel] = 'inchangée'
            return None, None, None
        facon[rel] = a_ecrire[rel][1]
        av = origine.get(rel, rel)
        return a_ecrire[rel][0], av, g(av)

    # reprise : les mesures se gardent par tranches de 320 pages dans <sortie>.partiel ; une mesure coupée reprend où elle en était
    partiel = sortie + '.partiel'
    mes = {}
    if os.path.exists(partiel):
        d = json.load(open(partiel, encoding='utf-8'))
        if d.get('commit') == depuis and d.get('noms') == noms:
            mes, facon = d['mesures'], d['facon']
            sig_tout.extend(d['signalements'])
    reste = [n for n in noms if n not in facon]
    print('pages à calculer et mesurer : %d (déjà mesurées : %d)' % (len(reste), len(noms) - len(reste)), flush=True)
    for i in range(0, len(reste), 320):
        mes.update(mesurer.mesurer_par(reste[i:i + 320], fournir))
        with open(partiel + '.tmp', 'w', encoding='utf-8') as f:
            json.dump({'commit': depuis, 'noms': noms, 'facon': facon, 'signalements': sig_tout, 'mesures': mes}, f,
                      ensure_ascii=False)
        os.replace(partiel + '.tmp', partiel)
        print('  gardé : %d / %d pages' % (len(noms) - len(reste) + min(i + 320, len(reste)), len(noms)), flush=True)
    with open(sortie, 'w', encoding='utf-8') as f:
        json.dump({'commit': depuis, 'facon': facon, 'signalements': sig_tout, 'mesures': mes}, f, ensure_ascii=False)
    if os.path.exists(partiel):
        os.remove(partiel)
    print('écrit : %s ; %d pages mesurées ; inchangées %d ; signalements %d' % (
        sortie, len(mes), sum(1 for v in facon.values() if v == 'inchangée'), len(sig_tout)))
    for s in sig_tout[:30]:
        print('  signalement :', s)


if __name__ == '__main__':
    main()
