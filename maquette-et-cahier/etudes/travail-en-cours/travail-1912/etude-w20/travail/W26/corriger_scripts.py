import sys
def un(f, a, b, n=1):
    s = open(f, encoding='utf-8').read()
    assert s.count(a) == n, (f, a[:80], s.count(a))
    open(f, 'w', encoding='utf-8').write(s.replace(a, b))

R = 'resoudre.py'
# mission de 0641 : la lettre 2027 non signée du client n'est pas une source
un(R, "'Paie et DSN': {'mission': ('prevue', DF + ' l. 81 ; R17.4-mission-lettre-non-signee'),",
      "'Paie et DSN': {'mission': ('prevue', DF + ' l. 81 ; R18.2-paie-et-dsn-proprietaire-sans-role (0641)'),")
un(R, "'Juridique': {'mission': ('prevue', 'R17.4-mission-lettre-non-signee « Juridique annuel »'),",
      "'Juridique': {'mission': ('prevue', 'pages R18.3 du dossier 0641 (Marc L.)'),")
# cibles imposées : une page dessinée après le relevé (ctx.json ne la connaît pas)
un(R, "def nom_page(p):",
"""# cellules dont la cible est une page du lot dessinée après le relevé (ctx.json ne la connaît pas)
IMPOSEES = {('Sarah V.', ('Gestionnaire de paie',), '0702', 'Paie et DSN'): '18:R18.1-onglets-paie-0702-sarah-v'}


def a_fenetre(y):
    \"\"\"La page montre une fenêtre ouverte.\"\"\"
    return 'class="voile' in open(os.path.join(B.EC, y['f']), encoding='utf-8').read()


def autre_etat(y):
    \"\"\"La page montre l'état d'un autre cas (société suspendue, lien, signataire).\"\"\"
    return bool(re.search(r'suspendu|lien-insuffisant|lien-termine|sans-signataire', y['page']))


def nom_page(p):""")
un(R, "exact.sort(key=lambda y: (bool(y['dialog']), not y['cliquable'], y['page']))",
      "exact.sort(key=lambda y: (a_fenetre(y), autre_etat(y), bool(y['dialog']), not y['cliquable'], y['page']))")
un(R, "pres.sort(key=lambda y: (y['personne'] != pers,", "pres.sort(key=lambda y: (a_fenetre(y), autre_etat(y), y['personne'] != pers,")
un(R, "            if cible is None and iss not in ('contenu', 'inconnu-dossier'):",
"""            impose = IMPOSEES.get((pers, roles, d, o))
            if cible is None and impose is None and iss not in ('contenu', 'inconnu-dossier'):""")
un(R, """            if iss.startswith('inconnu') or (cible_nom is None):""",
"""            if impose:
                cible_nom, sorte, autre = impose, 'existante', False
            if iss.startswith('inconnu') or (cible_nom is None):""")

Bd = 'bandes.py'
un(Bd, """    ('n-apparait', re.compile(r'(Paie et DSN|Juridique|Conseil et IS) » n' + A + r'appara[iî]t pas', re.I)),
""", """    ('n-apparait', re.compile(r'(Paie et DSN|Juridique|Conseil et IS) » n' + A + r'appara[iî]t pas', re.I)),
    ('ne-montre-que-les-lus', re.compile(r'la barre des onglets ne montre que ceux que lisent')),
    ('ni-onglet', re.compile(r'(?=.*onglet).*\\bni « (Paie et DSN|Juridique|Conseil et IS) »')),
""")

O = 'onglets.py'
un(O, """        i = c['issue']
        if i == 'contenu':""", """        i = c['issue']
        if i == 'contenu' and 'doute' in c['raison']:
            # aucune règle ni donnée ne dit si la lettre de mission prévoit la mission (question QW26a-2)
            k = 'mène à la page de la mission|mènent à la page de la mission'
        elif i == 'contenu':""")

L = 'lot.py'
un(L, """    lot = {'lot': 'W26a', 'ecrans': ecrans,""", """    # pages ajoutées à la fin (les identifiants des pages de la matrice ne bougent pas) : le fond de paie de Sarah V.
    # sans fenêtre, puis les deux fenêtres de lecture de la page de la propriétaire sur 0641
    par_nom = {e['page_nouvelle']: e for e in ecrans}
    refus = par_nom['R18.1-onglets-role-sans-acces-juridique-0702-sarah-v']
    proprio = par_nom['R18.1-onglets-proprietaire-juridique-0641-claire-d']
    fond_paie = 'images-module-18/N18.2-cabinet-dossier-sans-signataire.html'
    fond_jur = proprio['dossier'] + '/' + proprio['page_nouvelle'] + '.html'
    ajouts = [
        {'page_nouvelle': 'R18.1-onglets-paie-0702-sarah-v', 'sorte': 'contenu', 'onglet': 'Paie et DSN', 'cadre': fond_paie,
         'cadre_fenetre_a_retirer': True, 'modele': fond_paie, 'de': refus, 'libelle': 'Paie et DSN',
         'ecran': 'Onglet « Paie et DSN » du dossier 0702 Maison Ferrand, vu par Sarah V. (Gestionnaire de paie) : la paie du '
                  'dossier sans signataire, aucune fenêtre ouverte.',
         'raison': 'missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 27, l. 31 et l. 33'},
        {'page_nouvelle': proprio['page_nouvelle'] + '-decision', 'sorte': 'apercu', 'onglet': 'Juridique', 'cadre': fond_jur,
         'cadre_fenetre_a_retirer': False, 'modele': 'images-module-18/N18.3-apercu-document-juridique-depose-recepisse-depot.html',
         'de': proprio, 'libelle': 'Ouvrir la décision',
         'ecran': '« Ouvrir la décision » : la décision des associés du 25/06/2027 lue en PDF par Claire D., sans aucun geste.',
         'raison': 'missions-du-cabinet.md l. 15 et l. 34 ; equipe-du-cabinet.md l. 47'},
        {'page_nouvelle': proprio['page_nouvelle'] + '-recepisse', 'sorte': 'apercu', 'onglet': 'Juridique', 'cadre': fond_jur,
         'cadre_fenetre_a_retirer': False, 'modele': 'images-module-18/N18.3-apercu-document-juridique-depose-recepisse-depot.html',
         'de': proprio, 'libelle': 'Ouvrir le récépissé',
         'ecran': '« Ouvrir le récépissé » : le récépissé du dépôt des comptes 2026 lu par Claire D., sans aucun geste.',
         'raison': 'missions-du-cabinet.md l. 15 et l. 36 ; equipe-du-cabinet.md l. 47'},
    ]
    for a in ajouts:
        de = a.pop('de')
        lib = a.pop('libelle')
        ecrans.append(dict(a, id='W26a-%d' % (len(ecrans) + 1), dossier='images-module-18',
                           depart={'page': de['page_nouvelle'], 'chemin': de['dossier'] + '/' + de['page_nouvelle'] + '.html',
                                   'compte': de['depart']['compte'], 'libelle': lib, 'menu': 'contenu'},
                           roles=de['roles'], client=de['client'], donnees=None,
                           modeles_vus_par_un_autre_compte=['18:' + os.path.basename(a['modele'])[:-5]], autres_boutons=[]))
    lot = {'lot': 'W26a', 'ecrans': ecrans,""")

D = 'dessiner.py'
# citation de W26a-2
un(D, """'<b>Ajout</b> · « Les comptes 2026 ne sont pas approuvés : le délai est passé. », lu par le '
                       'propriétaire du cabinet (missions-du-cabinet.md l. 35).'""",
      """'<b>Ajout</b> · « Les comptes 2026 ne sont pas approuvés : le délai est passé. », que le '
                       'propriétaire du cabinet lit dans « Juridique », sans geste (missions-du-cabinet.md l. 15 et l. 35).'""")
# nouvelles sortes
un(D, """    elif o == 'Paie et DSN':
        titre = '%s · %s · %s · totaux et DSN' % (o, n, p)""", """    elif so == 'contenu':
        titre = '%s · %s · %s · dossier sans signataire' % (o, n, p)
        montre = ('l’onglet « %s » du dossier %s, ouvert par %s : la paie et la DSN de novembre d’un dossier sans '
                  'signataire, aucune fenêtre ouverte' % (o, dos, qui(e)))
        lignes = ['<b>Ajout</b> · « Ce dossier n’a pas de signataire : rien ne se dépose, ne se note ni ne se remet. » : '
                  'sans signataire valable, rien ne part ni ne se note, et le dossier n’accepte que la collecte des pièces, '
                  'la saisie en brouillard et les questions au client (equipe-du-cabinet.md l. 27, l. 31 et l. 33).',
                  '<b>Ajout</b> · « Paie et DSN » s’ouvre au gestionnaire de paie du dossier (missions-du-cabinet.md l. 15 ; '
                  'equipe-du-cabinet.md l. 41).']
        regles = 'missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 27, l. 31, l. 33 et l. 41'
    elif so == 'apercu' and e['page_nouvelle'].endswith('-decision'):
        titre = '%s · %s · %s · décision en lecture' % (o, n, p)
        montre = ('la décision des associés du 25/06/2027 du dossier %s, ouverte en lecture par %s : le PDF déposé, avec '
                  '« Fermer » seulement' % (dos, qui(e)))
        lignes = ['<b>Ajout</b> · La décision signée, déposée en PDF, se lit sans aucun geste par le propriétaire du cabinet '
                  'sans rôle de juriste ni de signataire (missions-du-cabinet.md l. 15 et l. 34 ; equipe-du-cabinet.md l. 47).']
        regles = 'missions-du-cabinet.md l. 15 et l. 34 ; equipe-du-cabinet.md l. 47'
    elif so == 'apercu':
        titre = '%s · %s · %s · récépissé en lecture' % (o, n, p)
        montre = ('le récépissé du dépôt des comptes 2026 du dossier %s, ouvert en lecture par %s, avec « Fermer » seulement'
                  % (dos, qui(e)))
        lignes = ['<b>Ajout</b> · La formalité faite sur le guichet unique se note avec son récépissé, que le propriétaire du '
                  'cabinet lit sans aucun geste (missions-du-cabinet.md l. 15 et l. 36 ; equipe-du-cabinet.md l. 47).']
        regles = 'missions-du-cabinet.md l. 15 et l. 36 ; equipe-du-cabinet.md l. 47'
    elif o == 'Paie et DSN':
        titre = '%s · %s · %s · totaux et DSN' % (o, n, p)""")

# pages nouvelles : fond sans fenêtre, fenêtres de lecture, ligne du rôle
un(D, "# ---------- pages\n", """# ---------- fenêtres de lecture de la propriétaire sur 0641

def recepisse(fenetre):
    \"\"\"La fenêtre du récépissé, dans la forme de la fenêtre de lecture de la décision (N18.3), avec les seules données
    de la page de la propriétaire.\"\"\"
    f = un(fenetre, '<h2 class="fenetre__titre" id="titre-fenetre">Décision des associés du 25/06/2027</h2>',
           '<h2 class="fenetre__titre" id="titre-fenetre">Récépissé du dépôt des comptes 2026</h2>', 'titre')
    f = un(f, 'Approbation des comptes 2026 · déposée par Marc L.', 'Dépôt des comptes 2026 au greffe · noté le 20/07/2027',
           'sous-titre')
    debut = f.index('<article class="w20-papier"')
    fin = f.index('</article>', debut) + len('</article>')
    papier = ('<article class="w20-papier" aria-label="Récépissé du dépôt des comptes 2026"><div class="ent"><div>'
              '<b>SAS Mobile Express</b>SIREN 005 569 900 · capital de 30 000 €</div><div style="text-align:right">'
              '<b>Récépissé de dépôt</b>du 20/07/2027</div></div><h2>Récépissé du dépôt des comptes annuels</h2>'
              '<p><small>Fichier déposé : recepisse-depot-des-comptes-2026.pdf</small></p><h3>Formalité</h3>'
              '<p>Dépôt au greffe des comptes de l’exercice clos le 31/12/2026.</p><table><tbody>'
              '<tr><th>Faite sur</th><td>le guichet unique, hors de PILIQI</td></tr>'
              '<tr><th>Notée le</th><td>20/07/2027</td></tr></tbody></table>'
              '<div class="pied">Récépissé gardé avec la formalité notée dans le dossier.</div></article>')
    return f[:debut] + papier + f[fin:]


def fenetre_de_lecture(e, fond):
    \"\"\"La page de la propriétaire telle quelle, la fenêtre de lecture de N18.3 par-dessus.\"\"\"
    modele = lire(EC + e['modele'])
    v = [n for n in noeuds(modele, lambda n: n['tag'] == 'div' and 'pile-m__voile' in B.classes(n))]
    if len(v) != 1:
        raise ValueError('%s : fenêtre du modèle introuvable' % e['id'])
    fenetre = modele[v[0]['start']:v[0]['end']]
    if e['page_nouvelle'].endswith('-recepisse'):
        fenetre = recepisse(fenetre)
    shell = noeuds(fond, lambda n: n['tag'] == 'div' and B.classes(n) == ['shell'])
    if len(shell) != 1:
        raise ValueError('%s : .shell du fond' % e['id'])
    a, z = shell[0]['start'], shell[0]['end']
    nouveau = fond[:a] + '<div class="pile-m"><div class="pile-m__page">' + fond[a:z] + '</div>' + fenetre + '</div>' + fond[z:]
    return nouveau, '<div class="pile-m"><div class="pile-m__page"><div class="shell">' + fenetre


# ---------- ligne du rôle

# lignes du rôle mal reprises de leur cadre (rôle écrit deux fois, ou description vide) : corrigées sur la page nouvelle
CHEF = ('<span>Chef de mission fige les mois, valide les travaux d’inventaire et produit le FEC</span>',
        '<span>fige les mois, valide les travaux d’inventaire et produit le FEC</span>')
COMPTA = ('<span class="role13 role13--compta">Collaboratrice comptable</span><span></span>',
          '<span class="role13 role13--compta">Collaboratrice comptable</span><span>saisit, valide, extourne, lettre et '
          'affecte la banque</span>')
ROLES_CORRIGES = {
    'R18.1-onglets-role-sans-acces-paie-0512-paul-r': CHEF,
    'R18.1-onglets-role-sans-acces-juridique-0512-paul-r': CHEF,
    'R18.1-onglets-role-sans-acces-paie-0633-ines-b': COMPTA,
    'R18.1-onglets-role-sans-acces-juridique-0633-ines-b': COMPTA,
}


def titre_page(s, titre):
    s, k = re.subn(r'<title>.*?</title>', lambda m: '<title>%s</title>' % titre, s, count=1, flags=re.S)
    if k != 1:
        raise ValueError('pas de <title>')
    return s


def construire_ajout(e):
    \"\"\"Fond de paie sans fenêtre, ou fenêtre de lecture par-dessus la page de la propriétaire.\"\"\"
    titre, montre, lignes, _ = textes(e)
    fond = lire(EC + e['cadre'])
    if e['sorte'] == 'contenu':
        voiles = noeuds(fond, lambda n: n['tag'] == 'div' and 'voile' in B.classes(n))
        if len(voiles) != 1:
            raise ValueError('%s : %d fenêtres' % (e['id'], len(voiles)))
        nouveau = fond[:voiles[0]['start']] + fond[voiles[0]['end']:]
        nouveau = titre_page(nouveau, '%s · %s · %s · PILIQI' % (e['onglet'], numero(e), personne(e)))
        return bande(nouveau, titre, montre, lignes), 0
    nouveau, contenu = fenetre_de_lecture(e, fond)
    nom = 'Récépissé du dépôt des comptes' if e['page_nouvelle'].endswith('-recepisse') else 'Décision des associés'
    nouveau = titre_page(nouveau, '%s · aperçu · %s · PILIQI' % (nom, personne(e)))
    nouveau = bande(nouveau, titre, montre, lignes)
    return completer_css(nouveau, contenu, [e['modele']])


# ---------- pages
""")
un(D, """def construire(e):
    cadre = Page(e['cadre'])""", """def construire(e):
    if e['sorte'] in ('contenu', 'apercu'):
        return construire_ajout(e)
    cadre = Page(e['cadre'])""")
un(D, """    titre, montre, lignes, _ = textes(e)
    nouveau = bande(nouveau, titre, montre, lignes)
    ajoutees = 0""", """    titre, montre, lignes, _ = textes(e)
    nouveau = bande(nouveau, titre, montre, lignes)
    if e['page_nouvelle'] in ROLES_CORRIGES:
        nouveau = un(nouveau, *ROLES_CORRIGES[e['page_nouvelle']], 'ligne du rôle')
    ajoutees = 0""")

# liens
a = D
s = open(D, encoding='utf-8').read()
i = s.index('def liens(e):'); j = s.index('def main():')
s = s[:i] + '''FOND_PAIE = '18:R18.1-onglets-paie-0702-sarah-v'
INVENTAIRES = O.inventaires()


def decision_du_cadre(e, libelle):
    """Pour un onglet dont la matrice ne donne qu'un « autre exemple » : la décision que l'inventaire de la maquette
    cliquable donne au même onglet du cadre, gardée seulement si sa page est du même compte, du même dossier, sans
    fenêtre ouverte ni état d'un autre cas ; sinon le geste reste d'affichage."""
    cadre = os.path.basename(e['cadre'])[:-5]
    for nn, els in INVENTAIRES.get(cadre, []):
        for el in els:
            d = el.get('decision') or {}
            if norm(el['libelle']) != libelle or el['zone'] == 'menu' or d.get('action') not in ('page', 'hors'):
                continue
            cible = '%s:%s' % (nn, d['cible']) if d.get('action') == 'page' else d.get('cible_hors')
            if not cible:
                continue
            partie, page = cible.split(':', 1)
            f = EC + 'images-module-%s/%s.html' % (partie, page)
            if not os.path.isfile(f):
                continue
            h = re.sub(r'<aside\\b[^>]*\\bclass="annotation.*?</aside>', '', lire(f), flags=re.S)
            who = re.search(r'<span class="who-t"><b>(.*?)</b>', h)
            corps = re.sub(r'<style.*?</style>|<[^>]+>', ' ', h[h.find('<main'):])
            dossier = re.search(r'Dossier (\\d{4})', corps)
            if (who and who.group(1) == personne(e) and 'class="voile' not in h and dossier and dossier.group(1) == numero(e)
                    and not re.search(r'suspendu|lien-insuffisant|lien-termine', page)):
                return cible
    return 'affichage'


def liens(e):
    """Onglet éteint du cadre, les autres des trois onglets (d'après la matrice) et les lectures gardées."""
    n = e['page_nouvelle']
    if e['sorte'] == 'apercu':
        # la fenêtre n'a que « Fermer » (le bouton et la croix) : retour à la page de la propriétaire
        return [{'page': n, 'libelle': 'Fermer', 'cible': cible_de(e['cadre'])}]
    if e['sorte'] == 'contenu':
        base = '18:R18.1-onglets-role-sans-acces-%s-0702-sarah-v'
        return [{'page': n, 'libelle': 'Juridique', 'cible': base % 'juridique'},
                {'page': n, 'libelle': 'Conseil et IS', 'cible': base % 'conseil'},
                {'page': n, 'libelle': 'Noter le dépôt de la DSN', 'cible': '18:N18.2-cabinet-dossier-sans-signataire'},
                {'page': n, 'libelle': 'Déposer les pièces de paie', 'cible': '18:N18.1-cabinet-deposer-les-pieces-de-paie'}]
    cadre = Page(e['cadre'])
    ancien = norm(cadre.barre['labs'][cadre.barre['on'][0]])
    out = []
    if ancien != e['onglet']:
        cible = cible_de(e['cadre'])
        if e['cadre'].endswith('/N18.2-cabinet-dossier-sans-signataire.html'):
            cible = FOND_PAIE
        out.append({'page': n, 'libelle': ancien, 'cible': cible})
    for t in TROIS:
        if t in (e['onglet'], ancien):
            continue
        c = CELLULE.get((personne(e), tuple(e['roles']), numero(e), t))
        if c:
            out.append({'page': n, 'libelle': t, 'cible': decision_du_cadre(e, t) if c['autre_exemple'] else c['cible']})
    if e['sorte'] == 'proprietaire' and 'comptes-a-approuver' in e['modele']:
        out.append({'page': n, 'libelle': 'Ouvrir la décision', 'cible': '18:%s-decision' % n})
        out.append({'page': n, 'libelle': 'Ouvrir le récépissé', 'cible': '18:%s-recepisse' % n})
    return out


''' + s[j:]
open(D, 'w', encoding='utf-8').write(s)
un(D, "import barres as B\nimport css as C\nimport matrice as M\n", "import barres as B\nimport css as C\nimport matrice as M\nimport onglets as O\n")
un(D, """        lignes.append('| %s | %s | %s | %s | %s | menu | %s | %s |' % (
            e['id'], e['dossier'], e['page_nouvelle'], titre, e['depart']['compte'],
            montre[0].upper() + montre[1:] + '.', regles))""", """        lignes.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % (
            e['id'], e['dossier'], e['page_nouvelle'], titre, e['depart']['compte'],
            'aperçu' if e['sorte'] == 'apercu' else 'menu', montre[0].upper() + montre[1:] + '.', regles))""")
un(D, """    lz = ('# Lot W26a""", """    questions = (
        '\\n\\n## Questions pour l’éditeur\\n\\n'
        '- QW26a-1 : la lettre de mission de 0633 prévoit-elle le juridique ? R18.1-onglets-lettre-de-mission-sans-juridique '
        'dit non, R18.4-juridique-portefeuille-signataire suit les dividendes de 0633, et les données fixes l. 244 ne le '
        'disent pas. La page R18.1-onglets-sans-mission-juridique-0633-claire-d (W26a-26) attend cette réponse avant d’être '
        'commitée.\\n'
        '- QW26a-2 : aucune règle ni donnée ne dit si la lettre de mission prévoit la mission pour ces onglets ; la '
        'prévoit-elle ? Paie : 0512, 0719 (Claire D.) et 0731 (la page de lien terminé dit « sa paie ne se lit plus ici » ; '
        'les données fixes l. 81 ne donnent pas la paie à 0731). Juridique : 0655 et 0719 (Claire D.). Conseil : 0641 '
        '(Claire D., Paul R., Inès B.), 0655 (Claire D., Paul R., Inès B.) et 0731 (Claire D., Paul R., Inès B.).\\n')
    lz = ('# Lot W26a""")
un(D, """          'propriétaire du cabinet et %d page de lien terminé.\\n\\n'""",
      """          'propriétaire du cabinet et %d page de lien terminé. Trois pages les accompagnent : la paie de 0702 sans '
          'fenêtre ouverte, et la lecture de la décision et du récépissé de 0641 par la propriétaire.\\n\\n'""")
un(D, "    ecrire(EC + 'images-module-1d/LISEZMOI-ECH-W26a.md', lz + '\\n'.join(lignes) + '\\n')",
      "    ecrire(EC + 'images-module-1d/LISEZMOI-ECH-W26a.md', lz + '\\n'.join(lignes) + questions)")
