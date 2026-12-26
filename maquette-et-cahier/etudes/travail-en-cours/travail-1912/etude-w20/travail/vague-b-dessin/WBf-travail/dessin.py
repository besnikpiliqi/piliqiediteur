# Dessin du lot WBf (vague B). Rejouable : repart des copies « avant ».
import json, os, re, shutil

W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
lot = json.load(open(W + '/lots/WBf.json', encoding='utf-8'))
AVANT = W + '/travail/vague-b-dessin/avant/WBf/'
os.makedirs(AVANT, exist_ok=True)

E = lot['pages_a_corriger']
for e in E:
    d = AVANT + e['chemin'].replace('/', '__')
    if not os.path.exists(d):
        shutil.copy2(EC + e['chemin'], d)


def ecrit(chemin, contenu):
    if not os.path.exists(chemin) or open(chemin, encoding='utf-8').read() != contenu:
        with open(chemin, 'w', encoding='utf-8') as h:
            h.write(contenu)


def une_fois(s, ancien, neuf, ctx):
    c = s.count(ancien)
    assert c == 1, (ctx, ancien[:80], c)
    return s.replace(ancien, neuf)


ASIDE = re.compile(r'<aside\b[^>]*class="annotation"[^>]*>.*?</aside>', re.S)


def decoupe(s, ctx):
    m = ASIDE.findall(s)
    assert len(m) == 1, (ctx, len(m))
    i = s.index(m[0])
    return s[:i], m[0], s[i + len(m[0]):]


ref = open(EC + 'images-module-1d/REF-8-menu-responsable-panneau-de-montreuil.html', encoding='utf-8').read()
panier = re.search(r'<button\b[^>]*>(<svg\b(?:(?!</svg>).)*</svg>)<span class="nl">Caisse</span></button>', ref, re.S).group(1)


def ajoute_caisse(s, ctx):
    motif = re.compile(r'(<div class="ng">Ventes</div>)(<button\b[^>]*>)<svg\b(?:(?!</svg>).)*</svg><span class="nl">Clients</span></button>', re.S)
    m = motif.findall(s)
    assert len(m) == 1, (ctx, 'menu', len(m))
    mm = motif.search(s)
    bouton = mm.group(2)
    assert '"t":"clients"' in bouton and ' on"' not in bouton, (ctx, bouton)
    neuf = bouton.replace('"t":"clients"', '"t":"caisse"') + panier + '<span class="nl">Caisse</span></button>'
    return s[:mm.start(2)] + neuf + s[mm.start(2):]


METRO = 'Chaque paiement réussi : 0,22 € TTC retenus par Stripe pour PILIQI, en plus des frais de Stripe.'
SANS_TVA = 'Chaque paiement réussi : 0,22 € retenus par Stripe pour PILIQI, sans TVA, en plus des frais de Stripe.'
ZERO = 'Aucune commission pour PILIQI.'
CASE = 'J’accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, 0,22 € TTC, en plus de ses propres frais.'
FIN = 'Stripe vous facture ses frais ; ils ne s’ajoutent jamais au montant que paie votre client.'

CHOIX = ('<div class="choix-motif"><label class="choix-motif__option" for="commission-acceptee">'
         '<input type="checkbox" name="commission-acceptee" id="commission-acceptee" value="1"%s>'
         '<span>' + CASE + '</span></label></div>')


def cartes(titres):
    """À 390 px, chaque ligne du tableau se lit en entier, sans défilement de côté ; rien ne change au-dessus de 640 px."""
    regles = ''.join('.pg-tw .pg-t td:nth-child(%d)::before{content:"%s"}' % (i + 1, t) for i, t in enumerate(titres))
    return ('<style>@media (max-width:640px){.pg-tw .pg-t,.pg-tw .pg-t tbody,.pg-tw .pg-t tr{display:block;width:100%;min-width:0}'
            '.pg-tw .pg-t thead{display:none}.pg-tw .pg-t tr{padding:10px 4px;border-bottom:1px solid var(--ln)}'
            '.pg-tw .pg-t td{display:flex;justify-content:space-between;align-items:baseline;gap:14px;padding:3px 8px;border:0;'
            'text-align:right;white-space:normal}.pg-tw .pg-t td::before{flex:none;text-align:left;font-size:13px;'
            'font-weight:600;color:var(--tx)}' + regles + '}</style>')


def corrige(e):
    s = open(AVANT + e['chemin'].replace('/', '__'), encoding='utf-8').read()
    ident = e['id']
    tete, bande, corps = decoupe(s, ident)
    fenetre_case = ident in ('WBf-C25', 'WBf-C26')

    # texte
    suite = '' if fenetre_case else ' ' + METRO
    if fenetre_case:
        corps = une_fois(corps, 'PILIQI ne le touche jamais et ne prend rien dessus.', 'PILIQI ne le touche jamais.', ident)
    else:
        corps = une_fois(corps, 'PILIQI ne le touche jamais et ne prend rien dessus. ' + FIN,
                         'PILIQI ne le touche jamais. ' + FIN + suite, ident)

    # menu
    if ident != 'WBf-C36':
        corps = ajoute_caisse(corps, ident)

    # versements
    if ident in ('WBf-C19', 'WBf-C20'):
        corps = une_fois(corps, '<th class="r">Frais</th>',
                         '<th class="r">Frais de Stripe</th><th class="r">Commission de PILIQI</th>', ident)
        for frais, stripe, commission in (('28,60 €', '27,28 €', '1,32 €'), ('19,30 €', '18,42 €', '0,88 €'),
                                          ('11,80 €', '11,36 €', '0,44 €')):
            corps = une_fois(corps, '<td class="r">%s</td>' % frais,
                             '<td class="r">%s</td><td class="r">%s</td>' % (stripe, commission), ident)

    tableau = {'WBf-C19': ['Référence', 'Date', 'Net versé', 'Frais de Stripe', 'Commission de PILIQI', 'Affectation à la banque'],
               'WBf-C20': ['Référence', 'Date', 'Net versé', 'Frais de Stripe', 'Commission de PILIQI', 'Affectation à la banque'],
               'WBf-C23': ['Date et heure', 'Type', 'Facture', 'Montant', 'Traitement'],
               'WBf-C24': ['Date et heure', 'Type', 'Facture', 'Montant', 'Traitement']}.get(ident)
    if tableau:
        tete = une_fois(tete, '</head>', cartes(tableau) + '</head>', ident)

    # case de la connexion
    if fenetre_case:
        corps = une_fois(corps, 'et vérifie qu’il est au nom de votre société.</p></div>',
                         'et vérifie qu’il est au nom de votre société.</p>' + CHOIX % '' + '</div>', ident)
        corps = une_fois(corps, '<a class="bouton bouton--principal" href="#">Continuer vers Stripe</a>',
                         '<button class="bouton bouton--principal" type="button" disabled>Continuer vers Stripe</button>', ident)

    # bande
    for li in re.findall(r'<li>(?:(?!</li>).)*</li>', bande, re.S):
        if '<b>Retiré</b> · « Caisse »' in li:
            bande = une_fois(bande, li, '', ident)
        elif 'ne prend rien dessus' in li:
            assert ident == 'WBf-C37', ident
            bande = une_fois(bande, li,
                             '<li><b>Changé</b> · Texte d’introduction de la page : paiement par carte bancaire, Apple Pay et '
                             'Google Pay compris, et argent versé directement sur le compte Stripe de SAS Mobile Express, que '
                             'PILIQI ne touche jamais (integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; '
                             'donnees-fixes-des-images.md l. 170 (QM99) ; commission-paiement-en-ligne.md l. 28).</li>', ident)
    lignes = ''.join('<li><b>Changé</b> · %s</li>' % x.split('Changé · ', 1)[1] for x in e['ligne_changee_proposee'])
    bande = une_fois(bande, '</ul></aside>', lignes + '</ul></aside>', ident)
    return tete + bande + corps


for e in E:
    if e['sorte'] == 'index':
        continue
    ecrit(EC + e['chemin'], corrige(e))

# ------------------------------------------------------------------ écrans nouveaux
BRANCHE = open(EC + 'images-module-1d/images-module-23-N23.1-compte-branche.html', encoding='utf-8').read()
FENETRE = open(EC + 'images-module-1d/images-module-23-N23.6-fenetre-brancher-le-compte.html', encoding='utf-8').read()


def bande_neuve(bande, lignes, ctx):
    i = bande.index('<ul class="annotation__liste">') + len('<ul class="annotation__liste">')
    return bande[:i] + ''.join(lignes) + '</ul></aside>'


def titre(s, t, ctx):
    assert len(re.findall(r'<title>.*?</title>', s)) >= 1, ctx
    return re.sub(r'<title>.*?</title>', lambda m: '<title>%s · PILIQI</title>' % t, s, count=1)


def nouveau(li):
    return '<li><b class="marque marque--nouveau">Nouvel écran</b> · %s</li>' % li


def ajout(li):
    return '<li><b>Ajout</b> · %s</li>' % li


def carte_societe(corps, societe, etab, connecte, ctx):
    """La carte d'un établissement qui se sert du compte de la société (forme de N23.9)."""
    corps = une_fois(corps, 'sur le compte de %s · %s chez Stripe' % ('Mobile Express', 'Montreuil · Croix-de-Chavaux'),
                     'sur le compte Stripe de ' + societe, ctx)
    corps = une_fois(corps, 'Compte de Mobile Express · Montreuil · Croix-de-Chavaux, au nom de SAS Mobile Express',
                     'Compte de la société %s, connecté dans Intégrations de l’espace de la société' % societe, ctx)
    corps = une_fois(corps, '15/11/2027 à 09:02 par S. Haddad', connecte, ctx)
    corps = une_fois(corps, 'Ce compte se connecte, se coupe et se reconnecte dans Intégrations, dans l’espace de la société.',
                     'Un autre compte Stripe pour cet établissement se connecte dans Intégrations, dans l’espace de la société.',
                     ctx)
    return corps


# Cayenne
tete, bande, corps = decoupe(BRANCHE, 'cayenne')
corps = une_fois(corps, METRO, SANS_TVA, 'cayenne')
corps = carte_societe(corps, 'SAS Mobile Express', 'Cayenne · Centre', '22/11/2027 à 10:05 par S. Haddad', 'cayenne')
corps = une_fois(corps, '<span class="tav">MT</span>', '<span class="tav">CA</span>', 'cayenne')
corps = corps.replace('MOBILE EXPRESS · MTR', 'MOBILE EXPRESS · CAY').replace('"g":"MTR"', '"g":"CAY"')
corps = corps.replace('Montreuil · Croix-de-Chavaux', 'Cayenne · Centre')
bande = bande_neuve(bande, [
    nouveau('« Paiement en ligne » d’un établissement sans TVA (Cayenne) : Cayenne · Centre, en Guyane, dit la commission sans TVA '
            '(commission-paiement-en-ligne.md l. 28 ; ecrans.md l. 96).'),
    ajout('« ' + SANS_TVA + ' » : aucune TVA en Guyane sur la commission (commission-paiement-en-ligne.md l. 25 ; '
          'commission-paiement-en-ligne.md l. 28).'),
    ajout('Cayenne · Centre n’a pas son propre compte : il se sert du compte Stripe de la société '
          '(integrations-et-paiement-en-ligne.md l. 23).'),
    ajout('Refus : un administrateur n’a pas l’entrée « Paiement en ligne » ; il lit l’état du compte à la page « Intégrations » '
          'quand il y a accès (ecrans.md l. 96).'),
], 'cayenne')
s = titre(tete + bande + corps, 'Paiement en ligne · Cayenne · Centre', 'cayenne')
ecrit(EC + 'images-module-23/N23.1-compte-branche-cayenne.html', s)

# Logistique Rivage, forfait propre à 0 €
tete, bande, corps = decoupe(BRANCHE, 'zero')
corps = une_fois(corps, METRO, ZERO, 'zero')
corps = carte_societe(corps, 'SAS Logistique Rivage', 'Lyon · Vaise', '04/01/2028 à 09:12 par C. Delmas', 'zero')
corps = une_fois(corps, '<span class="tav">MT</span>', '<span class="tav">LY</span>', 'zero')
corps = corps.replace('MOBILE EXPRESS · MTR', 'LOGISTIQUE RIVAGE · LYV').replace('"g":"MTR"', '"g":"LYV"')
corps = corps.replace('Mobile Express · Montreuil · Croix-de-Chavaux', 'Logistique Rivage · Lyon · Vaise')
corps = corps.replace('Montreuil · Croix-de-Chavaux', 'Lyon · Vaise')
corps = corps.replace('title="S. Haddad · Propriétaire · SAS Mobile Express">SH</span>',
                      'title="C. Delmas · Propriétaire · SAS Logistique Rivage">CD</span>')
corps = une_fois(corps, '<b>S. Haddad</b><small>Propriétaire · SAS Mobile Express</small>',
                 '<b>C. Delmas</b><small>Propriétaire · SAS Logistique Rivage</small>', 'zero')
# Aucune activité « Occasions » connue pour cette société de logistique : ni le groupe ni le livre de police.
motif = re.compile(r'<div class="ng">Occasions</div><button\b[^>]*><svg\b(?:(?!</svg>).)*</svg><span class="nl">Livre de police</span></button>', re.S)
assert len(motif.findall(corps)) == 1
corps = motif.sub('', corps)
for interdit in ('Haddad', 'Mobile Express', 'MOBILE', 'Montreuil', 'MTR', '0,22'):
    assert interdit not in corps, ('zero', interdit)
bande = bande_neuve(bande, [
    nouveau('« Paiement en ligne » sans commission (forfait propre à 0 €) : Lyon · Vaise, établissement de SAS Logistique Rivage, '
            'dit qu’aucune commission n’est due (commission-paiement-en-ligne.md l. 28 ; commission-paiement-en-ligne.md l. 27).'),
    ajout('« ' + ZERO + ' » : la commission du forfait propre de la société est à 0 €, et aucune commission ne naît '
          '(commission-paiement-en-ligne.md l. 22 ; commission-paiement-en-ligne.md l. 28).'),
], 'zero')
s = titre(tete + bande + corps, 'Paiement en ligne sans commission', 'zero')
assert '0,22' not in s
ecrit(EC + 'images-module-23/N23.1-compte-branche-sans-commission.html', s)

# Case cochée
tete, bande, corps = decoupe(FENETRE, 'case')
corps = une_fois(corps, CHOIX % '', CHOIX % ' checked', 'case')
corps = une_fois(corps, '<button class="bouton bouton--principal" type="button" disabled>Continuer vers Stripe</button>',
                 '<a class="bouton bouton--principal" href="#">Continuer vers Stripe</a>', 'case')
bande = bande_neuve(bande, [
    nouveau('Connexion du compte Stripe : case cochée : la commission de PILIQI acceptée, le bouton vers Stripe est actif '
            '(commission-paiement-en-ligne.md l. 28 ; integrations-et-paiement-en-ligne.md l. 31).'),
    ajout('La case « ' + CASE + ' » se coche avant d’aller chez Stripe, sous un jeton unique, et l’acceptation s’inscrit au '
          'journal d’audit de la société (commission-paiement-en-ligne.md l. 28).'),
    ajout('Case décochée : le bouton « Continuer vers Stripe » reste grisé (commission-paiement-en-ligne.md l. 28).'),
    ajout('Avec une commission à 0 € (forfait propre), aucune case (commission-paiement-en-ligne.md l. 28).'),
], 'case')
s = titre(tete + bande + corps, 'Connecter le compte Stripe : case cochée', 'case')
ecrit(EC + 'images-module-23/N23.6-fenetre-brancher-case-cochee.html', s)

# ------------------------------------------------------------------ index du module 23
s = open(AVANT + 'images-module-23__index.html', encoding='utf-8').read()


def vignette(nom, h3, texte, alt):
    fig = lambda t, w, lib: ('      <figure><div class="cadre"><img src="%s-%s-%d.webp" alt="%s, %s, %d px"></div>'
                             '<figcaption>%s · %d px</figcaption></figure>\n') % (nom, t, w, alt, t, w, lib, w)
    return ('  <section class="ecran" id="%s">\n'
            '    <div class="ecran__tete"><h3>%s</h3><span class="etiquette">Nouvel écran</span><span class="fichier">%s</span></div>\n'
            '    <p>%s <a href="%s.html">Ouvrir la page</a></p>\n'
            '    <div class="grille">\n%s%s    </div>\n'
            '    <div class="grille grille--telephone">\n%s%s    </div>\n'
            '  </section>\n') % (nom, h3, nom, texte, nom, fig('clair', 1280, 'Clair'), fig('sombre', 1280, 'Sombre'),
                                 fig('clair', 390, 'Clair'), fig('sombre', 390, 'Sombre'))


ajouts = (vignette('N23.1-compte-branche-cayenne', 'Paiement en ligne : établissement sans TVA (Cayenne)',
                   'Cayenne · Centre : la commission dite sans TVA, avec le compte Stripe de la société.',
                   'Paiement en ligne : établissement sans TVA')
          + vignette('N23.1-compte-branche-sans-commission', 'Paiement en ligne : sans commission',
                     'SAS Logistique Rivage, au forfait propre à 0 € : « Aucune commission pour PILIQI. ».',
                     'Paiement en ligne : sans commission')
          + vignette('N23.6-fenetre-brancher-case-cochee', 'Connexion du compte Stripe : case cochée',
                     'La fenêtre de connexion, la commission de PILIQI acceptée et le bouton vers Stripe actif.',
                     'Connexion du compte Stripe : case cochée'))
i = s.index('<section class="ecran" id="N23.1-compte-debranche">')
j = s.index('</section>\n', i) + len('</section>\n')
s = s[:j] + ajouts + s[j:]
ecrit(EC + 'images-module-23/index.html', s)
print('dessin fait')
