import sys, re
sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22b")
from h import *

D = 'images-module-17/'
LAB_ANCIEN = ['Contrôles bloquants', 'Rapprochements et lettrages', 'Inventaire et extournes',
              'Révision visée', 'Comptes arrêtés', 'Clôture définitive']
LAB_NOUVEAU = ['Contrôles bloquants', 'Rapprochements et lettrages', 'Inventaire et extournes',
               'Comptes arrêtés', 'Révision visée', 'Clôture définitive']
REGLES = 'production-comptable-du-cabinet.md l. 36 ; methodes-du-cabinet.md l. 54'


def circuit(s, etats=None):
    """Remet le pas à pas dans l'ordre de la règle. etats : liste de 6 (classe, petit texte) ou None (états gardés par position)."""
    a = s.index('<ol class="circuit17"')
    b = s.index('</ol>', a) + 5
    ol = s[a:b]
    tete = ol[:ol.index('>') + 1]
    items = re.findall(r'<li class="([^"]*)"><span class="n17">(\d)</span><b>([^<]*)</b>(?:<small>([^<]*)</small>)?</li>', ol)
    assert len(items) == 6, items
    assert [i[2] for i in items] == LAB_ANCIEN, [i[2] for i in items]
    assert [i[1] for i in items] == list('123456')
    if etats is None:
        etats = [(i[0], i[3]) for i in items]
    out = tete
    for n, (cl, petit) in enumerate(etats, 1):
        out += '<li class="%s"><span class="n17">%d</span><b>%s</b>%s</li>' % (
            cl, n, LAB_NOUVEAU[n - 1], ('<small>%s</small>' % petit) if petit else '')
    out += '</ol>'
    return s[:a] + out + s[b:]


FAIT = ('fait', 'Fait')
ENC = ('encours', 'En cours')
RIEN = ('', '')

P_PRECEDENT = None


def anchor_suivante(s):
    """Le bouton « Étape suivante » tel que l'étape de la révision le montre."""
    a = s.index('<a class="bouton bouton--secondaire" href="#">', s.index('<div class="barre17">'))
    a = s.index('<a class="bouton bouton--secondaire" href="#">', a + 10)
    b = s.index('</a>', a) + 4
    t = s[a:b]
    assert 'Étape suivante' in t
    return t


def phrase_revision():
    return '<p>La clôture attend la révision visée au niveau 3 : la lettre de mission signée de ce dossier prévoit la présentation des comptes.</p>'


def revision_en_5(s):
    """Titre « 5 · Révision visée » et la phrase de l'attente de la clôture, juste sous le titre du bloc."""
    s = rep(s, '</svg>4 · Révision visée</h2></div>', '</svg>5 · Révision visée</h2></div>' + phrase_revision())
    return s


def corrige(s, texte):
    return li_en_tete(s, '<li><b>Corrigé le 21/12/2026</b> · %s (%s).</li>' % (texte, REGLES))


def change_titre(s, ancien, nouveau):
    return rep(s, '<title>%s</title>' % ancien, '<title>%s</title>' % nouveau)


ORDRE = 'les comptes s’arrêtent à l’étape 4 et le signataire vise la révision à l’étape 5, avant la clôture définitive ; l’arrêté des comptes n’attend jamais la révision'

# ---------- étapes 1, 2, 3 ----------
for nom, suite in [('N17.1-cloture-etape-1-controles-bloquants', None),
                   ('N17.1-cloture-etape-2-rapprochements-et-lettrages', None),
                   ('N17.1-cloture-etape-3-inventaire-et-extournes', None)]:
    p = D + nom
    s = lire(p)
    s = circuit(s)
    s = corrige(s, 'le pas à pas de la clôture suit l’ordre de la règle : ' + ORDRE)
    if nom.startswith('N17.1-cloture-etape-1'):
        s = rep(s, 'inventaire et extournes, révision visée, comptes arrêtés, clôture définitive.</li>',
                'inventaire et extournes, comptes arrêtés, révision visée, clôture définitive.</li>')
    ecrire(p, s)
    print('ok', nom)

# ---------- étape « Comptes arrêtés » (fichier etape-5), devient l'étape 4 ----------
p = D + 'N17.1-cloture-etape-5-comptes-arretes'
s = lire(p)
suiv = anchor_suivante(lire(D + 'N17.1-cloture-etape-4-revision-visee'))
s = circuit(s, [FAIT, FAIT, FAIT, ENC, RIEN, RIEN])
s = rep(s, '</svg>5 · Arrêter les comptes</h2>', '</svg>4 · Comptes arrêtés</h2>')
b = s.index('<div class="barre17">')
e = s.index('</div>', b)
s = s[:e] + suiv + s[e:]
s = rep(s, 'Assistant de clôture, étape 5, vu par Claire D., signataire',
        'Assistant de clôture, étape 4, vu par Claire D., signataire')
s = change_titre(s, 'Clôture · étape 5, comptes arrêtés', 'Clôture · étape 4, comptes arrêtés')
s = corrige(s, 'les comptes s’arrêtent d’abord : le bloc devient « 4 · Comptes arrêtés », les étapes 1 à 3 sont faites, la révision visée (étape 5) et la clôture définitive (étape 6) suivent ; « Étape suivante » mène à la révision, et l’arrêté des comptes n’attend jamais la révision')
ecrire(p, s)
print('ok comptes arrêtés')

# ---------- étape « Révision visée » (fichier etape-4), devient l'étape 5 ----------
p = D + 'N17.1-cloture-etape-4-revision-visee'
s = lire(p)
s = circuit(s, [FAIT, FAIT, FAIT, FAIT, ENC, RIEN])
s = revision_en_5(s)
s = rep(s, 'Assistant de clôture, étape 4, vu par Claire D., signataire', 'Assistant de clôture, étape 5, vu par Claire D., signataire')
s = change_titre(s, 'Clôture · étape 4, révision visée', 'Clôture · étape 5, révision visée')
s = corrige(s, 'la révision se vise après l’arrêté des comptes : le bloc devient « 5 · Révision visée », les étapes 1 à 4 sont faites (dont « Comptes arrêtés ») ; la clôture attend la révision visée au niveau 3 parce que la lettre de mission signée du dossier prévoit la présentation des comptes ; « Étape précédente » mène aux comptes arrêtés')
ecrire(p, s)
print('ok révision')

# ---------- étape 6 ----------
p = D + 'N17.1-cloture-etape-6-cloture-definitive'
s = lire(p)
s = circuit(s)
s = corrige(s, 'le pas à pas suit l’ordre de la règle : ' + ORDRE + ' ; « Étape précédente » mène à la révision visée')
ecrire(p, s)
print('ok étape 6')

# ---------- pages d'état ----------
for nom in ['N17.1-cloture-exercice-clos', 'N17.1-cloture-lien-termine', 'N17.1-cloture-role-refuse',
            'N17.1-cloture-sans-signataire', 'N17.1-cloture-societe-suspendue']:
    p = D + nom
    s = lire(p)
    s = circuit(s)
    s = corrige(s, 'le pas à pas de la clôture suit l’ordre de la règle : ' + ORDRE)
    ecrire(p, s)
    print('ok', nom)

# ---------- fenêtres « Viser la révision au niveau 3 » : fond de l'étape de la révision ----------
for nom in ['N17.15-fenetre-viser-la-revision-niveau-3', 'N17.15-fenetre-viser-la-revision-niveau-3-refus-feuilles',
            'N17.15-fenetre-viser-la-revision-niveau-3-refus-signataire']:
    p = D + nom
    s = lire(p)
    s = circuit(s, [FAIT, FAIT, FAIT, FAIT, ENC, RIEN])
    s = revision_en_5(s)
    s = corrige(s, 'le fond montre l’étape 5 « Révision visée », après les comptes arrêtés (étape 4), la clôture attendant la révision visée au niveau 3')
    ecrire(p, s)
    print('ok', nom)

p = D + 'N17.15-fenetre-viser-la-revision-niveau-3-apres'
s = lire(p)
s = circuit(s, [FAIT, FAIT, FAIT, FAIT, FAIT, ENC])
s = revision_en_5(s)
s = rep(s, 'l’étape 4 « Révision visée » après le visa de niveau 3 : étape faite, « Visée par Claire D. le 03/12/2027 », étape 5 en cours',
        'l’étape 5 « Révision visée » après le visa de niveau 3 : étape faite, « Visée par Claire D. le 03/12/2027 », étape 6 « Clôture définitive » en cours')
s = corrige(s, 'la révision visée est l’étape 5, faite après les comptes arrêtés (étape 4) ; la clôture définitive, étape 6, est en cours')
ecrire(p, s)
print('ok apres')
