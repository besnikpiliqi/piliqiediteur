"""Dessin du lot W29c : chaque page est recalculée depuis sa copie « avant » (rejouable), une substitution comptée à la fois."""
import importlib.util
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w20/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
spec = importlib.util.spec_from_file_location('vague_a', W + 'travail/W29-proprietaire-vend/outils/vague_a.py')
V = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)

LOT = json.load(open(W + 'lots/W29c.json', encoding='utf-8'))
MDP_AIDE = 'Redonnez votre mot de passe pour créer l’établissement.'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)


def sub(s, motif, neuf, n=1, quoi='', flags=re.S):
    trouve = len(re.findall(motif, s, flags))
    if trouve != n:
        raise SystemExit('%s : %d occurrences de %r (attendu %d)' % (quoi, trouve, motif[:90], n))
    return re.sub(motif, neuf if callable(neuf) else (lambda m: neuf), s, flags=flags)


def frise(s, ident):
    """Frise de la création : de 4 à 3 étapes."""
    ol = list(re.finditer(r'<ol\b[^>]*class="etapes"[^>]*>.*?</ol>', s, re.S))
    assert len(ol) == 1, (ident, 'ol', len(ol))
    seg = ol[0].group(0)
    avant_li = len(re.findall(r'<li\b', seg))
    assert avant_li == 4, (ident, avant_li)
    seg = sub(seg, r'<li\b[^>]*>(?:(?!</li>).)*?<span class="etape__nom">Votre vente</span>(?:(?!</li>).)*?</li>', '', quoi=ident + ' li')
    seg = sub(seg, r'(<span class="etape__rond">)4(</span><span class="etape__textes"><span class="etape__nom">Récapitulatif</span>)',
              lambda m: m.group(1) + '3' + m.group(2), n=len(re.findall(r'<span class="etape__rond">4</span>', seg)), quoi=ident + ' rond')
    s = s[:ol[0].start()] + seg + s[ol[0].end():]
    courant = re.findall(r'<span class="etapes-court__etape">Étape (\d) sur 4</span>', s)
    assert len(courant) == 1, (ident, courant)
    k = courant[0]
    nk = '3' if k == '4' else k
    s = sub(s, r'(<span class="etapes-court__etape">)Étape %s sur 4(</span>)' % k, lambda m: '%sÉtape %s sur 3%s' % (m.group(1), nk, m.group(2)), quoi=ident + ' court')
    s = sub(s, r'(<span class="pied-assistant__etape">)Étape %s sur 4(</span>)' % k, lambda m: '%sÉtape %s sur 3%s' % (m.group(1), nk, m.group(2)), quoi=ident + ' pied')
    if k == '2':
        s = sub(s, r'(<span class="etapes-court__suite">)Ensuite : Votre vente(</span>)', lambda m: m.group(1) + 'Ensuite : Récapitulatif' + m.group(2), quoi=ident + ' suite')
    barre = list(re.finditer(r'(<span class="etapes-court__barre">)((?:<span class="etapes-court__trait[^"]*"></span>){4})(</span>)', s))
    assert len(barre) == 1, (ident, 'barre', len(barre))
    traits = re.findall(r'<span class="etapes-court__trait[^"]*"></span>', barre[0].group(2))
    # au récapitulatif, les quatre traits sont faits : un « fait » part ; sinon un trait vide part
    assert ('--fait' in traits[-1]) == (k == '4'), (ident, 'traits')
    s = s[:barre[0].start()] + barre[0].group(1) + ''.join(traits[:-1]) + barre[0].group(3) + s[barre[0].end():]
    # style de la frise : 4 colonnes -> 3
    s = sub(s, r'(\.etapes\{display:grid;grid-template-columns:repeat\()4(,minmax\(0,1fr\)\))', lambda m: m.group(1) + '3' + m.group(2), quoi=ident + ' css frise')
    s = sub(s, r'(\.etapes-court__barre\{display:grid;grid-template-columns:repeat\()4(,1fr\))', lambda m: m.group(1) + '3' + m.group(2), quoi=ident + ' css barre')
    return s


def recap(s, ident):
    """Récapitulatif : le bloc « Votre vente » part, le mot de passe arrive juste avant « Créer »."""
    s = sub(s, r'\n?[ \t]*<section\b(?=[^>]*aria-labelledby="recap-vente")[^>]*>(?:(?!</?section).)*</section>', '', quoi=ident + ' bloc vente')
    cadenas = re.search(r'<svg\b(?:(?!</svg>).)*?M16\.5 10\.5V6\.75(?:(?!</svg>).)*</svg>', CADENAS_SOURCE, re.S).group(0)
    champ = ('<section class="carte">\n<div class="champs">\n<div class="champ champ--large"><label class="champ__libelle" for="champ-mdp">'
             + cadenas + 'Votre mot de passe<sup aria-hidden="true">*</sup></label><input class="champ__saisie" id="champ-mdp" type="password" value="" '
             'autocomplete="current-password" required><p class="champ__aide">' + MDP_AIDE + '</p></div>\n</div>\n</section>\n')
    s = sub(s, r'(?=<footer class="pied-assistant">)', champ, quoi=ident + ' champ')
    return s


CADENAS_SOURCE = open(EC + 'images-module-1d/images-module-1-A-creation-etape-3.html', encoding='utf-8').read()


def fiche(s, ident):
    """Fiche : toute la carte « Votre vente » part."""
    return sub(s, r'\n?[ \t]*<section class="carte" aria-labelledby="titre-vente">(?:(?!</?section).)*</section>', '', quoi=ident + ' carte vente')


def remises(s, ident):
    """Formulaire des remises : le bloc « Votre vente » part, le mot de passe se place juste avant « Créer »."""
    bloc = re.findall(r'<section class="fi-sec ajout" data-etiquette="Ajout"><div class="sh2"><div class="tt"><h3>Votre vente</h3>(?:(?!</?section).)*</section>', s, re.S)
    assert len(bloc) == 1, (ident, len(bloc))
    valeur = re.search(r'<input name="mdp" type="password" value="([^"]*)"', bloc[0])
    if ident == 'W29c-C22':
        assert valeur, ident
        val = valeur.group(1)
    else:
        val = ''
    s = s.replace(bloc[0], '')
    champ = ('<label class="fi-fld "><span class="lb">Votre mot de passe<sup aria-hidden="true">*</sup></span><span class="fi-in ">'
             '<input name="mdp" type="password" value="%s" autocomplete="off" required=""></span><span class="hp">%s</span></label>' % (val, MDP_AIDE))
    s = sub(s, r'(?=<div class="pg-btns"><button type="submit")', champ, quoi=ident + ' champ')
    return s


def bande(s, e):
    ident = e['id']
    m = BANDE.search(s)
    assert m, ident
    b = m.group(0)
    if ident == 'W29c-C6':
        b = sub(b, r'activités cochées, « Je vends moi-même ici », gestes', 'activités cochées, gestes', quoi=ident + ' bande')
    if ident in ('W29c-C20', 'W29c-C21', 'W29c-C22', 'W29c-C23', 'W29c-C24'):
        b = sub(b, r'\(images-module-1/LISEZMOI\.md l\. 29 à 35\)', '(images-module-1/LISEZMOI.md, partie « Données »)', quoi=ident + ' citation')
    ajout = ''
    for li in e['ligne_changee_proposee']:
        assert li.startswith('Changé · ')
        ajout += '<li><b>Changé</b> · %s</li>' % li[len('Changé · '):].replace("'", '’')
    b = sub(b, r'</ul>(?=\s*</aside>)', ajout + '</ul>', quoi=ident + ' fin de liste')
    return s[:m.start()] + b + s[m.end():]


def relecture(s, k):
    """Corrections de la relecture indépendante, rejouées après le dessin."""
    trait = '<span class="etapes-court__trait"></span>'
    fait = '<span class="etapes-court__trait etapes-court__trait--fait"></span>'
    if k == 'C18':
        barre = '<span class="etapes-court__barre">'
        s = sub(s, re.escape(barre + fait + trait + trait), barre + fait + fait + trait, quoi='C18 barre')
        s = sub(s, r'<div class="ajout--pleine" style="margin-top: 26px;">', '<div style="margin-top: 26px;">', quoi='C18 classe')
    if k == 'C19':
        s = sub(s, r'<div class="ajout--sans-marge" style="margin-top: 26px;">', '<div>', quoi='C19 écart')
    if k in REMISES:
        s = sub(s, r'<li><b>Retiré</b> · rien : tout l’écran d’origine est gardé\.</li>\n?', '', quoi=k + ' retiré')
    return s


FRISE = {'C1', 'C2', 'C3', 'C4', 'C8', 'C9', 'C11', 'C12', 'C17', 'C18'}
RECAP = {'C10', 'C19'}
FICHE = {'C5', 'C6', 'C13', 'C14', 'C15', 'C16'}
REMISES = {'C20', 'C21', 'C22', 'C23', 'C24'}
seuls = sys.argv[1:]
for e in LOT['pages_a_corriger']:
    ident = e['id']
    k = ident.split('-')[1]
    if seuls and k not in seuls:
        continue
    c = e['chemin']
    avant = W + LOT['copies_avant'] + c.replace('/', '__')
    s = open(avant, encoding='utf-8', newline='').read()
    if k == 'C7':
        s = sub(s, r'activités cochées, « Je vends moi-même ici », gestes', 'activités cochées, gestes', quoi=ident + ' légende')
    else:
        if k in FRISE:
            s = frise(s, ident)
        elif k in RECAP:
            s = recap(frise(s, ident), ident)
        elif k in FICHE:
            s = fiche(s, ident)
        else:
            assert k in REMISES, ident
            s = remises(s, ident)
        if k in ('C1', 'C2', 'C3', 'C18', 'C19'):
            # la marque donnait 26 px au-dessus du bloc : l’écart se garde quand la marque s’ôte
            s = sub(s, r'(<div class="ajout(?: ajout--pleine| ajout--sans-marge)?" data-etiquette="Ajout")>', lambda t: t.group(1) + ' style="margin-top: 26px;">', quoi=ident + ' écart')
        if V.marques_de_travail(s):
            s = V.ote_marques(s)
        s = bande(s, e)
        s = relecture(s, k)
    with open(EC + c, 'w', encoding='utf-8', newline='') as h:
        h.write(s)
    print(ident, c)
