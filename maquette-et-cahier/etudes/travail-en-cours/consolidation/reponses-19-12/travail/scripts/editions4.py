# Étape 4 (19/12/2026), après le partage de caisse-et-clotures.md et de developpement.md (partager.py, avant4 -> apres4) :
# 1. renvois de tout nouveau/ (hors CLAUDE.md) vers les fichiers nés du partage : S « partage », sans mention datée ;
# 2. ce qui attendait la place : b.8 et b.16.3 de la note Stripe, renvoi micro (note micro, point 9), exception de la table
#    de totaux des factures comptées (option a), règle de `connexions_stripe_en_cours` et recherche du compte sur l'unicité
#    (note Stripe, b.2.2 à b.2.4), qui avaient été résumées faute de place.
# Aucune ligne insérée : chaque texte nouveau est fondu dans sa ligne.
AV = '/tmp/claude-0/s/776445562285/scratchpad/consolidation/reponses-19-12/travail/avant5/nouveau/'
Q = "question posée à l'éditeur"
D = "décision de Claude, option recommandée, 19/12/2026"
P = ['partage']

E = []
_textes = {}


def texte(f):
    if f not in _textes:
        _textes[f] = open(AV + f, encoding='utf-8').read()
    return _textes[f]


def ligne(f, n, debut):
    t = texte(f).split('\n')[n - 1]
    if not t.startswith(debut):
        raise SystemExit('ligne inattendue ' + f + ' ' + str(n) + ' : ' + t[:90])
    return t


def ed(f, n, debut, new, S, sorte='S', disparait=''):
    E.append({'f': f, 'old': ligne(f, n, debut), 'new': new, 'S': S, 'sorte': sorte, 'disparait': disparait})


def sub(f, n, debut, a, b, S, sorte='S', disparait=''):
    # a doit être une seule fois dans sa ligne ; il s'allonge vers la gauche, dans sa ligne, jusqu'à être seul dans le fichier
    t = ligne(f, n, debut)
    if t.count(a) != 1:
        raise SystemExit('morceau absent ou répété ' + f + ' ' + str(n) + ' : ' + a[:80])
    i = t.index(a)
    k = 0
    while texte(f).count(t[i - k:i] + a) != 1:
        k += 1
        if k > i:
            raise SystemExit('morceau jamais seul dans le fichier ' + f + ' ' + str(n) + ' : ' + a[:80])
    E.append({'f': f, 'old': t[i - k:i] + a, 'new': t[i - k:i] + b, 'S': S, 'sorte': sorte, 'disparait': disparait})


# ---------- 1. renvois (partage) ----------
CC = '« Caisse et clôtures »'
CE = '« Conservation et effacements »'
VT = '« Vitesse et tables de totaux »'

sub('abonnements.md', 15, '', f'liste fermée des effacements (« Données personnelles », {CC})',
    f'liste fermée des effacements (« Données personnelles », {CE})', P, 'T')
sub('abonnements.md', 15, '', 'vitesse (`developpement.md`)', 'vitesse (`vitesse-et-tables-de-totaux.md`)', P, 'T')
sub('abonnements.md', 55, '', f'(voir {CC}, {CE})', f'(voir {CE})', P, 'T')
sub('administration-de-l-editeur.md', 14, '', f'liste fermée des effacements ({CC})', f'liste fermée des effacements ({CE})', P, 'T')
sub('catalogue.md', 79, '', f'(voir {CC}, {CE})', f'(voir {CE})', P, 'T')
sub('catalogue.md', 101, '', f'(voir {CC}, {CE})', f'(voir {CE})', P, 'T')
sub('developpement.md', 49, '  - les documents soumis', '(`caisse-et-clotures.md`)', '(`conservation-et-effacements.md`)', P, 'T')
sub('donnees-personnelles.md', 12, '', f'liste fermée des effacements ({CC})', f'liste fermée des effacements ({CE})', P, 'T')
sub('donnees-personnelles.md', 26, '  - La demande et sa réponse', f'(voir {CC}, {CE})', f'(voir {CE})', P, 'T')
sub('donnees-personnelles.md', 48, '', f'(voir {CC}, {CE})', f'(voir {CE})', P, 'T')
sub('donnees-personnelles.md', 49, '- Départ', f'preuves de la vérification à leur terme (voir {CC})',
    f'preuves de la vérification à leur terme (voir {CE})', P, 'T')
sub('echanges-cabinet-client.md', 27, '', f'hors les effacements de {CC}', f'hors les effacements de {CE}', P, 'T')
sub('emails-audit-fichiers.md', 95, '', f'(voir {CC}, {CE})', f'(voir {CE})', P, 'T')
sub('equipe-du-cabinet.md', 74, '', f'hors les effacements de {CC}', f'hors les effacements de {CE}', P, 'T')
sub('equipe-du-cabinet.md', 77, '    - Les lettres de mission', f'restant aux règles de leur établissement (voir {CC})',
    f'restant aux règles de leur établissement (voir {CE})', P, 'T')
sub('integrations-et-paiement-en-ligne.md', 12, 'Décisions de l', f'caisse sécurisée et liste fermée des effacements ({CC})',
    f'caisse sécurisée ({CC}) et liste fermée des effacements ({CE})', P, 'T')
sub('integrations-et-paiement-en-ligne.md', 29, '', '(tables : voir « Développement », « Paiement en ligne »)',
    f'(tables : voir {VT}, « Paiement en ligne »)', P, 'T')
sub('integrations-et-paiement-en-ligne.md', 42, '  - Une notification se reçoit', '(voir « Développement », « Paiement en ligne »)',
    f'(voir {VT}, « Paiement en ligne »)', P, 'T')
sub('livre-de-police-et-occasion.md', 21, '', f'(voir {CC}, {CE})', f'(voir {CE})', P, 'T')
sub('livre-de-police-et-occasion.md', 47, '', f'liste fermée des effacements (voir {CC})', f'liste fermée des effacements (voir {CE})', P, 'T')
sub('missions-du-cabinet.md', 25, '  - Les pièces de paie', f'(voir {CC}, {CE})', f'(voir {CE})', P, 'T')
sub('production-comptable-du-cabinet.md', 22, '  - Elle se garde dix ans', f'comme celle de la société (voir {CC})',
    f'comme celle de la société (voir {CE})', P, 'T')
sub('feuille-de-route.md', 21, '6. [ ] Tableau de bord', '(`developpement.md`, « Vitesse »)',
    '(`vitesse-et-tables-de-totaux.md`, « Vitesse »)', P, 'T')
sub('prix-et-tva-des-achats.md', 22, '  - Échéance et paiement', 'comparée chaque nuit à ses documents (voir « Développement »)',
    f'comparée chaque nuit à ses documents (voir {VT})', P, 'T')
sub('tableau-de-bord.md', 86, '', '(voir « Développement », « Vitesse »)', f'(voir {VT})', P, 'T')

# ---------- 2. ce qui attendait la place ----------
CA = 'caisse-et-clotures.md'
CO = 'conservation-et-effacements.md'
VI = 'vitesse-et-tables-de-totaux.md'
IN = 'integrations-et-paiement-en-ligne.md'

# b.16.3 : un paiement en ligne noté à la main pour un compte débranché chez Stripe
ed(CA, 44, '    - Un paiement en ligne et sa contre-passation, enregistrés par PILIQI sans vendeur',
   "    - Un paiement en ligne et sa contre-passation, enregistrés sans vendeur, par PILIQI ou, pour un compte débranché chez Stripe, "
   "à la main, n'entrent dans aucune caisse personnelle : seulement dans la clôture du jour de l'établissement, dans le mode "
   "« Paiement en ligne » (voir « Paiements et avoirs, demandes répétées », « Paiement en ligne » ; décision de Claude ; compte "
   f"débranché : {D}, S257, {Q}).",
   ['S257'])

# renvoi micro (note micro, point 9), vers la règle de l'année civile
ed(CA, 91, "    - Le mois de fin d'exercice, réglage de la société (décembre par défaut), est verrouillé",
   "    - Le mois de fin d'exercice, réglage de la société (décembre par défaut ; au régime micro et à la déclaration contrôlée, "
   "décembre, sans choix : voir « Comptabilité de la société », « Régime micro, exercice »), est verrouillé dès la première vente "
   f"de l'un de ses établissements (micro : {D}, S067, {Q}).",
   ['S067'])

# b.8 : la liste fermée des effacements gagne les connexions en cours à Stripe ; les secrets d'un compte coupé n'existent plus
ed(CO, 47, "      - les notifications de Stripe qui n'ont fait ni changé aucun paiement, un an après leur réception, et les secrets",
   "      - les notifications de Stripe qui n'ont fait ni changé aucun paiement, un an après leur réception, et les connexions en "
   "cours à Stripe, un jour après leur expiration ou leur usage (voir « Intégrations et paiement en ligne ») (décision de Claude "
   f"du 13/12/2026) ({D}, S251, S257, {Q}) ;",
   ['S257'], disparait="les secrets d'un compte Stripe coupé, effacés quinze mois après sa coupure : PILIQI ne garde plus aucun secret d'une société (S257)")

# exception de la table de totaux des factures comptées (option a)
sub(VI, 18, '  - Chaque table de totaux est une table d', "(ci-dessous, « `lignes_a_lettrer` (table de la société ») ;",
    "(ci-dessous, « `lignes_a_lettrer` (table de la société »), et le compte des factures par jour, table de l'établissement, "
    "ou de la société (`BelongsToSociete`) pour une facture reçue « À attribuer » (`abonnements-formules.md`, « Le compte "
    "s'écrit dans la transaction ») ;",
    ['S109'])
sub(VI, 18, '  - Chaque table de totaux est une table d', "`lignes_a_lettrer` : question posée à l'éditeur, B-Q2).",
    f"`lignes_a_lettrer` : question posée à l'éditeur, B-Q2 ; compte des factures : {D}, S109, {Q}).",
    ['S109'])
sub(VI, 89, '  - Abonnements (décision de Claude du 13/12/2026', ': aucune table de totaux ; chaque lecture filtre par la société',
    ": aucune table de totaux, hors le compte des factures (ci-dessus, « Chaque table de totaux est une table » ; "
    f"{D}, S109, {Q}) ; chaque lecture filtre par la société",
    ['S109'])

# b.2.2 : la table des connexions en cours, fondue dans la ligne de `comptes_paiement_en_ligne`
sub(VI, 84, '    - `comptes_paiement_en_ligne` est une table de la société',
    f"({D}, S252 ; S257-Q3, S257-Q4, {Q}) ;",
    f"({D}, S252 ; S257-Q3, S257-Q4, {Q}) ; `connexions_stripe_en_cours` est une table de la société (`BelongsToSociete`) : "
    "une connexion par ligne, avec son uuid public, l'empreinte de son secret, le compte visé (`etablissement_id` vide ou "
    "rempli, visé par (societe_id, etablissement_id)), le propriétaire, l'empreinte de sa session, l'instant d'expiration et "
    "l'instant d'usage ; ni le secret ni son empreinte ne portent d'unicité ; `app:verifier-isolation` la contrôle ; son "
    f"effacement est dit dans « Intégrations et paiement en ligne », « Connexion » ({D}, S257, {Q}) ;",
    ['S257'])

# b.2.3 : les index, tels que la note les dit
sub(VI, 87, '    - les versements à affecter sur un index partiel',
    "les comptes de l'« À faire » sur un index partiel (societe_id) de `comptes_paiement_en_ligne`, et les comptes et les "
    "`connexions_stripe_en_cours` qu'une tâche traite à échéance sur des index partiels de cette échéance",
    "les comptes à compléter, à reconnecter, en erreur ou débranchés chez Stripe sur un index partiel (societe_id) de "
    "`comptes_paiement_en_ligne` ; les comptes « à confirmer » expirés sur un index partiel (confirmer_avant) ; les comptes "
    "coupés à débrancher sur un index partiel (coupe_le) des seuls comptes coupés encore connectés ; les connexions en cours à "
    "effacer sur (expire_le)",
    ['S257'])

# b.2.4 : la seule adresse et la recherche du compte sur l'unicité de son identifiant
sub(VI, 88, '    - une notification se reçoit, se vérifie et se range sans attendre',
    "une notification se reçoit, se vérifie et se range sans attendre, puis se traite en tâche de fond,",
    "une notification se reçoit à la seule adresse de la plateforme, se vérifie et se range sans attendre : son compte se trouve "
    "sur l'unicité de son identifiant Stripe, puis elle se traite en tâche de fond,",
    ['S257'])
sub(VI, 88, '    - une notification se reçoit, se vérifie et se range sans attendre',
    f"effacées par paquets ({D}, S252).",
    f"effacées par paquets ({D}, S252 ; S257, {Q}).",
    ['S257'])

# la règle de la table, rendue à « Vitesse et tables de totaux » : la ligne « Connexion » n'en garde que le geste et l'effacement
sub(IN, 24, '  - Connexion (Stripe Connect',
    "La connexion en cours est une ligne de `connexions_stripe_en_cours`, table de la société (`BelongsToSociete`), son compte "
    "visé par (societe_id, etablissement_id), avec son uuid public, l'empreinte de son secret, le propriétaire, l'empreinte de sa "
    "session, l'instant d'expiration et l'instant d'usage, sans aucune unicité sur le secret ni sur son empreinte, contrôlée par "
    "`app:verifier-isolation` ; elle s'efface",
    "La connexion en cours est une ligne de `connexions_stripe_en_cours` (table : voir « Vitesse et tables de totaux », "
    "« Paiement en ligne ») ; elle s'efface",
    ['S257'])
