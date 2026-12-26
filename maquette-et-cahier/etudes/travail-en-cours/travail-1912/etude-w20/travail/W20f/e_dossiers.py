# Dossiers du cabinet vus par un membre : entrées de menu « 0641 Mobile Express », etc.
import re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20f')
from lib import *

D16 = 'images-module-16'
ROLE_COMPTA = '<span class="role13 role13--compta">Collaboratrice comptable</span>'
ROLE_CHEF = '<span class="role13 role13--chef">Chef de mission</span>'

def role_ligne(m, role_html, phrase):
    return re.sub(r'<p class="roles-ici13">.*?</p>', '<p class="roles-ici13"><span>Votre rôle dans ce dossier :</span>%s<span>%s</span></p>' % (role_html, phrase), m, count=1, flags=re.S)

def sans_onglets(m, noms):
    for n in noms:
        assert '<button class="filtre">%s</button>' % n in m, n
        m = m.replace('<button class="filtre">%s</button>' % n, '', 1)
    return m

def sans_honoraires(m):
    n = len(re.findall(r'<p class="petit13">\d[\d  ]* € HT par mois[^<]*</p>', m))
    assert n == 1, n
    return re.sub(r'<p class="petit13">\d[\d  ]* € HT par mois[^<]*</p>', '', m)

BANDE_COMMUNE_INES = [
    '<b>Ajout</b> · la barre des onglets ne montre que ceux que lisent les rôles de la collaboratrice comptable : ni « Paie et DSN » ni « Juridique », ouverts au gestionnaire de paie, au juriste et au signataire (missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 45).',
    '<b>Ajout</b> · aucun montant d’honoraires : ils ne se lisent que par le propriétaire, le signataire et le chef de mission (equipe-du-cabinet.md l. 41).',
]

def E016():
    nom = 'N16.1-dossier-mobile-express-vu-ib-ines-b'
    p = Page(D16 + '/R16.1-synthese-tenue-dans-piliqi.html')
    m = Page(D16 + '/R16.1-synthese-tenue-hors-de-piliqi.html').main_html()
    m = sans_onglets(m, ['Paie et DSN', 'Juridique'])
    m = role_ligne(m, ROLE_COMPTA, 'traite les pièces, pose les questions au client et prépare la CA3')
    m = sans_honoraires(m)
    p.main(m).menu('0655', '0641').titre('Dossier 0641 Mobile Express · Inès B. · PILIQI')
    p.bande([
        li(None, 'Synthèse du dossier 0641 Mobile Express en « Tenue hors de PILIQI », vue par Inès B., collaboratrice comptable : l’entrée « 0641 Mobile Express » de son menu (equipe-du-cabinet.md l. 45 ; comptabilite.md l. 17).', True),
        '<b>Ajout</b> · « Votre rôle dans ce dossier : Collaboratrice comptable » : elle traite les pièces, pose les questions et prépare la CA3 sans la valider ni l’envoyer (equipe-du-cabinet.md l. 45).',
        '<b>Ajout</b> · bandeau « Tenue hors de PILIQI · La société tient cet exercice hors de PILIQI » : le dossier ne tient aucune comptabilité de l’exercice (comptabilite.md l. 18).',
        '<b>Ajout</b> · l’équipe du dossier : Paul R. signataire, Claire D. cheffe de mission, Inès B. collaboratrice comptable, Marc L. juriste, Sarah V. gestionnaire de paie (equipe-du-cabinet.md l. 24).',
    ] + BANDE_COMMUNE_INES).nettoie()
    p.ecrire(D16, nom)
    liens_dossier(nom); liens_onglets(nom, m)
    return nom, p

def E017():
    nom = 'N16.1-dossier-maison-ferrand-vu-ib-ines-b'
    p = Page(D16 + '/R16.1-synthese-tenue-dans-piliqi.html')
    m = Page(D16 + '/R16.1-synthese-sans-signataire.html').main_html()
    m = role_ligne(m, ROLE_COMPTA, 'saisit au brouillard et pose les questions au client, tant que le dossier n’a pas de signataire')
    m = sans_honoraires(m)
    p.main(m).menu('0655', '0702').titre('Dossier 0702 Maison Ferrand · Inès B. · PILIQI')
    p.bande([
        li(None, 'Synthèse du dossier 0702 Maison Ferrand, « Tenue par mon cabinet », sans signataire, vue par Inès B., collaboratrice comptable : l’entrée « 0702 Maison Ferrand » de son menu (equipe-du-cabinet.md l. 33).', True),
        '<b>Ajout</b> · bandeau « Ce dossier n’a pas de signataire » : sans signataire valable, le dossier n’accepte que la collecte des pièces, la saisie en brouillard et les questions au client (equipe-du-cabinet.md l. 33).',
        '<b>Ajout</b> · « Votre rôle dans ce dossier : Collaboratrice comptable » (equipe-du-cabinet.md l. 45).',
    ] + BANDE_COMMUNE_INES[1:]).nettoie()
    p.ecrire(D16, nom)
    liens_dossier(nom); liens_onglets(nom, m)
    return nom, p

def E022():
    nom = 'N16.1-dossier-cafe-rivoli-vu-ib-ines-b'
    p = Page(D16 + '/R16.1-synthese-tenue-dans-piliqi.html')
    m = Page(D16 + '/R16.1-synthese-lien-termine.html').main_html()
    m = sans_onglets(m, ['Paie et DSN', 'Juridique'])
    m = role_ligne(m, ROLE_COMPTA, 'saisit, valide, extourne, lettre et affecte la banque')
    m = sans_honoraires(m)
    p.main(m).menu('0655', '0731').titre('Dossier 0731 Café Rivoli · Inès B. · PILIQI')
    p.bande([
        li(None, 'Synthèse du dossier 0731 Café Rivoli, lien terminé le 30/11/2027, vue par Inès B., collaboratrice comptable : l’entrée « 0731 Café Rivoli » de son menu ; le dossier reste en lecture, rien du client ne se lit plus (equipe-du-cabinet.md l. 39).', True),
        '<b>Ajout</b> · « Votre rôle dans ce dossier : Collaboratrice comptable » ; l’équipe du dossier reste celle d’avant la fin du lien : Claire D., Paul R., Inès B. (equipe-du-cabinet.md l. 39 et l. 45).',
    ] + BANDE_COMMUNE_INES).nettoie()
    p.ecrire(D16, nom)
    liens_dossier(nom, tout_voir=False, controles=False); liens_onglets(nom, m)
    return nom, p

def E045():
    nom = 'N16.1-dossier-troc-multimedia-vu-pr-paul-r'
    p = Page(D16 + '/R16.1-synthese-tenue-par-mon-cabinet.html')
    m = Page(D16 + '/R16.1-synthese-tenue-dans-piliqi.html').main_html()
    m = role_ligne(m, ROLE_CHEF, 'fige les mois, valide les travaux d’inventaire et produit le FEC')
    p.main(m).menu('0427', '0655').titre('Dossier 0655 Troc Multimédia · Paul R. · PILIQI')
    p.bande([
        li(None, 'Synthèse du dossier 0655 Troc Multimédia, « Tenue dans PILIQI », vue par Paul R., chef de mission : l’entrée « 0655 Troc Multimédia » de son menu (equipe-du-cabinet.md l. 45 ; comptabilite.md l. 21).', True),
        '<b>Ajout</b> · « Votre rôle dans ce dossier : Chef de mission » : il fige les mois, valide les travaux d’inventaire et produit le FEC (comptabilite.md l. 21).',
        '<b>Ajout</b> · l’équipe du dossier : Claire D. signataire, Paul R. chef de mission, Inès B. collaboratrice comptable, Sarah V. gestionnaire de paie (equipe-du-cabinet.md l. 24).',
    ]).nettoie()
    p.ecrire(D16, nom)
    liens_dossier(nom); liens_onglets(nom, m)
    return nom, p

REG = [E016, E017, E022, E045]
