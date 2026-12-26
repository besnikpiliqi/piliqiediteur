import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

D = 'images-module-1d/images-module-09-E9.12-etablissements-adresse-de-reception.html'
modele = open(EC + 'images-module-1/A-modification.html', encoding='utf-8').read()
mm = re.search(r'<main class="main" id="main">(.*?)</main>', modele, re.S)
interne = mm.group(1)
for a, b in [('Lyon · Les Halles', 'Paris 11e · Oberkampf'), ('aria-label="Code LYO">LYO<', 'aria-label="Code PAR">PAR<'),
             ('007 788 995 00012', '005 569 900 00011'), ('102 cours Lafayette', '112 rue Oberkampf'),
             ('<span class="nombre-fixe">69003</span> Lyon', '<span class="nombre-fixe">75011</span> Paris'),
             ('<b class="nombre-fixe">69383</b>', '<b class="nombre-fixe">75111</b>'), ('47.27H', '47.40Y'), ('07/01/2027', '08/01/2027'),
             ('value="LYO"', 'value="PAR"'), ('FAC-<b>LYO</b>', 'FAC-<b>PAR</b>'), ('TK-<b>LYO</b>', 'TK-<b>PAR</b>'),
             ('halles@maison-ferrand.example', 'oberkampf@mobile-express.example'), ('04 65 71 00 09', '01 40 21 00 11')]:
    assert a in interne, a
    interne = interne.replace(a, b)
assert 'Lyon' not in interne and 'LYO' not in interne and 'Ferrand' not in interne

def construire(apres):
    p = Page(D)
    p.titre('Paris 11e · Oberkampf · fiche de gestion' if not apres else 'Paris 11e · Oberkampf · enregistré')
    p.nettoyer().css_marque()
    css_ok(p)
    m = interne
    if apres:
        m = m.replace('<div class="deux-colonnes">', alerte_ok('Modifications enregistrées : Paris 11e · Oberkampf.') + '<div class="deux-colonnes">', 1)
    remplacer_main(p, m)
    return p

R = 'societe-et-etablissements.md l. 46 et l. 105 ; comptes-et-equipe.md l. 45'
p = construire(False)
p.bande([
    li_nouveau('Fiche de gestion d’un établissement', 'la fiche de Paris 11e · Oberkampf ouverte par « Gérer » : identité lue au répertoire Sirene (lecture seule), nom, code, coordonnées, activités cochées, « Je vends moi-même ici », gestes « Changer de SIRET », « Fermer l’établissement » et « Céder l’établissement »', R),
    li_ajout('adresse, commune et code d’activité du répertoire Sirene en lecture seule ; le code ne change plus dès le premier document', 'societe-et-etablissements.md l. 46'),
    li_ajout('« Céder l’établissement » : seul le propriétaire cède un établissement', 'societe-et-etablissements.md l. 26 ; comptes-et-equipe.md l. 45'),
])
print(p.ecrire('images-module-09', 'N9.12-fiche-gestion-etablissement-bouton-gerer'))
a = construire(True)
a.bande([
    li_nouveau('Fiche de gestion d’un établissement · enregistrée', 'la fiche de Paris 11e · Oberkampf après « Enregistrer » : bandeau de réussite, champs inchangés', R),
])
print(a.ecrire('images-module-09', 'N9.12-fiche-gestion-etablissement-bouton-gerer-apres'))
