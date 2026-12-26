import re, os, sys, json, glob, html, filecmp, subprocess
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24n')
from bs4 import BeautifulSoup
from PIL import Image
import faire as F
from faire import PAGES, EC, AV, W, images, sans_marques, refuser_ecritures
from elements import element

pb = []
def pbm(n, msg): pb.append(f'page {n} : {msg}')
def lire(p): return open(p, encoding='utf-8').read()

def sans_bande(s):
    a = s.index('<aside'); b = s.index('</aside>', a) + len('</aside>')
    return s[:a] + s[b:], s[a:b]
def sans_style_w24n(s): return re.sub(r'<style id="w24n">.*?</style>', '', s, flags=re.S)

def retirer_vue(s):
    i = s.index('Vos dossiers</h2>'); a = s.rfind('<section class="carte">', 0, i); b = s.index('</section>', i) + 10
    return s[:a] + '§DOSSIERS§' + s[b:]

def texte(s):
    s, _ = sans_bande(s)
    s = re.sub(r'<(style|script)\b.*?</\1>', '', s, flags=re.S)
    t = BeautifulSoup(s, 'html.parser').get_text(' ')
    return re.sub(r'[\s\u00a0\u202f]+', ' ', t)
NB = re.compile(r'\d{1,3}(?: \d{3})+(?:,\d+)?|\d+(?:[,./:]\d+)*')
def nombres(t): return set(NB.findall(t))
CIT = re.compile(r'([A-Za-z0-9_.\-/]+\.(?:md|js)) l\. (\d+)')

def liens_attendus(chemin):
    out = set(); stem = os.path.basename(chemin)[:-5]
    for f in glob.glob(W + 'lots/*liens*.json'):
        try: d = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        items = d if isinstance(d, list) else d.get('liens', [])
        for it in items if isinstance(items, list) else []:
            if isinstance(it, dict) and str(it.get('page', '')).replace('.html', '').split('/')[-1] == stem and it.get('libelle'): out.add(it['libelle'])
    for f in glob.glob(W + 'lots/W*.json'):
        if 'liens' in f: continue
        try: d = json.load(open(f, encoding='utf-8'))
        except Exception: continue
        for e in d.get('ecrans', []):
            dp = e.get('depart', {})
            if dp.get('chemin') == chemin and dp.get('libelle'): out.add(dp['libelle'])
    return out

def marques_visibles(corps):
    vis = re.sub(r'<style\b.*?</style>', '', corps, flags=re.S)
    out = []
    for pat in ['dashed', 'data-etiquette', r'class="(?:[^"]*\s)?ajout(?:\s[^"]*)?"', r'class="(?:[^"]*\s)?correction(?:\s[^"]*)?"', 'p24-ligne-aj', 'p21-col', 'outline:']:
        if re.search(pat, vis): out.append(pat)
    return out

def verifier_page(n, chemin, sorte, src, el):
    nouv = lire(EC + chemin)
    if not nouv.rstrip().endswith('</html>'): pbm(n, 'ne finit pas par </html>')
    if sorte == 'copie':
        source = dict((a, b) for a, b, c, d, e in PAGES)[src]
        if not filecmp.cmp(EC + chemin, EC + source, shallow=False): pbm(n, f'pas identique à sa source (page {src})')
    else:
        avraw = lire(AV + chemin)
        av = sans_marques(avraw)
        if 'N26.4-' in chemin: av = refuser_ecritures(av)
        t1 = re.search(r'<title>(.*?)</title>', avraw, re.S).group(1); t2 = re.search(r'<title>(.*?)</title>', nouv, re.S).group(1)
        if t1 != t2: pbm(n, 'titre changé')
        corps_av, bande_av = sans_bande(av); corps_n, bande_n = sans_bande(nouv)
        corps_n = sans_style_w24n(corps_n)
        # le HTML hors de la liste des dossiers est identique à l'ancien (marques ôtées)
        if retirer_vue(corps_av) != retirer_vue(corps_n): pbm(n, 'le HTML hors de la liste des dossiers a changé')
        # l'élément ouvert dessus : identique octet pour octet (marques de travail ôtées, rien d'autre)
        a, b = element(av, *el); a2, b2 = element(nouv, *el)
        if av[a:b] != nouv[a2:b2]: pbm(n, f'élément {el} changé')
        # et, dans l'original, l'élément ne diffère que par les marques de travail
        ao, bo = element(avraw, *el)
        if sans_marques(avraw)[element(sans_marques(avraw), *el)[0]:element(sans_marques(avraw), *el)[1]] != av[a:b]: pbm(n, 'élément : normalisation incohérente')
        lis_av = re.findall(r'<li>(.*?)</li>', sans_bande(avraw)[1], re.S); lis_n = re.findall(r'<li>(.*?)</li>', bande_n, re.S)
        if not lis_n or not lis_n[0].startswith('<b>Corrigé le 21/12/2026</b>'): pbm(n, 'premier <li> de la bande')
        if lis_n and 'R13.1-accueil-proprietaire' not in lis_n[0]: pbm(n, 'ligne de fond : page de référence non nommée')
        if len(lis_n) != len(lis_av) + 1: pbm(n, f'bande : {len(lis_n)} lignes pour {len(lis_av)} avant')
        c_av = set(CIT.findall(' '.join(lis_av))); c_n = set(CIT.findall(' '.join(lis_n[1:])))
        for c in sorted(c_av - c_n): pbm(n, f'règle citée avant et disparue de la bande : {c[0]} l. {c[1]}')
        ta, tn = texte(avraw), texte(nouv)
        for x in sorted(nombres(ta) - nombres(tn)): pbm(n, f'nombre disparu : {x}')
        if re.search(r'magasin', corps_n, re.I) and not re.search(r'magasin', corps_av, re.I): pbm(n, 'mot « magasin » à l’écran')
        for pat in marques_visibles(corps_n): pbm(n, f'marque de travail à l’écran : {pat}')
        # un seul accueil, pas de démonstration ; « Déconnexion » seulement dans le menu du compte
        hors = corps_n
        if el[1] == 'pop wide':
            a3, b3 = element(corps_n, *el); hors = corps_n[:a3] + corps_n[b3:]
        for mot in ['Bonjour', 'Déconnexion', 'Ma démonstration', 'Vos priorités', 'À traiter']:
            vis = re.sub(r'<style\b.*?</style>', '', hors, flags=re.S)
            t = BeautifulSoup(vis, 'html.parser')
            txt = ' '.join(t.get_text(' ').split())
            if mot == 'À traiter':
                if re.search(r'À traiter(?! :)', txt) and 'Pièces à traiter' not in txt: pbm(n, f'« {mot} » à l’écran')
            elif mot in txt: pbm(n, f'« {mot} » à l’écran hors du menu du compte')
        # tableau : dix colonnes dans l'ordre, boîte qui défile, neuf lignes
        soup = BeautifulSoup(corps_n, 'html.parser')
        tab = soup.select_one('table.dos13')
        if tab is None: pbm(n, 'tableau absent')
        else:
            cols = [th.get_text(strip=True) for th in tab.select('thead th')]
            attendu = ['Dossier', 'SIREN', 'État de la société', 'Fin d’exercice', 'Établissements', 'Factures à encaisser', 'Charges', 'Lié depuis', 'Mon rôle', '']
            if cols != attendu: pbm(n, f'colonnes : {cols}')
            if len(tab.select('tbody tr')) != 9: pbm(n, 'le tableau n’a pas neuf lignes')
            if not tab.find_parent(class_='tw13'): pbm(n, 'boîte .tw13 absente')
            for tr in tab.select('tbody tr'):
                tds = tr.find_all('td')
                if len(tds) != 10: pbm(n, 'ligne à ' + str(len(tds)) + ' cellules')
        # les filtres et le choix « Établissement de facturation » restent au-dessus
        for t in ['Tous', 'Liés', 'Non liés', 'Invitations envoyées', 'Liens terminés', 'Établissement de facturation']:
            if t not in texte(nouv): pbm(n, f'« {t} » absent')
        if 'N26.4-' in chemin:
            ecr = re.findall(r'<span class="geste-refuse13" aria-disabled="true">.*?</svg>(.*?)</span>', corps_n, flags=re.S)
            if sorted(set(ecr)) != sorted(F.ECRITURES): pbm(n, f'gestes refusés : {sorted(set(ecr))}')
        else:
            if re.search(r'geste-refuse13" aria-disabled', corps_n): pbm(n, 'geste refusé sans bandeau qui le dise')
        for lib in sorted(liens_attendus(chemin)):
            if lib not in nouv and html.escape(lib) not in nouv and html.escape(lib, quote=False) not in nouv:
                pbm(n, f'libellé de lien perdu : {lib}')
    pm = os.path.getmtime(EC + chemin)
    for im in images(chemin):
        if not os.path.exists(EC + im): pbm(n, 'image absente ' + im); continue
        if os.path.getmtime(EC + im) < pm: pbm(n, 'image plus ancienne que la page : ' + im)
        try: Image.open(EC + im).load()
        except Exception as e: pbm(n, f'image illisible {im} : {e}')

for n, ch, so, src, el in PAGES: verifier_page(n, ch, so, src, el)

if os.path.exists(EC + 'images-module-03/R3.5-menu-du-cabinet-version-des-regles.html'):
    import verifier_r35
    for p in verifier_r35.verifier(): pb.append(p)

for l in pb: print(l)
print(f'{len(pb)} problème' + ('s' if len(pb) > 1 else ''))
