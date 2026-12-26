"""Vague B : ajoute à la galerie de la partie 24 une section par écran nouveau dessiné dans images-module-1d
(les 26 autres écrans nouveaux sont déjà dans la galerie de leur partie, écrite par leur lot). Idempotent.
Usage : python3 -I galeries_wb.py [--ecrire]"""
import html
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'

LETTRES = 'abcdefghij'


def ecrans_nouveaux():
    out = []
    for x in LETTRES:
        for e in json.load(open(W + 'lots/WB%s.json' % x, encoding='utf-8'))['ecrans_nouveaux']:
            dos, nom = os.path.split(e['chemin'])
            if dos == 'images-module-1d':
                m = re.match(r'images-module-([0-9a-z]+)-(.+)\.html', nom)
                partie, page, prefixe = m.group(1), m.group(2), '../images-module-1d/' + nom[:-5]
            else:
                partie, page, prefixe = dos[len('images-module-'):], nom[:-5], nom[:-5]
            out.append(dict(e, partie=partie, page=page, prefixe=prefixe))
    return out


def montre(lot):
    """{nom de fichier: « ce qui se montre »} du tableau du LISEZMOI du lot."""
    res = {}
    f = EC + 'images-module-1d/LISEZMOI-ECH-%s.md' % lot
    if os.path.isfile(f):
        for l in open(f, encoding='utf-8'):
            cols = [c.strip() for c in l.strip().strip('|').split('|')]
            if l.startswith('|') and len(cols) >= 8 and cols[2].endswith('.html'):
                res[cols[2]] = cols[6]
    return res


def section(e, desc):
    t = html.escape(e['nom'], quote=True)
    figs = []
    for groupe, classe in (('1280', 'grille'), ('390', 'grille grille--telephone')):
        f = []
        for mode, mot in (('clair', 'Clair'), ('sombre', 'Sombre')):
            src = '%s-%s-%s.webp' % (e['prefixe'], mode, groupe)
            assert os.path.isfile(os.path.normpath(EC + 'images-module-%s/' % e['partie'] + src)), src
            f.append('      <figure><div class="cadre"><img src="%s" alt="%s, mode %s, %s px"></div><figcaption>%s · %s px</figcaption></figure>'
                     % (src, t, mode, groupe, mot, groupe))
        figs.append('    <div class="%s">\n%s\n    </div>' % (classe, '\n'.join(f)))
    return ('  <section class="ecran" id="%s">\n'
            '    <div class="ecran__tete"><h3>%s</h3><span class="etiquette">Nouvel écran</span><span class="fichier">%s</span></div>\n'
            '    <p>%s <a href="%s.html">Ouvrir la page</a></p>\n%s\n  </section>\n'
            % (e['page'], t, e['page'], html.escape(desc.rstrip('.'), quote=False) + '.', e['prefixe'], '\n'.join(figs)))


def main():
    ecrire = '--ecrire' in sys.argv
    par_partie = {}
    deja = 0
    for e in ecrans_nouveaux():
        g = EC + 'images-module-%s/index.html' % e['partie']
        s = open(g, encoding='utf-8').read()
        if re.search(r'<(section|article) class="ecran[^"]*" id="%s"' % re.escape(e['page']), s):
            deja += 1
            continue
        par_partie.setdefault(e['partie'], []).append(e)
    print('écrans nouveaux : %d, déjà en galerie : %d' % (len(ecrans_nouveaux()), deja))
    for partie, es in par_partie.items():
        g = EC + 'images-module-%s/index.html' % partie
        s = open(g, encoding='utf-8').read()
        bloc = ('  <h3 id="sec-C-C24.1" style="margin:28px 0 0;font-size:16px;color:var(--texte-2)">C24.1 · Fonctions à la carte et place '
                'des documents : Fonction non prise, lectures après un retrait, forfait seul, place à 80 % ou pleine.</h3>\n')
        if 'id="sec-C-C24.1"' in s:
            bloc = ''
        for e in es:
            desc = montre(e['lot']).get(os.path.basename(e['chemin'])) or e['nom']
            bloc += section(e, desc)
            print('galerie images-module-%s : + %s | %s' % (partie, e['page'], desc))
        k = s.rindex('</main>')
        s = s[:k] + bloc + s[k:]
        if ecrire:
            open(g, 'w', encoding='utf-8').write(s)


main()
