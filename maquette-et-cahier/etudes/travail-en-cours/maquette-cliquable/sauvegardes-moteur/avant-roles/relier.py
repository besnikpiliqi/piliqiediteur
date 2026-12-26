"""Reliure des entrées de menu entre les parties : surcouche `_reliure.json`, sans toucher aux decisions.json.

Usage :  python3 -I relier.py            (parties de ../parties-finies.txt)
Écrit :  _reliure.json  {"liens": {NN: {page: {i: "MM:cible"}}}, "compte": {...}}

Une entrée de menu laissée « hors de cette partie » (action finale `hors`, zone `menu`) devient un lien
vers une page d'une AUTRE partie quand il existe une page :
  - du même côté (`sp` : société, établissement, cabinet…) où cette entrée de menu est l'entrée active ;
  - du MÊME compte (même libellé de compte, ou même personne et même rôle) ;
  - sans fenêtre ouverte, ni menu, palette ou carte ouverts par-dessus, et dont le nom n'est pas celui d'une page d'erreur ou de refus.
Parmi elles, la page la plus « de base » (voir `rang`) : dans la partie où l'entrée est le plus souvent active,
écran de la maquette unique (E…), pas une vue du téléphone, page originale, plus petit numéro d'écran, ordre de la galerie.
Les sélecteurs de compte, de société ou d'établissement, « Déconnexion » et la « Veille » restent hors.
Les autres liens « hors » (contenu, en-tête, fenêtres) ne changent pas."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import *  # noqa: E402,F403
import decisions  # noqa: E402
from assembler import cle_tri, lire_index  # noqa: E402

ICI = os.path.dirname(os.path.abspath(__file__))
EXCLUS = re.compile(r'SIREN|D[ée]connexion|Veille|^[A-Z]{2} .+ · [A-Z]{3}$', re.I)
ERREUR = re.compile(r'introuvable|non-ouverte|non-autorise|erreur-|refus')
# états où un menu, la palette ou une carte s'ouvre par-dessus la page : pas une page d'arrivée
SUPERPOSE = re.compile(r'menu-du-compte|palette|carte-de-notification|notification-ouverte')


def numero(ecran):
    m = re.match(r'\D*(\d+)\D*(\d*)', ecran or '')
    return (int(m.group(1)), int(m.group(2) or 0)) if m else (999, 0)


def rang(k, pg, maison, position):
    """Page la plus « de base » pour une entrée de menu : dans la partie maison de l'entrée, écran déjà dans la maquette
    unique (E), pas la vue du téléphone, page originale, plus petit numéro d'écran, puis ordre de la galerie."""
    return (k[0] != maison, not (pg['ecran'] or '').startswith('E'), 'telephone' in k[1], pg['origine'] != 'originale',
            numero(pg['ecran']), position[k])


def main():
    parts = sorted(open(os.path.join(ICI, '..', 'parties-finies.txt')).read().split(), key=cle_tri)
    pages, ordre, servies = {}, [], {}
    finals = {}
    for nn in parts:
        inv, dec = decisions.charger(nn)
        final, erreurs, _ = decisions.fusionner(inv, dec)
        if erreurs:
            raise SystemExit('Partie %s : decisions.json en erreur, lancer verifier.py' % nn)
        finals[nn] = final
        idx, _ = lire_index(nn)
        servies[nn] = {p[0] for p in idx}
        pp = {p['page']: p for p in inv['pages']}
        for p in idx:  # ordre de la galerie
            pages[(nn, p[0])] = pp[p[0]]
            ordre.append((nn, p[0]))
    par_entree = {}
    for k in ordre:
        pg = pages[k]
        if pg['a_fenetre'] or ERREUR.search(k[1]) or SUPERPOSE.search(k[1]):
            continue
        for lab in pg['menu_actif']:
            par_entree.setdefault((pg['sp'], lab), []).append(k)
    # partie « maison » d'une entrée : celle où elle est le plus souvent l'entrée active
    maison = {}
    for cle, ks in par_entree.items():
        n_par = {}
        for k in ks:
            n_par[k[0]] = n_par.get(k[0], 0) + 1
        maison[cle] = max(sorted(n_par, key=cle_tri), key=lambda q: n_par[q])
    position = {k: j for j, k in enumerate(ordre)}
    liens, compte = {}, {'relies': 0, 'hors_menu': 0, 'sans_page_du_meme_compte': 0, 'exclus': 0, 'seulement_dans_la_partie': 0}
    for nn in parts:
        for (pn, n), pg in [(k, v) for k, v in pages.items() if k[0] == nn]:
            for e in pg['elements']:
                x = finals[nn][n][e['i']]
                if x['action'] != 'hors' or e['zone'] != 'menu':
                    continue
                compte['hors_menu'] += 1
                if EXCLUS.search(e['libelle']):
                    compte['exclus'] += 1
                    continue
                cands = par_entree.get((pg['sp'], e['libelle']), [])
                autres = [k for k in cands if k[0] != nn and meme_compte(pages[k]['compte'], pg['compte'])]
                if not autres:
                    if any(k[0] == nn for k in cands) and not [k for k in cands if k[0] != nn]:
                        compte['seulement_dans_la_partie'] += 1
                    else:
                        compte['sans_page_du_meme_compte'] += 1
                    continue
                cible = min(autres, key=lambda k: rang(k, pages[k], maison.get((pg['sp'], e['libelle'])), position))
                assert cible[1] in servies[cible[0]], cible
                liens.setdefault(nn, {}).setdefault(n, {})[str(e['i'])] = '%s:%s' % cible
                compte['relies'] += 1
    with open(os.path.join(ICI, '_reliure.json'), 'w', encoding='utf8') as o:
        json.dump({'liens': liens, 'compte': compte}, o, ensure_ascii=False, indent=0)
    print(compte)


if __name__ == '__main__':
    main()
