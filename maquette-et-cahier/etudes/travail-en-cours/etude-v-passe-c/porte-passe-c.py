"""Porte de la passe C du plan V (contraste AA des couleurs hors de la palette, fenêtres ouvertes sous la bande) : la passe n'est
faite que si tout passe.

Usage :
  python3 -I porte-passe-c.py [--base <commit>]          après « palette_c.py appliquer » : vérifie tout (contrôles officiels
                                                          compris : controles/tout.py --date porte-C)
  python3 -I porte-passe-c.py --essai [--base <commit>]  avant la passe : vérifications 1 à 3 sur les pages que palette_c.py calcule
                                                          depuis le commit de base (rien n'est écrit)
Options :
  --base <commit>         commit d'avant la passe (par défaut : HEAD de la maquette, c'est-à-dire le commit du lot V6 ; à l'essai,
                          par défaut, le commit de la liste figée, 9d3c173b)
  --resultats <dossier>   lit des résultats des contrôles déjà faits au lieu de lancer controles/tout.py
  --avant <dossier>       résultats d'avant la passe, pour les comptes (par défaut controles/resultats/avant-C, que
                          « controles/tout.py --date avant-C » écrit juste avant la passe, sur le commit du lot V6 ; à défaut
                          controles/resultats/porte-P)
  --sans-navigateur       saute la mesure dans Chromium (vérification 5 bis), pour un essai rapide
  --galeries-des-lots-v   si la passe a été lancée avec cette option (QM109 a) : les 4 galeries des lots V sont dans la liste
  --avec-lots-v           si la passe a été lancée avec cette option (QM109 b) : les pages des lots V sont dans la liste, à leur
                          place, galeries comprises

Liste figée : etude-v/passe-c/passe-c-liste.json (palette_c.py liste). Vérifications :
  1. pages changées à leur place (« en_place ») : la page a changé ; ses lignes de bande d'avant sont identiques et dans le même
     ordre, suivies d'une seule ligne nouvelle, celle de la passe C (palette_c.ligne_de() : LIGNE, LIGNE_FENETRE pour les seize
     pages de FENETRES_C, LIGNE_GRIS_300 pour les deux de SOMBRE_SEULEMENT), la dernière ; hors de la bande et des <style>, rien ne
     change ; dans les <style>, chaque morceau retiré est une déclaration que REGLES remplace, et chaque morceau ajouté une
     déclaration (de REGLES ou de SOMBRE_GARDE), un sélecteur sombre (palette_c.selecteurs_sombres() : « :where(:root[data-theme=
     "dark"]) … », « :where(:root:not([data-theme="light"])) … », ou sans « :where() » pour C02), « @media (prefers-color-scheme:
     dark)… » ou une règle « apres » de REGLES ; une page de
     FENETRES_C a, en plus et seulement, le style « fenetre-sous-la-bande » de palette_c.style_fenetre_c() ; enfin la page est celle
     que palette_c.py calcule depuis la page du commit de base ; une page de la liste où aucune règle ne s'applique (sans la
     feuille de style des écrans) reste telle quelle : comptée à part, si palette_c.py ne la change pas non plus ;
  1 bis. galeries : seule la règle GALERIE_REGLE s'ajoute, une fois, et la page est celle que palette_c.py calcule ;
  2. pages à part (« a_part ») : absente du commit de base, présente ; bande : « Correction proposée » d'abord, puis les lignes de
     la bande d'origine telles quelles et dans l'ordre, puis la ligne de la passe P (quand la palette P change la page), puis celle
     de la passe C, la dernière ; c'est la page que palette_c.py calcule depuis l'origine du commit de base ; l'origine a une
     alerte « contraste » dans la mesure du commit de la liste ;
  2 bis. écrans gardés sans page à part (« sans_page_a_part ») : l'écran et sa page à part non créée ne sont pas dans la passe ;
  3. copies refaites (« copies ») : écran identique à celui de leur page à part, titre gardé, lignes de bande d'avant telles quelles
     puis les lignes nouvelles de la page à part ; c'est la page que palette_c.py calcule ;
  4. les origines et les écrans gardés sont inchangés, et la page à part de ceux-ci est absente ; aucune autre page ni aucun autre
     fichier de EC n'est changé ou ajouté depuis le commit de base, hors images-module-1d/LISEZMOI-ECH-C.md (son en-tête et une ligne
     par page de la passe) et essai-factures-recues/ ;
  4 bis. pages d'abonnement (« abonnements » de la liste, décision de l'éditeur du 19/12/2026) : aucune dans la passe, chacune
     telle qu'au commit de base ; aucune page de la passe n'est une page d'abonnement (palette_c.abonnement()) ;
  5. « palette_c.py compter » rend 0 page à faire et 0 signalement ;
  5 bis. dans Chromium (outils/mesure.js : calcul de dessin-26b/outils/cap.js, 1 280 et 390 px, clair et sombre), sur chaque page de
     la passe : aucune alerte « contraste » ; en sombre, aucun texte qui tenait déjà le seuil AA ne change de couleur (comparé à la
     page du commit de base, ou à l'origine d'une page à part), hors de la raison de l'aperçu des deux pages de SOMBRE_SEULEMENT ;
     sur chaque page qui montre une fenêtre ouverte, la fenêtre et la bande ne se recouvrent pas ;
  6. contrôles officiels (controles/tout.py --date porte-C, résultats dans controles/resultats/porte-C/) : contraste à 0 ; aucun
     compte plus haut qu'avant la passe ; chaque origine d'une page à part écartée, chaque page à part suivie (ou écartée comme copie
     identique d'une page suivie qui la contrôle : avertissement) ; aucun écran gardé écarté comme « page à part » ; aucun conflit du
     registre.
Sortie : l'écran et etude-v/passe-c/o-porte-C.txt (o-porte-C-essai.txt à l'essai) ; code 0 si tout passe, 1 sinon. Se lance sous
flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock, comme les portes des lots.
"""
import collections
import difflib
import html as H
import json
import os
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
DEPOT = R + 'maquette'
PREF = 'maquette-et-cahier/en-cours/'
EC = DEPOT + '/' + PREF
CTRL = R + 'controles/'
PC = R + 'etude-v/passe-c/'
HORS = re.compile(r'^essai-factures-recues/')
ENTETE = '| Dossier | Page | Compte | Façon | Ce qui change | Règles |'
sys.path.insert(0, PC)
sys.path.insert(0, PC + 'outils')
import palette_c as C  # noqa: E402
P = C.P

pb, av = [], []
ESSAI = '--essai' in sys.argv


def arg(nom):
    for i, a in enumerate(sys.argv):
        if a == nom and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return None


def git(*a):
    return subprocess.run(['git', '-C', DEPOT] + list(a), capture_output=True, text=True)


L, OPT_V = C.option_lots_v(list(sys.argv), C.liste())
BASE = arg('--base') or (L['commit'] if ESSAI else git('rev-parse', 'HEAD').stdout.strip())
base = C.git(BASE)
PS_SUIV = {x['page']: x for x in C.pages_suivies()['suivies']}
_calc = {}


def calcul(rel):
    """Page que palette_c.py calcule depuis le commit de base (None si la passe ne la change pas)."""
    if rel not in _calc:
        a_ecrire, sig, _, _ = C.calculer(L, base, {rel}, PS_SUIV)
        _calc.clear()
        _calc[rel] = (a_ecrire.get(rel) or (None,))[0]
        if sig:
            pb.append('palette_c.py signale, depuis le commit de base : %s' % '; '.join(sig)[:300])
    return _calc[rel]


def lire(rel):
    if ESSAI:
        return calcul(rel)
    if not os.path.exists(EC + rel):
        return None
    with open(EC + rel, encoding='utf-8') as f:
        return f.read()


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ').replace(' ', ' ')).strip()


def lis(txt):
    return [ns(x) for x in P.lis(txt or '')]


def li(ligne):
    return lis('<aside class="annotation"><ul class="annotation__liste">' + ligne + '</ul></aside>')[0]


ASIDE = re.compile(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', re.S)
STYLE = re.compile(r'(<style\b[^>]*>)(.*?)(</style>)', re.S | re.I)
FEN_STYLE = re.compile(r'<style id="%s">.*?</style>\n' % C.STYLE_FENETRE_ID, re.S)
BANDE_C2 = re.compile(r'<style id="bande-c2">.*?</style>\n?', re.S)
LIGNE_P_LI = li(P.LIGNE)
LIGNES_LI = {li(x) for x in C.LIGNES}


def ligne_li(rel):
    return li(C.ligne_de(rel))


def sans_bande(t):
    return ASIDE.sub('', t, count=1)


def hors_style(t):
    return STYLE.sub(lambda m: m.group(1) + m.group(3), t)


def styles(t):
    return [m.group(2) for m in STYLE.finditer(t)]


# morceaux permis : déclarations que REGLES remplace (avant), et ce qu'elles ajoutent (après)
def decls(s):
    return {x.strip() for x in re.split(r';', s or '') if x.strip()}


PERMIS_AVANT, DECL_AJOUTEES, SEL_AJOUTES = set(), set(), set()
for _rg in C.REGLES:
    for _o, _n in _rg['clair']:
        PERMIS_AVANT |= decls(_o)
        DECL_AJOUTEES |= decls(_n)
    for _sel, _d in ([(_rg['sel'], _rg['sombre'])] if _rg['sombre'] else []) + list(_rg['autres']):
        DECL_AJOUTEES |= decls(_d)
        SEL_AJOUTES |= set(C.selecteurs_sombres(_sel, _rg['forme']))
    if _rg['apres']:
        for _m in re.finditer(r'([^{}]+)\{([^{}]*)\}', _rg['apres']):
            SEL_AJOUTES.add(_m.group(1).replace('@media (prefers-color-scheme:dark){', '').strip())
            DECL_AJOUTEES |= decls(_m.group(2))
for _d, _pages in C.SOMBRE_GARDE.values():
    DECL_AJOUTEES |= decls(_d)
SEL_MEDIA = re.compile(r'^@media \(prefers-color-scheme:dark\)(?: and \([\w-]+:\s*\d+px\))?$')
JETON = re.compile(r'[^{};]+|[{};]')


def jetons_permis(ja, jp, avant_p=None, apres_p=None):
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ja, jp, autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        for x in ja[i1:i2]:
            s = x.strip()
            if s in PERMIS_AVANT or (avant_p and avant_p.match(x)):
                continue
            return 'style : « %s » retiré ou changé (pas une déclaration de la passe)' % s[:80]
        ajout = op == 'insert' or (i2 - i1) != (j2 - j1)
        for x in jp[j1:j2]:
            s = x.strip()
            if x in '{};':
                if not ajout:
                    return 'style : « %s » changé' % x
                continue
            if s in DECL_AJOUTEES or (apres_p and apres_p.match(x)):
                continue
            if ajout and (s in SEL_AJOUTES or SEL_MEDIA.match(s)):
                continue
            if ajout and s.startswith('@media (prefers-color-scheme:dark)') and s[len('@media (prefers-color-scheme:dark)'):].strip() == '':
                continue
            return 'style : « %s » ajouté (pas un morceau de la passe)' % s[:80]
    return None


def styles_permis(avant, apres, avant_p=None, apres_p=None):
    sa, sp = styles(avant), styles(apres)
    if len(sa) != len(sp):
        return 'nombre de <style> changé'
    for a, p in zip(sa, sp):
        if a == p:
            continue
        ra, rp = re.split(r'(?<=\})', a), re.split(r'(?<=\})', p)
        for op0, a1, a2, b1, b2 in difflib.SequenceMatcher(None, ra, rp, autojunk=False).get_opcodes():
            if op0 == 'equal':
                continue
            x = jetons_permis(JETON.findall(''.join(ra[a1:a2])), JETON.findall(''.join(rp[b1:b2])), avant_p, apres_p)
            if x:
                return x
    return None


def seule_passe(avant, apres, avant_p=None, apres_p=None):
    a, p = sans_bande(avant), sans_bande(apres)
    if hors_style(a) != hors_style(p):
        return 'hors des <style> et de la bande, la page a changé'
    return styles_permis(a, p, avant_p, apres_p)


# déclarations de la passe P (page à part : palette P puis règles C)
P_AVANT = re.compile(r'^\s*(?:(?:color|background)\s*:\s*var\(--(?:p|ok|wa|da|in)(?:600|500)\)|opacity:\.72)\s*$')
P_APRES = re.compile(r'^\s*(?:(?:color|background)\s*:\s*var\(--(?:p|ok|wa|da|in|g)(?:700|400)\)|opacity:1'
                     r'|:root\[data-theme="dark"\] \.(?:fi-lk(?:\.[\w-]+)?|fi-file b)|:root:not\(\[data-theme="light"\]\) \.(?:fi-lk(?:\.[\w-]+)?|fi-file b)'
                     r'|@media \(prefers-color-scheme:dark\))\s*$')

EN_PLACE, GALERIES, A_PART, COPIES, SANS = L['en_place'], L['galeries'], L['a_part'], L['copies'], L['sans_page_a_part']
faites, sans_changement = 0, []

# ---------------------------------------------------------------- 1. pages changées à leur place
for rel in EN_PLACE:
    t, b = lire(rel), base(rel)
    if b is None:
        pb.append('absente du commit de base ' + rel)
        continue
    if t is None and ESSAI:
        # aucune règle ne s'applique à la page (pas de feuille de style des écrans) : la passe la laisse telle quelle
        sans_changement.append(rel)
        continue
    if t is None:
        pb.append('absente ' + rel)
        continue
    if t == b:
        if calcul(rel) is None:
            sans_changement.append(rel)
        else:
            pb.append('inchangée, alors que palette_c.py la change ' + rel)
        continue
    faites += 1
    attendue = ligne_li(rel)
    la, lp = lis(b), lis(t)
    if lp[:len(la)] != la:
        k = next((i for i, (x, y) in enumerate(zip(la, lp)) if x != y), min(len(la), len(lp)))
        pb.append('bande : ligne d’avant n° %d changée, retirée ou déplacée %s' % (k + 1, rel))
    elif len(lp) != len(la) + 1 or lp[-1] != attendue:
        pb.append('bande : la ligne de la passe C n’est pas la seule ligne nouvelle, la dernière ' + rel)
    tf = t
    if rel in C.FENETRES_C:
        m = FEN_STYLE.search(t)
        if not m or m.group(0) != C.style_fenetre_c(rel):
            pb.append('style « %s » absent ou différent de palette_c.style_fenetre_c() %s' % (C.STYLE_FENETRE_ID, rel))
        else:
            tf = t[:m.start()] + t[m.end():]
    elif FEN_STYLE.search(t):
        pb.append('style « %s » sur une page hors de FENETRES_C %s' % (C.STYLE_FENETRE_ID, rel))
    x = seule_passe(b, tf)
    if x:
        pb.append('%s : %s' % (x, rel))
    if not ESSAI and calcul(rel) != t:
        pb.append('page différente du calcul de palette_c.py depuis le commit de base ' + rel)

# ---------------------------------------------------------------- 1 bis. galeries
for rel in GALERIES:
    t, b = lire(rel), base(rel)
    if t is None or b is None or t == b:
        continue
    faites += 1
    if t.count(C.GALERIE_REGLE) != 1 or t.replace(C.GALERIE_REGLE, '', 1) != b:
        pb.append('galerie changée autrement que par la règle des liens en sombre ' + rel)
    if not ESSAI and calcul(rel) != t:
        pb.append('galerie différente du calcul de palette_c.py ' + rel)

# ---------------------------------------------------------------- 2. pages à part
for x in A_PART:
    o, rel = x['origine'], x['page']
    if base(rel) is not None:
        pb.append('page à part déjà dans le commit de base (palette_c la corrige à sa place : vérifier à la main) ' + rel)
        continue
    t, ob = lire(rel), base(o)
    if t is None:
        pb.append('page à part absente ' + rel)
        continue
    faites += 1
    if ob is None:
        pb.append('origine absente du commit de base ' + o)
        continue
    if not x.get('alertes_avant'):
        pb.append('page à part d’un écran sans alerte « contraste » mesurée ' + rel)
    la, lp = lis(ob), lis(t)
    _, kp = P.palette(ob)
    suite = ([LIGNE_P_LI] if kp else []) + [ligne_li(rel)]
    if not lp or 'Correction proposée' not in lp[0] or lp[1:1 + len(la)] != la or lp[1 + len(la):] != suite:
        pb.append('bande de la page à part : « Correction proposée », puis les lignes de l’origine telles quelles, puis les lignes '
                  'des passes P et C, la dernière ' + rel)
    t_cmp = t
    if not ASIDE.search(ob):
        t_cmp = BANDE_C2.sub('', t, count=1)
        if t_cmp == t:
            pb.append('origine sans bande : style « bande-c2 » absent de la page à part ' + rel)
    t_cmp = FEN_STYLE.sub('', t_cmp, count=1)
    y = seule_passe(ob, t_cmp, P_AVANT, P_APRES)
    if y:
        pb.append('%s : %s' % (y, rel))
    if not ESSAI and calcul(rel) != t:
        pb.append('page à part différente du calcul de palette_c.py depuis l’origine du commit de base ' + rel)

# ---------------------------------------------------------------- 2 bis. écrans gardés sans page à part
DANS_LA_PASSE = set(EN_PLACE) | set(GALERIES) | {x['page'] for x in A_PART} | {x['copie'] for x in COPIES}
# 4 bis. pages d'abonnement (décision de l'éditeur du 19/12/2026 : aucun travail sur les abonnements) : exclues, hors de la passe,
# telles qu'au commit de base (mesure/abonnements-exclus.txt)
ABONNEMENTS = [x['page'] for x in L.get('abonnements', [])]
for p in ABONNEMENTS:
    if p in DANS_LA_PASSE:
        pb.append('page d’abonnement dans la passe ' + p)
    elif not ESSAI and os.path.exists(EC + p) and (lire(p) or '') != (base(p) or ''):
        pb.append('page d’abonnement changée ' + p)
for p in sorted(DANS_LA_PASSE):
    if C.abonnement(p):
        pb.append('page d’abonnement dans la passe, absente des exclues de la liste ' + p)
for x in SANS:
    for f in [x['origine'], x['page_a_part_non_creee']] + x['copies_non_refaites']:
        if f in DANS_LA_PASSE:
            pb.append('écran gardé sans page à part : %s est dans la passe' % f)

# ---------------------------------------------------------------- 3. copies refaites depuis leur page à part
TITRE = re.compile(r'<title>.*?</title>', re.S)
META = re.compile(r'<meta\b[^>]*name="description"[^>]*>')
for x in COPIES:
    rel, pap = x['copie'], x['page_a_part']
    t, cb, tp = lire(rel), base(rel), lire(pap)
    if t is None or tp is None or cb is None:
        pb.append('copie, page à part ou copie du commit de base absente ' + rel)
        continue
    faites += 1
    gab = lambda s: META.sub('', TITRE.sub('', sans_bande(s), count=1), count=1)  # noqa: E731
    if gab(t) != gab(tp):
        pb.append('copie : HTML différent de celui de sa page à part (hors bande, titre et description) ' + rel)
    tb = TITRE.search(cb)
    if tb and TITRE.search(t).group(0) != tb.group(0):
        pb.append('copie : titre changé ' + rel)
    la, lp = lis(cb), lis(t)
    if lp[:len(la)] != la or not lp or lp[-1] not in LIGNES_LI:
        pb.append('copie : lignes de bande d’avant telles quelles, puis les lignes nouvelles, la ligne de la passe C la dernière ' + rel)
    if not ESSAI and calcul(rel) != t:
        pb.append('copie différente du calcul de palette_c.py ' + rel)

sortie_nom = PC + ('o-porte-C-essai.txt' if ESSAI else 'o-porte-C.txt')


def finir(comptes_txt=''):
    sortie = ['passe C%s (base %s) : %d pages à leur place, %d galeries, %d pages à part, %d copies ; %d pages changées vérifiées ; '
              '%d pages de la liste sans rien à changer (aucune règle ne s’y applique) ; %d pages d’abonnement exclues, telles qu’au '
              'commit de base ; %d problèmes ; %d avertissements' % (
                  ' — essai' if ESSAI else '', BASE[:12], len(EN_PLACE), len(GALERIES), len(A_PART), len(COPIES), faites,
                  len(sans_changement), len(ABONNEMENTS), len(pb), len(av))]
    if sans_changement:
        sortie.append('  sans rien à changer : ' + ', '.join(sans_changement[:40]) + (' …' if len(sans_changement) > 40 else ''))
    if comptes_txt:
        sortie.append(comptes_txt)
    sortie += ['  PROBLÈME ' + l for l in pb] + ['  à relire ' + l for l in av]
    print('\n'.join(sortie[:200]))
    with open(sortie_nom, 'w', encoding='utf-8') as f:
        f.write('\n'.join(sortie) + '\n')
    sys.exit(1 if pb else 0)


if ESSAI:
    finir()

# ---------------------------------------------------------------- 4. origines et autres fichiers inchangés
for o in sorted({x['origine'] for x in A_PART} | {x['origine'] for x in SANS}):
    if (lire(o) or '') != (base(o) or ''):
        pb.append('page d’origine modifiée ' + o)
for x in SANS:
    if os.path.exists(EC + x['page_a_part_non_creee']):
        pb.append('page à part créée pour un écran gardé sans alerte ' + x['page_a_part_non_creee'])
PERMISES = DANS_LA_PASSE | {C.LISEZMOI}
chg = set(git('diff', '--name-only', BASE, '--', PREF).stdout.split())
chg |= set(git('ls-files', '--others', '--exclude-standard', '--', PREF).stdout.split())
for f in sorted(chg):
    rel = f[len(PREF):] if f.startswith(PREF) else f
    if HORS.search(rel) or rel in PERMISES:
        continue
    pb.append('fichier changé ou ajouté hors de la passe : ' + rel)
if not os.path.exists(EC + C.LISEZMOI):
    pb.append('LISEZMOI absent : ' + C.LISEZMOI)
else:
    lz = open(EC + C.LISEZMOI, encoding='utf-8').read()
    if ENTETE not in lz:
        pb.append('en-tête du ' + C.LISEZMOI)
    lignes = {tuple(c.strip(' `') for c in l.split('|')[1:3]) for l in lz.splitlines() if l.startswith('| ')}
    changees = [p for p in sorted(DANS_LA_PASSE) if (lire(p) or '') != (base(p) or '')]
    manque = [p for p in changees if tuple(p[:-5].split('/', 1)) not in lignes]
    if manque:
        pb.append('%s sans ligne pour %d pages (%s…)' % (C.LISEZMOI, len(manque), manque[0]))

# ---------------------------------------------------------------- 5. palette_c.py compter
r = subprocess.run([sys.executable, '-I', PC + 'palette_c.py', 'compter'] + ([OPT_V] if OPT_V else []), capture_output=True,
                   text=True)
m = re.search(r'à faire : (\d+) pages .*signalements (\d+)', r.stdout)
if r.returncode != 0 or not m:
    pb.append('palette_c.py compter a échoué : ' + (r.stderr or r.stdout)[-400:])
elif m.group(1) != '0' or m.group(2) != '0':
    pb.append('palette_c.py compter : %s pages à faire, %s signalements' % (m.group(1), m.group(2)))

# ---------------------------------------------------------------- 5 bis. mesure dans Chromium
if '--sans-navigateur' not in sys.argv:
    import mesurer
    import verif_5bis
    changees = [p for p in sorted(DANS_LA_PASSE) if os.path.exists(EC + p) and lire(p) != base(p)]
    ORIGINE = {x['page']: x['origine'] for x in A_PART}
    COPIE_DE = {x['copie']: x['source'] for x in COPIES}

    def avant_de(rel):
        o = ORIGINE.get(rel, COPIE_DE.get(rel, rel))
        return o, base(rel) if rel in COPIE_DE else base(o)

    mes = mesurer.mesurer_par(changees, lambda rel: (lire(rel),) + avant_de(rel), journal=False)
    json.dump(mes, open(PC + 'tmp/porte-C-mesure.json', 'w', encoding='utf-8'), ensure_ascii=False)
    # alertes « contraste », couleur sombre déjà au seuil changée, fenêtre recouverte : outils/verif_5bis.py, que
    # outils/essai_5bis.py essaie hors de la maquette
    pb.extend(verif_5bis.problemes(changees, mes, ORIGINE))

# ---------------------------------------------------------------- 6. contrôles officiels
res = arg('--resultats')
if res is None:
    r = subprocess.run([sys.executable, '-I', CTRL + 'tout.py', '--date', 'porte-C'], cwd=CTRL, capture_output=True, text=True)
    if r.returncode != 0:
        pb.append('controles/tout.py a échoué : ' + (r.stderr or r.stdout)[-600:])
    res = CTRL + 'resultats/porte-C'
    if os.path.isdir(res):
        with open(os.path.join(res, 'pages-suivies.json'), 'w', encoding='utf-8') as f:
            f.write(open(CTRL + 'pages-suivies.json', encoding='utf-8').read())
res = res if res.startswith('/') else os.path.join(R, res)
ref = arg('--avant') or (CTRL + 'resultats/avant-C' if os.path.isdir(CTRL + 'resultats/avant-C') else CTRL + 'resultats/porte-P')
ref = ref if ref.startswith('/') else os.path.join(R, ref)


def comptes(dossier, sp=False):
    d = os.path.join(dossier, 'site-public') if sp else dossier
    out = collections.OrderedDict()
    if not os.path.isdir(d):
        return out
    for f in sorted(os.listdir(d)):
        if f.endswith('.json') and f not in ('resume.json', 'pages-suivies.json'):
            j = json.load(open(os.path.join(d, f), encoding='utf-8'))
            if isinstance(j, dict) and 'nombre' in j:
                out[f[:-5]] = j['nombre']
    return out


c_av, c_ap = comptes(ref), comptes(res)
if not c_ap:
    pb.append('résultats des contrôles absents : ' + res)
if c_ap.get('contraste', 0) != 0 or 'contraste' not in c_ap:
    pb.append('contraste : %s erreur(s) après la passe (attendu : 0)' % c_ap.get('contraste', 'pas de résultat'))
for s, n in c_ap.items():
    if s in c_av and n > c_av[s]:
        pb.append('compte monté : %s %d → %d' % (s, c_av[s], n))
    elif s not in c_av:
        av.append('contrôle sans compte d’avant (%s) : %s %d' % (os.path.basename(ref), s, n))
sp_av, sp_ap = comptes(ref, True), comptes(res, True)
for s, n in sp_ap.items():
    if s in sp_av and n > sp_av[s]:
        av.append('compte monté (site public, hors de la passe) : %s %d → %d' % (s, sp_av[s], n))
ps = json.load(open(os.path.join(res, 'pages-suivies.json') if os.path.exists(os.path.join(res, 'pages-suivies.json')) else CTRL + 'pages-suivies.json', encoding='utf-8'))
suivies = {x['page'] for x in ps['suivies']}
ECARTEES = {x['page']: x for x in ps['ecartees']}
for x in A_PART:
    if x['origine'] in suivies:
        pb.append('origine encore suivie (sa page à part devrait l’écarter) : ' + x['origine'])
    if x['page'] not in suivies:
        e = ECARTEES.get(x['page']) or {}
        src = (e.get('preuve') or {}).get('source')
        if e.get('raison') == 'copie identique' and src in suivies:
            av.append('page à part écartée comme copie identique de %s, suivie, qui la contrôle : %s' % (src, x['page']))
        else:
            pb.append('page à part non suivie : ' + x['page'])
for x in SANS:
    if (ECARTEES.get(x['origine']) or {}).get('raison') == 'page à part':
        pb.append('écran gardé sans page à part écarté comme « page à part » : ' + x['origine'])
conf = open(os.path.join(res, 'conflits.md') if os.path.exists(os.path.join(res, 'conflits.md')) else CTRL + 'conflits.md', encoding='utf-8').read()
if any(l.startswith('## ') for l in conf.splitlines()):
    pb.append('conflit du registre ouvert (controles/conflits.md)')
finir('comptes : %s (avant : %s)' % (', '.join('%s %d' % kv for kv in c_ap.items()), os.path.basename(ref)))
