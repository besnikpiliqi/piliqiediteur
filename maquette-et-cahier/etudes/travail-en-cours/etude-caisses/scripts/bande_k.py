"""Ligne de bande de chaque changement du plan K (champ « bande » de plan.json), et simulation du contrôle c-bande-ecran sur
l'écran « après » de chaque page du plan.

Ligne de bande : le texte du changement, tel quel (paires « avant » → « après » comprises : une ligne plus bas qui cite
l'« après » d'une ligne d'avant la remplace, comme le lit controles/c-bande-ecran.py), suivi de ses règles en court (fichier et
ligne, questions, sans leurs explications entre parenthèses). Une paire de balisage (« <button … class="cx-tile on" …> » →
« … ») s'écrit en mots. Une copie n'a pas de ligne : copies_k.py lui donne celles de sa source.

Lancé seul (python3 -I bande_k.py) : simule c-bande-ecran sur chaque page du plan (lignes de bande au commit de base, puis les
lignes nouvelles ; écran « après » simulé comme simuler_porte.py, attributs de la page compris) et écrit
o-simulation-bande-ecran.txt. Aucune page de la maquette n'est lue en écriture."""
import html as H
import json
import os
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
ICI = R + 'etude-caisses/'
DEPOT = R + 'maquette'
PREF = 'maquette-et-cahier/en-cours/'
EC = DEPOT + '/' + PREF
BASE = '7464d804'

# paire de balisage de la tuile choisie (option légère : la tuile ne se marque plus choisie, ecrans.md l. 106)
TUILE = re.compile(r'«\s*<button aria-pressed="true" class="cx-tile on" data-a="lxt" data-k="" data-v="" type="button">\s*»\s*→\s*'
                   r'«\s*<button aria-pressed="false" class="cx-tile" data-a="lxt" data-k="" data-v="" type="button">\s*»')
EN_MOTS = 'la tuile « Ventes » (toutes les ventes) ne se marque plus choisie : aria-pressed passe à false, la classe « on » part'


def courtes(regles):
    """Règles sans leurs explications entre parenthèses : « ecrans.md l. 106 (les tuiles…) ; QM125 a » → « ecrans.md l. 106 ;
    QM125 a »."""
    s = regles
    while True:
        s2 = re.sub(r'\s*\([^()]*\)', '', s)
        if s2 == s:
            break
        s = s2
    s = re.sub(r'\s+', ' ', s).strip()
    return re.sub(r'\boption légère\b', 'option légère du 19/12/2026', s)


def bande(ch):
    """Ligne de bande d'un changement (texte brut ; le dessinateur l'écrit dans <li>, étiquette en <b>, < > & échappés)."""
    t = ch['texte']
    if t.startswith('Copie · '):
        return ''
    t = TUILE.sub(EN_MOTS, t)
    if re.search(r'<[a-z/]', t):
        raise SystemExit('bande_k : balisage resté dans un changement : ' + t[:160])
    r = courtes(ch['regles'])
    return '%s (%s)' % (t, r) if r else t


# ---------------------------------------------------------------- simulation de c-bande-ecran
PAIRE_CTRL = re.compile(r'«\s*([^«»]{1,400}?)\s*»\s*→\s*«\s*([^«»]{0,400}?)\s*»')
AUTRE_PAGE = re.compile(r'\.html|galerie|\bcopie\b|\bcopies\b|index|e-mail envoyé|courriel|PDF|images? |capture|bande', re.I)
PAIRE = re.compile(r'«\s*([^«»]+?)\s*»\s*→\s*«\s*([^«»]+?)\s*»')
BALISAGE = re.compile(r'<|class=|\w--\w')


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\u00a0', ' ').replace('\u202f', ' ')).strip()


def norm(s):
    """Comme controles/c-bande-ecran.py."""
    s = H.unescape(s).replace('·', ' ').replace('•', ' ')
    s = s.replace('’', "'").replace('ʼ', "'").replace('\u00a0', ' ').replace('\u202f', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def sep(s):
    return re.sub(r'\s+', ' ', (s or '').replace('·', ' ')).strip()


def base(rel):
    r = subprocess.run(['git', '-C', DEPOT, 'show', BASE + ':' + PREF + rel], capture_output=True, text=True,
                       env=dict(os.environ, GIT_OPTIONAL_LOCKS='0'))
    return r.stdout if r.returncode == 0 else None


def items(txt):
    m = re.search(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>(.*?)</aside>', txt or '', re.S)
    if not m:
        return []
    return [norm(re.sub(r'<[^>]+>', '', li)) for li in re.findall(r'<li\b.*?</li>', m.group(1), flags=re.S)]


def ecran_et_attributs(txt):
    t = re.sub(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', ' ', txt, flags=re.S)
    at = [m.group(1) for m in re.finditer(r'<title>(.*?)</title>', t, flags=re.S)]
    at += [m.group(1) for m in re.finditer(r'\b(?:alt|aria-label|title|value|placeholder|data-tip|content)="([^"]*)"', t)]
    e = re.sub(r'<(script|style|svg|title)\b.*?</\1>|<!--.*?-->', ' ', t, flags=re.S)
    e = re.sub(r'<[^>]+>', ' ', e)
    return ns(H.unescape(e)), ns(H.unescape(' '.join(at)))


def avant_fleches(texte):
    out = []
    corps = texte.split(' · ', 1)[1] if ' · ' in texte else texte
    morceaux = corps.split('→')
    for k, m in enumerate(morceaux[:-1]):
        seg = re.split(r' ; ', m)[-1] if k else m
        seg = seg.split('»', 1)[1] if k and seg.count('»') > seg.count('«') else seg
        out += [ns(y) for y in re.findall(r'«\s*([^«»]+?)\s*»', seg)]
    return out


def bornes(a):
    return re.compile(r'(?<!\w)' + re.escape(a) + r'(?!\w)')


def apres(x, texte_page):
    """Écran « après » simulé (comme simuler_porte.py) : paires appliquées dans l'ordre, ajouts au bout, retraits ôtés."""
    e, at = ecran_et_attributs(texte_page)
    e = sep(e)
    for ch in x['changements']:
        t = ch['texte']
        if t.startswith('Retiré · '):
            for a in avant_fleches(t):
                e = bornes(sep(a)).sub(' ', e)
            e = sep(e)
            continue
        if t.startswith('Ajout · '):
            e = e + ' ' + ' '.join(sep(y) for y in re.findall(r'«\s*([^«»]+?)\s*»', t))
            continue
        for a, b in PAIRE.findall(t):
            if BALISAGE.search(a) or BALISAGE.search(b):
                continue
            a_s, b_s = sep(ns(a)), sep(ns(b))
            e = bornes(a_s).sub(lambda m: b_s, e)
            at = bornes(a_s).sub(lambda m: b_s, at)
    return norm(e + ' ' + at)


def simuler(plan):
    """Erreurs que c-bande-ecran trouverait sur l'écran « après » de chaque page du plan (copies : celles de leur source)."""
    erreurs, n_pages, n_paires = [], 0, 0
    for lt in plan['ordre_des_lots']:
        for x in plan['lots'][lt]:
            if x['facon'] == 'copie':
                continue
            n_pages += 1
            pg = x['page']
            t_base = base(pg) if x['facon'] != 'nouveau' else None
            lu = t_base if t_base is not None else base(x['source'])
            if lu is None:
                erreurs.append((pg, 'page de départ illisible au commit de base', ''))
                continue
            anciennes = items(t_base) if t_base is not None else []
            nouvelles = [norm(ch['bande']) for ch in x['changements'] if ch.get('bande')]
            lignes = anciennes + nouvelles
            ecr = apres(x, lu)

            def dans(s):
                return re.search(r'(?<!\w)' + re.escape(s) + r'(?!\w)', ecr) is not None
            paires = []
            for rang, ligne in enumerate(lignes):
                if not re.match(r'(Changé|Données fixes|Ajout|Corrigé|Complété)\b', ligne):
                    continue
                for m in PAIRE_CTRL.finditer(ligne):
                    a, b = norm(m.group(1)), norm(m.group(2))
                    contexte = ligne[max(0, m.start() - 160):m.start()] + ligne[m.end():m.end() + 60]
                    if len(a) < 4 or len(b) < 4 or '…' in a or '…' in b or '[' in a or '[' in b:
                        continue
                    if any(re.search(r'[{}<>]|var\(|class=|^\.|\w--\w', s) for s in (m.group(1).strip(), m.group(2).strip())):
                        continue
                    if AUTRE_PAGE.search(contexte) or 'retir' in contexte.lower():
                        continue
                    paires.append((ligne, a, b, rang))
            xy = [(l, a, b) for l, a, b, _ in paires]
            for i, (ligne, a, b, rang) in enumerate(paires):
                suite = xy[i + 1:]
                if any(a2 == b or a2 in b or (len(b) >= 4 and b in a2) or ns(a2)[:12] == ns(b)[:12] for _, a2, _ in suite):
                    continue
                if any(b in l for k, l in enumerate(lignes) if k != rang and re.match(r'(Changé|Retiré|Données fixes|Corrigé)\b', l)):
                    continue
                if 'NNN' in b:
                    continue
                n_paires += 1
                nouvelle = rang >= len(anciennes)
                if not dans(b):
                    erreurs.append((pg, 'après manquant (%s)' % ('ligne nouvelle' if nouvelle else 'ligne d’avant'), '« %s » → « %s »' % (a[:70], b[:70])))
                elif len(a) >= 10 and a not in b and dans(a) and not any(a in y2 for _, _, y2 in xy):
                    erreurs.append((pg, 'avant resté (%s)' % ('ligne nouvelle' if nouvelle else 'ligne d’avant'), '« %s » → « %s »' % (a[:70], b[:70])))
    return erreurs, n_pages, n_paires


if __name__ == '__main__':
    P = json.load(open(ICI + 'plan.json', encoding='utf-8'))
    sans = [ch['texte'][:60] for xs in P['lots'].values() for x in xs for ch in x['changements'] if 'bande' not in ch]
    if sans:
        sys.exit('plan.json sans champ « bande » (relancer ecrire_plan.py) : %d changements' % len(sans))
    err, n_pages, n_paires = simuler(P)
    tete = ('Simulation de c-bande-ecran sur les écrans « après » du plan K : %d pages (copies hors compte : celles de leur source), '
            '%d paires comparées, %d erreurs' % (n_pages, n_paires, len(err)))
    with open(ICI + 'o-simulation-bande-ecran.txt', 'w', encoding='utf-8') as f:
        f.write(tete + '\n' + ''.join('  %s · %s · %s\n' % e for e in err))
    print(tete)
    for e in err[:40]:
        print('  %s · %s · %s' % e)
