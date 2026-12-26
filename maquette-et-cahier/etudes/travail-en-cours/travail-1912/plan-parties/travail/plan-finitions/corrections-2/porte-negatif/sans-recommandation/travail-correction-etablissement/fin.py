# ---------------------------------------------------------------- calcul
dest_r, dest_e = {}, {}
for l in lignes:
    p = l['partie_etude']
    if l['id'] in R:
        dest_r[l['id']] = R[l['id']]
    elif p in DEFAUT:
        dest_r[l['id']] = DEFAUT[p]
for e in ecrans:
    p = e['partie proposée']
    if e['chemin'] in EC:
        dest_e[e['chemin']] = EC[e['chemin']]
    elif p in DEFAUT:
        dest_e[e['chemin']] = DEFAUT[p]

part_r = {l['id']: l['partie_etude'] for l in lignes}
part_e = {e['chemin']: e['partie proposée'] for e in ecrans}
assert all(i in part_r for i in R), [i for i in R if i not in part_r]
# chaque ligne déplacée vient d'une ancienne partie de l'établissement
assert all(part_r[i] in DEFAUT for i in R), [i for i in R if part_r[i] not in DEFAUT]
# Lignes de l'établissement qu'un autre groupe range explicitement dans un de ses fichiers communs :
# ce groupe ne les liste plus (sinon « ligne réaffectée deux fois ») et ses parties qui les suivaient nomment ce commun.
# Une ligne d'ici prise par une partie (et non un commun) d'un autre groupe, ou un écran d'ici pris ailleurs, arrête le générateur.
LECTEURS_EXT = {
    'tableau-de-bord.md:13': ['caisse', 'factures', 'devis', 'paiements', 'tableau-de-bord', 'equipe-de-l-etablissement', 'les-caisses'],
    'tableau-de-bord.md:14': ['caisse', 'factures', 'devis', 'paiements', 'tableau-de-bord', 'les-caisses'],
    'tableau-de-bord.md:58': ['paiement-en-ligne', 'tableau-de-bord'],
}
EXT_R = {}
IMPORTS = {}            # lignes d'un autre groupe qu'il range dans un fichier commun ou une partie d'ici
communs_ext = set()     # fichiers communs des autres groupes
vient_ext = set()       # anciennes parties déjà suivies par une partie d'un autre groupe
ext_lecteurs = collections.defaultdict(set)
for fic in sorted(glob.glob(f'{P}/decoupage/*.json')):
    if fic.endswith('/etablissement.json'):
        continue
    try:
        dd = json.load(open(fic, encoding='utf-8'))
    except (OSError, ValueError):
        continue
    communs_ext |= {c['id'] for c in dd.get('communs_proposes', [])}
    vient_ext |= {v for x in dd.get('parties', []) + dd.get('communs_proposes', []) for v in x.get('vient_de', [])}
    for r in dd.get('regles', []):
        if r['id'] not in dest_r and r['partie'] in IDS + CIDS:
            IMPORTS[r['id']] = r['partie']
            continue
        if r['id'] in dest_r and r['partie'] != dest_r[r['id']]:
            assert r['partie'].startswith('commun/'), (fic, r)
            avant = dest_r[r['id']]
            lecteurs = {avant} | {E + x for x in LECTEURS_EXT.get(r['id'], [])}
            ext_lecteurs[r['partie']] |= {x for x in lecteurs if x in IDS}
            EXT_R[r['id']] = r['partie']
    for e in dd.get('ecrans', []):
        assert not (e['chemin'] in dest_e and e['partie'] != dest_e[e['chemin']]), (fic, e)
dest_r.update(EXT_R)
# `commun/calculs` fondu dans `commun/calcul-des-ventes` par le groupe des autres espaces : les parties d'ici nomment celui-ci
CALCULS_FONDU = 'commun/calculs' not in communs_ext
DOUBLE_AUTH = 'commun/double-authentification' in communs_ext
for p in PARTIES:
    if CALCULS_FONDU and 'commun/calculs' in p['communs']:
        p['communs'] = [c for c in p['communs'] if c != 'commun/calculs']
        if 'commun/calcul-des-ventes' not in p['communs']:
            p['communs'].append('commun/calcul-des-ventes')
    if DOUBLE_AUTH and p['id'] == E + 'paiement-en-ligne' and 'commun/double-authentification' not in p['communs']:
        p['communs'].append('commun/double-authentification')
A_FAIRE_EXT = EXT_R.get('tableau-de-bord.md:13') == 'commun/a-faire' and EXT_R.get('tableau-de-bord.md:14') == 'commun/a-faire'
L58_EXT = 'tableau-de-bord.md:58' in EXT_R
L15_EXT = 'tableau-de-bord.md:15' in EXT_R
for p in PARTIES:
    for c, lecteurs in ext_lecteurs.items():
        if p['id'] in lecteurs and c not in p['communs']:
            p['communs'].append(c)
    if A_FAIRE_EXT and p['id'] in (E + 'tableau-de-bord', E + 'equipe-de-l-etablissement'):
        p['communs'] = [c for c in p['communs'] if c != 'commun/documents-de-vente']
    if L58_EXT and p['id'] == E + 'tableau-de-bord':
        p['communs'] = [c for c in p['communs'] if c != LDP]

def plages(ids):
    """« fichier.md:a à :b, :c » pour une liste d'identifiants de lignes."""
    par = collections.defaultdict(list)
    for i in ids:
        fi, n = i.rsplit(':', 1)
        par[fi].append(int(n))
    morceaux = []
    for fi, ns in sorted(par.items()):
        ns.sort()
        runs, debut, prec = [], ns[0], ns[0]
        for n in ns[1:] + [None]:
            if n is not None and n == prec + 1:
                prec = n
                continue
            runs.append(f'`:{debut}`' if debut == prec else (f'`:{debut}` et `:{prec}`' if prec == debut + 1 else f'`:{debut}` à `:{prec}`'))
            if n is not None:
                debut = prec = n
        runs[0] = runs[0].replace('`:', f'`{fi}:', 1)
        morceaux.append(', '.join(runs))
    return ' ; '.join(morceaux)

dests = collections.defaultdict(set)   # ancienne -> nouvelles
for i, d in dest_r.items():
    dests[part_r[i]].add(d)
for c, d in dest_e.items():
    dests[part_e[c]].add(d)
vient = collections.defaultdict(set)
for a, ds in dests.items():
    for d in ds:
        vient[d].add(a)
# une ancienne partie dont un autre groupe range des lignes ici n'entre dans `vient_de` que si aucune partie d'un autre groupe ne la suit
for i, c in IMPORTS.items():
    if part_r[i] not in vient_ext:
        vient[c].add(part_r[i])
coupees = sorted(a for a, ds in dests.items() if len(ds) > 1)

regles = [{'id': l['id'], 'partie': dest_r[l['id']]} for l in lignes if l['partie_etude'] in coupees and l['id'] not in EXT_R]
ecr = [{'chemin': e['chemin'], 'partie': dest_e[e['chemin']]} for e in ecrans if e['partie proposée'] in coupees]

for p in PARTIES:
    p['espace'] = 'etablissement'
    p['vient_de'] = sorted(vient.get(p['id'], []))
for c in COMMUNS:
    c['vient_de'] = sorted(vient.get(c['id'], []))
    c['taille_estimee'] = sum(len(l['texte']) + 1 for l in lignes if dest_r.get(l['id'], IMPORTS.get(l['id'])) == c['id'])

json.dump({'dest_r': dest_r, 'dest_e': dest_e, 'coupees': coupees}, open(f'{C}/calcul.json', 'w', encoding='utf-8'), ensure_ascii=False)

# ---------------------------------------------------------------- contrôles
# a) un bloc (ligne de niveau 1 ou plus et ses sous-points) n'est jamais coupé ; seule une mère de niveau 0 peut avoir des sous-points ailleurs
_src = {}
def source(f):
    if f not in _src:
        _src[f] = open(f'/home/user/piliqiediteur/.claude/rules/{f}', encoding='utf-8').read().split('\n')
    return _src[f]

def finale(i):
    return dest_r.get(i, IMPORTS.get(i, part_r.get(i, '')))

coupures, paires_n0 = [], []
for i in part_r:
    f, n = i.rsplit(':', 1)
    src = source(f)
    n = int(n)
    t = src[n - 1]
    ind = len(t) - len(t.lstrip(' '))
    if ind == 0 or not t.lstrip().startswith(('- ', '* ')):
        continue
    for k in range(n - 2, -1, -1):
        if src[k].strip() and len(src[k]) - len(src[k].lstrip(' ')) < ind:
            mere = f'{f}:{k + 1}'
            ind_m = len(src[k]) - len(src[k].lstrip(' '))
            if (i in dest_r or mere in dest_r or i in IMPORTS or mere in IMPORTS) and finale(mere) != finale(i):
                (paires_n0 if ind_m == 0 else coupures).append((i, finale(i), mere, finale(mere)))
            break
assert not coupures, coupures

# b) les pages publiques
nb_ldp = sum(1 for d in dest_e.values() if d == E + 'lien-de-paiement')
nb_ldd = sum(1 for d in dest_e.values() if d == E + 'lien-du-devis')
assert (nb_ldp, nb_ldd) == (15, 20), (nb_ldp, nb_ldd)

# c) taille de chaque fichier commun
for c in COMMUNS:
    assert c['taille_estimee'] < 40000, (c['id'], c['taille_estimee'])

# d) chaque commun nommé existe, dans ce fichier ou dans un autre groupe
communs_connus = set(CIDS)
for f in glob.glob(f'{P}/decoupage/*.json'):
    if f.endswith('/etablissement.json'):
        continue
    for c in json.load(open(f, encoding='utf-8')).get('communs_proposes', []):
        communs_connus.add(c['id'])
for p in PARTIES:
    for c in p['communs']:
        assert c in communs_connus, (p['id'], c)

# e) chaque table n'a qu'une partie propriétaire dans ce fichier
proprio = collections.defaultdict(list)
for p in PARTIES + COMMUNS:
    for pa in p['paths']:
        m = re.match(r'database/migrations/\*_create_(.+)_table\.php', pa)
        if m:
            proprio[m.group(1)].append(p['id'])
assert all(len(v) == 1 for v in proprio.values()), {k: v for k, v in proprio.items() if len(v) > 1}
assert not any(p['id'].startswith('commun/') for v in proprio.values() for p in [{'id': v[0]}]), 'table dans un commun'

# e bis) propriétaires des autres groupes : seul `versements_prestataire` peut rester en double, tant que `societe/banque` la liste
autres_proprio = collections.defaultdict(list)
for fic in sorted(glob.glob(f'{P}/decoupage/*.json')):
    if fic.endswith('/etablissement.json'):
        continue
    try:
        dd = json.load(open(fic, encoding='utf-8'))
    except (OSError, ValueError):
        continue
    for p in dd.get('parties', []) + dd.get('communs_proposes', []):
        for pa in p.get('paths', []):
            m = re.match(r'database/migrations/\*_create_(.+)_table\.php$', pa)
            if m:
                autres_proprio[m.group(1)].append(p['id'])
doubles = {t: proprio[t] + autres_proprio[t] for t in proprio if t in autres_proprio}
print('tables aussi dans un autre groupe :', doubles)
assert set(doubles) <= {'versements_prestataire'}, doubles

paires_base = 0
for i, fi, mere, fm in paires_n0:
    if part_r.get(i) != part_r.get(mere):
        paires_base += 1

# ---------------------------------------------------------------- parties d'autres espaces
AUTRES = [
 {'bouton': 'Charges de l’établissement', 'partie': 'societe/charges',
  'raison': 'Mêmes données que la page « Charges » de la société (charges et notes de frais), lues pour cet établissement : une partie, deux vues (étude précédente, cas 1).'},
 {'bouton': 'Mes notes de frais', 'partie': 'societe/charges',
  'raison': 'Le vendeur y saisit ses notes de frais, qui sont des charges de la société : mêmes données que « Charges » (`charges-et-tva.md`).'},
 {'bouton': 'Fournisseurs', 'partie': 'societe/fournisseurs',
  'raison': 'Les fournisseurs sont des fiches de la société (`BelongsToSociete`), montrées dans le panneau : mêmes données que « Fournisseurs » de la société.'},
 {'bouton': 'Coordonnées', 'partie': 'societe/etablissements',
  'raison': 'Coordonnées de l’établissement : mêmes données que sa fiche dans « Établissements » de la société.'},
 {'bouton': 'Données personnelles', 'partie': 'societe/donnees-personnelles',
  'raison': 'Demandes des personnes : la demande est de la société ; le responsable n’y voit que celles notées depuis une fiche de son établissement (`donnees-personnelles.md`).'},
 {'bouton': 'Stock et occasions · Registres et occasions (espace de la société) : récépissé de la déclaration préalable, livres de la société, registre des objets, dépôt-vente',
  'partie': 'societe/stock-et-occasions',
  'raison': 'Ces écrans (E12.2-avant-recepisse, E12.2-livre-societe, E12.2-ouvrir-un-livre, N12.2-historique-recepisses-declaration-prealable, N21b.3-apercu-recepisse-declaration-prealable-pdf-ou-ph, E12.3-registre-des-objets, N12.3-registre-objets-*, E12.4-*, F12.12-depot-vente) restent dans la partie de la société ; leurs règles, que suit aussi `etablissement/livre-de-police`, sont dans `commun/livre-de-police` (`livre-de-police-et-occasion.md:15` à `:24`, `:77`, `:78` à `:87`), et la déclaration préalable, qui appartient à la société (`:16`), a ses tables `declarations_prealables` et `pieces_declaration_prealable` ' + ('dans `societe/stock-et-occasions`.' if SOCIETE_GARDE_DECLARATIONS else 'à faire passer dans `societe/stock-et-occasions` : elles restent dans `etablissement/livre-de-police` tant que cette partie ne les liste pas.')},
 {'bouton': 'Identité · Attestations d’assurance (espace de la société)', 'partie': 'societe/identite',
  'raison': 'Les onglets de dépôt des attestations d’assurance décennale (E8.7-identite-attestations, N8.10-attestations-d-assurance*, N8.10-deposer-une-attestation*, N8.10-etablissements-couverts, N8.10-apercu-pdf-attestation-assurance-deposee) sont des onglets de l’écran « Identité » et restent dans sa partie ; l’établissement lit l’attestation qui le couvre dans `etablissement/attestations-d-assurance`, et les règles sont dans `commun/chantiers` (`hebergement-chantiers-location.md:91` à `:95`, S031).'},
]

# ---------------------------------------------------------------- remarques
def fr(n):
    return f'{n:,}'.replace(',', '\u202f')
taille_p = collections.Counter()
for l in lignes:
    if l['id'] in dest_r:
        taille_p[dest_r[l['id']]] += len(l['texte']) + 1
    elif l['id'] in IMPORTS:
        taille_p[IMPORTS[l['id']]] += len(l['texte']) + 1
nb_e = collections.Counter(dest_e.values())

texte_comptes = ('`comptes_paiement_en_ligne` quitte `etablissement/paiement-en-ligne` pour `societe/integrations`, où le propriétaire seul connecte, coupe et reconnecte le compte (`integrations-et-paiement-en-ligne.md:23`), comme le proposent les relectures des deux groupes ; `etablissement/paiement-en-ligne` la lit comme table d’une autre partie (état du compte qui sert à l’établissement)'
                 if SOCIETE_GARDE_COMPTES else
                 '`comptes_paiement_en_ligne` reste dans `etablissement/paiement-en-ligne` tant que `societe/integrations` ne la liste pas ; les relectures des deux groupes la donnent à `societe/integrations`, où le propriétaire seul connecte, coupe et reconnecte le compte (`integrations-et-paiement-en-ligne.md:23`) : elle doit y passer')
texte_fin = ('`changements_fin_exercice` quitte `etablissement/clotures-de-caisse` pour `societe/parametres-fiscaux`, où la date de fin d’exercice se change'
             if SOCIETE_GARDE_FIN_EXERCICE else
             '`changements_fin_exercice` reste dans `etablissement/clotures-de-caisse` tant que `societe/parametres-fiscaux` ne la liste pas ; elle doit y passer')
texte_prefs = ('`preferences_tableau_de_bord` (niveau Société dans `cahier/2`) quitte `etablissement/tableau-de-bord` pour `societe/tableau-de-bord`, comme le propose la relecture du groupe de la société ; le tableau de bord de l’établissement la lit comme table d’une autre partie'
               if SOCIETE_GARDE_PREFS else
               '`preferences_tableau_de_bord` reste dans `etablissement/tableau-de-bord` tant que `societe/tableau-de-bord` ne la liste pas ; la relecture du groupe de la société la lui donne (niveau Société dans `cahier/2`) : elle doit y passer')
texte_versements = ('`versements_prestataire` (niveau Établissement) reste dans `etablissement/paiement-en-ligne`, qui reçoit les notifications de Stripe, comme le propose la relecture du groupe de la société ; `societe/banque` la liste encore et doit la retirer de ses chemins pour la lire comme table d’une autre partie'
                    if SOCIETE_GARDE_VERSEMENTS else
                    '`versements_prestataire` (niveau Établissement) reste dans `etablissement/paiement-en-ligne`, qui reçoit les notifications de Stripe, comme le propose la relecture du groupe de la société ; `societe/banque` la lit comme table d’une autre partie')

TEXTE_13 = ('Celle-ci n’est pas un titre : c’est une règle (qui vend). Le groupe du cabinet la range, avec `:14` (ce que voit un vendeur) et tous ses autres sous-points, dans son `commun/a-faire` ; les parties d’ici qui les suivent le nomment (`tableau-de-bord`, `equipe-de-l-etablissement`, `caisse`, `factures`, `devis`, `paiements`, `les-caisses`, `paiement-en-ligne`) ; ses sous-points de la société (`:42` à `:49`, `:60`) sont à départager entre ce commun et `societe/tableau-de-bord`.'
            if A_FAIRE_EXT else
            'Celle-ci n’est pas un titre : c’est une règle (qui vend), rangée avec `:14` dans `commun/documents-de-vente` ; ses autres sous-points restent dans leurs parties (`:15` dans `les-caisses`, `:16` et la suite dans `tableau-de-bord`, `:58` dans `commun/lien-de-paiement`), et elle garde donc l’exception des lignes de niveau 0.')
REMARQUES = [
 'Méthode : chaque ancienne partie de l’établissement a une destination par défaut ; les écrans et les lignes qui en sortent sont nommés un à un ; `vient_de` est tiré de ces destinations, et toute ancienne partie qui a plus d’une destination (nouvelle partie ou fichier commun) a tous ses écrans et toutes ses lignes dans `ecrans` et `regles`, même ceux qui restent dans la partie par défaut. Le générateur (`travail-correction-etablissement/generer.py`) refuse un bloc coupé : une ligne de niveau 1 ou plus et ses sous-points vont toujours ensemble.',
 '« Ma caisse » et « Les caisses » (panneau et espace de la société) ouvrent les mêmes données, les relevés des caisses personnelles (`caisse-et-clotures.md`, « Menus ») : une seule partie, `etablissement/les-caisses`, qui décrit les trois vues. La page « Les caisses » de l’espace de la société y est rangée : le groupe de la société la nomme comme un bouton qui l’ouvre.',
 '« Calendrier » (`caisse-et-clotures.md:35` et `:36`) et « Clôture du jour » (`:37` à `:48`), blocs entiers, vont dans `commun/journee-de-caisse` : les gestes « Fermer ma caisse », « Fermer la caisse d’un vendeur » et « Compter » sont sur les pages de `etablissement/les-caisses`, et le refus des tickets, factures, avoirs, acomptes et dépôts après la clôture (`:46`) vaut pour toutes les ventes. Ce commun est nommé par `clotures-de-caisse`, `les-caisses`, `caisse`, `factures`, `avoirs`, `paiements`, `devis`, `contrats-de-location` et `livre-de-police`. Restent dans `etablissement/les-caisses` « Comptage de la caisse » (`:28`), « Menus » (`:83` à `:85`)' + (' ; le relevé de caisse de chaque vendeur (`tableau-de-bord.md:15`) est dans `commun/a-faire`, que la partie nomme.' if L15_EXT else ' et le relevé de caisse de chaque vendeur (`tableau-de-bord.md:15`).'),
 f'Lignes de niveau 0 dont les sous-points vont dans plusieurs parties : `caisse-et-clotures.md:16`, `documents-de-vente.md:16`, `paiements-et-avoirs.md:14`, `catalogue.md:18`, `comptes-et-equipe.md:16`, `prix-et-tva.md:22`, `hebergement-chantiers-location.md:23` et `:65`, `livre-de-police-et-occasion.md:14`, `achats-et-stock.md:21`, `devis.md:16`, `integrations-et-paiement-en-ligne.md:44` (sa sous-puce `:48` est dans `societe/banque`) et `tableau-de-bord.md:13`. {TEXTE_13} Le contrôle « sous-puce dans une autre partie que sa ligne mère » signale {len(paires_n0)} paires pour les lignes de ce fichier, dont {paires_base} déjà séparées dans l’étude précédente, toutes sous une ligne de niveau 0 ; aucun bloc de niveau 1 ou plus n’est coupé. Le script `appliquer_decoupage.py` a besoin d’une exception pour ces lignes de niveau 0.',
 'Fichiers communs proposés par ce groupe (douze, chacun sous 40 000 caractères, voir `taille_estimee`) : `commun/calcul-des-ventes` (avec la remise de fidélité, `catalogue.md:83`, réglée dans « Prix de vente » et appliquée à la caisse) ; `commun/ventes-hors-de-france` ; `commun/tva-sur-la-marge` (avec la facture d’un particulier et le lot d’un professionnel, `livre-de-police-et-occasion.md:55` à `:60`, et le produit d’occasion, `:71` à `:76`, que suivent la caisse, les factures, les produits et les factures d’achat) ; `commun/documents-de-vente`' + ('' if A_FAIRE_EXT else ' (avec `tableau-de-bord.md:13` et `:14` : qui vend et ce que voit un vendeur)') + ' ; `commun/lien-de-paiement` ; `commun/lien-du-devis` ; `commun/livre-de-police` ; `commun/encaissements` ; `commun/journee-de-caisse` ; `commun/hebergement` (`hebergement-chantiers-location.md:24` à `:35` et `:50` à `:52`, gardé à part de `commun/calcul-des-ventes`, qui passerait 35 000 caractères) ; `commun/chantiers` ; `commun/stock-des-ventes` (`achats-et-stock.md:61` à `:65` et `:67` à `:71`).',
 'Restent dans `etablissement/factures` les blocs propres à la facture : brouillon (`documents-de-vente.md:25` et `:26`), facture à un professionnel et à une entité publique (`:44` à `:51`), factures répétées (`:116` à `:121`), ticket transformé en facture (`:122` à `:128`), bon de livraison (`:130`), S030, et la réservation non honorée (`hebergement-chantiers-location.md:60` à `:64`, écran E8.3 de « Créer Facture », lot L99). L’échéance et son délai réglable (`documents-de-vente.md:22` à `:24`) vont dans `commun/documents-de-vente`, que lisent `etablissement/factures` et `etablissement/factures-et-devis` : la partie « Factures et devis » n’a ainsi que des écrans. Les séries de numéros (`sequences_documents`) passent de `commun/documents-de-vente` à `etablissement/factures`, un fichier commun n’ayant pas de tables ; les autres parties la lisent comme table d’une autre partie.',
 'Encaissements : les blocs entiers `paiements-et-avoirs.md:15` à `:24` (« Modes de règlement »), `:25` à `:29` (« Espèces »), `:30` et `:31` (« Qui encaisse »), `:41` à `:48` (« Acompte ») et `:49` à `:51` (« Crédit d’avoir »), `caisse-et-clotures.md:19` à `:22` (titres-restaurant), S074 (`lois-a-relire.md:76`) et le mode préféré d’un client (`catalogue.md:29`) vont dans `commun/encaissements`, que nomment `caisse`, `factures`, `devis`, `paiements`, `avoirs`, `clients`, `reglages-de-la-caisse`, `les-caisses`, `livre-de-police` (règlement d’un déposant, `:24`), `retenues-a-encaisser` et `contrats-de-location`. Restent dans `etablissement/paiements` la ligne de niveau 0 (`:14`) et « Correction d’un paiement » (`:52` et la suite) ; « Paiement en ligne » (`:32` à `:40`) va dans `commun/lien-de-paiement`.',
 'Paiement en ligne : la page publique du lien devient `etablissement/lien-de-paiement` (un bouton, « Lien de paiement », page hors menu), avec ses quinze écrans (N23.3-page-publique-*, dix états, N23.3-page-du-prestataire, la notice des traceurs et N23.4-retour-*), sa table `liens_paiement` et ses lectures (`integrations-et-paiement-en-ligne.md:61` et `:63`). Restent dans `etablissement/paiement-en-ligne` le menu (E23.6), les états du compte (N23.1-*), N23.9, les e-mails EM23.*, les lectures `:57`, `:59`, `:62` et `:64`, et les tables `paiements_en_ligne`, `remboursements_signales` et `versements_prestataire`. Le bloc du lien (`:32` à `:37`) va dans `commun/lien-de-paiement` avec, plus large que ce que demandait la relecture, `:16` à `:22` (dont `:19`, Stripe.js et les traceurs sur la seule page publique), `:38` à `:43` (passage et confirmation, faits par la page publique et par la réception des notifications), `:44` à `:47`, `:49` et `:50` (contestation, « Contre-passer » caché, remboursement signalé, que montrent la fiche d’une facture, la liste des paiements et le remboursement d’un avoir), `:51` à `:53` (message « indisponible » de la page publique), `paiements-et-avoirs.md:32` à `:40`' + ('' if L58_EXT else ', `tableau-de-bord.md:58`') + ' et les lois du lot L82 (`lois-a-relire.md:170` à `:176`). Les états de la fiche d’une facture (E23.1, N23.1-fiche-facture-*, N23.13, N23.3-fiche-facture-*) restent dans `etablissement/factures`.',
 'Pages hors menu : la réponse du client à un devis (`/devis/{jeton}`) devient `etablissement/lien-du-devis`, avec ses vingt écrans (N7.1-lien-devis-*, N7.1-pdf-des-la-premiere-visite, N7.1-retractation-*) et les tables `liens_des_devis` et `reponses_des_devis` ; les deux fiches N7.1-fiche-devis-* restent dans `etablissement/devis`. Le bloc « Réponse du client à un devis envoyé » va entier, `devis.md:37` à `:51` (`:51` en est un sous-point), avec `abonnements-formules.md:25` (aucun relevé des ouvertures du lien), dans `commun/lien-du-devis` et non dans la seule partie du lien : l’envoi qui crée le lien, le cachet du PDF accepté en ligne (`:47`), l’e-mail d’un envoi dont le lien ne vaut plus (`:48`) et la conversion (`:50`) sont des gestes de `etablissement/devis`. La partie du lien n’a donc aucune ligne propre. Le groupe du site public ne reprend ni cette page ni celle du lien de paiement.',
 'Attestation d’assurance décennale : les écrans de dépôt (E8.7-identite-attestations, N8.10-attestations-d-assurance*, N8.10-deposer-une-attestation*, N8.10-etablissements-couverts, N8.10-apercu-pdf-attestation-assurance-deposee) sont des onglets de l’écran « Identité » et restent dans `societe/identite`. Le bloc `hebergement-chantiers-location.md:91` à `:95` et S031 (`lois-a-relire.md:106`) vont dans `commun/chantiers`, avec l’avoir sur une situation (`:68`, `:74`) et la mention de certification (`:80` à `:90`) ; ce commun est nommé par `attestations-d-assurance`, `devis`, `factures`, `avoirs`, `chantiers` et `retenues-a-encaisser`, et doit l’être par `societe/identite`. Point ouvert : aucune table de l’attestation n’est nommée dans `cahier/2` ni dans un lot ; `societe/identite`, où elle se dépose, en sera propriétaire.',
 'Les lignes `territoires-et-ventes-hors-de-france.md:70`, `:71` et `:114` à `:118` touchent aussi les écrans de la TVA de la société (N7.8, N7.9) : `societe/tva` liste `commun/ventes-hors-de-france` dans ses communs.',
 'Les tables des chantiers, des retenues, de la taxe de séjour et des contrats de location ne sont pas encore dans `cahier/2` : leurs noms viennent des lots L31, L32 et L33 (`cahier/5`) ; la table des contrats de location n’y est pas nommée.',
 'Les identifiants `societe/charges`, `societe/fournisseurs`, `societe/etablissements`, `societe/donnees-personnelles`, `societe/stock-et-occasions` et `societe/identite` de `parties_d_autres_espaces` sont ceux de `decoupage/societe.json`.',
 'Restent dans `etablissement/caisse-securisee` : « Tout établissement a la caisse sécurisée » (`caisse-et-clotures.md:17`), le journal des événements (`:86` à `:89`), l’attestation (`:113` à `:118`), le registre signé (`:120`) et S073.' + (f' La table `attestations_editeur` (niveau Établissement, écrans N6.7-pdf-attestation-editeur-etablissement et N25.9-pdf-attestation-individuelle-editeur-version-maj, réponse de l’éditeur sur Q25.7 attendue) appartient à `{ATTESTATIONS_AILLEURS}`, où l’éditeur la remplit ; `caisse-securisee` la lit comme table d’une autre partie.' if ATTESTATIONS_AILLEURS else ' Elle prend la table `attestations_editeur` (niveau Établissement, écrans N6.7-pdf-attestation-editeur-etablissement et N25.9-pdf-attestation-individuelle-editeur-version-maj), qui ne se crée qu’avec la réponse de l’éditeur sur Q25.7 (point ouvert).'),
 'Livre de police : les blocs entiers `livre-de-police-et-occasion.md:15` à `:24` (« Le livre », dont la déclaration préalable de la société, la lecture et la présentation du livre ; le bloc va jusqu’à `:24`, ses sous-points `:21` à `:24` étant de même niveau que `:16` à `:20`), `:77` (registre des objets) et `:78` à `:87` (dépôt-vente) vont dans `commun/livre-de-police`, que nomment `etablissement/livre-de-police` et, dans l’espace de la société, `societe/stock-et-occasions`, où restent les écrans du récépissé, des livres de la société, du registre des objets et du dépôt-vente. ' + ('Les tables de niveau Société `declarations_prealables` et `pieces_declaration_prealable` quittent `etablissement/livre-de-police` pour `societe/stock-et-occasions`, où se saisit le récépissé (E12.2-avant-recepisse).' if SOCIETE_GARDE_DECLARATIONS else 'Les tables de niveau Société `declarations_prealables` et `pieces_declaration_prealable` doivent passer de `etablissement/livre-de-police` à `societe/stock-et-occasions`, où se saisit le récépissé (E12.2-avant-recepisse) ; comme `societe/stock-et-occasions` ne les liste pas encore, elles restent ici, pour n’être jamais sans partie propriétaire, et le générateur les retire de lui-même dès que la partie de la société les liste.'),
 'Tables, une seule partie propriétaire : ' + texte_fin + ' ; ' + texte_comptes + ' ; ' + texte_prefs + ' ; ' + texte_versements + ' ; nouvelles tables prises ici : ' + ('' if ATTESTATIONS_AILLEURS else '`attestations_editeur` (`caisse-securisee`), ') + '`fichiers_en_controle` (`factures-d-achat`, contrôle des fichiers de la pièce d’un achat ou d’un avoir fournisseur, `achats-et-stock.md:30`), `actions_traitees` (`caisse`, jeton unique de l’établissement, lu et écrit par l’action de chaque geste de la liste de `demandes-repetees.md`) et `sequences_documents` (`factures`).',
 'Chemins : `etablissement/services` suit le code existant (`Service`, et non `Prestation`) ; `app/Domain/LivreDePolice/**` est retiré, le domaine de `cahier/5` § 2.4 étant `Occasion` ; le code des clôtures et des caisses personnelles du domaine `Facturation` (`CloturerCaisseAction`, `FermerSaCaisseAction`, `ClotureCaissePersonnelle`, `CaissesDeLaSociete`…) est pris par `clotures-de-caisse` et `les-caisses`. Dans un domaine partagé (`Facturation`, `CaisseSecurisee`, `Catalogue`, `Achats`, `Stock`), une partie ne prend que les fichiers dont le nom porte ses mots ; seule `caisse-securisee` prend tout `CaisseSecurisee`, et les fichiers communs ne prennent plus de domaine entier ; `commun/documents-de-vente` ne garde que les séries, la numérotation, les mentions, les générateurs et les vues PDF des tickets, factures, avoirs, devis et reçus (`FacturePdf`, `AvoirPdf`, `DevisPdf`, `RecuPaiementPdf`, `resources/views/{factures,devis,avoirs,recus}/pdf.blade.php`, `resources/views/documents/pdf/**`) ; les PDF de clôture et du relevé des encaissements vont à `clotures-de-caisse` et `les-caisses`, la page de réponse du devis à `lien-du-devis`, le récapitulatif CSV du téléchargement à `telecharger-les-documents`. Point ouvert : `app/Domain/PaiementEnLigne/` et `app/Integrations/PaiementEnLigne/` ne sont pas dans `cahier/5` § 2.4 ; l’en-tête de `integrations-et-paiement-en-ligne.md` les nomme : à ajouter aux domaines que les lots ajoutent et aux intégrations de § 2.4 (recommandé), le plan les gardant en attendant.',
 'À faire dans `decoupage/societe.json` (ce groupe ne l’écrit pas) : ' + ('garder `*_create_declarations_prealables_table.php` et `*_create_pieces_declaration_prealable_table.php` dans `societe/stock-et-occasions`' if SOCIETE_GARDE_DECLARATIONS else 'ajouter `database/migrations/*_create_declarations_prealables_table.php` et `database/migrations/*_create_pieces_declaration_prealable_table.php` aux chemins de `societe/stock-et-occasions`, puis relancer le générateur de ce groupe, qui les retire alors de `etablissement/livre-de-police`') + ', et nommer `commun/livre-de-police` dans ses communs ; ' + ('' if STOCK_COMPTAGE_EXISTE else 'si `commun/stock-comptage-et-etat` (relecture du groupe de la société) se crée, le générateur de ce groupe-ci le nomme dans `etablissement/produits` ; ') + 'ajouter `commun/chantiers` aux communs de `societe/identite` ; ' + ('garder `*_create_changements_fin_exercice_table.php` dans `societe/parametres-fiscaux`, sa seule partie propriétaire' if SOCIETE_GARDE_FIN_EXERCICE else 'ajouter `*_create_changements_fin_exercice_table.php` à `societe/parametres-fiscaux`') + ' ; ' + ('garder `*_create_comptes_paiement_en_ligne_table.php` dans `societe/integrations`' if SOCIETE_GARDE_COMPTES else 'laisser `*_create_comptes_paiement_en_ligne_table.php` hors de `societe/integrations`') + ' ; ' + ('retirer `*_create_versements_prestataire_table.php` des chemins de `societe/banque`' if SOCIETE_GARDE_VERSEMENTS else 'laisser `*_create_versements_prestataire_table.php` hors de `societe/banque`') + ' ; ' + ('garder `*_create_preferences_tableau_de_bord_table.php` dans `societe/tableau-de-bord`' if SOCIETE_GARDE_PREFS else 'ajouter `*_create_preferences_tableau_de_bord_table.php` à `societe/tableau-de-bord`') + ' ; ' + ('`societe/integrations` gagne à nommer `commun/lien-de-paiement` (lien, passage, contestations et remboursements signalés, que montre l’espace de la société).' if L58_EXT else '`societe/integrations` et `societe/tableau-de-bord` gagnent à nommer `commun/lien-de-paiement` (`tableau-de-bord.md:58`, entrées de l’« À faire »).'),
]
if EXT_R:
    par_commun = collections.defaultdict(list)
    for i, c in EXT_R.items():
        par_commun[c].append(i)
    REMARQUES.append('Lignes de ce groupe qu’un autre groupe range dans un de ses fichiers communs (le groupe du cabinet, dans `decoupage/cabinet.json`) : '
                     + ' ; '.join(f'{plages(ids)} dans `{c}`, que nomment ' + ', '.join(f'`{x[len(E):]}`' for x in sorted(ext_lecteurs[c]))
                                  for c, ids in sorted(par_commun.items()))
                     + '. Ce fichier ne les liste plus, pour qu’aucune ligne ne soit rangée deux fois, et chaque partie d’ici qui les suivait nomme ce commun.'
                     + (' `tableau-de-bord.md:13` et `:14` quittent donc `commun/documents-de-vente`, que `tableau-de-bord` et `equipe-de-l-etablissement` ne nomment plus.' if A_FAIRE_EXT else '')
                     + (' `tableau-de-bord.md:58` quitte `commun/lien-de-paiement`, que `tableau-de-bord` ne nomme plus.' if L58_EXT else ''))
if IMPORTS:
    par_dest = collections.defaultdict(list)
    for i, c in IMPORTS.items():
        par_dest[c].append(i)
    REMARQUES.append('Lignes qu’un autre groupe range dans un fichier commun d’ici, en les listant dans ses propres `regles` (ce fichier ne les liste pas, et la taille estimée du commun les compte) : '
                     + ' ; '.join(f'{plages(ids)} (venues de ' + ', '.join(f'`{a}`' for a in sorted({part_r[i] for i in ids})) + f') dans `{c}`' for c, ids in sorted(par_dest.items()))
                     + ('. Les lignes de l’ancien `commun/calculs` viennent du groupe des autres espaces, qui fond ce commun dans `commun/calcul-des-ventes` : `vient_de` de celui-ci nomme `commun:calculs`, et chaque partie d’ici qui nommait `commun/calculs` nomme `commun/calcul-des-ventes`.' if CALCULS_FONDU else '.'))
if DOUBLE_AUTH:
    REMARQUES.append('`etablissement/paiement-en-ligne` nomme `commun/double-authentification` (groupe des autres espaces) : le code est redemandé pour connecter, reconnecter ou couper le compte Stripe d’un établissement (`connexion-et-securite.md:43`). Le compte bancaire d’un fournisseur (`:42`) est dans l’espace de la société, hors de ce groupe.')
grands = [x for x in IDS + CIDS if taille_p[x] > 20000 or nb_e[x] > 100]
REMARQUES.append('Tailles calculées (texte des lignes de règles seul) et écrans des plus grandes parties : '
                 + ' ; '.join(f'`{x}` {fr(taille_p[x])} caractères, {nb_e[x]} écrans' for x in sorted(grands, key=lambda k: -taille_p[k]))
                 + ' ; avec leurs sections d’écrans et de données, ces parties auront besoin des annexes `<partie>.ecrans.md` et `<partie>.donnees.md` prévues par les consignes.')

sortie = {
    'groupe': 'etablissement',
    'parties': [{k: p[k] for k in ('id', 'titre', 'espace', 'boutons', 'vient_de', 'description', 'paths', 'communs', 'lots')} for p in PARTIES],
    'parties_d_autres_espaces': AUTRES,
    'communs_proposes': [{k: c[k] for k in ('id', 'sujet', 'vient_de', 'paths', 'taille_estimee')} for c in COMMUNS],
    'ecrans': ecr,
    'regles': regles,
    'remarques': REMARQUES,
}
json.dump(sortie, open(SORTIE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('sortie', SORTIE)
print('parties', len(PARTIES), 'communs', len(COMMUNS), 'coupées', coupees)
print('écrans', len(ecr), 'règles', len(regles), 'paires niveau 0', len(paires_n0), 'dont base', paires_base)
print('attestations ailleurs', ATTESTATIONS_AILLEURS, 'lignes importées', len(IMPORTS), 'calculs fondu', CALCULS_FONDU, 'double auth', DOUBLE_AUTH, 'lignes prises par un autre groupe', len(EXT_R), sorted(set(EXT_R.values())), 'déclarations', SOCIETE_GARDE_DECLARATIONS, 'stock-comptage', STOCK_COMPTAGE_EXISTE, 'société garde comptes', SOCIETE_GARDE_COMPTES, 'fin exercice', SOCIETE_GARDE_FIN_EXERCICE, 'préférences', SOCIETE_GARDE_PREFS, 'versements', SOCIETE_GARDE_VERSEMENTS)
for c in COMMUNS:
    print(c['id'], c['taille_estimee'], c['vient_de'])
for x in IDS:
    print(x, taille_p[x], nb_e[x])
