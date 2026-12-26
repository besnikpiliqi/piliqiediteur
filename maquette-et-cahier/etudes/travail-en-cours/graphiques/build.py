"""Écrit les quatre pages des graphiques à partir de la page E11.1 acceptée.

Lancement : cd R && python3 -I graphiques/build.py
Tous les montants sont en centimes entiers ; totaux, écarts et moyennes sont calculés ici.
"""
import re

SRC = 'maquette/maquette-et-cahier/en-cours/images-module-1d/images-module-11-E11.1-tableau-de-bord-graphiques.html'
OUT = 'graphiques/images-module-11-E11.1-graphiques-'

# ---------- données ----------
def cts(txt):
    return [int(x.replace(',', '').replace('_', '')) for x in txt.split()]

MOIS = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre']
COURT = ['Janv.', 'Févr.', 'Mars', 'Avr.', 'Mai', 'Juin', 'Juil.', 'Août', 'Sept.', 'Oct.', 'Nov.', 'Déc.']

V = {
    2024: cts('0,00 0,00 21_480,30 24_912,65 26_377,10 25_804,45 28_119,90 24_660,20 27_933,75 28_470,05 26_915,40 35_206,80'),
    2025: cts('29_114,60 27_380,95 30_742,20 29_865,10 32_190,75 31_508,40 33_927,65 27_015,30 34_286,90 33_774,15 31_902,55 41_338,20'),
    2026: cts('33_210,40 30_954,15 37_102,60 33_480,25 39_905,10 35_612,80 37_240,35 0,00 42_318,90 42_115,60 38_204,75 46_870,30'),
    2027: cts('35_024,96 33_288,78 35_849,90 35_942,51 38_735,77 38_655,19 41_460,80 37_929,90 46_107,72 40_648,52 43_087,43 4_641,80'),
}
DEC26_AU_3 = cts('4_905,20')[0]
ACHATS = {
    2026: cts('19_604,10 18_270,55 21_480,90 19_915,35 22_804,60 20_990,15 21_366,80 0,00 27_418,25 24_105,70 25_880,40 24_312,95'),
    2027: cts('20_418,35 19_002,60 20_874,15 21_305,80 22_190,45 22_964,70 23_815,20 22_408,65 27_932,10 23_561,85 26_704,30 2_118,40'),
}
ACHATS_DEC26_AU_3 = cts('2_287,60')[0]

M27 = V[2027]
TOTAL27 = sum(M27)
assert TOTAL27 == cts('431_373,28')[0]
# Mêmes mois un an plus tôt, décembre arrêté au même jour.
MEME26 = V[2026][:11] + [DEC26_AU_3]

VENDEURS = [('R. Diallo', cts('197_338,46')[0]), ('H. Perrin', cts('168_904,12')[0])]
VENDEURS.append(('S. Haddad', TOTAL27 - sum(v for _, v in VENDEURS)))
assert sum(v for _, v in VENDEURS) == TOTAL27 and VENDEURS[-1][1] > 0
VENDEURS.sort(key=lambda x: -x[1])

def arrondi(n, d):
    """n / d arrondi à l'entier le plus proche, la moitié loin de zéro."""
    q = (abs(n) * 2 + d) // (2 * d)
    return q if n >= 0 else -q

# Novembre 2027 jour par jour : le 1er est un lundi ; les 29 et 30 complètent la semaine en cours.
FIN = cts('1_394,58 1_548,65')
assert sum(FIN) == cts('2_943,23')[0]
POIDS = [62, 96, 101, 94, 118, 171, 58,  97, 92, 108, 74, 121, 176, 61,  95, 89, 104, 99, 126, 183, 55,  101, 93, 112, 107, 168, 224, 66]
reste = M27[10] - sum(FIN)
JOURS = [reste * p // sum(POIDS) + ((i * 37) % 29 - 14) * 13 for i, p in enumerate(POIDS)]
JOURS[-1] += reste - sum(JOURS)
JOURS += FIN
assert len(JOURS) == 30 and sum(JOURS) == M27[10] and min(JOURS) > 0

# ---------- écriture des nombres ----------
FINE, INSEC = '\u202f', '\u00a0'

def milliers(n):
    return f'{n:,}'.replace(',', FINE)

def eur(c):
    signe = '−' if c < 0 else ''
    return f'{signe}{milliers(abs(c) // 100)},{abs(c) % 100:02d}{INSEC}€'

def keur(c):
    d = arrondi(c, 10000)
    return f'{milliers(d // 10)},{d % 10}{INSEC}k€'

def signe(n):
    return f'+{n}' if n > 0 else (f'−{-n}' if n < 0 else '0')

def pct(a, b):
    return None if b == 0 else arrondi((a - b) * 100, b)

def pct_txt(a, b):
    p = pct(a, b)
    return '–' if p is None else signe(p) + INSEC + '%'

# ---------- morceaux de graphique ----------
def x(v):
    return f'{v:.3f}%'

def lignes_de_fond(bas, haut, pas, fmt):
    r = ''
    v = bas
    while v <= haut:
        zero = ' gx-zero' if v == 0 and bas < 0 else ''
        r += f'<div class="gl{zero}" style="bottom:{x((v - bas) * 100 / (haut - bas))}"><span>{fmt(v)}</span></div>'
        v += pas
    return r

def euros_axe(v):
    return f'{milliers(v // 100)}{INSEC}€'

def etiquette_x(gauche, long, court=None, cls=''):
    court = long if court is None else court
    return (f'<span class="gx-x{cls}" style="left:{x(gauche)}"><span class="lg">{long}</span>'
            f'<span class="sh" aria-hidden="true">{court}</span></span>')

def valeur(gauche, bas, texte, cls=''):
    return f'<span class="gx-v{cls}" style="left:{x(gauche)};bottom:{x(bas)}">{texte}</span>'

def graphe(nom, fond, svg, html, cls=''):
    motif = (f'<defs><pattern id="h-{nom}" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(135)">'
             '<rect width="8" height="8" class="gx-h2"/><rect width="4" height="8" class="gx-h1"/></pattern></defs>')
    return (f'<div class="chart db-chart gx{cls}"><div class="plot" role="group" aria-label="{nom_long(nom)}">{fond}'
            f'<svg width="100%" height="100%" aria-hidden="true">{motif}{svg}</svg>{html}</div></div>')

NOMS = {}

def nom_long(nom):
    return NOMS[nom]

def barre(gauche, large, bas, haut, classe, titre, remplissage=None):
    """Barre aux seuls angles extérieurs arrondis : un rectangle arrondi et un carré au pied."""
    h = haut - bas
    if h <= 0:
        return ''
    f = f' style="fill:{remplissage}"' if remplissage else ''
    # La forme dépasse au pied du cadre qui la coupe : seuls les angles du sommet restent arrondis.
    return (f'<svg x="{x(gauche)}" y="{x(100 - haut)}" width="{x(large)}" height="{x(h)}"><title>{titre}</title>'
            f'<rect class="{classe}"{f} width="100%" height="300%" rx="4"/></svg>')

def trait(p, q, classe):
    return f'<line class="{classe}" x1="{x(p[0])}" y1="{x(100 - p[1])}" x2="{x(q[0])}" y2="{x(100 - q[1])}"/>'

def point(p, classe, titre):
    return f'<circle class="{classe}" cx="{x(p[0])}" cy="{x(100 - p[1])}" r="4.5"><title>{titre}</title></circle>'

# ---------- morceaux de carte ----------
def icone(d):
    return ('<svg aria-hidden="true" class="i" fill="none" height="18" width="18" stroke="currentColor" stroke-linecap="round" '
            f'stroke-linejoin="round" stroke-width="1.5" viewBox="0 0 24 24"><path d="{d}"/></svg>')

MONTER = 'm4.5 15.75 7.5-7.5 7.5 7.5'
DESCENDRE = 'm19.5 8.25-7.5 7.5-7.5-7.5'
CROIX = 'M6 18 18 6M6 6l12 12'

def bouton(nom, d):
    return f'<button aria-label="{nom}" title="{nom}" class="ib" type="button">{icone(d)}</button>'

def carte(titre, type_, rang, gris, corps, menu='', periode=True):
    """rang : 0 pour la première carte (Descendre), 1 pour la dernière (Monter)."""
    types = ('Barres', 'Lignes', 'Écart en % sur un an') if periode else ('Barres',)
    choix = ''.join(f'<option{" selected" if t == type_ else ""}>{t}</option>' for t in types)
    acts = (f'<span class="gx-type"><span class="fi-in db-sel{" gx-actif" if menu else ""}"><select aria-label="Type du graphique">{choix}</select></span>{menu}</span>'
            + (bouton('Monter', MONTER) if rang else bouton('Descendre', DESCENDRE)) + bouton('Retirer', CROIX))
    return (f'<section class="pg-carte db-graph gx-c"><div class="hd"><h3>{titre}</h3><div class="acts">{acts}</div></div>'
            + ('<div class="gx-place" aria-hidden="true"></div>' if menu else '') +
            f'<p class="pg-gris">{gris}</p>{corps}<button class="fi-lk gx-voir" type="button">Voir les chiffres</button></section>')

def resume(*items):
    return '<p class="db-gsum">' + ''.join(f'<span>{i}</span>' for i in items) + '</p>'

def note(texte, cle='<span class="k" aria-hidden="true"></span>'):
    return f'<p class="db-gnote">{cle}{texte}</p>'

def legende(*items):
    return '<p class="gx-leg">' + ''.join(f'<span><i class="{c}" aria-hidden="true"></i>{t}</span>' for c, t in items) + '</p>'

def menu_type():
    return ('<div class="gx-menu" role="menu" aria-label="Type du graphique">'
            '<div class="gx-mi on" role="menuitemradio" aria-checked="true"><b aria-hidden="true">✓</b>Barres</div>'
            '<div class="gx-mi" role="menuitemradio" aria-checked="false"><b></b>Lignes</div>'
            '<div class="gx-mi" role="menuitemradio" aria-checked="false"><b></b>Écart en % sur un an</div>'
            '<label class="gx-mi gx-sep"><input type="checkbox">Ajouter la tendance</label></div>')

# ---------- filtres ----------
def filtres(decoupe, comparer=False, cumul=False, gris=False, ajouts=()):
    d = ' disabled' if gris else ''
    dis = ' dis' if gris else ''
    opts = ''.join(f'<option{" selected" if o == decoupe else ""}>{o}</option>' for o in ('Mois', 'Trimestre', 'Année'))
    add = ''.join(f'<option>{o}</option>' for o in ajouts)
    def case(t, coche):
        return f'<label class="fi-chk{dis}"><input type="checkbox"{" checked" if coche else ""}{d}><span>{t}</span></label>'
    return ('<div class="pg-filtres gx-f">'
            f'<label><span class="{"gx-off" if gris else ""}">Période</span><span class="fi-in{dis}"><select{d}>'
            '<option selected>12 derniers mois</option><option>Année 2027 (exercice en cours)</option><option>Année 2026 (exercice précédent)</option></select></span></label>'
            f'<label><span>Découper par</span><span class="fi-in gx-dec"><select>{opts}</select></span></label>'
            + '<div class="gx-cases">' + case('Comparer avec l’année précédente', comparer) + case('Cumul depuis le début de l’année', cumul) + '</div>'
            + '<label><span>Ajouter un graphique</span><span class="fi-in"><select><option value="" selected>— Choisir —</option>'
            + add + '</select></span></label>'
            + ('<p class="gx-pourquoi">Par année, chaque barre est déjà une année entière.</p>' if gris else '')
            + '</div>')

AJOUTS = ['Ventes et achats HT par mois', 'Marge brute HT par mois', 'TVA à payer par mois (estimation)', 'Ventes par taux de TVA',
          'Particuliers et professionnels', 'Encaissements par mode de paiement', 'Meilleurs produits', 'Meilleurs clients',
          'Achats par fournisseur', 'Valeur du stock au coût moyen', 'Nombre de ventes et panier moyen', 'Avoirs émis par mois',
          'Ventes par jour de la semaine', 'Articles et services', 'Écart des prix d’achat']

# ---------- page 1 : par année ----------
def page_annee():
    ans = sorted(a for a in V if sum(V[a]))
    tot = [sum(V[a]) for a in ans]
    haut = 50_000_000
    n = len(ans)
    NOMS['an'] = 'Chiffre d’affaires HT par année, en barres'
    svg, html = '', ''
    for i, (a, t) in enumerate(zip(ans, tot)):
        c = (i + .5) * 100 / n
        h = t * 100 / haut
        en_cours = a == 2027
        titre = f'{a}{" (jusqu’au 03/12)" if en_cours else ""} : {eur(t)} HT'
        svg += barre(c - 6.5, 13, 0, h, 'gx-b', titre, 'url(#h-an)' if en_cours else None)
        html += valeur(c, h, keur(t)) + etiquette_x(c, str(a))
    premier = next(i for i, v in enumerate(V[ans[0]]) if v)
    corps = (resume(f'{ans[-1]}, au 03/12 : <b>{eur(tot[-1])}</b> HT', f'{ans[-2]}, année entière : <b>{eur(tot[-2])}</b> HT')
             + graphe('an', lignes_de_fond(0, haut, 10_000_000, euros_axe), svg, html, ' gx-large')
             + note(f'{ans[-1]} : année en cours, arrêtée au 03/12/2027. {ans[0]} : à partir de {MOIS[premier].lower()}.'))
    c1 = carte('Chiffre d’affaires HT par année', 'Barres', 0, 'Les ventes HT émises, moins les avoirs émis, année par année, dans cet établissement.', corps)

    maxi = VENDEURS[0][1]
    lignes = ''.join(
        f'<li><span class="n">{nom}</span><span class="m">{eur(v)}</span>'
        f'<svg width="100%" height="12" aria-hidden="true"><rect class="gx-b" width="{x(v * 100 / maxi)}" height="12" rx="4"/><rect class="gx-b" width="6" height="12"/></svg></li>'
        for nom, v in VENDEURS)
    corps = (resume(f'Sur 12 mois : <b>{eur(sum(v for _, v in VENDEURS))}</b> HT')
             + f'<ul class="gx-h" aria-label="Ventes par vendeur, en barres couchées">{lignes}</ul>')
    c2 = carte('Ventes par vendeur', 'Barres', 1, 'Les ventes HT de chaque vendeur, moins les avoirs, sur les 12 derniers mois.', corps, periode=False)
    return filtres('Année', gris=True, ajouts=['Chiffre d’affaires HT par mois', 'Factures à encaisser par ancienneté'] + AJOUTS) + cartes(c1, c2)

# ---------- page 2 : par trimestre ----------
def trimestres(m):
    q = [sum(m[i:i + 3]) for i in range(0, 12, 3)]
    assert sum(q) == sum(m)
    return q

def cumuls(q):
    r = [sum(q[:i + 1]) for i in range(len(q))]
    assert r[-1] == sum(q)
    return r

def page_trimestre():
    a, b = cumuls(trimestres(M27)), cumuls(trimestres(V[2026]))
    meme = sum(MEME26)
    haut = 50_000_000
    cx = [(i + .5) * 25 for i in range(4)]
    NOMS['tr'] = 'Chiffre d’affaires HT par trimestre, cumulé, en courbe : 2027 et 2026'
    svg = ''
    for serie, cl, an in ((b, 'gx-l26', 2026), (a, 'gx-l27', 2027)):
        p = [(cx[i], v * 100 / haut) for i, v in enumerate(serie)]
        svg += ''.join(trait(p[i], p[i + 1], cl) for i in range(3))
        for i, q in enumerate(p):
            creux = an == 2027 and i == 3
            svg += point(q, 'gx-p26' if an == 2026 else ('gx-p27 gx-creux' if creux else 'gx-p27'),
                         f'T{i + 1} {an}, cumul : {eur(serie[i])} HT')
    html = ''.join(etiquette_x(cx[i], f'T{i + 1}') for i in range(4))
    # Seuls les deux points d'arrivée portent leur montant.
    html += valeur(cx[3], a[3] * 100 / haut, keur(a[3])) + valeur(cx[3], b[3] * 100 / haut - 11, keur(b[3]), ' gx-v26')
    assert abs(a[3] - b[3]) * 100 / haut < 12
    corps = (resume(f'Au 03/12/2027 : <b>{eur(a[3])}</b> HT', f'Au 03/12/2026 : <b>{eur(meme)}</b> HT', f'Écart : <b>{pct_txt(a[3], meme)}</b>')
             + legende(('k-l27', '2027'), ('k-l26', '2026'))
             + graphe('tr', lignes_de_fond(0, haut, 10_000_000, euros_axe), svg, html, ' gx-large')
             + note('T4 2027 : en cours, arrêté au 03/12/2027. T4 2026 : trimestre entier.', '<span class="k-creux" aria-hidden="true"></span>'))
    c1 = carte('Chiffre d’affaires HT par trimestre, cumulé', 'Lignes', 0,
               'Les ventes HT moins les avoirs, ajoutées depuis le début de l’année.', corps)

    a, b = cumuls(trimestres(ACHATS[2027])), cumuls(trimestres(ACHATS[2026]))
    meme = sum(ACHATS[2026][:11]) + ACHATS_DEC26_AU_3
    haut = 30_000_000
    NOMS['ach'] = 'Achats HT par trimestre, cumulés, en barres : 2027 et 2026'
    svg = ''
    for i in range(4):
        h26, h27 = b[i] * 100 / haut, a[i] * 100 / haut
        svg += (f'<g><title>T{i + 1} 2026, cumul : {eur(b[i])} HT</title><rect class="gx-fant" x="{x(cx[i] - 9)}" y="{x(100 - h26)}" width="8.5%" height="{x(h26)}"/></g>')
        svg += barre(cx[i] + .5, 8.5, 0, h27, 'gx-b', f'T{i + 1} 2027, cumul : {eur(a[i])} HT', 'url(#h-ach)' if i == 3 else None)
    html = ''.join(etiquette_x(cx[i], f'T{i + 1}') for i in range(4))
    corps = (resume(f'Au 03/12/2027 : <b>{eur(a[3])}</b> HT', f'Au 03/12/2026 : <b>{eur(meme)}</b> HT', f'Écart : <b>{pct_txt(a[3], meme)}</b>')
             + legende(('k-b27', '2027'), ('k-b26', '2026'))
             + graphe('ach', lignes_de_fond(0, haut, 10_000_000, euros_axe), svg, html, ' gx-large')
             + note('T4 2027 : en cours, arrêté au 03/12/2027. T4 2026 : trimestre entier.'))
    c2 = carte('Achats HT par trimestre, cumulés', 'Barres', 1,
               'Les factures d’achat validées moins les avoirs, ajoutées depuis le début de l’année.', corps, menu=menu_type())
    return filtres('Trimestre', comparer=True, cumul=True, ajouts=['Ventes par vendeur'] + AJOUTS) + cartes(c1, c2)

# ---------- page 3 : écart et tendance ----------
def page_mois():
    cx = [(i + .5) * 100 / 12 for i in range(12)]
    xs = lambda: ''.join(etiquette_x(cx[i], COURT[i], MOIS[i][0]) for i in range(12))

    ec = [pct(M27[i], MEME26[i]) for i in range(12)]
    assert ec[7] is None and any(e is not None and e < 0 for e in ec)
    borne = (max(abs(e) for e in ec if e is not None) // 10 + 1) * 10
    assert borne <= 30
    y = lambda e: 50 + e * 50 / borne
    NOMS['ec'] = 'Écart en % sur un an du chiffre d’affaires HT, mois par mois'
    svg, html = '', xs()
    for i, e in enumerate(ec):
        if e is None:
            html += valeur(cx[i], 50, '–', ' gx-nul')
            continue
        titre = f'{MOIS[i]} 2027 : {eur(M27[i])} contre {eur(MEME26[i])} en 2026, soit {signe(e)} %'
        if e > 0:
            svg += barre(cx[i] - 2.6, 5.2, 50, y(e), 'gx-plus', titre)
            html += valeur(cx[i], y(e), signe(e), ' gx-e' + (' gx-cours' if i == 11 else ''))
        elif e < 0:
            svg += (f'<svg x="{x(cx[i] - 2.6)}" y="50%" width="5.2%" height="{x(50 - y(e))}"><title>{titre}</title>'
                    f'<rect class="gx-moins" y="-200%" width="100%" height="300%" rx="4"/></svg>')
            html += valeur(cx[i], y(e), signe(e), ' gx-e gx-bas' + (' gx-cours' if i == 11 else ''))
        else:
            html += valeur(cx[i], 50, '0', ' gx-e')
    total26 = sum(MEME26)
    fond = lignes_de_fond(-borne, borne, 10, lambda v: signe(v) + INSEC + '%')
    corps = (resume(f'Sur 12 mois : <b>{eur(TOTAL27)}</b> HT', f'Un an plus tôt : <b>{eur(total26)}</b> HT', f'Écart : <b>{pct_txt(TOTAL27, total26)}</b>')
             + legende(('k-plus', 'Hausse (+)'), ('k-moins', 'Baisse (−)'))
             + graphe('ec', fond, svg, html)
             + note('Août : « – », aucune vente en août 2026. Décembre : du 1er au 3, contre les mêmes jours de 2026.', ''))
    c1 = carte('Chiffre d’affaires HT par mois · écart en % sur un an', 'Écart en % sur un an', 0,
               'Chaque mois de 2027 comparé au même mois de 2026.', corps)

    haut = 6_000_000
    tend = [None, None] + [arrondi(M27[i] + M27[i - 1] + M27[i - 2], 3) for i in range(2, 11)]
    NOMS['te'] = 'Chiffre d’affaires HT par mois, en barres, avec la moyenne sur 3 mois'
    svg = ''.join(barre(cx[i] - 2.6, 5.2, 0, M27[i] * 100 / haut, 'gx-b gx-doux',
                        f'{MOIS[i]} 2027{" (jusqu’au 03/12)" if i == 11 else ""} : {eur(M27[i])} HT',
                        'url(#h-te)' if i == 11 else None) for i in range(12))
    pts = [(cx[i], t * 100 / haut) for i, t in enumerate(tend) if t is not None]
    assert len(pts) == 9
    svg += ''.join(trait(pts[i], pts[i + 1], 'gx-halo') for i in range(8))
    svg += ''.join(trait(pts[i], pts[i + 1], 'gx-tend') for i in range(8))
    svg += ''.join(point(p, 'gx-pt', f'{MOIS[i + 2]} 2027, moyenne sur 3 mois : {eur(tend[i + 2])}') for i, p in enumerate(pts))
    meilleur = max(range(12), key=lambda i: M27[i])
    assert MOIS[meilleur] == 'Septembre'
    html = xs() + valeur(cx[meilleur], M27[meilleur] * 100 / haut, keur(M27[meilleur]))
    corps = (resume(f'Sur 12 mois : <b>{eur(TOTAL27)}</b> HT', f'Meilleur mois : <b>{MOIS[meilleur].lower()} 2027</b> ({eur(M27[meilleur])})')
             + legende(('k-b27', 'Ventes du mois'), ('k-tend', 'Moyenne sur 3 mois'))
             + graphe('te', lignes_de_fond(0, haut, 2_000_000, euros_axe), svg, html, ' gx-large')
             + note('Décembre 2027 : mois en cours, arrêté au 03/12/2027 ; la tendance s’arrête au dernier mois terminé.'))
    c2 = carte('Chiffre d’affaires HT par mois', 'Barres', 1,
               'Les ventes HT émises, moins les avoirs émis, avec la tendance.', corps)
    return filtres('Mois', ajouts=['Chiffre d’affaires HT par année', 'Factures à encaisser par ancienneté', 'Ventes par vendeur'] + AJOUTS) + cartes(c1, c2)

# ---------- page 4 : détail d'un mois ----------
def page_detail(carte_origine):
    haut = (max(JOURS) // 100_000 + 1) * 100_000
    pas = 100_000 if haut <= 400_000 else 200_000
    haut = -(-haut // pas) * pas
    sem = ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche']
    NOMS['j'] = 'Chiffre d’affaires HT de novembre 2027, jour par jour, en barres'
    svg, html = '', ''
    best = max(range(30), key=lambda i: JOURS[i])
    for i, v in enumerate(JOURS):
        c = (i + .5) * 100 / 30
        jour = f'{sem[i % 7].capitalize()} {"1er" if i == 0 else i + 1} novembre : {eur(v)} HT'
        svg += f'<a href="#" tabindex="0" aria-label="{jour}">{barre(c - 1.15, 2.3, 0, v * 100 / haut, "gx-b gx-jour", jour)}</a>'
        if i + 1 in (1, 5, 10, 15, 20, 25, 30):
            html += etiquette_x(c, str(i + 1))
    html += valeur((best + .5) * 100 / 30, JOURS[best] * 100 / haut, eur(JOURS[best]))
    corps = (resume(f'Novembre 2027 : <b>{eur(sum(JOURS))}</b> HT', f'Meilleur jour : <b>{sem[best % 7]} {best + 1}</b>')
             + graphe('j', lignes_de_fond(0, haut, pas, euros_axe), svg, html, ' gx-jours')
             + '<p class="pg-gris gx-clic">Cliquez sur un jour pour voir ses documents.</p>')
    retour = ('<button class="fi-btn gray sm gx-rev" type="button">' + icone('M10.5 19.5 3 12m0 0 7.5-7.5M3 12h18') + 'Revenir</button>')
    c1 = carte('Chiffre d’affaires HT · novembre 2027, jour par jour', 'Barres', 0,
               'Les ventes HT émises, moins les avoirs émis, jour par jour, dans cet établissement.', retour + corps)
    return filtres('Mois', ajouts=['Chiffre d’affaires HT par année', 'Ventes par vendeur'] + AJOUTS) + cartes(c1, carte_origine)

def cartes(*c):
    return '<div class="pg-cartes">' + ''.join(c) + '</div>'

CSS = """<style>
.gx-cases{display:grid;gap:2px;align-self:flex-end}
.gx-f .gx-cases .fi-chk{padding:0}
.gx-f>label:not(.fi-chk) select{width:100%}
.gx-f>label:first-child{width:200px}
.gx-f>label:last-of-type{width:200px}
.gx-f .fi-chk.dis{color:var(--tx3);cursor:default}
.gx-f .fi-chk input:disabled{opacity:.5}
.gx-off{color:var(--tx3)}
.gx-dec select{min-width:118px}
.gx-pourquoi{flex-basis:100%;margin:-4px 0 0;font-size:13px;color:var(--tx3)}
.gx-c .hd{position:relative}
.gx-c .hd h3{flex:1 1 220px;min-width:0}
.gx-c .db-gnote{margin:0}
.gx-c .gx-voir{justify-self:start}
.gx-actif{box-shadow:0 0 0 2px var(--p600)}
.gx-type{position:relative;display:block}
.gx-place{height:196px}
.gx-menu{position:absolute;left:0;top:calc(100% + 4px);z-index:20;width:max-content;min-width:230px;padding:6px;background:var(--sf);border-radius:10px;box-shadow:0 12px 32px -8px rgba(0,0,0,.35),0 0 0 1px var(--ln2);font-size:14px}
.gx-mi{display:flex;align-items:center;gap:8px;padding:7px 10px;border-radius:6px;white-space:nowrap;margin:0}
.gx-mi b{width:14px;flex:none;color:var(--p600)}
.gx-mi.on{background:color-mix(in srgb,var(--p500) 12%,transparent);font-weight:600}
.gx-mi input{width:14px;height:14px;margin:0;accent-color:var(--p600)}
.gx-sep{border-top:1px solid var(--ln);border-radius:0;margin-top:6px;padding-top:11px}
.gx.db-chart{container-type:inline-size}
.gx.db-chart .plot{height:240px;margin:22px 4px 30px 60px}
.gx.db-chart.gx-large .plot{margin-left:70px}
.gx .plot>svg{position:absolute;inset:0;overflow:visible;z-index:1}
.gx .gl.gx-zero{border-top:1.5px solid var(--tx3)}
.gx-x{position:absolute;top:calc(100% + 8px);transform:translateX(-50%);font-size:12px;line-height:16px;color:var(--tx3);white-space:nowrap}
.gx-x .sh{display:none}
.gx-v{position:absolute;z-index:2;transform:translate(-50%,-5px);font-size:11.5px;line-height:14px;font-weight:600;color:var(--tx);white-space:nowrap;font-variant-numeric:tabular-nums;pointer-events:none}
.gx-v.gx-bas{transform:translate(-50%,100%);margin-bottom:-4px}
.gx-v.gx-v26{color:var(--tx2);font-weight:500;transform:translate(-14%,1px)}
.gx-v.gx-nul{font-size:15px;color:var(--tx2)}
.gx .gx-b{fill:var(--p500)}
.gx .gx-b.gx-doux{fill:color-mix(in srgb,var(--p500) 60%,var(--sf))}
.gx a:hover .gx-b,.gx a:focus-visible .gx-b{fill:var(--p600)}
.gx .gx-h1{fill:var(--p500)}
.gx .gx-h2{fill:color-mix(in srgb,var(--p500) 45%,var(--sf))}
.gx .gx-plus{fill:var(--ok)}
.gx .gx-moins{fill:var(--bad)}
.gx .gx-fant{fill:color-mix(in srgb,var(--tx3) 9%,transparent);stroke:var(--tx3);stroke-width:1.5;stroke-dasharray:4 3}
.gx .gx-l27{stroke:var(--p500);stroke-width:2.5;stroke-linecap:round}
.gx .gx-l26{stroke:var(--tx3);stroke-width:2;stroke-dasharray:5 5}
.gx .gx-p27{fill:var(--p500);stroke:var(--sf);stroke-width:2}
.gx .gx-p26{fill:var(--tx3);stroke:var(--sf);stroke-width:2}
.gx .gx-p27.gx-creux{fill:var(--sf);stroke:var(--p500);stroke-width:2.5}
.gx .gx-halo{stroke:var(--sf);stroke-width:5;stroke-linecap:round}
.gx .gx-tend{stroke:var(--tx);stroke-width:2;stroke-linecap:round}
.gx .gx-pt{fill:var(--tx);stroke:var(--sf);stroke-width:2}
.gx-leg{display:flex;gap:6px 16px;flex-wrap:wrap;margin:0;font-size:12.5px;color:var(--tx2)}
.gx-leg span{display:inline-flex;align-items:center;gap:6px}
.gx-leg i{display:block;width:10px;height:10px;border-radius:3px}
.gx-leg i.k-l27,.gx-leg i.k-l26,.gx-leg i.k-tend{width:20px;height:0;border-radius:0;border-top:2.5px solid var(--p500)}
.gx-leg i.k-l26{border-top:2px dashed var(--tx3)}
.gx-leg i.k-tend{border-top:2px solid var(--tx)}
.gx-leg i.k-b27{background:var(--p500)}
.gx-leg i.k-b26{border:1.5px dashed var(--tx3);width:9px;height:9px}
.gx-leg i.k-plus{background:var(--ok)}
.gx-leg i.k-moins{background:var(--bad)}
.k-creux{width:9px;height:9px;border-radius:50%;border:2px solid var(--p500);flex:none}
.gx-h{list-style:none;margin:4px 0;padding:0;display:grid;gap:16px}
.gx-h li{display:grid;grid-template-columns:1fr auto;gap:6px 12px;font-size:14px}
.gx-h .m{font-weight:600;font-variant-numeric:tabular-nums;white-space:nowrap}
.gx-h svg{grid-column:1/-1;display:block}
.gx-h .gx-b{fill:var(--p500)}
.gx-rev{justify-self:start}
.gx-rev .i{width:16px;height:16px}
.gx-clic{margin:0}
@container (max-width:460px){
.gx-x{font-size:10.5px}
}
@container (max-width:370px){
.gx-x .lg{display:none}
.gx-x .sh{display:inline}
}
@media (max-width:640px){
.gx.db-chart .plot{margin-left:52px;margin-right:2px;height:210px}
.gx.db-chart.gx-large .plot{margin-left:62px}
.gx-f>label:first-child,.gx-f>label:last-of-type{width:100%}
.gx-v{font-size:11px}
.gx-v.gx-e{font-size:10.5px}
}
</style>"""

def bloc_div(s, debut):
    """Fin (exclue) de l'élément div qui commence à « debut »."""
    n = 0
    for m in re.finditer(r'<div\b|</div>', s[debut:]):
        n += 1 if m.group() != '</div>' else -1
        if n == 0:
            return debut + m.end()
    raise ValueError('div non fermé')

def main():
    s = open(SRC, encoding='utf-8').read()
    d = s.index('<div class="pg-graph">')
    f = bloc_div(s, d)
    ancien = s[d:f]
    sections = re.findall(r'<section class="pg-carte db-graph".*?</section>', ancien, re.S)
    assert len(sections) == 2 and 'Factures à encaisser' in sections[1]
    head = s[:d].replace('</head>', CSS + '</head>', 1)
    assert CSS in head
    head, n = re.subn(r'<aside class="annotation".*?</aside>', '', head, flags=re.S)
    assert n == 1
    pages = {'par-annee': page_annee(), 'par-trimestre': page_trimestre(),
             'ecart-et-tendance': page_mois(), 'detail-d-un-mois': page_detail(sections[1])}
    for nom, corps in pages.items():
        with open(OUT + nom + '.html', 'w', encoding='utf-8') as fic:
            fic.write(head + '<div class="pg-graph">' + corps + '</div>' + s[f:])
        print(OUT + nom + '.html')
    print('Années', {a: eur(sum(V[a])) for a in V})
    print('Vendeurs', [(n, eur(v)) for n, v in VENDEURS])

main()
