import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

D = 'images-module-25/N25.14-adresses-ip.html'
M1 = 'images-module-25/N25.14-inviter.html'
M2 = 'images-module-25/N25.7-geste-un-seul-operateur.html'

def interne_de(chemin):
    m = Page(chemin)
    m.nettoyer()
    return re.search(r'<main class="main" id="main">(.*?)</main>', m.s, re.S).group(1)

def echanger(i, a, b):
    assert a in i, a
    return i.replace(a, b)

# --- le formulaire
i = interne_de(M1)
i = echanger(i, '<h1>Inviter un opérateur</h1>', '<h1>Ajouter une adresse IP autorisée</h1>')
i = echanger(i, 'aria-label="Inviter un opérateur"', 'aria-label="Ajouter une adresse IP autorisée"')
i = echanger(i, '<h2>Inviter un opérateur</h2>', '<h2>Ajouter une adresse IP autorisée</h2>')
a = re.search(r'<div class="p21-bloc">.*?</div></div></div>', i, re.S)
assert a
bloc = ('<div class="p21-bloc"><div class="p21-champ"><span class="lib">Adresse</span><div class="val"><span class="p24-mono">203.0.113.27</span></div>'
        '<span class="aide">Une adresse, ou une plage comme 198.51.100.0/28.</span></div>'
        '<div class="p21-champ"><span class="lib">Désignation</span><div class="val">Poste de l’Opérateur C</div></div></div>')
i = i[:a.start()] + bloc + i[a.end():]
i = echanger(i, '<div>Invitation valable 24 heures. L’identifiant est donné à part ; la personne choisit son mot de passe et met en service sa double authentification.</div>',
             '<div>Hors de la liste, l’adresse de l’éditeur rend « Page introuvable. ». Chaque administrateur de l’éditeur est alerté quand une adresse s’ajoute à la liste.</div>')
p = Page(D)
p.titre('Ajouter une adresse IP autorisée')
p.nettoyer().css_marque()
remplacer_main(p, i)
p.bande([
    li_nouveau('Ajouter une adresse IP autorisée', 'le formulaire du geste à deux : l’adresse, sa désignation et le code de l’application d’authentification, avant « Préparer »', 'administration-de-l-editeur.md l. 30 et l. 72'),
    li_ajout('l’ajout d’une adresse à la liste est un geste à deux : il se prépare ici, un autre opérateur l’approuve depuis sa propre session dans les 24 heures, double authentification redemandée', 'administration-de-l-editeur.md l. 26 et l. 30'),
    li_ajout('chaque administrateur de l’éditeur est alerté d’une adresse nouvelle de la liste', 'administration-de-l-editeur.md l. 72'),
])
print(p.ecrire('images-module-25', 'N25.14-ajouter-adresse-ip-autorisee-formulaire-geste-de'))

# --- après : le geste préparé
j = interne_de(M2)
j = echanger(j, '<h1>Révoquer une société</h1><p class="p21-sous">Geste à deux · préparé par vous</p>', '<h1>Ajouter une adresse IP autorisée</h1><p class="p21-sous">Geste à deux · préparé par vous</p>')
# le geste seul : on garde l'alerte et la carte « Le geste »
m = re.search(r'(<div class="p24-sec">)(<div class="alerte.*?</div></div>)(<section aria-label="Le geste".*?</section>)', j, re.S)
assert m
alerte = '<div class="alerte alerte--info" role="status"><svg/><div class="alerte__texte"><p>Geste préparé. Un autre opérateur l’approuve depuis sa propre session, dans les 24 heures, sinon il échoit.</p></div></div>'
# reprendre l'icône réelle de l'alerte du modèle
svg = re.search(r'<svg.*?</svg>', m.group(2), re.S).group(0)
alerte = alerte.replace('<svg/>', svg)
geste = ('<section aria-label="Le geste" class="p24-carte"><div class="p24-carte__tete"><div class="p24-carte__id">'
         + re.search(r'<span class="p24-ico">.*?</span>', m.group(3), re.S).group(0)
         + '<div><h2>Le geste</h2></div></div></div><div class="p24-kv"><div><span>Action</span><b>Ajouter une adresse IP autorisée</b></div>'
         '<div><span>Adresse</span><b><span class="p24-mono">203.0.113.27</span></b></div>'
         '<div><span>Désignation</span><b>Poste de l’Opérateur C</b></div>'
         '<div><span>Préparé par</span><b>Opérateur A</b></div><div><span>Préparé le</span><b>03/12/2027 à 09:30</b></div>'
         '<div><span>Expire le</span><b>04/12/2027 à 09:30</b></div></div></section>')
btn = re.search(r'<div class="p24-btns">.*?</div>', j, re.S).group(0)
btn = echanger(btn, 'Retirer ma préparation', 'Retirer ma préparation')
fin = j.index('<section aria-label="Ce que l’opérateur a saisi"')
j2 = j[:m.start()] + m.group(1) + alerte + geste + btn + '</div></div></div></div>'
p = Page(D)
p.titre('Adresse IP préparée')
p.nettoyer().css_marque()
remplacer_main(p, j2)
css_ok(p)
p.bande([
    li_nouveau('Ajouter une adresse IP autorisée : geste préparé', 'l’écran après « Préparer » : le geste attend l’approbation d’un autre opérateur, qui peut le retirer tant qu’il n’est pas approuvé', 'administration-de-l-editeur.md l. 34 et l. 26'),
    li_ajout('« Retirer ma préparation » : l’opérateur qui a préparé le geste le retire avant l’approbation', 'administration-de-l-editeur.md l. 34'),
])
print(p.ecrire('images-module-25', 'N25.14-ajouter-adresse-ip-autorisee-formulaire-geste-de-apres'))
