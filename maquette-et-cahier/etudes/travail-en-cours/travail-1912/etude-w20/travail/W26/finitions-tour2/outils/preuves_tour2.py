"""Tour 2 des finitions W26 : preuves sur les pages (lecture seule).
 1. Q2 : sur chaque page de la liste, tuile « À faire » = carte (verif-compte) = « Tout » = « Tous les dossiers » = lignes ;
    les nombres de l'« À faire » que dit la bande (tuile « N · », « passent à N entrées », « « À faire » N (», « disent N »,
    « Cette page montre N entrées ») égalent ceux de la page.
 2. Parenthèses doublées « (QW26a-1, (décision » : aucune, dans toute la maquette (hors depart-*).
 3. Pages « À traiter » retiré, R18.4 juriste, pages « TVA » de Jean P., F21.1-198/202/206 : ce que dit la tâche."""
import os, re, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
T = R + 'etude-w20/travail/W26/'
sys.path.insert(0, T + 'finitions')
import finitions as FIN  # noqa: E402
probs = []


def lire(p):
    return open(EC + p, encoding='utf-8').read()


def un(motif, s, quoi, p):
    m = re.findall(motif, s)
    if len(m) != 1:
        probs.append('%s : %s trouvé %d fois' % (p, quoi, len(m)))
        return None
    return int(m[0])


# 1. Q2
q2 = [l.strip() for l in open(T + 'relecture-finale/qw26a1-programmer-0633.txt') if l.strip()]
for p in q2:
    s = lire(p)
    bande = FIN.BANDE.search(s).group(0)
    corps = FIN.BANDE.sub('', s)
    tuile = un(r'<span class="chiffre__libelle">À faire</span><span class="chiffre__valeur">(\d+)</span>', corps, 'tuile', p)
    carte = un(r'<span class="verif-compte">(\d+)</span>', corps, 'carte', p)
    tout = un(r'<button class="filtre filtre--actif">Tout<span class="filtre__nombre">(\d+)</span>', corps, 'Tout', p)
    tous = un(r'<span class="on">Tous les dossiers<small>(\d+)</small>', corps, 'Tous les dossiers', p)
    info = un(r'<button class="filtre">Pour information<span class="filtre__nombre">(\d+)</span>', corps, 'Pour information', p)
    lebrun = un(r'<span>Lebrun Mobile<small>(\d+)</small>', corps, 'Lebrun Mobile', p)
    ul = corps.find('<ul class="liste13">')
    lignes = len(re.findall(r'<li[ >]', corps[ul:corps.find('</ul>', ul)]))
    if len({tuile, carte, tout, tous, lignes}) != 1:
        probs.append('%s : tuile %s, carte %s, Tout %s, Tous %s, lignes %s' % (p, tuile, carte, tout, tous, lignes))
    for motif, val, quoi in [(r'tuile « (\d+) · \d urgentes » → « (\d+)', None, 'tuile → '),
                             (r'Les compteurs restent (\d+)', tuile, 'restent'),
                             (r'passent à (\d+) entrées', tuile, 'passent à'),
                             (r'« À faire » (\d+) \(la tuile', tuile, '« À faire » N (la tuile'),
                             (r'disent (\d+), avec la ligne', tuile, 'disent N'),
                             (r'Cette page montre (\d+) entrées', tuile, 'Cette page montre'),
                             (r'« Pour information » (\d+) et « Lebrun Mobile » (\d+)', None, 'Pour information et Lebrun'),
                             (r'« Pour information » (\d+) → « Pour information » (\d+)', None, 'Pour information →')]:
        for m in re.finditer(motif, bande):
            g = m.groups()
            if quoi == 'tuile → ':
                if int(g[1]) != tuile:
                    probs.append('%s : bande « %s » ≠ tuile %s' % (p, m.group(0), tuile))
            elif quoi == 'Pour information et Lebrun':
                # vrai de la page de 43 lignes (R15.2, F3.15, F18.2-R15.2) : la page même
                if tuile == 43 and (int(g[0]) != info or int(g[1]) != lebrun):
                    probs.append('%s : bande « %s » ≠ page %s/%s' % (p, m.group(0), info, lebrun))
            elif quoi == 'Pour information →':
                if int(g[1]) != info:
                    probs.append('%s : bande « %s » ≠ page %s' % (p, m.group(0), info))
            elif quoi == 'passent à' and tuile != int(g[0]):
                # les pages qui ajoutent des lignes disent la tuile d'origine (43) puis la leur
                if not re.search(r'tuile « 43 · \d urgentes » → « %d' % tuile, bande):
                    probs.append('%s : bande « %s » ≠ tuile %s' % (p, m.group(0), tuile))
            elif quoi not in ('passent à',) and int(g[0]) != val:
                if quoi == 'restent' or quoi == 'Cette page montre' or quoi == 'disent N' or quoi.startswith('« À faire »'):
                    probs.append('%s : bande « %s » ≠ tuile %s' % (p, m.group(0), tuile))
print('Q2 :', len(q2), 'pages contrôlées')

# 2. parenthèses doublées
n_pd = 0
for d in sorted(os.listdir(EC)):
    if not d.startswith('images-module-'):
        continue
    for f in os.listdir(EC + d):
        if f.endswith('.html') and not f.startswith('depart-'):
            if '(QW26a-1, (décision' in open(EC + d + '/' + f, encoding='utf-8').read():
                n_pd += 1
                probs.append('%s/%s : parenthèses doublées' % (d, f))
print('parenthèses doublées :', n_pd)

# 3. pages précises
for p in FIN.ATR:
    s = FIN.BANDE.sub('', lire(p))
    for x in ['(5 dossiers)', 'Cinq lignes « Pour information ».</span>', '<span class="verif-compte">29 lignes</span>',
              '« Tous 29 »', '« À planifier » (10)</span>']:
        if s.count(x) != 1:
            probs.append('%s : « %s » %d fois' % (p, x, s.count(x)))
    for x in ['(6 dossiers)', 'Six lignes « Pour information »', 'Tous 30', '« À planifier » (11)', '30 lignes']:
        if x in s:
            probs.append('%s : « %s » reste' % (p, x))
s = lire('images-module-18/R18.4-juridique-portefeuille-juriste.html')
b = FIN.BANDE.search(s).group(0)
if 'quatre dossiers' not in b or 'cinq dossiers' in b or '2777 et IFU à déposer' in b:
    probs.append('R18.4 juriste : bande')
rangees = re.findall(r'<div data-l="Dossier" role="cell"><b>(\d{4})</b>', FIN.BANDE.sub('', s))
if len(rangees) != 4:
    probs.append('R18.4 juriste : %d dossiers au tableau' % len(rangees))
for p in FIN.TVA_ECD_PAGES:
    s = lire(p)
    corps = FIN.BANDE.sub('', s)
    corps = re.sub(r'<style.*?</style>|<script.*?</script>|<p class="pc-note">.*?</p>', '', corps, flags=re.S)
    r = [x for x in FIN.TVA_ECD_INTERDITS if x in corps]
    if r:
        probs.append('%s : %s' % (p, r))
print('pages TVA de Jean P. contrôlées :', len(FIN.TVA_ECD_PAGES))
s = lire(FIN.F21_206)
if 'Pièce manquante<span class="n">0' not in s or 'K4TR8N2PX' not in FIN.BANDE.sub('', s):
    probs.append('F21.1-206 : rachat 2027-147')
# les trois pages, fenêtre comprise : aucune pièce « Manquante », ni « Compléter », ni filtre à 1 hors de la bande ; la
# fenêtre gardée pour mémoire montre la pièce que le livre de la même page donne au rachat ouvert
FENETRES = {FIN.F21_206: ('2027-127', 'n° C0DZAFA0N'),
            'images-module-21/F21.1-198-livre-de-police-completer-la-piece-d-identite.html': ('PAR-041', 'n° PL5RZVPFE'),
            'images-module-21/F21.1-202-livre-de-police-completer-la-piece-d-identite.html': ('2027-801', 'n° E7TXA3R9D')}
for p, (num, piece) in FENETRES.items():
    s = lire(p)
    corps = FIN.BANDE.sub('', s)
    if 'Manquante' in corps.replace('Pièce manquante<span class="n">0', '') or 'data-a="lpid"' in corps \
            or 'Pièce manquante<span class="n">1' in corps:
        probs.append('%s : pièce « Manquante », « Compléter » ou filtre à 1' % p)
    o = s.find('<div class="ov" data-a="mclose-bg"><div aria-label="Compléter la pièce d’identité"')
    fen = s[o:s.find('</form>', o)]
    if o < 0 or ('Rachat n° %s du' % num) not in fen or piece not in fen:
        probs.append('%s : fenêtre du rachat %s sans sa pièce' % (p, num))
    if p != FIN.F21_206 and 'data-n="2027-147"' in s:
        probs.append('%s : livre' % p)
print('pages F21.1 contrôlées, fenêtre comprise :', len(FENETRES))
# l'alerte « 1 rachat sans pièce d'identité » ne reste que sur F21.1-077 (gardée pour mémoire, rachat 2027-147 sans pièce)
LIVRE = list(FENETRES) + ['images-module-21/N21.1-cloture-livre-police-etablissement.html',
                          'images-module-22/F21b.3-livre-de-police-phrase-du-cabinet.html',
                          'images-module-22/N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph.html',
                          'images-module-22/N21b.3-cloture-livre-police-etablissement-confirmation.html',
                          'images-module-22/N21b.3-cloture-livre-police-etablissement-confirmation-apres.html']
for p in LIVRE:
    corps = FIN.BANDE.sub('', lire(p))
    if 'rachat sans pièce d’identité</b>' in corps or 'chip bad s">Manquante' in corps or 'data-a="lpid"' in corps:
        probs.append('%s : alerte d’un rachat sans pièce, pièce « Manquante » ou « Compléter »' % p)
print('pages du livre sans rachat sans pièce :', len(LIVRE))
for x in probs:
    print('PROBLÈME', x)
print(len(probs), 'problème(s)')
