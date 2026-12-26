# Écrans de menu : portefeuille, dossiers vus par un autre compte, journaux des dossiers.
import re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20f')
from lib import *

D16 = 'images-module-16'

def lignes_portefeuille():
    s13 = Page('images-module-13/N13.6-portefeuille-proprietaire.html').main_html()
    liste = Page('images-module-13/R13.3-dossiers-proprietaire.html').main_html()
    def lignes(h):
        return re.findall(r'<div class="tab13__ligne" role="row">.*?</div></div></div>(?=<div class="tab13__ligne"|</div>)', h, re.S)
    return s13, liste

def E008():
    p = Page(D16 + '/R16.1-synthese-tenue-par-mon-cabinet.html')
    nom = 'N16.1-portefeuille-cabinet-entree-menu'
    s13 = Page('images-module-13/N13.6-portefeuille-proprietaire.html').main_html()
    liste = Page('images-module-13/R13.3-dossiers-proprietaire.html').main_html()
    # lignes (chacune se termine par le bouton « Ouvrir »)
    pat = r'<div class="tab13__ligne" role="row">.*?Ouvrir</a></div></div>'
    l13 = re.findall(pat, s13, re.S)
    lall = re.findall(pat, liste, re.S)
    code = lambda l: re.search(r'<span class="code13">(\d{4})</span>', l).group(1)
    d13 = {code(l): l for l in l13}
    dall = {code(l): l for l in lall}
    assert sorted(d13) == ['0388', '0427', '0512', '0633', '0641', '0655', '0719', '0731'], sorted(d13)
    assert '0702' in dall
    SIG = '<span class="role13 role13--sig">Signataire</span>'
    CHEF = '<span class="role13 role13--chef">Chef de mission</span>'
    # Paul R. : signataire de 0641, chef de mission des autres dossiers où il a un rôle ; aucun rôle dans 0719
    lignes = []
    for c in ['0427', '0512', '0388', '0633', '0641', '0655', '0702', '0731']:
        l = d13.get(c) or dall[c]
        if c == '0641':
            assert 'Chef de mission' in l
            l = l.replace(CHEF, SIG, 1)
        elif c == '0702':
            assert 'Propriétaire' in l
            l = re.sub(r'<span class="roles13"><span class="role13[^"]*">Propriétaire</span></span>', '<span class="roles13">%s</span>' % CHEF, l, count=1)
        else:
            assert SIG in l, c
            l = l.replace(SIG, CHEF, 1)
        assert l.count('Chef de mission') + l.count('Signataire') == 1, c
        lignes.append(l)
    m = s13
    deb = m.index('<div class="tab13__ligne" role="row">')
    fin = m.rindex('Ouvrir</a></div></div>') + len('Ouvrir</a></div></div>')
    m = m[:deb] + ''.join(lignes) + m[fin:]
    m = m.replace('8 dossiers où vous tenez un rôle', '8 dossiers où vous tenez un rôle', 1)
    # compteurs : Tous 8, Liés 6, Non liés 1, Invitations envoyées 0, Liens terminés 1
    m = m.replace('Liés<span class="filtre__nombre">5</span>', 'Liés<span class="filtre__nombre">6</span>', 1)
    m = m.replace('Invitations envoyées<span class="filtre__nombre">1</span>', 'Invitations envoyées<span class="filtre__nombre">0</span>', 1)
    assert 'Affichage de 1 à 8 sur 8 dossiers' in m
    p.main(m)
    p.menu('0427', 'Portefeuille')
    p.titre('Portefeuille · Paul R. · PILIQI')
    p.bande([
        li(None, 'Portefeuille vu par Paul R., membre du cabinet : les seuls dossiers où il tient lui-même un rôle, chacun avec son rôle et ce que lit la liste des dossiers, sans autre chiffre (ecrans.md l. 100).', True),
        '<b>Ajout</b> · les huit dossiers de Paul R. d’après « Équipes des dossiers » : chef de mission de 0427, 0512, 0388, 0633, 0655, 0702 (sans signataire) et 0731, signataire de 0641 ; aucune ligne pour 0719, où il n’a pas de rôle (equipe-du-cabinet.md l. 44 ; ecrans.md l. 100).',
        '<b>Ajout</b> · aucun bouton « Nouveau dossier » ni carte « Invitations et demandes » : ils sont réservés au propriétaire du cabinet (ecrans.md l. 100 ; cabinets.md l. 43).',
        '<b>Ajout</b> · le temps passé est lu par le signataire et le chef de mission de chaque dossier (equipe-du-cabinet.md l. 41).',
    ]).nettoie()
    p.ecrire(D16, nom)
    for c in ('16:R16.1-synthese-tenue-par-mon-cabinet', '16:R16.1-synthese-tenue-par-mon-cabinet', '16:R16.1-synthese-client-non-lie', '16:R16.1-synthese-tenue-par-mon-cabinet',
              '16:R16.1-synthese-tenue-hors-de-piliqi', '16:N16.1-dossier-troc-multimedia-vu-pr-paul-r', '16:R16.1-synthese-sans-signataire', '16:R16.1-synthese-lien-termine'):
        lien(nom, 'Ouvrir', c)
    for f in re.findall(r'<button class="filtre[^"]*">(.*?)<span class="filtre__nombre">', m):
        lien(nom, f, 'affichage')
    return nom, p

REG = [E008]
if __name__ == '__main__':
    for f in REG:
        n, p = f()
        print(n, classes_manquantes(p.s))
