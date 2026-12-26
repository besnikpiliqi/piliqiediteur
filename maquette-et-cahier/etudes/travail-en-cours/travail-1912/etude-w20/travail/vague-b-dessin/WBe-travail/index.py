# Index du module 24 (WBe-C20) : repart de la copie « avant ».
import json, os, re, shutil, html
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
C = 'images-module-24/index.html'
AV = W + '/travail/vague-b-dessin/avant/WBe/' + C.replace('/', '__')
if not os.path.exists(AV):
    shutil.copy2(EC + '/' + C, AV)
with open(AV, encoding='utf-8', newline='') as h:
    s = h.read()
E = [e for e in json.load(open(W + '/lots/WBe.json', encoding='utf-8'))['pages_a_corriger'] if e['id'] == 'WBe-C20'][0]


def rep(a, b, n=1):
    global s
    k = s.count(a)
    assert k == n, (a[:100], k, n)
    s = s.replace(a, b)


def section(ident):
    m = re.search(r'<section class="ecran" id="%s">.*?</section>' % re.escape(ident), s, re.S)
    assert m, ident
    return m


def legende(ident, texte, titre=None):
    """Récrit la légende d'une vignette, et son titre avec ses attributs alt."""
    global s
    m = section(ident)
    b = m.group(0)
    b, k = re.subn(r'<p>.*?<a href', lambda _: '<p>%s <a href' % texte, b, count=1, flags=re.S)
    assert k == 1
    if titre:
        vieux = re.search(r'<h3>(.*?)</h3>', b).group(1)
        b = b.replace('<h3>%s</h3>' % vieux, '<h3>%s</h3>' % titre)
        k = b.count('alt="%s,' % vieux)
        assert k == 4, (ident, vieux, k)
        b = b.replace('alt="%s,' % vieux, 'alt="%s,' % titre)
    s = s[:m.start()] + b + s[m.end():]


# Sommaire et titres de groupe
for a, b in (('N24.10 · Changer votre formule et vos options</a>', 'N24.10 · Changer vos fonctions et vos options</a>'),
             ('N24.11 · Premières étapes : votre formule</a>', 'N24.11 · Premières étapes : vos fonctions</a>'),
             ('N24.14 · Invitation en attente de la Complète</a>', 'N24.14 · Invitation en attente de « Votre comptable »</a>'),
             ('EM24.15 · E-mail : Formule ou options changées</a>', 'EM24.15 · E-mail : Fonctions ou options changées</a>'),
             ('N24.10 · Changer votre formule et vos options : La fenêtre de changement, ce que perd une société qui descend de la Complète, le refus depuis un poste reconnu, la hausse en cours d’année.',
              'N24.10 · Changer vos fonctions et vos options : La fenêtre de changement, l’ajout et le retrait d’une fonction, le refus depuis un poste reconnu, la hausse en cours d’année.'),
             ('N24.11 · Premières étapes : votre formule : Le choix de la formule, du paiement',
              'N24.11 · Premières étapes : vos fonctions : Le choix des fonctions, du paiement'),
             ('N24.14 · Invitation en attente de la Complète : La carte du propriétaire, le refus de l’invitation, la Complète prise depuis la carte, qui fait naître le lien,',
              'N24.14 · Invitation en attente de « Votre comptable » : La carte du propriétaire, le refus de l’invitation, « Votre comptable » ajoutée depuis la carte, qui fait naître le lien,'),
             ('EM24.15 · E-mail : Formule ou options changées : ', 'EM24.15 · E-mail : Fonctions ou options changées : ')):
    rep(a, b)

# Légendes
legende('N24.1-fenetre-changer-votre-formule-vos-options-cabine',
        'Fenêtre des options de Cabinet Exemple, ouverte depuis sa page « Abonnement » : son abonnement, ses options et un passage de 50 à 60 factures par mois',
        'Changer les options du cabinet')
legende('N24.1-abonnement-a-l-annee', 'La page « Abonnement » d’une société payée à l’année, après la hausse du jour à 50 factures par mois.')
legende('N24.1-abonnement-nombre-de-factures-proche', 'La page « Abonnement » à 80 % du nombre de factures de l’année payée : 192 factures sur 240.')
legende('N24.1-abonnement-au-dela-du-nombre', 'La page « Abonnement » au-delà du nombre de factures de l’année payée : 251 factures sur 240, 7 au-delà en novembre.')
legende('N24.1-abonnement-formule-propre',
        'La page « Abonnement » d’une société au forfait propre, en vigueur depuis le 01/01/2028 : ses prix, les fonctions qu’il garde, ses 800 factures comprises par mois, la facture au-delà et ses options.',
        'Abonnement : forfait propre')
legende('N24.4-resilier-a-l-annee', 'La fenêtre « Résilier l’abonnement » d’une société payée à l’année, avec le choix de la date de fin.')
legende('N24.8-changement-de-prix', 'Le bandeau « Le plafond du forfait et des fonctions passe à 84,00 € HT par mois le 01/04/2028. Prix fictif ».')
legende('N24.10-changer-votre-formule-fenetre', 'La fenêtre « Changer vos fonctions et vos options » : une baisse du nombre de factures, qui prend effet le 1er du mois suivant.',
        'Changer vos fonctions et vos options')
legende('N24.10-changer-votre-formule-sous-la-complete', 'La confirmation du retrait de « Devis en ligne » : quand il prend effet, ce qui reste ouvert et le prix prévu ensuite.',
        'Retirer « Devis en ligne »')
legende('N24.10-changer-votre-formule-refus-poste-reconnu', 'Le refus de « Changer vos fonctions et vos options » depuis un poste reconnu.',
        'Changer vos fonctions : refus depuis un poste reconnu')
legende('N24.10-prendre-plus-de-factures-a-l-annee', 'La hausse en cours d’année, de 20 à 50 factures par mois : prise le jour même, payée pour les jours qui restent.')
legende('N24.10-changer-votre-formule-formule-propre',
        'La fenêtre « Changer vos fonctions et vos options » d’une société au forfait propre : il est en tête, son nombre de factures ne change que par un nouveau devis, et passer au forfait public est un retrait, qui prend effet le 1er du mois suivant.',
        'Changer vos fonctions et vos options : forfait propre')
legende('N24.11-premieres-etapes-votre-formule',
        'Les premières étapes avec « Vos fonctions » : le forfait choisi d’office, aucune fonction cochée, le paiement, le nombre de factures, les conditions de l’abonnement.',
        'Premières étapes : vos fonctions')
legende('N24.11-societe-invitee-par-son-cabinet',
        'Les premières étapes d’une société invitée par son cabinet, validée dès son acceptation, sans courrier ; « Votre comptable » est cochée d’office à l’invitation.')
legende('N24.12-a-faire-nombre-de-factures', 'L’« À faire » quand le nombre de factures approche : 16 factures sur 20.')
legende('N24.14-a-faire-cabinet-attend-votre-lien', 'Le propriétaire d’une société validée sans « Votre comptable » voit que son cabinet attend le lien.')
legende('N24.14-changer-votre-formule-prendre-la-complete',
        '« Votre comptable » ajoutée depuis la carte : l’invitation en attente devient le lien, dans le même geste.', 'Ajouter « Votre comptable »')
m = section('N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne')
rep('la société a pris la Complète, le menu', 'la société a ajouté « Votre comptable », le menu')
rep('l’invitation acceptée sans la Complète est en attente', 'l’invitation acceptée est en attente')
legende('EM24.13-email-nombre-de-factures-proche', 'L’e-mail du propriétaire à 80 % du nombre de factures de l’année payée : 192 factures sur 240.')
legende('EM24.15-email-formule-ou-options-changees',
        'L’e-mail qui confirme au propriétaire le changement de ses fonctions : « Votre comptable » ajoutée le 16/12/2027.',
        'E-mail : fonctions ou options changées')


# Vignettes des écrans nouveaux
def vignette(nom, titre, texte):
    for v in ('clair-1280', 'sombre-1280', 'clair-390', 'sombre-390'):
        assert os.path.isfile('%s/images-module-24/%s-%s.webp' % (EC, nom, v)), (nom, v)
    assert os.path.isfile('%s/images-module-24/%s.html' % (EC, nom))
    assert 'id="%s"' % nom not in s

    def fig(mode, largeur, lib):
        return ('      <figure><div class="cadre"><img src="%s-%s-%d.webp" alt="%s, %s, %d px"></div><figcaption>%s · %d px</figcaption></figure>\n'
                % (nom, mode, largeur, titre, mode, largeur, lib, largeur))
    return ('  <section class="ecran" id="%s">\n'
            '    <div class="ecran__tete"><h3>%s</h3><span class="etiquette">Nouvel écran</span><span class="fichier">%s</span></div>\n'
            '    <p>%s <a href="%s.html">Ouvrir la page</a></p>\n'
            '    <div class="grille">\n%s%s    </div>\n'
            '    <div class="grille grille--telephone">\n%s%s    </div>\n'
            '  </section>\n') % (nom, titre, nom, texte, nom, fig('clair', 1280, 'Clair'), fig('sombre', 1280, 'Sombre'),
                                 fig('clair', 390, 'Clair'), fig('sombre', 390, 'Sombre'))


def apres(ident, blocs):
    global s
    m = section(ident)
    s = s[:m.end()] + '\n' + ''.join(blocs).rstrip('\n') + s[m.end():]


def dernier(prefixe):
    l = re.findall(r'<section class="ecran" id="(%s[^"]*)">' % re.escape(prefixe), s)
    assert l, prefixe
    return l[-1]


apres('N24.1-abonnement-formule-propre', [
    vignette('N24.1-abonnement-forfait-seul', 'Abonnement : au forfait seul',
             'La page « Abonnement » d’EI Atelier Lemoine : le forfait, sans aucune fonction ni option.'),
    vignette('N24.1-abonnement-fonction-ajoutee', 'Abonnement : fonction ajoutée en cours de mois',
             'La page « Abonnement » après l’ajout de « Votre comptable » en cours de mois.'),
    vignette('N24.1-abonnement-place-a-80', 'Abonnement : place des documents à 80 %',
             'La page « Abonnement » quand la place des documents déposés atteint 80 % de la place comprise.'),
    vignette('N24.1-abonnement-place-au-dela', 'Abonnement : place au-delà de la place comprise',
             'La page « Abonnement » au-delà de la place comprise, après des dépôts du comptable, jamais refusés.')])
apres(dernier('N24.6-'), [
    vignette('N24.6-facture-des-commissions', 'Facture des commissions du mois (PDF)',
             'L’aperçu de la facture des commissions du mois, à part de la facture d’abonnement.'),
    vignette('N24.6-facture-complementaire-des-commissions', 'Facture complémentaire des commissions (PDF)',
             'L’aperçu de la facture complémentaire : la seule commission trouvée après la facture du mois.'),
    vignette('N24.6-avoir-d-une-commission-remboursee', 'Avoir d’une commission remboursée (PDF)',
             'L’aperçu de l’avoir d’une commission remboursée par l’éditeur, qui cite la facture des commissions de novembre 2027.')])
apres(dernier('N24.10-'), [
    vignette('N24.10-changer-vos-fonctions-plafond-atteint', 'La fenêtre, plafond de 79 € atteint',
             'La fenêtre quand le forfait et les fonctions approchent du plafond : cocher une fonction de plus ne coûte que la différence.'),
    vignette('N24.10-changer-vos-fonctions-charges-ajoutee', 'La fenêtre, « Charges » ajoutée d’elle-même',
             '« Charges » se coche d’elle-même avec « TVA en temps réel », à son prix, et se verrouille.'),
    vignette('N24.10-changer-vos-fonctions-comptabilite-grisee', 'La fenêtre, « Comptabilité » grisée au micro',
             'La fenêtre d’un micro-entrepreneur au forfait seul : « Comptabilité » grisée avec sa raison.'),
    vignette('N24.10-ajouter-une-fonction-fenetre', 'Fenêtre « Ajouter » une fonction',
             'La fenêtre « Ajouter « Votre comptable » », avec ce que coûte le mois.'),
    vignette('N24.10-retirer-stockage-place-au-dela', 'Retirer « Stockage », place au-delà',
             'La confirmation du retrait de « Stockage » avec plus de documents déposés que la place comprise.'),
    vignette('N24.10-retirer-votre-comptable', 'Retirer « Votre comptable » : fin du lien',
             'La confirmation du retrait de « Votre comptable » dit quand le lien avec le cabinet prend fin.')])
apres(dernier('N24.11-'), [
    vignette('N24.11-premieres-etapes-micro-entrepreneur', 'Premières étapes d’un micro-entrepreneur',
             'Les premières étapes d’EI Atelier Lemoine, au régime micro : le forfait choisi d’office, « Comptabilité » grisée.')])
apres(dernier('N24.14-'), [
    vignette('N24.14-designer-un-cabinet-sans-votre-comptable', 'Désigner un cabinet sans « Votre comptable »',
             'L’adresse « Cabinet comptable » ouverte sans la fonction, par le propriétaire.'),
    vignette('N24.14-demande-de-rattachement-sans-votre-comptable', 'Demande de rattachement reçue sans « Votre comptable »',
             'L’« À faire » d’un propriétaire qui a reçu la demande de son cabinet sans « Votre comptable ».')])

# EM24.17 et EM24.18 : sommaire et groupes
m = re.search(r'(\n[ \t]*)<li><a href="#sec-N-EM24\.16">.*?</a></li>', s)
assert m
s = s[:m.end()] + ''.join(m.group(1) + '<li><a href="#sec-N-EM24.%d">EM24.%d · E-mail : %s</a></li>' % (n, n, t)
                          for n, t in ((17, 'Place des documents à 80 %'), (18, 'Place des documents pleine'))) + s[m.end():]
h3 = re.search(r'<h3 id="sec-N-EM24\.16"[^>]*style="[^"]*"', s)
h3 = re.search(r'<h3 id="sec-N-EM24\.16" style="([^"]*)">', s)
assert h3
st = h3.group(1)
apres(dernier('EM24.16-'), [
    '  <h3 id="sec-N-EM24.17" style="%s">EM24.17 · E-mail : Place des documents à 80 %% : L’alerte par e-mail avant que la place soit pleine.</h3>\n' % st,
    vignette('EM24.17-email-place-des-documents-a-80', 'E-mail : place des documents déposés à 80 %',
             'L’e-mail du propriétaire quand la place utilisée atteint 80 % de la place comprise.'),
    '  <h3 id="sec-N-EM24.18" style="%s">EM24.18 · E-mail : Place des documents pleine : L’alerte au premier envoi refusé faute de place.</h3>\n' % st,
    vignette('EM24.18-email-place-des-documents-pleine', 'E-mail : place des documents déposés pleine',
             'L’e-mail du propriétaire au premier envoi refusé faute de place.')])

# chapeau : aucun compte de pages écrit à la main (il ne suivait plus les sections)
s, n = re.subn(r'\d+ pages, chacune en mode clair et sombre, à 1&nbsp;280&nbsp;px et à 390&nbsp;px \(\d+ images, au facteur 2, plus \d+ images « Tel qu’il est »\) : \d+ ajouts aux écrans existants, \d+ corrections proposées, \d+ écrans modernisés et \d+ écrans nouveaux\.',
               'Chaque page en mode clair et sombre, à 1&nbsp;280&nbsp;px et à 390&nbsp;px (images au facteur 2) : ajouts aux écrans existants, corrections proposées, écrans modernisés et écrans nouveaux.', s)
assert n == 1, n
with open(EC + '/' + C, 'w', encoding='utf-8', newline='') as h:
    h.write(s)
v = re.sub(r'<(style|script)\b.*?</\1>', ' ', s, flags=re.S)
for l in v.split('\n'):
    t = html.unescape(re.sub(r'<[^>]+>', ' ', l)) + ' ' + ' '.join(re.findall(r'alt="([^"]*)"', l))
    if re.search(r'[Ff]ormule|Complète|Étendue|Essentielle', t):
        print('RESTE:', t.strip()[:300])
print('ok', len(re.findall(r'<section class="ecran"', s)))
