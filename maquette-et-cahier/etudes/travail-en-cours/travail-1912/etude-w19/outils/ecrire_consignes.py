"""Écrit etude-w19/consignes-w19.md et vérifie, sur les pages de la base (git show HEAD, lecture seule), que chaque
changement se lit : HTML d'avant présent une seule fois hors bande, textes d'avant visibles ; puis applique les changements
HTML à une copie en mémoire et vérifie que chaque texte et chaque HTML attendu y est, et que chaque texte retiré n'y est plus.
Vérifie aussi que chaque classe des HTML nouveaux a sa règle CSS dans la page (sinon la liste).
Usage : python3 -I ecrire_consignes.py
"""
import html
import json
import re
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
W19 = R + 'etude-w19/'
DEPOT = R + 'maquette'
EC_REL = 'maquette-et-cahier/en-cours/'
BANDE_RE = re.compile(r'<aside\b[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', re.S)
M = '\u2212'


def base(rel):
    r = subprocess.run(['git', '-C', DEPOT, 'show', 'HEAD:%s%s' % (EC_REL, rel)], capture_output=True)
    if r.returncode != 0:
        return None
    return r.stdout.decode('utf-8')


def hors_bande(t):
    return BANDE_RE.sub(' ', t)


def norm(s):
    s = s.replace('\u00a0', ' ').replace('\u202f', ' ').replace("'", '’')
    return re.sub(r'\s+', ' ', s).strip()


def visible(t):
    t = hors_bande(t)
    t = re.sub(r'<head\b.*?</head>', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style|svg|template|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return norm(html.unescape(t))


# ---------------------------------------------------------------- morceaux recopiés de N10.1 (base)
N10 = base('images-module-10/N10.1-noter-une-ca3-tva-due.html')
_w = N10[N10.find('<div class="voile voile--centre">'):]
_svgs = re.findall(r'<svg.*?</svg>', _w[:_w.find('</section>') + 10], re.S)
SVG_ICONE, SVG_FERMER, SVG_DEPOT, SVG_CONF, SVG_OK = _svgs[:5]
_css = ' '.join(re.findall(r'<style[^>]*>(.*?)</style>', N10, re.S))
CSS_LECTURES = []
for k in ('.lectures{', '.lecture{', '.lecture__libelle{', '.lecture__valeur{'):
    i = _css.find(k)
    CSS_LECTURES.append(_css[i:_css.find('}', i) + 1])
SVG_DANGER = ('<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
              'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/>'
              '<path d="M12 7.5v5.25M12 16.25h.01" stroke-width="2"/></svg>')
SVG_INFO = ('<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/>'
            '<path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg>')


def lecture(lib, val):
    return '<div class="lecture"><span class="lecture__libelle">%s</span><span class="lecture__valeur">%s</span></div>' % (lib, val)


def fenetre(titre, sous_titre, corps, bouton):
    return ('<div class="voile voile--centre"><section class="fenetre" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
            '<div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres">'
            '<h2 class="fenetre__titre" id="titre-fenetre">%s</h2><p class="fenetre__sous-titre">%s</p></div>'
            '<button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div><div class="fenetre__corps">%s'
            '<div class="confirmation">%s<div class="confirmation__corps"><div class="champ"><label class="champ__libelle" for="confirmation">'
            'Code de votre application d’authentification</label><input class="champ__saisie champ__saisie--chiffres" id="confirmation" '
            'name="confirmation" type="text" value="482 913" inputmode="numeric" placeholder="000 000" aria-describedby="confirmation-aide">'
            '<p class="champ__aide" id="confirmation-aide">Confirmez l’enregistrement avec le code à 6 chiffres.</p></div></div></div></div>'
            '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">%s%s</a></div>'
            '</section></div>') % (SVG_ICONE, titre, sous_titre, SVG_FERMER, corps, SVG_CONF, SVG_OK, bouton)


def champ_texte(id_, lib, val, aide=None):
    a = ' aria-describedby="%s-aide"' % id_ if aide else ''
    s = ('<div class="champ"><label class="champ__libelle" for="%s">%s</label><input class="champ__saisie" id="%s" name="%s" type="text" '
         'value="%s"%s>') % (id_, lib, id_, id_, val, a)
    if aide:
        s += '<p class="champ__aide" id="%s-aide">%s</p>' % (id_, aide)
    return s + '</div>'


def champ_liste(id_, lib, options, aide=None):
    a = ' aria-describedby="%s-aide"' % id_ if aide else ''
    opts = ''.join('<option selected>%s</option>' % o[1:] if o.startswith('*') else '<option>%s</option>' % o for o in options)
    s = ('<div class="champ"><label class="champ__libelle" for="%s">%s</label><select class="champ__saisie champ__saisie--liste" id="%s" '
         'name="%s"%s>%s</select>') % (id_, lib, id_, id_, a, opts)
    if aide:
        s += '<p class="champ__aide" id="%s-aide">%s</p>' % (id_, aide)
    return s + '</div>'


def depot(titre, fichier):
    return '<div class="depot">%s<p class="depot__titre">%s</p><p class="depot__aide">%s</p></div>' % (SVG_DEPOT, titre, fichier)


def alerte(genre, texte):
    svg = SVG_DANGER if genre == 'danger' else SVG_INFO
    role = 'alert' if genre == 'danger' else 'status'
    return '<div class="alerte alerte--%s" role="%s">%s<div class="alerte__texte"><p>%s</p></div></div>' % (genre, role, svg, texte)


def pastille(genre, texte, petite=True, point=True):
    return '<span class="pastille pastille--%s%s">%s%s</span>' % (genre, ' pastille--petite' if petite else '',
                                                                 '<span class="pastille__point"></span>' if point else '', texte)


# ---------------------------------------------------------------- pages et ancres de la base
P_N78 = 'images-module-07/N7.8-ventes-a-distance-seuil-depasse.html'
P_N79 = 'images-module-07/N7.9-ventes-dans-l-union.html'
P_F72 = 'images-module-07/F7.2-creer-facture-pays-ou-territoire.html'
P_F77 = 'images-module-07/F7.7-fiche-facture-nature-de-l-operation.html'
P_E79 = 'images-module-1d/images-module-07-E7.9-tva-de-la-societe-ventes-dans-l-union.html'
P_E311 = 'images-module-03/E3.11-dossier-fiche-fiscalite-reglages-de-la-societe.html'
P_E313 = 'images-module-03/E3.13-echeancier-sans-jour-de-depot.html'
P_N144 = 'images-module-14/N14.4-ventes-dans-l-union-et-e-reporting-cabinet.html'
G07 = 'images-module-07/index.html'
G14 = 'images-module-14/index.html'

B = {p: base(p) for p in (P_N78, P_N79, P_F72, P_F77, P_E79, P_E311, P_E313, P_N144, G07, G14)}

# CSS des lectures : ancrée sur la règle .grille-champs{…}, présente une fois dans N7.8 et N7.9
_c78 = B[P_N78]
_i = _c78.find('.grille-champs{')
CSS_GRILLE = _c78[_i:_c78.find('}', _i) + 1]
CH_CSS_LECTURES = ('html', CSS_GRILLE, CSS_GRILLE + ''.join(CSS_LECTURES))

# ---------------------------------------------------------------- N7.8 : changements communs
PHRASE_FIN_A = 'déclarée par le guichet unique (OSS), que PILIQI ne dépose pas.'
PHRASE_FIN_B = 'déclarée par le guichet unique (OSS) : PILIQI prépare la déclaration de chaque trimestre, que la société dépose sur impots.gouv.fr.'
REFUS_A = '<p class="phrase-grise">Toute vente à distance est refusée jusqu’au 31/12/2027.</p>'
CARTE_CASE_FIN = '<div style="margin-top:12px"></div></section><p class="phrase-grise">PILIQI additionne'

CARTE_PAS_INSCRITE = ('<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Guichet unique (OSS)</h2>'
                      + pastille('neutre', 'Pas inscrite', point=False) + '</div>'
                      '<p style="margin:0 0 8px">La société s’inscrit sur impots.gouv.fr, dans son espace professionnel ; le propriétaire note ensuite ici '
                      'la date de sa demande et sa date d’effet.</p><p class="phrase-grise" style="margin:0">Inscrite, la société vend à distance au taux '
                      'du pays du client, même sous le seuil, pour l’année de sa demande d’inscription et les deux suivantes au moins.</p>'
                      '<div style="margin-top:12px"><a class="bouton bouton--principal" href="#">Noter l’inscription</a></div></section>')

CH_N78_PAS_INSCRITE = [
    ('html', REFUS_A, '<p class="phrase-grise">Toute vente à distance est refusée jusqu’au 31/12/2027, sauf inscription de la société au guichet unique (OSS).</p>'),
    ('texte', 'Toute vente à distance est refusée jusqu’au 31/12/2027.', 'Toute vente à distance est refusée jusqu’au 31/12/2027, sauf inscription de la société au guichet unique (OSS).'),
    ('html', CARTE_CASE_FIN, '<div style="margin-top:12px"></div></section>' + CARTE_PAS_INSCRITE + '<p class="phrase-grise">PILIQI additionne'),
    ('ajout', 'Pas inscrite'),
    ('ajout', 'Noter l’inscription'),
    ('html', PHRASE_FIN_A + '</p>', PHRASE_FIN_B + '</p>'),
    ('texte', PHRASE_FIN_A, PHRASE_FIN_B),
]

# Inscrite : 2027 à 5 345,00 €
CARTE_INSCRITE = ('<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Guichet unique (OSS)</h2>'
                  + pastille('ok', 'Inscrite', point=False) + '</div><div class="lectures">'
                  + lecture('Date d’effet', '01/04/2027') + lecture('Demande', '08/01/2027')
                  + lecture('Notée', 'le 08/01/2027 par S. Haddad') + lecture('Numéro de TVA', 'FR07005569900') + '</div>'
                  '<p class="phrase-grise" style="margin:12px 0 0">La société vend à distance au taux du pays du client ; PILIQI prépare la '
                  'déclaration de chaque trimestre, que la société dépose sur impots.gouv.fr.</p>'
                  '<div class="ligne-etat" style="margin-top:12px"><a class="bouton bouton--secondaire" href="#">Déclarations du guichet unique</a>'
                  '<a class="bouton bouton--secondaire" href="#">Noter la fin de l’inscription</a></div></section>')

CH_N78_INSCRITE = [
    ('html', REFUS_A, '<p class="phrase-grise">Seuil dépassé en 2026 : la société vend à distance par le guichet unique (OSS).</p>'),
    ('retire', ['Toute vente à distance est refusée jusqu’au 31/12/2027.']),
    ('ajout', 'Seuil dépassé en 2026 : la société vend à distance par le guichet unique (OSS).'),
    ('html', '<p class="chiffre__valeur" style="margin:0">0,00 € <span class="phrase-grise" style="display:inline">HT</span></p><div class="jauge jauge--ok" role="img" aria-label="0,00 € sur 10 000,00 € HT"><div class="jauge__rempli" style="width:0%"></div>',
     '<p class="chiffre__valeur" style="margin:0">5 345,00 € <span class="phrase-grise" style="display:inline">HT</span></p><div class="jauge jauge--ok" role="img" aria-label="5 345,00 € sur 10 000,00 € HT"><div class="jauge__rempli" style="width:53%"></div>'),
    ('html', '<p class="phrase-grise">Aucune vente à distance depuis le 1er janvier.</p>',
     '<p class="phrase-grise">Sous le seuil de 10 000 € : inscrite, la société vend quand même au taux du pays du client.</p>'),
    ('texte', 'Aucune vente à distance depuis le 1er janvier.', 'Sous le seuil de 10 000 € : inscrite, la société vend quand même au taux du pays du client.'),
    ('html', '<input type="checkbox" checked>', '<input type="checkbox" checked disabled>'),
    ('html', 'pour l’année 2026.</p><div style="margin-top:12px"></div></section><p class="phrase-grise">PILIQI additionne',
     'pour l’année 2026.</p><p class="phrase-grise" style="margin:8px 0 0">Tant que la société est inscrite au guichet unique, la case ne se demande plus.</p></section>'
     + CARTE_INSCRITE + '<p class="phrase-grise">PILIQI additionne'),
    ('ajout', 'Tant que la société est inscrite au guichet unique, la case ne se demande plus.'),
    ('ajout', 'le 08/01/2027 par S. Haddad'),
    ('ajout', 'Noter la fin de l’inscription'),
    ('html', PHRASE_FIN_A + '</p>', PHRASE_FIN_B + '</p>'),
    ('texte', PHRASE_FIN_A, PHRASE_FIN_B),
    CH_CSS_LECTURES,
]

FIN_MAIN = '</main></div></div></body>'

F_INSCRIPTION = fenetre(
    'Noter l’inscription au guichet unique',
    'La société s’inscrit sur impots.gouv.fr ; son inscription se note ici, et ne s’efface jamais.',
    '<div class="lectures">' + lecture('Société', 'SAS Mobile Express') + lecture('Numéro de TVA', 'FR07005569900') + '</div>'
    '<div class="grille-champs">' + champ_texte('oss-demande', 'Date de la demande', '08/01/2027')
    + champ_liste('oss-effet', 'Date d’effet', ['*01/04/2027, premier jour du trimestre qui suit la demande',
                                              'Jour de la première vente au guichet'],
                  'Le premier jour du trimestre qui suit votre demande, ou le jour de votre première vente au guichet si vous avez demandé '
                  'l’inscription au plus tard le 10 du mois suivant.') + '</div>'
    + alerte('info', 'Dès le 01/04/2027, toute vente à distance de la société se taxe au taux du pays du client, même sous le seuil, '
                     'jusqu’au 31/12/2029 au moins.'),
    'Noter l’inscription')

F_FIN = fenetre(
    'Noter la fin de l’inscription',
    'La sortie se demande sur impots.gouv.fr ; la fin de l’inscription se note ici, et ne s’efface jamais.',
    champ_liste('oss-motif', 'Motif', ['*Sortie demandée', 'Exclusion par l’administration'],
                'Une sortie se demande au moins 15 jours avant la fin d’un trimestre.')
    + '<div class="grille-champs">' + champ_texte('oss-fin-demande', 'Date de la demande', '03/12/2027')
    + champ_texte('oss-fin-effet', 'Date d’effet', '01/01/2028', 'Toujours le premier jour d’un trimestre civil.') + '</div>'
    + alerte('info', 'Dès le 01/01/2028, la vente à distance ne se fait plus dans PILIQI : l’option de l’inscription court jusqu’au '
                     '31/12/2029 au moins, puis de deux ans en deux ans sauf dénonciation. La déclaration du 4e trimestre 2027 reste due.'),
    'Noter la fin')

# ---------------------------------------------------------------- F7.2 : créer facture
F72 = B[P_F72]
NAT_A = '<option selected="" value="livraison_intracommunautaire">Livraison intracommunautaire à un professionnel</option>'
NAT_B = ('<option value="livraison_intracommunautaire">Livraison intracommunautaire à un professionnel</option>'
         '<option selected="" value="vente_a_distance_ue">Vente à distance dans l’Union</option>')
_i = F72.find('<span class="hp">Mention : « Exonération de TVA, article 262 ter I du CGI ».')
AIDE_NAT_A = F72[_i:F72.find('</span>', _i) + 7]
AIDE_INSCRITE = ('<span class="hp">Des biens expédiés par l’établissement ou pour son compte à un particulier d’un autre pays de l’Union. '
                 'La société est inscrite au guichet unique (OSS) : la TVA est celle du pays du client.</span>')
AIDE_PAS_INSCRITE = ('<span class="hp">Des biens expédiés par l’établissement ou pour son compte à un particulier d’un autre pays de l’Union : '
                     'TVA française tant que la société reste sous le seuil de 10 000 € HT des ventes à distance, TVA du pays du client au-delà.</span>')
CH_F72_COMMUN = [
    ('html', '<span>Atelier Mobile Bruxelles SRL</span>', '<span>J. Peeters</span>'),
    ('retire', ['Atelier Mobile Bruxelles SRL']),
    ('html', NAT_A, NAT_B),
    ('html', 'name="liv_adr" type="text" value="Rue Haute 120"/>', 'name="liv_adr" type="text" value="Rue de la Station 14"/>'),
    ('html', 'name="liv_cp" type="text" value="1000"/>', 'name="liv_cp" type="text" value="4000"/>'),
    ('html', 'name="liv_ville" type="text" value="Bruxelles"/>', 'name="liv_ville" type="text" value="Liège"/>'),
    ('html', '<input name="liv_tr" type="radio" value="etablissement"/>', '<input checked="" name="liv_tr" type="radio" value="etablissement"/>'),
    ('html', '<input checked="" name="liv_tr" type="radio" value="acquereur"/>', '<input name="liv_tr" type="radio" value="acquereur"/>'),
]


def ligne_vente(n, ref, nom, pu_ht, pu_ttc):
    return ('<li class="pv-item" data-ligne="%d"><div class="pv-item-h"><span class="pv-lab">Produit</span><span class="pv-sp"></span></div>'
            '<div class="pv-grid"><div class="fi-fld pv-c" style="--span:4"><span class="lb">Produit</span><span class="fi-in dis">'
            '<input disabled="" type="text" value="%s"/></span><span class="hp">%s</span></div>'
            '<div class="fi-fld pv-c" style="--span:1"><span class="lb">Quantité<sup aria-hidden="true">*</sup></span><span class="fi-in">'
            '<input aria-label="Quantité" type="number" value="1"/></span></div>'
            '<div class="fi-fld pv-c" style="--span:1"><span class="lb">PU HT</span><span class="fi-in dis"><input disabled="" type="number" value="%s"/></span></div>'
            '<div class="fi-fld pv-c" style="--span:1"><span class="lb">PU TTC<sup aria-hidden="true">*</sup></span><span class="fi-in">'
            '<input aria-label="PU TTC" type="number" value="%s"/></span></div>'
            '<div class="fi-fld pv-c" style="--span:1"><span class="lb">TVA %%</span><span class="fi-in"><select aria-label="TVA %%">'
            '<option selected="">21 %%</option><option>12 %%</option><option>6 %%</option><option>0 %%</option></select></span>'
            '<span class="hp">Taux de la Belgique</span></div>'
            '<div class="fi-fld pv-c" style="--span:1"><span class="lb">Remise %%</span><span class="fi-in"><input type="number" value="0"/></span></div>'
            '</div></li>') % (n, nom, ref, pu_ht, pu_ttc)


LIGNES = ligne_vente(0, 'ECO-BT', 'Écouteurs Bluetooth', '33.25', '40.23') + ligne_vente(1, 'COQ-IP15', 'Coque silicone iPhone 15', '16.58', '20.06')
CH_F72_TAUX = CH_F72_COMMUN + [
    ('html', AIDE_NAT_A, AIDE_INSCRITE),
    ('ajout', 'La société est inscrite au guichet unique (OSS) : la TVA est celle du pays du client.'),
    ('html', '<ul class="pv-rep" data-repeteur="fact:new"></ul>', '<ul class="pv-rep" data-repeteur="fact:new">' + LIGNES + '</ul>'),
    ('ajout', 'ECO-BT'),
    ('ajout', 'COQ-IP15'),
    ('ajout', 'Taux de la Belgique'),
    ('texte', 'Total HT 0,00 € · TVA 0,00 € · Total TTC 0,00 €', 'Total HT 49,83 € · TVA 10,46 € · Total TTC 60,29 €'),
    ('html', '<div class="fi-ro">Total HT 0,00 € · TVA 0,00 € · Total TTC 0,00 €</div>', '<div class="fi-ro">Total HT 49,83 € · TVA 10,46 € · Total TTC 60,29 €</div>'),
]
REFUS_TEXTE = ('La société a dépassé le seuil des ventes à distance dans l’Union : cette vente se taxe dans le pays du client, par le guichet '
               'unique (OSS). Le propriétaire doit inscrire la société sur impots.gouv.fr, puis le noter dans PILIQI.')
FORM_A = '<form class="fi-form pg-stack" data-f="pvcree" novalidate=""><input name="kind" type="hidden" value="facture"/>'
CH_F72_REFUS = CH_F72_COMMUN + [
    ('html', AIDE_NAT_A, AIDE_PAS_INSCRITE),
    ('html', FORM_A, FORM_A + alerte('danger', REFUS_TEXTE)),
    ('ajout', REFUS_TEXTE),
]

# ---------------------------------------------------------------- F7.7 : fiche de la facture
F77 = B[P_F77]
_i = F77.find('<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Mentions</h3>')
SEC_MENTIONS = F77[_i:F77.find('</section>', _i) + 10]
CH_F77 = [
    ('html', '<span>FAC-MTR-2027-000399</span></nav><h1>Facture FAC-MTR-2027-000399</h1>', '<span>FAC-MTR-2027-000402</span></nav><h1>Facture FAC-MTR-2027-000402</h1>'),
    ('html', '<div><dt>Numéro</dt><dd>FAC-MTR-2027-000399</dd></div>', '<div><dt>Numéro</dt><dd>FAC-MTR-2027-000402</dd></div>'),
    ('retire', ['FAC-MTR-2027-000399']),
    ('html', '<dd>Sunrise Trading Ltd · Royaume-Uni</dd>', '<dd>J. Peeters · Belgique</dd>'),
    ('html', '<dd>30/11/2027 à 10:40</dd>', '<dd>01/12/2027 à 15:12</dd>'),
    ('html', '<dd><span class="correction correction--ligne" data-etiquette="Correction proposée" style="display:block">Export vers un territoire tiers expédié par l’établissement</span></dd>',
     '<dd>Vente à distance dans l’Union</dd>'),
    ('retire', ['Sunrise Trading Ltd', 'Export vers un territoire tiers expédié par l’établissement']),
    ('html', '<tbody><tr><td class="">ECR-A15</td><td class="">Écran de remplacement Galaxy A15</td><td class="r">10</td><td class="r">60,00 €</td><td class="r">60,00 €</td><td class="r">—</td><td class="r">0 %</td><td class="r">600,00 €</td><td class="r">0,00 €</td><td class="r">600,00 €</td></tr></tbody>',
     '<tbody><tr><td class="">ECO-BT</td><td class="">Écouteurs Bluetooth</td><td class="r">1</td><td class="r">33,25 €</td><td class="r">40,23 €</td><td class="r">—</td><td class="r">21 % · Belgique</td><td class="r">33,25 €</td><td class="r">6,98 €</td><td class="r">40,23 €</td></tr>'
     '<tr><td class="">COQ-IP15</td><td class="">Coque silicone iPhone 15</td><td class="r">1</td><td class="r">16,58 €</td><td class="r">20,06 €</td><td class="r">—</td><td class="r">21 % · Belgique</td><td class="r">16,58 €</td><td class="r">3,48 €</td><td class="r">20,06 €</td></tr></tbody>'),
    ('retire', ['Écran de remplacement Galaxy A15']),
    ('html_retire', SEC_MENTIONS),
    ('retire', ['Livraison exonérée de TVA : article 262 ter, I du CGI.']),
    ('html', '<tbody><tr><td class="">0 %</td><td class="r">600,00 €</td><td class="r">0,00 €</td></tr></tbody>',
     '<tbody><tr><td class="">21 % · Belgique</td><td class="r">49,83 €</td><td class="r">10,46 €</td></tr></tbody>'),
    ('html', '<div><dt>Total HT</dt><dd>600,00 €</dd></div><div><dt>Total TVA</dt><dd>0,00 €</dd></div><div><dt>Total TTC</dt><dd><b>600,00 €</b></dd></div>',
     '<div><dt>Total HT</dt><dd>49,83 €</dd></div><div><dt>Total TVA</dt><dd>10,46 €</dd></div><div><dt>Total TTC</dt><dd><b>60,29 €</b></dd></div>'),
    ('retire', ['600,00 €']),
]

# ---------------------------------------------------------------- E7.9 (page à part de départ)
CH_E79 = [
    ('html', 'pour votre état récapitulatif. PILIQI ne dépose rien : vous le déposez sur le site des douanes.</p>',
     'pour votre état récapitulatif. PILIQI ne dépose rien : vous le déposez sur le site des douanes.</p>'
     '<p style="margin:0 0 10px">La société est inscrite au guichet unique (OSS) : ses ventes à distance et ses services électroniques à des '
     'particuliers de l’Union se déclarent chaque trimestre. PILIQI prépare la déclaration, que vous déposez sur impots.gouv.fr.</p>'),
    ('html', '<a class="lien-action" href="#">Ventes à distance dans l’Union</a></p></div></section>',
     '<a class="lien-action" href="#">Ventes à distance dans l’Union</a><a class="lien-action" href="#">Guichet unique (OSS)</a></p></div></section>'),
    ('ajout', 'Guichet unique (OSS)'),
]

# ---------------------------------------------------------------- N7.15 : pages du guichet (départ N7.9)
N79 = B[P_N79]
_i = N79.find('<div class="ligne-etat" style="margin:4px 0 14px">')
_j = N79.find('</p>', N79.find('<p class="phrase-grise">PILIQI prépare cette liste')) + 4
BLOC_N79 = N79[_i:_j]                      # du sélecteur des mois à la phrase grise
_k = N79.find('<div class="ligne-etat" style="margin:14px 0">')
BOUTONS_N79 = N79[_k:N79.find('</div>', _k) + 6]   # les deux boutons « Télécharger »
H1_A = '<h1 class="titre-nu">Ventes dans l’Union</h1>'
H1_B = '<h1 class="titre-nu">Guichet unique (OSS)</h1>'
ST_A = '<p class="entete-page__sous-titre">La liste du mois, par numéro de TVA du client, tous les établissements de la société réunis.</p>'


def td(l, v, num=False):
    return '<td class="%s" data-l="%s">%s</td>' % ('num' if num else '', l, v)


def table(entetes, lignes, total=None):
    """entetes : [(libellé, num)] ; lignes : [[valeurs]]."""
    th = ''.join('<th class="%s">%s</th>' % ('num' if n else '', l) for l, n in entetes)
    corps = ''
    for li in lignes:
        corps += '<tr class="">' + ''.join(td(entetes[i][0], v, entetes[i][1]) for i, v in enumerate(li)) + '</tr>'
    if total:
        corps += '<tr class="apercu__ligne--grise">' + ''.join(td(entetes[i][0], ('<b>%s</b>' % v) if v else '', entetes[i][1])
                                                              for i, v in enumerate(total)) + '</tr>'
    return '<div class="apercu "><table class="apercu__table"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (th, corps)


def groupe(titre, contenu):
    return '<section class="groupe-suivi"><div class="groupe-suivi__tete"><h2>%s</h2></div>%s</section>' % (titre, contenu)


TRIM = ('<div class="ligne-etat" style="margin:4px 0 14px"><span class="lb"><b>Trimestre</b></span>'
        '<span class="pastille pastille--info pastille--petite">4e trimestre 2027</span>'
        '<span class="pastille pastille--neutre pastille--petite">3e trimestre 2027</span>'
        '<span class="pastille pastille--neutre pastille--petite">2e trimestre 2027</span></div>')
LIGNES_T4 = [
    ['Allemagne', 'Biens', '19 %', '1 862,40 €', '353,85 €', '353,86 €'],
    ['Belgique', 'Biens', '21 %', '1 245,00 €', '261,45 €', '261,45 €'],
    ['Espagne', 'Biens', '21 %', '540,00 €', '113,40 €', '113,40 €'],
    ['Italie', 'Biens', '22 %', '410,00 €', '90,20 €', '90,20 €'],
    ['Luxembourg', 'Biens', '17 %', '200,00 €', '34,00 €', '34,00 €'],
]
VENTES = groupe('Ventes du trimestre', table(
    [('Pays', False), ('Type', False), ('Taux', True), ('Base HT', True), ('TVA des documents', True), ('TVA du portail', True)],
    LIGNES_T4, ['Total', '', '', '4 257,40 €', '852,90 €', '852,91 €'])
    + '<p class="phrase-grise">Le portail calcule la TVA : la base multipliée par le taux, arrondie au centime. Elle peut différer de quelques '
      'centimes de celle de vos documents, calculée ligne par ligne.</p>')
CORRECTIONS = groupe('Corrections des trimestres précédents', table(
    [('Trimestre corrigé', False), ('Pays', False), ('TVA', True)], [['3e trimestre 2027', 'Belgique', M + ' 10,50 €']])
    + '<p class="phrase-grise">Un avoir émis après le trimestre de sa ligne, déclaré ou non, corrige ce trimestre, pour son pays, du montant de sa TVA, dans les trois ans '
      'qui suivent sa date limite.</p>')
PAR_PAYS = groupe('À payer par pays', table(
    [('Pays', False), ('TVA du portail', True), ('Corrections', True), ('Total', True)],
    [['Allemagne', '353,86 €', '—', '353,86 €'], ['Belgique', '261,45 €', M + ' 10,50 €', '250,95 €'], ['Espagne', '113,40 €', '—', '113,40 €'],
     ['Italie', '90,20 €', '—', '90,20 €'], ['Luxembourg', '34,00 €', '—', '34,00 €']],
    ['Total à payer', '852,91 €', M + ' 10,50 €', '842,41 €'])
    + '<p class="phrase-grise">Un pays ne se compense jamais avec un autre : un total négatif est remboursé par ce pays après le dépôt. '
      'Le total à payer n’est jamais négatif.</p>')
RAPPEL = ('<p class="phrase-grise">Sans dépôt à la date limite, le service des impôts relance la société le 10e jour ; les pays des clients '
          'appliquent ensuite leurs pénalités, et des rappels restés sans dépôt ou sans paiement complet dans les dix jours, trois trimestres '
          'de suite, peuvent exclure la société du guichet pour deux ans.</p>')
RELIT = ('<p class="phrase-grise">Tant que son dépôt n’est pas noté, la déclaration se relit à chaque ouverture ; notée déposée, ses lignes et '
         'ses totaux se figent.</p>')
FIGEE = '<p class="phrase-grise">Notée déposée : ses lignes et ses totaux sont figés.</p>'
REGISTRE = ('<p class="phrase-grise">Registre du trimestre, à garder dix ans : <a class="lien-action" href="#">Télécharger le registre (CSV)</a> · '
            '<a class="lien-action" href="#">Télécharger le registre (XLSX)</a></p>')
RETARD_TEXTE = ('Déclaration du guichet unique (OSS) du 4e trimestre 2027 non déposée, date limite le 31/01/2028 : déposez-la sur '
                'impots.gouv.fr, puis notez son dépôt.')


def etat(p, phrase):
    return '<div class="ligne-etat" style="margin:0 0 14px">' + p + '<span class="phrase-grise" style="display:inline">' + phrase + '</span></div>'


DEPOT_NOTE = ('<div class="lectures" style="margin:0 0 14px">' + lecture('Déposée le', '24/01/2028')
              + lecture('Numéro de référence unique', 'FR/FR07005569900/Q4.2027') + lecture('Notée', 'le 24/01/2028 par S. Haddad')
              + lecture('Attestation de dépôt', '<a class="lien-action" href="#">attestation-depot-OSS-T4-2027.pdf</a>') + '</div>')

ST_DECL = ('<p class="entete-page__sous-titre">La déclaration de chaque trimestre, tous les établissements de la société réunis : '
           'PILIQI la prépare, la société la dépose sur impots.gouv.fr.</p>')


def bouton_principal_avant_telecharger(libelle):
    return ('html', '<div class="ligne-etat" style="margin:14px 0"><a class="bouton bouton--secondaire" href="#">',
            '<div class="ligne-etat" style="margin:14px 0"><a class="bouton bouton--principal" href="#">%s</a>'
            '<a class="bouton bouton--secondaire" href="#">' % libelle)


def ch_declaration(variante):
    if variante == 'prete':
        tete = TRIM + etat(pastille('attention', 'À déposer'), 'Date limite le 31/01/2028')
        fin = RELIT + RAPPEL
        bouton = 'Noter le dépôt'
    elif variante == 'deposee':
        tete = TRIM + etat(pastille('attention', 'Déposée · reste à payer 842,41 €'), 'Date limite le 31/01/2028') + DEPOT_NOTE
        fin = FIGEE + ('<p class="phrase-grise">Le paiement se fait par virement, hors de PILIQI, avec pour référence le numéro de la '
                       'déclaration ; il se note ici une fois fait.</p>')
        bouton = 'Noter le paiement'
    else:  # retard
        tete = TRIM + etat(pastille('danger', 'En retard'), 'Date limite le 31/01/2028') + alerte('danger', RETARD_TEXTE)
        fin = RELIT + RAPPEL
        bouton = 'Noter le dépôt'
    nouveau = tete + VENTES + CORRECTIONS + PAR_PAYS + fin
    ch = [
        ('html', H1_A, H1_B),
        ('html', ST_A, ST_DECL),
        ('html', BLOC_N79, nouveau),
        ('retire', ['Livraisons intracommunautaires', 'Services autoliquidés par le client', 'Handyteile Berlin GmbH', 'Novembre 2027',
                    'PILIQI prépare cette liste ; il ne dépose ni l’état récapitulatif ni la déclaration statistique.']),
        ('ajout', 'Guichet unique (OSS)'),
        ('ajout', 'Ventes du trimestre'),
        ('ajout', '4 257,40 €'),
        ('ajout', 'Corrections des trimestres précédents'),
        ('ajout', '842,41 €'),
        ('html', BOUTONS_N79, BOUTONS_N79.replace('<div class="ligne-etat" style="margin:14px 0">',
                                                  '<div class="ligne-etat" style="margin:14px 0"><a class="bouton bouton--principal" href="#">%s</a>' % bouton, 1)
         + REGISTRE),
        ('ajout', bouton),
        ('ajout', 'Télécharger le registre (CSV)'),
        CH_CSS_LECTURES,
    ]
    if variante == 'deposee':
        ch.insert(9, ('ajout', 'FR/FR07005569900/Q4.2027'))
        ch.insert(10, ('ajout', 'Déposée · reste à payer 842,41 €'))
    if variante == 'retard':
        ch.insert(9, ('ajout', RETARD_TEXTE))
    return ch


LISTE = ('<div class="ligne-etat" style="margin:4px 0 14px">' + pastille('ok', 'Inscrite depuis le 01/04/2027')
         + '<span class="phrase-grise" style="display:inline">Numéro de TVA FR07005569900</span></div>'
         + groupe('Déclarations', table(
             [('Trimestre', False), ('Date limite', False), ('État', False), ('TVA à payer', True), ('Déposée le', False), ('Payée le', False)],
             [['4e trimestre 2027', '31/01/2028', pastille('info', 'En cours'), '—', '—', '—'],
              ['3e trimestre 2027', '31/10/2027', pastille('ok', 'Payée'), '446,25 €', '27/10/2027', '27/10/2027'],
              ['2e trimestre 2027', '31/07/2027', pastille('ok', 'Néant · déposée'), '0,00 €', '27/07/2027', '—']]))
         + '<p class="phrase-grise">Une déclaration se dépose et se paie sur impots.gouv.fr ; son dépôt et son paiement se notent ici. '
           'PILIQI ne transmet ni ne paie rien.</p>')
ST_LISTE = ('<p class="entete-page__sous-titre">Les déclarations de chaque trimestre, tous les établissements de la société réunis : '
            'PILIQI les prépare, la société les dépose sur impots.gouv.fr.</p>')
CH_LISTE = [
    ('html', H1_A, H1_B),
    ('html', ST_A, ST_LISTE),
    ('html', BLOC_N79 + BOUTONS_N79, LISTE),
    ('retire', ['Livraisons intracommunautaires', 'Services autoliquidés par le client', 'Handyteile Berlin GmbH', 'Novembre 2027',
                'Télécharger (CSV)', 'Télécharger (XLSX)']),
    ('ajout', 'Inscrite depuis le 01/04/2027'),
    ('ajout', 'Néant · déposée'),
    ('ajout', '446,25 €'),
    ('ajout', 'PILIQI ne transmet ni ne paie rien.'),
]

F_DEPOT = fenetre(
    'Noter le dépôt',
    'La déclaration du guichet unique se dépose sur impots.gouv.fr ; son dépôt se note ici, et ne s’efface jamais.',
    '<div class="lectures">' + lecture('Trimestre', '4e trimestre 2027') + lecture('Total à payer', '842,41 €')
    + lecture('Date limite', '31/01/2028') + '</div>'
    '<div class="grille-champs">' + champ_texte('oss-depot-date', 'Date du dépôt', '24/01/2028')
    + champ_texte('oss-depot-ref', 'Numéro de référence unique', 'FR/FR07005569900/Q4.2027', 'Le numéro que donne le portail au dépôt.') + '</div>'
    + depot('Attestation de dépôt (PDF)', 'attestation-depot-OSS-T4-2027.pdf'),
    'Noter le dépôt')
F_PAIEMENT = fenetre(
    'Noter le paiement',
    'Le paiement se fait par virement, hors de PILIQI ; il se note ici, et ne s’efface jamais.',
    '<div class="lectures">' + lecture('Trimestre', '4e trimestre 2027') + lecture('Déposée le', '24/01/2028')
    + lecture('Reste à payer', '842,41 €') + '</div>'
    '<div class="grille-champs">' + champ_texte('oss-paie-date', 'Date du paiement', '25/01/2028')
    + champ_texte('oss-paie-montant', 'Montant', '842,41') + '</div>'
    + champ_texte('oss-paie-ref', 'Référence du virement', 'FR/FR07005569900/Q4.2027',
                  'Elle cite le numéro de référence unique de la déclaration.'),
    'Noter le paiement')

# ---------------------------------------------------------------- cabinet
E311_A = '<span class="chip info s">Exportations</span></div></section>'
E311_B = '<span class="chip info s">Exportations</span><span class="chip info s">Guichet unique (OSS)</span></div></section>'
E313_ANCRE = ('<b>Taxe de séjour du 4e trimestre</b><small>Reversement à la commune (selon sa délibération)</small></span><span class="ea">'
              '<span class="chip">Planifié</span></span></li></ul></section><section class="card"><div class="ch"><h3>Mai 2028</h3>')
E313_LIGNE = ('<li><span class="edt"><b>31</b><small>janv. 2028</small></span><span class="et"><span class="dc c-g" title="SAS Maison Ferrand">0702</span> '
              '<b>Déclaration OSS du 4e trimestre 2027</b><small>Guichet unique · préparée dans PILIQI, déposée sur impots.gouv.fr et payée par virement</small>'
              '</span><span class="ea"><span class="chip">Planifié</span></span></li>')
E313_B = E313_ANCRE.replace('</li></ul></section>', '</li>' + E313_LIGNE + '</ul></section>')
CH_E313 = [
    ('html', E313_ANCRE, E313_B),
    ('ajout', 'Déclaration OSS du 4e trimestre 2027'),
    ('html', '<button class="fc on" data-a="go" data-r=\'{"v":"ech","f":"all"}\'>Toutes <span>52</span></button>',
     '<button class="fc on" data-a="go" data-r=\'{"v":"ech","f":"all"}\'>Toutes <span>53</span></button>'),
    ('html', '<button class="fc" data-a="go" data-r=\'{"v":"ech","f":"Fiscal"}\'>Fiscal <span>36</span></button>',
     '<button class="fc" data-a="go" data-r=\'{"v":"ech","f":"Fiscal"}\'>Fiscal <span>37</span></button>'),
]


def tab13_ligne(cells):
    return '<div class="tab13__ligne" role="row">' + ''.join('<div data-l="%s" role="cell">%s</div>' % c for c in cells) + '</div>'


N145_SECTION = (
    '<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Guichet unique (OSS)</h2></div>'
    '<p class="petit13">Inscrite au guichet unique depuis le 01/07/2027 : ses ventes à distance dans l’Union se déclarent chaque trimestre.</p>'
    '<div class="tab13 tab14" style="--cols:minmax(0,1fr) 110px minmax(0,1fr) minmax(0,1.3fr)" role="table"><div class="tab13__tete" role="row">'
    '<span role="columnheader">Trimestre</span><span role="columnheader">Date limite</span><span role="columnheader" class="r">TVA à payer</span>'
    '<span role="columnheader">État</span></div>'
    + tab13_ligne([('Trimestre', '4e trimestre 2027'), ('Date limite', '31/01/2028'), ('TVA à payer', '<span class="monnaie14">—</span>'),
                   ('État', '<span class="pastille pastille--info"><span class="pastille__point"></span>En cours</span>')])
    + tab13_ligne([('Trimestre', '3e trimestre 2027'), ('Date limite', '31/10/2027'), ('TVA à payer', '<span class="monnaie14">461,60 €</span>'),
                   ('État', '<span class="pastille pastille--ok"><span class="pastille__point"></span>Payée le 28/10/2027</span>')])
    + '</div><div class="tab13 tab14" style="--cols:minmax(0,1fr) 90px minmax(0,1fr) minmax(0,1fr)" role="table"><div class="tab13__tete" role="row">'
    '<span role="columnheader">3e trimestre 2027</span><span role="columnheader">Taux</span><span role="columnheader" class="r">Base HT</span>'
    '<span role="columnheader" class="r">TVA</span></div>'
    + tab13_ligne([('3e trimestre 2027', 'Allemagne'), ('Taux', '19 %'), ('Base HT', '<span class="monnaie14">860,00 €</span>'),
                   ('TVA', '<span class="monnaie14">163,40 €</span>')])
    + tab13_ligne([('3e trimestre 2027', 'Belgique'), ('Taux', '21 %'), ('Base HT', '<span class="monnaie14">1 420,00 €</span>'),
                   ('TVA', '<span class="monnaie14">298,20 €</span>')])
    + '</div><p class="petit13">PILIQI prépare la déclaration de chaque trimestre ; elle se dépose sur impots.gouv.fr et se paie par virement. '
      'Le chef de mission du dossier note son dépôt et son paiement, avec la double authentification.</p></section>')
N144_ANCRE = 'Livraison intracommunautaire, exonérée</div></div></div></section>'
CH_N145 = [
    ('html', N144_ANCRE, N144_ANCRE + N145_SECTION),
    ('ajout', 'Inscrite au guichet unique depuis le 01/07/2027 : ses ventes à distance dans l’Union se déclarent chaque trimestre.'),
    ('ajout', 'Payée le 28/10/2027'),
    ('ajout', 'Le chef de mission du dossier note son dépôt et son paiement, avec la double authentification.'),
]

# ---------------------------------------------------------------- galeries
CARTES_07 = [
    # (section, nom, titre, phrase)
    ('N7.8', 'N7.8-ventes-a-distance-noter-l-inscription', 'Ventes à distance dans l’Union · noter l’inscription au guichet unique',
     'La fenêtre « Noter l’inscription au guichet unique », au propriétaire seul : la date de la demande et la date d’effet, avec le code à 6 chiffres.'),
    ('N7.8', 'N7.8-ventes-a-distance-inscrite-au-guichet-unique', 'Ventes à distance dans l’Union · inscrite au guichet unique',
     'La société inscrite depuis le 01/04/2027 vend au taux du pays du client, même sous le seuil ; la case ne se demande plus.'),
    ('N7.8', 'N7.8-ventes-a-distance-noter-la-fin-de-l-inscription', 'Ventes à distance dans l’Union · noter la fin de l’inscription',
     'La sortie ou l’exclusion, avec sa date d’effet, premier jour d’un trimestre ; la vente à distance reprend ensuite la règle du seuil.'),
    ('N7.14', 'N7.14-creer-facture-vente-a-distance-taux-du-pays', 'Créer Facture · vente à distance au taux de la Belgique',
     'Chaque ligne propose les taux du pays du client, son taux normal choisi d’office ; le prix hors taxe de la vente en France se garde.'),
    ('N7.14', 'N7.14-creer-facture-vente-a-distance-refusee', 'Créer Facture · vente à distance refusée',
     'Seuil dépassé, société pas inscrite au guichet unique : la vente est refusée, sans montant ni autre établissement.'),
    ('N7.14', 'N7.14-fiche-facture-vente-a-distance-taux-du-pays', 'Fiche d’une facture · vente à distance au taux de la Belgique',
     'Chaque ligne garde le pays et le taux choisis ; « TVA par taux » sépare le taux de chaque pays.'),
    ('N7.15', 'N7.15-guichet-unique-oss', 'Guichet unique (OSS) · déclarations',
     'Les déclarations de chaque trimestre, avec leur date limite, leur état, la TVA à payer, leur dépôt et leur paiement.'),
    ('N7.15', 'N7.15-declaration-oss-prete', 'Déclaration du guichet unique · à déposer',
     'Les lignes par pays, type et taux, la TVA des documents et celle du portail, les corrections et le total à payer par pays.'),
    ('N7.15', 'N7.15-declaration-oss-noter-le-depot', 'Déclaration du guichet unique · noter le dépôt',
     'La date du dépôt, le numéro de référence unique et l’attestation de dépôt, avec le code à 6 chiffres.'),
    ('N7.15', 'N7.15-declaration-oss-deposee', 'Déclaration du guichet unique · déposée, reste à payer',
     'Notée déposée, la déclaration se fige ; le paiement par virement reste à noter.'),
    ('N7.15', 'N7.15-declaration-oss-noter-le-paiement', 'Déclaration du guichet unique · noter le paiement',
     'La date, le montant et la référence du virement, qui cite le numéro de la déclaration.'),
    ('N7.15', 'N7.15-declaration-oss-en-retard', 'Déclaration du guichet unique · en retard',
     'Date limite passée sans dépôt noté : en rouge, avec le rappel de la relance et des pénalités.'),
]
TITRES_SEC_07 = {
    'N7.14': 'N7.14 · Vente à distance au taux du pays du client — La création et la fiche d’une facture de vente à distance, au taux du pays du client, et le refus faute d’inscription.',
    'N7.15': 'N7.15 · Guichet unique (OSS) — Les déclarations de chaque trimestre, préparées par PILIQI, leur dépôt et leur paiement notés, et le retard.',
}
STYLE_H3 = ' style="margin:28px 0 0;font-size:16px;color:var(--texte-2)"'


def carte_galerie(nom, titre, phrase, etiquette):
    def img(m, l):
        return ('<figure><div class="cadre"><img src="%s-%s-%s.webp" alt="%s, mode %s, %s px"></div><figcaption>%s · %s px</figcaption></figure>'
                % (nom, m, l, titre, m, l, m.capitalize(), l))
    return ('<section class="ecran" id="%s"><div class="ecran__tete"><h3>%s</h3><span class="etiquette">%s</span><span class="fichier">%s</span></div>'
            '<p>%s <a href="%s.html">Ouvrir la page</a></p><div class="grille">%s%s</div><div class="grille grille--telephone">%s%s</div></section>'
            % (nom, titre, etiquette, nom, phrase, nom, img('clair', '1280'), img('sombre', '1280'), img('clair', '390'), img('sombre', '390')))


G07T = B[G07]
H3_N79 = '<h3 id="sec-N7.9"' + STYLE_H3 + '>'
H2_AJOUTS = '<h2 class="groupe">Ajouts aux écrans existants</h2>'
CARTES_N78 = ''.join(carte_galerie(n, t, p, 'Nouveau') for s, n, t, p in CARTES_07 if s == 'N7.8')
CARTES_N714 = ('<h3 id="sec-N7.14"%s>%s</h3>' % (STYLE_H3, TITRES_SEC_07['N7.14'])
               + ''.join(carte_galerie(n, t, p, 'Nouveau') for s, n, t, p in CARTES_07 if s == 'N7.14')
               + '<h3 id="sec-N7.15"%s>%s</h3>' % (STYLE_H3, TITRES_SEC_07['N7.15'])
               + ''.join(carte_galerie(n, t, p, 'Nouveau') for s, n, t, p in CARTES_07 if s == 'N7.15'))
SOMM_A = '<li><a href="#sec-N7.9">N7.9 · Ventes dans l’Union</a></li>'
SOMM_B = SOMM_A + '<li><a href="#sec-N7.14">N7.14 · Vente à distance au taux du pays du client</a></li><li><a href="#sec-N7.15">N7.15 · Guichet unique (OSS)</a></li>'
CH_G07 = [
    ('html', '<p class="chapeau">137 écrans,', '<p class="chapeau">149 écrans,'),
    ('html', '(548 images,', '(596 images,'),
    ('html', ': 75 écrans nouveaux,', ': 87 écrans nouveaux,'),
    ('texte', '137 écrans', '149 écrans'),
    ('texte', '548 images', '596 images'),
    ('texte', '75 écrans nouveaux', '87 écrans nouveaux'),
    ('html', 'l’approche, le dépassement et la lecture seule.</h3>', 'l’approche, le dépassement, la lecture seule et l’inscription au guichet unique (OSS).</h3>'),
    ('html', 'toute vente à distance est refusée jusqu’au 31/12/2027 ; la case est cochée', 'toute vente à distance est refusée jusqu’au 31/12/2027, sauf inscription au guichet unique (OSS) ; la case est cochée'),
    ('texte', 'l’approche, le dépassement et la lecture seule.', 'l’approche, le dépassement, la lecture seule et l’inscription au guichet unique (OSS).'),
    ('texte', 'toute vente à distance est refusée jusqu’au 31/12/2027 ; la case est cochée',
     'toute vente à distance est refusée jusqu’au 31/12/2027, sauf inscription au guichet unique (OSS) ; la case est cochée'),
    ('html', SOMM_A, SOMM_B),
    ('html', H3_N79, CARTES_N78 + H3_N79),
    ('html', H2_AJOUTS, CARTES_N714 + H2_AJOUTS),
]
for s, n, t, p in CARTES_07:
    CH_G07.append(('html_ajout', '<section class="ecran" id="%s">' % n))
    CH_G07.append(('html_ajout', '<img src="%s-sombre-390.webp"' % n))

G14T = B[G14]
SOMM14_A = '<li><a href="#sec-N14.4">N14.4 · TVA sur la marge, ventes dans l’Union, e-reporting</a></li>'
SOMM14_B = SOMM14_A + '<li><a href="#sec-N14.5">N14.5 · Guichet unique (OSS)</a></li>'
CARTE_N145 = ('<h3 id="sec-N14.5"%s>N14.5 · Guichet unique (OSS) — Les déclarations du guichet dans l’onglet « TVA » du dossier.</h3>' % STYLE_H3
              + carte_galerie('N14.5-guichet-unique-oss-cabinet', 'TVA · guichet unique (OSS)',
                              'Les déclarations du guichet par trimestre, et le détail par pays du dernier trimestre déclaré ; le chef de mission note '
                              'le dépôt et le paiement.', 'Nouvel écran'))
CH_G14 = [
    ('html', '<p class="chapeau">56 pages,', '<p class="chapeau">57 pages,'),
    ('html', '(224 images,', '(228 images,'),
    ('html', ', 15 écrans nouveaux.', ', 16 écrans nouveaux.'),
    ('texte', '56 pages', '57 pages'),
    ('texte', '224 images', '228 images'),
    ('texte', '15 écrans nouveaux', '16 écrans nouveaux'),
    ('html', SOMM14_A, SOMM14_B),
    ('html', '<section class="departs">', CARTE_N145 + '<section class="departs">'),
    ('html_ajout', '<section class="ecran" id="N14.5-guichet-unique-oss-cabinet">'),
    ('html_ajout', '<img src="N14.5-guichet-unique-oss-cabinet-sombre-390.webp"'),
]

# ---------------------------------------------------------------- règles citées
GU = 'guichet-unique-oss.md'

# ---------------------------------------------------------------- sections
SECTIONS = []


def section(lot, num, titre, **kw):
    d = dict(lot=lot, num=num, titre=titre)
    d.update(kw)
    SECTIONS.append(d)


def li(marque, texte):
    if marque == 'nouveau':
        return '<li><b class="marque marque--nouveau">Nouvel écran</b> · %s</li>' % texte
    if marque == 'ajout-marque':
        return '<li><b class="marque marque--ajout">Ajout</b> · %s</li>' % texte
    return '<li><b>%s</b> · %s</li>' % (marque, texte)


CONS_FEN_N78 = ('Consigne : après le `</main></div>` de la page, ajoute la fenêtre donnée ci-dessous, recopiée dans la forme de celle de '
                '`images-module-10/N10.1-noter-une-ca3-tva-due.html` (lue dans la base) ; la page reste dessous, avec les changements qui précèdent.')

# W19a-1
section('W19a', 1, 'Ventes à distance, seuil dépassé : la carte du guichet unique, « Pas inscrite »',
        pages=[(P_N78, 'claude')],
        ecran=CH_N78_PAS_INSCRITE + [
            ('consigne', 'la carte « Guichet unique (OSS) » se place entre la carte « Seuil dépassé hors de PILIQI » et la phrase grise du bas ; '
                         'sa pastille « Pas inscrite » est grise, dans la tête de la carte, après son titre.')],
        bande=[
            li('Changé', '« Toute vente à distance est refusée jusqu’au 31/12/2027. » → « …, sauf inscription de la société au guichet unique (OSS). » : '
                         'de la date d’effet de l’inscription, la vente à distance n’est plus refusée pour le seuil et se taxe au taux du pays du client ; '
                         'le cumul reste montré (%s l. 22 et l. 23 ; territoires-et-ventes-hors-de-france.md l. 71).' % GU),
            li('Ajout', 'carte « Guichet unique (OSS) », « Pas inscrite » : la société s’inscrit sur impots.gouv.fr, jamais par PILIQI ; « Noter l’inscription » '
                        'ne se montre qu’au propriétaire ; la carte est sur la page dans chacun de ses états, seuil dépassé ou non, une société pouvant '
                        's’inscrire sous le seuil (%s l. 20, l. 22 et l. 86).' % GU),
            li('Changé', '« …, que PILIQI ne dépose pas. » → « … : PILIQI prépare la déclaration de chaque trimestre, que la société dépose sur impots.gouv.fr. » ; '
                         'la limite connue « guichet unique OSS des ventes à distance » ne vaut plus, hors le régime hors Union, le régime de l’importation '
                         '(IOSS) et l’immatriculation dans un autre pays de l’Union (%s l. 17 et l. 58 ; activites-et-limites.md l. 54).' % GU),
        ])

# W19a-2
section('W19a', 2, 'Fenêtre « Noter l’inscription au guichet unique »',
        nouvelle=dict(page='images-module-07/N7.8-ventes-a-distance-noter-l-inscription.html', facon='nouveau', depart=P_N78,
                      titre='Ventes à distance dans l’Union · noter l’inscription au guichet unique',
                      compte='S. Haddad, propriétaire de SAS Mobile Express, comme la page de départ'),
        ecran=[('consigne', 'la page de départ reçoit d’abord les changements de W19a-1, recopiés tels quels.')] + CH_N78_PAS_INSCRITE + [
            ('consigne', CONS_FEN_N78[len('Consigne : '):]),
            ('html', FIN_MAIN, '</main></div>' + F_INSCRIPTION + '</div></body>'),
            ('ajout', 'Noter l’inscription au guichet unique'),
            ('ajout', 'Dès le 01/04/2027, toute vente à distance de la société se taxe au taux du pays du client, même sous le seuil, jusqu’au 31/12/2029 au moins.'),
            CH_CSS_LECTURES,
            ('consigne', 'les quatre règles CSS des lectures, recopiées de N10.1, se placent juste après la règle `.grille-champs{…}` de la page, comme le dit '
                         'le changement HTML ; aucune autre règle CSS ne manque.')],
        bande=[
            li('nouveau', 'N7.8 · fenêtre « Noter l’inscription au guichet unique », ouverte par « Noter l’inscription », au propriétaire seul : la date de la '
                          'demande et la date d’effet, avec le code à 6 chiffres ; la note porte son jeton, s’inscrit au journal d’audit de la société et au '
                          'journal des événements de chaque établissement de la métropole et de la Corse, et ne s’efface jamais (%s l. 20).' % GU),
            li('Ajout', 'la date d’effet est le premier jour du trimestre civil qui suit la demande, ou le jour de la première vente au guichet quand la demande '
                        'est faite au plus tard le 10 du mois qui suit cette vente ; toute autre date est refusée par le message de la règle (%s l. 21).' % GU),
            li('Ajout', 'l’inscription vaut renonciation à la qualité de petit vendeur à distance, pour l’année de la demande d’inscription et les deux années civiles suivantes, puis de deux ans en deux ans sauf dénonciation : de sa date d’effet, la vente '
                        'se taxe au taux du pays du client, même sous le seuil ; une note faite par erreur s’annule, avec son motif, tant qu’aucune ligne '
                        'n’a été taxée au guichet (%s l. 22 et l. 25).' % GU),
            li('Données fixes', 'vue le 08/01/2027, jour de la validation de SAS Mobile Express et de la case cochée pour 2026 : demande du 08/01/2027, '
                                'date d’effet le 01/04/2027 ; numéro de TVA FR07005569900 (donnees-fixes-des-images.md l. 111 et l. 142).'),
            li('Repris', 'la page de N7.8-ventes-a-distance-seuil-depasse, avec les changements de W19a-1, sous la fenêtre ; la forme de la fenêtre, de '
                         'N10.1-noter-une-ca3-tva-due.'),
        ])

# W19a-3
section('W19a', 3, 'Ventes à distance : la société inscrite au guichet unique',
        nouvelle=dict(page='images-module-07/N7.8-ventes-a-distance-inscrite-au-guichet-unique.html', facon='nouveau', depart=P_N78,
                      titre='Ventes à distance dans l’Union · inscrite au guichet unique',
                      compte='S. Haddad, propriétaire de SAS Mobile Express, comme la page de départ'),
        ecran=CH_N78_INSCRITE + [
            ('consigne', 'la carte « Guichet unique (OSS) » se place entre la carte « Seuil dépassé hors de PILIQI » et la phrase grise du bas ; sa pastille '
                         '« Inscrite » est verte, dans la tête de la carte ; ses quatre lectures, dans cet ordre : « Date d’effet », « Demande », « Notée », '
                         '« Numéro de TVA » ; la case reste cochée, grisée, sans geste.')],
        bande=[
            li('nouveau', 'N7.8 · la société inscrite au guichet unique depuis le 01/04/2027 : la carte « Guichet unique (OSS) » dit « Inscrite », la date '
                          'd’effet, la demande, qui l’a notée et quand, et le numéro de TVA ; « Déclarations du guichet unique » mène à la page des '
                          'déclarations (%s l. 20, l. 86 et l. 90).' % GU),
            li('Changé', 'de la date d’effet, la vente à distance n’est plus refusée pour le seuil, même dépassé l’année précédente : la phrase du refus de '
                         '2026 part ; le cumul de 2027 reste montré, sous le seuil, et la société vend quand même au taux du pays du client (%s l. 22 et l. 23).' % GU),
            li('Changé', 'la case du dépassement ne se demande plus tant que dure l’inscription ; celle cochée le 08/01/2027 reste lisible, sans geste '
                         '(%s l. 23, QW19-4 ; territoires-et-ventes-hors-de-france.md l. 71).' % GU),
            li('Ajout', '« Noter la fin de l’inscription » ne se montre qu’au propriétaire ; les autres lecteurs de la page « TVA » lisent la carte sans geste '
                        '(%s l. 28 et l. 86).' % GU),
            li('Données fixes', 'vue le 03/12/2027 : 5 345,00 € de ventes à distance en 2027, dont 2 225,00 € au 3e trimestre et 3 120,00 € depuis le '
                                '1er octobre ; inscription notée le 08/01/2027 par S. Haddad, propriétaire.'),
            li('Repris', 'la page de N7.8-ventes-a-distance-seuil-depasse ; les règles CSS des lectures, de N10.1-noter-une-ca3-tva-due.'),
        ])

# W19a-4
section('W19a', 4, 'Fenêtre « Noter la fin de l’inscription »',
        nouvelle=dict(page='images-module-07/N7.8-ventes-a-distance-noter-la-fin-de-l-inscription.html', facon='nouveau', depart=P_N78,
                      titre='Ventes à distance dans l’Union · noter la fin de l’inscription',
                      compte='S. Haddad, propriétaire de SAS Mobile Express, comme la page de départ'),
        ecran=[('consigne', 'la page de départ reçoit d’abord tous les changements de W19a-3, recopiés tels quels : la page de la société inscrite reste '
                            'dessous.')] + CH_N78_INSCRITE + [
            ('consigne', CONS_FEN_N78[len('Consigne : '):]),
            ('html', FIN_MAIN, '</main></div>' + F_FIN + '</div></body>'),
            ('ajout', 'Noter la fin de l’inscription'),
            ('ajout', 'Une sortie se demande au moins 15 jours avant la fin d’un trimestre.'),
            ('ajout', 'Dès le 01/01/2028, la vente à distance ne se fait plus dans PILIQI : l’option de l’inscription court jusqu’au 31/12/2029 au moins, puis de deux ans en deux ans sauf dénonciation. La déclaration du 4e trimestre 2027 reste due.')],
        bande=[
            li('nouveau', 'N7.8 · fenêtre « Noter la fin de l’inscription », ouverte par son bouton, au propriétaire seul : le motif, « Sortie demandée » ou '
                          '« Exclusion par l’administration », la date de la demande et la date d’effet, toujours le premier jour d’un trimestre civil, avec '
                          'le code à 6 chiffres ; la note porte son jeton et ne s’efface jamais (%s l. 20 et l. 28).' % GU),
            li('Ajout', 'après la fin, la vente à distance est refusée par « La société n’est plus inscrite au guichet unique (OSS) : cette vente à distance ne peut pas se faire '
                        'dans PILIQI. » ; l’option de l’inscription court encore, et PILIQI ne note pas sa dénonciation ; une nouvelle inscription notée lève le refus ; '
                        'la déclaration du dernier trimestre inscrit reste due (%s l. 22, l. 29 et l. 31, QW19-7).' % GU),
            li('Ajout', 'une exclusion pour manquements répétés porte en plus la date jusqu’à laquelle la société ne peut se réinscrire, deux ans après son '
                        'effet ; PILIQI refuse d’ici là toute nouvelle note d’inscription (%s l. 30).' % GU),
            li('Données fixes', 'vue le 03/12/2027 : sortie demandée sur impots.gouv.fr le 03/12/2027, plus de 15 jours avant la fin du 4e trimestre, '
                                'effet le 01/01/2028 ; inscription du 01/04/2027, option jusqu’au 31/12/2029 au moins, l’année de la demande d’inscription et les deux suivantes.'),
            li('Repris', 'la page de la société inscrite, celle de W19a-3, sous la fenêtre ; la forme de la fenêtre, de N10.1-noter-une-ca3-tva-due.'),
        ])

# W19a-5
section('W19a', 5, '« Créer Facture » : vente à distance au taux du pays du client',
        nouvelle=dict(page='images-module-07/N7.14-creer-facture-vente-a-distance-taux-du-pays.html', facon='nouveau', depart=P_F72,
                      titre='Créer Facture · vente à distance au taux de la Belgique',
                      compte='H. Perrin, responsable de l’établissement Montreuil · Croix-de-Chavaux, comme la page de départ'),
        ecran=CH_F72_TAUX + [
            ('consigne', 'les deux lignes ont la forme d’une ligne de `images-module-08/E8.3-facture-meuble.html` (lue dans la base), sans cadre « Ajout » ; '
                         'le champ « TVA % » de chaque ligne est une liste, comme le dit le HTML donné. Les champs « Pays ou territoire » (« Belgique (BE) ») '
                         'et leur cadre « Correction proposée » restent tels quels.')],
        bande=[
            li('nouveau', 'N7.14 · « Créer Facture » d’une vente à distance dans l’Union, la société inscrite au guichet unique : nature « Vente à distance '
                          'dans l’Union », biens expédiés par l’établissement à un particulier de Belgique ; chaque ligne propose les taux de la Belgique en '
                          'vigueur à la date de l’opération, son taux normal, 21 %%, choisi d’office, que l’établissement change ; la ligne garde le taux choisi '
                          '(%s l. 15, l. 35 et l. 44).' % GU),
            li('Ajout', 'le prix hors taxe de la vente en France se garde : Écouteurs Bluetooth, 39,90 € TTC en France, PU HT 33,25 €, PU TTC 40,23 € à 21 %% ; '
                        'Coque silicone iPhone 15, 19,90 € TTC en France, PU HT 16,58 €, PU TTC 20,06 € ; la ligne se calcule ensuite comme toute ligne '
                        '(%s l. 39 et l. 40, QW19-5).' % GU),
            li('Ajout', 'les taux de chaque pays viennent d’un référentiel du site, lu dans la base TEDB de la Commission européenne ; un pays sans taux en '
                        'vigueur connu à cette date refuse la vente : « Les taux de TVA de [pays] à cette date ne sont pas encore dans PILIQI : écrivez à '
                        'l’éditeur. » (%s l. 34 et l. 36, QW19-1).' % GU),
            li('Ajout', 'l’établissement ne voit que ses lignes, leur taux et leur pays, jamais un cumul, une déclaration ni l’inscription (%s l. 86).' % GU),
            li('Données fixes', 'vue le 01/12/2027 par H. Perrin, à Montreuil · Croix-de-Chavaux ; client J. Peeters, particulier, Rue de la Station 14, '
                                '4000 Liège (Belgique), inventé ; taux de la Belgique de la base TEDB, relus le 20/12/2026 : 21 %, 12 %, 6 % et 0 %.'),
            li('Repris', 'la page « Créer Facture » de F7.2-creer-facture-pays-ou-territoire, ses champs de livraison et ses boutons ; la forme d’une ligne, '
                         'de images-module-08/E8.3-facture-meuble.'),
        ])

# W19a-6
section('W19a', 6, '« Créer Facture » : vente à distance refusée faute d’inscription',
        nouvelle=dict(page='images-module-07/N7.14-creer-facture-vente-a-distance-refusee.html', facon='nouveau', depart=P_F72,
                      titre='Créer Facture · vente à distance refusée',
                      compte='H. Perrin, responsable de l’établissement Montreuil · Croix-de-Chavaux, comme la page de départ'),
        ecran=CH_F72_REFUS + [
            ('consigne', 'l’alerte rouge se place en tête du formulaire, avant la section « Facture » ; les lignes restent vides et les totaux à 0,00 €.')],
        bande=[
            li('nouveau', 'N7.14 · « Créer Facture » d’une vente à distance refusée : la société a dépassé le seuil et n’est pas inscrite au guichet unique ; '
                          'dans l’établissement, le refus ne donne ni montant ni autre établissement (%s l. 87 ; territoires-et-ventes-hors-de-france.md '
                          'l. 71 et l. 74).' % GU),
            li('Ajout', 'l’alerte se lit en tête du formulaire ; dès que l’inscription est notée, de sa date d’effet, la même vente se fait au taux du pays '
                        'du client (%s l. 23 et l. 87).' % GU),
            li('Données fixes', 'SAS Mobile Express pas inscrite au guichet unique, seuil dépassé en 2026, comme N7.8-ventes-a-distance-seuil-depasse ; '
                                'client J. Peeters, particulier de Liège (Belgique), inventé.'),
            li('Repris', 'la page « Créer Facture » de F7.2-creer-facture-pays-ou-territoire.'),
        ])

# W19a-7
section('W19a', 7, 'Fiche d’une facture de vente à distance au taux du pays du client',
        nouvelle=dict(page='images-module-07/N7.14-fiche-facture-vente-a-distance-taux-du-pays.html', facon='nouveau', depart=P_F77,
                      titre='Facture · vente à distance au taux de la Belgique',
                      compte='H. Perrin, responsable de l’établissement Montreuil · Croix-de-Chavaux, comme la page de départ'),
        ecran=CH_F77 + [
            ('consigne', 'la section « Mentions » part en entier ; « Payée », « Échéance » et « Créée par » restent tels quels.')],
        bande=[
            li('nouveau', 'N7.14 · fiche d’une facture de vente à distance dans l’Union, au taux de la Belgique : chaque ligne garde le pays et le taux choisis, '
                          'jamais recalculés ; « TVA par taux » sépare le taux de chaque pays (%s l. 35 et l. 39).' % GU),
            li('Ajout', 'la facture suit les règles françaises, sans mention propre au guichet : la section « Mentions » de l’export part ; le pays s’imprime '
                        'avec l’adresse du client (%s l. 46).' % GU),
            li('Ajout', 'la ligne entre dans la déclaration du trimestre où sa TVA devient exigible, à la livraison du bien ou à l’acompte reçu avant ; un '
                        'avoir garde le pays et le taux de la ligne qu’il corrige (%s l. 49 et l. 53).' % GU),
            li('Données fixes', 'FAC-MTR-2027-000402 du 01/12/2027 à 15:12, l’une des factures 000400 à 000407 que la série ne montrait pas '
                                '(donnees-fixes-des-images.md l. 124), payée ; J. Peeters, particulier de Liège (Belgique), inventé ; Écouteurs Bluetooth '
                                '(ECO-BT) et Coque silicone iPhone 15 (COQ-IP15), aux prix de Montreuil, 39,90 € et 19,90 € TTC en France.'),
            li('Repris', 'la fiche de la facture de F7.7-fiche-facture-nature-de-l-operation.'),
        ])

# W19a-8
section('W19a', 8, 'Page TVA de la société : le lien vers le guichet unique',
        nouvelle=dict(page='images-module-1d/images-module-07-E7.9-tva-de-la-societe-guichet-unique.html', facon='ajout-a-part', depart=P_E79,
                      titre='TVA de la société · guichet unique (OSS)',
                      compte='S. Haddad, propriétaire de SAS Mobile Express, comme la page de départ'),
        ecran=CH_E79 + [
            ('consigne', 'seul le cadre « Ajout » de la carte « Ventes dans l’Union » change : une phrase de plus, puis le lien « Guichet unique (OSS) » '
                         'après les deux autres ; le reste de la page ne change pas.')],
        bande=[
            li('ajout-marque', '<b>E7.9</b> · la page TVA de la société mène aussi à la page « Guichet unique (OSS) », là où la formule a la page « TVA » ; '
                               'elle se trouve aussi depuis « Ventes à distance dans l’Union » (%s l. 90, QW19-2).' % GU),
            li('Ajout', 'la phrase dit l’inscription de la société ; la page du guichet et ses déclarations ont les lecteurs de la page « TVA » (%s l. 58 '
                        'et l. 86).' % GU),
            li('Ajout', 'sur la CA3, la base des ventes à distance du guichet va en ligne E3, celle des services du guichet en ligne E2, les avoirs des unes et '
                        'des autres en ligne F8, sans TVA ; la TVA des achats se déduit toujours sur la CA3, jamais au guichet (%s l. 83 et l. 95).' % GU),
            li('Repris', 'la page TVA de la société de images-module-07-E7.9-tva-de-la-societe-ventes-dans-l-union, avec les corrections que dit sa bande.'),
        ])

# W19b
CONS_N79 = ('le menu, l’en-tête et la forme de la page de départ restent ; le titre, le sous-titre et le corps changent comme le disent les '
            'changements HTML, recopiés tels quels.')
section('W19b', 1, 'Page « Guichet unique (OSS) » : les déclarations par trimestre',
        nouvelle=dict(page='images-module-07/N7.15-guichet-unique-oss.html', facon='nouveau', depart=P_N79,
                      titre='Guichet unique (OSS)', compte='S. Haddad, propriétaire de SAS Mobile Express, comme la page de départ'),
        ecran=CH_LISTE + [('consigne', CONS_N79 + ' Les deux boutons « Télécharger » de la page de départ partent : ils sont dans chaque déclaration.')],
        bande=[
            li('nouveau', 'N7.15 · page « Guichet unique (OSS) » de l’espace de la société : l’inscription et ses déclarations, une par trimestre civil '
                          'd’inscription, avec la date limite, l’état, la TVA à payer, la date du dépôt et celle du paiement notés ; chaque ligne ouvre sa '
                          'déclaration (%s l. 58, l. 59 et l. 70).' % GU),
            li('Ajout', 'états : « En cours » pour le trimestre pas fini, « À déposer », « Déposée · reste à payer », « Payée », « Néant · déposée » pour un '
                        'trimestre sans ligne ni correction, « En retard » ; PILIQI ne transmet ni ne paie rien (%s l. 63, l. 70 et l. 71).' % GU),
            li('Ajout', 'la page a les lecteurs de la page « TVA » ; elle se trouve depuis « Ventes à distance dans l’Union » et, là où la formule l’a, depuis '
                        'la page « TVA » ; une société suspendue, résiliée ou révoquée n’en prépare plus et garde les anciennes lisibles (%s l. 86, l. 90 '
                        'et l. 92).' % GU),
            li('Données fixes', 'vue le 03/12/2027 ; SAS Mobile Express inscrite depuis le 01/04/2027 ; 2e trimestre 2027 néant, déposée le 27/07/2027 ; '
                                '3e trimestre 2027 : 446,25 € déposés et payés le 27/10/2027.'),
            li('Repris', 'l’en-tête, le menu et la forme de la liste de N7.9-ventes-dans-l-union.'),
        ])

BANDE_DECL_COMMUNE = [
    li('Ajout', 'lignes : une par pays, type et taux, avec la base hors taxe, la TVA enregistrée des documents et la TVA du portail, base × taux '
                'arrondie au centime, côte à côte, avec la phrase qui dit pourquoi ; avoirs du trimestre sur des lignes du même trimestre déduits ; lues dans les tables de totaux '
                '(%s l. 60).' % GU),
    li('Ajout', 'corrections : une par trimestre corrigé et par pays, du montant de TVA, sans taux, dans les trois ans qui suivent la date limite du '
                'trimestre corrigé ; totaux par pays, jamais compensés entre pays, le total à payer jamais négatif (%s l. 54, l. 55, l. 61 et l. 62).' % GU),
    li('Ajout', '« Télécharger (CSV) » et « Télécharger (XLSX) » donnent les lignes, les corrections et les totaux, à recopier sur le portail ; le '
                'registre du trimestre se télécharge à part (%s l. 64 et l. 78).' % GU),
]
DONNEES_T4 = ('4e trimestre 2027 de SAS Mobile Express : Allemagne 19 %, base 1 862,40 €, TVA des documents 353,85 €, du portail 353,86 € ; '
              'Belgique 21 %, 1 245,00 €, 261,45 € ; Espagne 21 %, 540,00 €, 113,40 € ; Italie 22 %, 410,00 €, 90,20 € ; Luxembourg 17 %, 200,00 €, '
              '34,00 € ; correction du 3e trimestre 2027 pour la Belgique, ' + M + ' 10,50 € (avoir) ; total à payer 842,41 €')

section('W19b', 2, 'Déclaration du guichet unique à déposer',
        nouvelle=dict(page='images-module-07/N7.15-declaration-oss-prete.html', facon='nouveau', depart=P_N79,
                      titre='Déclaration du guichet unique · à déposer', compte='S. Haddad, propriétaire de SAS Mobile Express, comme la page de départ'),
        ecran=ch_declaration('prete') + [('consigne', CONS_N79 + ' « Noter le dépôt » est le premier bouton de la rangée des boutons du bas.')],
        bande=[
            li('nouveau', 'N7.15 · déclaration du guichet unique du 4e trimestre 2027, « À déposer » : PILIQI la prépare et ne la transmet jamais ; la '
                          'société la dépose sur impots.gouv.fr, puis note son dépôt ; date limite le dernier jour du mois qui suit le trimestre (%s l. 58 et '
                          'l. 59).' % GU),
        ] + BANDE_DECL_COMMUNE + [
            li('Ajout', 'avant son dépôt noté, la déclaration se relit à chaque ouverture ; la page rappelle la relance du 10e jour, les pénalités des pays et '
                        'l’exclusion possible après trois rappels de suite restés sans dépôt ou sans paiement complet (%s l. 65 et l. 75).' % GU),
            li('Données fixes', 'vue le 10/01/2028, après la fin du trimestre ; ' + DONNEES_T4 + '.'),
            li('Repris', 'l’en-tête, le menu, la forme des listes et les boutons « Télécharger » de N7.9-ventes-dans-l-union.'),
        ])

section('W19b', 3, 'Fenêtre « Noter le dépôt »',
        nouvelle=dict(page='images-module-07/N7.15-declaration-oss-noter-le-depot.html', facon='nouveau', depart=P_N79,
                      titre='Déclaration du guichet unique · noter le dépôt', compte='S. Haddad, propriétaire de SAS Mobile Express, comme la page de départ'),
        ecran=[('consigne', 'la page de départ reçoit d’abord tous les changements de W19b-2, recopiés tels quels : la déclaration à déposer reste dessous.')]
        + ch_declaration('prete') + [
            ('consigne', 'après le `</main></div>` de la page, ajoute la fenêtre donnée ci-dessous, dans la forme de celle de '
                         '`images-module-10/N10.1-noter-une-ca3-tva-due.html` (lue dans la base).'),
            ('html', FIN_MAIN, '</main></div>' + F_DEPOT + '</div></body>'),
            ('ajout', 'Le numéro que donne le portail au dépôt.'),
            ('ajout', 'Attestation de dépôt (PDF)')],
        bande=[
            li('nouveau', 'N7.15 · fenêtre « Noter le dépôt » de la déclaration du guichet unique : la date du dépôt, le numéro de référence unique et '
                          'l’attestation de dépôt (PDF) en pièce jointe, avec le code à 6 chiffres ; les montants se figent avec le dépôt (%s l. 65 et '
                          'l. 68).' % GU),
            li('Ajout', 'notent le dépôt le propriétaire, l’expert-comptable déclaré qui voit la TVA de la société et, dans le dossier de son client, le chef de '
                        'mission d’un cabinet lié qui la voit ; la note porte son jeton, s’inscrit au journal d’audit de la société et ne s’efface jamais ; '
                        'une erreur se corrige par une nouvelle note du même trimestre, avec un motif, la dernière valant (%s l. 69, QW19-6).' % GU),
            li('Données fixes', 'vue le 24/01/2028 ; numéro de référence unique FR/FR07005569900/Q4.2027 et nom du fichier de l’attestation inventés.'),
            li('Repris', 'la déclaration de W19b-2, sous la fenêtre ; la forme de la fenêtre, de N10.1-noter-une-ca3-tva-due.'),
        ])

section('W19b', 4, 'Déclaration du guichet unique déposée, reste à payer',
        nouvelle=dict(page='images-module-07/N7.15-declaration-oss-deposee.html', facon='nouveau', depart=P_N79,
                      titre='Déclaration du guichet unique · déposée, reste à payer',
                      compte='S. Haddad, propriétaire de SAS Mobile Express, comme la page de départ'),
        ecran=ch_declaration('deposee') + [('consigne', CONS_N79 + ' « Noter le paiement » est le premier bouton de la rangée des boutons du bas.')],
        bande=[
            li('nouveau', 'N7.15 · déclaration du 4e trimestre 2027 notée déposée : « Déposée · reste à payer 842,41 € », la date du dépôt, le numéro de '
                          'référence unique, qui l’a notée et l’attestation de dépôt ; ses lignes et ses totaux sont figés (%s l. 65, l. 68 et l. 70).' % GU),
            li('Ajout', 'le paiement se fait par virement, hors de PILIQI, avec pour référence le numéro de la déclaration ; « Noter le paiement » ouvre sa note ; '
                        'PILIQI ne paie rien, ne lit aucun compte et ne calcule ni pénalité ni intérêt (%s l. 68 et l. 71).' % GU),
        ] + BANDE_DECL_COMMUNE + [
            li('Données fixes', 'vue le 24/01/2028 ; ' + DONNEES_T4 + ' ; dépôt noté le 24/01/2028 par S. Haddad.'),
            li('Repris', 'l’en-tête, le menu, la forme des listes et les boutons « Télécharger » de N7.9-ventes-dans-l-union ; les règles CSS des lectures, '
                         'de N10.1-noter-une-ca3-tva-due.'),
        ])

section('W19b', 5, 'Fenêtre « Noter le paiement »',
        nouvelle=dict(page='images-module-07/N7.15-declaration-oss-noter-le-paiement.html', facon='nouveau', depart=P_N79,
                      titre='Déclaration du guichet unique · noter le paiement',
                      compte='S. Haddad, propriétaire de SAS Mobile Express, comme la page de départ'),
        ecran=[('consigne', 'la page de départ reçoit d’abord tous les changements de W19b-4, recopiés tels quels : la déclaration déposée reste dessous.')]
        + ch_declaration('deposee') + [
            ('consigne', 'après le `</main></div>` de la page, ajoute la fenêtre donnée ci-dessous, dans la forme de celle de '
                         '`images-module-10/N10.1-noter-une-ca3-tva-due.html` (lue dans la base).'),
            ('html', FIN_MAIN, '</main></div>' + F_PAIEMENT + '</div></body>'),
            ('ajout', 'Référence du virement'),
            ('ajout', 'Elle cite le numéro de référence unique de la déclaration.')],
        bande=[
            li('nouveau', 'N7.15 · fenêtre « Noter le paiement » : sa date, son montant et la référence de son virement, qui cite le numéro de référence '
                          'unique, avec le code à 6 chiffres ; un paiement partiel laisse « reste à payer » ; la note porte son jeton et ne s’efface jamais '
                          '(%s l. 68, l. 69 et l. 70).' % GU),
            li('Ajout', 'la TVA du guichet, créditée au compte 44575 « TVA due au guichet unique (OSS) », se solde contre la banque au paiement noté ; l’écart '
                        'entre la TVA des documents et celle du portail va en 658 ou en 758, dans l’écriture de la déclaration (%s l. 82, QW19-3).' % GU),
            li('Données fixes', 'vue le 25/01/2028 ; virement de 842,41 € du 25/01/2028.'),
            li('Repris', 'la déclaration de W19b-4, sous la fenêtre ; la forme de la fenêtre, de N10.1-noter-une-ca3-tva-due.'),
        ])

section('W19b', 6, 'Déclaration du guichet unique en retard',
        nouvelle=dict(page='images-module-07/N7.15-declaration-oss-en-retard.html', facon='nouveau', depart=P_N79,
                      titre='Déclaration du guichet unique · en retard', compte='S. Haddad, propriétaire de SAS Mobile Express, comme la page de départ'),
        ecran=ch_declaration('retard') + [('consigne', CONS_N79 + ' L’alerte rouge se place sous la ligne de l’état.')],
        bande=[
            li('nouveau', 'N7.15 · déclaration du 4e trimestre 2027 « En retard », date limite passée sans dépôt noté : l’alerte rouge dit le texte de la '
                          'ligne de l’« À faire » de l’espace de la société, qui le dit dès le lendemain de la date limite à qui voit la TVA de la société, '
                          'de même pour un reste à payer (%s l. 70 et l. 74).' % GU),
            li('Ajout', 'la page rappelle la relance du 10e jour, les pénalités des pays des clients et l’exclusion possible après trois rappels '
                        'de suite restés sans dépôt ou sans paiement complet (%s l. 75).' % GU),
        ] + BANDE_DECL_COMMUNE + [
            li('Données fixes', 'vue le 03/02/2028 ; ' + DONNEES_T4 + ' ; aucun dépôt noté.'),
            li('Repris', 'l’en-tête, le menu, la forme des listes et les boutons « Télécharger » de N7.9-ventes-dans-l-union.'),
        ])

section('W19b', 7, 'Galerie de la partie 7', galerie=G07,
        ecran=CH_G07 + [
            ('consigne', 'les trois cartes nouvelles de N7.8 vont après la carte `N7.8-ventes-a-distance-lecture`, avant le titre de N7.9 ; les sections '
                         'N7.14 et N7.15 et leurs neuf cartes vont après la carte `N7.9-ventes-dans-l-union-aucune-vente`, avant « Ajouts aux écrans '
                         'existants », comme le disent les changements HTML ; la page à part nouvelle de W19a-8 n’a pas de carte (les pages à part se '
                         'listent dans le LISEZMOI) ; aucune autre galerie ne change.')],
        bande=[])

# W19c
section('W19c', 1, 'Fiche du dossier 0702 : la pastille « Guichet unique (OSS) » revient',
        pages=[(P_E311, 'cabinet')],
        ecran=[('html', E311_A, E311_B)],
        bande=[
            li('Changé', 'la pastille « Guichet unique (OSS) » revient dans les réglages fiscaux de 0702 : PILIQI tient le guichet unique, déclaration '
                         'préparée dans PILIQI et déposée sur impots.gouv.fr ; la ligne « Retiré » d’avant (QM47) ne vaut plus ; la mission « Déclarations '
                         'OSS trimestrielles » reste (%s l. 58 et l. 88).' % GU),
            li('Ajout', 'le cabinet lié qui voit la TVA de la société lit la déclaration du guichet dans l’onglet « TVA » du dossier, et ses échéances '
                        'dans celles du dossier ; dans le dossier, son chef de mission note le dépôt et le paiement (%s l. 69 et l. 88, QW19-6).' % GU),
        ])
section('W19c', 2, 'Échéancier : la déclaration OSS du 4e trimestre de 0702 revient',
        pages=[(P_E313, 'cabinet')],
        ecran=CH_E313 + [('consigne', 'la rangée nouvelle va après celle de la taxe de séjour de 0512 du 31 janvier, dernière de « Janvier 2028 ».')],
        bande=[
            li('Changé', 'l’échéance du 31/01/2028 de 0702, « Déclaration OSS du 4e trimestre 2027 », revient, sans montant : PILIQI prépare la déclaration '
                         'du guichet, que le cabinet dépose sur impots.gouv.fr ; la ligne « Retiré » d’avant (QM47) ne vaut plus ; « Toutes 52 » → '
                         '« Toutes 53 », « Fiscal 36 » → « Fiscal 37 » (%s l. 58, l. 59 et l. 88).' % GU),
            li('Ajout', 'la date limite est le dernier jour du mois qui suit le trimestre, lue au calendrier fiscal de l’année (%s l. 59).' % GU),
        ])
section('W19c', 3, 'Onglet « TVA » du dossier : le guichet unique',
        nouvelle=dict(page='images-module-14/N14.5-guichet-unique-oss-cabinet.html', facon='nouveau', depart=P_N144,
                      titre='TVA · guichet unique (OSS)',
                      compte='Inès B., collaboratrice comptable du cabinet, dans le dossier 0633, comme la page de départ'),
        ecran=CH_N145 + [('consigne', 'la carte « Guichet unique (OSS) » se place entre la carte « Ventes dans l’Union européenne » et la carte '
                                      '« E-reporting du mois » ; ces deux cartes ne changent pas.')],
        bande=[
            li('nouveau', 'N14.5 · onglet « TVA » du dossier 0633, vu par Inès B., collaboratrice comptable : la société, inscrite au guichet unique, a ses '
                          'déclarations par trimestre, avec la date limite, la TVA à payer et l’état, et le détail par pays du dernier trimestre déclaré '
                          '(%s l. 60, l. 70 et l. 88).' % GU),
            li('Ajout', 'le dépôt et le paiement se notent par le chef de mission d’un cabinet lié qui voit la TVA de la société, dans le dossier, avec la '
                        'double authentification ; une collaboratrice les lit sans geste (%s l. 69, QW19-6).' % GU),
            li('Données fixes', '0633 SAS Lebrun Mobile inscrite au guichet unique depuis le 01/07/2027 ; 3e trimestre 2027 : Allemagne 19 %, base 860,00 €, '
                                'TVA 163,40 € ; Belgique 21 %, base 1 420,00 €, TVA 298,20 € ; 461,60 € payés le 28/10/2027 ; 4e trimestre en cours au '
                                '03/12/2027.'),
            li('Repris', 'l’en-tête du dossier, les onglets, les deux cartes et leur forme de N14.4-ventes-dans-l-union-et-e-reporting-cabinet.'),
        ])
section('W19c', 4, 'Galerie de la partie 14', galerie=G14,
        ecran=CH_G14 + [('consigne', 'la section N14.5 et sa carte vont après la dernière carte de N14.4, avant « Images « Tel qu’il est » » ; aucune autre '
                                     'galerie ne change.')],
        bande=[])


# ---------------------------------------------------------------- vérification
def appliquer(t, chs):
    pb = []
    for c in chs:
        if c[0] == 'html':
            n = hors_bande(t).count(c[1])
            if n != 1:
                pb.append('HTML d’avant trouvé %d fois : %s' % (n, c[1][:120]))
            if n:
                i = hors_bande_index(t, c[1])
                t = t[:i] + c[2] + t[i + len(c[1]):]
        elif c[0] == 'html_retire':
            n = hors_bande(t).count(c[1])
            if n != 1:
                pb.append('HTML retiré trouvé %d fois : %s' % (n, c[1][:120]))
            if n:
                i = hors_bande_index(t, c[1])
                t = t[:i] + t[i + len(c[1]):]
    return t, pb


def hors_bande_index(t, x):
    m = BANDE_RE.search(t)
    d, f = (m.start(), m.end()) if m else (-1, -1)
    i = t.find(x)
    while i >= 0 and d <= i < f:
        i = t.find(x, i + 1)
    return i


def verifier(t0, t1, chs):
    pb = []
    v0, v1, h1 = visible(t0), visible(t1), hors_bande(t1)
    for c in chs:
        k = c[0]
        if k == 'html' and (c[1] in h1 and c[1] not in c[2]):
            pb.append('HTML d’avant encore là : ' + c[1][:100])
        if k == 'html' and c[2] not in h1:
            pb.append('HTML nouveau absent : ' + c[2][:100])
        if k == 'html_ajout' and c[1] not in h1:
            pb.append('HTML ajout absent : ' + c[1][:100])
        if k == 'html_retire' and c[1] in h1:
            pb.append('HTML retiré encore là : ' + c[1][:100])
        if k == 'texte':
            if norm(c[1]) not in v0:
                pb.append('texte d’avant absent de la base : ' + c[1])
            if norm(c[1]) in v1:
                pb.append('texte d’avant encore là : ' + c[1])
            if norm(c[2]) not in v1:
                pb.append('texte nouveau absent : ' + c[2])
        if k == 'retire':
            for x in c[1]:
                if norm(x) not in v0:
                    pb.append('texte retiré absent de la base : ' + x)
                if norm(x) in v1:
                    pb.append('texte retiré encore là : ' + x)
        if k == 'ajout' and norm(c[1]) not in v1:
            pb.append('texte ajouté absent : ' + c[1])
    return pb


def classes_manquantes(t1, chs):
    css = ' '.join(re.findall(r'<style[^>]*>(.*?)</style>', t1, re.S))
    vues = set()
    for c in chs:
        for s in ([c[2]] if c[0] == 'html' else [c[1]] if c[0] == 'html_ajout' else []):
            for m in re.finditer(r'class="([^"]*)"', s):
                for k in m.group(1).split():
                    vues.add(k)
    return sorted(k for k in vues if not re.search(r'\.' + re.escape(k) + r'(?![\w-])', css))


def main():
    tous = []
    rapport = {}
    for s in SECTIONS:
        nom = '%s-%d' % (s['lot'], s['num'])
        chs = [c for c in s['ecran'] if c[0] != 'consigne']
        if 'nouvelle' in s:
            cibles = [(s['nouvelle']['page'], s['nouvelle']['depart'])]
        elif 'galerie' in s:
            cibles = [(s['galerie'], s['galerie'])]
        else:
            cibles = [(p, p) for p, f in s['pages']]
        for page, dep in cibles:
            t0 = B.get(dep) or base(dep)
            t1, pb = appliquer(t0, chs)
            pb += verifier(t0, t1, chs)
            manq = classes_manquantes(t1, chs) if 'galerie' not in s else []
            rapport[nom] = {'page': page, 'problemes': pb, 'classes_sans_css': manq}
            tous += pb
            print(nom, page, '·', len(pb), 'problème(s)', '· classes sans CSS :', manq)
            for p in pb:
                print('   ', p)
    json.dump(rapport, open(W19 + 'outils/verif-consignes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    ecrire()
    return 1 if tous else 0


# ---------------------------------------------------------------- écriture
def fmt(c):
    k = c[0]
    if k == 'html':
        return 'HTML : `%s` → `%s`' % (c[1], c[2])
    if k == 'html_ajout':
        return 'HTML ajout : `%s`' % c[1]
    if k == 'html_retire':
        return 'HTML retiré : `%s`' % c[1]
    if k == 'retire':
        return 'Retiré : « %s »' % ' » ; « '.join(c[1])
    if k == 'ajout':
        return 'Ajout : « %s »' % c[1]
    if k == 'texte':
        return '« %s » → « %s »' % (c[1], c[2])
    return 'Consigne : ' + c[1]


def ecrire():
    entete = open(W19 + 'outils/consignes-entete.md', encoding='utf-8').read()
    lots = open(W19 + 'outils/consignes-lots.json', encoding='utf-8').read()
    lots = json.loads(lots)
    out = [entete.rstrip('\n'), '']
    for lot in ('W19a', 'W19b', 'W19c'):
        L = lots[lot]
        out.append('## Lot %s · %s' % (lot, L['titre']))
        out.append('')
        for p in L['intro']:
            out.append(p)
            out.append('')
        for s in [x for x in SECTIONS if x['lot'] == lot]:
            out.append('### %s-%d · %s' % (lot, s['num'], s['titre']))
            out.append('')
            if 'pages' in s:
                out.append('- Pages :')
                for p, f in s['pages']:
                    out.append('  - `%s` (%s)' % (p, f))
            if 'nouvelle' in s:
                n = s['nouvelle']
                out.append('- Page nouvelle : `%s`' % n['page'])
                out.append('- Façon : %s' % n['facon'])
                out.append('- Départ : `%s`' % n['depart'])
                out.append('- Titre : « %s »' % n['titre'])
                out.append('- Compte : %s' % n['compte'])
            if 'galerie' in s:
                out.append('- Galerie : `%s`' % s['galerie'])
            out.append('- Écran :')
            for c in s['ecran']:
                out.append('  - ' + fmt(c))
            if s['bande']:
                if 'nouvelle' in s:
                    out.append('- Bande, dans cet ordre, après avoir vidé la liste de la page de départ :')
                else:
                    out.append('- Bande, à la fin de la bande de la page, dans cet ordre :')
                for i, b in enumerate(s['bande'], 1):
                    out.append('  %d. `%s`' % (i, b))
            out.append('')
        out.append('- Captures, depuis EC, 12 noms au plus par appel :')
        for c in L['captures']:
            out.append('  - ' + c)
        out.append('')
    out.append('---')
    out.append('')
    out.append(open(W19 + 'outils/consignes-appelant.md', encoding='utf-8').read().rstrip('\n'))
    out.append('')
    texte = '\n'.join(out)
    if '`' in ''.join(x for s in SECTIONS for c in s['ecran'] if c[0] != 'consigne' for x in c[1:] if isinstance(x, str)):
        print('ATTENTION : accent grave dans un HTML donné')
    open(W19 + 'consignes-w19.md', 'w', encoding='utf-8').write(texte)
    print('écrit : consignes-w19.md,', len(texte), 'caractères')


if __name__ == '__main__':
    sys.exit(main())
