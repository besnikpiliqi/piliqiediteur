import re, sys

EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
AV = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/avant/W29i/'


def lire(c):
    return open(EC + c, encoding='utf-8').read()


def ecrire(c, s):
    with open(EC + c, 'w', encoding='utf-8', newline='') as h:
        h.write(s)


def une(s, a, b, c):
    n = s.count(a)
    if n != 1:
        sys.exit('%s : %d occurrence(s) de %r' % (c, n, a[:90]))
    return s.replace(a, b)


def bande(c, s, lignes):
    """Ajoute des lignes à la fin de la liste de la bande."""
    m = re.search(r'<aside\b[^>]*class="annotation"[^>]*>.*?</aside>', s, re.S)
    b = m.group(0)
    k = b.rfind('</ul>')
    aj = ''.join('<li><b>Changé</b> · %s</li>' % t for t in lignes)
    nb = b[:k] + aj + b[k:]
    return s[:m.start()] + nb + s[m.end():]


def changee(entree):
    return [x[len('Changé · '):] for x in entree]


L_CAISSE = "« Caisse » en tête du groupe « Ventes » du menu : le propriétaire vend d'office dans chaque établissement de sa société (comptes-et-equipe.md l. 33 ; caisse-et-clotures.md l. 18)."
L_RACC = "raccourcis « Caisse » et « Nouvelle facture » : le propriétaire vend d'office dans chaque établissement (tableau-de-bord.md l. 26 ; comptes-et-equipe.md l. 33)."

# Refuse de repasser sur une page déjà retouchée : chaque page doit avoir le texte d'avant (vérifié par les remplacements uniques).

# ------------------------------------------------------------ C3 avoirs
c = 'images-module-06/N6.10-avoirs-etablissement-montreuil-vu-s-haddad-propr.html'
s = lire(c)
s = une(s, "il lit la liste et « Nouvel avoir » lui reste, car il fait les avoirs ; il n’y rembourse rien, un remboursement exigeant d’encaisser, ce qu’il ne fait que là où il a coché « Je vends moi-même ici » (comptes-et-equipe.md l. 32 et l. 35 ; paiements-et-avoirs.md l. 62).",
        "il lit la liste, « Nouvel avoir » lui reste et il rembourse, puisqu’il encaisse (comptes-et-equipe.md l. 33 et l. 35 ; paiements-et-avoirs.md l. 31 et l. 62).", c)
s = bande(c, s, [L_CAISSE, "le propriétaire rembourse un avoir, puisqu'il encaisse dans chaque établissement (paiements-et-avoirs.md l. 31 et l. 62)."])
ecrire(c, s)

# ------------------------------------------------------------ C5 les caisses
c = 'images-module-06/N6.10-caisses-etablissement-montreuil-vu-s-haddad-prop.html'
s = lire(c)
bouton = ('<button aria-disabled="true" class="fi-btn gray" data-a="relfermer" disabled="" '
          'title="Aucune vente, aucun encaissement ni aucun mouvement d’espèces à fermer." type="button">Fermer ma caisse</button>')
s = une(s, '<div class="acts"><button class="fi-btn gray" data-a="relfermerv"', '<div class="acts">' + bouton + '<button class="fi-btn gray" data-a="relfermerv"', c)
s = une(s, "<b>Ajout</b> · pas de « Fermer ma caisse » : le propriétaire n’a pas coché « Je vends moi-même ici » à Montreuil, où il n’a donc pas de caisse personnelle ; « Fermer la caisse d’un vendeur » lui reste (caisse-et-clotures.md l. 18 et l. 39 ; comptes-et-equipe.md l. 34 et l. 35).",
        "<b>Ajout</b> · « Fermer ma caisse » est toujours visible ; grisé, avec sa bulle, puisqu’aucune caisse n’est ouverte au nom de S. Haddad ce jour-là ; « Fermer la caisse d’un vendeur » lui reste (caisse-et-clotures.md l. 18 et l. 40).", c)
s = bande(c, s, [L_CAISSE, "« Fermer ma caisse » toujours visible, grisé avec sa bulle : aucune caisse n'est ouverte au nom de S. Haddad ce jour-là (caisse-et-clotures.md l. 18 et l. 40)."])
ecrire(c, s)

# ------------------------------------------------------------ C6 clôtures
c = 'images-module-06/N6.10-clotures-caisse-etablissement-montreuil-vu-s-had.html'
s = lire(c)
s = une(s, ', sans caisse personnelle à Montreuil', '', c)
s = bande(c, s, [L_CAISSE])
ecrire(c, s)

# ------------------------------------------------------------ C7 paiements
c = 'images-module-06/N6.10-paiements-etablissement-montreuil-vu-s-haddad-pr.html'
s = lire(c)
m = lire('images-module-1d/images-module-06-E6.5-paiements-modes-et-cloture.html')
bm = re.search(r'<button aria-keyshortcuts="N"[^>]*>(?:(?!</button>).)*</button>', m, re.S).group(0)
assert 'Nouveau paiement' in bm and 'rf-kbd' in bm and '"g":"MTR"' in bm and 'ajout' not in bm and 'correction' not in bm
s = une(s, '<h1>Paiements</h1></div></header>', '<h1>Paiements</h1></div><div class="acts">' + bm + '</div></header>', c)
s = une(s, '(comptes-et-equipe.md l. 32 et l. 34)', '(comptes-et-equipe.md l. 32 et l. 33)', c)
s = une(s, "<b>Ajout</b> · pas de « Nouveau paiement » : le propriétaire n’a pas coché « Je vends moi-même ici » à Montreuil, où il n’enregistre donc aucun encaissement ; il lit la liste et contre-passe un paiement saisi par erreur (comptes-et-equipe.md l. 34 et l. 35 ; paiements-et-avoirs.md l. 31).",
        "<b>Ajout</b> · le propriétaire enregistre les encaissements : il lit la liste, « Nouveau paiement » lui est ouvert et il contre-passe un paiement saisi par erreur (comptes-et-equipe.md l. 33 et l. 35 ; paiements-et-avoirs.md l. 31).", c)
s = bande(c, s, [L_CAISSE, "« Nouveau paiement » : le propriétaire enregistre les encaissements dans chaque établissement (comptes-et-equipe.md l. 33 ; paiements-et-avoirs.md l. 31)."])
ecrire(c, s)

# ------------------------------------------------------------ C13 et C14
for c in ('images-module-1d/images-module-11-E11.1-tableau-de-bord-du-proprietaire.html',
          'images-module-11/E11.1-tableau-de-bord-du-proprietaire.html'):
    s = lire(c)
    s = une(s, 'vu par S. Haddad, propriétaire qui y vend lui-même (001)', 'vu par S. Haddad, propriétaire (001)', c)
    s = bande(c, s, [L_CAISSE, L_RACC])
    ecrire(c, s)

# ------------------------------------------------------------ C21 citation morte
c = 'images-module-1d/images-module-23-E23.6-menu-etablissement-paiement-en-ligne.html'
s = lire(c)
s = une(s, 'api-et-webhooks.md l. 21', 'api-et-webhooks.md l. 16', c)
ecrire(c, s)

# ------------------------------------------------------------ C10 index du module 06
c = 'images-module-06/index.html'
s = lire(c)
s = une(s, "<p>Le propriétaire qui n’a pas coché « Je vends moi-même ici » ne voit pas « Avoir » : le bouton suit l’autorisation de créer un avoir, non le rôle. ",
        "<p>R. Diallo, vendeur sans l’autorisation de créer un avoir, ne voit pas « Avoir » : le bouton suit l’autorisation de créer un avoir, non le rôle. ", c)
s = une(s, "ouverts par S. Haddad, propriétaire, sans « Fermer ma caisse ». ", "ouverts par S. Haddad, propriétaire, avec « Fermer ma caisse » grisé (aucune caisse ouverte à son nom ce jour-là). ", c)
s = une(s, "ouverte par S. Haddad, propriétaire, sans « Nouveau paiement ». ", "ouverte par S. Haddad, propriétaire, avec « Nouveau paiement ». ", c)
ecrire(c, s)

# ------------------------------------------------------------ C2 F6.10 vue par R. Diallo
c = 'images-module-06/F6.10-fiche-ticket-sans-bouton-avoir.html'
s = lire(c)
ref = lire('images-module-1d/REF-9-menu-vendeur-panneau-de-montreuil.html')
navref = re.search(r'<nav aria-label="Menu principal".*?</nav>', ref, re.S).group(0)


def icone(txt):
    for b in re.findall(r'<button class="ni(?: on)?"[^>]*>.*?</button>', navref, re.S):
        if '<span class="nl">%s</span>' % txt in b:
            return re.search(r'<svg\b.*?</svg>', b, re.S).group(0)
    sys.exit('icône absente : ' + txt)


def entree(txt, t):
    return ("<button class=\"ni\" data-a=\"go\" data-r='{\"v\":\"m\",\"g\":\"MTR\",\"t\":\"%s\"}'>" % t
            + icone(txt) + '<span class="nl">%s</span></button>' % txt)


m = re.search(r'<nav aria-label="Menu principal" class="side" id="side">(.*?)</nav>', s, re.S)
corps = m.group(1)
ten = re.match(r'<button class="fi-ten"[^>]*>.*?</button>', corps, re.S).group(0)
ten2 = ten.replace('data-a="umenu"', 'data-a="go"', 1)


def garde(txt):
    for b in re.findall(r'<button class="ni(?: on)?"[^>]*>.*?</button>', corps, re.S):
        if '<span class="nl">%s</span>' % txt in b:
            return b
    sys.exit('entrée absente : ' + txt)


nouveau = (ten2 + garde('Tableau de bord') + garde('La société') + '<div class="ng">Ventes</div>' + entree('Caisse', 'caisse')
           + garde('Clients') + garde('Devis') + garde('Factures') + garde('Avoirs') + garde('Paiements') + entree('Ma caisse', 'releves')
           + '<div class="ng">Catalogue</div>' + garde('Produits') + garde('Services')
           + '<div class="nsep" role="separator"></div>' + entree('Mes notes de frais', 'charges'))
assert '<button class="ni on"' in garde('Factures')
s = s[:m.start(1)] + nouveau + s[m.end(1):]
s = une(s, '.nl{', '.nsep{height:1px;margin:10px 10px 6px;background:var(--m1-trait)}.nl{', c) if False else s
k = s.rfind('</style>', 0, s.find('<body'))
s = s[:k] + '.nsep{height:1px;margin:10px 10px 6px;background:var(--m1-trait)}' + s[k:]
# en-tête
s = une(s, '<span class="badge">1</span></button>', '</button>', c)
s = une(s, '<span class="av av-soc" title="S. Haddad · Propriétaire · SAS Mobile Express">SH</span><span class="who-t"><b>S. Haddad</b><small>Propriétaire · SAS Mobile Express</small></span>',
        '<span class="av av-soc" title="R. Diallo · Vendeur · établissement Montreuil · Croix-de-Chavaux">RD</span><span class="who-t"><b>R. Diallo</b><small>Vendeur · établissement Montreuil · Croix-de-Chavaux</small></span>', c)
# fiche : boutons de l'en-tête sans marque, plus de colonne d'actions
s = une(s, '<div class="acts correction" data-etiquette="Correction proposée">', '<div class="acts">', c)
s = une(s, '<th><span class="sr">Actions</span></th>', '', c)
s = une(s, '<td><div class="ra"><button class="fi-lk danger" data-a="pacp" data-id="pa863" type="button">Contre-passer</button></div></td>', '', c)
# bande
m = re.search(r'<li><b class="marque marque--correction">Correction proposée</b> · <b>F6\.10</b> · (?:(?!</li>).)*</li>', s, re.S)
assert m and 'ne voit pas « Avoir »' in m.group(0)
recrit = ("<li><b>Changé</b> · <b>F6.10</b> · le ticket est vu par R. Diallo, vendeur de Montreuil sans l’autorisation « Avoirs : créer » : pas de bouton « Avoir » ; "
          "le bouton suit l’autorisation de créer un avoir, jamais le rôle ; le propriétaire, qui fait les avoirs, a toujours « Avoir » (comptes-et-equipe.md l. 33 et l. 35 ; questions.md Q1).</li>")
s = s[:m.start()] + recrit + s[m.end():]
s = bande(c, s, ["F6.10 · ticket vu par R. Diallo, vendeur sans l'autorisation de créer un avoir : pas de bouton « Avoir » ni « Contre-passer » ; le bouton suit l'autorisation, jamais le rôle (comptes-et-equipe.md l. 33 et l. 35)."])
ecrire(c, s)
print('fait')
