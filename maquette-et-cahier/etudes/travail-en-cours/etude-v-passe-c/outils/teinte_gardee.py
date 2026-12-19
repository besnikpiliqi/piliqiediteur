"""Passe C : mesure/teinte-300-gardee.txt, les déclarations sombres que la page donne déjà et qui tiennent le seuil AA, que la
passe laisse telles quelles (QM106 a, « celle que la page donne déjà ») : page, élément, règle de la page, couleur gardée, contraste.

Sources : tmp/flagges-avant-correction.json (textes déjà au seuil dont la couleur changeait en sombre, mesure d'avant la
correction : tmp/mesure-apres.avant-teinte-300.json), tmp/sonde-resultats.jsonl (règle qui gagne, outils/regle_gagnante.js, dans
Chromium, au commit de base), et la mesure d'après la correction (mesure/mesure-apres.json) pour vérifier que chaque couleur est
gardée.

Usage : python3 -I outils/teinte_gardee.py
"""
import collections
import json
import sys

PC = '/tmp/claude-0/s/776445562285/scratchpad/etude-v/passe-c/'
sys.path.insert(0, PC)
import palette_c as C  # noqa: E402

flag = json.load(open(PC + 'tmp/flagges-avant-correction.json', encoding='utf-8'))
apres = json.load(open(PC + 'mesure/mesure-apres.json', encoding='utf-8'))
mes, facon = apres['mesures'], apres.get('facon', {})
L = C.liste()
sonde = collections.defaultdict(set)
for ligne in open(PC + 'tmp/sonde-resultats.jsonl', encoding='utf-8'):
    x = json.loads(ligne)
    h = '#%02X%02X%02X' % tuple(int(v) for v in x['couleur'][4:-1].split(','))
    sonde[(x['page'].split('/tmp/sonde/')[-1], x['sel'], h)].add('%s{color:%s}' % (x['regle'], x['valeur']) + (' (dans @media %s)' % x['media'] if x['media'] else ''))


def nb(r):
    return ('%.2f' % r).replace('.', ',') + ':1'


def change_encore(p, var, el, texte, fa, ba):
    """Vrai si le texte change encore de couleur dans la mesure d'après la correction."""
    for d in (mes.get(p) or {}).get(var + ':diff', {}).get('d', []):
        if d['el'] == el and d['texte'] == texte and d['fg_av'] == fa and d['bg_av'] == ba and (d['fg_ap'], d['bg_ap']) != (fa, ba):
            return True
    return False


def etat(p):
    if p in mes:
        return 'page de la passe'
    if p in set(L.get('sans_changement', [])):
        return 'hors de la passe (plus rien à changer)'
    return 'hors de la passe'


groupes = collections.OrderedDict([('regle', []), ('apercu', []), ('lp', []), ('meme', [])])
ABONNEMENTS = set()   # pages d'abonnement : hors de la passe (décision de l'éditeur du 19/12/2026), telles qu'au commit de base
for p, var, el, texte, fa, ba, ra, fp, rp in flag:
    if C.abonnement(p):
        ABONNEMENTS.add(p)
        continue
    e0 = el.split(' < ')[0]
    if 'apercu__raison' in e0:
        g = 'meme' if p in C.SOMBRE_SEULEMENT['.apercu__raison'] else 'apercu'
    elif p in C._GARDE_LP:
        g = 'lp'
    else:
        g = 'regle'
    groupes[g].append((p, var, el, texte, fa, ba, ra, fp, rp, change_encore(p, var, el, texte, fa, ba)))

L1 = ['# Passe C : déclarations sombres que la page donne déjà et qui tiennent le seuil AA, gardées', '',
      'Règle (coordinateur, 15/12/2026 ; QM106 a, « celle que la page donne déjà ») : une déclaration sombre que la page donne déjà et '
      'qui tient le seuil AA (4,5:1, 3:1 pour un grand texte) ne change pas. Mesure dans Chromium, 1 280 et 390 px, en sombre '
      '(outils/mesure.js) : avant la correction (tmp/mesure-apres.avant-teinte-300.json), ces textes changeaient de couleur ; après '
      '(mesure/mesure-apres.json), colonne « après la correction ».', '']


REGLE_DE = {'apercu': '.apercu__raison{color:var(--tx2)} (gris 400 en sombre)', 'meme': '.apercu__raison{color:var(--tx2)} (gris 400 en sombre)'}
LP = {'button.lk.lp-bonlk': '.lk.lp-bonlk{color:var(--p600)}', 'button.lk.mono.lp-nlk': '.lk.lp-nlk{color:var(--p600)}',
      'summary': '.lp-comment summary{color:var(--p600)}'}


def regle_de(groupe, p, e0, fa):
    if groupe == 'regle':
        return sorted(sonde.get((p, e0, fa), []))
    if groupe == 'lp':
        return [LP[e0]]
    return [REGLE_DE[groupe]]


def tableau(titre, lignes, groupe):
    out = ['## ' + titre, '']
    par_page = collections.OrderedDict()
    for x in sorted(lignes):
        par_page.setdefault(x[0], []).append(x)
    decl = set()
    for p, xs in par_page.items():
        vus = collections.OrderedDict()
        for (_, var, el, texte, fa, ba, ra, fp, rp, encore) in xs:
            k = (el.split(' < ')[0], el, fa, ba, ra, fp, rp, encore)
            vus.setdefault(k, []).append(var)
        for (e0, el, fa, ba, ra, fp, rp, encore), vs in vus.items():
            regles = regle_de(groupe, p, e0, fa)
            for r in regles:
                decl.add((p, r))
            if groupe == 'meme':
                fin = 'change avec sa déclaration (%s → %s : %s)' % (fa, fp, nb(rp)) if encore else 'gardée (%s)' % etat(p)
                out.append('- %s | %s | %s | %s sur %s : %s (%s) | après la correction : %s' % (
                    p, el, ' ; '.join(regles), fa, ba, nb(ra), ', '.join(sorted(set(vs))), fin))
                continue
            out.append('- %s | %s | %s | couleur gardée %s sur %s : %s (%s) | la passe donnait %s : %s | après la correction : %s' % (
                p, el, ' ; '.join(regles), fa, ba, nb(ra), ', '.join(sorted(set(vs))), fp,
                nb(rp), 'CHANGE ENCORE' if encore else 'gardée (%s)' % etat(p)))
    out.insert(2, '%d pages, %d déclarations, %d textes mesurés.' % (len(par_page), len(decl), len(lignes)))
    out.insert(3, '')
    return out, len(par_page), len(decl)


t1, p1, d1 = tableau('1. Couleurs que la page donne déjà par une règle plus précise (300 et autres teintes claires) : les règles '
                     'sombres de la passe ont maintenant la spécificité de la déclaration qu’elles remplacent (« :where() »), la règle '
                     'de la page gagne', groupes['regle'], 'regle')
t2, p2, d2 = tableau('2. Raison de l’aperçu (C22, gris 400 de la page) : la règle ne s’applique plus que sur les deux pages où elle '
                     'est sous le seuil en sombre (SOMBRE_SEULEMENT)', groupes['apercu'], 'apercu')
t3, p3, d3 = tableau('3. Liens du livre de police (C19, émeraude 600 de la page, au seuil en sombre) : la règle sombre redonne '
                     'var(--p600) (SOMBRE_GARDE), la règle claire passe à 700', groupes['lp'], 'lp')
t4, p4, d4 = tableau('4. Textes déjà au seuil qui changent encore en sombre : même déclaration que des textes sous le seuil sur la même '
                     'page (raison de l’aperçu sous le seuil sur les lignes en attente, 4,23:1) ; ligne de bande LIGNE_GRIS_300',
                     groupes['meme'], 'meme')
# bordures utiles (3:1) : soulignement de l'onglet choisi (C12) et anneau du choix du livre de police (C21), mesurés dans Chromium
# avant et après la passe (outils/bordures.js, tmp/bordures-resultats.jsonl)
import re  # noqa: E402
sys.path.insert(0, PC + 'outils')
import couleurs as K  # noqa: E402


def hexa(s):
    m = re.search(r'rgba?\((\d+), (\d+), (\d+)(?:, ([\d.]+))?\)', s or '')
    return ('#%02X%02X%02X' % tuple(int(x) for x in m.groups()[:3]), float(m.group(4)) if m.group(4) else 1.0) if m else (None, None)


bord = collections.defaultdict(dict)
for ligne in open(PC + 'tmp/bordures-resultats.jsonl', encoding='utf-8'):
    x = json.loads(ligne)
    etat_b = 'avant' if '/bordures/avant/' in x['page'] else 'apres'
    rel = x['page'].split('/bordures/%s/' % etat_b)[1]
    for e in x['el']:
        if x['sel'] == '.cx-tabs button.on':
            c, _ = hexa(e['bordure_basse'])
            f, a = hexa(e['fond'])
            if not a:
                f, _ = hexa(e['fond_autour'])
        else:
            c, _ = hexa(e['anneau'])
            f, a = hexa(e['fond'])
            if a != 1.0:
                f = {'#0284C7': '#10131E'}.get(c, f)   # --ac-s translucide (rgba(255,255,255,.05)) posé sur --sf : #10131E mesuré
        if C.abonnement(rel):
            ABONNEMENTS.add(rel)
            continue
        bord[(rel, x['sel'])][(etat_b, x['largeur'])] = (c, f)
t5 = ['## 5. Bordures utiles (3:1) gardées en sombre : soulignement de l’onglet choisi (C12 : la règle sombre ne change plus que le '
      'texte) et anneau du choix du livre de police (C21 : SOMBRE_GARDE, la règle sombre ne change que le fond et le texte)', '']
n5, garde5 = 0, 0
for (rel, sel), v in sorted(bord.items()):
    av, ap = v.get(('avant', 1280)), v.get(('apres', 1280))
    ok = av and ap and av[0] == ap[0]
    garde5 += 1 if ok else 0
    n5 += 1
    regle = ('.cx-tabs button.on{border-bottom-color:var(--p600)}' if sel == '.cx-tabs button.on'
             else '.lpb-i.on{box-shadow:inset 0 0 0 1.5px var(--p600)}')
    t5.append('- %s | %s | %s | avant : %s sur %s : %s | après : %s sur %s : %s | %s' % (
        rel, sel, regle, av[0], av[1], nb(K.rapport(K.rgb(av[0]), K.rgb(av[1]))), ap[0], ap[1],
        nb(K.rapport(K.rgb(ap[0]), K.rgb(ap[1]))), 'gardée' if ok else 'CHANGE'))
t5.insert(2, '%d pages, %d déclarations ; gardées : %d (1 280 et 390 px, mêmes couleurs).' % (n5, n5, garde5))
t5.insert(3, '')
encore = sum(1 for g in ('regle', 'apercu', 'lp') for x in groupes[g] if x[-1])
pages_g = {x[0] for g in ('regle', 'apercu', 'lp') for x in groupes[g]} | {r for (r, s) in bord}
L1.append('Total gardé : %d pages, %d déclarations (1 : %d pages, %d règles de la page ; 2 : %d pages ; 3 : %d pages, %d '
          'déclarations ; 5, bordures : %d pages) ; textes qui changent encore malgré tout : %d ; section 4 : %d pages, %d textes, qui '
          'changent avec leur déclaration.' % (len(pages_g), d1 + d2 + d3 + n5, p1, d1, p2, p3, d3, n5, encore, p4,
                                                len(groupes['meme'])))
L1.append('Pages d’abonnement ôtées de ce relevé : %d, hors de la passe et telles qu’au commit de base (décision de l’éditeur du '
          '19/12/2026 ; mesure/abonnements-exclus.txt) : %s.' % (len(ABONNEMENTS), ', '.join(sorted(ABONNEMENTS)) or 'aucune'))
L1.append('')
open(PC + 'mesure/teinte-300-gardee.txt', 'w', encoding='utf-8').write('\n'.join(L1 + t1 + [''] + t2 + [''] + t3 + [''] + t4 + [''] + t5)
                                                                      + '\n')
print('\n'.join(L1[-2:]))
