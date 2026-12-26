import re, sys, json, html
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-b-dessin/WBi-travail')
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
M1 = 'images-module-1d/images-module-'
src = open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-b-dessin/WBi-travail/corriger.py', encoding='utf-8').read()
ns = {}
exec(src[:src.index("M = 'comptabilite.md'")], ns)
strip_marks, ASIDE = ns['strip_marks'], ns['ASIDE']


def lire(p):
    return open(EC + p, encoding='utf-8').read()


def un(s, a, b, c=1, w=''):
    k = s.count(a)
    if c == '+':
        assert k >= 1, (w, a, k)
    else:
        assert k == c, (w, a, k, c)
    return s.replace(a, b)


# ------------------------------------------------------------------ morceaux
F_L = lire('images-module-24/N24.1-abonnement-forfait-seul.html')
F_B = lire('images-module-24/N24.1-abonnement-place-a-80.html')
F_A = lire(M1 + '24-N24.1-abonnement-vue-de-l-administrateur.html')
F_M = lire('images-module-11/N11.16-livre-journal-des-recettes-et-des-depenses.html')
F_P = lire(M1.rsplit('/', 1)[0] + '/REF-8-menu-responsable-panneau-de-montreuil.html')
F_E66 = lire(M1 + '24-E24.6-a-faire-retard-et-suspension.html')


def nav_de(s):
    m = re.search(r'<nav\b[^>]*id="side"[^>]*>.*?</nav>', s, re.S)
    return m.group(0)


def header_de(s):
    m = re.search(r'<header class="top".*?</header>', s, re.S)
    return m.group(0)


BTN = re.compile(r'<button class="ni[^"]*"(?:(?!</button>).)*?<span class="nl">([^<]*)</span></button>', re.S)


def nav(base, actif=None, oter=(), groupes_oter=(), tenant=None, ajouter_avant_fin=''):
    n = nav_de(base)
    n = n.replace('class="ni on"', 'class="ni"')
    vus = []

    def f(m):
        lab = html.unescape(m.group(1))
        vus.append(lab)
        if lab in oter:
            return ''
        if actif and lab == actif:
            return m.group(0).replace('class="ni"', 'class="ni on"', 1)
        return m.group(0)

    n = BTN.sub(f, n)
    for o in oter:
        assert o in vus, ('nav', o, vus)
    if actif:
        assert actif in vus, ('nav actif', actif, vus)
    for g in groupes_oter:
        n = un(n, '<div class="ng">%s</div>' % g, '', 1, 'groupe')
    if tenant:
        tav, nom, petit = tenant
        n, k = re.subn(r'(<button class="fi-ten".*?</button>)', lambda m: re.sub(r'<span class="tav">[^<]*</span>', '<span class="tav">%s</span>' % tav,
                       re.sub(r'<b>[^<]*</b><small>[^<]*</small>', '<b>%s</b><small>%s</small>' % (nom, petit), m.group(1))), n, count=1, flags=re.S)
        assert k == 1
    if ajouter_avant_fin:
        n = n[:-len('</nav>')] + ajouter_avant_fin + '</nav>'
    return n


def entete(base, initiales, nom, role, badge=None, etab=False, av='av-soc'):
    h = header_de(base)
    h = h.replace(' inert=""', '')
    who = '<span class="av %s" title="%s · %s">%s</span><span class="who-t"><b>%s</b><small>%s</small></span>' % (av, nom, role, initiales, nom, role)
    h, k = re.subn(r'(<button\b[^>]*class="who"[^>]*>)<span class="av[^"]*" title="[^"]*">[^<]*</span><span class="who-t"><b>[^<]*</b><small>[^<]*</small></span>', lambda m: m.group(1) + who, h)
    assert k == 1, 'who'
    h = re.sub(r'<span class="badge">[^<]*</span>', '', h)
    if badge:
        h = un(h, 'data-a="notifs">', 'data-a="notifs">', 1)
        h = re.sub(r'(data-a="notifs">.*?</svg>)', lambda m: m.group(1) + '<span class="badge">%s</span>' % badge, h, count=1, flags=re.S)
    h = re.sub(r'<span class="bctx">[^<]*</span>', '<span class="bctx">%s</span>' % ('Établissement' if etab else 'Administration de la société'), h)
    return h


ICONE_ANNOT = re.search(r'<p class="annotation__titre">(<svg.*?</svg>)', F_B, re.S)
ICONE_ANNOT = ICONE_ANNOT.group(1)


def bande(lignes):
    nouv = '<li><b class="marque marque--nouveau">Nouvel écran</b> · %s</li>' % lignes[0]
    reste = ''.join('<li><b>Ajout</b> · %s</li>' % x for x in lignes[1:])
    return ('<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">%sAnnotation de maquette · ne se code pas</p>'
            '<ul class="annotation__liste">%s%s</ul></aside>') % (ICONE_ANNOT, nouv, reste)


def regles_css(prefixe, source):
    css = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', source, re.S))
    out = []

    def bloc(t):
        i, n = 0, len(t)
        res = []
        while i < n:
            j = t.find('{', i)
            if j < 0:
                break
            tete = t[i:j]
            d, k = 1, j + 1
            while d:
                if t[k] == '{':
                    d += 1
                elif t[k] == '}':
                    d -= 1
                k += 1
            corps = t[j + 1:k - 1]
            res.append((tete, corps))
            i = k
        return res

    for tete, corps in bloc(re.sub(r'/\*.*?\*/', '', css, flags=re.S)):
        t = tete.strip()
        if t.startswith('@media') or t.startswith('@supports'):
            sous = ''.join('%s{%s}' % (a, b) for a, b in bloc(corps) if re.search(r'\.%s' % prefixe, a))
            if sous:
                out.append('%s{%s}' % (t, sous))
        elif re.search(r'\.%s' % prefixe, t):
            out.append('%s{%s}' % (t, corps))
    return ''.join(out)


def page(base, titre, sp, head_nav, lignes, main, apres='', css_de=(), css=''):
    head = base[:base.index('</head>')]
    head, k = re.subn(r'<title>.*?</title>', '<title>%s · PILIQI</title>' % titre, head, count=1, flags=re.S)
    assert k == 1
    head = re.sub(r'<meta name="description" content="[^"]*">\n?', '', head)
    ajoute = ''.join(regles_css(p, s) for p, s in css_de) + css
    if ajoute:
        head += '<style>%s</style>' % ajoute
    h, n = head_nav
    lang = re.search(r'<html[^>]*>', base)
    s = head + '</head><body data-sp="%s">' % sp + bande(lignes) + '<div id="app">' + h + '<div class="shell">' + n + main + '</div>' + apres + '</div></body></html>'
    return strip_marks(s)


def svg_de(s, rx):
    m = re.search(rx, s, re.S)
    assert m, rx
    return m.group(1)


# icônes prises à la maquette
ICO_AFAIRE = svg_de(F_E66, r'<span class="carte-afaire__icone">(<svg.*?</svg>)')
ICO_AFAIRE_D = svg_de(F_E66, r'<h3>(<svg.*?</svg>)')
ICO_SORTIE = svg_de(F_E66, r'data-a="umout" type="button">(<svg.*?</svg>)')
F_N111 = lire('images-module-11/N11.1-tenue-sortie-du-micro.html')
ICO_INFO = svg_de(F_N111, r'<div class="alerte alerte--info" role="alert">(<svg.*?</svg>)')


def alerte(texte, genre='info'):
    return '<div class="alerte alerte--%s" role="status">%s<div class="alerte__texte"><p>%s</p></div></div>' % (genre, ICO_INFO, texte)


def boutons(*b):
    return '<div class="barre-boutons" style="margin-top:12px">%s</div>' % ''.join(
        '<a class="bouton bouton--%s" href="#">%s</a>' % (g, t) for g, t in b)


def afaire(texte, pastille, genre, actions=(), precision=''):
    a = ''.join('<a class="bouton bouton--%s bouton--petit" href="#">%s</a>' % (g, t) for g, t in actions)
    return ('<section class="carte-afaire"><span class="carte-afaire__icone%s">%s</span><div class="carte-afaire__corps"><div class="carte-afaire__tete">'
            '<span class="pastille pastille--%s"><span class="pastille__point"></span>%s</span></div><p class="carte-afaire__texte">%s</p>%s</div>%s</section>') % (
        ' carte-afaire__icone--%s' % genre if genre == 'danger' else '', ICO_AFAIRE, genre, pastille, texte,
        '<p class="carte-afaire__precision">%s</p>' % precision if precision else '',
        '<div class="carte-afaire__actions">%s</div>' % a if a else '')


def tableau_de_bord(nom_page, initiales, personne, role, societe, cartes, suite=''):
    liste = '<div class="liste-cartes">%s</div>' % ''.join(cartes) if cartes else '<div class="sb"><p class="pg-gris">Rien à faire pour le moment.</p></div>'
    return ('<main class="main" id="main"><header class="fi-hd"><div class="tt"><h1>%s</h1></div></header><div class="fi-stack"><section class="fi-sec nohd"><div class="sb">'
            '<div class="pg-bienvenue"><span class="av av-soc" title="%s · %s">%s</span><div class="t"><h2>Bonjour %s</h2><p>%s de %s</p></div>'
            '<button class="fi-btn gray" data-a="umout" type="button">%sDéconnexion</button></div></div></section><section class="fi-sec pg-sec-ic"><div class="sh2"><div class="tt">'
            '<h3>%s À faire</h3></div></div>%s</section>%s</div></main>') % (nom_page, personne, role, initiales, personne, role.split(' · ')[0], societe,
                                                                         ICO_SORTIE, ICO_AFAIRE_D, liste, suite)


def sec(titre, corps, sous=''):
    return '<section class="fi-sec"><div class="sh2"><div class="tt"><h3>%s</h3>%s</div></div><div class="sb">%s</div></section>' % (
        titre, '<p>%s</p>' % sous if sous else '', corps)


def table(entetes, lignes, classes=None):
    classes = classes or [''] * len(entetes)
    th = ''.join('<th class="%s">%s</th>' % (c, e) for e, c in zip(entetes, classes))
    tr = ''.join('<tr>%s</tr>' % ''.join('<td class="%s" data-l="%s">%s</td>' % (c, e if e else '', v) for v, e, c in zip(l, entetes, classes)) for l in lignes)
    return '<div class="pg-tw"><table class="pg-t"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (th, tr)


def il(paires, cols=2):
    return '<dl class="fi-il" style="--cols:%d">%s</dl>' % (cols, ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % p for p in paires))


# ------------------------------------------------------------------ navigations
RL = ('RL', 'R. Lemoine', 'Propriétaire · EI Atelier Lemoine')
EC_ = ('EC', 'E. Collin', 'Propriétaire · SARL Boulangerie des Quais')
JM = ('JM', 'J. Masson', 'Administrateur · SARL Boulangerie des Quais')
AM = ('AM', 'A. Marchal', 'Propriétaire · EI Studio Marchal')
SH = ('SH', 'S. Haddad', 'Propriétaire · SAS Mobile Express')


ABO = re.search(r'<button class="ni[^"]*"(?:(?!</button>).)*?<span class="nl">Abonnement</span></button>', nav_de(F_B), re.S).group(0).replace('class="ni on"', 'class="ni"')


def avec_abonnement(n):
    assert 'Abonnement</span>' not in n
    n, k = re.subn(r'(<span class="nl">Journal d’audit</span></button>)', lambda q: q.group(1) + ABO, n)
    assert k == 1
    return n


def nav_lemoine(actif=None):
    return nav(F_L, actif)


def nav_boul(actif=None):
    return nav(F_B, actif)


def nav_admin(actif=None):
    n = nav(F_A, actif)
    n = re.sub(r'(<button class="fi-ten".*?</button>)', lambda m: re.sub(r'<span class="tav">[^<]*</span>', '<span class="tav">BQ</span>',
               re.sub(r'<b>[^<]*</b><small>[^<]*</small>', '<b>BOULANGERIE DES QUAIS</b><small>SIREN 004 981 270</small>', m.group(1))), n, count=1, flags=re.S)
    return n


def nav_panel(soc, actif=None):
    if soc == 'L':
        return nav(F_P, actif, oter=('Charges de l’établissement', 'Livre de police'), groupes_oter=('Occasions',),
                   tenant=('AT', 'Atelier Lemoine · Lyon 3e', 'ATELIER LEMOINE · ATL')).replace('"MTR"', '"ATL"')
    return nav(F_P, actif, oter=('Livre de police',), groupes_oter=('Occasions',),
               tenant=('BQ', 'Boulangerie des Quais · Lyon 2e', 'BOULANGERIE DES QUAIS · LY2')).replace('"MTR"', '"LY2"')


def hn(base, qui, n, badge=None, etab=False):
    return (entete(base, qui[0], qui[1], qui[2], badge, etab), n)


PAGES = {}
NOM = 'images-module-24-'


def poser(ident, contenu):
    PAGES[M1 + '24-' + ident + '.html'] = contenu


# ------------------------------------------------------------------ C08 et C08b
def fonction_non_prise(titre, texte, bouton):
    corps = alerte(texte) + (boutons(('principal', bouton)) if bouton else '')
    return ('<main class="main" id="main"><header class="fi-hd"><div class="tt"><h1>%s</h1></div></header><div class="fi-stack">%s</div></main>') % (titre, corps)


F_E244 = lire('images-module-24/E24.4-menu-societe-abonnement.html')
poser('C08-fonction-non-prise-proprietaire', page(F_E244, 'Charges, fonction non prise', 'soc', hn(F_E244, RL, nav_lemoine()), [
    'Page d’une fonction non prise, propriétaire : l’adresse de « Charges » ouverte sans la fonction rend le message et « Ajouter cette fonction » (abonnements-formules.md l. 31).',
    'le menu ne montre pas « Charges » ; « Ajouter cette fonction » ouvre « Changer vos fonctions et vos options » sur « Charges » (abonnements-formules.md l. 30 et l. 31).',
    'refus : un geste de « Charges » appelé sans la fonction est refusé avec le même message, sans rien écrire (abonnements-formules.md l. 31).'],
    fonction_non_prise('Charges', '« Charges » n’est pas dans votre abonnement.', 'Ajouter cette fonction')))

poser('C08b-fonction-non-prise-autre-compte', page(F_E244, 'Comptabilité, fonction non prise', 'soc', hn(F_A, JM, nav_admin()), [
    'La même page pour un autre compte, ici un administrateur de tous les établissements : le message seul, sans bouton (abonnements-formules.md l. 31).',
    'seul le propriétaire change les fonctions : « Ajouter cette fonction » ne se montre pas à ce compte (abonnements-formules.md l. 31 et l. 43).',
    'refus : un geste de « Comptabilité » est refusé avec le même message, sans rien écrire (abonnements-formules.md l. 31).'],
    fonction_non_prise('Comptabilité', '« Comptabilité » n’est pas dans votre abonnement.', None)))

# ------------------------------------------------------------------ C10 : devis sans « Devis en ligne »
F_E72 = lire(M1 + '07-E7.2-fiche-devis-envoye-envois.html')
m = F_E72[F_E72.index('<main'):F_E72.index('</main>') + 7]
lignes_devis = re.search(r'<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Lignes</h3>.*(?=</div></main>)', m, re.S).group(0)
ico_pdf = svg_de(m, r'data-a="pdf" type="button">(<svg.*?</svg>)')
ico_retour = svg_de(m, r"data-r='\{\"v\":\"m\",\"g\":\"MTR\",\"t\":\"devis\"\}'>Devis</button>(<svg.*?</svg>)")
devis = ('<main class="main" id="main"><header class="fi-hd"><div class="tt"><nav aria-label="Fil d’Ariane" class="fi-bc"><button type="button">Devis</button>%s<span>DEV-ATL-2027-000012</span></nav>'
         '<h1>Devis DEV-ATL-2027-000012</h1></div><div class="acts"><button class="fi-btn gray" type="button">%sTélécharger le PDF</button><button class="fi-btn gray" type="button">Imprimer</button>'
         '<button class="fi-btn gray" type="button">Nouvelle version</button><button class="fi-btn success" type="button">Noter l’acceptation</button><button class="fi-btn danger" type="button">Noter le refus</button></div></header>'
         '<div class="fi-stack">%s%s%s</div></main>') % (
    ico_retour, ico_pdf,
    sec('Devis', il([('Numéro', 'DEV-ATL-2027-000012'), ('Statut', '<span class="fi-badge info">Émis</span>'), ('Client', 'Boulangerie Fournier'), ('Émis le', '27/11/2027'),
                     ('Valide jusqu’au', '27/12/2027'), ('Accepté le', '<span class="ph">—</span>'), ('Refusé le', '<span class="ph">—</span>'), ('Transformé en facture', '<span class="ph">—</span>')])),
    sec('Réponse du client', '<p>Le devis se remet au client en main propre ou par courrier. Noter l’accord ou le refus se fait ici, avec la date et la forme de la réponse.</p>'),
    lignes_devis)
poser('C10-devis-sans-devis-en-ligne', page(F_E72, 'Devis DEV-ATL-2027-000012', 'etab', hn(F_E72, RL, nav_panel('L', 'Devis'), etab=True), [
    'Fiche d’un devis émis sans « Devis en ligne » : « Télécharger le PDF », « Imprimer », « Noter l’acceptation » et « Noter le refus » ; ni « Envoyer par e-mail » ni lien de réponse (abonnements-formules.md l. 21 ; devis.md l. 73).',
    'le devis s’émet par « Émettre », sur son brouillon, pour être remis en main propre ou par courrier (devis.md l. 27 et l. 73).',
    'la section « Réponse en ligne du client » et la liste des envois du modèle ne se montrent pas (abonnements-formules.md l. 21).',
    'refus : « Envoyer par e-mail » appelé par son adresse rend « « Devis en ligne » n’est pas dans votre abonnement. », sans rien écrire (abonnements-formules.md l. 31).',
    'données fixes de l’état : EI Atelier Lemoine au forfait seul, lignes du modèle gardées, client Boulangerie Fournier (donnees-fixes-des-images.md).'], devis))

# ------------------------------------------------------------------ C11 et C11b
etabs_l = sec('Établissements', table(['Établissement', 'Statut'], [['Atelier Lemoine · Lyon 3e', '<span class="pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Ouvert</span>']]))
abo = sec('Abonnement', '<p>Le forfait seul, sans fonction ni option.</p>' + boutons(('secondaire', 'Voir la page « Abonnement »')))
poser('C11-societe-au-forfait-seul', page(F_E244, 'Tableau de bord au forfait seul', 'soc', hn(F_L, RL, nav_lemoine('Tableau de bord')), [
    'Menu et tableau de bord de la société au forfait seul : aucune entrée d’une fonction que la société n’a pas prise (abonnements-formules.md l. 30).',
    'ni « TVA », ni « Charges », ni « Trésorerie », ni « Cabinet comptable », ni comptabilité, ni chiffres clés ; le livre des recettes et le registre des achats restent, ceux du micro-entrepreneur (abonnements-formules.md l. 23 et l. 30).',
    'refus : l’adresse d’une fonction non prise rend son message, comme « « Charges » n’est pas dans votre abonnement. » (abonnements-formules.md l. 31).',
    'état illustratif : R. Lemoine a choisi « J’ai compris » sur le message du passage au régime réel (regime-micro-et-reel.md l. 29).'],
    tableau_de_bord('ATELIER LEMOINE', 'RL', 'R. Lemoine', 'Propriétaire · EI Atelier Lemoine', 'ATELIER LEMOINE', [], etabs_l + abo)))

cartes_etab = [
    afaire('<b>Stock bas</b> · 2 produits sous leur seuil', 'À faire', 'attention', [('principal', 'Voir le stock bas')], 'Câble USB-C 1 m : 3 en stock, seuil 5 · Verre trempé : 4 en stock, seuil 10.'),
    afaire('<b>Commande à recevoir</b> · 1 commande attendue', 'À faire', 'attention', [('principal', 'Voir les commandes')], 'Commande à votre fournisseur du 03/12/2027.'),
    afaire('<b>Inventaire d’ouverture</b> · à terminer', 'À faire', 'attention', [('secondaire', 'Reprendre l’inventaire')])]
etab_l = ('<main class="main" id="main"><header class="fi-hd"><div class="tt"><h1>Atelier Lemoine · Lyon 3e</h1></div><div class="acts"><a class="bouton bouton--principal" href="#">Ouvrir la caisse</a></div></header>'
          '<div class="fi-stack"><section class="fi-sec pg-sec-ic"><div class="sh2"><div class="tt"><h3>%s À faire</h3></div></div><div class="liste-cartes">%s</div></section></div></main>') % (ICO_AFAIRE_D, ''.join(cartes_etab))
poser('C11b-etablissement-au-forfait-seul', page(F_E66, 'Tableau de bord de l’établissement au forfait seul', 'etab', hn(F_E72, RL, nav_panel('L', 'Tableau de bord'), badge='3', etab=True), [
    'Menu et tableau de bord d’un établissement au forfait seul : « Caisse » en tête de « Ventes », « Paiement en ligne » dans « Paramètres », puisqu’il est dans le forfait (abonnements-formules.md l. 30 ; ecrans.md l. 96).',
    'ni « Charges de l’établissement » ni chiffres clés ; le stock, les commandes, l’inventaire et le stock bas restent (abonnements-formules.md l. 20 et l. 30).',
    '« Paiement en ligne » se montre au propriétaire et au responsable de l’établissement (ecrans.md l. 96).',
    'refus : l’adresse d’une fonction non prise rend son message (abonnements-formules.md l. 31).'], etab_l))

# ------------------------------------------------------------------ C12 : autorisations
F_AU = lire(M1.rsplit('/', 1)[0] + '/images-remises-p1-p2-B-autorisations-vendeur.html')
corps = F_AU[F_AU.index('<main'):F_AU.index('</body>')]
corps = ASIDE.sub('', corps)
i = corps.index('<div id="pop">') if '<div id="pop">' in corps else corps.index('</main>') + 7
main_au = corps[:corps.index('</main>') + 7]
apres_au = corps[corps.index('<div id="pop">'):]
apres_au = apres_au[:apres_au.rindex('</div>')] if apres_au.rstrip().endswith('</div></div></body>') else apres_au
tr_ch = re.search(r'<tr data-row="notesfrais".*?</tr>', apres_au, re.S).group(0)
cellule = '<td data-col="%s"><span class="aut-na" aria-hidden="true">·</span></td>'
ligne_compta = ('<tr data-row="compta" class="aut-hors"><th scope="row"><label class="aut-dom"><input type="checkbox" disabled aria-label="Comptabilité : hors de votre abonnement">'
                '<span>Comptabilité</span></label></th>' + ''.join(cellule % c for c in ('voir', 'creer', 'modif', 'arch')) +
                '<td class="aut-o"><label class="aut-chip aut-hors-chip"><input type="checkbox" disabled><span>Hors de votre abonnement</span></label></td></tr>')
apres_au = un(apres_au, tr_ch, tr_ch + ligne_compta, 1, 'compta')
CSS_AU = ('.aut-hors th,.aut-hors td{opacity:1}.aut-hors .aut-dom>span{color:var(--texte-2)}.aut-hors-chip{cursor:not-allowed}'
          '.aut-hors-chip>span{color:var(--texte-2);font-style:italic}.aut-hors input[disabled]{opacity:.55}')
poser('C12-autorisations-hors-abonnement', page(F_AU, 'Autorisations d’une fonction non prise', 'etab', hn(F_AU, EC_, nav_panel('B', 'Équipe de l’établissement'), etab=True), [
    'Autorisations d’une fonction non prise : la fenêtre « Rôle et autorisations » montre « Comptabilité » grisée, « Hors de votre abonnement » (abonnements-formules.md l. 31).',
    'les cases grisées ne se cochent pas ; les autorisations d’une fonction qui n’est pas prise restent enregistrées, sans effet, et reprennent effet à son ajout (abonnements-formules.md l. 31).',
    '« Comptabilité » n’a aucune autorisation d’établissement dans les règles : la ligne montre seulement qu’elle n’est pas prise (décision de Claude, option recommandée ; comptabilite.md l. 19).'],
    main_au, apres=apres_au, css=CSS_AU))

# ------------------------------------------------------------------ Charges de Boulangerie
F_E101 = lire(M1 + '10-E10.1-charges-entete-et-tva-du-mois.html')
P24 = lire('images-module-24/N24.1-abonnement-place-a-80.html')


def charges_boulangerie(m):
    m = re.sub(r'<div[^>]*><div class="piliqi-charges__tuile" style="border:0;padding:0">(.*?)</div></div>',
               lambda q: '<div class="piliqi-charges__tuile">%s</div>' % q.group(1), m, count=1, flags=re.S)
    m = un(m, 'À valider par le cabinet</dt>', 'À valider</dt>', 1, 'tuile')
    m, k = re.subn(r'<div class="piliqi-charges__tuile" data-total="renvoyees">.*?</dd></div>', '', m, flags=re.S)
    assert k == 1
    m = un(m, '<option value="renvoyees">Renvoyées au client</option>', '', 1)
    m = un(m, '<option value="PAR">Paris 11e · Oberkampf</option><option value="MTR">Montreuil · Croix-de-Chavaux</option><option value="VIN">Vincennes · Château</option>',
           '<option value="LY2">Boulangerie des Quais · Lyon 2e</option><option value="VIL">Boulangerie des Quais · Villeurbanne</option>', 1)
    for a, b in (('Montreuil · Croix-de-Chavaux', 'Boulangerie des Quais · Lyon 2e'), ('Vincennes · Château', 'Boulangerie des Quais · Villeurbanne'),
                 ('Paris 11e · Oberkampf', 'Boulangerie des Quais · Lyon 2e'), ('Foncière de l’Est', 'Foncière des Quais'), ('Énergie Locale', 'Énergie Locale'),
                 ('LOY-11-MTR', 'LOY-11-LY2'), ('EL-11-MTR', 'EL-11-LY2'), ('Cabinet Exemple', 'Conseil Exemple'), ('FAC-CAB-2027-000293', 'FAC-CE-2027-000293'),
                 ('SAS Mobile Express', 'SARL Boulangerie des Quais'), ('L. Fontaine', 'J. Masson'), ('H. Perrin', 'J. Masson'), ('S. Haddad', 'E. Collin'),
                 ('facture-casque-audio.pdf', 'facture-fournitures.pdf'), ('Saisie du client · ', 'Saisie par '), ('Validée par le cabinet', 'Validée par E. Collin')):
        m = m.replace(a, b)
    m = un(m, ' rouge quand elle est renvoyée au client.', '.', '+') if ' rouge quand elle est renvoyée au client.' in m else m
    m = m.replace(', rouge quand elle est renvoyée au client', '')
    m = m.replace(' sur un point pour en ajouter une à ce mois.', '.').replace(', sur un point pour en ajouter une à ce mois', '')
    m = m.replace(', avec leurs gestes', '')
    # la ligne renvoyée par un comptable devient une charge validée
    m, k = re.subn(r'<span aria-hidden="true" class="piliqi-charges__case piliqi-charges__case--renvoyee">↩</span>Renvoyée au client</span><small class="chx-bad">.*?</small>',
                   '<span aria-hidden="true" class="piliqi-charges__case piliqi-charges__case--validee">✓</span>Validée</span><small>Validée par E. Collin</small>', m, flags=re.S)
    assert k == 1
    m = re.sub(r'<span><span aria-hidden="true" class="piliqi-charges__case piliqi-charges__case--renvoyee">↩</span>Renvoyée au client</span>', '', m)
    m = m.replace('piliqi-charges__case--renvoyee">↩', 'piliqi-charges__case--validee">✓').replace('piliqi-charges__case--renvoyee', 'piliqi-charges__case--validee')
    m = m.replace('Renvoyée au client', 'Validée')
    m = m.replace('data-case="renvoyee"', 'data-case="validee"')
    m = re.sub(r'(<button [^>]*class="piliqi-charges__case piliqi-charges__case--validee"[^>]*>)↩(</button>)', r'\1✓\2', m)
    m = m.replace('sans ses chiffres,.', 'sans ses chiffres.').replace('ouvrir ses charges,.', 'ouvrir ses charges.')
    assert '↩' not in m and ',.' not in m
    # la charge Fournitures reste à valider : les compteurs du modèle restent justes
    m, k = re.subn(r'<button aria-label="Fournitures, novembre 2027 : Validée"[^>]*>✓</button>',
                   lambda q: q.group(0).replace('Validée', 'À valider').replace('case--validee', 'case--a_valider').replace('data-case="validee"', 'data-case="a_valider"').replace('>✓<', '>!<'), m)
    assert k == 1

    def fournitures(q):
        x = q.group(0)
        x = un(x, 'case--validee">✓</span>Validée</span><small>Validée par E. Collin</small>', 'case--a_valider">!</span>À valider</span>', 1, 'état')
        return x

    m, k = re.subn(r'<tr class="chx-r" data-charge="pc36">.*?</tr>', fournitures, m, flags=re.S)
    assert k == 1
    m = un(m, '<dt>À valider</dt><dd class="v pc-wa">5</dd>', '<dt>À valider</dt><dd class="v pc-wa">6</dd>', 1, 'compteur')
    # aucun ajout : les points ne sont plus des boutons
    m = re.sub(r'<button aria-label="([^"]*?), ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout"[^>]*>·</button>',
               lambda q: '<span class="piliqi-charges__rien" aria-label="%s">·</span>' % q.group(1), m)
    assert 'data-a="chadd" data-d="0641" data-m="soc" data-ty' not in m
    m = re.sub(r'<div class="pc-actions" data-gestes-des-charges="">.*?</div>', '', m, count=1, flags=re.S)
    m = re.sub(r'<button class="fi-btn gray sm" data-a="chsc"[^>]*>(?:(?!</button>).)*</button>', '', m, flags=re.S)
    m = re.sub(r'<button aria-label="Supprimer" class="chx-ib danger"[^>]*>(?:(?!</button>).)*</button>', '', m, flags=re.S)
    i = m.index('<section class="fi-sec"><div class="sh2"><div class="tt"><h3>La TVA du mois</h3>')
    j = m.index('</div></main>')
    m = m[:i] + m[j:]
    return m


main101 = F_E101[F_E101.index('<main'):F_E101.index('</main>') + 7]
main_ch = charges_boulangerie(main101)
bandeau = ('<div class="pile-m5">' + alerte('« Charges » n’est plus dans votre abonnement : vos charges, notes de frais et indemnités restent lisibles et se téléchargent. Rien de nouveau ne s’y ajoute.')
           + boutons(('principal', 'Ajouter cette fonction')) + '</div>')
main_c20 = un(main_ch, '<div class="fi-stack">', '<div class="fi-stack">' + bandeau, 1)
poser('C20-charges-apres-retrait', page(F_E101, 'Charges en lecture seule après son retrait', 'soc', hn(F_E101, EC_, nav_boul('Charges'), badge='1'), [
    '« Charges » en lecture seule après son retrait : charges, notes de frais et indemnités déjà faites restent lisibles et se téléchargent, sans ajout ni geste (abonnements-formules.md l. 44).',
    'le bandeau dit l’état et « Ajouter cette fonction » ouvre « Changer vos fonctions et vos options » sur « Charges » (abonnements-formules.md l. 31 et l. 44).',
    'retirée avec « TVA en temps réel », « Charges » ne se retirant pas tant qu’elle est prise : la section « La TVA du mois » ne se montre plus (abonnements-formules.md l. 44 ; place du message : décision de Claude, option recommandée).',
    'refus : ajouter une charge est refusé avec « « Charges » n’est pas dans votre abonnement. », sans rien écrire (abonnements-formules.md l. 31).',
    'état illustratif : les montants du modèle, sans cabinet ni renvoi, la société n’ayant pas « Votre comptable » (abonnements-formules.md l. 30).'], main_c20, css='.chx-r .chx-et{min-width:172px}.chx-r .chx-et .piliqi-charges__etat{display:flex;white-space:normal}'))

# charges de janvier 2028
tuiles = ('<dl class="piliqi-charges__tuiles pc-totaux" data-totaux-de-l-annee="2028"><div class="piliqi-charges__tuile"><dt>Charges validées en 2028</dt><dd class="v">0,00 €</dd><dd class="s">Hors taxes · aucune charge validée</dd></div>'
          '<div class="piliqi-charges__tuile"><dt>TVA récupérée</dt><dd class="v">0,00 €</dd><dd class="s">Sur les charges validées</dd></div>'
          '<div class="piliqi-charges__tuile"><dt>À valider</dt><dd class="v pc-wa">%s</dd><dd class="s">%s</dd></div></dl>')
filtres = ('<div class="pc-filt"><label class="fi-fld"><span class="lb">Période</span><span class="fi-in"><select><option selected="">Année 2028</option><option>Année 2027</option></select></span></label>'
           '<label class="fi-fld"><span class="lb">Vue</span><span class="fi-in"><select><option selected="">Toutes les charges</option><option>À valider</option></select></span></label>'
           '<label class="fi-fld"><span class="lb">Établissement</span><span class="fi-in"><select><option selected="">Toute la société et tous les établissements</option><option>Boulangerie des Quais · Lyon 2e</option><option>Boulangerie des Quais · Villeurbanne</option></select></span></label></div>')
FOUR_B = 'Station du Canal'


def charges_2028(ligne, nb, sous, extra='', avant=''):
    tete = ('<thead><tr><th>État</th><th>Type et date</th><th>Fournisseur et n°</th><th>Établissement</th><th class="r">TTC</th><th class="r">TVA déductible</th><th>Gestes</th></tr></thead>')
    corps = '<tbody>%s</tbody>' % ligne
    liste = sec('Charges de janvier 2028', '<div class="pg-tw"><table class="pg-t pc-t">%s%s</table></div>' % (tete, corps))
    return ('<main class="main" id="main"><header class="fi-hd"><div class="tt"><h1>Charges</h1></div></header><div class="fi-stack">%s%s%s'
            '<div class="pc-actions">%s</div>%s</div></main>') % (avant, tuiles % (nb, sous), filtres, extra, liste)


ligne_charge = lambda geste: (
    '<tr class="chx-r"><td class="chx-et"><span class="piliqi-charges__etat"><span aria-hidden="true" class="piliqi-charges__case piliqi-charges__case--a_valider">!</span>À valider</span><small>Pièce du fournisseur manquante</small></td>'
    '<td class="chx-d pcl-ty" data-l="Type et date"><b>Carburant</b><small>Pièce du 08/01/2028</small></td><td class="chx-four" data-l="Fournisseur et n°"><b>%s</b><small>N° SC-0092114</small></td>'
    '<td class="chx-d" data-l="Établissement">Boulangerie des Quais · Lyon 2e</td><td class="r chx-ttc" data-l="TTC"><b>84,00 €</b></td><td class="r chx-d" data-l="TVA déductible">0,00 € sur 14,00 €</td><td class="chx-a">%s</td></tr>') % (FOUR_B, geste)

CSS_CH = ('.pc-t{min-width:0}.pc-t td small{display:block}@media (min-width:641px){.pc-t th,.pc-t td{padding-left:7px;padding-right:7px;vertical-align:top}'
          '.pc-t th{white-space:normal}.pc-t .chx-a .fi-btn{display:flex;justify-content:center;margin:0 0 6px;white-space:nowrap}}')
sans_ligne = '<tr class="chx-r"><td colspan="7" class="pg-gris">Aucune charge en janvier 2028.</td></tr>'
# modèle de la fenêtre « Ajouter une charge »
F_ADD = lire(M1 + '10-E10.1-ajouter-une-charge-carburant.html')
voile = F_ADD[F_ADD.index('<div class="voile voile--centre voile--maquette">'):F_ADD.index('</body>')]
voile = voile[:voile.rindex('</div>')] if voile.rstrip().endswith('</div></div></div>') else voile
for a, b in (('value="Station du Port"', 'value="%s"' % FOUR_B), ('value="02/12/2027"', 'value="08/01/2028"'), ('value="Décembre 2027"', 'value="Janvier 2028"')):
    voile = voile.replace(a, b)
for a, b in (('value="SP-55120"', 'value="SC-0092114"'), ('value="17,50"', 'value="70,00"'), ('value="3,50"', 'value="14,00"'), ('value="21,00"', 'value="84,00"')):
    voile = un(voile, a, b, '+', 'fenêtre')
voile = un(voile, 'value="2,80"', 'value="11,20"', 1, 'proposée')
assert not any(x in voile for x in ('2,80', '17,50', '3,50', '21,00'))
voile = un(voile, '<option value="PAR">Paris 11e · Oberkampf</option><option selected="" value="MTR">Montreuil · Croix-de-Chavaux</option><option value="VIN">Vincennes · Château</option>',
           '<option selected="" value="LY2">Boulangerie des Quais · Lyon 2e</option><option value="VIL">Boulangerie des Quais · Villeurbanne</option>', 1)
voile, k = re.subn(r'<label class="fi-fld">(?=(?:(?!</label>).)*<option selected="" value="LY2">)', '<label class="fi-fld full">', voile, flags=re.S)
assert k == 1
voile = re.sub(r'<datalist id="dl-four">.*?</datalist>', '<datalist id="dl-four"><option value="Station du Port"></option><option value="Foncière des Quais"></option></datalist>', voile, flags=re.S)
voile = re.sub(r'<optgroup label="Types de la société">.*?</optgroup>', '', voile, flags=re.S)
voile = voile.replace('le comptable fixe le mois définitif.', 'il se confirme à la validation.')
i = voile.index('<div class="fi-rep-i" data-ligne="1">')
j = voile.index('<button class="fi-lk" data-a="chgladd"')
seconde = voile[i:j]
assert '25,00' in seconde and seconde.endswith('</label></div></div></div>'), seconde[-200:]
voile = voile[:i] + '</div>' + voile[j:]
voile = un(voile, 'Enregistrer (à valider par le comptable)', 'Enregistrer (à valider)', 1, 'bouton')
assert 'comptable' not in voile and '30,00' not in voile
MSG_PLEINE = 'Ce fichier n’a pas été enregistré : la place des documents déposés de la société est pleine. Rien ne s’efface.'
refus = ('<div class="pile-m5" style="margin-top:8px">' + alerte(MSG_PLEINE + '<br>Il reste 2,1 Mo ; cet envoi pèse 4,2 Mo.', 'danger')
         + boutons(('principal', 'Ajouter « Stockage »')) + '</div>')
voile, k = re.subn(r'(<div class="fi-fld full"><span class="lb">La pièce \(PDF, JPEG ou PNG\)</span><label class="fi-file">.*?</label><span class="hp">.*?</span>)', lambda q: q.group(1) + refus, voile, count=1, flags=re.S)
assert k == 1
main_c23b = charges_2028(sans_ligne, '0', 'aucune charge', extra='')
poser('C23b-depot-refuse-place-pleine-espace-de-la-societe', page(F_ADD, 'Dépôt d’une pièce refusé, place pleine', 'soc', hn(F_ADD, EC_, nav_boul('Charges'), badge='1'), [
    'Dépôt d’une pièce refusé, place pleine, dans l’espace de la société, le 10/01/2028 : la fenêtre « Ajouter une charge » dit le refus, la place qui reste et le poids de l’envoi, avec « Ajouter « Stockage » » (place-des-documents.md l. 18 ; abonnements.md l. 37).',
    '« Ajouter « Stockage » » ouvre « Changer vos fonctions et vos options » sur « Stockage » ; la charge reste à valider, sans TVA déduite (place-des-documents.md l. 19).',
    'vide, administrateur de tous les établissements (état illustratif) : le même message et la même place, sans bouton, avec « Seul le propriétaire change les fonctions et les options. » (place-des-documents.md l. 18).',
    'refus, autre compte qui dépose deux fichiers (état illustratif) : « Ces fichiers n’ont pas été enregistrés pour le moment. Rien ne s’efface. Demandez au propriétaire. », sans la place (place-des-documents.md l. 18).'],
    main_c23b, apres=voile, css_de=(('pc-', F_E101), ('chx-', F_E101)), css=CSS_CH))

main_c27 = charges_2028(ligne_charge('<button class="fi-btn gray sm" type="button">Déposer la pièce</button> <button class="fi-btn gray sm" type="button" disabled>Valider</button>'), '1', 'dont 1 sans sa pièce',
                        extra='', avant=alerte('Cette charge attend sa pièce : elle ne se valide pas et sa TVA n’est pas déduite tant que la pièce n’est pas déposée.', 'attention'))
poser('C27-charge-en-attente-de-sa-piece', page(F_E101, 'Charge en attente de sa pièce', 'soc', hn(F_E101, EC_, nav_boul('Charges'), badge='1'), [
    'Charge en attente de sa pièce, le 10/01/2028, après le refus de sa pièce faute de place : elle reste « À valider », sans TVA déduite, jusqu’au dépôt de sa pièce (place-des-documents.md l. 19).',
    '« Valider » reste fermé sans pièce : valider est refusé (place-des-documents.md l. 19).',
    'la charge est celle de la fenêtre refusée de l’état précédent : même fournisseur, même montant, même date (place-des-documents.md l. 18).'], main_c27, css=CSS_CH))

# ------------------------------------------------------------------ C21 : CA3 notées
F_E310 = lire(M1 + '03-E3.10-tva-societe-jour-de-depot-non-saisi.html')
ca3 = F_E310[F_E310.index('<main'):F_E310.index('</main>') + 7]
decl = re.search(r'<section class="card"><div class="ch"><h3>Déclarations de TVA 2027</h3>.*?</section>', ca3, re.S).group(0)
decl = un(decl, 'Déclarations de TVA 2027', 'Déclarations de TVA notées en 2027', 1)
decl = re.sub(r' title="Accusé de réception n° TVA-0633-[\d-]+"', '', decl)
decl = decl.replace('<span class="sr">Déposée</span></span></td>', '<span class="sr">Déposée</span></span> <button class="fi-btn gray sm" type="button">Télécharger</button></td>')
main_c21 = ('<main class="main" id="main"><header class="ph"><div class="pht"><h1>TVA</h1><p class="sub">SARL Boulangerie des Quais · déclarations de TVA notées, en lecture seule.</p></div></header>'
            '<div class="pile-m5">%s%s%s</div></main>') % (
    alerte('« TVA en temps réel » n’est plus dans votre abonnement : vos déclarations notées restent lisibles et se téléchargent ; PILIQI n’estime plus la TVA du mois et rien ne se note.'),
    boutons(('principal', 'Ajouter cette fonction')), decl)
poser('C21-tva-apres-retrait', page(F_E310, 'CA3 notées après le retrait de la TVA en temps réel', 'soc', hn(F_E310, EC_, nav_boul('TVA'), badge='1'), [
    'CA3 notées lisibles après le retrait de « TVA en temps réel » : les seules déclarations déjà notées, sans TVA du mois ni ligne préparée (abonnements-formules.md l. 44).',
    '« Ajouter cette fonction » rouvre la page « TVA » entière (abonnements-formules.md l. 31).',
    'vide : sans aucune CA3 notée, la page « TVA » se cache du menu (abonnements-formules.md l. 30 et l. 44).',
    'refus : noter une CA3 est refusé avec « « TVA en temps réel » n’est pas dans votre abonnement. », sans rien écrire (abonnements-formules.md l. 31).',
    '« Charges », prise pour elle-même, reste (abonnements-formules.md l. 44).'], main_c21, css_de=(('barre-boutons', F_N111), ('pile-m5', F_N111))))

# ------------------------------------------------------------------ C22 : comptabilité en lecture seule
F_E116 = lire(M1 + '11-E11.6-comptabilite-tenue-dans-piliqi.html')
entrees = ''.join('<button class="ni" data-a="go" type="button">%s<span class="nl">%s</span></button>' % (
    svg_de(F_M, r'<span class="nl">%s</span>' .replace('<span', '(<svg(?:(?!</svg>).)*</svg>)<span') % re.escape(x)), x)
    for x in ('Tenue de l’exercice', 'Écritures', 'Grand livre', 'Balance', 'Fichier des écritures'))
nb = nav_boul()
nb = un(nb, '<span class="nl">Télécharger les documents</span></button>', '<span class="nl">Télécharger les documents</span></button>', 1)
i = nb.index('<span class="nl">TVA</span></button>') + len('<span class="nl">TVA</span></button>')
nb = nb[:i] + '<div class="ng">Comptabilité</div>' + entrees.replace('class="ni" data-a="go" type="button"', 'class="ni" data-a="go" type="button"') + nb[i:]
nb = un(nb, '<span class="nl">Tenue de l’exercice</span>', '<span class="nl">Tenue de l’exercice</span>', 1)
nb = nb.replace('class="ni" data-a="go" type="button">' + svg_de(F_M, r'(<svg(?:(?!</svg>).)*</svg>)<span class="nl">Tenue de l’exercice</span>'), 'class="ni on" data-a="go" type="button">' + svg_de(F_M, r'(<svg(?:(?!</svg>).)*</svg>)<span class="nl">Tenue de l’exercice</span>'), 1)
pastille = lambda g, t: '<span class="pastille pastille--%s pastille--petite"><span class="pastille__point"></span>%s</span>' % (g, t)
ex = sec('Exercice en cours', il([('Période', 'Du 01/01/2028 au 31/12/2028'), ('Tenue', pastille('neutre', 'Tenue hors de PILIQI par mon expert-comptable'))]) +
         '<p class="pg-gris">Les écritures de vos documents continuent et s’exportent au format du FEC.</p>' + boutons(('secondaire', 'Exporter au format du FEC')))
tenus = sec('Exercices et mois tenus', table(['Période', 'Tenue', 'Mois figés', 'Documents'], [
    ['01/01/2027 au 31/12/2027', pastille('ok', 'Tenue dans PILIQI'), 'Janvier à décembre 2027', '<button class="fi-btn gray sm" type="button">Grand livre</button> <button class="fi-btn gray sm" type="button">Balance</button> <button class="fi-btn gray sm" type="button">Écritures</button>']]))
main_c22 = ('<main class="main" id="main"><header class="ph"><div class="pht"><h1>Comptabilité</h1><p class="sub">En lecture seule.</p></div></header><div class="fi-stack"><div class="pile-m5">%s%s</div>%s%s</div></main>') % (
    alerte('« Comptabilité » n’est plus dans votre abonnement : vos exercices et vos mois tenus se lisent et se téléchargent ; rien ne s’y saisit.'),
    boutons(('principal', 'Ajouter cette fonction')), ex, tenus)
poser('C22-comptabilite-apres-retrait', page(F_E116, 'Comptabilité en lecture seule après son retrait', 'soc', hn(F_E116, EC_, nb, badge='1'), [
    '« Comptabilité » en lecture seule après son retrait : les exercices et les mois tenus avant se lisent et se téléchargent, et l’exercice en cours devient « Tenue hors de PILIQI par mon expert-comptable » le jour où le retrait prend effet (abonnements-formules.md l. 44).',
    'l’entrée reste au menu tant qu’il y a à lire ; les écritures des documents continuent et s’exportent au format du FEC, la double authentification redemandée (abonnements-formules.md l. 30 et l. 44).',
    'refus : saisir une écriture, lettrer, rapprocher, clôturer ou produire le FEC conforme sont refusés (abonnements-formules.md l. 44).',
    'état illustratif : la société est supposée avoir pris « Comptabilité » pour l’exercice 2027 et l’avoir retirée au 01/01/2028 (décision de Claude, option recommandée).'], main_c22))

# ------------------------------------------------------------------ C23 : panneau, place pleine
F_E56 = lire(M1 + '05-E5.6-joindre-la-facture.html')
corps = F_E56[F_E56.index('<main'):F_E56.index('</body>')]
main_56 = corps[:corps.index('</main>') + 7]
voile56 = corps[corps.index('<div class="voile'):]
voile56 = voile56[:voile56.rindex('</div>')] if voile56.rstrip().endswith('</div></div></div>') else voile56
tout = main_56 + '\x00' + voile56
for a, b in (('ACH-MTR-2027-000092', 'ACH-LY2-2028-000004'), ('Distrimobile France', 'Emballages du Rhône'), ('BL-4471', 'BL-2201'), ('01/12/2027', '07/01/2028'),
             ('03/12/2027', '08/01/2028'), ('DM-2027-12-0517', 'ER-2028-0017'), ('H. Perrin', 'E. Collin'), ('SMS-A15', 'EMB-SAC'), ('Smartphone Galaxy A15 128 Go', 'Sacs kraft, carton de 1 000'),
             ('SMS-RN13', 'EMB-BOI'), ('Smartphone Redmi Note 13', 'Boîtes à pâtisserie, carton de 500'), ('SUP-VOIT', 'EMB-GOB'), ('Support voiture magnétique', 'Gobelets et couvercles, paquet de 100'),
             ('décembre 2027', 'janvier 2028'), ('MTR', 'LY2')):
    tout = tout.replace(a, b)
main_56, voile56 = tout.split('\x00')
main_56 = un(main_56, '<dt>Pièce du fournisseur</dt><dd>À recevoir</dd>', '<dt>Pièce du fournisseur</dt><dd>Manquante</dd>', 1)
main_56 = re.sub(r'<div class="alerte alerte--info" role="status">.*?</div></div>', lambda q: alerte('Pièce du fournisseur manquante : le stock est entré ; la TVA ne compte pas tant que la facture n’est pas jointe.'), main_56, count=1, flags=re.S)
voile56 = un(voile56, 'PDF ou photo : votre cabinet comptable en a besoin pour la déduction de la TVA.', 'PDF ou photo : la TVA ne se déduit qu’avec la facture.', 1)
refus56 = ('<div class="pile-m5">' + alerte(MSG_PLEINE + '<br>Ajoutez « Stockage » dans l’espace de la société, page « Abonnement ».', 'danger') + '</div>')
voile56 = un(voile56, '<div class="depot">', refus56 + '<div class="depot">', 1)
poser('C23-depot-refuse-place-pleine', page(F_E56, 'Dépôt d’une pièce refusé, place pleine', 'etab', hn(F_E56, EC_, nav_panel('B', 'Factures d’achat'), etab=True), [
    'Dépôt d’une pièce d’une facture d’achat refusé, place pleine, dans le panneau de « Boulangerie des Quais · Lyon 2e », le 10/01/2028 : le message, puis où ajouter « Stockage », sans aucun chiffre de la place ni bouton (place-des-documents.md l. 18 ; abonnements.md l. 37).',
    'l’achat reste validé, la pièce du fournisseur manquante (place-des-documents.md l. 19).',
    'vide, administrateur qui a accès à tous les établissements (état illustratif) : le même message avec « Seul le propriétaire change les fonctions et les options. », sans chiffre ni bouton (place-des-documents.md l. 18).',
    'refus, autre compte qui dépose deux fichiers (état illustratif) : « Ces fichiers n’ont pas été enregistrés pour le moment. Rien ne s’efface. Demandez au propriétaire. », sans parler de la place (place-des-documents.md l. 18).',
    'données de l’état : société, établissement, compte et fournisseur sont ceux de Boulangerie des Quais ; le modèle ne donne que la mise en page (décision de Claude, option recommandée).'],
    main_56, apres=voile56))

# ------------------------------------------------------------------ C24, W30 : « À faire »
def afaire_page(ident, titre, qui, societe, n, cartes, lignes, base=F_E66):
    poser(ident, page(base, titre, 'soc', hn(base, qui, n, badge='1'), lignes,
                      tableau_de_bord(societe, qui[0], qui[1], qui[2], societe, cartes)))


afaire_page('C24-a-faire-place-a-80', '« À faire » : place des documents à 80 %', EC_, 'BOULANGERIE DES QUAIS', nav_boul('Tableau de bord'), [
    afaire('Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s’efface.', 'À faire', 'attention', [('principal', 'Ajouter « Stockage »')])], [
    '« À faire » de l’espace de la société : la place des documents déposés à 80 %, le 13/12/2027 (place-des-documents.md l. 21).',
    'la cloche porte la même entrée (place-des-documents.md l. 21).',
    'vide : sous 80 % de la place, aucune entrée (place-des-documents.md l. 21).',
    'refus : l’administrateur de tous les établissements lit la même entrée sans bouton, avec « Seul le propriétaire change les fonctions et les options. » (place-des-documents.md l. 21).'])
afaire_page('W30-alerte-place-pleine-envoi-du-comptable', 'Alerte : place pleine née d’un envoi du comptable', EC_, 'BOULANGERIE DES QUAIS', nav_boul('Tableau de bord'), [
    afaire('La place de vos documents déposés est pleine : vos prochains dépôts seront refusés ; ceux de votre comptable continuent. Rien ne s’efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite.',
           'Urgent', 'danger', [('principal', 'Ajouter « Stockage »')])], [
    'Alerte née d’un envoi du comptable qui porte la place à 1 Go avant tout envoi refusé, le 10/01/2028 (chemin illustratif) : l’« À faire » et la cloche de l’espace de la société (place-des-documents.md l. 21).',
    'les dépôts du comptable continuent ; ceux de la société sont refusés jusqu’à l’ajout de « Stockage » (place-des-documents.md l. 21).',
    'refus : l’administrateur de tous les établissements lit la même alerte sans bouton (place-des-documents.md l. 21).'])
nav_me = avec_abonnement(nav(F_E66, 'Tableau de bord'))
afaire_page('W30-alerte-fin-de-stockage', 'Alerte : « Stockage » a pris fin', SH, 'MOBILE EXPRESS', nav_me, [
    afaire('« Stockage » a pris fin : vos documents déposés occupent 1,4 Go pour 1 Go compris ; vos nouveaux dépôts sont refusés. Rien ne s’efface.', 'Urgent', 'danger', [('principal', 'Ajouter « Stockage »')])], [
    'Alerte : « Stockage » a pris fin et la place prise dépasse la place comprise, le 01/01/2028 : l’« À faire » et la cloche de l’espace de la société (place-des-documents.md l. 21 et l. 23).',
    'le bandeau de la page « Abonnement » et l’e-mail disent la même phrase (place-des-documents.md l. 21).',
    'vide : à la fin de « Stockage », sous 80 % aucune alerte ; entre 80 % et la place comprise, l’alerte à 80 % (place-des-documents.md l. 21).',
    'refus : l’administrateur de tous les établissements lit la même alerte, sans bouton, avec « Seul le propriétaire change les fonctions et les options. » ; tout autre compte n’a aucune alerte et, à un dépôt, « Ces fichiers n’ont pas été enregistrés pour le moment. Rien ne s’efface. Demandez au propriétaire. » (place-des-documents.md l. 18 et l. 21).'])

# ------------------------------------------------------------------ C25 : trésorerie sans TVA
F_E104 = lire(M1 + '10-E10.4-tresorerie.html')
onglets = re.search(r'<nav aria-label="Trésorerie" class="tabs">.*?</nav>', F_E104, re.S).group(0)
tuile = lambda t, v, s: '<div class="tile"><div class="tl">%s</div><div class="tv">%s</div><div class="ts">%s</div></div>' % (t, v, s)
main_c25 = ('<main class="main" id="main"><header class="ph"><div class="pht"><h1>Trésorerie</h1><p class="sub">Ce que la société a, ce qu’elle doit encaisser et payer, et les grosses sorties à venir.</p></div></header>'
            '<div style="margin-bottom:16px">%s</div><div class="tiles">%s%s%s</div><div class="grid g2"><section class="card"><div class="ch"><h3>À encaisser et à payer</h3></div><ul class="kv">'
            '<li><span>Factures à encaisser</span><b>9 624,00 €</b></li><li><span>Fournisseurs à payer</span><b>17 566,80 €</b></li></ul></section>'
            '<section class="card"><div class="ch"><h3>Les échéances que PILIQI connaît</h3></div><ul class="ech"><li><span class="edt"><b>15</b><small>déc.</small></span><span class="et"><b>CFE 2027 (solde)</b><small>Échéance notée par la société · avis-cfe-2027.pdf</small></span><span class="ea"><b class="amt">2 940 €</b><span class="chip">Notée</span></span></li></ul></section></div>'
            '<div class="clair"><span class="clair-k">En clair</span><span>Les montants viennent des relevés que la société importe et des documents de ses établissements, lus dans leurs tables de totaux.</span></div></main>') % (
    onglets, tuile('Banque', '198 490 €', 'Solde au dernier relevé, le 02/12/2027'), tuile('Caisses', '3 284 €', 'Espèces des caisses à déposer'),
    tuile('Cartes en cours', '0 €', 'Remises de carte bancaire non encore créditées'))
nm = avec_abonnement(nav(F_M, None, oter=('TVA',)))
i = nm.rindex('</nav>')
ico_t = svg_de(F_E104, r'(<svg(?:(?!</svg>).)*</svg>)<span class="nl">Trésorerie</span>')
nm = nm[:i] + '<div class="ng">Finances</div><button class="ni on" data-a="go" type="button">%s<span class="nl">Trésorerie</span></button>' % ico_t + nm[i:]
nm = nm.replace('class="ni on"', 'class="ni"')
nm = nm.replace('class="ni" data-a="go" type="button">%s<span class="nl">Trésorerie' % ico_t, 'class="ni on" data-a="go" type="button">%s<span class="nl">Trésorerie' % ico_t)
poser('C25-tresorerie-sans-tva', page(F_E104, 'Trésorerie sans la TVA en temps réel', 'soc', hn(F_E104, AM, nm, badge='1'), [
    '« Trésorerie » sans « TVA en temps réel » : banque, espèces, factures à encaisser et échéances notées, sans TVA estimée ni échéance de la CA3 (abonnements-formules.md l. 32).',
    'état illustratif : EI Studio Marchal, avec « Trésorerie » et sans « TVA en temps réel » ; avant le 16/11/2027, la société n’avait pas « Trésorerie » (décision de Claude, option recommandée).',
    'l’entrée « TVA » ne se montre pas au menu (abonnements-formules.md l. 30).',
    'les montants sont ceux du modèle, à titre illustratif (donnees-fixes-des-images.md).'], main_c25))

if __name__ == '__main__':
    INTERDITS = {'RL': ('Haddad', 'Mobile Express', 'MOBILE EXPRESS', '005 569 900', 'Perrin', 'Montreuil', 'MTR', 'Oberkampf', 'Vincennes', 'Ferrand', 'Lebrun')}
    for p, s in PAGES.items():
        hors = ns['SKIP'].sub('', s)
        if 'W30-alerte-fin-de-stockage' not in p:
            for x in INTERDITS['RL']:
                assert x not in hors, (p, x, hors[max(0, hors.find(x) - 200):hors.find(x) + 100])
        else:
            for x in ('Perrin', 'Montreuil', 'MTR', 'Oberkampf', 'Vincennes', 'Ferrand', 'Lebrun'):
                assert x not in hors, (p, x, hors[max(0, hors.find(x) - 200):hors.find(x) + 100])
        import os
        if not os.path.exists(EC + p) or open(EC + p, encoding='utf-8').read() != s:
            open(EC + p, 'w', encoding='utf-8').write(s)
            print('écrit', p.split('24-')[1])
    print(len(PAGES), 'pages')
