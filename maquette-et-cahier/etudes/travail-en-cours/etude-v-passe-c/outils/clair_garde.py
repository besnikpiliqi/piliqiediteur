"""Passe C : déclarations claires que la page donne déjà et qui tiennent le seuil AA dans tous leurs états (QM110 a, décision de
Claude, option recommandée, 19/12/2026 : même règle qu'en sombre), d'après la mesure des états (outils/etats.py : repos, survol,
focus, appui ; 1 280 px).

Usage :
  python3 -I outils/clair_garde.py decider <etats.json>   écrit mesure/clair-garde.json : {sélecteur de la règle : [pages]}
  python3 -I outils/clair_garde.py bilan <etats.json>     textes qui tiennent le seuil dans tous leurs états et changent (clair et
                                                          sombre), textes sous le seuil dans un état après la passe
Règle (par déclaration, comme en sombre) : sur une page, une règle claire de la passe ne s'applique pas si chacun des textes qu'elle
change sur la page (élément visé par son sélecteur, caché à l'image compris) tient déjà le seuil AA (4,5:1, 3:1 pour un grand
texte) dans chacun de ses états, en clair ; si l'un d'eux est sous le seuil dans un état, la déclaration change pour tous.
"""
import collections
import json
import sys

PC = '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/'
sys.path.insert(0, PC)
sys.path.insert(0, PC + 'outils')
import palette_c as C  # noqa: E402

PREFIXES = (':root[data-theme="dark"] ', ':root:not([data-theme="light"]) ')


def seuil(n):
    taille, graisse = n
    return 3 if taille >= 24 or (taille >= 18.66 and graisse >= 700) else 4.5


def tient(x):
    """Vrai si chaque texte de l'élément x tient le seuil dans chacun de ses états."""
    for etat, l in x['e'].items():
        for k, m in enumerate(l):
            if m is None:
                continue
            if m[2] < seuil(x['n'][k]):
                return False
    return True


def sous(x):
    """[(état, texte, fg, fond, rapport)] des états où un texte de l'élément est sous le seuil."""
    out = []
    for etat, l in x['e'].items():
        for k, m in enumerate(l):
            if m is not None and m[2] < seuil(x['n'][k]):
                out.append((etat, m[0], m[1], m[2]))
    return out


def change(a, b):
    return a is None or b is None or a['e'] != b['e']


def regles_claires():
    """{sélecteur sondé : sélecteur de la règle} des règles qui changent une déclaration claire (« clair » hors des formes
    sombres, ou règle claire « apres »)."""
    out = {}
    for rg in C.REGLES:
        if rg['clair'] and not rg['sel'].startswith(PREFIXES):
            out[rg['sel']] = rg['sel']
        if rg['apres'] and not rg['apres'].startswith('@'):
            out[rg['apres'].split('{')[0]] = rg['sel']
    return out


def paires(v, mode, s):
    av = (v.get(mode) or {}).get('avant') or {}
    ap = (v.get(mode) or {}).get('apres') or {}
    if 'erreur' in av or 'erreur' in ap:
        return None
    la, lb = av.get(s, []), ap.get(s, [])
    n = max(len(la), len(lb))
    return [(la[i] if i < len(la) else None, lb[i] if i < len(lb) else None) for i in range(n)]


def decider(etats):
    garde = collections.defaultdict(set)
    vus = collections.Counter()
    erreurs = []
    detail = collections.defaultdict(list)
    for page, v in sorted(etats.items()):
        for s, sel_regle in regles_claires().items():
            pr = paires(v, 'clair', s)
            if pr is None:
                erreurs.append(page)
                continue
            changes = [(a, b) for a, b in pr if change(a, b) and not (a or b)['desactive']]
            if not changes:
                continue
            vus[sel_regle] += 1
            if all(a is not None and tient(a) for a, b in changes):
                garde[sel_regle].add(page)
                a, b = changes[0]
                pire = min(m[2] for x, y in changes for l in x['e'].values() for m in l if m)
                detail[sel_regle].append((page, a['t'], a['e']['repos'][0][0], a['e']['repos'][0][1], pire, b['e']['repos'][0][0],
                                          b['e']['repos'][0][1], len(changes)))
    # l'icône de l'élément choisi du menu suit son texte (S006 : même couleur que son texte)
    if '.ni.on' in garde:
        garde['.ni.on .i'] = set(garde['.ni.on'])
    # une page à part se calcule sous le chemin de son origine (palette_c.calculer : regles_c(texte, origine))
    L, _ = C.option_lots_v(['--galeries-des-lots-v'], C.liste())
    origine = {x['page']: x['origine'] for x in L['a_part']}
    garde = {k: {origine.get(p, p) for p in x} for k, x in garde.items()}
    return {k: sorted(x) for k, x in sorted(garde.items())}, vus, sorted(set(erreurs)), detail


def bilan(etats, garde):
    """Textes qui tiennent le seuil dans tous leurs états et changent ; textes sous le seuil dans un état après la passe."""
    tenus_changes = collections.defaultdict(list)
    sous_apres = collections.defaultdict(list)
    for page, v in sorted(etats.items()):
        for mode in ('clair', 'sombre'):
            av = (v.get(mode) or {}).get('apres') or {}
            if 'erreur' in av:
                continue
            for s in av:
                for a, b in paires(v, mode, s) or []:
                    x = b or a
                    if x['desactive']:
                        continue
                    if a is not None and b is not None and change(a, b) and tient(a):
                        tenus_changes[(mode, s)].append((page, x['t'], x['cache'], a['e']['repos'][0], b['e']['repos'][0]))
                    if b is not None:
                        for etat, fg, bg, r in sous(b):
                            sous_apres[(mode, s, etat, fg, bg, r)].append((page, x['t'], x['cache']))
    return tenus_changes, sous_apres


def main():
    etape, f = sys.argv[1], sys.argv[2]
    etats = json.load(open(f, encoding='utf-8'))['etats']
    if etape == 'decider':
        garde, vus, err, detail = decider(etats)
        with open(PC + 'mesure/clair-garde.json', 'w', encoding='utf-8') as h:
            json.dump(garde, h, ensure_ascii=False, indent=1)
        lignes = ['# Passe C : déclarations claires que la page donne déjà et qui tiennent le seuil AA dans tous leurs états, gardées', '',
                  'QM110 a (décision de Claude, option recommandée, 19/12/2026) : même règle qu’en sombre (mesure/teinte-300-gardee.txt). '
                  'Sur une page, une règle claire de la passe ne s’applique pas si chacun des textes qu’elle y change tient déjà le '
                  'seuil AA (4,5:1, 3:1 pour un grand texte) dans chacun de ses états (repos, survol, focus, appui), caché à l’image '
                  'compris ; si l’un d’eux est sous le seuil dans un état, la déclaration change pour tous (une déclaration, comme en '
                  'sombre). Mesure : outils/etats.py (Chromium, 1 280 px, clair, commit c88b3302 et page calculée par la passe), '
                  'outils/clair_garde.py decider. Pages à part : sous le chemin de leur origine.', '']
        for sel in sorted(detail):
            l = detail[sel]
            lignes += ['## %s : %d pages' % (sel, len(l)), '']
            for page, txt, fg, bg, pire, fg2, bg2, n in sorted(l):
                lignes.append('- %s | « %s » | gardé %s sur %s, %s:1 au plus bas de ses états (%d texte%s) | la passe donnait %s sur '
                              '%s' % (page, txt[:30], fg, bg, ('%.2f' % pire).replace('.', ','), n, 's' if n > 1 else '', fg2, bg2))
            lignes.append('')
        if '.ni.on .i' in garde:
            lignes += ['## .ni.on .i : %d pages' % len(garde['.ni.on .i']), '',
                       'Icône de l’élément choisi du menu : suit son texte (S006 : même couleur que son texte), mêmes pages que .ni.on.', '']
        with open(PC + 'mesure/clair-garde.txt', 'w', encoding='utf-8') as h:
            h.write('\n'.join(lignes))
        print('pages mesurées : %d ; pages en erreur : %d %s' % (len(etats), len(err), err[:5]))
        for sel, n in sorted(vus.items()):
            print('  %-28s change des textes sur %4d pages ; gardée (tous ses textes au seuil dans tous leurs états) sur %4d' % (
                sel, n, len(garde.get(sel, []))))
        print('écrit : mesure/clair-garde.json')
    elif etape == 'bilan':
        garde = json.load(open(PC + 'mesure/clair-garde.json', encoding='utf-8'))
        tc, sa = bilan(etats, garde)
        print('textes qui tiennent le seuil dans tous leurs états et changent : %d sortes, %d textes' % (
            len(tc), sum(len(x) for x in tc.values())))
        for (mode, s), l in sorted(tc.items(), key=lambda kv: -len(kv[1])):
            pages = sorted({x[0] for x in l})
            print('  %-6s %-28s %4d textes, %4d pages, ex. %s « %s » cache %s %s → %s' % (
                mode, s, len(l), len(pages), pages[0], l[0][1][:25], l[0][2], l[0][3], l[0][4]))
        print('textes sous le seuil dans un état après la passe : %d sortes, %d textes' % (
            len(sa), sum(len(x) for x in sa.values())))
        for (mode, s, etat, fg, bg, r), l in sorted(sa.items(), key=lambda kv: -len(kv[1])):
            pages = sorted({x[0] for x in l})
            print('  %-6s %-28s %-6s %s sur %s %.2f : %4d textes, %4d pages (cachés : %d), ex. %s « %s »' % (
                mode, s, etat, fg, bg, r, len(l), len(pages), sum(1 for x in l if x[2]), pages[0], l[0][1][:25]))


if __name__ == '__main__':
    main()
