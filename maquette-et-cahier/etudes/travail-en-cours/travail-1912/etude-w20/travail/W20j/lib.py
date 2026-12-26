import re, os, html as H
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
def lire(chemin):
    return open(EC + chemin, encoding='utf-8').read()
def rep(s, old, new, n=1):
    c = s.count(old)
    assert c == n, 'attendu %d occurrence(s), trouvé %d : %r' % (n, c, old[:90])
    return s.replace(old, new)
def corps_sans_bande(s):
    return re.sub(r'<aside[^>]*class="annotation"[^>]*>.*?</aside>', '', s, flags=re.S)
MARQUES = re.compile(r'^(ajout(-[a-z-]+)?|correction(--?[a-z-]+)?)$')
def nettoie(s):
    m = re.search(r'<aside[^>]*class="annotation"[^>]*>.*?</aside>', s, re.S)
    a, b = (s[:m.start()], s[m.end():]) if m else (s, '')
    mid = s[m.start():m.end()] if m else ''
    def cl(mm):
        t = [x for x in mm.group(1).split() if not MARQUES.match(x)]
        return 'class="%s"' % ' '.join(t) if t else ''
    def fix(x):
        x = re.sub(r'class="([^"]*)"', cl, x)
        x = re.sub(r'\s+data-etiquette="[^"]*"', '', x)
        x = re.sub(r'\s+(?=[>/])', '', x) if False else x
        return x
    # ne touche pas au <style> ni aux scripts
    def partie(x):
        pieces = re.split(r'(<style.*?</style>|<script.*?</script>)', x, flags=re.S)
        return ''.join(p if p.startswith(('<style', '<script')) else fix(p) for p in pieces)
    return partie(a) + mid + partie(b)
def titre(s, t):
    s = re.sub(r'<title>.*?</title>', '<title>%s · PILIQI</title>' % H.escape(t, quote=False), s, count=1, flags=re.S)
    s = re.sub(r'(<meta content=")[^"]*(" name="description"/>)', lambda m: m.group(1) + H.escape('PILIQI · image proposée de l’écran « %s », à accepter par l’éditeur.' % t) + m.group(2), s, count=1)
    return s
def bande(s, items):
    lis = ''.join('<li>%s</li>' % i for i in items)
    m = re.search(r'(<ul class="annotation__liste">).*?(</ul>)', s, re.S)
    assert m, 'pas de liste de bande'
    return s[:m.start()] + m.group(1) + lis + m.group(2) + s[m.end():]
NOUV = '<b class="marque marque--nouveau">Nouvel écran</b> · '
def css(s, texte):
    i = s.find('</style>')
    assert i > 0
    return s[:i] + texte + '\n' + s[i:]
def marques_css(s):
    if '.marque{' not in s:
        s = css(s, '.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}')
    if '.marque--nouveau{' not in s:
        s = css(s, '.marque--nouveau{color:var(--m1-accent-texte)}')
    return s
def ecrire(dossier, nom, s):
    s = s.replace('<aside aria-label="Annotation de maquette" class="annotation">', '<aside class="annotation" aria-label="Annotation de maquette">')
    p = EC + dossier + '/' + nom + '.html'
    open(p, 'w', encoding='utf-8').write(s)
    return p
def vue(s, n=0):
    b = corps_sans_bande(s)
    b = b[b.find('<body'):]
    b = re.sub(r'<svg.*?</svg>', '<svg/>', b, flags=re.S)
    return b

import json
def liens(ident, lst):
    os.makedirs(W + 'travail/W20j/liens', exist_ok=True)
    json.dump(lst, open(W + 'travail/W20j/liens/%s.json' % ident, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
SVG_X = '<svg aria-hidden="true" class="i" fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="20"><path d="M6 18 18 6M6 6l12 12"></path></svg>'

FLASH_CSS = """.flash{position:relative;display:flex;align-items:flex-start;gap:12px;margin:14px 24px 0;box-sizing:border-box;padding:14px 18px;border-radius:14px;background:var(--m1-ok-fond);box-shadow:inset 0 0 0 1.5px var(--m1-ok-point)}
.flash__icone{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;flex:none;background:var(--sf);color:var(--m1-ok-texte)}
.flash__icone .i{width:18px;height:18px}
.flash__corps{display:grid;gap:2px;min-width:0;flex:1}
.flash__titre{margin:0;font-size:14.5px;line-height:21px;font-weight:650;color:var(--tx)}
.flash__texte{margin:0;font-size:13.5px;line-height:20px;color:var(--tx2)}
@media (max-width:640px){.flash{margin:12px 16px 0}}"""
def flash(s, titre_, texte):
    if '.flash{' not in s:
        s = css(s, FLASH_CSS)
    assert '--m1-ok-fond' in s
    h = ('<div class="flash" role="status"><span class="flash__icone"><svg aria-hidden="true" class="i" fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="20"><circle cx="12" cy="12" r="9"></circle><path d="m8 12.5 2.8 2.8L16.2 9.5"></path></svg></span><div class="flash__corps"><p class="flash__titre">%s</p>%s</div></div>'
         % (titre_, ('<p class="flash__texte">%s</p>' % texte) if texte else ''))
    m = re.search(r'<main[^>]*>', s)
    assert m
    return s[:m.end()] + h + s[m.end():]

def regles_css(texte):
    """découpe un CSS en règles de plus haut niveau (les @media restent entières)"""
    out = []; i = 0; n = len(texte)
    while i < n:
        j = texte.find('{', i)
        if j < 0: break
        # saute les commentaires
        pre = texte[i:j]
        if '/*' in pre and '*/' not in pre[pre.rfind('/*'):]:
            k = texte.find('*/', j); i = k + 2; continue
        depth = 1; k = j + 1
        while k < n and depth:
            c = texte[k]
            if c == '{': depth += 1
            elif c == '}': depth -= 1
            k += 1
        out.append(re.sub(r'/\*.*?\*/', '', texte[i:k], flags=re.S).strip())
        i = k
    return out
def style_de(s):
    return '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>', s, re.S))
def importer_css(s, modele, motifs):
    """ajoute à s les règles du modèle dont le texte correspond à l'un des motifs (regex) et qui manquent à s"""
    have = set(regles_css(style_de(s)))
    add = []
    for r in regles_css(style_de(modele)):
        if r in have: continue
        if any(re.search(m, r.split('{')[0]) or (r.startswith('@media') and re.search(m, r)) for m in motifs):
            add.append(r)
    if add: s = css(s, '\n'.join(add))
    return s
MODELE_FENETRE = 'images-module-24/N24.14-refuser-l-invitation-fenetre.html'
MOTIFS_FENETRE = [r'\.voile', r'\.fenetre', r'\.bouton-fermer', r'\.confirmation', r'\.champ', r'\.alerte', r'\.liste-donnees', r'\.bouton--danger', r'\.bouton--principal', r'\.bouton--secondaire', r'\.p21-bloc', r'\.p21-sous', r'\.p24-sous', r'\.p24-note', r'\.nombre-fixe']
ICO = {
 'info': '<circle cx="12" cy="12" r="9"></circle><path d="M12 7.5v5.25M12 16.25h.01" stroke-width="2"></path>',
 'alerte': '<path d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.007v.008H12v-.008Z"></path>',
 'poubelle': '<path d="m14.74 9-.346 9m-4.788 0L9.26 9m9.968-3.21c.342.052.682.107 1.022.166m-1.022-.165L18.16 19.673a2.25 2.25 0 0 1-2.244 2.077H8.084a2.25 2.25 0 0 1-2.244-2.077L4.772 5.79m14.456 0a48.108 48.108 0 0 0-3.478-.397m-12 .562c.34-.059.68-.114 1.022-.165m0 0a48.11 48.11 0 0 1 3.478-.397m7.5 0v-.916c0-1.18-.91-2.164-2.09-2.201a51.964 51.964 0 0 0-3.32 0c-1.18.037-2.09 1.022-2.09 2.201v.916m7.5 0a48.667 48.667 0 0 0-7.5 0"></path>',
 'fleche': '<path d="M7.5 21 3 16.5m0 0L7.5 12M3 16.5h13.5m0-13.5L21 7.5m0 0L16.5 12M21 7.5H7.5"></path>',
 'carte': '<path d="M2.25 8.25h19.5M2.25 9h19.5m-16.5 5.25h6m-6 2.25h3m-3.75 3h15a2.25 2.25 0 0 0 2.25-2.25V6.75A2.25 2.25 0 0 0 19.5 4.5h-15a2.25 2.25 0 0 0-2.25 2.25v10.5A2.25 2.25 0 0 0 4.5 19.5Z"></path>',
 'poste': '<path d="M9 17.25v1.007a3 3 0 0 1-.879 2.122L7.5 21h9l-.621-.621A3 3 0 0 1 15 18.257V17.25m6-12V15a2.25 2.25 0 0 1-2.25 2.25H5.25A2.25 2.25 0 0 1 3 15V5.25m18 0A2.25 2.25 0 0 0 18.75 3H5.25A2.25 2.25 0 0 0 3 5.25m18 0V12a2.25 2.25 0 0 1-2.25 2.25H5.25A2.25 2.25 0 0 1 3 12V5.25"></path>',
 'doc': '<path d="M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"></path>',
}
def svg(path, taille=22):
    return '<svg aria-hidden="true" class="i" fill="none" height="%d" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="%d">%s</svg>' % (taille, taille, path)
def code_6():
    return ('<div class="confirmation">' + svg('<path d="M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z"></path>', 20) +
            '<div class="confirmation__corps"><div class="champ"><label class="champ__libelle" for="confirmation">Code de votre application d’authentification</label><input aria-describedby="confirmation-aide" class="champ__saisie champ__saisie--chiffres" id="confirmation" inputmode="numeric" name="confirmation" placeholder="000 000" type="text" value="482 917"/><p class="champ__aide" id="confirmation-aide">Confirmez le geste avec le code à 6 chiffres.</p></div></div></div>')
def alerte(kind, html_):
    ic = ICO['info'] if kind == 'info' else ICO['alerte']
    return '<div class="alerte alerte--%s" role="alert">%s<div class="alerte__texte"><p><b>%s</b></p></div></div>' % (kind, svg(ic, 20), html_)
def fenetre(s, icone, titre_, sous, corps, annuler, principal, danger=False, grande=False, pied=None, supprimer_voile=False):
    modele = lire(MODELE_FENETRE)
    s = importer_css(s, modele, MOTIFS_FENETRE)
    if grande:
        s = importer_css(s, lire('images-module-24/N24.6-facture-de-l-annee.html'), [r'\.p24-papier', r'\.fenetre--large'])
    if supprimer_voile:
        s = retire_voile(s)
    h = ('<div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre%s" role="dialog"><div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2>%s</div><button aria-label="Fermer" class="bouton-fermer" type="button">%s</button></div><div class="fenetre__corps">%s</div><div class="fenetre__pied">%s</div></section></div>'
         % (' fenetre--large' if grande else '', svg(ICO[icone]), titre_, ('<p class="fenetre__sous-titre">%s</p>' % sous) if sous else '', SVG_X, corps, pied if pied is not None else ('<a class="bouton bouton--secondaire" href="#">%s</a><a class="bouton %s" href="#">%s</a>' % (annuler, 'bouton--danger' if danger else 'bouton--principal', principal))))
    i = s.rfind('</div></body>')
    assert i > 0, 'fin de page inattendue'
    return s[:i] + h + s[i:]

def retire_voile(s):
    i = s.find('<div class="voile')
    if i < 0: return s
    # le voile va jusqu'à la fin de la page, moins les </div></body></html> finaux
    j = s.rfind('</div></body>')
    assert j > i
    return s[:i] + s[j:]

def classes_de(fragment):
    c = set()
    for m in re.finditer(r'class="([^"]*)"', fragment): c.update(m.group(1).split())
    return c
def css_pour_html(s, modele, fragment):
    cl = classes_de(fragment)
    pats = [r'\.' + re.escape(x) + r'(?![\w-])' for x in cl]
    return importer_css(s, modele, pats + [r'\.voile', r'\.fenetre'])
def voile_du_modele(chemin):
    m = lire(chemin)
    i = m.find('<div class="voile'); j = m.rfind('</div></body>')
    return m, m[i:j]
def poser_voile(s, fragment, modele=None, supprimer=False):
    if supprimer: s = retire_voile(s)
    if modele is not None: s = css_pour_html(s, modele, fragment)
    i = s.rfind('</div></body>')
    assert i > 0
    return s[:i] + fragment + s[i:]
