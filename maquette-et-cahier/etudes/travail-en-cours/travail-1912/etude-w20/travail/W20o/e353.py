import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

D = 'images-module-1d/images-module-25-R25.2-menu-du-cabinet-assistance-de-piliqi.html'
M_EC = 'images-module-25/N25.19-assistance-en-cours.html'
M_FE = 'images-module-25/N25.19-assistance-fermee.html'

def interne_de(chemin):
    m = Page(chemin)
    m.nettoyer()
    mm = re.search(r'<main class="main" id="main">(.*?)</main>', m.s, re.S)
    return mm.group(1)

def construire(interne_modele, etat, nom, bande):
    i = interne_modele
    a = '<p class="p21-sous">SAS Mobile Express · propriétaire seul</p>'
    assert a in i
    i = i.replace(a, '<p class="p21-sous">Cabinet Exemple · propriétaire seul</p>')
    if etat == 'en-cours':
        a = 'L’éditeur consulte votre société en lecture seule jusqu’à 18:30.'
        assert a in i
        i = i.replace(a, 'L’éditeur consulte votre cabinet en lecture seule jusqu’à 18 h.')
        a = '<b>03/12/2027 à 18:30</b>'
        assert a in i
        i = i.replace(a, '<b>03/12/2027 à 18:00</b>')
    else:
        a = '<b>02/12/2027 à 14:00</b>'
        assert a in i
        i = i.replace(a, '<b>03/12/2027 à 09:00</b>')
        a = '<b>02/12/2027 à 15:40, par vous</b>'
        assert a in i
        i = i.replace(a, '<b>03/12/2027 à 11:15, par vous</b>')
    a = '<b>Aide sur la TVA du mois</b>'
    assert a in i
    i = i.replace(a, '<b>Aide sur la clôture de l’exercice</b>')
    p = Page(D)
    p.titre('Assistance de PILIQI du cabinet')
    p.nettoyer().css_marque()
    s = p.s
    a = '<button class="ni on"><svg'
    assert s.count(a) >= 1
    # Accueil n'est plus allumé ; l'entrée « Assistance de PILIQI » l'est
    s = s.replace(a, '<button class="ni"><svg', 1)
    k = s.index('<span class="nl">Assistance de PILIQI</span>')
    j = s.rfind('<button class="ni" data-a="go" type="button">', 0, k)
    assert j >= 0 and k - j < 2500
    s = s[:j] + '<button class="ni on" data-a="go" type="button">' + s[j + len('<button class="ni" data-a="go" type="button">'):]
    p.s = s
    p.css('.nouveau-ecran{display:contents}', 'w20-ne')
    remplacer_main(p, i)
    p.bande(bande)
    return p.ecrire('images-module-25', nom)

mod_ec = interne_de(M_EC)
mod_fe = interne_de(M_FE)
print(construire(mod_ec, 'en-cours', 'N25.2-assistance-piliqi-cabinet-vue-proprietaire-cabin', [
    li_nouveau('Assistance de PILIQI du cabinet, vue par Claire D.', 'l’écran que ouvre « Assistance de PILIQI » au menu du cabinet : l’accès de l’éditeur en cours, son origine, son motif, son début et sa fin, avec « Pages lues » et « Fermer l’accès »', 'administration-de-l-editeur.md l. 41 et l. 44'),
    li_ajout('l’éditeur lit en lecture seule, 24 heures au plus, et le propriétaire du cabinet seul voit cet écran, qui n’est pas au menu des membres', 'administration-de-l-editeur.md l. 42 ; ecrans.md l. 100'),
]))
print(construire(mod_fe, 'fermee', 'N25.2-assistance-piliqi-cabinet-acces-ferme-vu-proprie', [
    li_nouveau('Assistance de PILIQI du cabinet : accès fermé, vu par Claire D.', 'l’écran après « Fermer l’accès » : l’accès est fermé, avec son origine, son motif, son début et sa fin « par vous »', 'administration-de-l-editeur.md l. 44'),
    li_ajout('le propriétaire ferme l’accès de l’éditeur avant son terme ; l’ouverture reste lisible avec ses pages lues', 'administration-de-l-editeur.md l. 44'),
]))
