"""Fabrique les 18 pages de l'essai gratuit à partir des pages de la maquette (relançable).

Usage : python3 -I faire.py
"""
import os
import re

ICI = os.path.dirname(os.path.abspath(__file__))
EC = os.path.normpath(os.path.join(ICI, '..', 'maquette', 'maquette-et-cahier', 'en-cours'))
PAGES = os.path.join(ICI, 'pages')

L3 = 'images-module-2/L3-lien-confirmation.html'
EM02 = 'images-module-2b/EM02-accuse-de-reception.html'
ETAPES = 'images-module-24/N24.11-premieres-etapes-votre-formule.html'
A2 = 'images-module-2/A2-siren-pris.html'
E241 = 'images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html'
X1 = 'images-module-1d/images-module-2-X1-inscription-close.html'
P4 = 'images-module-1d/images-module-2-P4-profil-mot-de-passe.html'
REACTIVER = 'images-module-24/N24.5-reactiver-fenetre.html'
FICHE = 'images-module-25/N25.4-fiche-societe-close.html'
CABINET = 'images-module-1d/images-module-13-R13.1-accueil-cabinet-non-actif.html'

FIN_ESSAI = '17/12/2027'
CARTE = 'Carte •••• 4242'
# Cobalt Atelier : créée le 19/09, essai jusqu'au 03/10, close le 02/11/2027.
C_CREEE, C_FIN, C_CLOSE = '19/09/2027', '03/10/2027', '02/11/2027'
REGLE = 'inscription-et-verification.md'
MOIS = 'Votre mois commence le jour où vous saisissez le code.'


def lire(chemin):
    with open(os.path.join(EC, chemin), encoding='utf-8') as f:
        texte = f.read()
    i = texte.index('<body')
    return texte[:i], texte[i:]


def rep(corps, ancien, nouveau, n=1):
    assert corps.count(ancien) == n, (ancien, corps.count(ancien), n)
    return corps.replace(ancien, nouveau)


def morceau(corps, debut, fin):
    """Le premier morceau de `debut` à `fin`, bornes comprises."""
    i = corps.index(debut)
    j = corps.index(fin, i + len(debut))
    return corps[i:j + len(fin)]


def svg_apres(corps, repere):
    a = corps.index('<svg', corps.index(repere))
    return corps[a:corps.index('</svg>', a) + 6]


def regles_css(tete, motif):
    """Les règles d'une page dont le sélecteur correspond au motif (règles simples, hors @)."""
    css = ''.join(re.findall(r'<style[^>]*>(.*?)</style>', tete, flags=re.S))
    css = re.sub(r'url\([^)]*\)', 'url()', css)
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    trouvees = []
    for bloc in css.split('}'):
        if bloc.count('{') != 1:
            continue
        selecteur, decl = bloc.split('{')
        if re.search(motif, selecteur):
            regle = selecteur.strip() + '{' + decl.strip() + '}'
            if regle not in trouvees:
                trouvees.append(regle)
    assert trouvees, motif
    return ''.join(trouvees)


def titre(tete, nouveau):
    assert len(re.findall(r'<title>[^<]*</title>', tete)) == 1
    return re.sub(r'<title>[^<]*</title>', lambda _: '<title>' + nouveau + ' · PILIQI</title>', tete)


I_ANNOTATION = svg_apres(lire(CABINET)[1], '<aside class="annotation"')
I_FERMER = svg_apres(lire(REACTIVER)[1], 'class="bouton-fermer"')
I_COURRIER = svg_apres(lire(L3)[1], 'class="bouton bouton--principal bouton--large"')
I_OEIL = svg_apres(lire(P4)[1], 'class="champ__oeil"')
I_HORLOGE = svg_apres(lire(CABINET)[1], '<div class="bandeau">')
# Corps de fenêtre aéré, pour les pages dont la page de départ n'a pas de fenêtre.
STYLE_FENETRE = '<style>.fenetre__corps{display:grid;gap:14px;min-width:0}.fenetre__corps p{margin:0}</style></head>'


def annotation(corps, lignes):
    assert len(lignes) <= 5
    bande = ('<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">'
             + I_ANNOTATION + 'Annotation de maquette · ne se code pas</p><ul class="annotation__liste">'
             + ''.join('<li>' + ligne + '</li>' for ligne in lignes) + '</ul></aside>')
    if '<aside class="annotation"' in corps:
        return rep(corps, morceau(corps, '<aside class="annotation"', '</aside>'), bande)
    fin = corps.index('>') + 1
    return corps[:fin] + bande + corps[fin:]


def ecrire(nom, tete, corps, nom_titre, lignes):
    with open(os.path.join(PAGES, nom), 'w', encoding='utf-8') as f:
        f.write(titre(tete, nom_titre) + annotation(corps, lignes))


def fenetre(corps, nom, sous_titre, contenu, pied, icone):
    """Pose une fenêtre au-dessus de la page, comme les fenêtres du module 24."""
    voile = ('<div class="voile voile--centre"><section class="fenetre" role="dialog" aria-modal="true" '
             'aria-labelledby="titre-fenetre"><div class="fenetre__tete"><span class="fenetre__icone">' + icone
             + '</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">' + nom
             + '</h2><p class="fenetre__sous-titre">' + sous_titre + '</p></div><button type="button" '
             'class="bouton-fermer" aria-label="Fermer">' + I_FERMER + '</button></div><div class="fenetre__corps">'
             + contenu + '</div><div class="fenetre__pied">' + pied + '</div></section></div>')
    i = corps.rindex('</div></body></html>')
    assert not corps[i + len('</div></body></html>'):].strip()
    return corps[:i] + voile + corps[i:]


def secondaire(nom):
    return '<a class="bouton bouton--secondaire" href="#">' + nom + '</a>'


def principal(nom, icone=''):
    return '<a class="bouton bouton--principal" href="#">' + icone + nom + '</a>'


def courriel(objet, a, contenu):
    """Un e-mail de PILIQI, à partir de l'accusé de réception (EM02)."""
    tete, corps = lire(EM02)
    n = corps.count('Votre société est créée dans PILIQI')
    corps = rep(corps, 'Votre société est créée dans PILIQI', objet, n)
    corps = rep(corps, 'gerance.brasserie@exemple.fr', a)
    debut = '<p>Bonjour,</p>'
    i = corps.index(debut)
    j = corps.index('<footer class="courriel__pied">')
    k = corps.rindex('</div>', 0, j)
    return tete, corps[:i] + debut + contenu + corps[k:]


def bouton_courriel(libelle):
    return ('<p class="courriel__lien"><a class="bouton bouton--principal" href="#">' + libelle + '</a></p>'
            '<p class="courriel__lien-brut">https://piliqi.exemple/…</p>')


# 1. Page du lien d'inscription --------------------------------------------------------------------
def page_1():
    tete, corps = lire(L3)
    assert 'Commencer l’essai gratuit' in corps and 'jusqu’au ' + FIN_ESSAI in corps
    ecrire('images-module-2-L3-lien-confirmation.html', tete, corps, 'Confirmez votre inscription', [
        '« Commencer l’essai gratuit » crée la société et le compte : quatorze jours, jusqu’au soir du '
        + FIN_ESSAI + ' (' + REGLE + ' l. 81).',
        'Aucun courrier, aucun moyen de paiement, aucun appel à un service payé à l’acte (' + REGLE + ' l. 81).',
    ])


# 2. E-mail de création ----------------------------------------------------------------------------
def page_2():
    tete, corps = lire(EM02)
    ancien = morceau(corps, '<p>La société <b>Brasserie du Quai</b>', '</p>')
    corps = rep(corps, ancien, '<p>La société <b>Brasserie du Quai</b> est créée dans PILIQI, avec ses deux '
                'établissements. Votre essai gratuit est ouvert jusqu’au <b>' + FIN_ESSAI + '</b>.</p>')
    ancien = morceau(corps, '<div class="courriel__encart">', '</div>')
    corps = rep(corps, ancien, '<div class="courriel__encart"><b>Prochaine étape.</b> Regardez la démonstration et '
                'préparez votre espace. Aucun courrier ne part avant que vous vous abonniez.</div>')
    corps = rep(corps, 'Ouvrir la page « Vérification »</a></p>',
                'Voir la démonstration</a></p><p class="courriel__lien"><a class="lien" href="#">S’abonner</a></p>')
    ecrire('images-module-2b-EM02-accuse-de-reception.html', tete, corps, 'E-mail : votre société est créée', [
        'E-mail au propriétaire à la création de la société : il dit le dernier jour de l’essai (' + REGLE + ' l. 81).',
        '« Voir la démonstration » ouvre la démonstration publique ; « S’abonner » mène à la fenêtre du même nom ('
        + REGLE + ' l. 82 et 83).',
    ])


# 3. Premières étapes pendant l'essai --------------------------------------------------------------
def etape(icone, nom, detail):
    return ('<li class="etape-demarrage"><span class="etape-demarrage__icone">' + icone + '</span>'
            '<span class="etape-demarrage__textes"><span class="etape-demarrage__nom">' + nom + '</span>'
            '<span class="etape-demarrage__detail">' + detail + '</span></span>'
            '<span class="pastille pastille--attention"><span class="pastille__point"></span>À faire</span></li>')


def corps_etapes(source=ETAPES, fin_essai=FIN_ESSAI):
    tete, corps = lire(source)
    liste = morceau(corps, '<ul class="etapes-demarrage">', '</ul>')
    lis = re.findall(r'<li class="etape-demarrage[^"]*">.*?</li>', liste, flags=re.S)
    assert len(lis) == 6
    inscription, courrier, code, etabs, equipe, tva = lis
    i_fonctions = svg_apres(corps, 'class="p24-ico"')
    nouvelle = ('<ul class="etapes-demarrage">' + inscription
                + etape(I_OEIL, 'Voir la démonstration', 'PILIQI tel qu’il est en service')
                + etabs + equipe + tva
                + etape(i_fonctions, 'Choisir vos fonctions', 'Dans « Vos fonctions », plus bas')
                + etape(I_COURRIER, 'S’abonner',
                        'Vous payez votre abonnement, pour un mois ou pour une année ; le courrier recommandé part '
                        'aussitôt, et son code valide votre société.')
                + '</ul>')
    corps = rep(corps, liste, nouvelle)
    bandeau = morceau(corps, '<div class="bandeau bandeau--gris">', '</p></div></div>')
    carte = ('<section aria-label="Essai gratuit" class="p24-carte"><div class="p24-carte__tete">'
             '<div class="p24-carte__id"><span class="p24-ico">' + I_HORLOGE + '</span><div>'
             '<h2>Essai gratuit · il vous reste 14 jours</h2><p class="p24-sous">Jusqu’au ' + fin_essai
             + ', sans moyen de paiement.</p></div></div></div><div class="p24-btns">'
             + principal('S’abonner') + secondaire('Voir la démonstration') + '</div></section>')
    corps = rep(corps, bandeau, carte)
    corps = rep(corps, 'Les conditions générales de l’abonnement sont acceptées.',
                'Les conditions générales de l’abonnement s’acceptent en vous abonnant.')
    corps = rep(corps, 'Rien n’est facturé avant la validation ; vous changez votre choix jusque-là.',
                MOIS)
    corps = rep(corps, 'Votre choix se change jusqu’à la validation de la société.',
                'Votre choix se change jusqu’à votre paiement.')
    return tete, corps


def page_3():
    tete, corps = corps_etapes()
    ecrire('images-module-24-N24.11-premieres-etapes-essai.html', tete, corps, 'Bienvenue', [
        'Premières étapes pendant l’essai : les jours qui restent, « Voir la démonstration » et « S’abonner » ('
        + REGLE + ' l. 82).',
        'La société prépare son espace comme avant la validation (' + REGLE + ' l. 82).',
        '« S’abonner » est au propriétaire seul ; le courrier part une fois le paiement réussi, jamais avant.',
    ])


# 4, 5 et 17. Fenêtre « S'abonner » ----------------------------------------------------------------
ADRESSE_INTROUVABLE = (
    'Aucune adresse n’est lisible pour envoyer le courrier recommandé : le registre ne donne pas l’adresse du '
    'siège de votre entreprise. Vous pouvez vous abonner : aucun courrier ne partira, l’éditeur sera prévenu, et '
    'vous pourrez lui déposer des pièces depuis la page « Vérification ».')


def fenetre_abonnement(etat):
    tete, corps = corps_etapes()
    tete = tete.replace('</head>', STYLE_FENETRE)
    i_icone = svg_apres(corps, 'aria-label="Vos fonctions" class="p24-carte"')
    if etat == 'sans-adresse':
        _, e241 = lire(E241)
        i_alerte = svg_apres(e241, 'class="alerte alerte--attention"')
        courrier = ('<div class="alerte alerte--attention" role="alert">' + i_alerte + '<div class="alerte__texte"><p>'
                    + ADRESSE_INTROUVABLE + '</p></div></div>')
        confirmer = principal('Payer 51,60 €')
    else:
        courrier = ('<ul class="liste-donnees"><li><span>Courrier recommandé à</span><b>Étienne Garnier, président<br>'
                    '8 quai des Tonneliers, 33000 Bordeaux</b></li></ul>')
        confirmer = principal('Payer 51,60 € et recevoir le courrier', I_COURRIER)
    contenu = (
        '<ul class="liste-donnees">'
        '<li><span>Forfait, aucune fonction</span><b>13,00 € HT</b></li>'
        '<li><span>Établissement en plus : Le Petit Quai</span><b>20,00 € HT</b></li>'
        '<li><span>2 comptes en plus</span><b>10,00 € HT</b></li>'
        '<li><span>50 factures par mois</span><b>comprises</b></li>'
        '<li><span><b>Par mois</b></span><b>43,00 € HT (51,60 € TTC)</b></li>'
        '</ul>'
        '<p class="p24-sous">' + MOIS + '</p>'
        '<div class="champ"><span class="champ__libelle">Paiement</span><div class="p24-choix">'
        '<label class="p24-besoin p24-besoin--coche"><input checked name="rythme" type="radio"/> '
        '<span>Chaque mois</span></label><label class="p24-besoin"><input name="rythme" type="radio"/> '
        '<span>À l’année, 15 % de moins</span></label></div></div>'
        '<ul class="liste-donnees">'
        '<li><span>Moyen de paiement</span><b>' + CARTE + ' · <a class="lien" href="#">Changer</a></b></li></ul>'
        + courrier +
        '<label class="choix choix--case" for="cga"><input type="checkbox" id="cga" name="cga" checked>'
        '<span class="choix__marque" aria-hidden="true"></span><span class="choix__corps">'
        '<span class="choix__nom">J’accepte les conditions générales de l’abonnement.</span></span></label>'
        '<p class="p24-sous"><a class="lien" href="#">Lire les conditions de l’abonnement</a></p>')
    if etat == 'siren-pris':
        _, a2 = lire(A2)
        contenu += morceau(a2, '<div class="alerte alerte--danger"', '</p></div></div>')
        contenu += morceau(a2, '<p class="pub-note">', '</p>')
    if etat == 'refuse':
        _, a2 = lire(A2)
        rouge = morceau(a2, '<div class="alerte alerte--danger"', '</p></div></div>')
        contenu += re.sub(r'<p>.*</p>', '<p>Votre banque a refusé ce paiement. Rien n’est payé et aucun courrier n’est parti. '
                          'Recommencez, ou changez de moyen de paiement.</p>', rouge, flags=re.S)
    if etat == 'siren-pris':
        confirmer = rep(confirmer, 'href="#"', 'href="#" aria-disabled="true"')
    pied = secondaire('Annuler') + confirmer
    return tete, fenetre(corps, 'S’abonner', 'SAS Brasserie du Quai', contenu, pied, i_icone)


def page_4():
    tete, corps = fenetre_abonnement('normal')
    ecrire('images-module-24-N24.11-s-abonner.html', tete, corps, 'S’abonner', [
        'Le forfait, les fonctions et les options choisis, leur prix, le moyen de paiement, le destinataire et '
        'l’adresse du courrier (' + REGLE + ' l. 83).',
        '« Payer » règle un mois ou une année ; paiement réussi, le SIREN est pris, le courrier part et l’essai '
        'finit.',
        'Propriétaire seul ; le mois ou l’année commence à la saisie du code.',
    ])


def page_5():
    tete, corps = fenetre_abonnement('siren-pris')
    ecrire('images-module-24-N24.11-s-abonner-siren-deja-pris.html', tete, corps, 'S’abonner : SIREN déjà pris', [
        'Une autre société s’est abonnée avec ce SIREN avant celle-ci : seul ce refus s’affiche (' + REGLE
        + ' l. 40).',
        'Le refus s’affiche avant tout paiement : rien n’est payé, créé ni envoyé (isolation-et-lectures.md, '
        '« Le refus d’inscrire un SIREN déjà pris »).',
    ])


def page_17():
    tete, corps = fenetre_abonnement('sans-adresse')
    ecrire('images-module-24-N24.11-s-abonner-adresse-introuvable.html', tete, corps,
           'S’abonner : adresse introuvable', [
               'Aucune adresse lisible : la société paie son abonnement sans qu’aucun courrier ne parte (' + REGLE
               + ' l. 28).',
               'L’éditeur est prévenu et le dépôt de pièces s’ouvre aussitôt (' + REGLE + ' l. 28).',
           ])


# 6. E-mail « Votre courrier est parti » ------------------------------------------------------------
def page_6():
    tete, corps = courriel(
        'Votre paiement est reçu, votre courrier est parti', 'gerance.brasserie@exemple.fr',
        '<p>Votre paiement de <b>51,60 € TTC</b> est reçu le 03/12/2027. Le courrier recommandé est parti le même '
        'jour, au représentant légal, à l’adresse officielle du siège.</p><p>' + MOIS + '</p>'
        '<div class="courriel__encart"><b>Prochaine étape.</b> Saisissez le code de ce courrier : il valide la '
        'société et vaut jusqu’au 02/01/2028.</div>'
        + bouton_courriel('Ouvrir la page « Vérification »'))
    ecrire('images-module-2-EM-abonnement-courrier-parti.html', tete, corps,
           'E-mail : paiement reçu, courrier parti', [
        'E-mail au propriétaire une fois le paiement réussi : le courrier part aussitôt.',
        'Le code est unique, à usage unique, valable 30 jours (' + REGLE + ' l. 29).',
    ])


# 7. Vérification validée, moyen de paiement déjà donné ---------------------------------------------
def page_7():
    tete, corps = lire(E241)
    corps = rep(corps, morceau(corps, '<div class="alerte alerte--attention" role="alert">', '</p></div></div>'), '')
    bouton = morceau(corps, '<a class="bouton bouton--principal bouton--petit"', 'Ajouter un moyen de paiement</a>')
    corps = rep(corps, bouton, '')
    facture = morceau(corps, '<li><span>Première facture</span>', '</li>')
    corps = rep(corps, facture, '<li><span>Premier mois</span><b>51,60 € TTC, payé le 03/12/2027</b></li>'
                '<li><span>Moyen de paiement</span><b>' + CARTE + '</b></li>')
    # L'abonnement montré est celui qui a été payé : le forfait, sans fonction, et ses options.
    corps = rep(corps, 'le forfait et 8 fonctions, payés chaque mois : <b>109,00 € HT</b> (130,80 € TTC)',
                'le forfait, sans aucune fonction, payé chaque mois : <b>43,00 € HT</b> (51,60 € TTC)')
    corps = rep(corps, 'Forfait 13,00 € HT et vos fonctions, ramenés au Plafond de 79 € HT par mois. ',
                'Forfait 13,00 € HT, 1 établissement et 2 comptes en plus. ')
    # Une bulle ne tient pas dans un paragraphe : le bloc devient une division.
    ligne = morceau(corps, '<p class="p24-sous">Forfait 13,00', ' dans votre forfait.</p>')
    corps = rep(corps, ligne, '<div' + ligne[2:-4] + '</div>')
    for nom in ('Charges', 'TVA'):
        lien = re.findall(r'<(?:button|a) class="ni[^"]*"[^>]*>(?:(?!</(?:button|a)>).)*?<span class="nl">' + nom
                          + r'</span>(?:(?!</(?:button|a)>).)*</(?:button|a)>', corps, flags=re.S)
        assert len(lien) == 1, (nom, len(lien))
        corps = rep(corps, lien[0], '')
    ecrire('images-module-24-E24.1-verification-validee-abonnement-proprietaire.html', tete, corps,
           'Vérification de la société', [
               'La société a donné son moyen de paiement et payé son premier mois en s’abonnant.',
               'Le mois commence à la saisie du code (' + REGLE + ' l. 83).',
           ])


# 8, 9, 10 et 14. Pages à part de Cobalt Atelier ----------------------------------------------------
def page_close(role, initiale, etat, titre_page, sous_titre, puces, boutons):
    tete, corps = lire(X1)
    corps = rep(corps, 'title="J. Lambert · Inscription close · SARL Garage Lambert">JL</span>',
                'title="' + role + ' · ' + etat + ' · SAS Cobalt Atelier">' + initiale + '</span>')
    corps = rep(corps, '<b>J. Lambert</b><small>Inscription close · SARL Garage Lambert</small>',
                '<b>' + role + '</b><small>' + etat + ' · SAS Cobalt Atelier</small>')
    corps = rep(corps, morceau(corps, '<h1 class="pub-titre">', '</h1>'), '<h1 class="pub-titre">' + titre_page + '</h1>')
    corps = rep(corps, morceau(corps, '<p class="pub-sous-titre">', '</p>'),
                '<p class="pub-sous-titre">' + sous_titre + '</p>')
    ul = morceau(corps, '<ul class="consequences">', '</ul>')
    icone = svg_apres(ul, '<li>')
    if puces is not None:
        corps = rep(corps, ul, '<ul class="consequences">' + ''.join(
            '<li>' + icone + '<span>' + p + '</span></li>' for p in puces) + '</ul>')
    zone = morceau(corps, '<div class="pub-actions">', '</div>')
    icones = re.findall(r'<svg.*?</svg>', zone, flags=re.S)
    assert len(icones) == 3
    existants = {'Télécharger mes données': icones[0], 'Votre profil': icones[1], 'Déconnexion': icones[2]}
    html = '<div class="pub-actions">'
    for k, nom in enumerate(boutons):
        html += ('<a class="bouton bouton--' + ('principal' if k == 0 else 'secondaire')
                 + ' bouton--large" href="#">' + existants.get(nom, '') + nom + '</a>')
    corps = rep(corps, zone, html + '</div>')
    return tete, corps


def essai_termine_proprietaire():
    return page_close('Propriétaire', 'P', 'Essai terminé', 'Votre essai gratuit est terminé',
                      'Vos données vous attendent jusqu’au <b>' + C_CLOSE + '</b>.',
                      ['S’abonner rouvre votre espace tel qu’il était.'],
                      ['S’abonner', 'Quitter PILIQI', 'Télécharger mes données', 'Votre profil', 'Déconnexion'])


def page_8():
    tete, corps = essai_termine_proprietaire()
    ecrire('images-module-2-X2-essai-termine-proprietaire.html', tete, corps, 'Votre essai gratuit est terminé', [
        'Essai fini sans abonnement (jusqu’au ' + C_FIN + ') : chaque compte ne voit que cette page (' + REGLE
        + ' l. 85).',
        '« S’abonner » et « Quitter PILIQI » sont au propriétaire seul ; s’abonner rouvre l’espace tel qu’il était ('
        + REGLE + ' l. 85).',
        'Sans abonnement 30 jours après la fin de l’essai, l’inscription est close (' + REGLE + ' l. 48).',
    ])


def page_9():
    tete, corps = page_close('Administrateur', 'A', 'Essai terminé', 'Votre essai gratuit est terminé',
                             'Vos données vous attendent jusqu’au <b>' + C_CLOSE + '</b>.',
                             ['Le propriétaire de votre société peut s’abonner.'],
                             ['Télécharger mes données', 'Votre profil', 'Déconnexion'])
    ecrire('images-module-2-X2-essai-termine-administrateur.html', tete, corps, 'Votre essai gratuit est terminé', [
        'La même page pour un autre compte que le propriétaire : ni « S’abonner » ni « Quitter PILIQI » (' + REGLE
        + ' l. 85).',
    ])


def page_10():
    tete, corps = essai_termine_proprietaire()
    _, p4 = lire(P4)
    i_cadenas = svg_apres(p4, 'class="fenetre__icone"')
    icone = svg_apres(morceau(corps, '<ul class="consequences">', '</ul>'), '<li>')
    contenu = ('<ul class="consequences">' + ''.join('<li>' + icone + '<span>' + p + '</span></li>' for p in [
        'Votre inscription est close aussitôt.',
        'Vos données sont effacées 30 jours après.',
        '<a class="lien" href="#">Téléchargez-les</a> avant.',
    ]) + '</ul>'
        '<div class="champ champ--large"><label class="champ__libelle" for="actuel">Mot de passe actuel</label>'
        '<div class="champ__rangee"><input class="champ__saisie" id="actuel" name="actuel" type="password" '
        'value="••••••••••"><button type="button" class="champ__oeil" aria-label="Afficher le mot de passe">'
        + I_OEIL + '</button></div></div>')
    pied = secondaire('Annuler') + '<a class="bouton bouton--danger" href="#">Quitter PILIQI</a>'
    corps = rep(corps, '<header class="top">', '<header class="top" inert>')
    corps = rep(corps, '<main class="centre-simple" id="main">', '<main class="centre-simple" id="main" inert>')
    corps = fenetre(corps, 'Quitter PILIQI', 'SAS Cobalt Atelier', contenu, pied, i_cadenas)
    # Règles absentes de la page de départ : bouton de danger et corps de fenêtre.
    source, _ = lire(FICHE)
    ajout = regles_css(source, r'\.bouton--danger(?![\w-])') + ('.fenetre__corps{display:grid;gap:14px;min-width:0}'
                                                        '#app:has(>.voile){min-height:100vh}')
    assert tete.count('</head>') == 1
    tete = tete.replace('</head>', '<style>' + ajout + '</style></head>')
    ecrire('images-module-2-X2-quitter-piliqi.html', tete, corps, 'Quitter PILIQI', [
        '« Quitter PILIQI », au propriétaire seul, clôt l’inscription aussitôt (' + REGLE + ' l. 86).',
        'Un essai jamais abonné s’efface 30 jours après la clôture (conservation-et-effacements.md l. 29).',
    ])


def page_14():
    tete, corps = page_close(
        'Propriétaire', 'P', 'Inscription close', 'Inscription close le ' + C_CLOSE,
        'Votre société ne s’est pas abonnée après son essai gratuit. L’inscription de Cobalt Atelier, SIREN '
        '<span class="nombre-fixe">002 905 669</span>, est close et son SIREN est libéré.',
        None, ['Télécharger mes données', 'Votre profil', 'Déconnexion'])
    ecrire('images-module-2-X1-inscription-close-apres-l-essai.html', tete, corps, 'Inscription close', [
        'Sans abonnement 30 jours après la fin de l’essai (' + C_FIN + '), l’inscription est close et le SIREN '
        'libéré (' + REGLE + ' l. 48).',
        'Le compte ne voit plus que cette page (' + REGLE + ' l. 50).',
    ])


# 11 à 13. E-mails de l'essai -----------------------------------------------------------------------
DEST = '<span class="a-remplir">[adresse du propriétaire]</span>'


def page_mail(nom, nom_titre, objet, contenu, lignes):
    tete, corps = courriel(objet, DEST, contenu + bouton_courriel('S’abonner'))
    ecrire(nom, tete, corps, nom_titre, lignes)


def page_11():
    page_mail(
        'images-module-2-EM-essai-finit-dans-trois-jours.html', 'E-mail : fin de l’essai dans trois jours',
        'Votre essai gratuit finit dans trois jours',
        '<p>L’essai gratuit de <b>Cobalt Atelier</b> finit le <b>' + C_FIN + '</b> au soir.</p>'
        '<p>Abonnez-vous pour garder votre espace ouvert : le courrier recommandé part à ce moment-là.</p>',
        ['E-mail au propriétaire trois jours avant la fin de l’essai (' + REGLE + ' l. 86).'])


def page_12():
    page_mail(
        'images-module-2-EM-essai-termine.html', 'E-mail : essai terminé', 'Votre essai gratuit est terminé',
        '<p>L’essai gratuit de <b>Cobalt Atelier</b> s’est terminé le <b>' + C_FIN + '</b> : votre espace est '
        'bloqué.</p><p>Vos données vous attendent jusqu’au <b>' + C_CLOSE + '</b>. S’abonner rouvre votre espace '
        'tel qu’il était.</p>',
        ['E-mail au propriétaire le jour où l’espace se bloque (' + REGLE + ' l. 85 et 86).'])


def page_13():
    page_mail(
        'images-module-2-EM-inscription-close-dans-sept-jours.html', 'E-mail : clôture dans sept jours',
        'Votre inscription sera close dans sept jours',
        '<p>Sans abonnement, l’inscription de <b>Cobalt Atelier</b> sera close le <b>' + C_CLOSE + '</b>.</p>'
        '<p>Abonnez-vous avant cette date pour retrouver votre espace, ou téléchargez vos données.</p>',
        ['E-mail au propriétaire sept jours avant la clôture (' + REGLE + ' l. 86).',
         'La clôture vient 30 jours après la fin de l’essai (' + REGLE + ' l. 48).'])


# 15. Fiche d'une société en essai, espace de l'éditeur ---------------------------------------------
def page_15():
    tete, corps = lire(FICHE)
    corps = rep(corps, '<span class="pastille pastille--neutre"><span class="pastille__point"></span>Inscription close</span>',
                '<span class="pastille pastille--info"><span class="pastille__point"></span>Essai gratuit</span>')
    bandeau = morceau(corps, '<div class="p24-bandeau" role="status">', '</div></div>')
    icone = svg_apres(bandeau, 'role="status"')
    corps = rep(corps, bandeau, '<div class="p24-bandeau" role="status">' + icone + '<div><b>Essai gratuit.</b> '
                'Dernier jour : ' + C_FIN + '. Aucun courrier parti, aucun abonnement.</div></div>')
    etapes = morceau(corps, '<ol class="p25-etapes">', '</ol>')
    creee = morceau(etapes, '<li class="ok">', '</li>')
    creee_neuve = rep(creee, '02/10/2027', C_CREEE)

    def suite(classe, n, nom, detail):
        return ('<li class="' + classe + '"><span class="n">' + str(n) + '</span><div><b>' + nom
                + '</b><span class="t">' + detail + '</span></div></li>')

    corps = rep(corps, etapes, '<ol class="p25-etapes">' + creee_neuve
                + suite('en', 2, 'Essai gratuit', 'Dernier jour : ' + C_FIN)
                + suite('', 3, 'Abonnement', 'Aucun')
                + suite('', 4, 'Courrier recommandé', 'Aucun courrier parti')
                + '</ol>')
    ecrire('images-module-25-N25.4-fiche-societe-essai.html', tete, corps, 'SAS Cobalt Atelier', [
        'Société créée le ' + C_CREEE + ', en essai jusqu’au soir du ' + C_FIN + ' (' + REGLE + ' l. 81).',
        'Ni courrier ni abonnement : le courrier ne part qu’une fois l’abonnement payé.',
        'Un essai ne prend pas le SIREN (' + REGLE + ' l. 18).',
    ])


# 16 et 18. Accueil du cabinet pendant ses quatorze jours ------------------------------------------
def accueil_cabinet():
    tete, corps = lire(CABINET)
    corps = rep(corps, '<span class="badge">5</span>', '')
    corps = rep(corps, 'vendredi 3 décembre 2027', 'samedi 26 décembre 2026')
    corps = rep(corps, '<span class="pastille pastille--attention"><span class="pastille__point"></span>Cabinet en attente</span>',
                '<span class="pastille pastille--info"><span class="pastille__point"></span>Période d’essai</span>')
    bandeau = morceau(corps, '<div class="bandeau">', '</p></div></div>')
    icone = svg_apres(bandeau, '<div class="bandeau">')
    corps = rep(corps, bandeau, '<div class="bandeau">' + icone + '<div class="bandeau__corps">'
                '<p class="bandeau__titre">Il vous reste 14 jours pour demander le courrier</p>'
                '<p class="bandeau__texte">Jusqu’au 09/01/2027. Préparez en attendant votre équipe, vos méthodes et '
                'vos modèles.</p><div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:10px">'
                + principal('Demander le courrier') + secondaire('Voir la démonstration') + '</div></div></div>')
    etapes = morceau(corps, '<ol class="etapes13">', '</ol>')
    lis = re.findall(r'<li>.*?</li>', etapes, flags=re.S)
    assert len(lis) == 5
    modele = lis[2]
    icone_no = svg_apres(modele, 'class="no"')

    def li(nom, detail):
        return ('<li><span class="no" role="img" aria-label="À faire">' + icone_no + '</span><div>'
                '<a class="lien-discret" href="#">' + nom + '</a> <span class="pastille pastille--attention">'
                '<span class="pastille__point"></span>À faire</span><p>' + detail + '</p></div></li>')

    assert '>Créer vos membres et déclarer vos experts-comptables</a>' in modele
    corps = rep(corps, etapes, '<ol class="etapes13">'
                + li('Demander le courrier', 'Le courrier recommandé part à ce moment-là.')
                + li('Saisir le code du courrier recommandé', 'Il valide votre cabinet.')
                + li('Faire vérifier votre inscription à l’Ordre', 'Avant d’inviter vos clients.')
                + li('Créer vos membres et déclarer vos experts-comptables', 'Possible dès aujourd’hui.')
                + li('Inviter vos clients', 'Après la vérification de l’Ordre.')
                + li('Composer l’équipe de chaque dossier', 'Dès qu’un client accepte votre invitation.')
                + '</ol>')
    corps = rep(corps, '1 sur 5', '0 sur 6')
    # La page ne garde que les étapes : avant la validation, ni dossier ni client.
    i = corps.index('<div class="chiffres">')
    j = corps.index('<section class="carte">', i)
    corps = corps[:i] + corps[j:]
    i = corps.index('<section class="carte verif13">')
    j = corps.index('</main>', i)
    corps = corps[:i] + '</div>' + corps[j:]
    return tete, corps


def page_16():
    tete, corps = accueil_cabinet()
    ecrire('images-module-13-R13.1-accueil-essai.html', tete, corps, 'Accueil du cabinet', [
        'Le cabinet, qui a PILIQI gratuit, a les mêmes quatorze jours ; « Demander le courrier » y tient lieu de '
        '« S’abonner », sans prix ni moyen de paiement (' + REGLE + ' l. 84).',
        'Les premières étapes disent les jours qui restent, avec « Voir la démonstration » (' + REGLE + ' l. 82).',
        'Le courrier part à la demande, jamais avant (' + REGLE + ' l. 25).',
    ])


def page_18():
    tete, corps = accueil_cabinet()
    contenu = ('<ul class="liste-donnees"><li><span>Destinataire</span><b>Claire D., présidente de Cabinet Exemple'
               '</b></li><li><span>Adresse du siège</span><b>18 rue de la République, 69002 Lyon</b></li></ul>'
               '<p style="margin:0">Il porte le code qui valide votre cabinet, valable 30 jours.</p>')
    pied = secondaire('Annuler') + principal('Demander le courrier', I_COURRIER)
    corps = rep(corps, '<header class="top">', '<header class="top" inert>')
    corps = rep(corps, '<div class="shell">', '<div class="shell" inert>')
    corps = fenetre(corps, 'Demander le courrier', 'Cabinet Exemple', contenu, pied, I_COURRIER)
    assert tete.count('</head>') == 1
    tete = tete.replace('</head>', STYLE_FENETRE)
    ecrire('images-module-13-R13.1-demander-le-courrier.html', tete, corps, 'Demander le courrier', [
        '« Demander le courrier » montre le destinataire et l’adresse du siège, sans prix ni moyen de paiement ('
        + REGLE + ' l. 83 et 84).',
        'Code unique, à usage unique, valable 30 jours (' + REGLE + ' l. 29).',
        'Confirmer prend le SIREN, fait partir le courrier et met fin à l’essai (' + REGLE + ' l. 83).',
    ])


# 19. Prélèvement en cours : le courrier part une fois l'argent reçu ----------------------------------
def page_19():
    tete, corps = corps_etapes()
    carte = morceau(corps, '<section aria-label="Essai gratuit" class="p24-carte">', '</section>')
    corps = rep(corps, carte, '<section aria-label="Paiement en cours" class="p24-carte"><div class="p24-carte__tete">'
                '<div class="p24-carte__id"><span class="p24-ico">' + I_HORLOGE + '</span><div>'
                '<h2>Paiement en cours : votre courrier part dès qu’il est reçu</h2><p class="p24-sous">'
                '51,60 € TTC, par prélèvement, le 03/12/2027. Votre banque le règle en quelques jours.</p>'
                '</div></div></div></section>')
    liste = morceau(corps, '<ul class="etapes-demarrage">', '</ul>')
    lis = re.findall(r'<li class="etape-demarrage[^"]*">.*?</li>', liste, flags=re.S)
    assert len(lis) == 7
    corps = rep(corps, liste, '<ul class="etapes-demarrage">' + ''.join(lis[:5]) + '</ul>')
    corps = rep(corps, morceau(corps, '<section aria-label="Vos fonctions" class="p24-carte"', '</section>'), '')
    ecrire('images-module-24-N24.11-paiement-en-cours.html', tete, corps, 'Bienvenue : paiement en cours', [
        'Un prélèvement réussit quand la banque l’a réglé : jusque-là, l’espace reste ouvert et « S’abonner » ne se '
        'montre plus (' + REGLE + ' l. 91).',
        'Les choix payés ne changent plus avant la validation (' + REGLE + ' l. 89).',
    ])


# 20. Paiement refusé ---------------------------------------------------------------------------------
def page_20():
    tete, corps = fenetre_abonnement('refuse')
    ecrire('images-module-24-N24.11-s-abonner-paiement-refuse.html', tete, corps, 'S’abonner : paiement refusé', [
        'Un paiement refusé ne prend pas le SIREN et n’envoie rien ; la société recommence (' + REGLE + ' l. 91).',
    ])


# 21. Premières étapes d'un micro-entrepreneur pendant l'essai ------------------------------------------
def page_21():
    tete, corps = corps_etapes('images-module-24/N24.11-premieres-etapes-micro-entrepreneur.html', '10/03/2027')
    corps = rep(corps, '<section aria-label="Vos fonctions" class="p24-carte">',
                '<section aria-label="Vos fonctions" class="p24-carte" style="margin-top:24px">')
    ecrire('images-module-24-N24.11-premieres-etapes-micro-entrepreneur.html', tete, corps, 'Bienvenue', [
        'Premières étapes d’un micro-entrepreneur pendant l’essai (' + REGLE + ' l. 82).',
    ])


os.makedirs(PAGES, exist_ok=True)
for n in range(1, 22):
    globals()['page_%d' % n]()
    print('page', n, 'faite')
