"""Finitions W26, tours 3 et 4 : preuve que les conditions ajoutées aux portes ne sont pas plus faibles. Chaque condition
(code recopié des portes W26a et W26b, tours 3 et 4) est appliquée à l'état d'avant de chaque page (tour 3 :
avant-finitions-tour3/pages/ pour le lot 1, avant-finitions-tour3/lot2/pages.tgz pour le lot 2 ; tour 4 :
avant-finitions-tour4/pages/), qui doit être refusé, puis à la page actuelle, qui doit être acceptée. Lecture seule ;
imprime une ligne par page et condition, et le compte.

  python3 -I preuve_conditions.py
"""
import re
import sys
import tarfile

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
T = R + 'etude-w20/travail/W26/'
AV1 = T + 'avant-finitions-tour3/pages/'
AV2 = T + 'avant-finitions-tour3/lot2/pages.tgz'
AV4 = T + 'avant-finitions-tour4/pages/'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)


def lire(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read()


TGZ = tarfile.open(AV2)


def avant(c):
    if c == 'donnees-fixes-des-images.md':
        return lire(T + 'avant-finitions-tour3/lot2/donnees-fixes-des-images.md')
    try:
        return lire(AV1 + c.replace('/', '__'))
    except OSError:
        return TGZ.extractfile(c).read().decode('utf-8')


def avant4(c):
    return lire(AV4 + c.replace('/', '__'))


# porte W26b, F (tour 4) : onglet « Livre de police » sans nombre sur une page B9, et nombre de l'onglet égal aux rachats
# sans pièce d'identité du livre (filtre « Pièce manquante », sinon lignes du livre ; aucun nombre sans livre)
ONGLET_LP = re.compile(r'''data-r='\{[^']*"x":"lp"[^']*\}'[^>]*>(Livre de police\b.*?)</button>''', re.S)
FILTRE_LP = re.compile(r'data-k="e" data-v="pid"[^>]*>Pièce manquante<span class="n">(\d+)</span>')
LIGNE_LP = re.compile(r'<tr(?: class="[^"]*"| )?><td class="lp-nc".*?</tr>', re.S)
CELLULE_LP = re.compile(r'<td(?: class="")?\s+data-l="Pièce d’identité ou facture">(.*?)</td>', re.S)


def onglet_lp_faux(h):
    hv = BANDE.sub('', h)
    b9 = ('chip bad s">Manquante' in hv or 'data-a="lpid"' in hv or re.search(r'Pièce manquante<span class="n">[1-9]', hv)
          or 'sans pièce d’identité</b>' in hv
          or not re.search(r'''data-r='\{[^']*"x":"lp"[^']*\}'[^>]*>Livre de police</button>''', hv))
    hv = SANS_CSS_JS.sub('', hv)
    fl = FILTRE_LP.findall(hv)
    n = int(fl[0]) if fl else sum(1 for m in LIGNE_LP.finditer(hv) for c in [CELLULE_LP.search(m.group(0))]
                                  if c and ('Manquante' in c.group(1) or 'data-a="lpid"' in c.group(1)))
    att = 'Livre de police' if n == 0 else 'Livre de police <span>%d</span>' % n
    return bool(b9) or any(' '.join(m.group(1).split()) != att for m in ONGLET_LP.finditer(hv))


# porte W26a, F, et porte W26b, F (tour 3) : page figée sans fenêtre
FIGEE = re.compile(r'<header class="top" inert(?:="")?>|<div class="shell" inert(?:="")?>|<div class="pile-m__page" inert(?:="")?>')
FENETRE = re.compile(r'role="dialog"|role="alertdialog"|class="voile|class="[^"]*\bpile-m__voile|<div class="ov"')
SANS_CSS_JS = re.compile(r'<style\b[^>]*>.*?</style>|<script\b[^>]*>.*?</script>', re.S)


def figee(h):
    hv = SANS_CSS_JS.sub('', BANDE.sub('', h))
    return bool(FIGEE.search(hv) and not FENETRE.search(hv)) or bool(re.search(r'\binert\b', hv) and not FENETRE.search(hv))


# porte W26a, F (Q2c) : compteurs de l'« À faire » égaux à ceux de R15.2-a-faire-du-cabinet
def compteurs_a_faire(h):
    h = re.sub(r'<aside\b[^>]*class="annotation".*?</aside>', '', h, flags=re.S)
    return (re.findall(r'<button class="filtre[^"]*">([^<]+)<span class="filtre__nombre">(\d+)</span>', h),
            re.findall(r'<span(?: class="on")?>([^<]+)<small>(\d+)</small></span>', h))


REF = compteurs_a_faire(lire(EC + 'images-module-15/R15.2-a-faire-du-cabinet.html'))


def compteurs_faux(h):
    return compteurs_a_faire(h) != REF or ('compteurs seuls : « Tout » 43, « Tous les dossiers » 43, « Pour information » 13 '
                                           'et « Lebrun Mobile » 5') not in h


# porte W26b, F (B9) : F21.1-077
def f077_faux(h):
    hv = BANDE.sub('', h)
    o = hv.find('aria-label="Compléter la pièce d’identité"')
    w = hv[o:hv.find('</form>', o)] if o >= 0 else ''
    exiges = ('<input name="n" type="hidden" value="2027-147"/>', '<input autocomplete="off" name="num" value=""/>',
              '<input max="2027-12-03" name="dt" type="date" value=""/>',
              '<input name="aut" placeholder="Préfecture, mairie, consulat…" value=""/>',
              '<li><span>Pièce d’identité</span><span>Carte nationale d’identité<small class="blk muted">n° K4TR8N2PX · '
              '09/05/2022 · Préfecture du Rhône</small></span></li>')
    return ('chip bad s">Manquante' in hv or 'data-a="lpid"' in hv or 'Pièce manquante<span class="n">1' in hv
            or 'sans pièce d’identité</b>' in hv or any(x not in w for x in exiges)
            or any(x in hv for x in ('F4KZR29T7', '12/06/2019', 'Préfecture du Rhône"')))


# porte W26a, F (tour 3) : forme des marques
MARQUE_MAL = re.compile(r'\(([^()]*?)décision de Claude, option recommandée')


def marque_mal(h):
    return any(m.group(1).strip() for m in MARQUE_MAL.finditer(h))


def w26a26_faux(h):
    return 'ne prévoit pas le juridique, selon QW26a-1 (décision de Claude, option recommandée) : les pages' not in h


def w31_faux(h):
    return 'missions-du-cabinet.md l. 15), selon QW26a-2 (décision de Claude, option recommandée).' not in h


# porte W26b, F (tour 3) : contraste des boutons principaux des E14.2 de module-14
def e142_faux(h):
    css = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', h, re.S))
    r = '.b.p{background:#047857;border-color:#047857}'
    return r not in css or css.rfind(r) < css.rfind('{--ac:var(--p600)')


def galerie_fausse(h):
    return 'où va chacune de ses 30 lignes' in h or 'où va chacune de ses 29 lignes' not in h


CAS = []
for c in ('images-module-18/R18.1-onglets-paie-0702-sarah-v.html',
          'images-module-18/R18.1-onglets-role-sans-acces-conseil-0702-sarah-v.html',
          'images-module-18/R18.1-onglets-role-sans-acces-juridique-0702-sarah-v.html',
          'images-module-17/N17.12-fec-produit-dossier-telechargement-etat-fec-prod.html',
          'images-module-17/N17.12-fec-produit-remis-societe-etat-fec-remis.html',
          'images-module-17/N17.12-mois-novembre-fige-confirmation-etat-fige.html',
          'images-module-17/N17.12-saisie-ecriture-formulaire-nouvelle-ecriture-apres.html'):
    CAS.append((c, 'figée sans fenêtre (B6)', figee))
for n in TGZ.getnames():
    if n.startswith('images-module-14/') or n.startswith('images-module-18/') or n == 'images-module-15/index.html':
        continue
    CAS.append((n, 'figée sans fenêtre (B6)', figee))
for c in ('images-module-15/R15.2-a-faire-filtre-par-dossier.html', 'images-module-18/F18.2-R15.2-a-faire-filtre-par-dossier.html'):
    CAS.append((c, 'compteurs 43/13/43/5 (Q2c)', compteurs_faux))
CAS.append(('images-module-21/F21.1-077-livre-de-police-completer-la-piece-d-identite.html', 'pièce et formulaire (B9)',
            f077_faux))
CAS.append(('images-module-18/R18.1-onglets-sans-mission-juridique-0633-claire-d.html', 'marque QW26a-1 (T3m)', w26a26_faux))
CAS.append(('images-module-18/R18.1-onglets-sans-mission-juridique-0633-claire-d.html', 'mot devant la marque (T3m)', marque_mal))
CAS.append(('images-module-18/R18.1-onglets-lien-termine-paie-0731-claire-d.html', 'marque QW26a-2 (T3m)', w31_faux))
CAS.append(('images-module-18/R18.1-onglets-lien-termine-paie-0731-claire-d.html', 'mot devant la marque (T3m)', marque_mal))
for c in ('images-module-14/E14.2-tva-credit-a-verifier.html', 'images-module-14/E14.2-noter-une-ca3.html'):
    CAS.append((c, 'contraste .b.p (T3c)', e142_faux))
CAS.append(('images-module-15/index.html', '29 lignes (T3g)', galerie_fausse))
CAS.append(('donnees-fixes-des-images.md', 'mot devant la marque (T3m)', marque_mal))

CAS4 = []
for c in ('images-module-21/F21.1-077-livre-de-police-completer-la-piece-d-identite.html',
          'images-module-21/F21.1-206-livre-de-police-completer-la-piece-d-identite.html',
          'images-module-21/N21.1-cloture-livre-police-etablissement.html',
          'images-module-22/F21b.3-livre-de-police-phrase-du-cabinet.html',
          'images-module-22/N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph.html',
          'images-module-22/N21b.3-cloture-livre-police-etablissement-confirmation.html',
          'images-module-22/N21b.3-cloture-livre-police-etablissement-confirmation-apres.html',
          'images-module-22/F21b.4-stock-et-occasions-phrase-du-cabinet.html'):
    CAS4.append((c, 'onglet « Livre de police » (B9, t4)', onglet_lp_faux))

ok = 0
for c, quoi, faux in CAS + CAS4:
    av, ac = faux(avant4(c) if (c, quoi, faux) in CAS4 else avant(c)), faux(lire(EC + c))
    bon = av and not ac
    ok += bon
    print('%s  %-30s avant : %-8s maintenant : %-8s %s' % ('OK ' if bon else 'NON', quoi, 'refusée' if av else 'acceptée',
                                                            'refusée' if ac else 'acceptée', c))
print('%d cas, %d où l’état d’avant est refusé et la page actuelle acceptée' % (len(CAS) + len(CAS4), ok))
sys.exit(0 if ok == len(CAS) + len(CAS4) else 1)
