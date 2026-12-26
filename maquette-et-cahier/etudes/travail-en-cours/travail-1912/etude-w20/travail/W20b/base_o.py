# Aide au dessin du lot W20o : toute page nouvelle se refait depuis sa page de départ.
import re, os, json, html

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'

MARQUE_CSS = ('.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}'
              '.marque--nouveau{color:var(--m1-accent-texte)}')

# Papier d'un document en lecture (aperçu d'un PDF) : fond blanc, texte noir, comme une feuille.
PAPIER_CSS = """
.w20-papier{background:#fff;color:#1b1f27;border:1px solid #c9ced8;border-radius:6px;padding:30px 34px;max-width:100%;margin:0 auto;font:14px/1.55 Inter,system-ui,sans-serif;box-shadow:0 2px 10px rgba(0,0,0,.12)}
.w20-papier h2{margin:0 0 4px;font-size:20px;line-height:26px;color:#1b1f27}
.w20-papier h3{margin:16px 0 6px;font-size:13px;letter-spacing:.05em;text-transform:uppercase;color:#4b5565}
.w20-papier p{margin:0 0 8px;color:#1b1f27}
.w20-papier small{color:#4b5565;font-size:12.5px;line-height:18px}
.w20-papier table{width:100%;border-collapse:collapse;font-size:13px}
.w20-papier th{text-align:left;color:#4b5565;font-weight:600;padding:6px 8px;border-bottom:1px solid #c9ced8}
.w20-papier td{padding:6px 8px;border-bottom:1px solid #e3e6ec;vertical-align:top;color:#1b1f27}
.w20-papier .num{text-align:right;white-space:nowrap}
.w20-papier tfoot td{font-weight:700;border-top:2px solid #1b1f27;border-bottom:0}
.w20-papier .ent{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;border-bottom:2px solid #1b1f27;padding-bottom:12px;margin-bottom:14px}
.w20-papier .ent b{display:block}
.w20-papier .pied{margin-top:18px;padding-top:10px;border-top:1px solid #c9ced8;font-size:12px;color:#4b5565}
.w20-papier ul{margin:0 0 8px;padding-left:18px}
.w20-papier .sig{margin-top:22px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;font-size:13px}
.w20-papier .trait{display:inline-block;min-width:200px;border-bottom:1px solid #1b1f27;height:34px}
.w20-papier .filigrane{display:inline-block;padding:2px 10px;border:2px solid #4b5565;border-radius:6px;color:#4b5565;font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:12px}
.w20-papier .cadre{border:1px solid #c9ced8;border-radius:4px;padding:10px 12px;margin:0 0 10px}
.w20-papier .tot{display:flex;justify-content:space-between;gap:12px;padding:3px 0}
.w20-papier .tot--fort{font-weight:700;border-top:2px solid #1b1f27;margin-top:4px;padding-top:6px}
.w20-papier .a-completer{color:#8a4b00;font-style:italic}
@media (max-width:640px){
 .w20-papier{padding:16px 14px}
 .w20-papier table.resp thead{display:none}
 .w20-papier table.resp tr{display:block;padding:8px 0;border-bottom:1px solid #e3e6ec}
 .w20-papier table.resp td{display:grid;grid-template-columns:104px minmax(0,1fr);gap:6px;border:0;padding:2px 0;text-align:left}
 .w20-papier table.resp td::before{content:attr(data-l);color:#4b5565;font-weight:600}
 .w20-papier table.resp tfoot tr{border-bottom:0}
}
.w20-lecture .fenetre__corps{padding-top:14px}
@media (min-width:641px){.w20-papier{padding:26px 22px}.w20-papier table.resp{table-layout:fixed}.w20-papier table.resp th,.w20-papier table.resp td{padding:6px 5px;font-size:12.5px;overflow-wrap:anywhere}.w20-papier .num{white-space:normal}.w20-papier th{white-space:nowrap;font-size:12px}.w20-papier tfoot td.num{white-space:nowrap}}
"""


class Page:
    def __init__(self, chemin):
        self.chemin = chemin
        self.s = open(EC + chemin, encoding='utf-8').read()

    # ---- remplacements précis
    def rem(self, ancien, nouveau, n=1):
        c = self.s.count(ancien)
        assert c == n, 'remplacement visé %d fois, trouvé %d : %r' % (n, c, ancien[:90])
        self.s = self.s.replace(ancien, nouveau)
        return self

    def rem_re(self, motif, nouveau, n=1, flags=re.S):
        r = re.compile(motif, flags)
        c = len(r.findall(self.s))
        assert c == n, 'motif visé %d fois, trouvé %d : %r' % (n, c, motif[:90])
        self.s = r.sub(lambda m: nouveau, self.s)
        return self

    def titre(self, t):
        self.rem_re(r'<title>.*?</title>', '<title>%s · PILIQI</title>' % html.escape(t, quote=False))
        return self

    # ---- bande
    def bande(self, lis):
        """lis : liste de contenus <li> (chaque élément sans les balises <li>)."""
        m = re.search(r'<aside\b[^>]*annotation[^>]*>.*?</aside>', self.s, re.S)
        assert m, 'pas de bande'
        svg = ('<svg aria-hidden="true" class="i" fill="none" height="16" stroke="currentColor" stroke-linecap="round" '
               'stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="16"><circle cx="12" cy="12" r="9"></circle>'
               '<path d="M12 11v5.25M12 7.75h.01" stroke-width="2"></path></svg>')
        neuf = ('<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">' + svg +
                'Annotation de maquette · ne se code pas</p><ul class="annotation__liste">' +
                ''.join(x if x.startswith('<li>') else '<li>%s</li>' % x for x in lis) + '</ul></aside>')
        self.s = self.s[:m.start()] + neuf + self.s[m.end():]
        return self

    # ---- marques de travail
    def nettoyer(self):
        m = re.search(r'<aside\b[^>]*annotation[^>]*>.*?</aside>', self.s, re.S)
        avant, aside, apres = self.s[:m.start()], m.group(0), self.s[m.end():]

        def netto_balise(mm):
            b = mm.group(0)
            cm = re.search(r'\sclass="([^"]*)"', b)
            if not cm:
                return b
            toks = cm.group(1).split()
            mauv = [t for t in toks if t.startswith('ajout') or t == 'correction' or t.startswith('correction--')]
            if not mauv:
                return b
            reste = [t for t in toks if t not in mauv]
            b = b.replace(cm.group(0), (' class="%s"' % ' '.join(reste)) if reste else '')
            b = re.sub(r'\sdata-etiquette="[^"]*"', '', b)
            return b

        def netto(txt):
            return re.sub(r'<[a-zA-Z][^<>]*\sclass="[^"]*"[^<>]*>', netto_balise, txt)
        self.s = netto(avant) + aside + netto(apres)
        return self

    # ---- CSS
    def css(self, css, cle):
        if cle in self.s:
            return self
        i = self.s.index('</head>')
        j = self.s.rfind('</style>', 0, i)
        assert j > 0
        self.s = self.s[:j] + '\n/* ' + cle + ' */' + css + self.s[j:]
        return self

    def css_marque(self):
        if '.marque{' not in self.s:
            self.css(MARQUE_CSS, 'w20-marque')
        elif '.marque--nouveau{' not in self.s:
            self.css('.marque--nouveau{color:var(--m1-accent-texte)}', 'w20-marque-n')
        return self

    def css_papier(self):
        return self.css(PAPIER_CSS, 'w20-papier-css')

    def css_haute(self):
        i = self.s.index('</head>')
        self.s = self.s[:i] + '<style>@media (max-width:640px){main.main{max-height:7000px;overflow:hidden}}</style>' + self.s[i:]
        return self

    # ---- fenêtre
    def sans_voile(self):
        """retire une fenêtre ouverte de la page de départ et les inert."""
        i = self.s.find('<div class="voile')
        if i >= 0:
            fin = self.s.rfind('</div></body>')
            self.s = self.s[:i] + self.s[fin:]
        self.s = self.s.replace('<header class="top" inert="">', '<header class="top">').replace('<header class="top" inert>', '<header class="top">')
        self.s = self.s.replace('<div class="shell" inert="">', '<div class="shell">').replace('<div class="shell" inert>', '<div class="shell">')
        return self

    def voile(self, fenetre_html):
        """pose la fenêtre dans #app après le .shell, rend l'arrière-plan inerte."""
        assert '<div class="voile' not in self.s, 'une fenêtre est déjà ouverte'
        fin = self.s.rfind('</div></body>')
        assert fin > 0
        self.s = self.s[:fin] + '<div class="voile voile--centre">' + fenetre_html + '</div>' + self.s[fin:]
        self.s = self.s.replace('<header class="top">', '<header class="top" inert>', 1)
        self.s = re.sub(r'<div class="shell"(?! inert)', '<div class="shell" inert', self.s, count=1)
        return self

    def ecrire(self, dossier, nom):
        f = EC + dossier + '/' + nom + '.html'
        open(f, 'w', encoding='utf-8').write(self.s)
        return f


SVG_FERMER = ('<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
              'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18 18 6M6 6l12 12"/></svg>')
SVG_DOC = ('<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
           'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"/></svg>')


def fenetre_lecture(titre, sous, corps, id_='titre-fenetre', large=True, pied=None, icone=SVG_DOC):
    """Fenêtre de lecture d'un document : titre, sous-titre, corps (HTML), pied (HTML) ; « Fermer » par défaut."""
    if pied is None:
        pied = '<a class="bouton bouton--secondaire" href="#">Fermer</a>'
    return ('<section class="fenetre%s w20-lecture" role="dialog" aria-modal="true" aria-labelledby="%s">'
            '<div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres">'
            '<h2 class="fenetre__titre" id="%s">%s</h2><p class="fenetre__sous-titre">%s</p></div>'
            '<button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div>'
            '<div class="fenetre__corps">%s</div><div class="fenetre__pied">%s</div></section>'
            % (' fenetre--large' if large else '', id_, icone, id_, titre, sous, SVG_FERMER, corps, pied))


def li_nouveau(titre, phrase, regle):
    return '<li><b class="marque marque--nouveau">Nouvel écran</b> · %s : %s (%s).</li>' % (titre, phrase, regle)


def li_ajout(texte, regle):
    return '<li><b>Ajout</b> · %s (%s).</li>' % (texte, regle)


SVG_OK = ('<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
          'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 12.75 11.25 15 15 9.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z"/></svg>')


def alerte_ok(texte):
    return '<div class="alerte alerte--ok" role="status">%s<div class="alerte__texte"><p>%s</p></div></div>' % (SVG_OK, texte)


def css_ok(p):
    if '.alerte--ok{' not in p.s:
        p.css('.alerte--ok{background:var(--m1-ok-fond);color:var(--m1-ok-texte)}', 'w20-alerte-ok')
    return p


def icone(chemin, taille=18):
    return ('<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>' % (taille, taille, chemin))


I_DL = 'M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5M16.5 12 12 16.5m0 0L7.5 12m4.5 4.5V3'
I_ECLAIR = 'M6 12 3.269 3.125A59.769 59.769 0 0 1 21.485 12 59.768 59.768 0 0 1 3.27 20.875L5.999 12Zm0 0h7.5'
I_FLECHE = 'm8.25 4.5 7.5 7.5-7.5 7.5'


def remplacer_main(p, nouveau_main_interne):
    """remplace le contenu de <main class="main" id="main">…</main>"""
    m = re.search(r'(<main class="main" id="main">).*?(</main>)', p.s, re.S)
    assert m
    p.s = p.s[:m.start()] + m.group(1) + nouveau_main_interne + m.group(2) + p.s[m.end():]
    return p


def apercu(depart, dossier, nom, titre_page, ft, sous, papier, bande_lis, sans_voile=False):
    p = Page(depart)
    p.titre(titre_page)
    if sans_voile:
        p.sans_voile()
    p.nettoyer().css_marque().css_papier()
    p.voile(fenetre_lecture(ft, sous, papier))
    p.bande(bande_lis)
    f = p.ecrire(dossier, nom)
    print(f)
    return p


def _regles(css):
    """découpe un CSS en règles de premier niveau (avec les @media entiers)."""
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0:
            break
        depth, k = 1, j + 1
        while k < n and depth:
            if css[k] == '{':
                depth += 1
            elif css[k] == '}':
                depth -= 1
            k += 1
        out.append((css[i:j].strip(), css[j + 1:k - 1], css[i:k]))
        i = k
    return out


def copier_css(p, source, prefixes, cle):
    """recopie dans la page p les règles de `source` (chemin sous EC) dont le sélecteur contient un des préfixes."""
    if cle in p.s:
        return p
    src = open(EC + source, encoding='utf-8').read()
    gardees = []
    for m in re.finditer(r'<style[^>]*>(.*?)</style>', src[:src.index('</head>')], re.S):
        for sel, corps, brut in _regles(m.group(1)):
            if sel.startswith('@media'):
                inner = [b for s2, c2, b in _regles(corps) if any(x in s2 for x in prefixes)]
                if inner:
                    gardees.append(sel + '{' + ''.join(inner) + '}')
            elif sel.startswith('@'):
                continue
            elif any(x in sel for x in prefixes):
                gardees.append(brut)
    assert gardees, 'aucune règle trouvée pour %r' % (prefixes,)
    p.css('\n'.join(gardees), cle)
    return p
