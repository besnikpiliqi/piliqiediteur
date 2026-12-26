import sys; sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20p')
from lib import *

DOS = 'images-module-1b'
SE = 'societe-et-etablissements.md'
CE = 'comptes-et-equipe.md'
N11 = 'images-module-1b/N1.1-etablissements-indiquer-comme-principal.html'
N12 = 'images-module-1b/N1.2-etablissements-changer-de-siret.html'
N13 = 'images-module-1b/N1.3-equipe-redonner-l-acces.html'
E13 = 'images-module-1d/images-module-1b-E1.3-fiche-etablissement-exploitation-du-fonds.html'


def base(chemin, voile=True):
    s = preparer_fenetre(nettoyer(lire(chemin)))
    if voile and '<div class="voile' in s:
        s = sans_voile(s)
    return fermer_menus(s)


def bandeau_main(s, texte):
    m = re.search(r'<main[^>]*>', s)
    assert m
    return s[:m.end()] + '<div style="margin:0 0 16px">' + alerte('ok', texte) + '</div>' + s[m.end():]


def menu_item(label, ton=''):
    return '<button class="menu-gestes__geste%s" role="menuitem" type="button">%s</button>' % (' menu-gestes__geste--%s' % ton if ton else '', label)


def carte_etab(s, nom):
    m = re.search(r'<article aria-label="%s" class="carte-etab">.*?</article>' % re.escape(nom), s, re.S)
    assert m, nom
    return m


# ------------------------------------------------------------------ E325 liste après le changement d'établissement principal
def e325():
    s = base(N11)
    s = titre(s, 'Établissements · nouvel établissement principal', 'PILIQI · module 1 · image proposée de la liste des établissements après le changement d’établissement principal.')
    a = carte_etab(s, 'Lyon · Les Halles'); x = a.group(0)
    pp = re.search(r'<span class="pastille pastille--accent pastille--petite">(?:(?!</span><).)*?</svg>Établissement principal</span>', x, re.S) or re.search(r'<span class="pastille pastille--accent pastille--petite">.*?Établissement principal</span>', x, re.S)
    marque = pp.group(0)
    x = x.replace(marque, '')
    lc = re.search(r'<button class="menu-gestes__geste" role="menuitem" type="button">(?:(?!</button>).)*?Changer de SIRET</button>', x, re.S).group(0)
    x = x.replace(lc, lc + '<button class="menu-gestes__geste" role="menuitem" type="button">Indiquer comme principal</button>')
    s = s.replace(a.group(0), x)
    b = carte_etab(s, 'Fort-de-France · Martinique'); y = b.group(0)
    y = rep(y, '</div>\n</div>\n<div class="carte-etab__donnees">', marque + '</div>\n</div>\n<div class="carte-etab__donnees">') if False else y
    k = y.find('carte-etab__marques'); k2 = y.find('</div>', k)
    y = y[:k2] + marque + y[k2:]
    ip = re.search(r'<button class="menu-gestes__geste" role="menuitem" type="button">(?:(?!</button>).)*?Indiquer comme principal</button>', y, re.S).group(0)
    y = y.replace(ip, '')
    s = s.replace(b.group(0), y)
    s = bandeau_main(s, 'Fort-de-France · Martinique est l’établissement principal, à la place de Lyon · Les Halles.')
    s = bande(s, [
        nouvel('Liste des établissements après le changement d’établissement principal', 'la marque « Établissement principal » passe de Lyon · Les Halles à Fort-de-France · Martinique ; l’entrée « Indiquer comme principal » passe de l’un à l’autre', SE + ' l. 96'),
        ajout('un seul établissement principal à la fois par société ; le changement ne touche ni le répertoire Sirene, ni le territoire, ni l’établissement compris du forfait, et s’inscrit au journal d’audit de la société avec l’ancien et le nouveau', SE + ' l. 96'),
        donnees('SAS Maison Ferrand, comme la fenêtre « Indiquer comme établissement principal » de N1.1.')])
    ecrire(DOS, 'N1.1-liste-etablissements-apres-changement-etablissem', s)
    liens('N1.1-liste-etablissements-apres-changement-etablissem', [('Indiquer comme principal', '1b:N1.1-etablissements-indiquer-comme-principal')])


# ------------------------------------------------------------------ E326 liste après le changement de SIRET
def e326():
    s = base(N12)
    s = titre(s, 'Établissements · nouveau SIRET de Lyon', 'PILIQI · module 1 · image proposée de la liste des établissements après le changement de SIRET de Lyon · Les Halles.')
    a = carte_etab(s, 'Lyon · Les Halles'); x = a.group(0)
    x = rep(x, '007 788 995 00012', '007 788 995 00038')
    x = rep(x, 'Lyon 3e · <span class="nombre-fixe">69383</span>', 'Lyon 1er · <span class="nombre-fixe">69381</span>')
    s = s.replace(a.group(0), x)
    s = bandeau_main(s, 'Le SIRET de Lyon · Les Halles est changé : 007 788 995 00038. L’établissement garde son historique.')
    s = bande(s, [
        nouvel('Liste des établissements après le changement de SIRET de Lyon · Les Halles', 'la carte garde son nom, son code LYO, ses comptes et son historique sous le SIRET 007 788 995 00038, au 5 place des Terreaux, Lyon 1er', SE + ' l. 105'),
        ajout('le changement de SIRET prend effet le jour même, garde le même établissement et son historique ; l’ancien SIRET reste réservé', SE + ' l. 105'),
        donnees('l’adresse est celle de « Cave Ferrand », proposée par la fenêtre « Changer de SIRET » de N1.2 ; Lyon 1er a le code commune 69381 ; le reste de la carte ne change pas.')])
    ecrire(DOS, 'N1.2-liste-etablissements-apres-changement-siret-lyon', s)


# ------------------------------------------------------------------ E327 équipe après « Redonner l'accès »
def e327():
    s = base(N13)
    s = titre(s, 'Équipe · accès redonné à A. Vidal', 'PILIQI · module 1 · image proposée de l’équipe de l’établissement après « Redonner l’accès » à A. Vidal.')
    s = bandeau_ok(s, 'L’accès de A. Vidal est redonné avec le mot de passe choisi devant vous ; toutes ses sessions sont fermées.')
    s = bande(s, [
        nouvel('Équipe après « Redonner l’accès »', 'la liste de l’équipe après le geste sur A. Vidal, avec le message de confirmation ; la carte de A. Vidal reste « Actif »', 'connexion-et-securite.md l. 80'),
        ajout('message de confirmation du geste : « L’accès de A. Vidal est redonné avec le mot de passe choisi devant vous ; toutes ses sessions sont fermées. »', 'connexion-et-securite.md l. 81'),
        donnees('A. Vidal, observateur de Lyon · Les Halles, identifiant 82876040, comme la fenêtre de N1.3 ; sa dernière connexion ne change pas.')])
    ecrire(DOS, 'N1.3-equipe-etablissement-apres-redonner-acces-vidal', s)


# ------------------------------------------------------------------ E211 ne plus indiquer comme principal
def e211():
    s = base(E13)
    s = titre(s, 'Ne plus indiquer comme établissement principal', 'PILIQI · module 1 · image proposée de la confirmation « Ne plus indiquer comme établissement principal », ouverte depuis la fiche de Lyon · Les Halles.')
    corps = ('<div class="fenetre__corps"><div class="fenetre__corps-liste">'
             '<p class="fenetre__texte" id="texte-fenetre">Lyon · Les Halles n’est plus l’établissement principal de SAS Maison Ferrand. La société n’en a alors aucun, jusqu’à ce que vous en indiquiez un.</p>'
             + alerte('info', 'C’est une simple indication : le répertoire Sirene, son territoire et l’établissement compris dans votre formule ne changent pas. Le changement s’inscrit au journal d’audit de la société.')
             + '</div></div>')
    s = avant_fin_app(s, fenetre('Ne plus indiquer comme établissement principal', 'Lyon · Les Halles · LYO', icone('info'), '', corps,
        [('Annuler', 'secondaire', ''), ('Ne plus l’indiquer comme principal', 'principal', icone('coche', 18))], role='alertdialog', texte_id=True))
    s = bande(s, [
        nouvel('Ne plus indiquer comme établissement principal', 'confirmation ouverte par le geste du même nom sur la fiche de Lyon · Les Halles, établissement principal avant le geste', SE + ' l. 96'),
        ajout('l’établissement principal est une indication que le propriétaire ou l’administrateur autorisé change après une confirmation ; elle ne change ni le siège lu au répertoire Sirene, ni le territoire, ni l’établissement compris du forfait ; chaque changement s’inscrit au journal d’audit avec l’ancien et le nouveau', SE + ' l. 96'),
        donnees('SAS Maison Ferrand ; Lyon · Les Halles est l’établissement principal avant le geste. Les règles disent « un seul à la fois » sans dire expressément qu’il peut n’y en avoir aucun ; le geste est celui que la fiche d’origine offre.')])
    ecrire(DOS, 'N1.3-ne-plus-indiquer-etablissement-comme-principal-c', s)
    liens('N1.3-ne-plus-indiquer-etablissement-comme-principal-c', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Ne plus l’indiquer comme principal', '1b:N1.3-ne-plus-indiquer-etablissement-comme-principal-c-apres')])


def e211_apres():
    s = base(E13)
    s = titre(s, 'Établissement principal retiré', 'PILIQI · module 1 · image proposée de la fiche de Lyon · Les Halles après le retrait de l’indication d’établissement principal.')
    s = rep_re(s, r'<button[^>]*data-a="etabprinc"[^>]*>Ne plus l’indiquer comme établissement principal</button>',
               '<button type="button" class="fi-btn gray" data-a="etabprinc" data-g="LYO" data-v="1">Indiquer comme principal</button>')
    s = bandeau_main(s, 'Lyon · Les Halles n’est plus l’établissement principal.')
    s = bande(s, [
        nouvel('Fiche de Lyon · Les Halles après le retrait de l’établissement principal', 'le geste de la fiche redevient « Indiquer comme principal »', SE + ' l. 96'),
        ajout('chaque changement s’inscrit au journal d’audit de la société, avec l’ancien et le nouveau', SE + ' l. 96')])
    ecrire(DOS, 'N1.3-ne-plus-indiquer-etablissement-comme-principal-c-apres', s)
    liens('N1.3-ne-plus-indiquer-etablissement-comme-principal-c-apres', [('Indiquer comme principal', '1b:N1.1-etablissements-indiquer-comme-principal')])


if __name__ == '__main__':
    for f in (e325, e326, e327, e211, e211_apres):
        f(); print(f.__name__, 'ok')
