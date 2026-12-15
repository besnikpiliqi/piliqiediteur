
# ---- U16 API, webhooks et jetons retirés (décisions de l'éditeur du 15/12/2026)
API = 'api-et-webhooks.md l. 21 ; outillage.md l. 30 ; nouveau-piliqi.md l. 40 ; abonnements.md l. 35'
RX_RET_API = re.compile(r'^(images-module-22/(?:N22|R22|EM22|E22)\.|images-module-1[cd]/images-module-22-(?:N22|R22|EM22|E22)\.)')
TOUTES_PAGES = [x['page'] for x in PS['suivies']] + [x['page'] for x in PS['ecartees']]
RET_API = sorted(p for p in TOUTES_PAGES if RX_RET_API.match(p) and not p.split('/')[-1].startswith('depart-'))
TETE_API = re.compile(r'(API et webhooks|Console de l’API|Documentation de l’API v1|Vos jetons de l’API|Votre jeton de l’API|Webhook désactivé|'
                      r'Un jeton de l’API a été créé|jetons? de l’API|Saisie par l’API|Jetons Webhooks)')
RET_TXT = {}
for p in RET_API:
    m = TETE_API.search(ecran_txt(p))
    if not m:
        raise SystemExit('page de l’API sans texte de l’API à l’écran : ' + p)
    RET_TXT[p] = m.group(1)


def retirer(p, point, regles, quoi, tete):
    """Page retirée : une seule entrée « Retiré · page retirée », qui reprend les erreurs de la page et des changements prévus avant."""
    errs = [i for i, e in ERR.items() if e['page'] == p]
    for pg in [x for x in list(CH) if x == p or ORIGINE.get(x) == p]:
        for c in CH[pg]:
            errs += [i for i in c['erreurs'] if i not in errs]
        if pg != p:
            del CH[pg]
            FACON.pop(pg, None)
            ORIGINE.pop(pg, None)
    FACON[p] = ('retiree', 'page retirée : elle ne se redessine pas et ne se supprime pas ; la ligne « - Pages retirées … » qui la nomme s’écrit dans '
                'un LISEZMOI de son dossier (plan U, point %s), et pages.py l’écarte dès qu’elle est écrite' % point)
    CH[p] = [{'point': point, 'etiquette': 'Retiré', 'texte': 'Retiré · page retirée : « %s » et tout son écran (%s) → aucun écran ne la remplace ; la page '
              'reste dans son dossier, marquée retirée par la ligne de LISEZMOI du point %s' % (tete, quoi, point), 'regles': regles, 'erreurs': errs}]


for p in RET_API:
    retirer(p, 'U16', API, 'API publique, jetons ou webhooks, que l’éditeur ne retient pas', RET_TXT[p])
RETIREES_TOUTES = set(RETIREES) | set(RET_API)

MENU_API = ('l’entrée « API et webhooks » du menu → aucune entrée (les autres entrées gardent leur ordre) ; partout où l’écran la nomme encore '
            '(texte d’une page de référence d’un menu), elle s’ôte aussi')
SOURCE_API = [('Toutes Saisie manuelle Récupérée automatiquement (API) Créée par le livre de police',
               'Toutes Saisie manuelle Reçue par la plateforme agréée Créée par le livre de police'),
              ('ACH-MTR-2027-000087 Récupérée par API', 'ACH-MTR-2027-000087 Reçue par la plateforme agréée')]
REG_SOURCE = (API + ' ; facture-electronique.md l. 39 (import d’une facture reçue) ; comme F22.1-E9.6-factures-d-achat-recue-par-la-plateforme-agreee ; '
              'donnees-fixes-des-images.md l. 169')
for p in SUIV:
    if p in RETIREES_TOUTES or p.startswith('site-public/'):
        continue
    e = ecran_txt(p)
    if 'API et webhooks' in e:
        ajoute(p, 'U16', 'Retiré', MENU_API, API, [])
    for a, b in SOURCE_API:
        if a in e:
            ajoute(p, 'U16', 'Changé', '« %s » → « %s »' % (a, b), REG_SOURCE, [])
    m = re.search(r'(\S+ \S+), jetons de l’API et adresses de webhook, (acceptations des conditions)', e)
    if m:
        ajoute(p, 'U16', 'Retiré', '« %s, jetons de l’API et adresses de webhook, %s » → « %s, %s » (le fichier de « Télécharger mes données » ne liste plus '
               'de jeton ni d’adresse de webhook)' % (m.group(1), m.group(2), m.group(1), m.group(2)), API + ' ; connexion-et-securite.md l. 62', [])
# Bande : une ligne dit que l'API n'est plus retenue, sur chaque page qui change ou dont la bande parle de l'API
RX_BANDE_API = re.compile(r'\bAPI\b|[Ww]ebhook|Q22\.\d|jetons? de l.API')
LIGNE_API = ('Ajout · à la fin de la bande, une ligne dit que l’éditeur ne retient pas l’API publique ni ses webhooks (décision du 15/12/2026, Q22.1 close) : '
             'ce que les lignes d’avant disent de l’API, de ses jetons, de ses webhooks ou de api-et-webhooks.md ne vaut plus ; FAC-MTR-2027-000412 est émise '
             'à l’écran et ACH-MTR-2027-000087 est reçue par la plateforme agréée (données fixes l. 169) ; les lignes d’avant ne sont pas réécrites')
for p in SUIV:
    if p in RETIREES_TOUTES or p.startswith('site-public/'):
        continue
    if RX_BANDE_API.search(bande_txt(p)):
        pg = cible(p)[0]
        if pg in CH or p in CH:
            ajoute(p, 'U16', 'Ajout', LIGNE_API[len('Ajout · '):], API + ' ; donnees-fixes-des-images.md l. 169', [])
        else:
            ajoute(p, 'U16', 'Ajout', LIGNE_API[len('Ajout · '):], API + ' ; donnees-fixes-des-images.md l. 169', [])
# Galeries
GAL_API = {'images-module-22/index.html': ('l’entrée et la carte de chaque page retirée du dossier (N22, R22, EM22 et E22), avec leurs images, et les titres de '
                                           'sections qui restent vides → aucune entrée ; une phrase dit que l’éditeur ne retient pas l’API (15/12/2026) et que les '
                                           'pages retirées restent dans le dossier (LISEZMOI)'),
           'images-module-1c/index.html': ('les entrées et les cartes des trois copies retirées (images-module-22-N22.1-api-et-webhooks-compte-sans-acces, '
                                           '-N22.1-api-et-webhooks-vue-de-l-administrateur, -N22.3-creer-un-jeton-administrateur-365-jours) et de leurs pages '
                                           '« Tel qu’il est » → aucune entrée ; une phrase dit que ces copies sont retirées (LISEZMOI)'),
           'images-module-09/index.html': ('dans la description de E9.6, la valeur « Récupérée automatiquement (API) » de la colonne « Origine » → aucune : '
                                           'l’origine d’une facture reçue se lit « Reçue par la plateforme agréée »')}
for g, t in GAL_API.items():
    FACON[g] = ('galerie', 'galerie du dossier (pas un écran, aucune image) : corriger à sa place')
    CH[g].append({'point': 'U16', 'etiquette': 'Retiré', 'texte': 'Retiré · ' + t, 'regles': API, 'erreurs': []})
n_avant = len(re.findall(r'href="(?!depart-)[^"/]+\.html"', open(EC + 'images-module-22/index.html', encoding='utf-8').read()))
liens_22 = set(re.findall(r'href="((?!depart-)[^"/]+\.html)"', open(EC + 'images-module-22/index.html', encoding='utf-8').read()))
reste_22 = sorted(x for x in liens_22 if 'images-module-22/' + x not in RETIREES_TOUTES)
m86 = re.search(r'(\d+) pages, chacune en mode clair et sombre', ecran_txt('images-module-22/index.html'))
if m86:
    CH['images-module-22/index.html'].append({'point': 'U16', 'etiquette': 'Changé', 'texte': 'Changé · « %s pages, chacune en mode clair et sombre » → « %d pages, '
                                              'chacune en mode clair et sombre » (les %d pages qui restent : %s)' % (
                                                  m86.group(1), len(reste_22), len(reste_22), ', '.join(x[:-5] for x in reste_22)),
                                              'regles': API, 'erreurs': []})

# ---- U17 Stripe (décision de l'éditeur du 15/12/2026 ; QP1 à QP3)
STR = 'integrations-et-paiement-en-ligne.md l. 17 et l. 18 (QP2) ; outillage.md l. 30 ; donnees-fixes-des-images.md l. 170'
STRIPE_PAIRES = [
    ('PF Compte chez Prestataire de paiement (fictif)', 'ST Compte chez Stripe'),
    ('PF Prestataire de paiement (fictif)', 'ST Stripe'),
    ('par carte, depuis leur banque ou par PayPal', 'par carte bancaire, Apple Pay et Google Pay compris'),
    ('Carte bancaire Depuis ma banque PayPal', 'Carte bancaire Apple Pay Google Pay'),
    ('pay.prestataire-fictif.example', 'checkout.stripe.com'),
    ('page du prestataire, pas de PILIQI', 'page de Stripe, pas de PILIQI'),
    ('cette page est celle du prestataire', 'cette page est celle de Stripe'),
    ('Identifiant chez le prestataire', 'Identifiant chez Stripe'),
    ('Titulaire lu chez le prestataire', 'Titulaire lu chez Stripe'),
    ('Accès retiré chez le prestataire', 'Accès retiré chez Stripe'),
    ('Banque : versements du prestataire', 'Banque : versements de Stripe'),
    ('Versements du prestataire à affecter', 'Versements de Stripe à affecter'),
    ('versements du prestataire à affecter', 'versements de Stripe à affecter'),
    ('versement du prestataire à affecter', 'versement de Stripe à affecter'),
    ('versement du prestataire affecté', 'versement de Stripe affecté'),
    ('opération : versement du prestataire', 'opération : versement de Stripe'),
    ('Versement du prestataire de paiement en ligne', 'Versement de Stripe'),
    ('vers la charge du prestataire', 'vers la charge de Stripe'),
    ('saisi la charge du prestataire', 'saisi la charge de Stripe'),
    ('Notification du prestataire gardée', 'Notification de Stripe gardée'),
    ('Retour du prestataire : paiement', 'Retour de Stripe : paiement'),
    ('Référence du prestataire', 'Référence de Stripe'),
    ('(contestation chez le prestataire)', '(contestation chez Stripe)'),
    ('Votre prestataire vous dit', 'Stripe vous dit'),
    ('le prestataire a signalé', 'Stripe a signalé'),
    ('Le prestataire l’a signalé', 'Stripe l’a signalé'),
    ('tant que le prestataire ne l’a pas confirmé', 'tant que Stripe ne l’a pas confirmé'),
    ('remboursez-le chez votre prestataire', 'remboursez-le chez Stripe'),
]
NOM_FICTIF = 'Prestataire de paiement (fictif)'
# Le prestataire d'encaissement de l'éditeur (Q24.4, ouverte) reste fictif : N24.3, N24.9, EM24 ne changent pas.
HORS_STRIPE = re.compile(r'^images-module-24/(N24\.3|N24\.9|EM24)|^images-module-1d/images-module-24-(N24\.3|N24\.9|EM24)')
RX_PREST = re.compile(r'[Pp]restataire|PayPal|depuis (?:leur|sa|votre|ma|la) banque|Depuis ma banque|prestataire-fictif')
EXCL_PREST = re.compile(r'prestataire de paie|paie du prestataire|prestataire extérieur|prestataire établi|\[nom du prestataire\]|le prestataire porte|'
                        r'prestataires? (?:de|d.)(?! paiement)|prestataire d.encaissement|Prestataire d.encaissement|prestataire irlandais|un prestataire hors|'
                        r'confiée à un prestataire|Mention du prestataire|paie depuis sa banque|prestataire, compt')
STRIPE_PAGES = []
RESIDUS = []
for p in list(SUIV) + [x['page'] for x in PS['ecartees'] if x['raison'] == 'pas un écran']:
    if p in RETIREES_TOUTES or p.startswith('site-public/') or HORS_STRIPE.search(p) or not os.path.exists(EC + p):
        continue
    e = ecran_txt(p)
    reste = e
    trouve = False
    for a, b in STRIPE_PAIRES:
        if a in reste:
            trouve = True
            if p.endswith('index.html'):
                continue
            ajoute(p, 'U17', 'Changé', '« %s » → « %s »' % (a, b), STR, [])
            reste = reste.replace(a, b)
    if NOM_FICTIF in reste:
        trouve = True
        if not p.endswith('index.html'):
            ajoute(p, 'U17', 'Changé', '« %s » → « Stripe », partout où l’écran le nomme encore (%d fois)' % (NOM_FICTIF, reste.count(NOM_FICTIF)), STR, [])
        reste = reste.replace(NOM_FICTIF, 'Stripe')
    if re.search(r'\bPF Mobile Express', reste):
        trouve = True
        ajoute(p, 'U17', 'Changé', 'l’avatar « PF » de chaque compte de paiement en ligne → « ST »', STR + ' ; donnees-fixes-des-images.md l. 156', [])
        reste = re.sub(r'\bPF (?=Mobile Express)', 'ST ', reste)
    if trouve:
        STRIPE_PAGES.append(p)
    for m in RX_PREST.finditer(reste):
        w = reste[max(0, m.start() - 60):m.end() + 60]
        if not EXCL_PREST.search(w) and not p.endswith('index.html'):
            RESIDUS.append('%s : %s' % (p, w))
GAL_23 = 'images-module-23/index.html'
FACON[GAL_23] = ('galerie', 'galerie du dossier (pas un écran, aucune image) : corriger à sa place')
CH[GAL_23].append({'point': 'U17', 'etiquette': 'Changé', 'texte': 'Changé · « page du prestataire fictif » → « page de Stripe » ; « Page du prestataire de '
                   'paiement (fictif) » → « Page de Stripe » ; « La page du prestataire fictif, où le client paie. » → « La page de Stripe, où le client paie. »',
                   'regles': STR, 'erreurs': []})
CH[GAL_23].append({'point': 'U17', 'etiquette': 'Ajout', 'texte': 'Ajout · les entrées et les cartes des six nouveaux écrans du compte Stripe de la société '
                   '(N23.8 à N23.10), chacune avec ses quatre images, après celles de N23.7', 'regles': 'integrations-et-paiement-en-ligne.md l. 19 à l. 22 et l. 73 (QP1)',
                   'erreurs': []})
# N23.5 « Intégrations » : le compte Stripe de la société en tête
for p in ['images-module-23/N23.5-integrations-proprietaire.html', 'images-module-23/N23.5-integrations-administrateur.html']:
    ajoute(p, 'U17', 'Changé', '« PA Paiement en ligne Chaque établissement, l’état de son compte et ce qui n’est pas encore versé. » → « ST Paiement en ligne Le compte '
           'Stripe de la société, dont se sert chaque établissement qui n’a pas son propre compte, puis chaque établissement qui a le sien. »',
           'integrations-et-paiement-en-ligne.md l. 19 (QP1) ; donnees-fixes-des-images.md l. 170', [])
    ajoute(p, 'U17', 'Ajout', 'en tête de la carte « Paiement en ligne », la ligne « ST Compte Stripe de la société · acct_…4K9D · Se servent de ce compte : Paris '
           '11e · Oberkampf, Rennes · Rénovation et les autres établissements sans compte propre · 0 paiement pas encore versé · Branché » avec « Ouvrir » '
           '(vers N23.8-compte-de-la-societe-branche) ; sous chaque ligne d’établissement d’avant, « Son propre compte »',
           'integrations-et-paiement-en-ligne.md l. 19 et l. 20 (QP1) ; donnees-fixes-des-images.md l. 170', [])
# Bande : une ligne dit que le prestataire est Stripe, sur chaque page qui change ou dont la bande attend encore Q23.1
RX_BANDE_STR = re.compile(r'Q23\.1\b|[Pp]restataire de paiement|prestataire fictif|PayPal|depuis (?:sa|leur|ma) banque')
LIGNE_STR = ('à la fin de la bande, une ligne dit que l’éditeur accepte Stripe (décision du 15/12/2026, Q23.1 close) : « le prestataire » et « Prestataire '
             'de paiement (fictif) » des lignes d’avant sont Stripe ; sa page ne propose que la carte bancaire, Apple Pay et Google Pay compris (QP2), ni le '
             'paiement depuis la banque ni PayPal ; les lignes d’avant ne sont pas réécrites')
for p in SUIV:
    if p in RETIREES_TOUTES or p.startswith('site-public/') or HORS_STRIPE.search(p):
        continue
    b = bande_txt(p)
    if RX_BANDE_STR.search(b) and (p in STRIPE_PAGES or re.search(r'Q23\.1\b[^.;]{0,40}attente', b)):
        ajoute(p, 'U17', 'Ajout', LIGNE_STR, STR, [])

# Nouveaux écrans du compte Stripe de la société (QP1 ; integrations-et-paiement-en-ligne.md l. 19 à l. 22 et l. 73)
QP1 = 'integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99)'
EN_TETE_SOC = ('Changé · l’espace « Établissement » → « Administration de la société » ; le sélecteur « MT Montreuil · Croix-de-Chavaux MOBILE EXPRESS · MTR » → '
               '« MO MOBILE EXPRESS SIREN 005 569 900 » ; le menu de l’établissement → le menu de l’espace de la société, « Intégrations » ouvert, comme sur '
               'N23.5-integrations-proprietaire')
INTRO = ('Changé · « Vos clients paient vos factures en ligne, par carte, depuis leur banque ou par PayPal. L’argent va directement sur le compte de Mobile Express '
         '· Montreuil · Croix-de-Chavaux chez Prestataire de paiement (fictif) : PILIQI ne le touche jamais et ne prend rien dessus. » → « Vos clients paient vos '
         'factures en ligne, par carte bancaire, Apple Pay et Google Pay compris. L’argent va directement sur le compte Stripe de SAS Mobile Express : PILIQI ne '
         'le touche jamais et ne prend rien dessus. »')
FRAIS = 'Changé · « Prestataire de paiement (fictif) vous facture ses frais » → « Stripe vous facture ses frais »'
LISTE_ETAB = ('Ajout · sous la carte du compte, la liste « Établissements » : Paris 11e · Oberkampf et Rennes · Rénovation « Se sert du compte de la société » ; '
              'Montreuil · Croix-de-Chavaux, Mobile Express · Vincennes et Mobile Express · Lyon « Son propre compte » (espace de la société, vu par le '
              'propriétaire, qui a accès à tous les établissements)')
NOUVEAUX = [
    ('images-module-23/N23.8-compte-de-la-societe-non-branche.html', 'images-module-23/N23.1-compte-non-branche.html',
     'page « Compte Stripe de la société » de l’espace de la société, ouverte depuis « Intégrations », vue par S. Haddad, propriétaire ; état d’avant le '
     '22/11/2027, jour où le compte de la société se branche (données fixes l. 170)',
     ['Changé · « Paiement en ligne : compte non branché » → « Compte Stripe de la société : non branché »', EN_TETE_SOC, INTRO, FRAIS,
      'Changé · « PF Compte chez Prestataire de paiement (fictif) » → « ST Compte Stripe de la société »',
      'Changé · « Compte de Mobile Express · Montreuil · Croix-de-Chavaux, au nom de SAS Mobile Express » → « Compte de SAS Mobile Express, pour chaque '
      'établissement qui n’a pas son propre compte »',
      'Changé · « Brancher le compte de Mobile Express · Montreuil · Croix-de-Chavaux » → « Brancher le compte de la société »',
      LISTE_ETAB.replace('« Se sert du compte de la société »', '« Se servira du compte de la société »')]),
    ('images-module-23/N23.8-fenetre-brancher-le-compte-de-la-societe.html', 'images-module-23/N23.6-fenetre-brancher-le-compte.html',
     'fenêtre « Brancher le compte de la société », ouverte sur N23.8-compte-de-la-societe-non-branche par S. Haddad, propriétaire',
     ['Changé · la page derrière la fenêtre → celle de N23.8-compte-de-la-societe-non-branche (en-tête, espace « Administration de la société », menu de la '
      'société, carte « ST Compte Stripe de la société »)',
      'Changé · « Brancher le compte Mobile Express · Montreuil · Croix-de-Chavaux » → « Brancher le compte Stripe de SAS Mobile Express »',
      'Changé · « Vous allez sur le site de Prestataire de paiement (fictif) pour autoriser PILIQI à créer des pages de paiement sur le compte de Mobile Express · '
      'Montreuil · Croix-de-Chavaux. » → « Vous allez sur le site de Stripe pour autoriser PILIQI à créer des pages de paiement sur le compte de SAS Mobile '
      'Express. Chaque établissement qui n’a pas son propre compte s’en servira. »',
      'Changé · « PILIQI ne verra jamais votre mot de passe chez Prestataire de paiement (fictif). » → « PILIQI ne verra jamais votre mot de passe chez Stripe. »',
      'Changé · « Continuer vers Prestataire de paiement (fictif) » → « Continuer vers Stripe »']),
    ('images-module-23/N23.8-compte-de-la-societe-branche.html', 'images-module-23/N23.1-compte-branche.html',
     'page « Compte Stripe de la société » de l’espace de la société, branché, vue par S. Haddad, propriétaire',
     ['Changé · « Paiement en ligne : compte branché » → « Compte Stripe de la société : branché »', EN_TETE_SOC, INTRO, FRAIS,
      'Changé · « PF Compte chez Prestataire de paiement (fictif) » → « ST Compte Stripe de la société »',
      'Changé · « Compte de Mobile Express · Montreuil · Croix-de-Chavaux, au nom de SAS Mobile Express » → « Compte de SAS Mobile Express, pour chaque '
      'établissement qui n’a pas son propre compte »',
      'Changé · « Identifiant chez le prestataire acct_…7Q2F » → « Identifiant chez Stripe acct_…4K9D »',
      'Changé · « Titulaire lu chez le prestataire » → « Titulaire lu chez Stripe »',
      'Changé · « Branché le 15/11/2027 à 09:02 par S. Haddad » → « Branché le 22/11/2027 à 10:05 par S. Haddad »',
      'Changé · « Dernière notification reçue 03/12/2027 à 08:47 » → « Dernière notification reçue 02/12/2027 à 16:41 »', LISTE_ETAB]),
    ('images-module-23/N23.8-fenetre-couper-le-compte-de-la-societe.html', 'images-module-23/N23.6-fenetre-couper-le-compte.html',
     'fenêtre « Couper le compte de la société », ouverte sur N23.8-compte-de-la-societe-branche par S. Haddad, propriétaire',
     ['Changé · la page derrière la fenêtre → celle de N23.8-compte-de-la-societe-branche',
      'Changé · « Couper le compte Mobile Express · Montreuil · Croix-de-Chavaux » → « Couper le compte Stripe de la société »',
      'Changé · « Les liens ouverts se ferment et aucun nouveau ne s’ouvre. » → « Les liens ouverts de tous les établissements qui se servent de ce compte '
      'se ferment (Paris 11e · Oberkampf, Rennes · Rénovation) et aucun nouveau ne s’ouvre. Les établissements qui ont leur propre compte le gardent. »']),
    ('images-module-23/N23.9-paiement-en-ligne-compte-de-la-societe.html', 'images-module-23/N23.1-compte-branche.html',
     'page « Paiement en ligne » de Paris 11e · Oberkampf, qui se sert du compte Stripe de la société, vue par S. Haddad, propriétaire ; aucun texte ne dit que '
     'le compte sert à d’autres établissements (l. 21)',
     ['Changé · « Paiement en ligne : compte branché » → « Paiement en ligne : compte de la société »',
      'Changé · « MT Montreuil · Croix-de-Chavaux MOBILE EXPRESS · MTR » → « PA Paris 11e · Oberkampf MOBILE EXPRESS · PAR »',
      'Changé · « Paiement en ligne Mobile Express · Montreuil · Croix-de-Chavaux » → « Paiement en ligne Mobile Express · Paris 11e · Oberkampf »',
      INTRO, FRAIS,
      'Retiré · les onglets « Compte Notifications Versements » → aucun onglet : les notifications et les versements du compte de la société se lisent dans '
      'l’espace de la société (l. 21 et l. 72)',
      'Changé · « PF Compte chez Prestataire de paiement (fictif) » → « ST Compte chez Stripe »',
      'Changé · « Compte de Mobile Express · Montreuil · Croix-de-Chavaux, au nom de SAS Mobile Express » → « Compte de la société SAS Mobile Express, branché '
      'dans Intégrations de l’espace de la société »',
      'Changé · « Identifiant chez le prestataire acct_…7Q2F » → « Identifiant chez Stripe acct_…4K9D »',
      'Changé · « Titulaire lu chez le prestataire » → « Titulaire lu chez Stripe »',
      'Changé · « Branché le 15/11/2027 à 09:02 par S. Haddad » → « Branché le 22/11/2027 à 10:05 par S. Haddad »',
      'Retiré · « Dernière notification reçue 03/12/2027 à 08:47 » → aucune ligne (une notification du compte de la société peut venir d’un autre '
      'établissement)',
      'Changé · « Changer le secret des notifications Couper le compte » → « Brancher un autre compte pour cet établissement » (propriétaire seul ; le compte '
      'de la société se coupe à Intégrations)']),
    ('images-module-23/N23.10-banque-versement-du-compte-de-la-societe.html', 'images-module-23/E23.7-banque-versements-du-prestataire.html',
     '« Banque » de la société, vue par S. Haddad, propriétaire, le 06/12/2027 (état illustratif, données fixes l. 170) : un versement du compte de la société '
     'avec ses paiements établissement par établissement ; le reste de l’écran garde les chiffres du 03/12/2027 (E23.7)',
     ['Changé · « Banque : versements du prestataire » → « Banque : versement du compte Stripe de la société »',
      'Changé · « 2 versements du prestataire à affecter. » → « 3 versements de Stripe à affecter. »',
      'Changé · « Versements du prestataire à affecter » → « Versements de Stripe à affecter »',
      'Ajout · en tête de la carte, la ligne « VERS-4K9D-1206 Compte de la société · 06/12/2027 1 518,40 € 0,00 € 23,53 € 1 494,87 € Affecter », et sous elle '
      'ses paiements établissement par établissement : « Paris 11e · Oberkampf 2 paiements 318,40 € » ; « Rennes · Rénovation 1 paiement 1 200,00 € »',
      'Ajout · en tête des opérations, « 06/12/2027 VIR SEPA Stripe · VERS-4K9D-1206 + 1 494,87 € À affecter – Affecter »',
      'Changé · « VIR SEPA Prestataire de paiement (fictif) » → « VIR SEPA Stripe » (deux fois)']),
]
NOUVEAUX_ECRANS = []
for pg, depart, quoi, chs in NOUVEAUX:
    FACON[pg] = ('nouveau', 'nouvel écran à créer depuis %s (recopié, puis changé comme dit ; la page de départ ne change pas) ; première ligne de bande '
                 '« Nouvel écran · %s », puis une ligne par changement, chacune avec sa règle ; quatre images' % (depart, quoi))
    ORIGINE[pg] = depart
    NOUVEAUX_ECRANS.append({'page': pg, 'depart': depart, 'ce_qui_se_montre': quoi})
    CH[pg].append({'point': 'U17', 'etiquette': 'Ajout', 'texte': 'Ajout · nouvel écran : %s' % quoi, 'regles': QP1, 'erreurs': []})
    for t in chs:
        CH[pg].append({'point': 'U17', 'etiquette': t.split(' · ', 1)[0], 'texte': t, 'regles': QP1, 'erreurs': []})
