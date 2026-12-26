# Lot WCc : accueil et « À faire » du cabinet. Usage : python3 -I faire.py
# Lit les pages d'origine dans avant/ (copiées au premier passage) et le modèle WCa ; réécrit chaque page et sa variante.
import os, re, shutil, sys

SC = '/tmp/claude-0/s/776445562285/scratchpad'
EC = SC + '/maquette/maquette-et-cahier/en-cours/'
ICI = SC + '/etude-w20/travail/vague-c-dessin/WCc/'
AVANT = ICI + 'avant/'
TABLE = SC + '/etude-w20/travail/ecrans-vagues/vague-c-table.tsv'

PAGES = {}
for ligne in open(TABLE, encoding='utf8').read().split('\n'):
    c = ligne.split('\t')
    if len(c) > 3 and c[1] == 'WCc' and c[2] != 'retirer':
        PAGES[c[0]] = c[3].split()


def lire(p):
    return open(p, encoding='utf8').read()


def origine(p):
    a = AVANT + p.replace('/', '__')
    if not os.path.exists(a):
        os.makedirs(AVANT, exist_ok=True)
        shutil.copyfile(EC + p, a)
    return lire(a)


def un(motif, texte, quoi):
    m = re.search(motif, texte, re.S)
    if not m:
        sys.exit('introuvable : ' + quoi)
    return m


def remplacer(texte, avant, apres, fois=1):
    n = texte.count(avant)
    if n != fois:
        sys.exit('attendu %d fois, vu %d : %s' % (fois, n, avant[:90]))
    return texte.replace(avant, apres)


MODELE = lire(EC + 'images-module-26b/F26.22-R13.1-accueil-proprietaire.html')
REF12 = lire(EC + 'images-module-1d/REF-12-menu-membre-chef-de-mission-espace-du-cabinet.html')
NAV = r'<nav\b[^>]*id="side".*?</nav>'
M_NAV = un(NAV, MODELE, 'menu du modèle')[0]


def bloc(s):
    """Le contenu <div class="page-m1">…</div>, dernier enfant de <main>."""
    a = s.index('<div class="page-m1">')
    b = s.rindex('</main>')
    return a, b, s[a:b]


M_BLOC = bloc(MODELE)[2]


def poser_bloc(s, neuf):
    a, b, _ = bloc(s)
    return s[:a] + neuf + s[b:]


def poser_nav(s, nav):
    m = un(NAV, s, 'menu')
    return s[:m.start()] + nav + s[m.end():]


def menu_membre():
    nav = un(NAV, REF12, 'menu REF-12')[0]
    nav, n = re.subn(r'<button class="ni"( data-a="go" type="button")?>(<svg(?:(?!</svg>).)*</svg><span class="nl">Accueil</span>)',
                     r'<button class="ni on"\1>\2', nav, flags=re.S)
    if n != 1:
        sys.exit('entrée Accueil du menu REF-12')
    return nav


def menu_sans_dossier():
    nav = M_NAV
    a = nav.index('<div class="ng">Dossiers</div>')
    b = nav.index('<div class="ng">Cabinet</div>')
    return nav[:a] + nav[b:]


def bande(s, lignes):
    """Pose la bande du modèle, avec ses lignes, en tête du corps de la page."""
    assert '<aside' not in s
    tete = un(r'<aside class="annotation".*?<ul class="annotation__liste">', MODELE, 'bande du modèle')[0]
    neuve = tete + ''.join('<li>%s</li>' % x for x in lignes) + '</ul></aside>'
    m = un(r'<body[^>]*>', s, 'corps')
    return s[:m.end()] + neuve + s[m.end():]


def entete(s, titre=None, description=None):
    if titre:
        s = s[:s.index('<title>')] + '<title>' + titre + '</title>' + s[s.index('</title>') + 8:]
    if description:
        s, n = re.subn(r'<meta name="description" content="[^"]*"', lambda m: '<meta name="description" content="%s"' % description, s, count=1)
        if n != 1:
            sys.exit('description')
    return s


# ---------- « À faire » ----------

def lignes(b):
    m = un(r'<ul class="liste13">(.*?)</ul>', b, 'liste')
    return re.findall(r'<li[^>]*>.*?</li>', m[1], re.S)


def choisir(L, *mots):
    t = [x for x in L if all(m in re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x)) for m in mots)]
    if len(t) != 1:
        sys.exit('ligne %s : %d trouvée(s)' % (mots, len(t)))
    return t[0]


def categorie(x):
    ic = re.search(r'liste13__icone(?: liste13__icone--(\w+))?"', x)[1]
    if ic in ('danger', 'attention'):
        return 'urgent'
    if ic == 'info' or 'Programmer l’approbation' in x or 'inventaire de fin d’exercice' in x:
        return 'info'
    return 'attente'


DOSSIERS = [('Atelier Morel', '0427'), ('Hôtel des Tilleuls', '0512'), ('Lebrun Mobile', '0633'), ('Mobile Express', '0641'),
            ('Troc Multimédia', '0655'), ('Maison Ferrand', '0702'), ('Café Rivoli', '0731')]


def dossier_de(x):
    m = re.search(r'class="code13">(\d{4})<', x)
    if m:
        return m[1]
    return '0731' if 'Café Rivoli' in x else None


def a_faire(b, L, filtre=None):
    """Pose les lignes L dans la carte « À faire » du bloc b : compteurs, filtres, pastilles et tuile calculés."""
    n = len(L)
    c = {k: sum(1 for x in L if categorie(x) == k) for k in ('urgent', 'attente', 'info')}
    assert sum(c.values()) == n
    vues = [x for x in L if filtre is None or dossier_de(x) == filtre]
    m = un(r'(<ul class="liste13">)(.*?)(</ul>)', b, 'liste')
    b = b[:m.start(2)] + ''.join(vues) + b[m.end(2):]
    j = b.index('<div class="carte15">')
    k = b.rindex('<span class="verif-compte">', 0, j)
    b = b[:k] + re.sub(r'(<span class="verif-compte">)\d+', lambda m: m[1] + str(len(vues)), b[k:j], count=1) + b[j:]
    for nom, v in (('Tout', n), ('Urgent', c['urgent']), ('En attente', c['attente']), ('Pour information', c['info'])):
        b, f = re.subn(r'(>%s<span class="filtre__nombre">)\d+' % nom, lambda m: m[1] + str(v), b, count=1)
        assert f == 1, nom
    puces = '<span%s>Tous les dossiers<small>%d</small></span>' % ('' if filtre else ' class="on"', n)
    for nom, code in DOSSIERS:
        v = sum(1 for x in L if dossier_de(x) == code)
        if v:
            puces += '<span%s>%s<small>%d</small></span>' % (' class="on"' if code == filtre else '', nom, v)
    m = un(r'(<div class="chips14"[^>]*>)(.*?)(</div>)', b, 'pastilles')
    b = b[:m.start(2)] + puces + b[m.end(2):]
    if 'class="chiffres"' in b:
        b, f = re.subn(r'(<span class="chiffre__libelle">À faire</span><span class="chiffre__valeur">)\d+(</span><span class="chiffre__detail">)\d+ urgentes',
                       lambda m: m[1] + str(n) + m[2] + '%d urgentes' % c['urgent'], b, count=1)
        assert f == 1
    print('   à faire : %d = %d / %d / %d, affichées %d' % (n, c['urgent'], c['attente'], c['info'], len(vues)))
    return b


M_L = lignes(M_BLOC)
assert len(M_L) == 43
assert [sum(1 for x in M_L if categorie(x) == k) for k in ('urgent', 'attente', 'info')] == [8, 22, 13]
assert a_faire(M_BLOC, M_L) == M_BLOC, 'le modèle doit se reconstruire à l’identique'


# ---------- Étapes ----------

def etape(faite, nom, texte='', attente=False):
    icones = un(r'<ol class="etapes13".*?</ol>', PAGES_ORIG_NON_ACTIF, 'étapes d’origine')[0]
    ok = un(r'<li><span class="ok"[^>]*>(<svg.*?</svg>)</span>', icones, 'icône faite')[1]
    no = un(r'<li><span class="no" role="img" aria-label="À faire">(<svg.*?</svg>)</span>', icones, 'icône à faire')[1]
    if faite:
        tete = '<span class="ok" role="img" aria-label="Faite">%s</span>' % ok
    else:
        tete = '<span class="no" role="img" aria-label="À faire">%s</span>' % no
    marque = '' if faite else '<span class="pastille pastille--attention"><span class="pastille__point"></span>À faire</span>'
    para = '<p>%s</p>' % texte if texte else ''
    return '<li>%s<div><a class="lien-discret" href="#">%s</a>%s%s</div></li>' % (tete, nom, marque, para)


E_CODE = 'Saisir le code du courrier recommandé'
E_ORDRE = 'Faire vérifier votre inscription à l’Ordre'
E_MEMBRES = 'Créer vos membres et déclarer vos experts-comptables'
E_CLIENTS = 'Inviter vos clients'
E_EQUIPES = 'Composer l’équipe de chaque dossier'


def poser_etapes(b, items, fait):
    m = un(r'(<ol class="etapes13"[^>]*>)(.*?)(</ol>)', b, 'étapes')
    b = b[:m.start(2)] + ''.join(items) + b[m.end(2):]
    return remplacer(b, '<span class="verif-compte">%s</span>' % fait[0], '<span class="verif-compte">%s</span>' % fait[1])


# ---------- Une fonction par sorte de page ----------

def a_faire_complet(s):
    lien = choisir(M_L, 'Le lien avec', 'Café Rivoli')
    lien_seul = remplacer(lien, ' Notez la date de fin de la relation avec ce client : la conservation de la vigilance en part.', '')
    lien_seul = re.sub(r'<span class="liste13__gestes">.*?</span></li>', '</li>', lien_seul, flags=re.S)
    modele_ligne = choisir(M_L, '0512', 'Proposer le partage de la banque')
    icone = un(r'<span class="liste13__icone">.*?</span>', modele_ligne, 'icône neutre')[0]

    def ligne(texte, geste, detail='', code=True):
        c = '<span class="code13">0731</span> ' if code else ''
        d = '<small>%s</small>' % detail if detail else ''
        return ('<li>%s<span class="liste13__texte"><span>%s%s</span>%s</span><span class="liste13__gestes">'
                '<a class="bouton bouton--secondaire" href="#">%s</a></span></li>') % (icone, c, texte, d, geste)

    provision = ligne('Café Rivoli : 240,00 € de provision ou de crédit reste à régler depuis la fin du lien.', 'Ouvrir le dossier')
    rappel = ligne('La relation avec Café Rivoli continue hors de PILIQI : a-t-elle pris fin ?', 'Noter la date')
    demande = ligne('<b>1 demande de rattachement reçue</b>', 'Invitations et demandes', code=False)
    L = list(M_L)
    i = L.index(lien)
    L[i:i + 1] = [lien_seul, provision, rappel]
    L.insert(L.index(choisir(L, '1 invitation expire')), demande)
    # la page part du modèle entier : ses styles portent les tableaux et les cartes du bloc
    s = re.sub(r'<aside class="annotation".*?</aside>', '', MODELE, flags=re.S)
    s = poser_bloc(s, a_faire(M_BLOC, L))
    # au téléphone, la page descend jusqu'aux lignes de la fin de la relation
    s = remplacer(s, '</head>', '<style>@media (max-width:640px){main.main{max-height:7900px}}</style></head>')
    s = entete(s, 'À faire du cabinet · propriétaire', 'Accueil du cabinet pour le propriétaire : « À faire » complet.')
    return bande(s, [
        'Un seul accueil pour tout compte du cabinet ; son « À faire » réunit les dossiers, les échanges, les invitations et les demandes reçues (cabinets.md l. 40, echanges-cabinet-client.md l. 25).',
        'Après la fin d’un lien, la provision ou le crédit à régler reste à l’« À faire » du propriétaire (production-comptable-du-cabinet.md l. 42).',
        'Quand la relation continue hors de PILIQI, l’« À faire » redemande chaque année si elle a pris fin (equipe-du-cabinet.md l. 76).',
    ])


def a_faire_filtre(s):
    s = poser_nav(s, M_NAV)
    a, b, neuf = bloc(s)
    neuf = a_faire(neuf, M_L, filtre='0427')
    s = poser_bloc(s, neuf)
    s = entete(s, 'À faire du cabinet · filtré par dossier', 'À faire de l’accueil filtré sur un dossier.')
    return bande(s, [
        'Le filtre par dossier s’ajoute à « Tout », « Urgent », « En attente » et « Pour information », sans appeler le serveur (echanges-cabinet-client.md l. 25).',
        'Aucune page ni aucune entrée de menu à part ne rassemble les échanges : ils sont dans l’« À faire » (echanges-cabinet-client.md l. 25).',
    ])


def chef_de_mission(s):
    anciennes = lignes(bloc(s)[2])
    sans_signataire = choisir(anciennes, 'n’a pas de signataire')
    exclus = [choisir(M_L, 'Déposer la DSN'), choisir(M_L, '1 invitation expire'), choisir(M_L, 'Invitation non activée'),
              choisir(M_L, 'La qualité déclarée'), choisir(M_L, 'Le lien avec', 'Café Rivoli')]
    exclus += [choisir(M_L, c, 'Programmer l’approbation') for c in ('0427', '0512', '0655', '0702')]
    L = [sans_signataire if 'n’a pas de signataire' in x else x for x in M_L if x not in exclus]
    s = poser_nav(s, menu_membre())
    a, b, neuf = bloc(s)
    neuf = a_faire(neuf, L)
    neuf = remplacer(neuf, '>5 charges à valider</a></td><td class="nb13" data-l="Lié depuis">11/01/2027', '>2 charges à valider</a></td><td class="nb13" data-l="Lié depuis">11/01/2027')
    neuf = remplacer(neuf, '>5 charges à valider</a></td><td class="nb13" data-l="Lié depuis">06/01/2027', '>4 charges à valider</a></td><td class="nb13" data-l="Lié depuis">06/01/2027')
    r388 = un(r'<tr><td><span class="nom13"><span class="dsq c-c".*?</tr>', M_BLOC, 'ligne 0388 du modèle')[0]
    r388 = remplacer(r388, '<span class="role13 role13--sig">Signataire</span>', '<span class="role13 role13--chef">Chef de mission</span>')
    m = un(r'<tr><td><span class="nom13"><span class="dsq c-c".*?</tr>', neuf, 'ligne 0388')
    neuf = neuf[:m.start()] + r388 + neuf[m.end():]
    s = poser_bloc(s, neuf)
    return bande(s, [
        '« Mes dossiers » est borné aux dossiers où Paul R. a un rôle, son rôle sur chaque ligne (cabinets.md l. 40).',
        'Menu d’un membre : ni invitations et demandes, ni méthodes, ni journal d’audit, ni abonnement, ni assistance (ecrans.md l. 100).',
        'Chaque bloc ne montre que ce que ses rôles lisent ; les invitations et les demandes restent au propriétaire (cabinets.md l. 40 et l. 43).',
    ])


def etapes_depliees(s):
    a, b, ancien = bloc(s)
    carte = un(r'<section class="carte"><div class="etapes-repliees">.*?</section>', ancien, 'carte des étapes')[0]
    carte = remplacer(carte, 'les huit sont faites', 'les cinq sont faites')
    carte = remplacer(carte, '8 sur 8', '5 sur 5')
    items = [etape(True, E_CODE, 'Validé le 28/12/2026.'), etape(True, E_ORDRE, 'Vérifiée le 29/12/2026.'),
             etape(True, E_MEMBRES), etape(True, E_CLIENTS, '7 dossiers liés'), etape(True, E_EQUIPES)]
    m = un(r'(<ol class="etapes13"[^>]*>)(.*?)(</ol>)', carte, 'étapes')
    carte = carte[:m.start(2)] + ''.join(items) + carte[m.end(2):]
    m = un(r'<section class="carte"><div class="etapes-repliees">.*?</section>', M_BLOC, 'étapes repliées du modèle')
    s = poser_nav(s, M_NAV)
    s = poser_bloc(s, M_BLOC[:m.start()] + carte + M_BLOC[m.end():])
    s = entete(s, None, 'Accueil du cabinet pour le propriétaire, ses cinq étapes dépliées.')
    return bande(s, [
        'Cinq étapes : code du courrier, Ordre, membres et experts-comptables, clients invités, équipes (cabinets.md l. 30).',
        '« Afficher » et « Masquer » ne changent que l’affichage (ecrans.md l. 27).',
        'Un seul accueil pour tout compte du cabinet, chaque bloc montré selon les rôles qui le lisent (cabinets.md l. 40).',
    ])


def suspendu(s):
    s = poser_nav(s, M_NAV)
    s = remplacer(s, ' Vos dossiers non liés restent à vous.', '')
    s = remplacer(s, '6 dossiers liés</span>', '7 dossiers liés</span>')
    m = un(r'<tr><td><span class="nom13"><span class="dsq c-b".*?</tr>', s, 'ligne 0512')
    r = m[0]
    r = remplacer(r, 'dsq c-b', 'dsq c-c')
    r = remplacer(r, '>0512<', '>0388<')
    r = remplacer(r, 'SARL Hôtel des Tilleuls', 'Dr A. K., médecin')
    r = remplacer(r, '002 233 443', '003 344 553')
    r = remplacer(r, '15/03/2027', '03/12/2027')
    s = s[:m.end()] + r + s[m.end():]
    return bande(s, [
        'Tant que le cabinet est suspendu, aucun client n’accepte son invitation ni sa demande de lien ; il peut seulement la refuser (cabinets.md l. 32).',
        'Ses liens restent : la suspension suspend seulement l’accès aux clients (cabinets.md l. 34).',
    ])


def non_actif(s):
    s = poser_nav(s, menu_sans_dossier())
    s, n = re.subn(r'<a class="bouton bouton--principal" href="#"><svg(?:(?!</svg>).)*</svg>Nouveau dossier</a>', '', s, flags=re.S)
    assert n == 1
    s = remplacer(s, 'En attendant, préparez votre équipe, vos méthodes et vos modèles\xa0; vous n’invitez, ne liez ni ne lisez aucun client.',
                  'En attendant, préparez votre équipe, vos méthodes et vos modèles\xa0: votre cabinet n’invite, ne lie ni ne lit encore aucun client.')
    s = remplacer(s, ' : il ne peut pas encore inviter, lier ni lire un client, et travaille ses dossiers non liés.',
                  '. En attendant, préparez votre équipe, vos méthodes et vos modèles\xa0: votre cabinet n’invite, ne lie ni ne lit encore aucun client.')
    items = [etape(True, E_CODE, 'Validé le 28/12/2026.'),
             etape(False, E_ORDRE, 'Se déclare une fois le code d’activité contrôlé.'),
             etape(False, E_MEMBRES, 'Possible dès aujourd’hui.'),
             etape(False, E_CLIENTS, 'Après la vérification de l’Ordre.'),
             etape(False, E_EQUIPES, 'Dès qu’un client accepte votre invitation.')]
    s = poser_etapes(s, items, ('1 sur 8', '1 sur 5'))
    s = remplacer(s, '<span class="verif-compte">2 dossiers non liés</span>', '')
    vide = un(r'<tr><td class="vide-ligne13".*?</tr>', PAGE_SANS_DOSSIER, 'ligne vide')[0]
    icone = un(r'<span class="verif-vide__icone">.*?</span>', vide, 'icône vide')[0]
    neuve = ('<tr><td class="vide-ligne13" colspan="10"><div class="verif-vide verif-vide--neutre" style="padding:22px 18px">'
             + icone + '<span><b>Aucun dossier :</b> vous inviterez vos clients une fois votre cabinet vérifié.</span></div></td></tr>')
    m = un(r'(<tbody>)(.*?)(</tbody>)', s, 'dossiers')
    s = s[:m.start(2)] + neuve + s[m.end(2):]
    return bande(s, [
        'Un cabinet validé n’a, avant sa première vérification, ni dossier ni client lié (cabinets.md l. 31).',
        'Tant qu’il n’est pas contrôlé 69.20Y ou 69.20Z et vérifié à l’Ordre, il n’invite, ne lie ni ne lit aucun client (cabinets.md l. 31).',
        'Cinq étapes : code du courrier, Ordre, membres et experts-comptables, clients invités, équipes (cabinets.md l. 30).',
    ])


def sans_dossier(s):
    s = poser_nav(s, menu_sans_dossier())
    plus = un(r'<a class="bouton bouton--principal" href="#">(<svg(?:(?!</svg>).)*</svg>)Inviter un client</a>', M_BLOC, 'bouton du modèle')[0]
    s, n = re.subn(r'<a class="bouton bouton--principal" href="#"><svg(?:(?!</svg>).)*</svg>Nouveau dossier</a>', lambda m: plus, s, flags=re.S)
    assert n == 2
    items = [etape(True, E_CODE, 'Validé le 28/12/2026.'), etape(True, E_ORDRE, 'Vérifiée le 29/12/2026.'),
             etape(True, E_MEMBRES, '2 membres, dont 1 avec une qualité vérifiée.'),
             etape(False, E_CLIENTS, 'Par « Inviter un client » : son dossier naît quand il accepte.'),
             etape(False, E_EQUIPES, 'Dès qu’un client accepte votre invitation.')]
    s = poser_etapes(s, items, ('6 sur 8', '3 sur 5'))
    s = remplacer(s, '<b>Aucun dossier pour le moment.</b><br>Créez le dossier d’un client, puis invitez-le sur PILIQI depuis son dossier.',
                  '<b>Aucun client lié.</b> Invitez votre premier client : son dossier naît quand il accepte.')
    s = entete(s, None, 'Accueil d’un cabinet actif sans client lié.')
    return bande(s, [
        'Un dossier naît, sans équipe, dans la transaction du lien : avant le premier client, aucun dossier (equipe-du-cabinet.md l. 59 et l. 61).',
        'Cinq étapes : code du courrier, Ordre, membres et experts-comptables, clients invités, équipes (cabinets.md l. 30).',
        'Le propriétaire invite un client par « Inviter un client » (cabinets.md l. 44).',
    ])


def noter_date(s):
    s = poser_nav(s, M_NAV)
    s = poser_bloc(s, M_BLOC)
    champ = un(r'<div class="champ">.*?</div>', s, 'champ de la date')[0]
    champ = remplacer(champ, '<label class="champ__libelle" for="fin-relation">Date de fin de la relation</label>',
                      '<label class="champ__libelle" for="fin-relation">Date de fin</label>')
    champ = remplacer(champ, 'value="30/11/2027"', 'value="" placeholder="JJ/MM/AAAA"')
    champ = remplacer(champ, '<div class="champ">', '<div class="champ" style="margin:0 0 0 52px">')

    def choix(i, valeur, nom):
        return ('<label class="choix" for="rel-%d"><input type="radio" name="rel" id="rel-%d" value="%s">'
                '<span class="choix__marque" aria-hidden="true"></span><span class="choix__corps"><span class="choix__nom">%s</span></span></label>') % (i, i, valeur, nom)

    corps = ('<div class="fenetre__corps"><p class="fenetre__texte" id="texte-fenetre">La vigilance du dossier se garde cinq ans après la date que vous notez, '
             'puis s’efface. Si la relation continue, PILIQI vous le redemande chaque année.</p>'
             '<fieldset class="choix-groupe" aria-label="La relation avec Café Rivoli">'
             + choix(1, 'fin', 'La relation a pris fin le') + champ + choix(2, 'continue', 'La relation continue hors de PILIQI')
             + '</fieldset></div>')
    a = s.index('<div class="fenetre__corps">')
    b = s.index('<div class="fenetre__pied">')
    s = s[:a] + corps + s[b:]
    s, n = re.subn(r'(<div class="fenetre__pied">.*?</svg>)Noter la date</a>', r'\1Enregistrer</a>', s, flags=re.S)
    assert n == 1
    s = entete(s, None, 'Fenêtre de la date de fin de la relation avec un client, ouverte depuis l’« À faire » du propriétaire.')
    return bande(s, [
        'À la fin d’un lien, l’« À faire » du propriétaire demande la date en deux choix, aucun coché d’avance (equipe-du-cabinet.md l. 76).',
        'Avec « La relation continue hors de PILIQI », les cinq ans ne partent pas, les revues s’arrêtent et la question revient chaque année (equipe-du-cabinet.md l. 76).',
    ])


def date_notee(s):
    s = poser_nav(s, M_NAV)
    flash = un(r'<div class="alerte alerte--ok" role="status">.*?</p></div></div>', s, 'message')[0]
    L = [x for x in M_L if x != choisir(M_L, 'Le lien avec', 'Café Rivoli')]
    neuf = a_faire(M_BLOC, L)
    s = poser_bloc(s, remplacer(neuf, '<div class="page-m1">', '<div class="page-m1">' + flash))
    s = entete(s, None, 'Accueil du cabinet après la date de fin de relation notée.')
    return bande(s, [
        'La date notée fait partir les cinq ans de conservation de la vigilance du dossier (equipe-du-cabinet.md l. 76).',
        'L’entrée sort de l’« À faire », calculé à l’affichage (cabinets.md l. 40).',
    ])


def revue(s):
    s = poser_nav(s, M_NAV)
    s = poser_bloc(s, M_BLOC)
    s = entete(s, None, 'Revue annuelle de la vigilance d’un dossier, ouverte depuis « Mes signatures ».')
    return bande(s, [
        'Le signataire du dossier tient sa vigilance et décide de garder la mission (equipe-du-cabinet.md l. 30).',
        'Chaque revue date la suivante, selon le délai du niveau de risque (equipe-du-cabinet.md l. 51).',
    ])


def revue_enregistree(s):
    s = poser_nav(s, M_NAV)
    flash = un(r'<div class="alerte alerte--ok" role="status">.*?</p></div></div>', s, 'message')[0]
    vig = un(r'<li>(?:(?!</li>).)*<b>1 vigilance</b> à revoir(?:(?!</li>).)*</li>', M_BLOC, 'vigilance')[0]
    neuf = remplacer(M_BLOC, vig, '')
    s = poser_bloc(s, remplacer(neuf, '<div class="page-m1">', '<div class="page-m1">' + flash))
    s = entete(s, None, 'Accueil du cabinet après l’enregistrement d’une revue de vigilance.')
    return bande(s, [
        'La revue enregistrée date la suivante : sa ligne sort de « Mes signatures » (equipe-du-cabinet.md l. 51).',
        'Un seul accueil pour tout compte du cabinet, chaque bloc montré selon les rôles qui le lisent (cabinets.md l. 40).',
    ])


def lignes_propres(s):
    """Les deux lignes que ces pages ajoutent en tête de l’« À faire », avec leur icône (absente de la page d’origine)."""
    anciennes = lignes(bloc(s)[2])
    cartes = origine(next(v for p in PAGES for v in [p] + PAGES[p] if 'trois-cartes' in v))
    icones = re.findall(r'<span class="ico[^"]*">(<svg.*?</svg>)</span>', cartes[cartes.index('p26-pile"'):], re.S)
    L = []
    for i, mot in enumerate(('récupération de l’accès du propriétaire', 'consulte votre cabinet en lecture seule')):
        x = choisir(anciennes, mot).replace(' class="p24-ligne-aj"', '')
        icone = icones[i].replace('height="20"', 'height="18"').replace('width="20"', 'width="18"')
        x, n = re.subn(r'(<span class="liste13__icone[^"]*">)(</span>)', lambda m: m[1] + icone + m[2], x, count=1)
        assert n == 1 or '<svg' in x
        L.append(x)
    return L


def bloc_du_module_26(s):
    L = lignes_propres(s) + M_L
    neuf = a_faire(M_BLOC, L)
    assert [sum(1 for x in L if categorie(x) == k) for k in ('urgent', 'attente', 'info')] == [9, 22, 14]
    return neuf


def fond_modele(s):
    neuf = bloc_du_module_26(s)
    s = poser_nav(s, M_NAV)
    return poser_bloc(s, neuf)


def maintenance(s):
    return bande(fond_modele(s), [
        'Pendant les 48 heures qui précèdent une maintenance, un bandeau d’information la dit, à l’heure de Paris (administration-de-l-editeur.md l. 79).',
    ])


def trop_de_demandes(s):
    return bande(fond_modele(s), [
        'Au-delà du nombre de demandes permis, ce message s’affiche, en français, sans erreur technique (ecrans.md l. 84).',
    ])


def connexion_perdue(s):
    refus = un(r'<span class="geste-refuse13" aria-disabled="true">(<svg(?:(?!</svg>).)*</svg>)Nouveau dossier</span>', s, 'geste refusé')
    propre = bloc_du_module_26(s)
    s = poser_nav(s, M_NAV)
    neuf, n = re.subn(r'<a class="bouton bouton--principal" href="#"><svg(?:(?!</svg>).)*</svg>Inviter un client</a>',
                      lambda m: '<span class="geste-refuse13" aria-disabled="true">' + refus[1] + 'Inviter un client</span>', propre, flags=re.S)
    assert n == 1
    s = poser_bloc(s, neuf)
    return bande(s, [
        'Connexion perdue : le bandeau le dit, les boutons qui écrivent se désactivent et la saisie reste dans la page (ecrans.md l. 30).',
    ])


def menu_du_compte(s):
    return bande(fond_modele(s), [
        'Menu du compte : « Votre profil », « Aide et contact » et « Informations légales » (ecrans.md l. 75).',
        'Pour le propriétaire du cabinet, « Administration de la société » suit « Votre profil », puis « Mes établissements » (ecrans.md l. 103).',
    ])


def menu_informations_legales(s):
    return bande(fond_modele(s), [
        '« Informations légales » se déplie dans le menu, sans appel au serveur ; chaque page s’ouvre dans un nouvel onglet (ecrans.md l. 75).',
        'Pour le propriétaire du cabinet, « Administration de la société » suit « Votre profil », puis « Mes établissements » (ecrans.md l. 103).',
    ])


def carte_une(s):
    return bande(fond_modele(s), [
        'Une notification arrivée pendant que la page est ouverte s’y montre en carte, sous la barre du haut, avec ses boutons et une croix (ecrans.md l. 48 et l. 49).',
    ])


def carte_trois(s):
    return bande(fond_modele(s), [
        'La carte reste 8 secondes, ou tant que la souris ou le clavier est dessus ; trois au plus à la fois (ecrans.md l. 50).',
        'La carte n’écrit rien sur la notification : seul son bouton la marque comme lue (ecrans.md l. 53).',
    ])


def carte_session(s):
    return bande(fond_modele(s), [
        'À l’ouverture d’une session, une seule carte (ecrans.md l. 50).',
        'Seulement ce que la cloche du compte lui montre (ecrans.md l. 48).',
    ])


SORTES = [
    ('a-faire-du-cabinet', a_faire_complet), ('filtre-par-dossier', a_faire_filtre), ('chef-de-mission', chef_de_mission),
    ('etapes-depliees', etapes_depliees), ('cabinet-suspendu', suspendu), ('cabinet-non-actif', non_actif),
    ('sans-dossier', sans_dossier), ('relation-avec-client-apres', date_notee), ('relation-avec-client.html', noter_date),
    ('vigilance-dossier-apres', revue_enregistree), ('vigilance-dossier.html', revue), ('maintenance-bandeau', maintenance),
    ('trop-de-demandes', trop_de_demandes), ('connexion-cabinet-perdue', connexion_perdue),
    ('informations-legales', menu_informations_legales), ('menu-du-compte-du-cabinet-ouvert', menu_du_compte),
    ('une-carte', carte_une), ('trois-cartes', carte_trois), ('ouverture-de-session', carte_session),
]

assert len(PAGES) == 19
PAGES_ORIG_NON_ACTIF = origine(next(p for p in PAGES if 'cabinet-non-actif' in p))
PAGE_SANS_DOSSIER = origine(next(p for p in PAGES if 'sans-dossier' in p))

for page, variantes in PAGES.items():
    f = [g for cle, g in SORTES if cle in page]
    assert len(f) == 1, page
    o = origine(page)
    for v in variantes:
        assert origine(v) == o, 'variante différente : ' + v
    print(page)
    s = f[0](o)
    # donnée commune : invitation non activée du Garage Dubois (une invitation vaut 7 jours)
    s = s.replace('003 506 474</span> · envoyée le 18/11/2027', '003 506 474</span> · envoyée le 29/11/2027')
    assert not re.search(r'Garage Dubois(?:(?!</li>).)*18/11/2027', s, re.S), page
    for p in [page] + variantes:
        if lire(EC + p) != s:  # une page inchangée garde sa date : ses images restent bonnes
            open(EC + p, 'w', encoding='utf8').write(s)
            print('   écrite :', p)
