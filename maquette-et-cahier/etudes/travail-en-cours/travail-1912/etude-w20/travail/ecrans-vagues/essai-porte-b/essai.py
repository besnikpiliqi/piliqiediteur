"""Essai de verif/porte-vague-b.py sur des pages simulées, jamais dans la maquette.

Chaque cas écrit, dans essai-porte-b/cas/<cas>/, des pages superposées (ec/), leurs copies « avant » (avant/), un rapport de
captures (rapports/) et ses propres empreintes, puis lance la porte avec --superpose, --avant, --rapports, --sortie et --empreintes.
Le cas « juste » doit n'avoir aucune ligne en A à E pour les pages simulées ; chaque cas faussé doit faire sortir la ligne attendue.
Lancer : python3 -I essai.py (sortie : essai-porte-b/o-essai.txt ; code 1 si un cas ne donne pas ce qu'il doit).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
ICI = W + 'travail/ecrans-vagues/essai-porte-b/'
PORTE = W + 'verif/porte-vague-b.py'
VERROU = W + 'verif/porte.lock'

SP3 = 'site-public/SP3-facture-electronique.html'
EM = 'images-module-24/EM24.17-email-place-des-documents-a-80.html'
EM_MODELE = 'images-module-24/EM24.13-email-nombre-de-factures-proche.html'
RETIREE = 'images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html'
TEXTE_EM = "Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface."


def lire(c):
    with open(EC + c, encoding='utf-8') as h:
        return h.read()


def lot(nom):
    with open(W + 'lots/%s.json' % nom, encoding='utf-8') as h:
        return json.load(h)


def entree_avec_menu():
    """Une entrée d'un propriétaire dont le menu cible ajoute « Caisse » en tête de « Ventes »."""
    for nom in ('WBa', 'WBb', 'WBc', 'WBe', 'WBf', 'WBg', 'WBi'):
        d = lot(nom)
        for e in d['pages_a_corriger']:
            if e.get('menu_cible') and e.get('who', '').startswith('Propriétaire') and e['sorte'] != 'index':
                return nom, e
    return None, None


def figee():
    for nom in ('WBb', 'WBc', 'WBe', 'WBg', 'WBi', 'WBd'):
        for e in lot(nom)['pages_a_corriger']:
            if e.get('figees'):
                return nom, e['id'], e['figees'][0]
    return None, None, None


def corriger_citation(s):
    """La bande de SP3 cite « <code>developpement.md</code> l. 35 » (ligne vide) : la citation juste est l. 36."""
    t, k = re.subn(r'(developpement\.md(?:</code>)?) l\. 35\b', r'\1 l. 36', s)
    assert k >= 1
    return t


def sp3_juste():
    s = corriger_citation(lire(SP3))
    m = re.search(r'(<aside\b[^>]*class="annotation"[^>]*>.*?)(</ul>|</ol>)', s, re.S)
    ligne = '<li><b>Changé</b> · Site public : citation morte de la bande (developpement.md l. 36).</li>'
    return s[:m.end(1)] + ligne + s[m.end(1):]


def em_juste():
    s = lire(EM_MODELE)
    corps = re.search(r'<body\b[^>]*>', s)
    bloc = '<section><p>%s</p><p><a href="#">Ajouter « Stockage »</a></p></section>' % TEXTE_EM
    s = s[:corps.end()] + bloc + s[corps.end():]
    m = re.search(r'(<aside\b[^>]*class="annotation"[^>]*>.*?<(ul|ol)\b[^>]*>)(.*?)(</(?:ul|ol)>)', s, re.S)
    lignes = ('<li><b class="marque marque--nouveau">Nouvel écran</b> · E-mail de la place des documents déposés à 80 % : '
              'au propriétaire, avec « Ajouter « Stockage » » (place-des-documents.md l. 21).</li>'
              '<li><b>Ajout</b> · À l\'administrateur de tous les établissements, le même e-mail sans bouton.</li>')
    return s[:m.start(3)] + lignes + s[m.end(3):]


# TOUR 2 DE LA VAGUE B : écran C23, refus d'un dépôt dans le panneau d'un établissement (place-des-documents.md l. 18)
C23 = 'images-module-1d/images-module-24-C23-depot-refuse-place-pleine.html'
C23_MODELE = 'images-module-1d/images-module-05-E5.6-joindre-la-facture.html'
REFUS_UN = "Ce fichier n'a pas été enregistré : la place des documents déposés de la société est pleine. Rien ne s'efface."
REFUS_AJOUTEZ = "Ajoutez « Stockage » dans l'espace de la société, page « Abonnement »."


def c23(avec_chiffres):
    s = lire(C23_MODELE)
    corps = re.search(r'<body\b[^>]*>', s)
    bloc = '<section role="alert"><p>%s</p><p>%s</p>%s</section>' % (
        REFUS_UN, REFUS_AJOUTEZ, '<p>Il reste 2,1 Mo ; cet envoi pèse 4,2 Mo.</p>' if avec_chiffres else '')
    s = s[:corps.end()] + bloc + s[corps.end():]
    m = re.search(r'(<aside\b[^>]*class="annotation"[^>]*>.*?<(ul|ol)\b[^>]*>)(.*?)(</(?:ul|ol)>)', s, re.S)
    lignes = ('<li><b class="marque marque--nouveau">Nouvel écran</b> · Dépôt d\'une pièce refusé, place pleine, dans le panneau '
              'd\'un établissement : le refus, sans chiffre ni bouton (place-des-documents.md l. 18).</li>')
    return s[:m.start(3)] + lignes + s[m.end(3):]


def visible_ajout(s, texte):
    """Ajoute un paragraphe visible juste après <body>, hors de la bande."""
    corps = re.search(r'<body\b[^>]*>', s)
    return s[:corps.end()] + '<p>%s</p>' % texte + s[corps.end():]


def ecrire(base, c, contenu, lot_nom=None, avant=True, images=True, vieilles=False):
    f = base + 'ec/' + c
    os.makedirs(os.path.dirname(f), exist_ok=True)
    if avant and lot_nom:
        d = base + 'avant/' + lot(lot_nom)['copies_avant']
        os.makedirs(d, exist_ok=True)
        shutil.copyfile(EC + c, d + c.replace('/', '__'))
    with open(f, 'w', encoding='utf-8') as h:
        h.write(contenu)
    if images:
        t = time.time() + (-3600 if vieilles else 5)
        for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
            im = f[:-5] + '-%s.webp' % v
            open(im, 'wb').write(b'RIFF')
            os.utime(im, (t, t))


def rapports(base, lots):
    for nom in lots:
        os.makedirs(base + 'rapports/ECH-%s' % nom, exist_ok=True)
        json.dump({}, open(base + 'rapports/ECH-%s/rapport-cumule.json' % nom, 'w', encoding='utf-8'))


def lancer(base, absentes=None, lots=False, calculs=False):
    cmd = ['flock', VERROU, 'python3', '-I', PORTE, '--superpose', base + 'ec', '--avant', base + 'avant', '--rapports', base + 'rapports',
           '--sortie', base + 'o-porte.txt', '--empreintes', base + 'empreintes.json']
    if lots:
        cmd += ['--lots', base + 'lots']
    if calculs:
        cmd += ['--calculs', base + 'calculs-vague-b.json']
    if absentes:
        open(base + 'absentes.txt', 'w', encoding='utf-8').write('\n'.join(absentes) + '\n')
        cmd += ['--absentes', base + 'absentes.txt']
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
    return r.returncode, open(base + 'o-porte.txt', encoding='utf-8').read()


def section(sortie, k):
    m = re.search(r'^== %s\..*?(?=^== |^TOTAL)' % k, sortie, re.S | re.M)
    return m.group(0) if m else ''


def problemes(sortie):
    out = []
    for k in 'ABCDE':
        for li in section(sortie, k).split('\n')[1:]:
            if li.strip():
                out.append('%s %s' % (k, li.strip()))
    return out


LOTS = W + 'lots/'
CALCULS = W + 'travail/ecrans-vagues/vague-b-outils/calculs-vague-b.json'


def lots_copies(base, changer):
    """Copie les lots WBa à WBj dans base/lots, puis changer(lots) les modifie (dict nom -> données)."""
    os.makedirs(base + 'lots', exist_ok=True)
    d = {k: json.load(open(LOTS + '%s.json' % k, encoding='utf-8')) for k in ('WBa', 'WBb', 'WBc', 'WBd', 'WBe', 'WBf', 'WBg', 'WBh', 'WBi', 'WBj')}
    changer(d)
    for k, v in d.items():
        json.dump(v, open(base + 'lots/%s.json' % k, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def calculs_copie(base, changer):
    c = json.load(open(CALCULS, encoding='utf-8'))
    changer(c)
    json.dump(c, open(base + 'calculs-vague-b.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def entree_de(d, ident):
    return [e for e in d[ident[:3]]['pages_a_corriger'] if e['id'] == ident][0]


def cas_de(c, nom):
    return [x for x in c['cas'] if x['cas'] == nom][0]


def preparer(nom):
    base = ICI + 'cas/%s/' % nom
    if os.path.isdir(base):
        shutil.rmtree(base)
    os.makedirs(base)
    rapports(base, ['WBa', 'WBb', 'WBc', 'WBd', 'WBe', 'WBf', 'WBg', 'WBh', 'WBi', 'WBj'])
    return base


def main():
    journal = []
    echecs = 0

    def noter(cas, ok, detail):
        nonlocal echecs
        journal.append('%s %s : %s' % ('OK  ' if ok else 'ÉCHEC', cas, detail))
        if not ok:
            echecs += 1

    # Empreintes de départ, prises sur la maquette telle quelle (comme le premier passage de la porte).
    base0 = preparer('depart')
    code, sortie = lancer(base0)
    noter('départ', not problemes(sortie), 'A à E vides avant tout dessin (%d ligne(s))' % len(problemes(sortie)))
    empreintes0 = base0 + 'empreintes.json'

    def avec_empreintes(base):
        shutil.copyfile(empreintes0, base + 'empreintes.json')

    # 1. Cas juste : SP3 (bande) et l'écran nouveau EM24.17.
    base = preparer('juste')
    avec_empreintes(base)
    ecrire(base, SP3, sp3_juste(), 'WBj')
    ecrire(base, EM, em_juste())
    code, sortie = lancer(base)
    p = problemes(sortie)
    noter('juste', not p, 'aucune ligne en A à E pour SP3 et EM24.17' if not p else ' | '.join(p)[:900])
    reste = sortie.split('== Reste à dessiner')[1].split('== F.')[0]
    noter('juste, à dessiner', 'WBj-C7 ' not in reste and 'EM-C1 ' not in reste, 'SP3 et EM24.17 ne sont plus « à dessiner »')

    # 2. Cas faussés, chacun seul.
    menu_lot, menu_e = entree_avec_menu()
    fig_lot, fig_id, fig_c = figee()
    faux = [
        ('sans-ligne-change', lambda b: ecrire(b, SP3, corriger_citation(lire(SP3)), 'WBj'),
         [r'WBj-C7 : la bande n.a pas de nouvelle ligne « Changé »']),
        ('ppl-20', lambda b: ecrire(b, SP3, visible_ajout(sp3_juste(), 'Paiement par lien : 20 € par mois'), 'WBj'),
         [r'WBj-C7 : « Paiement par lien » vendu à 20 €']),
        ('ppl-case', lambda b: ecrire(b, SP3, visible_ajout(sp3_juste(), '<label><input type="checkbox"> Paiement par lien</label>'), 'WBj'),
         [r'WBj-C7 : « Paiement par lien » avec une case à cocher']),
        ('neuf-fonctions', lambda b: ecrire(b, SP3, visible_ajout(sp3_juste(), 'Les neuf fonctions de PILIQI'), 'WBj'),
         [r'WBj-C7 : « neuf fonctions » reste à l.écran']),
        ('moi-meme-attribut', lambda b: ecrire(b, SP3, sp3_juste().replace('<body', '<body title="Je vends moi-même ici"', 1), 'WBj'),
         [r'WBj-C7 : « moi-même ici » reste dans le HTML']),
        ('bulle-mauvais-prix', lambda b: ecrire(b, SP3, visible_ajout(
            sp3_juste(), 'Chaque paiement réussi par un lien : 0,30 € HT pour PILIQI, en plus des frais de Stripe.'), 'WBj'),
         [r'WBj-C7 : bulle « Paiement par lien » à 0,30 €']),
        ('bulle-du-releve', lambda b: ecrire(b, SP3, visible_ajout(
            sp3_juste(), "Paiement d'une facture par lien : 0,20 € HT par paiement, en plus des frais de Stripe"), 'WBj'),
         [r'WBj-C7 : texte de bulle du relevé']),
        ('citation-morte', lambda b: ecrire(b, SP3, re.sub(r'(developpement\.md</code>) l\. 36', r'\1 l. 35', sp3_juste()), 'WBj'),
         [r'WBj-C7 : « developpement.md l. 35 » est encore dans la bande', r'WBj-C7 : cite developpement.md l. 35, ligne vide']),
        ('ecran-copie-du-modele', lambda b: ecrire(b, EM, lire(EM_MODELE)),
         [r'WBd EM-C1 : écran nouveau identique à son modèle']),
        ('ecran-sans-nouvel-ecran', lambda b: ecrire(b, EM, em_juste().replace(
            '<b class="marque marque--nouveau">Nouvel écran</b>', '<b>Ajout</b>', 1)),
         [r'WBd EM-C1 : la bande ne commence pas par la ligne « Nouvel écran »']),
        ('ecran-formule', lambda b: ecrire(b, EM, visible_ajout(em_juste(), 'Votre formule Étendue reste la même.')),
         [r'WBd EM-C1 : ancien nom de formule à l.écran : « Votre formule »']),
        ('page-formule', lambda b: ecrire(b, SP3, visible_ajout(sp3_juste(), "Tout ce qu'a l'Étendue, plus la comptabilité générale."), 'WBj'),
         [r"WBj-C7 : ancien nom de formule à l.écran : « l'Étendue »"]),
        ('page-prix-entier', lambda b: ecrire(b, SP3, visible_ajout(sp3_juste(), 'Abonnement : 45 € HT par mois'), 'WBj'),
         [r'WBj-C7 : montant 45,00 nouveau sur la page']),
        ('b-formule-sans-consigne', lambda b: ecrire(b, SP3, visible_ajout(lire(SP3), "Tout ce qu'a l'Étendue."), 'WBj', avant=False),
         [r"WBj-C7 : texte à changer sans consigne, ancien nom de formule : « ….*l'Étendue"]),
        ('b-prix-sans-consigne', lambda b: ecrire(b, SP3, visible_ajout(lire(SP3), 'Abonnement : 25 € HT par mois'), 'WBj', avant=False),
         [r'WBj-C7 : texte à changer sans consigne, prix « 25 € HT » ni des règles']),
        ('magasin', lambda b: ecrire(b, SP3, visible_ajout(sp3_juste(), 'Votre magasin'), 'WBj'),
         [r'SP3-facture-electronique : le mot « magasin » à l.écran']),
        ('citation-hors-bande', lambda b: ecrire(b, SP3, visible_ajout(sp3_juste(), 'Voir abonnements.md l. 19'), 'WBj'),
         [r'SP3-facture-electronique : citation de règle ou de question à l.écran']),
        ('images-vieilles', lambda b: ecrire(b, SP3, sp3_juste(), 'WBj', vieilles=True),
         [r'SP3-facture-electronique : image clair-1280 plus vieille que la page']),
        ('page-identique', lambda b: ecrire(b, SP3, lire(SP3), 'WBj'),
         [r'WBj-C7 : page identique à sa copie avant']),
        ('ecran-texte-manquant', lambda b: ecrire(b, EM, em_juste().replace('Ajouter « Stockage »', 'Ajouter')),
         [r'WBd EM-C1 : « Ajouter « Stockage » » n.est pas sur l.écran nouveau']),
        ('ecran-montant-invente', lambda b: ecrire(b, EM, visible_ajout(em_juste(), 'Total : 12,34 €')),
         [r'WBd EM-C1 : montant 12,34 sur l.écran nouveau']),
        ('ecran-sans-bande-citee', lambda b: ecrire(b, EM, em_juste().replace('(place-des-documents.md l. 21)', '')),
         [r'WBd EM-C1 : la bande ne cite pas la règle de l.écran']),
    ]
    if menu_e:
        def menu_faux(b):
            s = lire(menu_e['chemin'])
            m = re.search(r'(<aside\b[^>]*class="annotation"[^>]*>.*?)(</ul>|</ol>)', s, re.S)
            ligne = '<li><b>Changé</b> · %s</li>' % menu_e['ligne_changee_proposee'][0][len('Changé · '):]
            ecrire(b, menu_e['chemin'], s[:m.end(1)] + ligne + s[m.end(1):] if m else s + ligne, menu_lot)
        faux.append(('menu-sans-caisse', menu_faux, [re.escape(menu_e['id']) + r' : menu différent du menu cible',
                                                     re.escape(menu_e['id']) + r' : « Caisse » n.est pas en tête de « Ventes »']))
    if fig_c:
        faux.append(('figee-changee', lambda b: ecrire(b, fig_c, lire(fig_c).replace('</body>', '<p>changé</p></body>'), avant=False, images=False),
                     [re.escape(fig_id) + r' : la variante figée .* a changé']))
    for nom, faire, attendus in faux:
        base = preparer(nom)
        avec_empreintes(base)
        faire(base)
        code, sortie = lancer(base)
        tout = '\n'.join(problemes(sortie))
        manquent = [a for a in attendus if not re.search(a, tout)]
        noter(nom, not manquent and code == 1, ('attendu trouvé : %s' % '; '.join(attendus)) if not manquent else
              'manque %s ; lignes : %s' % (manquent, tout[:700]))

    # 2 bis. Consignes et calculs faussés (copies des lots ou de calculs-vague-b.json, jamais les fichiers eux-mêmes), chacun seul.
    def ajoute_app(ident, texte):
        return lambda d: entree_de(d, ident)['doit_apparaitre'].append({'texte': texte})

    def ecran_de(d, lot_nom, ident):
        return [x for x in d[lot_nom]['ecrans_nouveaux'] if x['id'] == ident][0]

    def ecran_lien(d):
        x = json.loads(json.dumps(ecran_de(d, 'WBf', 'W30-PEL-ZERO')))
        x['id'] = 'W30-ESSAI-LIEN'
        x['chemin'] = 'images-module-23/E23.3-essai-page-du-lien.html'
        x['doit_apparaitre'] = x['doit_apparaitre'] + ['Commission de PILIQI : 0,22 €']
        d['WBf']['ecrans_nouveaux'].append(x)

    def place_fausse(d):
        x = ecran_de(d, 'WBi', 'W30-FIN-STOCKAGE')
        x['doit_apparaitre'] = ["« Stockage » a pris fin : vos documents déposés occupent 1,4 Go pour 1 Go compris ; vos dépôts sont "
                                "refusés."] + x['doit_apparaitre'][1:]

    def morte_oubliee(d):
        e = entree_de(d, 'WBa-C5')
        e['bande_doit_disparaitre'] = [b for b in e['bande_doit_disparaitre'] if b['texte'] != 'api-et-webhooks.md l. 21']
        e['bande_doit_apparaitre'] = [b for b in e['bande_doit_apparaitre'] if b['texte'] != 'api-et-webhooks.md l. 16']

    def juste_morte(d):
        e = entree_de(d, 'WBa-C5')
        for b in e['bande_doit_disparaitre']:
            if b['texte'] == 'api-et-webhooks.md l. 21':
                b['consigne'] = b['consigne'].replace('par « api-et-webhooks.md l. 16 »', 'par « api-et-webhooks.md l. 99 »')

    def morte_vivante(d):
        e = entree_de(d, 'WBa-C5')
        e['bande_doit_disparaitre'].append({'texte': 'abonnements-formules.md l. 19', 'consigne': (
            'citation morte au commit a38cd995 (« abonnements-formules.md l. 19 », ligne vide ou au-delà de la fin du fichier) : la '
            'remplacer, dans cette ligne, par « abonnements-formules.md l. 54 » (questions.md Q60)')})

    def versement_faux(c):
        cas_de(c, 'VERS-7Q2F-1202')['versement']['frais_de_stripe'] = '28,60 €'

    def ajoute_ecran(lot_nom, ident, texte):
        def f(d):
            x = ecran_de(d, lot_nom, ident)
            x['doit_apparaitre'] = x['doit_apparaitre'] + [texte]
        return f

    def ancienne_bulle(d):
        entree_de(d, 'WBa-C1')['html_doit_contenir'] = [
            {'texte': t['texte'].replace('0,22 € TTC pour PILIQI', '0,20 € HT pour PILIQI')}
            for t in entree_de(d, 'WBa-C1')['html_doit_contenir']]

    def retire_app(lot_nom, ident, texte):
        def f(d):
            x = ecran_de(d, lot_nom, ident)
            x['doit_apparaitre'] = [t for t in x['doit_apparaitre'] if t != texte]
        return f

    def place_ecran(indice, texte):
        def f(d):
            ecran_de(d, 'WBa', 'W30-PLACE-PLEINE')['doit_apparaitre'][indice] = texte
        return f

    def glissee_oubliee(d):
        e = entree_de(d, 'WBi-C11')
        e['bande_doit_disparaitre'] = [b for b in e['bande_doit_disparaitre']
                                       if b['texte'] != 'abonnements-formules.md l. 36 (le bon de commande est dans chaque formule)']

    def html_lr(d):
        entree_de(d, 'WBb-C8')['html_doit_contenir'] = [{'texte': 'Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe.'}]

    def sans_manquer(d):
        ecran_de(d, 'WBi', 'C23')['doit_manquer'] = []

    def raison_titre(d):
        entree_de(d, 'WBi-C3')['raison'] += ' ; guichet-unique-oss.md l. 12'

    def donnees_ht(c):
        cas_de(c, 'HT-FACTURES-ANNEE')['donnees']['nombre_de_l_annee_apres'] = 300

    tour2 = [
        ('b-place-panneau', ajoute_app('WBi-C11', 'Il reste 0 Mo ; cet envoi pèse 4,2 Mo.'), None,
         [r'WBi-C11 : la place dans le panneau d.un établissement \(« Il reste 0 Mo »\)']),
        ('b-place-inclus', place_ecran(0, '1,2 Go utilisés sur 1 Go inclus'), None,
         [r'WBa W30-PLACE-PLEINE : texte de la place ou de la fin du lien qui n.est pas celui de sa règle : « 1,2 Go utilisés sur 1 Go '
          r'inclus »']),
        ('b-place-negative', place_ecran(1, '-0,2 Go restant'), None, [r'WBa W30-PLACE-PLEINE : place négative « -0,2 Go »']),
        ('b-lr-bulle', html_lr, None, [r'WBb-C8 : commission montrée à Logistique Rivage']),
        ('b-lr-place', ajoute_app('WBa-C11', '3,1 Go utilisés sur 1 Go compris'), None,
         [r'WBa-C11 : « 1 Go compris » pour Logistique Rivage, dont le forfait propre comprend 5 Go']),
        ('b-fiche-montant', ajoute_app('WBh-C11', '255,00 €'), None,
         [r'WBh-C11 : montant ou place utilisée sur la fiche d.une société vue par l.éditeur']),
        ('b-plafond-faux', ajoute_app('WBa-C9', 'Plafond de 78 € HT par mois'), None,
         [r'WBa-C9 : « Plafond de 78 € HT par mois » : le plafond de la règle est 79 € HT']),
        ('b-490', ajoute_app('WBh-C8', 'au plus 490 factures en plus par mois'), None,
         [r'WBh-C8 : nombre de factures d.avant la carte « 490 »']),
        ('b-ht-mois', ajoute_app('WBa-C13', 'Vos factures ce mois-ci : 16 sur 20 au 24/11/2027'), None,
         [r'WBa-C13 : société payée à l.année, factures comptées au mois']),
        ('b-ht-annee-faux', ajoute_app('WBa-C13', "Vos factures de l'année : 192 sur 250 au 21/09/2027"), None,
         [r'WBa-C13 : nombre de l.année 250']),
        ('b-glissee', glissee_oubliee, None,
         [r'WBi-C11 : bande, « .*abonnements-formules\.md l\. 36 \(le bon de commande.* » : abonnements-formules\.md l\. 36 ne dit pas '
          r'le bon de commande']),
        ('b-l91-oublie', retire_app('WBh', 'W30-A-TRAITER', "Vérifiez-les à l'onglet « Commissions » avant tout remboursement."), None,
         [r'WBh W30-A-TRAITER : cite administration-de-l-editeur\.md l\. 91 sans faire montrer « Vérifiez-les']),
        ('b-trop-retenu', ajoute_ecran('WBc', 'W30-PDF-COMMISSIONS', 'Trop retenu à rendre : 0,00 €'), None,
         [r'WBc W30-PDF-COMMISSIONS : ancien texte de la commission à montrer \(« Trop retenu']),
        ('b-ancienne-bulle', ancienne_bulle, None,
         [r'WBa-C1 : ancien texte de la commission à montrer \(« 0,20 € HT pour PILIQI »\)']),
        ('b-panneau-sans-manquer', sans_manquer, None,
         [r'WBi C23 : écran du panneau d.un établissement sans « doit_manquer »']),
        ('b-citation-titre', raison_titre, None, [r'WBi-C3 : cite guichet-unique-oss\.md l\. 12, un titre']),
        ('a-recalcul-ht-annee', None, donnees_ht,
         [r'recalcul : HT-FACTURES-ANNEE, « nombre_de_l_annee_apres » 300, 305 au recalcul']),
        ('a-recalcul-toutes', None, lambda c: cas_de(c, 'COM-NOV-TOUTES').update({'ttc': '18,07 €'}),
         [r'recalcul : COM-NOV-TOUTES, ttc 18,07 € dans calculs-vague-b\.json, 18,04 € au recalcul']),
        ('a-recalcul-com-nov', None, lambda c: cas_de(c, 'ME-COM-NOV').update({'ht': '11,40 €'}),
         [r'recalcul : ME-COM-NOV, ht 11,40 € dans calculs-vague-b\.json, 10,83 € au recalcul']),
        ('a-recalcul-avoir', None, lambda c: cas_de(c, 'ME-AVOIR-COM').update({'tva': '−0,05 €'}),
         [r'recalcul : ME-AVOIR-COM, tva −0,05 € dans calculs-vague-b\.json, −0,04 € au recalcul']),
    ]

    consignes_fausses = [
        ('b-formule-consigne', ajoute_app('WBa-C5', 'Formule Essentielle'), None,
         [r'WBa-C5 : consigne qui montre un ancien nom de formule : « Formule Essentielle »']),
        ('b-ppl-20-consigne', lambda d: entree_de(d, 'WBb-C7')['ce_qui_change'].append(
            'Ajouter la case « Paiement par lien » à 20 € HT par mois.'), None,
         [r'WBb-C7 : consigne qui vend « Paiement par lien » à 20 €']),
        ('b-commission-page-societe', ajoute_app('WBa-C5', 'Chaque paiement réussi : 0,22 € TTC retenus par Stripe pour PILIQI, en plus des frais de Stripe.'), None,
         [r'WBa-C5 : texte de la page « Paiement en ligne » sur images-module-24/N24\.1-abonnement-actif\.html']),
        ('b-commission-autre-page', ajoute_app('WBg-C8', 'Chaque paiement réussi : 0,22 € TTC retenus par Stripe pour PILIQI, en plus des frais de Stripe.'), None,
         [r'WBg-C8 : texte de la page « Paiement en ligne » sur images-module-23/N23\.11-compte-stripe-refuse\.html']),
        ('b-case-ailleurs', ajoute_app('WBf-C4', "J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, "
                                                 "0,22 € TTC, en plus de ses propres frais."),
         None, [r'WBf-C4 : case de la commission sur images-module-23/N23\.1-compte-branche\.html']),
        ('b-bulle-ailleurs', ajoute_app('WBf-C4', 'Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe.'), None,
         [r'WBf-C4 : texte de la bulle de la commission sur images-module-23/N23\.1-compte-branche\.html']),
        ('b-commission-page-du-lien', ecran_lien, None,
         [r'WBf W30-ESSAI-LIEN : la commission sur images-module-23/E23\.3-essai-page-du-lien\.html']),
        ('b-place-texte-faux', place_fausse, None,
         [r'WBi W30-FIN-STOCKAGE : texte de la place ou de la fin du lien qui n.est pas celui de sa règle']),
        ('b-citation-morte-oubliee', morte_oubliee, None,
         [r'WBa-C5 : citation morte « api-et-webhooks\.md l\. 21 » de la bande, que l.entrée ne remplace pas']),
        ('b-citation-juste-morte', juste_morte, None, [r'WBa-C5 : cite api-et-webhooks\.md l\. 99, au-delà de sa fin']),
        ('b-citation-dite-morte-vivante', morte_vivante, None,
         [r'WBa-C5 : « abonnements-formules\.md l\. 19 » donnée comme citation morte, mais vivante']),
        ('a-recalcul-plafond', None, lambda c: cas_de(c, 'ME-PRIX-FICTIF').update({'ht': '250,00 €'}),
         [r'recalcul : ME-PRIX-FICTIF, ht 250,00 € dans calculs-vague-b\.json, 258,00 € au recalcul']),
        ('a-recalcul-annee', None, lambda c: cas_de(c, 'HT-ANNEE').update({'par_mois': '67,00 €'}),
         [r'recalcul : HT-ANNEE, par_mois 67,00 € dans calculs-vague-b\.json, 67,15 € au recalcul']),
        ('a-recalcul-versement', None, versement_faux,
         [r'recalcul : VERS-7Q2F-1202, versement « frais_de_stripe » 28,60 €, 27,28 € au recalcul']),
    ] + tour2
    for nom, ch_lots, ch_calc, attendus in consignes_fausses:
        base = preparer(nom)
        avec_empreintes(base)
        if ch_lots:
            lots_copies(base, ch_lots)
        if ch_calc:
            calculs_copie(base, ch_calc)
        code, sortie = lancer(base, lots=bool(ch_lots), calculs=bool(ch_calc))
        tout = '\n'.join(problemes(sortie))
        manquent = [a for a in attendus if not re.search(a, tout)]
        noter(nom, not manquent and code == 1, ('attendu trouvé : %s' % '; '.join(attendus)) if not manquent else
              'manque %s ; lignes : %s' % (manquent, tout[:700]))
    # les copies justes des lots et des calculs ne font sortir aucune ligne
    base = preparer('copies-justes')
    avec_empreintes(base)
    lots_copies(base, lambda d: None)
    calculs_copie(base, lambda c: None)
    code, sortie = lancer(base, lots=True, calculs=True)
    noter('copies-justes', not problemes(sortie), 'A à E vides avec les copies telles quelles des lots et des calculs (%d ligne(s))'
          % len(problemes(sortie)))

    # 2 ter. Écran C23 dessiné : le refus dans le panneau, sans chiffre de la place (juste), puis avec (faux).
    base = preparer('c23-juste')
    avec_empreintes(base)
    ecrire(base, C23, c23(False))
    code, sortie = lancer(base)
    lignes_c23 = [p_ for p_ in problemes(sortie) if 'C23 ' in p_ + ' ' and ('panneau' in p_ or 'ne doit pas le montrer' in p_)]
    noter('c23-juste', not lignes_c23, 'aucune ligne de la place du panneau pour C23 sans chiffre' if not lignes_c23 else
          ' | '.join(lignes_c23)[:600])
    base = preparer('c23-chiffres')
    avec_empreintes(base)
    ecrire(base, C23, c23(True))
    code, sortie = lancer(base)
    tout = '\n'.join(problemes(sortie))
    attendus = [r'WBi C23 : la place dans le panneau d.un établissement \(« Il reste 2,1 Mo »\)',
                r'WBi C23 : « Il reste » est sur l.écran, qui ne doit pas le montrer']
    manquent = [a for a in attendus if not re.search(a, tout)]
    noter('c23-chiffres', not manquent and code == 1, ('attendu trouvé : %s' % '; '.join(attendus)) if not manquent else
          'manque %s ; lignes : %s' % (manquent, tout[:700]))

    # 3. Retrait simulé : la page retirée absente, les documents qui la nomment inchangés.
    base = preparer('retrait')
    avec_empreintes(base)
    code, sortie = lancer(base, absentes=[RETIREE])
    d = section(sortie, 'D')
    noter('retrait-documents', 'images-module-05/index.html : lie encore la page retirée' in d and 'LISEZMOI-ECH-W2.md l. 18' in d,
          'D signale l\'index du module 05 et la ligne 18 du LISEZMOI-ECH-W2' if 'LISEZMOI-ECH-W2.md' in d else d[:600])
    noter('retrait-F', '== F. Reste à retirer (coordinateur) : 0 page(s)' in sortie, 'F à 0 quand la page est absente')

    # 4. Rapport des captures absent : E le dit.
    base = preparer('sans-rapport')
    avec_empreintes(base)
    shutil.rmtree(base + 'rapports/ECH-WBj')
    ecrire(base, SP3, sp3_juste(), 'WBj')
    code, sortie = lancer(base)
    noter('sans-rapport', 'WBj : page dessinée, mais dessin-1d/ECH-WBj/rapport-cumule.json absent' in section(sortie, 'E'),
          'E signale le rapport absent')

    # 5. Option --lot : code 2 pour un lot inconnu.
    r = subprocess.run(['flock', VERROU, 'python3', '-I', PORTE, '--lot', 'WBz', '--sortie', ICI + 'cas/o-lot-inconnu.txt',
                        '--empreintes', ICI + 'cas/empreintes-lot-inconnu.json'], capture_output=True, text=True, timeout=900)
    noter('lot-inconnu', r.returncode == 2, 'code %d' % r.returncode)

    open(ICI + 'o-essai.txt', 'w', encoding='utf-8').write('\n'.join(journal) + '\n%d échec(s)\n' % echecs)
    print('\n'.join(journal))
    print('%d échec(s)' % echecs)
    return 1 if echecs else 0


if __name__ == '__main__':
    sys.exit(main())
