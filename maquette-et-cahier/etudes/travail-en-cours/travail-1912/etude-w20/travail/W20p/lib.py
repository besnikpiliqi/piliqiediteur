import re, os, json, html as H
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
LIENS = W + 'lots/W20p-liens.json'
REF_CSS = 'images-module-1b/N1.3-equipe-redonner-l-acces.html'

def lire(chemin):
    return open(EC + chemin, encoding='utf-8').read()

def ecrire(dossier, nom, s):
    p = EC + dossier + '/' + nom + '.html'
    assert not os.path.exists(p) or True
    open(p, 'w', encoding='utf-8').write(s)
    return p

def rep(s, ancien, nouveau, n=1):
    c = s.count(ancien)
    assert c == n, 'attendu %d, trouvé %d : %s' % (n, c, ancien[:90])
    return s.replace(ancien, nouveau)

def rep_re(s, motif, nouveau, n=1, flags=re.S):
    m = re.findall(motif, s, flags)
    assert len(m) == n, 'motif attendu %d, trouvé %d : %s' % (n, len(m), motif[:90])
    return re.sub(motif, lambda _m: nouveau, s, flags=flags)

ASIDE_RE = r'<aside[^>]*class="annotation"[^>]*>.*?</aside>'
MAUV = {'ajout', 'ajout-col', 'ajout-ligne', 'correction', 'correction--ligne', 'correction--bloc', 'correction--suite'}

def nettoyer(s):
    """Retire les marques de travail hors de la bande."""
    m = re.search(ASIDE_RE, s, re.S)
    ph = '\x00ASIDE\x00'
    aside = m.group(0) if m else None
    if aside: s = s.replace(aside, ph)
    s = re.sub(r'<span class="ajout ajout--inline" data-etiquette="[^"]*" style="[^"]*">', '<span style="display:contents">', s)
    def cl(mm):
        toks = [t for t in mm.group(1).split() if t not in MAUV and not t.startswith('correction--') and not t.startswith('ajout-')]
        return 'class="%s"' % ' '.join(toks) if toks else ''
    s = re.sub(r'class="([^"]*)"', cl, s)
    s = re.sub(r' data-etiquette="[^"]*"', '', s)
    s = re.sub(r' class=""', '', s)
    if aside: s = s.replace(ph, aside)
    return s

CSS_MARQUE = '.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}'
CSS_NOUVEAU = '.marque--nouveau{color:var(--m1-accent-texte)}'

def css_annotation():
    ref = lire(REF_CSS)
    lignes = [l for l in ref.split('\n') if re.match(r'(\.annotation|:root\[data-theme="dark"\] \.annotation|@media \(prefers-color-scheme:dark\)\{:root:not\(\[data-theme="light"\]\) \.annotation|@media \(max-width:640px\)\{\.annotation)', l)]
    return '\n'.join(lignes)

def avant_style(s, css):
    i = s.rfind('</style>')
    assert i > 0
    return s[:i] + css + '\n' + s[i:]

def titre(s, t, desc=None):
    s = re.sub(r'<title>.*?</title>', lambda _m: '<title>%s · PILIQI</title>' % t, s, count=1, flags=re.S)
    if desc is not None:
        if re.search(r'<meta name="description"', s):
            s = rep_re(s, r'<meta name="description" content="[^"]*"', '<meta name="description" content="%s"' % H.escape(desc))
    return s

ICON_I = '<svg class="i" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg>'

def bande(s, lis):
    """Remplace (ou crée) la bande de l'écran : lis = liste de contenus <li>."""
    ul = '<ul class="annotation__liste">' + ''.join('<li>%s</li>' % l for l in lis) + '</ul>'
    m = re.search(r'(<aside[^>]*class="annotation"[^>]*>)(.*?)(</aside>)', s, re.S)
    if m:
        t = re.search(r'<p class="annotation__titre">.*?</p>', m.group(2), re.S)
        titre_ = t.group(0) if t else '<p class="annotation__titre">%sAnnotation de maquette · ne se code pas</p>' % ICON_I
        s = s.replace(m.group(0), '<aside class="annotation" aria-label="Annotation de maquette">' + titre_ + ul + m.group(3))
    else:
        asd = '<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">%sAnnotation de maquette · ne se code pas</p>%s</aside>' % (ICON_I, ul)
        mb = re.search(r'<body[^>]*>', s)
        s = s[:mb.end()] + asd + s[mb.end():]
    if '.annotation{' not in s:
        s = avant_style(s, css_annotation())
    if not re.search(r'\.marque\{', s) and not re.search(r'\.annotation \.marque\{', s):
        s = avant_style(s, CSS_MARQUE)
    if not re.search(r'\.marque--nouveau\{', s):
        s = avant_style(s, CSS_NOUVEAU)
    return s

def nouvel(titre_, texte, regle):
    return '<b class="marque marque--nouveau">Nouvel écran</b> · %s : %s (%s).' % (titre_, texte, regle)

def ajout(texte, regle):
    return '<b>Ajout</b> · %s (%s).' % (texte, regle)

def donnees(texte):
    return '<b>Données fixes</b> · %s' % texte

def liens(page, items):
    """Ajoute des liens (libellé, cible) pour une page, dans le fichier de liens."""
    try: d = json.load(open(LIENS, encoding='utf-8'))
    except Exception: d = []
    d = [x for x in d if x['page'] != page]
    for lib, cible in items:
        d.append({'page': page, 'libelle': lib, 'cible': cible})
    json.dump(d, open(LIENS, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def sans_voile(s):
    """Retire le premier voile (fenêtre) de la page et rend la fin de page propre."""
    i = s.find('<div class="voile')
    if i < 0: return s
    # la fenêtre va jusqu'à la fin : ...</section></div></div></body></html> ; on garde le </div> de #app
    fin = '</div></body></html>'
    j = s.rfind(fin)
    # le voile se ferme par </div> juste avant le </div> de #app
    assert s[:j].rstrip().endswith('</div>')
    return s[:i] + s[j:]

def avant_fin_app(s, bloc):
    """Insère un bloc (voile) juste avant la fermeture de #app en fin de page."""
    fin = '</div></body></html>'
    j = s.rfind(fin)
    if j < 0:
        j = s.rfind('<div id="pop"></div>')
    assert j > 0
    return s[:j] + bloc + s[j:]

# ---------------------------------------------------------------- icônes, fenêtres, bandeau
def svg(chemin, t=22, extra=''):
    return '<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"%s>%s</svg>' % (t, t, extra, chemin)

P = {
 'fermer': '<path d="M6 18 18 6M6 6l12 12"/>',
 'coche': '<path d="m4.5 12.75 6 6 9-13.5"/>',
 'plus': '<path d="M12 4.5v15m7.5-7.5h-15"/>',
 'retirer': '<path d="M22 10.5h-6m-2.25-4.125a3.375 3.375 0 1 1-6.75 0 3.375 3.375 0 0 1 6.75 0ZM4 19.235v-.11a6.375 6.375 0 0 1 12.75 0v.109A12.318 12.318 0 0 1 10.374 21c-2.331 0-4.512-.645-6.374-1.766Z"/>',
 'suspendre': '<circle cx="12" cy="12" r="9"/><path d="M10 9v6M14 9v6"/>',
 'reactiver': '<circle cx="12" cy="12" r="9"/><path d="m10 8.5 5 3.5-5 3.5Z"/>',
 'nommer': '<path d="M4.5 10.5 12 3m0 0 7.5 7.5M12 3v18"/>',
 'cadenas-ouvert': '<path d="M13.5 10.5V6.75a4.5 4.5 0 1 1 9 0v3.75M3.75 21.75h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H3.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z"/>',
 'cadenas': '<path d="M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z"/>',
 'alerte': '<path d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.007v.008H12v-.008Z"/>',
 'info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/>',
 'utilisateurs': '<path d="M15 19.128a9.38 9.38 0 0 0 2.625.372 9.337 9.337 0 0 0 4.121-.952 4.125 4.125 0 0 0-7.533-2.493M15 19.128v-.003c0-1.113-.285-2.16-.786-3.07M15 19.128v.106A12.318 12.318 0 0 1 8.624 21c-2.331 0-4.512-.645-6.374-1.766l-.001-.109a6.375 6.375 0 0 1 11.964-3.07M12 6.375a3.375 3.375 0 1 1-6.75 0 3.375 3.375 0 0 1 6.75 0Zm8.25 2.25a2.625 2.625 0 1 1-5.25 0 2.625 2.625 0 0 1 5.25 0Z"/>',
 'utilisateur-plus': '<path d="M18 7.5v3m0 0v3m0-3h3m-3 0h-3m-2.25-4.125a3.375 3.375 0 1 1-6.75 0 3.375 3.375 0 0 1 6.75 0ZM3 19.235v-.11a6.375 6.375 0 0 1 12.75 0v.109A12.318 12.318 0 0 1 9.374 21c-2.331 0-4.512-.645-6.374-1.766Z"/>',
 'oeil': '<path d="M2.036 12.322a1.012 1.012 0 0 1 0-.639C3.423 7.51 7.36 4.5 12 4.5c4.638 0 8.573 3.007 9.963 7.178.07.207.07.431 0 .639C20.577 16.49 16.64 19.5 12 19.5c-4.638 0-8.573-3.007-9.963-7.178Z"/><path d="M15 12a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z"/>',
 'document': '<path d="M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"/>',
 'cle': '<path d="M15.75 5.25a3 3 0 0 1 3 3m3 0a6 6 0 0 1-7.029 5.912c-.563-.097-1.159.026-1.563.43L10.5 17.25H8.25v2.25H6v2.25H2.25v-2.818c0-.597.237-1.17.659-1.591l6.499-6.499c.404-.404.527-1 .43-1.563A6 6 0 1 1 21.75 8.25Z"/>',
}

def icone(nom, t=22): return svg(P[nom], t)

CSS_FENETRE = (
 '.fenetre__texte{margin:0;font-size:14.5px;line-height:22px;color:var(--tx)}\n'
 '.fenetre__icone--attention{background:var(--m1-att-fond);color:var(--m1-att-texte)}\n'
 '.fenetre__icone--danger{background:var(--m1-dan-fond);color:var(--m1-dan-texte)}\n'
 '.fenetre__icone--ok{background:var(--m1-ok-fond);color:var(--m1-ok-texte)}\n'
 '.fenetre__corps-liste{display:grid;gap:14px;min-width:0}\n')
CSS_ALERTE_OK = '.alerte--ok{background:var(--m1-ok-fond);color:var(--m1-ok-texte)}'

def css_si_absent(s, jeton, css):
    if jeton in s: return s
    return avant_style(s, css)

def fenetre(titre_, sous, ic, ton, corps, boutons, role='dialog', large=False, texte_id=False, fermer=True):
    """Fenêtre au format des fenêtres de la maquette. ton : '', 'attention', 'danger', 'ok'.
    boutons : liste de (libelle, 'secondaire'|'principal', svg ou '')."""
    ton_c = ' fenetre__icone--%s' % ton if ton else ''
    b = ''.join('<a class="bouton bouton--%s" href="#">%s%s</a>' % (t, i, l) for l, t, i in boutons)
    desc = ' aria-describedby="texte-fenetre"' if texte_id else ''
    return ('<div class="voile voile--centre"><section class="fenetre" role="%s" aria-modal="true" aria-labelledby="titre-fenetre"%s%s>'
            '<div class="fenetre__tete"><span class="fenetre__icone%s">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2><p class="fenetre__sous-titre">%s</p></div>'
            '%s</div>%s<div class="fenetre__pied">%s</div></section></div>') % (
            role, desc, ' style="width:min(%dpx,100%%)"' % large if large else '', ton_c, ic, titre_, sous,
            '<button type="button" class="bouton-fermer" aria-label="Fermer">%s</button>' % icone('fermer', 20) if fermer else '', corps, b)

def alerte(ton, texte, ic=None):
    ic = icone(ic or {'info': 'info', 'attention': 'alerte', 'danger': 'alerte', 'ok': 'coche'}[ton], 20)
    return '<div class="alerte alerte--%s" role="%s">%s<div class="alerte__texte"><p>%s</p></div></div>' % (ton, 'status' if ton in ('ok', 'info') else 'alert', ic, texte)

def preparer_fenetre(s):
    s = css_si_absent(s, '.fenetre__texte{', CSS_FENETRE)
    s = css_si_absent(s, '.alerte--ok{', CSS_ALERTE_OK)
    return s

def fermer_menus(s):
    return re.sub(r'<details class="menu-gestes" open(?:="")?>', '<details class="menu-gestes">', s)

P['bouclier'] = '<path d="M9 12.75 11.25 15 15 9.75m-3-7.036A11.959 11.959 0 0 1 3.598 6 11.99 11.99 0 0 0 3 9.749c0 5.592 3.824 10.29 9 11.623 5.176-1.332 9-6.03 9-11.622 0-1.31-.21-2.571-.598-3.751h-.152c-3.196 0-6.1-1.248-8.25-3.285Z"/>'
P['caddie'] = '<path d="M2.25 3h1.386c.51 0 .955.343 1.087.835l.383 1.437M7.5 14.25a3 3 0 0 0-3 3h15.75m-12.75-3h11.218c1.121-2.3 2.1-4.684 2.924-7.138a60.114 60.114 0 0 0-16.536-1.84M7.5 14.25 5.106 5.272M6 20.25a.75.75 0 1 1-1.5 0 .75.75 0 0 1 1.5 0Zm12.75 0a.75.75 0 1 1-1.5 0 .75.75 0 0 1 1.5 0Z"/>'

def article(s, nom):
    m = re.search(r'<article class="carte-membre[^"]*" aria-label="%s">.*?</article>' % re.escape(nom), s, re.S)
    assert m, nom
    return m

def bandeau_ok(s, texte):
    """Bandeau de réussite court, en tête de la page (avant l'en-tête de page)."""
    b = alerte('ok', texte)
    m = re.search(r'(<div class="page-m1[^"]*">)\s*(<header class="(?:entete-page|ph|fi-hd)">)', s)
    if not m:
        m = re.search(r'(<div class="page-m1[^"]*">)()', s)
    assert m
    return s[:m.start()] + m.group(1) + b + m.group(2) + s[m.end():]

def emprunter(s, ref_chemin, debuts):
    """Copie dans s les règles CSS d'une seule ligne de la page de référence dont le texte commence par un des débuts, si s ne les a pas déjà."""
    ref = lire(ref_chemin)
    css = []
    for l in ref.split('\n'):
        for d in debuts:
            if l.startswith(d) and l.rstrip().endswith('}') and l not in s:
                css.append(l)
    if css:
        s = avant_style(s, '\n'.join(css))
    return s

def main_remplace(s, contenu):
    """Remplace le contenu de <main ...>...</main> ; garde la balise ouvrante."""
    m = re.search(r'(<main[^>]*>).*?(</main>)', s, re.S)
    assert m
    return s[:m.start()] + m.group(1) + contenu + m.group(2) + s[m.end():]

CHEVRON = '<svg class="i" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg>'

def emprunter_bloc(s, ref_chemin, debut, fin):
    ref = lire(ref_chemin).split('\n')
    i = next(k for k, l in enumerate(ref) if l.startswith(debut))
    j = next(k for k in range(i, len(ref)) if ref[k].startswith(fin))
    bloc = '\n'.join(ref[i:j + 1])
    if ref[i] in s: return s
    return avant_style(s, bloc)
