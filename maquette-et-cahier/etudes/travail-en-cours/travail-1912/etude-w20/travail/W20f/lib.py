# Bibliothèque de construction des pages du lot W20f (tout est reconstruit à chaque exécution).
import re, os, json, html
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
ESC = html.escape

def lire(chemin):
    with open(EC + chemin, encoding='utf-8') as f:
        return f.read()

MARQUE_CSS = ('.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}'
              '.marque--nouveau{color:var(--m1-accent-texte)}')

class Page:
    def __init__(self, chemin):
        self.chemin = chemin
        self.s = lire(chemin)
    # --- remplacements précis
    def un(self, old, new):
        n = self.s.count(old)
        assert n == 1, 'attendu 1 occurrence, trouvé %d : %r' % (n, old[:120])
        self.s = self.s.replace(old, new)
        return self
    def tous(self, old, new, n=None):
        c = self.s.count(old)
        assert c >= 1 and (n is None or c == n), 'trouvé %d : %r' % (c, old[:120])
        self.s = self.s.replace(old, new)
        return self
    def re1(self, pat, rep, flags=re.S):
        m = re.subn(pat, lambda mm: rep if isinstance(rep, str) else rep(mm), self.s, flags=flags)
        assert m[1] == 1, 'regex : %d occurrences : %r' % (m[1], pat[:100])
        self.s = m[0]
        return self
    def titre(self, t):
        self.re1(r'<title>.*?</title>', '<title>%s</title>' % ESC(t, quote=False))
        return self
    # --- bande d'annotation
    def bande(self, lis):
        liste = ''.join('<li>%s</li>' % l for l in lis)
        self.re1(r'(<ul class="annotation__liste">).*?(</ul>)', lambda m: m.group(1) + liste + m.group(2))
        if '.marque--nouveau{' not in self.s:
            self.css(MARQUE_CSS)
        elif '.marque{' not in self.s:
            self.css('.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}')
        return self
    def css(self, regle):
        i = self.s.rfind('</style>')
        assert i > 0
        self.s = self.s[:i] + regle + self.s[i:]
        return self
    # --- marques de travail hors de la bande
    def nettoie(self):
        m = re.search(r'<aside class="annotation".*?</aside>', self.s, re.S)
        a, b = m.start(), m.end()
        avant, aside, apres = self.s[:a], self.s[a:b], self.s[b:]
        def net(t):
            def cl(mm):
                cs = [c for c in mm.group(1).split() if c not in ('ajout', 'ajout-col', 'ajout-ligne', 'correction') and not c.startswith('correction--')]
                return 'class="%s"' % ' '.join(cs) if cs else ''
            t = re.sub(r'class="([^"]*)"', cl, t)
            t = re.sub(r'\s*data-etiquette="[^"]*"', '', t)
            t = re.sub(r'<(\w+)\s+>', r'<\1>', t)
            return t
        # ne pas toucher au <style>/<head> : seulement le corps
        i = avant.find('<body')
        self.s = avant[:i] + net(avant[i:]) + aside + net(apres)
        return self
    # --- menu
    def menu(self, eteint, allume):
        """eteint, allume : textes contenus dans le bouton du menu (ex. '0655' ou 'Portefeuille')."""
        m = re.search(r'<nav class="side".*?</nav>', self.s, re.S)
        nav = m.group(0)
        boutons = re.findall(r'<button class="ni[^"]*"[^>]*>.*?</button>', nav, re.S)
        def texte(b):
            t = re.sub(r'<svg.*?</svg>', '', b, flags=re.S)
            return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t)).strip()
        nouveau = nav
        if eteint:
            cibles = [b for b in boutons if eteint in texte(b) and ' on"' in b.split('>')[0] + '"']
            assert len(cibles) == 1, ('éteint', eteint, len(cibles))
            b = cibles[0]
            b2 = b.replace('class="ni on"', 'class="ni"', 1)
            assert b2 != b
            nouveau = nouveau.replace(b, b2, 1)
        cibles = [b for b in re.findall(r'<button class="ni[^"]*"[^>]*>.*?</button>', nouveau, re.S) if allume in texte(b)]
        assert len(cibles) == 1, ('allumé', allume, len(cibles))
        b = cibles[0]
        b2 = b.replace('class="ni"', 'class="ni on"', 1)
        assert b2 != b
        nouveau = nouveau.replace(b, b2, 1)
        self.s = self.s.replace(nav, nouveau, 1)
        return self
    # --- contenu principal et fenêtres
    def main_html(self):
        m = re.search(r'(<main class="main" id="main">)(.*?)(</main>)', self.s, re.S)
        return m.group(2)
    def main(self, h):
        self.re1(r'(<main class="main" id="main">).*?(</main>)', lambda m: m.group(1) + h + m.group(2))
        return self
    def sans_voile(self):
        i = self.s.find('<div class="voile')
        assert i > 0
        fin = self.s.rfind('</div></body>')
        assert fin > i
        self.s = self.s[:i] + self.s[fin:]
        return self
    def voile(self, h):
        assert '<div class="voile' not in self.s
        fin = self.s.rfind('</div></body>')
        assert fin > 0
        self.s = self.s[:fin] + h + self.s[fin:]
        return self
    def voile_html(self):
        i = self.s.find('<div class="voile')
        fin = self.s.rfind('</div></body>')
        return self.s[i:fin]
    def ecrire(self, dossier, nom):
        d = EC + dossier + '/'
        assert os.path.isdir(d)
        with open(d + nom + '.html', 'w', encoding='utf-8') as f:
            f.write(self.s)

# --- éléments de fenêtre
ICO = {
 'x': '<svg aria-hidden="true" class="i" fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="20"><path d="M6 18 18 6M6 6l12 12"></path></svg>',
 'ok': '<svg aria-hidden="true" class="i" fill="none" height="18" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="18"><path d="m4.5 12.75 6 6 9-13.5"></path></svg>',
 'info': '<svg aria-hidden="true" class="i" fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="20"><circle cx="12" cy="12" r="9"></circle><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"></path></svg>',
 'succes': '<svg aria-hidden="true" class="i" fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="20"><path d="M9 12.75 11.25 15 15 9.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"></path></svg>',
 'cadenas': '<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z"/></svg>',
}
def fenetre(titre, sous, corps, pied, icone_path, large=True):
    ic = ('<svg aria-hidden="true" class="i" fill="none" height="22" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="22"><path d="%s"></path></svg>' % icone_path)
    cl = 'fenetre fenetre--large' if large else 'fenetre'
    return ('<div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="%s" role="dialog">'
            '<div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2><p class="fenetre__sous-titre">%s</p></div>'
            '<button aria-label="Fermer" class="bouton-fermer" type="button">%s</button></div>'
            '<div class="fenetre__corps">%s</div><div class="fenetre__pied">%s</div></section></div>') % (cl, ic, titre, sous, ICO['x'], corps, pied)
def pied(principal, secondaire='Annuler', icone=True, autres=''):
    return ('<a class="bouton bouton--secondaire" href="#">%s</a>%s<a class="bouton bouton--principal" href="#">%s%s</a>' % (secondaire, autres, ICO['ok'] if icone else '', principal))
def alerte(texte, genre='info'):
    return '<div class="alerte alerte--%s" role="status">%s<div class="alerte__texte"><p>%s</p></div></div>' % (genre, ICO['succes'] if genre == 'succes' else ICO['info'], texte)
def lectures(paires):
    return '<div class="lectures">' + ''.join('<div class="lecture"><span class="lecture__libelle">%s</span><span class="lecture__valeur">%s</span></div>' % (a, b) for a, b in paires) + '</div>'
def jeton():
    return '<p class="phrase-grise">Ce geste porte un jeton unique, lié à son contenu : un envoi répété ne le fait jamais deux fois.</p>'
def li(titre_marque, texte, nouveau=False):
    if nouveau:
        return '<b class="marque marque--nouveau">Nouvel écran</b> · %s' % texte
    return '<b>%s</b> · %s' % (titre_marque, texte)

liens = []
def lien(page, libelle, cible):
    liens.append({'page': page, 'libelle': libelle, 'cible': cible})

def classes_manquantes(s):
    css = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', s, re.S))
    css = re.sub(r'url\(data:[^)]*\)', '', css)
    corps = s[s.find('<body'):]
    corps = re.sub(r'<aside class="annotation".*?</aside>', '', corps, flags=re.S)
    used = set()
    for c in re.findall(r'class="([^"]*)"', corps):
        used.update(c.split())
    manq = sorted(c for c in used if ('.' + c) not in css)
    return manq

ONGLETS = ['Synthèse', 'Fiche', 'Pièces', 'Ventes et achats', 'Charges', 'Banque', 'Comptabilité', 'Écritures', 'Comptes', 'TVA', 'Contrôles', 'Paie et DSN', 'Juridique', 'Conseil et IS', 'Mission', 'Échanges']
def liens_dossier(page, tout_voir=True, controles=True):
    """Liens d'une page de synthèse de dossier recopiée d'un modèle : fil d'Ariane, onglets (affichage), « Tout voir »."""
    lien(page, 'Dossiers', '13:R13.3-dossiers-membre')
    if tout_voir:
        lien(page, 'Tout voir', '03:E3.13-echeancier-sans-jour-de-depot')
    if controles:
        lien(page, 'Voir tous les contrôles', 'affichage')
def liens_onglets(page, s):
    m = re.search(r'<div class="bloc-onglets13">(.*?)</div></div>', s, re.S)
    if not m:
        return
    for t in re.findall(r'<button class="filtre[^"]*">(.*?)</button>', m.group(1)):
        lien(page, t, 'affichage')

def _regles(css):
    """Découpe un CSS en règles de premier niveau (les @media gardent leur contenu)."""
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0: break
        depth, k = 1, j + 1
        while k < n and depth:
            c = css[k]
            if c == '{': depth += 1
            elif c == '}': depth -= 1
            k += 1
        out.append(css[i:k].strip())
        i = k
    return out

def _css_page(s):
    css = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', s, re.S))
    return re.sub(r'url\(data:[^)]*\)', 'url()', css)

def completer_css(page, source, extra=()):
    """Copie, depuis la page `source`, les règles CSS des classes que `page` emploie sans les avoir."""
    manq = [c for c in classes_manquantes(page.s) if c not in ('nouveau-ecran', 'nsep')]
    manq += list(extra)
    if not manq: return []
    src = Page(source).s
    css_src = _css_page(src)
    pris = []
    for r in _regles(css_src):
        if any(re.search(r'\.' + re.escape(c) + r'(?![\w-])', r.split('{')[0]) for c in manq):
            pris.append(r)
        elif r.startswith('@media') and any(('.' + c) in r for c in manq):
            pris.append(r)
    deja = _css_page(page.s)
    pris = [r for r in pris if r not in deja]
    if pris:
        page.css(''.join(pris))
    reste = classes_manquantes(page.s)
    return [c for c in reste if c not in ('nouveau-ecran', 'nsep')]

ALERTE_OK_CSS = '.alerte--ok{background:var(--m1-ok-fond);color:var(--m1-ok-texte)}'
CHECK = '<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>'
def alerte_ok(page, texte):
    if '.alerte--ok{' not in page.s:
        page.css(ALERTE_OK_CSS)
    return '<div class="alerte alerte--ok" role="status">%s<div class="alerte__texte"><p>%s</p></div></div>' % (CHECK, texte)

def fr(s):
    """Typographie des montants de la maquette : espace fine insécable entre milliers, espace insécable avant €."""
    s = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u202f', s)
    return s.replace(' €', '\xa0€')
