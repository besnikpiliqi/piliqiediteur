import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

D = 'images-module-09-exemples/X9.1-charge-loyer.html'
M13 = 'images-module-13/E13.2-cabinet-comptable-cabinet-lie-verifie.html'
M17 = 'images-module-17/E17.2-mission-et-honoraires-lettre-signee-par-les-deux-cotes.html'

CAB = '<button class="ni" data-a="go" data-r=\'{"v":"s","t":"cab"}\'>'
MIS = '<button class="ni" data-a="go" data-r=\'{"v":"mc","t":"mission"}\'>'
ON = '<button class="ni on" data-a="go" data-r=\'{"v":"fin","t":"charges"}\'>'

def echanger(i, a, b):
    assert a in i, a
    return i.replace(a, b, 1)

def base(titre, allume):
    p = Page(D)
    p.titre(titre)
    p.sans_voile()
    p.nettoyer().css_marque()
    s = p.s
    s = echanger(s, ON, '<button class="ni" data-a="go" data-r=\'{"v":"fin","t":"charges"}\'>')
    s = echanger(s, allume, allume.replace('class="ni"', 'class="ni on"'))
    p.s = s
    return p

def interne_de(chemin):
    m = Page(chemin)
    m.nettoyer()
    return re.search(r'<main class="main" id="main">(.*?)</main>', m.s, re.S).group(1)

# ---------- E066 : Cabinet comptable
i = interne_de(M13)
i = echanger(i, 'Vérifiée le 15/12/2026 par l’éditeur', 'Vérifiée le 29/12/2026 par l’éditeur')
i = echanger(i, '<p>Lié depuis le 08/01/2027.</p>', '<p>Lié depuis le 06/01/2027.</p>')
a = re.search(r'<div class="" data-etiquette="Ajout">|<div class="pg-mt">', i)
# le bloc « Ce que demande la tenue… » a perdu sa classe ajout au nettoyage : on le retire (la société tient sa comptabilité dans PILIQI)
b = re.search(r'<div class=""><p class="cab13-sous".*?<p class="cab13-note">.*?</p></div>', i, re.S)
if not b:
    b = re.search(r'<div[^>]*><p class="cab13-sous".*?<p class="cab13-note">.*?</p></div>', i, re.S)
assert b
i = i[:b.start()] + i[b.end():]
assert 'cab13-sous' not in i and 'cab13-liste' not in i
p = base('Cabinet comptable', CAB)
copier_css(p, M13, ['cab13-etat'], 'w20-cab13')
remplacer_main(p, i)
p.bande([
    li_nouveau('Cabinet comptable de SAS Mobile Express, vu par S. Haddad', 'l’écran du propriétaire où il règle le lien avec Cabinet Exemple (dossier 0641) : établissements et pièces que le cabinet voit, téléchargement par période, fin du lien, déclaration d’un autre expert-comptable, invitation d’un cabinet', 'ecrans.md l. 105'),
    li_ajout('le propriétaire seul y règle ce que son cabinet voit ; le lien commence le 06/01/2027, jour de la création de la société', 'ecrans.md l. 105 ; cabinets.md l. 68'),
])
print(p.ecrire('images-module-09-exemples', 'N9.1-cabinet-comptable-societe-vu-proprietaire'))

# ---------- E067 : Mission et honoraires
j = interne_de(M17)
def carte(titre, corps):
    return '<section class="card"><div class="ch"><h3>%s</h3></div>%s</section>' % (titre, corps)
m_eyebrow = re.search(r'<div class="eyebrow">.*?</div>', j, re.S).group(0)
m_ph = re.search(r'<header class="ph">.*?</header>', j, re.S).group(0)
m_who = re.search(r'<section class="card"><div class="ch"><h3>Qui fait quoi</h3></div>.*?</section>', j, re.S).group(0)
m_team = re.search(r'<section class="card"><div class="ch"><h3>Votre équipe</h3></div>.*?</section>', j, re.S).group(0)
lettre = carte('Votre lettre de mission',
    '<ul class="ticks"><li>Présentation des comptes annuels</li><li>Paie et DSN</li></ul>'
    '<ul class="kv"><li><span>Honoraires</span><span>Au temps passé, 92,00 € HT de l’heure</span></li>'
    '<li><span>Lettre 2027</span><span>Signée des deux côtés</span></li></ul>')
temps = carte('Temps passé sur votre dossier',
    '<ul class="kv"><li><span>Novembre 2027</span><b>6,5 h</b></li></ul>'
    '<p class="muted small">Le cabinet ne vous montre que les totaux par mission et par mois, jamais le détail par membre.</p>')
# l'équipe du dossier 0641 (R13.4) : signataire Paul R., chef de mission Claire D.
def membre(code, initiales, nom, role):
    return ('<li data-membre="%s"><span class="av av-cab" title="%s · %s">%s</span><span><b>%s</b><small>%s</small></span></li>'
            % (code, nom, role, initiales, nom, role))
equipe = carte('Votre équipe',
    '<ul class="team-l" data-equipe-du-dossier="0641">'
    + membre('k1', 'PR', 'Paul R.', 'Expert-comptable signataire')
    + membre('claire', 'CD', 'Claire D.', 'Chef de mission · propriétaire du cabinet')
    + membre('k2', 'IB', 'Inès B.', 'Comptable au quotidien')
    + membre('k3', 'SV', 'Sarah V.', 'Gestionnaire de paie')
    + membre('k4', 'ML', 'Marc L.', 'Juriste')
    + '</ul>')
corps = (m_eyebrow + m_ph
         + '<div class="grid g2"><div class="col">' + lettre + equipe + '</div><div class="col">' + m_who + temps + '</div></div>')
p = base('Mission et honoraires', MIS)
remplacer_main(p, corps)
p.bande([
    li_nouveau('Mission et honoraires de SAS Mobile Express, vu par S. Haddad', 'l’écran « Mon cabinet » du propriétaire : la lettre de mission du dossier 0641, les honoraires au temps passé, le temps passé par mois, qui fait quoi et l’équipe du dossier', 'ecrans.md l. 105 ; equipe-du-cabinet.md l. 45'),
    li_ajout('le client ne lit du temps passé que le total par mission et par mois, jamais le détail par membre', 'equipe-du-cabinet.md l. 45'),
])
print(p.ecrire('images-module-09-exemples', 'N9.1-mission-honoraires-societe-vu-proprietaire'))
