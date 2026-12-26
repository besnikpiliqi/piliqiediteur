import json, os, re, shutil, subprocess, sys

W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
REPO = '/tmp/claude-0/s/776445562285/scratchpad/maquette'
EC = REPO + '/maquette-et-cahier/en-cours/'
AVANT = W + '/travail/W27/avant/W27i/'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)

lot = json.load(open(W + '/lots/W27i.json', encoding='utf-8'))
entrees = lot['pages_a_corriger']
assert len(entrees) == 14

LIGNE = ('<li><b>Changé</b> · « à partir des Z de caisse » devient « à partir des ventes de chaque journée » : les ventes aux '
         'particuliers se déclarent par journée, à la date de chaque vente, jamais d\'après une clôture ; l\'e-reporting de la '
         'journée recoupe la clôture du jour (facture-electronique.md l. 100 ; caisse-et-clotures.md l. 52).</li>')
LIGNE_SP = ('<li><b>Changé</b> · « ventes aux particuliers à chaque clôture du jour » devient « ventes aux particuliers de chaque '
            'journée » : les ventes aux particuliers se déclarent par journée, à la date de chaque vente, jamais d\'après une '
            'clôture ; l\'e-reporting de la journée recoupe la clôture du jour (facture-electronique.md l. 100 ; '
            'caisse-et-clotures.md l. 52).</li>')

MARQUES = [('<div class="ajout" data-etiquette="Ajout">', '<div>'),
           ('<section class="card correction" data-etiquette="Correction proposée">', '<section class="card">')]
AVEC_MARQUE = {'W27i-C1', 'W27i-C4', 'W27i-C5', 'W27i-C9', 'W27i-C10', 'W27i-C13', 'W27i-C14', 'W27i-C17', 'W27i-C18'}

prevu = {}
for e in entrees:
    c, ident = e['chemin'], e['id']
    octets = open(EC + c, 'rb').read()
    origine = subprocess.run(['git', '-C', REPO, 'show', '9e5a6807:maquette-et-cahier/en-cours/' + c],
                             capture_output=True, check=True).stdout
    assert octets == origine, ident + ' : la page diffère du commit 9e5a6807'
    s = octets.decode('utf-8')
    bandes = BANDE.findall(s)
    assert len(bandes) == 1, ident + ' : bandes %d' % len(bandes)
    m = BANDE.search(s)
    avant, bande, apres = s[:m.start()], s[m.start():m.end()], s[m.end():]
    if ident == 'W27i-C24':
        ancien, nouveau, ligne = 'ventes aux particuliers à chaque clôture du jour', 'ventes aux particuliers de chaque journée', LIGNE_SP
    else:
        ancien, nouveau, ligne = 'à partir des Z de caisse', 'à partir des ventes de chaque journée', LIGNE
    hors = avant + apres
    assert hors.count(ancien) == 1 and ancien not in bande, ident + ' : texte'
    avant = avant.replace(ancien, nouveau)
    apres = apres.replace(ancien, nouveau)
    nm = 0
    for a, b in MARQUES:
        nm += avant.count(a) + apres.count(a)
        avant = avant.replace(a, b)
        apres = apres.replace(a, b)
    assert nm == (1 if ident in AVEC_MARQUE else 0), ident + ' : marques %d' % nm
    # citations mortes, dans la bande seulement
    assert 'comptabilite.md l. 104' not in avant + apres and 'comptabilite.md l. 106' not in avant + apres
    n104 = bande.count('comptabilite.md l. 104')
    n106 = bande.count('comptabilite.md l. 106')
    bande = bande.replace('comptabilite.md l. 104', 'comptabilite-cloture-banque-et-tresorerie.md l. 51')
    bande = bande.replace('comptabilite.md l. 106', 'comptabilite-cloture-banque-et-tresorerie.md l. 53')
    assert bande.count('</ul>') == 1 and bande.endswith('</ul></aside>'), ident + ' : fin de bande'
    assert ligne not in bande
    bande = bande[:-len('</ul></aside>')] + ligne + '</ul></aside>'
    prevu[c] = (ident, (avant + bande + apres).encode('utf-8'), n104, n106, nm)

# copies « avant » puis écriture, seulement quand les 14 pages sont prêtes
os.makedirs(AVANT, exist_ok=True)
for c, (ident, neuf, n104, n106, nm) in prevu.items():
    d = AVANT + c.replace('/', '__')
    if not os.path.exists(d):
        shutil.copy2(EC + c, d)
    assert open(d, 'rb').read() == open(EC + c, 'rb').read(), ident + ' : copie avant différente'
for c, (ident, neuf, n104, n106, nm) in prevu.items():
    open(EC + c, 'wb').write(neuf)
    print(ident, c, 'l.104=%d l.106=%d marques=%d' % (n104, n106, nm))
