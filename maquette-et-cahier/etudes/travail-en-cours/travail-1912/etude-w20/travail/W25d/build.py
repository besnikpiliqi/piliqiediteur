import re, os, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'

def rd(p):
    return open(EC + p, encoding='utf-8').read()

def wr(p, s):
    open(EC + p, 'w', encoding='utf-8').write(s)

def sub1(s, old, new, nom):
    n = s.count(old)
    assert n == 1, (nom, n)
    return s.replace(old, new)

def set_title(s, t):
    s = re.sub(r'<title>.*?</title>', '<title>%s</title>' % t, s, count=1, flags=re.S)
    s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + t + m.group(2), s, count=1)
    return s

def set_annotation(s, items):
    m = re.search(r'(<aside class="annotation"[^>]*>.*?<ul class="annotation__liste">)(.*?)(</ul></aside>)', s, flags=re.S)
    assert m, 'bande'
    lis = ''.join('<li>%s</li>' % i for i in items)
    return s[:m.start(2)] + lis + s[m.end(2):]

NOUVEAU = '<b class="marque marque--nouveau">Nouvel écran</b>'

def strip_marks(s):
    """Retire les marques de travail hors bande et hors <style>."""
    morceaux = re.split(r'(<aside class="annotation".*?</aside>|<style.*?</style>)', s, flags=re.S)
    out = []
    mauv = {'ajout', 'ajout-col', 'ajout-ligne', 'correction', 'correction--ligne', 'correction--bloc', 'correction--suite', 'ajout--fenetre', 'ajout--menu', 'ajout--sans-marge'}
    def cl(m):
        toks = [t for t in m.group(1).split() if t not in mauv and not t.startswith('correction--')]
        return 'class="%s"' % ' '.join(toks) if toks else ''
    for i, p in enumerate(morceaux):
        if i % 2 == 0:
            p = re.sub(r'class="([^"]*)"', cl, p)
            p = re.sub(r'\s+data-etiquette="[^"]*"', '', p)
            p = p.replace('<div >', '<div>').replace('<span >', '<span>').replace('<div  ', '<div ')
        out.append(p)
    return ''.join(out)

def cut_div(s, start):
    """Retire le bloc <div ...> ... </div> qui commence à start ; renvoie (s sans le bloc, bloc)."""
    assert s.startswith('<div', start)
    depth = 0
    for m in re.finditer(r'<div\b|</div>', s[start:]):
        if m.group(0) == '</div>':
            depth -= 1
        else:
            depth += 1
        if depth == 0:
            fin = start + m.end()
            return s[:start] + s[fin:], s[start:fin]
    raise AssertionError('div non fermé')

def ajouter_css(s, css):
    return sub1(s, '</head>', '<style>%s</style></head>' % css, 'head')

def inserer_voile(s, voile):
    fin = '</div></body></html>'
    assert s.rstrip().endswith(fin), 'fin de page'
    k = s.rstrip().rfind(fin)
    return s[:k] + voile + s[k:]

SVG_OK = '<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>'

CSS_ALERTE_OK = '.alerte--ok{background:var(--m1-ok-fond);color:var(--m1-ok-texte)}'
CSS_WHO = '.who-t small{max-width:280px}'

# ------------------------------------------------------------------ écran 1
def ecran1():
    dep = rd('images-module-14/R14.1-suivi-des-pieces.html')
    mod = rd('images-module-14/R14.1-fenetre-rachat.html')
    enc = rd('images-module-14/R14.1-fenetre-encaissements.html')
    # CSS de la fenêtre de lecture : le bloc <style> qui porte .fenetre-doc
    m = re.search(r'<style>\n\.fenetre-doc\{.*?</style>', mod, flags=re.S)
    css = m.group(0)
    s = dep
    s = sub1(s, '</head>', css + '</head>', 'head')
    s = set_title(s, 'Paiement du rachat · fenêtre de lecture · PILIQI')
    # en-tête de la fenêtre (icône et bouton fermer) pris du modèle du rachat
    tete = re.search(r'<div class="fenetre__tete">.*?</button></div>', mod, flags=re.S).group(0)
    tete = tete.replace('Rachat n° RB-NTE-2027-0412', 'Paiement du rachat n° RB-NTE-2027-0412').replace('Journal AC-NTE · lecture avec le bon de rachat', 'Journal CA-ESP-NTE · lecture avec la pièce d’achat')
    assert 'Paiement du rachat n°' in tete and 'pièce d’achat' in tete
    pied = re.search(r'<div class="fenetre__pied">.*?</div>', enc, flags=re.S).group(0)
    assert 'Marquer traitée' in pied and 'Poser une question' in pied and 'Fermer' in pied
    piece_svg = re.search(r'<div class="d23__piece"><span class="d23__pic">(<svg.*?</svg>)</span>', mod, flags=re.S).group(1)
    corps = (
      '<div class="fenetre__corps"><div class="d23">'
      '<div class="d23__tete"><div><p class="d23__em">TROC MULTIMÉDIA</p><p>Nantes · Talensac</p><p class="d23__mu">7 rue Talensac, 44000 Nantes</p></div>'
      '<div class="d23__droite"><p class="d23__type">Paiement d’un rachat</p><p class="d23__mono">RB-NTE-2027-0412</p><p>Du 02/11/2027</p></div></div>'
      '<p class="d23__tiers"><span>Vendeur, tel qu’écrit sur la pièce</span><b>Léa Dupuy</b></p>'
      '<p class="d23__qt">Pièce d’achat · rachat à un particulier</p>'
      '<div class="d23__tw "><table class="d23__t"><thead><tr><th>Désignation</th><th class="r">Qté</th><th class="r">Prix d’achat</th><th class="r">TVA</th></tr></thead><tbody><tr><td>Smartphone reconditionnable</td><td class="r">1</td><td class="r">210,00 €</td><td class="r">—</td></tr></tbody></table></div>'
      '<div class="d23__pied"><span></span><div class="d23__tot"><p class="g" style="border-top:0;margin-top:0;padding-top:4px"><span>Total payé</span><b>210,00 €</b></p></div></div>'
      '<div class="d23__piece"><span class="d23__pic">' + piece_svg + '</span><div><b>Bon de rachat n° BR-2027-0412</b><p class="d23__mu">Signé par le vendeur, qui certifie être propriétaire de l’objet · 02/11/2027</p></div></div>'
      '<p class="d23__qt">Paiement noté sous la même case</p>'
      '<div class="d23__tw "><table class="d23__t"><tbody>'
      '<tr><th scope="row">Montant</th><td class="r">210,00 €</td></tr>'
      '<tr><th scope="row">Mode</th><td class="r">Espèces</td></tr>'
      '<tr><th scope="row">Date</th><td class="r">02/11/2027</td></tr>'
      '<tr><th scope="row">Référence</th><td class="r">—</td></tr>'
      '<tr><th scope="row">Caisse</th><td class="r"><span class="d23__mono">CA-ESP-NTE</span> · espèces de Nantes · Talensac</td></tr>'
      '<tr><th scope="row">Clôture de caisse</th><td class="r"><span class="d23__mono">Z-NTE-2027-000257</span> · journée du 02/11/2027</td></tr>'
      '</tbody></table></div>'
      '<p class="d23__etat"><span class="pastille pastille--attention"><span class="pastille__point"></span>À traiter</span><span>Lecture seule : la pièce est telle que l’établissement l’a émise ou reçue.</span></p>'
      '</div></div>'
    )
    voile = ('<div class="voile voile--centre"><section class="fenetre fenetre-doc" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
             + tete + corps + pied + '</section></div>')
    voile = voile.replace('<div class="fenetre__corps"><div class="d23">', '<div class="fenetre__corps"><div class="d23">', 1)
    s = inserer_voile(s, voile)
    s = set_annotation(s, [
      NOUVEAU + ' · Paiement du rachat RB-NTE-2027-0412, vu par Inès B., collaboratrice comptable : le numéro de la carte « Paiement du rachat » du suivi des pièces ouvre en lecture la pièce d’achat du rachat (vendeur tel qu’écrit sur la pièce, objet, total payé, bon de rachat signé) et, sous la même case, son paiement : montant, mode, date, référence et, en espèces, la caisse et sa clôture (cabinet-hors-des-etablissements.md l. 20).',
      '<b>Ajout</b> · Ni la page du livre de police, ni le numéro ou la copie de la pièce d’identité du vendeur : le bon de rachat se lit signé, sans la pièce d’identité (cabinet-hors-des-etablissements.md l. 19).',
      '<b>Ajout</b> · La carte du paiement est « À traiter » : la fenêtre porte « Marquer traitée » et « Poser une question », comme les autres pièces lues en lecture seule (cabinet-hors-des-etablissements.md l. 23).',
      '<b>Données fixes</b> · la référence du paiement en espèces est « — » ; la caisse est CA-ESP-NTE et la clôture Z-NTE-2027-000257 est celle de la journée du 02/11/2027 de Troc Multimédia (Nantes · Talensac) ; le montant (210,00 €) est sous le plafond de 1 000,00 € des espèces (livre-de-police-et-occasion.md l. 50).',
    ])
    wr('images-module-14/R14.1-fenetre-paiement-du-rachat.html', s)

# ------------------------------------------------------------------ écran 2
def ecran2():
    dep = rd('images-module-14/E14.2-noter-une-ca3.html')
    apres_ref = rd('images-module-14/N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob-apres.html')
    m = re.search(r'<div class="co ok" role="status">(<svg.*?</svg>)', apres_ref, flags=re.S)
    svg = m.group(1)
    s = dep
    i = s.find('<div class="pile-m__voile modal-m">')
    assert i > 0 and s.count('<div class="pile-m__voile modal-m">') == 1
    s, _ = cut_div(s, i)
    # la carte « Noter une CA3 » devient la note
    k = s.find('<div class="ajout" data-etiquette="Ajout"><section class="card"><div class="ch"><h3>Noter une CA3</h3>')
    assert k > 0
    s, _ = cut_div(s, k)
    carte = ('<section class="card"><div class="ch"><h3>CA3 du 3e trimestre 2027 · notée</h3></div>'
             '<p class="muted">Notée par Jean P., expert-comptable déclaré jusqu’au 31/12/2027 : la CA3 a été déposée hors de PILIQI, qui n’a rien déposé.</p>'
             '<ul class="kv vb"><li class=""><span>Date de dépôt</span><b>19/10/2027</b></li>'
             '<li class=""><span>Montant payé</span><b>0,00 €</b></li>'
             '<li class=""><span>Crédit de TVA à reporter</span><b>600,00 €</b></li></ul></section>')
    s = sub1(s, '<div class="pc-credit-haut">', '<div class="co ok" role="status">' + svg + '<div class="cot"><b>CA3 notée</b><p>CA3 du 3e trimestre 2027 : 0,00 € payé, crédit de 600,00 € à reporter.</p></div></div><div class="pc-credit-haut">', 'bandeau')
    # la carte se place après le bloc du crédit, là où était « Noter une CA3 » : juste avant ph2
    s = sub1(s, '<div class="ph2">', carte + '<div class="ph2">', 'carte')
    s = strip_marks(s)
    s = set_title(s, 'TVA · CA3 notée · PILIQI')
    s = set_annotation(s, [
      NOUVEAU + ' · TVA de SARL Troc Multimédia, vue par Jean P., expert-comptable déclaré, juste après « Noter la CA3 » : la CA3 du 3e trimestre 2027 est notée (déposée le 19/10/2027, 0,00 € payé, crédit de 600,00 € à reporter), un bandeau le dit et la carte « Noter une CA3 » laisse la place à la note ; même état que celui du propriétaire (declaration-de-tva.md l. 52).',
      '<b>Ajout</b> · Seuls le propriétaire et l’expert-comptable déclaré qui voit la TVA de la société notent une CA3, avec la double authentification ; la note ne s’efface jamais, une erreur se corrige par une nouvelle note de la même période avec un motif (declaration-de-tva.md l. 53).',
      '<b>Écart</b> · La règle fait aussi porter à la note sa ligne 26 (remboursement demandé), sa TVA nette due et l’accusé de la DGFiP en pièce jointe ; la fenêtre d’origine n’en saisit que le dépôt, le montant payé et le crédit, et la page montre ces trois valeurs (declaration-de-tva.md l. 52).',
      '<b>Données fixes</b> · la date de dépôt est celle saisie dans la fenêtre (19/10/2027).',
    ])
    wr('images-module-14/N14.2-tva-ca3-notee-vue-expert-comptable-declare.html', s)

# ------------------------------------------------------------------ écrans 3 et 4
DEP11 = 'images-module-11/N11.1-banque-societe-vue-expert-comptable-declare-c-ma.html'

def voile_modele(nom):
    mod = rd('images-module-11/%s.html' % nom)
    k = mod.find('<div class="voile voile--centre">')
    assert k > 0
    fin = '</div></body></html>'
    j = mod.rstrip().rfind(fin)
    return mod[k:j]

def ecran3():
    s = rd(DEP11)
    s = ajouter_css(s, CSS_WHO)
    s = set_title(s, 'Banque · contre-passer l’affectation · PILIQI')
    s = inserer_voile(s, voile_modele('N11.7-contre-passer-l-affectation'))
    s = set_annotation(s, [
      NOUVEAU + ' · Contre-passer l’affectation, vue par C. Martin, expert-comptable déclaré de SAS Mobile Express : la fenêtre de l’opération du 30/11/2027 (VIR SEPA Reconditionneur Atlantique, − 1 750,22 €, affectée à ACH-MTR-2027-000098) demande le motif ; c’est la fenêtre du propriétaire, dans l’espace de la société de l’expert-comptable déclaré (comptabilite-cloture-banque-et-tresorerie.md l. 36).',
      '<b>Ajout</b> · L’expert-comptable déclaré tient la comptabilité d’un exercice « Tenue dans PILIQI » et affecte donc la banque, comme le propriétaire ; il défait de même une affectation (comptabilite.md l. 19 ; comptabilite-cloture-banque-et-tresorerie.md l. 36 et l. 39).',
      '<b>Ajout</b> · L’affectation n’est jamais effacée : une écriture inverse la liste, avec le motif ; le geste porte son jeton unique et s’inscrit au journal d’audit de la société (comptabilite-cloture-banque-et-tresorerie.md l. 36 ; demandes-repetees.md l. 20).',
    ])
    wr('images-module-11/N11.1-fenetre-contre-passer-l-affectation-expert-comptable.html', s)
    # --- après
    a = rd(DEP11)
    a = ajouter_css(a, CSS_ALERTE_OK + CSS_WHO)
    a = set_title(a, 'Banque · affectation contre-passée · PILIQI')
    i = a.find('VIR SEPA Reconditionneur Atlantique · ACH-MTR-2027-000098')
    assert i > 0 and a.count('VIR SEPA Reconditionneur Atlantique · ACH-MTR-2027-000098') == 1
    r0 = a.rfind('<tr>', 0, i)
    r1 = a.find('</tr>', i) + 5
    ligne = a[r0:r1]
    # pastille « À affecter » et bouton « Affecter » pris de la première ligne
    j = a.find('VIR SEPA Opérateur Mobile Exemple')
    p0 = a.rfind('<tr>', 0, j); p1 = a.find('</tr>', j) + 5
    premiere = a[p0:p1]
    pastille = re.search(r'<span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>À affecter</span>', premiere).group(0)
    bouton = re.search(r'<a class="bouton bouton--secondaire" href="#"><svg.*?</svg>Affecter</a>', premiere, flags=re.S).group(0)
    nouvelle = re.sub(r'<td  data-l="État">.*$', '', ligne, flags=re.S)
    nouvelle += ('<td  data-l="État">' + pastille + '</td><td  data-l="Affectée à"><span class="gris">–</span></td><td  data-l="Gestes">' + bouton + '</td></tr>')
    assert nouvelle.count('<td') == 6, nouvelle.count('<td')
    a = a[:r0] + nouvelle + a[r1:]
    ban = '<div class="alerte alerte--ok" role="status">' + SVG_OK + '<div class="alerte__texte"><p>Affectation contre-passée : l’écriture inverse est enregistrée avec son motif ; l’opération du 30/11/2027 (− 1 750,22 €) est de nouveau à affecter.</p></div></div>'
    a = sub1(a, '<div class="pile-m5"><div class="alerte alerte--attention" role="status">', '<div class="pile-m5">' + ban + '<div class="alerte alerte--attention" role="status">', 'bandeau3')
    a = strip_marks(a)
    a = set_annotation(a, [
      NOUVEAU + ' · Affectation contre-passée, vue par C. Martin, expert-comptable déclaré de SAS Mobile Express : après « Contre-passer l’affectation », l’opération du 30/11/2027 (VIR SEPA Reconditionneur Atlantique, − 1 750,22 €) est revenue « À affecter », sans affectation, avec son bouton « Affecter », et un bandeau dit que l’écriture inverse est notée (comptabilite-cloture-banque-et-tresorerie.md l. 36).',
      '<b>Ajout</b> · Ce que l’affectation avait baissé ou confirmé (restant à payer de l’achat ACH-MTR-2027-000098) revient à son état d’avant ; l’affectation elle-même reste lisible, jamais effacée (comptabilite-cloture-banque-et-tresorerie.md l. 36).',
    ])
    wr('images-module-11/N11.1-fenetre-contre-passer-l-affectation-expert-comptable-apres.html', a)

def ecran4():
    s = rd(DEP11)
    mod = rd('images-module-11/N11.7-affecter-un-remboursement.html')
    # règles CSS propres au modèle (aperçu de l'écriture) absentes de la page de départ
    reg = re.search(r'\.apercu\.apercu--defile\.apercu--ecriture \.apercu__table\{min-width:0\}.*?(?=\n|</style>)', mod, flags=re.S).group(0)
    assert 'apercu--ecriture' not in s.split('<aside')[0] or True
    if reg not in s:
        s = ajouter_css(s, reg)
    assert '.conditions-p11' in s and '.cond--ok' in s
    s = ajouter_css(s, CSS_WHO)
    s = set_title(s, 'Banque · affecter un remboursement · PILIQI')
    s = inserer_voile(s, voile_modele('N11.7-affecter-un-remboursement'))
    s = set_annotation(s, [
      NOUVEAU + ' · Affecter un remboursement, vue par C. Martin, expert-comptable déclaré de SAS Mobile Express : « Affecter » sur la liste « Remboursements à rapprocher » ouvre la fenêtre qui propose l’opération de débit du même montant, datée du jour du remboursement ou après, et montre l’écriture qu’écrit l’affectation (comptabilite-cloture-banque-et-tresorerie.md l. 38).',
      '<b>Ajout</b> · L’affectation écrit au débit le compte que le remboursement a crédité, 4684, contre le compte de la banque, se lettre avec lui et le sort de la liste ; le geste porte son jeton unique et s’inscrit au journal d’audit de la société (comptabilite-cloture-banque-et-tresorerie.md l. 38 ; comptabilite.md l. 62 ; demandes-repetees.md l. 20).',
      '<b>Ajout</b> · L’expert-comptable déclaré qui tient la comptabilité affecte la banque comme le propriétaire (comptabilite.md l. 19 ; comptabilite-cloture-banque-et-tresorerie.md l. 39).',
      '<b>Données fixes</b> · l’avoir AV-MTR-2027-000014, remboursé par virement le 21/10/2027, 180,00 €, est celui de la liste ; l’opération du 25/10/2027 est inventée.',
    ])
    wr('images-module-11/N11.1-fenetre-affecter-un-remboursement-expert-comptable.html', s)
    # --- après
    a = rd(DEP11)
    a = ajouter_css(a, CSS_ALERTE_OK + CSS_WHO)
    a = set_title(a, 'Banque · remboursement affecté · PILIQI')
    i = a.find('<td  data-l="Avoir">AV-MTR-2027-000014</td>')
    assert i > 0 and a.count('AV-MTR-2027-000014') == 1
    r0 = a.rfind('<tr>', 0, i); r1 = a.find('</tr>', i) + 5
    a = a[:r0] + a[r1:]
    al = '<div class="alerte alerte--attention" role="status">'
    k = a.find('Remboursement de 180,00 € par virement du 21/10 : toujours pas rapproché de la banque.')
    assert k > 0
    k0 = a.rfind(al, 0, k); k1 = a.find('</div></div>', k) + len('</div></div>')
    a = a[:k0] + a[k1:]
    a = sub1(a, '638,00 € au total, sur le compte 4684.', '458,00 € au total, sur le compte 4684.', 'total')
    ban = '<div class="alerte alerte--ok" role="status">' + SVG_OK + '<div class="alerte__texte"><p>Remboursement affecté : l’opération du 25/10/2027 (− 180,00 €) est lettrée avec l’avoir AV-MTR-2027-000014, qui sort de la liste.</p></div></div>'
    a = sub1(a, '<div class="pile-m5"><div class="alerte alerte--attention" role="status">', '<div class="pile-m5">' + ban + '<div class="alerte alerte--attention" role="status">', 'bandeau4')
    a = strip_marks(a)
    a = set_annotation(a, [
      NOUVEAU + ' · Remboursement affecté, vu par C. Martin, expert-comptable déclaré de SAS Mobile Express : après « Affecter », le remboursement de 180,00 € de l’avoir AV-MTR-2027-000014 (virement du 21/10/2027) sort de la liste « Remboursements à rapprocher », son alerte avec lui, et le total passe de 638,00 € à 458,00 € (312,00 € + 146,00 €), un bandeau le dit (comptabilite-cloture-banque-et-tresorerie.md l. 38).',
      '<b>Ajout</b> · L’écriture de l’affectation débite 4684 contre la banque 512 pour 180,00 € et se lettre avec le remboursement (comptabilite.md l. 62).',
    ])
    wr('images-module-11/N11.1-fenetre-affecter-un-remboursement-expert-comptable-apres.html', a)

if __name__ == '__main__':
    for n in sys.argv[1:]:
        globals()['ecran' + n]()
        print('ok', n)
