"""Dessin du lot W26b (lots/W26b.json, consignes-w26b.md) : 5 pages nouvelles, 10 pages corrigées, liens et LISEZMOI.

  python3 -I dessiner.py --essai
      Écrit tout sous travail/W26b/essai/ (copies des pages, fichiers du lot, images factices), lance la porte du lot en mode
      --dessin avec ses chemins tournés vers ces copies, et ne touche ni à la maquette ni aux fichiers du lot.

  python3 -I dessiner.py
      Le vrai dessin. REFUSE de tourner tant que travail/W26b/avant-dessin.json n'existe pas (reindexer.py --noter, après
      l'intégration de W26a), ou si une page de départ ou à corriger n'est plus la page notée. Garde les copies d'avant
      dans travail/W26/avant/W26b/, écrit les pages, les deux fichiers de liens et le LISEZMOI, puis dit les captures à
      lancer. Les captures et la porte se lancent ensuite.

Aucun remplacement ne touche à la barre d'onglets ni aux lignes de bande que W26a change : chacun vise un seul endroit du
corps de la page, hors de la bande, et s'arrête s'il ne trouve pas exactement cet endroit."""
import hashlib
import importlib.util
import json
import os
import re
import shutil
import sys

W0 = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC0 = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
ICI = W0 + 'travail/W26b/essai/'
ESSAI = '--essai' in sys.argv
EC = ICI + 'EC/' if ESSAI else EC0
W = ICI + 'W/' if ESSAI else W0
NOTE = W + 'travail/W26b/avant-dessin.json'
AVANT = W + 'travail/W26/avant/W26b/'
LOT = json.load(open(W0 + 'lots/W26b.json', encoding='utf8'))


class Arret(SystemExit):
    pass


def lire(f):
    with open(f, encoding='utf-8') as h:
        return h.read()


def ecrire(f, s):
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, 'w', encoding='utf-8') as h:
        h.write(s)


def sha(f):
    with open(f, 'rb') as h:
        return hashlib.sha256(h.read()).hexdigest()


BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)


def la_bande(s, ou):
    ms = list(BANDE.finditer(s))
    if len(ms) != 1:
        raise Arret('%s : %d bandes au lieu d’une' % (ou, len(ms)))
    return ms[0]


def hors_bande(s, ancien, nouveau, ou, n=1):
    """Remplace exactement n occurrences de `ancien` dans le corps, hors de la bande et hors du <head>."""
    m = la_bande(s, ou)
    corps = s.find('<body')
    parts = [s[:corps], s[corps:m.start()], s[m.start():m.end()], s[m.end():]]
    total = parts[1].count(ancien) + parts[3].count(ancien)
    if total != n:
        raise Arret('%s : « %s » trouvé %d fois au lieu de %d' % (ou, ancien[:90], total, n))
    parts[1] = parts[1].replace(ancien, nouveau)
    parts[3] = parts[3].replace(ancien, nouveau)
    return ''.join(parts)


def montant(s, ancien, nouveau, ou):
    """hors_bande pour un texte qui porte des montants : les milliers y sont séparés par une espace fine insécable."""
    def fine(t):
        return re.sub(r'(?<=\d) (?=\d{3})', '\u202f', t)
    return hors_bande(s, fine(ancien), fine(nouveau), ou)


def sans_marques(s, ou):
    """Enlève de l'écran (hors de la bande) les marques de travail : classes, étiquettes et pointillés ; l'élément reste."""
    m = la_bande(s, ou)
    corps = s.find('<body')

    def net(t):
        def classes(c):
            gardees = [x for x in c.group(1).split()
                       if x not in ('ajout', 'ajout-col', 'ajout-ligne', 'correction') and not x.startswith('correction--')]
            return ' class="%s"' % ' '.join(gardees) if gardees else ''
        t = re.sub(r'\sclass="([^"]*)"', classes, t)
        t = re.sub(r'\sdata-etiquette="[^"]*"', '', t)
        return re.sub(r'\sstyle="outline:2px dashed[^"]*"', '', t)

    return s[:corps] + net(s[corps:m.start()]) + m.group(0) + net(s[m.end():])


def titre(s, t, ou):
    s, n = re.subn(r'<title>.*?</title>', lambda _: '<title>%s · PILIQI</title>' % t, s, count=1, flags=re.S)
    if n != 1:
        raise Arret('%s : pas de <title>' % ou)
    return s


MARQUE_CSS = ('.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;'
              'white-space:nowrap}', '.marque--nouveau{color:var(--m1-accent-texte)}')


def css_avant_fin(s, regles):
    manque = [r for r in regles if r not in s]
    if manque:
        i = s.rfind('</style>', 0, s.find('<body'))
        s = s[:i] + ''.join(manque) + s[i:]
    return s


def bande_neuve(s, lignes, ou):
    """Vide la liste de la bande et écrit les lignes d'une page nouvelle."""
    m = la_bande(s, ou)
    b = m.group(0)
    i = b.find('<ul class="annotation__liste">')
    j = b.rfind('</ul>')
    if i < 0 or j < 0:
        raise Arret('%s : liste de la bande introuvable' % ou)
    b = b[:i + len('<ul class="annotation__liste">')] + ''.join('<li>%s</li>' % l for l in lignes) + b[j:]
    s = s[:m.start()] + b + s[m.end():]
    return css_avant_fin(s, MARQUE_CSS)


def bande_changee(bande, ligne, ou):
    """Ajoute « Changé » en tête de la liste de la bande."""
    cle = '<ul class="annotation__liste">'
    if bande.count(cle) != 1:
        raise Arret('%s : liste de la bande introuvable' % ou)
    return bande.replace(cle, cle + '<li><b>Changé</b> · %s</li>' % ligne)


def ajouter_changee(s, ligne, ou):
    m = la_bande(s, ou)
    return s[:m.start()] + bande_changee(m.group(0), ligne, ou) + s[m.end():]


NOUVEL = '<b class="marque marque--nouveau">Nouvel écran</b> · '
AJOUT = '<b>Ajout</b> · '


# ------------------------------------------------------------------------------------------------------------ pages nouvelles
def x1_fenetre(src):
    """W26b-1 : la fenêtre « Télécharger mes données » de J. Lambert par-dessus « Inscription close »."""
    ou = 'W26b-1'
    s = lire(src + 'images-module-1d/images-module-2-X1-inscription-close.html')
    p16 = lire(src + 'images-module-1d/images-module-2b-P16-profil-telecharger-mes-donnees.html')
    i = p16.find('<div class="voile voile--centre">')
    j = p16.find('</section></div>', i)
    if i < 0 or j < 0:
        raise Arret(ou + ' : fenêtre du modèle introuvable')
    fen = p16[i:j + len('</section></div>')]
    fen = fen.replace('Compte C. Ferrand', 'Compte J. Lambert')
    k = fen.find('<div class="alerte alerte--info"')
    a = fen.find('<p>', k)
    z = fen.find('</p>', a)
    fen = fen[:a] + ('<p>Le fichier contient les données de votre compte : identité, adresses, connexions, appareils de '
                     'confiance, acceptations des conditions.</p>') + fen[z + len('</p>'):]
    if fen.count(' checked') != 2:
        raise Arret(ou + ' : les deux formats du modèle ne sont pas retrouvés')
    s = titre(s, 'Télécharger mes données', ou)
    s = hors_bande(s, '<header class="top">', '<header class="top" inert>', ou)
    s = hors_bande(s, '<main class="centre-simple" id="main">', '<main class="centre-simple" id="main" inert>', ou)
    s = hors_bande(s, '</main>', '</main>' + fen, ou)
    s = css_avant_fin(s, ('.fenetre__corps{display:grid;gap:14px;min-width:0}', '.voile{min-height:max(100%,100vh)}'))
    s = bande_neuve(s, [
        NOUVEL + 'Télécharger mes données, compte d’une inscription close : la fenêtre par-dessus « Inscription close » '
        'demande le format et le mot de passe actuel (inscription-et-verification.md l. 50).',
        AJOUT + 'le fichier des données du compte (identité, adresses, connexions, appareils de confiance, acceptations des '
        'conditions), en JSON et en PDF, les deux cochés comme sur la fenêtre du profil (connexion-et-securite.md l. 59).',
    ], ou)
    return sans_marques(s, ou)


def picto_de_reussite(src, ou):
    """Début du bandeau de réussite (ouverture et pictogramme), dans la forme de R14.2."""
    b = re.search(r'<div class="co ok" role="status">\s*<svg.*?</svg>',
                  lire(src + 'images-module-14/R14.2-fenetre-ajouter-une-charge-apres.html'), re.S)
    if not b:
        raise Arret(ou + ' : bandeau du modèle introuvable')
    return b.group(0)


def impots_apres(src):
    """W26b-2 : « Impôts et taxes » de Jean P. après le dépôt de la liasse noté."""
    ou = 'W26b-2'
    s = lire(src + 'images-module-1d/images-module-18-F18.8-N17.10-impots-et-taxes-expert-comptable-declare.html')
    s = titre(s, 'Impôts et taxes · dépôt noté', ou)
    i = s.find('<b>Liasse fiscale 2027 (2065 et annexes)</b>')
    if i < 0 or s.count('<b>Liasse fiscale 2027 (2065 et annexes)</b>') != 1:
        raise Arret(ou + ' : ligne de la liasse introuvable')
    fin = s.find('</li>', i)
    ligne = s[i:fin]
    neuve, n = re.subn(r'(?:\s*<small>.*?</small>)+', '<small>Déposée le 12/05/2028 par Jean P. · accusé en pièce jointe</small>',
                       ligne, count=1, flags=re.S)
    neuve, m = re.subn(r'<span class="chip[^"]*">\s*Planifié\s*</span>', '<span class="chip ok s">Faite</span>', neuve)
    if n != 1 or m != 1 or 'Télétransmise' in neuve or 'date légale' in neuve:
        raise Arret(ou + ' : ligne de la liasse d’une forme inattendue : ' + ligne[:300])
    s = s[:i] + neuve + s[fin:]
    s = hors_bande(s, ' (Q17.2)', '', ou)
    s = menu_reference(src, s, ou, 'Impôts et taxes')
    bandeau = picto_de_reussite(src, ou) + '<div class="cot"><b>Dépôt noté : liasse fiscale 2027.</b></div></div>'
    a = s.find('<main')
    k = s.find('<div class="grid g2">', a)
    if a < 0 or k < 0:
        raise Arret(ou + ' : contenu principal introuvable')
    s = s[:k] + bandeau + s[k:]
    s = bande_neuve(s, [
        NOUVEL + '« Impôts et taxes » après « Enregistrer le dépôt », vu par Jean P., expert-comptable déclaré : la liasse '
        'fiscale 2027 passe à « Faite » (cabinets.md l. 83).',
        AJOUT + '« Déposée le 12/05/2028 par Jean P. · accusé en pièce jointe » et le bandeau « Dépôt noté » : '
        'l’expert-comptable déclaré note les dépôts de la société (cabinets.md l. 83).',
        AJOUT + 'le menu de l’expert-comptable déclaré, « Impôts et taxes » allumée (ecrans.md l. 99 ; cabinets.md l. 83 et '
        'l. 84).',
        '<b>Note</b> · la fenêtre « Noter un dépôt » garde son ancien menu, à reprendre avec les autres pages de Jean P.',
    ], ou)
    return sans_marques(s, ou)


def ligne_de_charge(s, ident, ou):
    a = s.find('<tr class="chx-r" data-charge="%s">' % ident)
    z = s.find('</tr>', a)
    if a < 0 or z < 0 or s.count('data-charge="%s"' % ident) != 1:
        raise Arret('%s : ligne de la charge %s introuvable' % (ou, ident))
    return a, z + len('</tr>')


def charge_validee(src):
    """W26b-3 : « Charges » du dossier 0633 vue par Inès B., après « Valider » sur la charge Fret Express."""
    ou = 'W26b-3'
    s = lire(src + 'images-module-17/F17.12-R14.2-charges-collaboratrice.html')
    s = titre(s, 'Charges · charge validée', ou)

    a, z = ligne_de_charge(s, 'e286', ou)
    validee = s[a:z]
    etat = re.search(r'<td class="chx-et">.*?</td>', validee, re.S).group(0)
    corriger = re.search(r'<button type="button" class="[^"]*" data-a="chcorr".*?</button>', validee, re.S).group(0)
    corriger = corriger.replace('e:e286:loyer', 'p:pc21').replace('data-id="e286"', 'data-id="pc21"')

    a, z = ligne_de_charge(s, 'pc21', ou)
    ligne = s[a:z]
    if 'N° FE-27-4410' not in ligne or '222,00 €' not in ligne or '37,00 €' not in ligne:
        raise Arret(ou + ' : la ligne pc21 n’est plus la charge Fret Express de 222,00 €')
    ligne, n = re.subn(r'<td class="chx-et">.*?</td>', lambda _: etat, ligne, count=1, flags=re.S)
    ligne, m = re.subn(r'<button type="button" class="[^"]*" data-a="chval".*?</button>', lambda _: corriger, ligne, count=1,
                       flags=re.S)
    ligne, k = re.subn(r'\s*<button type="button" class="[^"]*" data-a="(?:chsc|chrenv|chdel)".*?</button>', '', ligne,
                       flags=re.S)
    if n != 1 or m != 1 or k != 3:
        raise Arret('%s : gestes de la ligne inattendus (%d, %d, %d)' % (ou, n, m, k))
    s = s[:a] + ligne + s[z:]

    # tuiles de l'année : + 185,00 € HT, + 37,00 € de TVA
    s = montant(s, '>51 699,40 €<', '>51 884,40 €<', ou)
    s = montant(s, 'Hors taxes · 116 charges validées', 'Hors taxes · 117 charges validées', ou)
    s = montant(s, '>9 500,43 €<', '>9 537,43 €<', ou)
    s, n = re.subn(r'(data-total="a_valider">\s*<dt>À valider</dt>\s*<dd class="v pc-wa">)2(</dd>)', r'\g<1>1\g<2>', s)
    if n != 1:
        raise Arret(ou + ' : compteur « À valider » introuvable')

    # case de novembre de « Transport de marchandises »
    case = re.compile(r'<button type="button" class="piliqi-charges__case piliqi-charges__case--a_valider"'
                      r'(?=[^>]*data-ty="transport_marchandises")(?=[^>]*data-ym="2027-11")[^>]*>!</button>')
    ms = case.findall(s)
    if len(ms) != 1:
        raise Arret('%s : case de novembre trouvée %d fois' % (ou, len(ms)))
    verte = (ms[0].replace('case--a_valider', 'case--validee').replace('title="À valider"', 'title="Validée"')
             .replace(': À valider"', ': Validée"').replace('data-case="a_valider"', 'data-case="validee"')
             .replace('>!</button>', '>✓</button>'))
    s = hors_bande(s, ms[0], verte, ou)

    # TVA de novembre et du 4e trimestre : la charge passe des « à valider » aux « validées » ; l'estimation ne bouge pas
    s = montant(s, 'achats 8 318,20 € + charges validées 706,80 €', 'achats 8 318,20 € + charges validées 743,80 €', ou)
    s = montant(s, '>9 025,00 €<', '>9 062,00 €<', ou)
    s = montant(s, '>5 287,00 €<', '>5 250,00 €<', ou)
    s = montant(s, 'avec les 2 charges à valider', 'avec la charge à valider', ou)
    s = montant(s, 'data-l="TVA déductible">17 785,00 €<', 'data-l="TVA déductible">17 822,00 €<', ou)
    s = montant(s, 'data-l="TVA du trimestre">10 007,00 €<', 'data-l="TVA du trimestre">9 970,00 €<', ou)
    s = montant(s, 'data-l="TVA à payer">10 007,00 €<', 'data-l="TVA à payer">9 970,00 €<', ou)
    s = montant(s, 'TVA du trimestre 10 007,00 € − crédit reporté', 'TVA du trimestre 9 970,00 € − crédit reporté', ou)

    # bandeau de réussite, dans la forme de R14.2
    bandeau = (picto_de_reussite(src, ou) + '<div class="cot"><b>Charge validée : Transport de marchandises, Fret Express '
               '(FE-27-4410).</b></div></div>')
    s = hors_bande(s, '<div class="fi-stack">', '<div class="fi-stack">' + bandeau, ou)
    s = bande_neuve(s, [
        NOUVEL + 'Charge validée, vue par Inès B., collaboratrice comptable : la charge Fret Express du dossier 0633 après '
        '« Valider » (charges-et-tva.md l. 20).',
        AJOUT + 'la ligne « Validée par le cabinet » ne se modifie plus : « Corriger » remplace « Valider », « Modifier », '
        '« Renvoyer au client » et « Supprimer » (charges-et-tva.md l. 46).',
        AJOUT + 'les totaux de l’année, la case de novembre, la TVA du mois et celle du trimestre comptent la charge parmi les '
        'validées ; l’estimation, qui comptait déjà les charges à valider, ne change pas (charges-et-tva.md l. 46).',
        '<b>Note</b> · l’estimation reprend celle de F17.12-R14.2 (écart de 371 € pour 99,21 € de TVA à valider), à revoir à part.',
    ], ou)
    return sans_marques(s, ou)


# ------------------------------------------------------------------------------------- fenêtres de lecture du suivi des pièces
FOND_14 = 'images-module-14/R14.1-fenetre-poser-une-question-apres.html'


def modele_14(src, nom, ou):
    """La page modèle et sa fenêtre de lecture (du voile à la fin de sa section)."""
    p = lire(src + 'images-module-14/%s.html' % nom)
    i = p.find('<div class="voile voile--centre">')
    j = p.find('</section></div>', i)
    if i < 0 or j < 0:
        raise Arret(ou + ' : fenêtre du modèle introuvable')
    return p, p[i:j + len('</section></div>')]


def dans(t, ancien, nouveau, ou, n=1):
    """Remplace exactement n occurrences de `ancien` dans le texte d'une fenêtre."""
    if ' €' in ancien and ancien not in t:  # la fenêtre met une espace insécable avant « € »
        ancien, nouveau = ancien.replace(' €', '\u00a0€'), nouveau.replace(' €', '\u00a0€')
    if t.count(ancien) != n:
        raise Arret('%s : « %s » trouvé %d fois au lieu de %d dans la fenêtre' % (ou, ancien[:90], t.count(ancien), n))
    return t.replace(ancien, nouveau)


def poser_fenetre(src, modele, fen, t, ou):
    """La fenêtre par-dessus « Suivi des pièces » (page de départ), avec la feuille de style des fenêtres de lecture."""
    s = titre(lire(src + FOND_14), t, ou)
    head = modele[:modele.find('<body')]
    blocs = [b for b in re.findall(r'<style[^>]*>.*?</style>', head, re.S) if '.fenetre-doc' in b and '.d23' in b]
    if len(blocs) != 1:
        raise Arret('%s : %d feuilles de style de la fenêtre de lecture' % (ou, len(blocs)))
    if blocs[0] not in s:
        i = s.rfind('</style>', 0, s.find('<body')) + len('</style>')
        s = s[:i] + blocs[0] + s[i:]
    return hors_bande(s, '</main></div></div></body>', '</main></div>' + fen + '</div></body>', ou)


def encaissements_troc(src):
    """W26b-4 : les encaissements par carte du 23/11/2027 de Troc Multimédia (Nantes · Talensac)."""
    ou = 'W26b-4'
    modele, fen = modele_14(src, 'R14.1-fenetre-encaissements', ou)
    rachat = modele_14(src, 'R14.1-fenetre-rachat', ou)[1]
    fen = dans(fen, 'Carte bancaire du 01/11/2027', 'Carte bancaire du 23/11/2027', ou)
    fen = dans(fen, 'LEBRUN MOBILE', 'TROC MULTIMÉDIA', ou)
    fen = dans(fen, 'Lyon 3e · Guillotière', 'Nantes · Talensac', ou)
    fen = dans(fen, '48 cours Gambetta, 69003 Lyon', '7 rue Talensac, 44000 Nantes', ou)
    fen = dans(fen, 'Journée du 01/11/2027', 'Journée du 23/11/2027', ou)
    fen = dans(fen, 'TK-LYN-2027-005012', 'TK-NTE-2027-008041', ou)
    fen = dans(fen, '249,00 €', '189,00 €', ou, 2)
    # pièce traitée : état et pied de la fenêtre du rachat traité
    etat = re.compile(r'<p class="d23__etat">.*?</p>', re.S)
    pied = re.compile(r'<div class="fenetre__pied">.*?</div>', re.S)
    for motif in (etat, pied):
        m = motif.findall(rachat)
        if len(m) != 1 or len(motif.findall(fen)) != 1:
            raise Arret(ou + ' : état ou pied de la fenêtre introuvable')
        fen = motif.sub(lambda _, m=m: m[0], fen)
    s = poser_fenetre(src, modele, fen, 'Encaissements par carte · fenêtre de lecture', ou)
    s = bande_neuve(s, [
        NOUVEL + 'Encaissements par carte du 23/11/2027 de Troc Multimédia (Nantes · Talensac), vus par Inès B., collaboratrice '
        'comptable : le numéro TK-NTE-2027-008041 du suivi des pièces ouvre en lecture les encaissements de ce mode et de cette '
        'journée (cabinet-hors-des-etablissements.md l. 23).',
        AJOUT + 'la pièce est « Traitée » : la fenêtre porte « Remettre à traiter » et « Poser une question » '
        '(cabinet-hors-des-etablissements.md l. 23).',
    ], ou)
    return sans_marques(s, ou)


def reglement_du_deposant(src):
    """W26b-5 : le règlement du déposant DV-NTE-2027-0031, lu sur sa pièce d'achat."""
    ou = 'W26b-5'
    modele, fen = modele_14(src, 'R14.1-fenetre-paiement-du-rachat', ou)
    fen = dans(fen, 'Paiement du rachat n° RB-NTE-2027-0412', 'Règlement du déposant n° DV-NTE-2027-0031', ou)
    fen = dans(fen, 'Journal CA-ESP-NTE · lecture avec la pièce d’achat', 'Journal CA-VIR-NTE · lecture avec la pièce d’achat', ou)
    fen = dans(fen, 'Paiement d’un rachat', 'Règlement d’un déposant', ou)
    fen = dans(fen, 'RB-NTE-2027-0412</p><p>Du 02/11/2027', 'DV-NTE-2027-0031</p><p>Du 08/11/2027', ou)
    fen = dans(fen, '<span>Vendeur, tel qu’écrit sur la pièce</span><b>Léa Dupuy</b>',
               '<span>Déposant, tel qu’écrit sur la pièce</span><b>Étienne Gaillard</b>', ou)
    fen = dans(fen, 'Pièce d’achat · rachat à un particulier', 'Pièce d’achat · facture du dépôt-vente', ou)
    fen = dans(fen, 'Smartphone reconditionnable', 'Montre connectée d’occasion', ou)
    fen = dans(fen, '210,00 €', '360,00 €', ou, 3)
    fen = dans(fen, 'Bon de rachat n° BR-2027-0412', 'Contrat de dépôt n° 31', ou)
    fen = dans(fen, 'Signé par le vendeur, qui certifie être propriétaire de l’objet · 02/11/2027',
               'Signé par le déposant · 14/10/2027', ou)
    fen = dans(fen, 'Paiement noté sous la même case', 'Règlement noté sous la même case', ou)
    fen = dans(fen, '<td class="r">Espèces</td>', '<td class="r">Virement</td>', ou)
    fen = dans(fen, '<td class="r">02/11/2027</td>', '<td class="r">08/11/2027</td>', ou)
    # un virement n'a ni caisse ni clôture
    fen, n = re.subn(r'<tr><th scope="row">(?:Caisse|Clôture de caisse)</th>.*?</tr>', '', fen, flags=re.S)
    if n != 2:
        raise Arret('%s : %d lignes de caisse au lieu de 2' % (ou, n))
    s = poser_fenetre(src, modele, fen, 'Règlement du déposant · fenêtre de lecture', ou)
    s = bande_neuve(s, [
        NOUVEL + 'Règlement du déposant DV-NTE-2027-0031 (Étienne Gaillard), vu par Inès B., collaboratrice comptable : le numéro '
        'de la carte du suivi des pièces ouvre en lecture la facture du dépôt-vente, au nom du déposant tel qu’il est écrit, avec '
        'son contrat de dépôt signé et, sous la même case, le règlement : montant, mode, date et référence '
        '(cabinet-hors-des-etablissements.md l. 20).',
        AJOUT + 'ni le numéro de la pièce d’identité du déposant, ni rien du livre de police ; réglé par virement, sans caisse ni '
        'clôture (cabinet-hors-des-etablissements.md l. 19 et l. 20).',
        AJOUT + 'la pièce est « À traiter » : « Marquer traitée » et « Poser une question » '
        '(cabinet-hors-des-etablissements.md l. 23).',
        '<b>Données fixes</b> · choisis pour l’exemple : l’objet (montre connectée d’occasion), la date de signature du contrat '
        '(14/10/2027) et la référence du virement « — » ; le n° 31 suit le « dépôt n° 32 » de DV-NTE-2027-0032.',
    ], ou)
    return sans_marques(s, ou)


# ------------------------------------------------------------------------------------------------------------ pages corrigées
LIGNE_C1 = ('Page redessinée sur « Inscription close », sans cloche, menu du compte ouvert avec « Télécharger mes données », '
            '« Votre profil » et « Déconnexion » ; « Inscrire la société de nouveau », « Me déconnecter » et la cloche '
            'disparaissent (inscription-et-verification.md l. 50).')
LIGNE_MENU = ('Menu de gauche de l’expert-comptable déclaré : « Factures reçues », « Paie » et « Juridique » disparaissent, '
              '« Échanges », « Impôts et taxes », « Pièces », « Contrôles », « Rémunérations » et « Associés et dividendes » y '
              'sont (ecrans.md l. 99 ; cabinets.md l. 83 et l. 84).')
LIGNE_LP = ('La ligne du livre de police devient « Rachats à des particuliers · Chaque rachat a son bon de rachat signé » : '
            'un rachat sans pièce d’identité est refusé et le cabinet ne voit ni le livre ni la pièce '
            '(livre-de-police-et-occasion.md l. 34).')


CSS_POP = ('#app:has(>#pop){position:relative}', '#app>#pop.pop{position:absolute}')


def c1(src, page):
    """W26b-C1 : le menu du compte ouvert, sur le fond sans cloche."""
    ou = 'W26b-C1'
    s = lire(src + 'images-module-1d/images-module-2-X1-inscription-close.html')
    t = re.search(r'<title>.*?</title>', page, re.S).group(0)
    s, n = re.subn(r'<title>.*?</title>', lambda _: t, s, count=1, flags=re.S)
    i = page.find('<div class="pop wide" id="pop"')
    m = re.compile(r'Déconnexion\s*</button>\s*</div>\s*</div>').search(page, i)
    if n != 1 or i < 0 or not m:
        raise Arret(ou + ' : menu du compte introuvable')
    s = hors_bande(s, '</main>', '</main>' + page[i:m.end()], ou)
    bande = bande_changee(la_bande(page, ou).group(0), LIGNE_C1, ou)
    f = la_bande(s, ou)
    s = s[:f.start()] + bande + s[f.end():]
    s = css_avant_fin(s, MARQUE_CSS)
    s = css_avant_fin(s, CSS_POP)
    return sans_marques(s, ou)


def menu_reference(src, page, ou, allumee=None):
    """La page avec le menu de la référence REF-5 ; l'entrée allumée est `allumee`, sinon celle de la page."""
    ref = lire(src + 'images-module-1d/REF-5-menu-expert-comptable-declare.html')
    motif = re.compile(r'<nav\b[^>]*\bid="side"[^>]*>.*?</nav>', re.S)
    neufs, anciens = motif.findall(ref), motif.findall(page)
    if len(neufs) != 1 or len(anciens) != 1:
        raise Arret('%s : menu introuvable (%d, %d)' % (ou, len(neufs), len(anciens)))
    if allumee is None:
        allumes = re.findall(r'<button class="ni(?: ni--version)? on"[^>]*>(?:(?!</button>).)*?<span class="nl">([^<]*)',
                             anciens[0], re.S)
        if len(allumes) != 1:
            raise Arret('%s : %d entrées allumées' % (ou, len(allumes)))
        allumee = allumes[0]
    nav = re.sub(r'(<button class="ni(?: ni--version)?) on"', r'\1"', neufs[0])
    boutons = re.findall(r'<button\b[^>]*>.*?</button>', nav, re.S)
    cible = [b for b in boutons if re.search(r'<span class="nl">%s\s*<' % re.escape(allumee), b)]
    if len(cible) != 1:
        raise Arret('%s : « %s » n’est pas une entrée du menu de la référence' % (ou, allumee))
    nav = nav.replace(cible[0], re.sub(r'^<button class="(ni(?: ni--version)?)"', r'<button class="\1 on"', cible[0]))
    return page.replace(anciens[0], nav)


def menu_jean(src, page, ou):
    """W26b-C2 à C6 : le menu de la référence REF-5, l'entrée allumée restant celle de la page."""
    s = menu_reference(src, page, ou)
    return sans_marques(ajouter_changee(s, LIGNE_MENU, ou), ou)


def livre_de_police(page, ou):
    """W26b-C7 à C10 : la ligne impossible du livre de police devient satisfaisante ; compteurs 8 · 3 · 0."""
    repere = '<b>Livre de police (rachats à des particuliers)</b>'
    s = page
    if s.count(repere) != 1:
        raise Arret('%s : ligne du livre de police trouvée %d fois' % (ou, s.count(repere)))
    i = s.find(repere)
    a, z = s.rfind('<li>', 0, i), s.find('</li>', i) + len('</li>')
    suivante = s[z:s.find('</li>', z) + len('</li>')]
    if 'Rachats payés en espèces' not in suivante or 'liste13__icone--ok' not in suivante:
        raise Arret(ou + ' : la ligne satisfaisante voisine est introuvable')
    neuve, n = re.subn(r'<b\b[^>]*>Rachats payés en espèces</b>', '<b>Rachats à des particuliers</b>', suivante)
    neuve, m = re.subn(r'<small\b[^>]*>.*?</small>', '<small>Chaque rachat a son bon de rachat signé</small>', neuve, flags=re.S)
    if n != 1 or m != 1:
        raise Arret(ou + ' : ligne voisine d’une forme inattendue')
    s = s[:a] + neuve + s[z:]
    for libelle, avant, apres in (('Satisfaisants', '7', '8'), ('À surveiller', '3', '3'), ('Anomalies', '1', '0')):
        motif = re.compile(r'(<span class="chiffre__libelle">%s</span>\s*<span class="chiffre__valeur">)%s(</span>)'
                           % (libelle, avant))
        s, k = motif.subn(lambda m_: m_.group(1) + apres + m_.group(2), s)
        if k != 1:
            raise Arret('%s : compteur « %s » à %s introuvable' % (ou, libelle, avant))
    return sans_marques(ajouter_changee(s, LIGNE_LP, ou), ou)


# ------------------------------------------------------------------------------------------------------------ fichiers du lot
LIENS = [
    ('X1-inscription-close-telecharger-mes-donnees', 'Fermer', 'depart'),
    ('X1-inscription-close-telecharger-mes-donnees', 'Annuler', 'depart'),
    ('X1-inscription-close-telecharger-mes-donnees', 'Télécharger', 'affichage'),
    ('X1-inscription-close-telecharger-mes-donnees', 'Afficher le mot de passe', 'affichage'),
    ('N17.10-impots-et-taxes-depot-note-expert-comptable-declare', 'Noter un dépôt',
     '17:N17.10-noter-un-depot-fenetre-expert-comptable-declare'),
    ('N17.12-charge-validee-collaboratrice', 'Corriger', '14:R14.2-fenetre-corriger-une-charge'),
    ('R14.1-fenetre-encaissements-carte-troc-nantes', 'Fermer', 'depart'),
    ('R14.1-fenetre-encaissements-carte-troc-nantes', 'Remettre à traiter', 'affichage'),
    ('R14.1-fenetre-encaissements-carte-troc-nantes', 'Poser une question', '14:R14.1-fenetre-poser-une-question'),
    ('R14.1-fenetre-reglement-du-deposant', 'Fermer', 'depart'),
    ('R14.1-fenetre-reglement-du-deposant', 'Marquer traitée', 'affichage'),
    ('R14.1-fenetre-reglement-du-deposant', 'Poser une question', '14:R14.1-fenetre-poser-une-question'),
]
# une entrée par bouton, dans l'ordre de la page : les trois gestes de la page, puis ceux du menu ouvert
LIENS_CORRIGEES = [('X1-inscription-close-menu-du-compte', lib, cible) for _ in ('page', 'menu') for lib, cible in (
    ('Télécharger mes données', '2:X1-inscription-close-telecharger-mes-donnees'),
    ('Votre profil', '2:P3-profil-inscription-close'),
    ('Déconnexion', '2:C1-connexion'))]

LISEZMOI = [
    ('W26b-1', 'images-module-2', 'X1-inscription-close-telecharger-mes-donnees', 'Inscription close · télécharger mes données',
     'J. Lambert', 'fenêtre', 'Format et mot de passe actuel avant le fichier des données du compte.',
     'connexion-et-securite.md l. 59 ; inscription-et-verification.md l. 50'),
    ('W26b-2', 'images-module-17', 'N17.10-impots-et-taxes-depot-note-expert-comptable-declare', 'Impôts et taxes · dépôt noté',
     'Jean P.', 'après', 'La liasse fiscale 2027 passe à « Faite ».', 'cabinets.md l. 83'),
    ('W26b-3', 'images-module-17', 'N17.12-charge-validee-collaboratrice', 'Charges · charge validée', 'Inès B.', 'après',
     'La charge Fret Express validée, totaux et TVA à jour.', 'charges-et-tva.md l. 20 et l. 46'),
    ('W26b-4', 'images-module-14', 'R14.1-fenetre-encaissements-carte-troc-nantes', 'Encaissements par carte · lecture', 'Inès B.',
     'fenêtre', 'Les encaissements par carte du 23/11/2027 de Troc Multimédia, en lecture.',
     'cabinet-hors-des-etablissements.md l. 23'),
    ('W26b-5', 'images-module-14', 'R14.1-fenetre-reglement-du-deposant', 'Règlement du déposant · lecture', 'Inès B.', 'fenêtre',
     'La facture du dépôt-vente, son contrat et le règlement, en lecture.', 'cabinet-hors-des-etablissements.md l. 20'),
]
CORRIGEES_TEXTE = {
    'W26b-C1': ('Inscription close · menu du compte', 'J. Lambert', 'Fond sans cloche, trois entrées seulement.',
                'inscription-et-verification.md l. 50'),
    'W26b-C2': ('Veille et mises à jour · expert-comptable déclaré', 'Jean P.', 'Menu de l’expert-comptable déclaré.',
                'ecrans.md l. 99 ; cabinets.md l. 83 et l. 84'),
    'W26b-C3': ('TVA · CA3 notée', 'Jean P.', 'Menu de l’expert-comptable déclaré.', 'ecrans.md l. 99 ; cabinets.md l. 83 et l. 84'),
    'W26b-C4': ('Menu du compte · expert-comptable déclaré', 'Jean P.', 'Menu de l’expert-comptable déclaré.',
                'ecrans.md l. 99 ; cabinets.md l. 83 et l. 84'),
    'W26b-C5': ('Ajouter une charge · expert-comptable déclaré', 'Jean P.', 'Menu de l’expert-comptable déclaré.',
                'ecrans.md l. 99 ; cabinets.md l. 83 et l. 84'),
    'W26b-C6': ('Charge ajoutée · expert-comptable déclaré', 'Jean P.', 'Menu de l’expert-comptable déclaré.',
                'ecrans.md l. 99 ; cabinets.md l. 83 et l. 84'),
}
for _id in ('W26b-C7', 'W26b-C8', 'W26b-C9', 'W26b-C10'):
    CORRIGEES_TEXTE[_id] = ('Contrôles du dossier 0633', 'Inès B.', 'Le contrôle des rachats est satisfait, sans « Corriger ».',
                            'livre-de-police-et-occasion.md l. 34 ; cabinet-hors-des-etablissements.md l. 19')


FINITIONS_LISEZMOI = [
    'W26b-2 (B2) : le dépôt de la liasse noté le 12/05/2028 suit le modèle de J. Masson ; les autres lignes restent celles du '
    '03/12/2027 : incohérence de date gardée, à redessiner avec une page datée après le dépôt (ligne « Note » de la bande).',
    'W26b-2 et ses fonds (B1) : les échéances sont celles de la société ; Jean P. les lit et note les dépôts qu’il fait hors de '
    'PILIQI ; la CA3 est « déposée par vous hors de PILIQI, à noter » (cabinets.md l. 16 et l. 77).',
    'W26b-3 et les pages « Charges » de 0633 (B3) : TVA estimée de novembre recalculée selon les charges à valider de chaque page '
    '(5 250,00 € avec 99,21 € de TVA de charges à valider ; la commission de la place de marché, autoliquidée, est neutre) ; '
    'la Note de W26b-3 est retirée.',
    'W26b-C3 (B5) : textes de l’expert-comptable déclaré (CA3 déposée par lui hors de PILIQI et notée ici ; crédit à vérifier).',
    'Pages figées sans fenêtre (B6) : attribut inert retiré sur dix pages (C3 et neuf états d’après) ; sur C3, le bouton '
    '« Confirmer le crédit », que le contrôle ne voyait plus, passe au contraste AA en clair (#059669 → #047857, survol '
    '#065F46 : 3,77 → 5,48), le sombre gardant sa couleur.',
    'Captures (B7) : l’outil de capture rend les champs de date en français (fr-FR, Europe/Paris) ; les pages du lot sont '
    'recapturées, les autres pages à champ de date le seront à leur prochain lot.',
    'Menu de Jean P. (B4) : celui de REF-5 sur 128 de ses pages, l’entrée de chaque page gardée allumée ; la page de la '
    'déclaration retirée (N16.1-pieces-declaration-retiree) garde son menu réduit, voulu.',
    'Votre profil de J. Lambert (B8) : P3-profil-inscription-close redessinée pour J. Lambert, SARL Garage Lambert, inscription close.',
    'Rachat 2027-147 (B9) : inscrit avec la pièce d’identité du vendeur sur cinq pages ; F21.1-077 garde sa fenêtre, avec '
    'une Note « ne se code pas » (livre-de-police-et-occasion.md l. 34).',
    'W26b-1 (B10) : la citation dit « comme la fenêtre du profil P16 (connexion-et-securite.md l. 59) ».',
    'W26b-C7 à C10 (B12) : compteurs des contrôles égaux aux lignes montrées.',
    'W26b-4 et W26b-5 (B13) : fond sans le bandeau « Question envoyée au client. ».',
    'Inscription close (B14) : le nom « Inscription close · SARL Garage Lambert » se lit entier dans le bouton du compte.',
    'Liens (B11) : « Poser une question » de W26b-4 et W26b-5 et six « Corriger » de W26b-3 ouvrent la fenêtre d’une autre pièce, '
    'marquée « Autre exemple ».',
]


def lisezmoi():
    lignes = ['# Lot W26b : boutons sans écran', '',
              'Cinq écrans nouveaux et dix pages corrigées.', '',
              '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |',
              '|---|---|---|---|---|---|---|---|']
    lignes += ['| ' + ' | '.join(r) + ' |' for r in LISEZMOI]
    for c in LOT['pages_a_corriger']:
        t, compte, montre, regles = CORRIGEES_TEXTE[c['id']]
        lignes.append('| %s | %s | %s | %s | %s | corrigée | %s | %s |'
                      % (c['id'], c['chemin'].split('/')[0], c['page'], t, compte, montre, regles))
    lignes += ['', '## Finitions de la relecture finale', '']
    lignes += ['- ' + x for x in FINITIONS_LISEZMOI]
    return '\n'.join(lignes) + '\n'


def construire(src):
    """Toutes les pages du lot, en mémoire : {chemin sous EC: texte}. S'arrête avant toute écriture au premier écart."""
    out = {
        'images-module-2/X1-inscription-close-telecharger-mes-donnees.html': x1_fenetre(src),
        'images-module-17/N17.10-impots-et-taxes-depot-note-expert-comptable-declare.html': impots_apres(src),
        'images-module-17/N17.12-charge-validee-collaboratrice.html': charge_validee(src),
        'images-module-14/R14.1-fenetre-encaissements-carte-troc-nantes.html': encaissements_troc(src),
        'images-module-14/R14.1-fenetre-reglement-du-deposant.html': reglement_du_deposant(src),
    }
    for c in LOT['pages_a_corriger']:
        copie = AVANT + c['chemin'].replace('/', '__')
        page = lire(copie if os.path.isfile(copie) else src + c['chemin'])
        if c['id'] == 'W26b-C1':
            out[c['chemin']] = c1(src, page)
        elif c['id'] in ('W26b-C2', 'W26b-C3', 'W26b-C4', 'W26b-C5', 'W26b-C6'):
            out[c['chemin']] = menu_jean(src, page, c['id'])
        else:
            out[c['chemin']] = livre_de_police(page, c['id'])
    return out


def ecrire_lot(src):
    pages = construire(src)
    for c in LOT['pages_a_corriger']:
        copie = AVANT + c['chemin'].replace('/', '__')
        if not os.path.isfile(copie):
            os.makedirs(AVANT, exist_ok=True)
            shutil.copy2(src + c['chemin'], copie)
    for chemin, texte in pages.items():
        ecrire(EC + chemin, texte)
    for nom, liens in (('W26b-liens.json', LIENS), ('W26b-liens-pages-corrigees.json', LIENS_CORRIGEES)):
        ecrire(W + 'lots/' + nom, json.dumps([{'page': p, 'libelle': l, 'cible': c} for p, l, c in liens],
                                             ensure_ascii=False, indent=1) + '\n')
    ecrire(EC + 'images-module-1d/LISEZMOI-ECH-W26b.md', lisezmoi())
    return pages


# ------------------------------------------------------------------------------------------------------------ essai et dessin
def essai():
    for d in (ICI + 'EC', ICI + 'W'):
        if os.path.isdir(d):
            shutil.rmtree(d)
    pages = ecrire_lot(EC0)
    for e in LOT['ecrans']:
        ecrire(EC + e['depart']['chemin'], lire(EC0 + e['depart']['chemin']))
    spec_r = importlib.util.spec_from_file_location('reindexer', W0 + 'travail/W26b/reindexer.py')
    reidx = importlib.util.module_from_spec(spec_r)
    sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
    spec_r.loader.exec_module(reidx)
    note = {'departs': {e['depart']['chemin']: sha(EC + e['depart']['chemin']) for e in LOT['ecrans']}, 'pages': {},
            'interdits': reidx.empreintes_interdites()}
    for c in LOT['pages_a_corriger']:
        note['pages']['%s:%s' % (c['partie'], c['page'])] = {'chemin': c['chemin'], 'elements': [],
                                                          'sha256': sha(AVANT + c['chemin'].replace('/', '__'))}
    ecrire(NOTE, json.dumps(note, ensure_ascii=False))
    for chemin in pages:  # images factices : la porte ne regarde que leur présence et leur date
        for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
            ecrire(EC + '%s-%s.webp' % (chemin[:-5], v), 'essai')
    shutil.copy(W0 + 'lots/W26b.json', W + 'lots/W26b.json')
    spec = importlib.util.spec_from_file_location('porte', W0 + 'verif/porte-lot-w26b.py')
    porte = importlib.util.module_from_spec(spec)
    sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
    spec.loader.exec_module(porte)
    porte.EC, porte.W, porte.AVANT, porte.NOTE = EC, W, AVANT, NOTE
    porte.LES104 = W0 + 'travail/W26b/les-104.json'
    porte.RELEVE6 = W0 + 'travail/W25/releve-6.json'
    porte.DECISIONS = W0 + 'travail/W26/decisions-w26b.json'
    porte.RESOLUES = W + 'travail/W26/decisions-w26b-resolues.json'
    porte.RECALEES = W + 'travail/W26/decisions-w26b-recalees.json'
    porte.R = ICI + 'R/'
    os.makedirs(W + 'verif', exist_ok=True)
    sys.argv = ['porte', '--dessin']
    print('essai : %d pages écrites sous %s' % (len(pages), EC))
    print('code de la porte sur l’essai :', porte.main())


def dessiner():
    if not os.path.isfile(NOTE):
        raise Arret('REFUS : %s absent. Ordre : dessin et intégration de W26a, puis reindexer.py --noter, puis ce script.'
                    % NOTE)
    note = json.load(open(NOTE, encoding='utf8'))
    for ch, h in note['departs'].items():
        if sha(EC + ch) != h:
            raise Arret('REFUS : page de départ changée depuis l’état noté : %s' % ch)
    for cle, p in note['pages'].items():
        copie = AVANT + p['chemin'].replace('/', '__')
        if sha(copie if os.path.isfile(copie) else EC + p['chemin']) != p['sha256']:
            raise Arret('REFUS : %s n’est plus la page notée avant le dessin' % cle)
    pages = ecrire_lot(EC)
    print('%d pages écrites. Captures à lancer, depuis %s :' % (len(pages), EC0))
    par_dossier = {}
    for chemin in pages:
        d, f = chemin.split('/')
        par_dossier.setdefault(d, []).append(f[:-5])
    for d, noms in par_dossier.items():
        print('bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-W26b %s %s' % (d, ' '.join(noms)))


if __name__ == '__main__':
    if '--lisezmoi' in sys.argv:  # finitions W26 : le LISEZMOI seul
        ecrire(EC + 'images-module-1d/LISEZMOI-ECH-W26b.md', lisezmoi())
        print('LISEZMOI-ECH-W26b.md écrit')
    else:
        essai() if ESSAI else dessiner()
