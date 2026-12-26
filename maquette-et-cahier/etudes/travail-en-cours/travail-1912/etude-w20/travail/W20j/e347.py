import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
DEPS = {
 'E347': ('images-module-1d/images-module-24-E24.5-creation-derniere-etape-apres-la-validation.html', 'N24.5-liste-etablissements-maison-ferrand-avec-nouvel'),
 'E348': ('images-module-1d/images-module-24-E24.5-creation-derniere-etape-avant-la-validation.html', 'N24.5-liste-etablissements-maison-ferrand-avec-nouvel-2'),
 'E349': ('images-module-1d/images-module-24-E24.5-fermer-un-etablissement-fenetre.html', 'N24.5-liste-etablissements-maison-ferrand-apres-fermet'),
 'E350': ('images-module-1d/images-module-24-E24.5-rouvrir-un-etablissement-fenetre.html', 'N24.5-liste-etablissements-maison-ferrand-apres-reouve'),
}
BASE = 'images-module-1d/images-module-24-E24.5-fermer-un-etablissement-fenetre.html'
def base():
    s = retire_voile(lire(BASE))
    s = s.replace(' inert=""', '').replace('<details class="menu-gestes" open="">', '<details class="menu-gestes">')
    return nettoie(s)
def carte(s, code):
    i = s.find('aria-label="Code %s"' % code); a = s.rfind('<article', 0, i); b = s.find('</article>', i) + len('</article>')
    return a, b, s[a:b]
def chiffres(s, ouverts, total, fermes, sirene):
    s = rep(s, '<span class="chiffre__libelle">Ouverts</span><span class="chiffre__valeur">4</span><span class="chiffre__detail">sur 5 établissements</span>', '<span class="chiffre__libelle">Ouverts</span><span class="chiffre__valeur">%d</span><span class="chiffre__detail">sur %d établissements</span>' % (ouverts, total))
    s = rep(s, '<span class="chiffre__libelle">Fermés</span><span class="chiffre__valeur">1</span>', '<span class="chiffre__libelle">Fermés</span><span class="chiffre__valeur">%d</span>' % fermes)
    s = rep(s, '<span class="chiffre__valeur">4<small>sur 4</small></span><span class="chiffre__detail">ouverts vérifiés</span>', '<span class="chiffre__valeur">%d<small>sur %d</small></span><span class="chiffre__detail">ouverts vérifiés</span>' % (sirene, sirene))
    s = rep(s, 'Tout <span class="filtre__nombre">5</span>', 'Tout <span class="filtre__nombre">%d</span>' % total)
    s = rep(s, 'Ouverts <span class="filtre__nombre">4</span>', 'Ouverts <span class="filtre__nombre">%d</span>' % ouverts)
    s = rep(s, 'Fermés <span class="filtre__nombre">1</span>', 'Fermés <span class="filtre__nombre">%d</span>' % fermes)
    return s
def ferme(s, code, nom, date):
    a, b, c = carte(s, code)
    g0, g1, g = carte(s, 'GUS')
    pas_ferme = re.search(r'<span class="pastille pastille--attention pastille--petite">.*?Fermé temporairement</span>', g, re.S).group(0)
    meta_ferme = re.search(r'<span><svg[^>]*><circle cx="12" cy="12" r="9"></circle><path d="M10 9v6M14 9v6"></path></svg>Fermé le [^<]*</span>', g, re.S).group(0)
    menu_g = re.search(r'<div class="menu-gestes__liste" role="menu">.*?</div></details>', g, re.S).group(0)
    c = rep(c, 'class="carte-etab">', 'class="carte-etab carte-etab--fermee">')
    c = rep(c, 'class="code-etab">', 'class="code-etab code-etab--gris">')
    c = re.sub(r'<span class="pastille pastille--info pastille--petite"><span class="pastille__point"></span>Ouvert</span>', pas_ferme, c, count=1)
    c = re.sub(r'<span class="carte-etab__meta-ok">.*?Sirene vérifié</span>', meta_ferme.replace('24/10/2027', date), c, count=1, flags=re.S)
    c = re.sub(r'<div class="menu-gestes__liste" role="menu">.*?</div></details>', lambda m: menu_g, c, count=1, flags=re.S)
    assert 'Fermé temporairement' in c and date in c and 'Rouvrir' in c
    return s[:a] + c + s[b:]
def ouvre(s, code):
    a, b, c = carte(s, code)
    m0, m1, m = carte(s, 'MAR')
    pas = '<span class="pastille pastille--info pastille--petite"><span class="pastille__point"></span>Ouvert</span>'
    meta_ok = re.search(r'<span class="carte-etab__meta-ok">.*?Sirene vérifié</span>', m, re.S).group(0)
    menu_m = re.search(r'<div class="menu-gestes__liste" role="menu">.*?</div></details>', m, re.S).group(0)
    c = rep(c, 'class="carte-etab carte-etab--fermee">', 'class="carte-etab">')
    c = rep(c, 'class="code-etab code-etab--gris">', 'class="code-etab">')
    c = re.sub(r'<span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>Fermé temporairement</span>', pas, c, count=1)
    c = re.sub(r'<span><svg[^>]*><circle cx="12" cy="12" r="9"></circle><path d="M10 9v6M14 9v6"></path></svg>Fermé le [^<]*</span>', lambda mm: meta_ok, c, count=1, flags=re.S)
    c = re.sub(r'<div class="menu-gestes__liste" role="menu">.*?</div></details>', lambda mm: menu_m, c, count=1, flags=re.S)
    assert 'Fermé temporairement' not in c and 'Rouvrir' not in c
    return s[:a] + c + s[b:]
def ajoute_cav(s):
    a, b, lyo = carte(s, 'LYO')
    c = lyo
    c = rep(c, 'aria-label="Lyon · Les Halles"', 'aria-label="Cave Ferrand · Terreaux"')
    c = rep(c, 'aria-label="Code LYO" class="code-etab">LYO', 'aria-label="Code CAV" class="code-etab">CAV')
    c = rep(c, '<h2 class="carte-etab__nom">Lyon · Les Halles</h2>', '<h2 class="carte-etab__nom">Cave Ferrand · Terreaux</h2>')
    c = rep(c, 'Lyon 3e · <span class="nombre-fixe">69383</span>', 'Lyon 1er · <span class="nombre-fixe">69381</span>')
    c = re.sub(r'<span class="pastille pastille--accent pastille--petite">.*?Établissement principal</span>', '', c, count=1, flags=re.S)
    c = rep(c, '007 788 995 00012', '007 788 995 00038')
    c = rep(c, '<span class="nombre-fixe">47.27H</span>', '<span class="nombre-fixe">47.25Y</span>')
    c = re.sub(r'<span><svg[^>]*>(?:(?!</svg>).)*</svg>3 comptes</span>', lambda m: m.group(0).replace('3 comptes', 'Aucun compte'), c, count=1, flags=re.S)
    assert 'Aucun compte' in c
    c = rep(c, 'Autres gestes : Lyon · Les Halles', 'Autres gestes : Cave Ferrand · Terreaux')
    m0, m1, m = carte(s, 'MAR')
    menu_m = re.search(r'<div class="menu-gestes__liste" role="menu">.*?</div></details>', m, re.S).group(0)
    c = re.sub(r'<div class="menu-gestes__liste" role="menu">.*?</div></details>', lambda mm: menu_m, c, count=1, flags=re.S)
    # à la fin de la grille
    i = s.find('</section>', s.find('class="grille-cartes"'))
    s = s[:i] + c + s[i:]
    s = rep(s, 'Métropole <span class="filtre__nombre">1</span>', 'Métropole <span class="filtre__nombre">2</span>')
    return s
def fin(s, ident, nom, titre_, flash_t, flash_x, bande_):
    s = flash(s, flash_t, flash_x)
    s = titre(s, titre_)
    s = marques_css(s)
    ecrire('images-module-24', nom, s)
    liens(ident, [])
BAND_VERIF = 'societe-et-etablissements.md l. 22'
# E347
s = base()
s = bande(s, [
 NOUV + 'Liste des établissements de Maison Ferrand avec le nouvel établissement créé, société validée : Cave Ferrand · Terreaux (CAV) est compté dès aujourd’hui (abonnements.md l. 34).',
 '<b>Ajout</b> · la carte de Cave Ferrand · Terreaux, ouvert, sans compte, Sirene vérifié ; les chiffres passent à 5 ouverts sur 6 et le filtre « Métropole » à 2 (abonnements.md l. 34).',
 '<b>Ajout</b> · « Dès son ouverture, cet établissement est compté dans votre abonnement » : 20,00 € HT par mois, au jour près, comme chaque établissement en plus de celui que comprend la formule (abonnements.md l. 34 ; abonnements-formules.md l. 33).',
])
s = ajoute_cav(s); s = chiffres(s, 5, 6, 1, 5)
fin(s, 'E347', DEPS['E347'][1], 'Liste des établissements : établissement créé', 'Établissement créé', 'Cave Ferrand · Terreaux (CAV) est créé. Il est compté dans votre abonnement dès son ouverture : 20,00 € HT par mois, au jour près, comme chaque établissement en plus de celui que comprend votre formule.', None)
# E348
s = base()
s = bande(s, [
 NOUV + 'Liste des établissements de Maison Ferrand avec le nouvel établissement créé, société à valider : Cave Ferrand · Terreaux (CAV) est créé et rien n’est facturé avant la validation de la société (abonnements.md l. 34).',
 '<b>Ajout</b> · la carte de Cave Ferrand · Terreaux, ouvert, sans compte, Sirene vérifié ; les chiffres passent à 5 ouverts sur 6 et le filtre « Métropole » à 2 (abonnements.md l. 34).',
 '<b>Ajout</b> · « Rien n’est facturé avant la validation de votre société. » (abonnements.md l. 23 et l. 34).',
])
s = ajoute_cav(s); s = chiffres(s, 5, 6, 1, 5)
fin(s, 'E348', DEPS['E348'][1], 'Liste des établissements : établissement créé, société à valider', 'Établissement créé', 'Cave Ferrand · Terreaux (CAV) est créé. Rien n’est facturé avant la validation de votre société.', None)
# E349
s = base()
s = bande(s, [
 NOUV + 'Liste des établissements de Maison Ferrand après la fermeture de Marigot : l’établissement est fermé temporairement, les fermés passent à 2 (societe-et-etablissements.md l. 22).',
 '<b>Ajout</b> · la carte de Marigot passe « Fermé temporairement », « Fermé le 03/12/2027 », avec « Rouvrir l’établissement » à la place de « Fermer l’établissement » ; les chiffres passent à 3 ouverts sur 5 et 2 fermés (societe-et-etablissements.md l. 22).',
 '<b>Ajout</b> · un établissement en plus se paie d’après ses périodes d’activité, s’arrêtant à sa fermeture : le 03/12/2027 est son dernier jour compté (abonnements.md l. 20).',
])
s = ferme(s, 'MAR', 'Marigot', '03/12/2027'); s = chiffres(s, 3, 5, 2, 3)
fin(s, 'E349', DEPS['E349'][1], 'Liste des établissements : après la fermeture de Marigot', 'Établissement fermé', 'Marigot · Boutique et location de voitures est fermé temporairement. Il n’est plus compté dans votre abonnement après le 03/12/2027.', None)
# E350
s = base()
s = bande(s, [
 NOUV + 'Liste des établissements de Maison Ferrand après la réouverture de Gustavia : l’établissement est de nouveau ouvert, les ouverts passent à 5 (societe-et-etablissements.md l. 22).',
 '<b>Ajout</b> · la carte de Gustavia passe « Ouvert », « Sirene vérifié », avec « Fermer l’établissement » ; les chiffres passent à 5 ouverts sur 5 et aucun fermé (societe-et-etablissements.md l. 22).',
 '<b>Ajout</b> · un établissement en plus se paie d’après ses périodes d’activité, reprenant à sa réouverture : il est de nouveau compté dès aujourd’hui, 20,00 € HT par mois, au jour près (abonnements.md l. 20).',
])
s = ouvre(s, 'GUS'); s = chiffres(s, 5, 5, 0, 5)
fin(s, 'E350', DEPS['E350'][1], 'Liste des établissements : après la réouverture de Gustavia', 'Établissement rouvert', 'Gustavia · Hôtel est rouvert. Il est de nouveau compté dans votre abonnement dès aujourd’hui : 20,00 € HT par mois, au jour près.', None)
