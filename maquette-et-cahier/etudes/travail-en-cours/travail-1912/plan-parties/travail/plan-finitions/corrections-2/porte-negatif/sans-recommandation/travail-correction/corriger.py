"""Applique la critique du découpage (numéros 1, 2, 7 à 13 et 17 à 25).

Part de decoupage/avant-critique/*.json et écrit decoupage/*.json, chaque fichier relu par json.load.
Chaque changement vérifie qu'il trouve sa cible.
"""
import csv
import json
import re

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier'
SRC = f'{P}/decoupage/avant-critique'
GROUPES = ['autres', 'cabinet', 'etablissement', 'societe']
D = {g: json.load(open(f'{SRC}/{g}.json', encoding='utf-8')) for g in GROUPES}
LIGNES = {l['id']: l for l in csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t')}
ECRANS = [e for e in csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t')
          if not e['chemin'].startswith('#')]


# ---------------------------------------------------------------- outils
def partie(pid):
    res = [p for g in GROUPES for p in D[g]['parties'] if p['id'] == pid]
    assert len(res) == 1, f'partie introuvable ou en double : {pid}'
    return res[0]


def groupe_de(pid):
    res = [g for g in GROUPES for p in D[g]['parties'] if p['id'] == pid]
    assert len(res) == 1, pid
    return res[0]


def commun(cid):
    res = [c for g in GROUPES for c in D[g]['communs_proposes'] if c['id'] == cid]
    assert len(res) == 1, f'commun introuvable ou en double : {cid}'
    return res[0]


def existe(pid):
    return any(p['id'] == pid for g in GROUPES for p in D[g]['parties'] + D[g]['communs_proposes'])


def ajouter_commun(pid, cid):
    p = partie(pid)
    commun(cid)
    if cid not in p['communs']:
        p['communs'].append(cid)


def retirer_commun(pid, cid):
    p = partie(pid)
    assert cid in p['communs'], (pid, cid)
    p['communs'].remove(cid)


def ajouter_bouton(pid, libelle, sorte, comptes):
    p = partie(pid)
    assert all(b['libelle'] != libelle for b in p['boutons']), (pid, libelle)
    p['boutons'].append({'libelle': libelle, 'sorte': sorte, 'comptes': comptes})


def retirer_bouton(pid, libelle):
    p = partie(pid)
    n = len(p['boutons'])
    p['boutons'] = [b for b in p['boutons'] if b['libelle'] != libelle]
    assert len(p['boutons']) == n - 1, (pid, libelle)


def ajouter_liste(pid, cle, valeurs):
    p = partie(pid)
    for v in valeurs:
        if v not in p[cle]:
            p[cle].append(v)


def retirer_liste(pid, cle, valeurs):
    p = partie(pid)
    for v in valeurs:
        assert v in p[cle], (pid, cle, v)
        p[cle].remove(v)


def retirer_partie(pid):
    g = groupe_de(pid)
    D[g]['parties'] = [p for p in D[g]['parties'] if p['id'] != pid]


def set_regle(rid, cible, groupe):
    assert rid in LIGNES, rid
    trouve = False
    for g in GROUPES:
        for r in D[g]['regles']:
            if r['id'] == rid:
                r['partie'] = cible
                trouve = True
    if not trouve:
        D[groupe]['regles'].append({'id': rid, 'partie': cible})


def set_ecran(chemin, cible, groupe):
    assert any(e['chemin'] == chemin for e in ECRANS), chemin
    trouve = False
    for g in GROUPES:
        for e in D[g]['ecrans']:
            if e['chemin'] == chemin:
                e['partie'] = cible
                trouve = True
    if not trouve:
        D[groupe]['ecrans'].append({'chemin': chemin, 'partie': cible})


def pda(groupe, bouton):
    res = [x for x in D[groupe]['parties_d_autres_espaces'] if x['bouton'] == bouton]
    assert len(res) == 1, (groupe, bouton)
    return res[0]


def ajouter_pda(groupe, bouton, cible, raison):
    assert all(x['bouton'] != bouton for x in D[groupe]['parties_d_autres_espaces']), bouton
    D[groupe]['parties_d_autres_espaces'].append({'bouton': bouton, 'partie': cible, 'raison': raison})


def retirer_pda(groupe, bouton):
    pda(groupe, bouton)
    D[groupe]['parties_d_autres_espaces'] = [x for x in D[groupe]['parties_d_autres_espaces'] if x['bouton'] != bouton]


def remplacer(obj, cle, ancien, nouveau):
    assert ancien in obj[cle], (cle, ancien[:80])
    obj[cle] = obj[cle].replace(ancien, nouveau)


def remarque_remplacer(groupe, i, ancien, nouveau):
    assert ancien in D[groupe]['remarques'][i], (groupe, i, ancien[:80])
    D[groupe]['remarques'][i] = D[groupe]['remarques'][i].replace(ancien, nouveau)


def taille(ids):
    return sum(len(LIGNES[i]['texte']) + 1 for i in ids) + 1500


def plage(fichier, debut, fin, sauf=()):
    return [f'{fichier}:{n}' for n in range(debut, fin + 1) if n not in sauf and f'{fichier}:{n}' in LIGNES]


COMMUNS_SOCIETE = ['commun/isolation', 'commun/isolation-espace-de-la-societe', 'commun/developpement-et-securite',
                   'commun/ecrans-et-gestes', 'commun/emails-audit-et-fichiers', 'commun/conservation',
                   'commun/vitesse-et-tables-de-totaux', 'commun/outillage', 'commun/demandes-repetees',
                   'commun/isolation-cabinets']

# ---------------------------------------------------------------- 1. societe/controles
assert not existe('societe/controles')
D['societe']['parties'].append({
    'id': 'societe/controles',
    'titre': 'Contrôles',
    'espace': 'societe',
    'boutons': [
        {'libelle': 'Contrôles', 'sorte': 'entrée de menu',
         'comptes': 'Propriétaire, pour qui tient la comptabilité de la société (absent du menu de l’administrateur)'},
        {'libelle': 'Contrôles (menu de l’expert-comptable déclaré)', 'sorte': 'entrée de menu',
         'comptes': 'expert-comptable déclaré'},
    ],
    'vient_de': ['societe/controles'],
    'description': (
        'Page « Contrôles » de la comptabilité de la société, pour qui la tient (écrans N17.9, vue du propriétaire et vue de '
        'l’expert-comptable déclaré) : les contrôles du dossier d’un cabinet, calculés par le même code et de la même façon '
        'sur les soldes de la société, sans cycles ni visas ; calcul à l’ouverture de la page après un changement, au figement '
        'd’un mois et par « Relancer les contrôles », jamais à chaque écriture ; résultat gardé avec la date de son calcul ; '
        'un contrôle en anomalie n’empêche la clôture que là où une règle de clôture le dit. Ce n’est pas l’onglet « Contrôles » '
        'd’un dossier (cabinet/controles) : ses résultats sont ceux de la société, sans dossier ni cycle de révision, et '
        'la révision (feuilles maîtresses, visas, seuil de signification) reste au cabinet. Règle : '
        'comptabilite-cloture-banque-et-tresorerie.md:47, dans commun/controles-comptables.'),
    'paths': ['app/Filament/Societe/**/Controles*', 'tests/Feature/Societe/Controles*', 'tests/Browser/Societe/Controles*'],
    'communs': COMMUNS_SOCIETE + ['commun/ecritures-comptables', 'commun/controles-comptables',
                                  'commun/cloture-et-comptes-annuels', 'commun/banque-et-rapprochement',
                                  'commun/cabinet-hors-des-etablissements'],
    'lots': ['L104'],
})
for c in ['N17.9-controles-de-la-comptabilite-expert-comptable-declare.html',
          'N17.9-controles-de-la-comptabilite-proprietaire.html']:
    set_ecran(f'en-cours/images-module-17/{c}', 'societe/controles', 'societe')
retirer_pda('societe', 'Contrôles (menu de la société) et Contrôles (menu de l’expert-comptable déclaré)')
D['societe']['remarques'][5] = (
    'Contrôles : societe/controles est une partie de la société, recréée après la critique. Sa page « Contrôles » (N17.9, '
    'propriétaire et expert-comptable déclaré) montre les mêmes contrôles que l’onglet « Contrôles » d’un dossier du cabinet, '
    'calculés par le même code (comptabilite-cloture-banque-et-tresorerie.md:47 ; cahier/5, L104 : « même page que celle du '
    'cabinet »), mais pas sur les mêmes données : ceux du cabinet se gardent dans le dossier, avec son cycle de révision, ses '
    'feuilles maîtresses et ses visas (controles_revision, liée au dossier et au cycle), ceux de la société se gardent pour la '
    'société seule, sans dossier ni cycle. Deux boutons qui ouvrent des données différentes vont dans deux parties. La ligne :47 '
    'est dans commun/controles-comptables, que nomment societe/controles, cabinet/controles et societe/cloture-de-l-exercice.')
remarque_remplacer('societe', 10, 'N17.9 ×2 de societe/controles à cabinet/controles.',
                   'N17.9 ×2 restent à societe/controles (voir la remarque sur « Contrôles »).')
remarque_remplacer('societe', 18, 'vient_de, L104 et chemin de cabinet/controles (plus haut) ; ', '')
remarque_remplacer('societe', 18,
                   'et societe/controles comme lectrice de commun/controles-comptables (dans la société, c\'est '
                   'societe/cloture-de-l-exercice qui le nomme ; la page « Contrôles » est cabinet/controles).',
                   '; commun/controles-comptables est nommé, dans la société, par societe/controles et '
                   'societe/cloture-de-l-exercice.')

# ---------------------------------------------------------------- 23. commun/controles-comptables (sujet)
commun('commun/controles-comptables')['sujet'] = (
    'Contrôles de la comptabilité (comptabilite-cloture-banque-et-tresorerie.md:47) : les contrôles de la société sont ceux '
    'du dossier d’un cabinet, calculés par le même code et de la même façon, sans cycles ni visas. Lu par societe/controles '
    '(page « Contrôles » de la société), cabinet/controles (onglet « Contrôles » du dossier, où chaque contrôle se range dans '
    'un cycle, methodes-du-cabinet.md:35) et societe/cloture-de-l-exercice (anomalie qui empêche la clôture). Gardé à part, '
    'quoique d’une seule ligne, parce que deux parties de deux espaces le lisent.')

# ---------------------------------------------------------------- 2. commun/calculs
n_calculs = 0
for g in GROUPES:
    for p in D[g]['parties']:
        if 'commun/calculs' in p['communs']:
            i = p['communs'].index('commun/calculs')
            if 'commun/calcul-des-ventes' in p['communs']:
                p['communs'].pop(i)
            else:
                p['communs'][i] = 'commun/calcul-des-ventes'
            n_calculs += 1
assert n_calculs >= 4, n_calculs
for pid in ['cabinet/conseil-et-is', 'cabinet/declaration', 'cabinet/honoraires-a-facturer', 'cabinet/recettes-et-depenses']:
    assert 'commun/calcul-des-ventes' in partie(pid)['communs'], pid

# ---------------------------------------------------------------- 7. page d'opposition
oppositions = sorted(e['chemin'] for e in ECRANS if '/N25.20-opposition' in e['chemin'])
assert len(oppositions) == 8, oppositions
for c in oppositions:
    set_ecran(c, 'editeur/recuperations', 'autres')
rec = partie('editeur/recuperations')
for b in rec['boutons']:
    if b['libelle'] == 'Je m’oppose (page d’opposition)':
        b['libelle'] = ('Je m’oppose : page d’opposition à une récupération ou à un transfert (e-mail, « À faire » et '
                        'cloche de la société ; « À faire » de l’accueil du cabinet)')
        b['comptes'] = ('propriétaire et administrateurs de tous les établissements de la société ; propriétaire du '
                        'cabinet, pour la société de son cabinet (« À faire » de l’accueil du cabinet) ; pendant les sept '
                        'jours de la procédure, connecté, double authentification redemandée')
        break
else:
    raise AssertionError('bouton Je m’oppose')
ajouter_commun('editeur/recuperations', 'commun/double-authentification')
remplacer(rec, 'description', 'opposition de sept jours,',
          'opposition de sept jours et sa page « Je m’oppose » (N25.20, vue de la société et vue du propriétaire du cabinet, '
          'arrêtée, terminée), ouverte par l’e-mail, l’« À faire » et la cloche de la société et par l’« À faire » de l’accueil '
          'du cabinet, double authentification redemandée,')
sja = partie('societe/journal-d-audit')
retirer_bouton('societe/journal-d-audit', 'Opposition à une récupération ou à un transfert (e-mail, « À faire », cloche)')
retirer_liste('societe/journal-d-audit', 'paths', ['app/Domain/Tenancy/**/Opposition*', 'app/Filament/Societe/**/Opposition*',
                                                   'tests/**/Opposition*'])
retirer_commun('societe/journal-d-audit', 'commun/double-authentification')
remplacer(sja, 'description', ' ; page d\'opposition à une récupération ou à un transfert demandé à l\'éditeur', '')
ajouter_pda('societe', 'Opposition à une récupération ou à un transfert (e-mail, « À faire », cloche)', 'editeur/recuperations',
            'La page « Je m’oppose » (N25.20) écrit dans la procédure de récupération ou de transfert '
            '(demandes_recuperation, recuperations_propriete) et suit administration-de-l-editeur.md:50, rangées dans '
            'editeur/recuperations ; la page ne lit que la procédure en cours (:95).')
op = pda('cabinet', 'Opposition (« À faire » de l\'accueil du cabinet)')
op['partie'] = 'editeur/recuperations'
op['raison'] = ('Les écrans N25.20 de l’opposition vue par le propriétaire du cabinet sont la même page que ceux de la société '
                '(annotation : « la même page pour le cabinet ») : une seule partie, editeur/recuperations, qui a la table '
                'et la règle de la procédure.')
remplacer(partie('cabinet/accueil'), 'description', 'l\'opposition à societe/journal-d-audit',
          'l\'opposition à editeur/recuperations')
remarque_remplacer('societe', 17,
                   '« Opposition à une récupération ou à un transfert » (societe/journal-d-audit, où sont ses écrans N25.20)',
                   '« Opposition à une récupération ou à un transfert », devenu un renvoi vers editeur/recuperations, où sont '
                   'ses écrans N25.20, sa table et sa règle')

# ---------------------------------------------------------------- 8. vérification par courrier (commun) ; cabinet/verification gardée
courrier = plage('inscription-et-verification.md', 24, 46)
for i in courrier:
    assert LIGNES[i]['partie_etude'] == 'societe/verification', i
    set_regle(i, 'commun/verification-par-courrier', 'societe')
D['societe']['communs_proposes'].append({
    'id': 'commun/verification-par-courrier',
    'sujet': (
        'Vérification d’une société par courrier recommandé (inscription-et-verification.md:24-46, trois blocs entiers, sous '
        'leur ligne mère-titre :18) : envoi du courrier, son code, son QR code, son destinataire et son adresse, nouveau '
        'courrier et dépôt de pièces (:24-35) ; validation par le code ou par l’invitation acceptée d’un cabinet, attente du '
        'SIREN, page « Vérification » (:36-41) ; personne qui saisit le code et adresse de connexion du propriétaire (:42-46). '
        'Lu par societe/verification (« Vérification » et « Saisir le code du courrier »), cabinet/verification (blocs du '
        'courrier de « Vérification du cabinet », dont la société est vérifiée comme toute autre), acces/inscription '
        '(courrier qui part à la création de la société), societe/cabinet-comptable (validation par l’invitation d’un '
        'cabinet), editeur/a-traiter (pièces déposées) et editeur/recuperations (même procédure postale, :59).'),
    'vient_de': [],
    'paths': ['app/Domain/Tenancy/**/CodeDuCourrier*', 'app/Domain/Tenancy/**/PieceVerification*',
              'app/Domain/Tenancy/**/VerificationSociete*', 'app/Integrations/EnvoiRecommande/**',
              'app/Filament/Societe/**/CodeDuCourrier*', 'app/Filament/Cabinet/Pages/Verification*', 'tests/**/CodeDuCourrier*'],
    'taille_estimee': taille(courrier),
})
for pid in ['societe/verification', 'cabinet/verification', 'acces/inscription', 'societe/cabinet-comptable',
            'editeur/a-traiter', 'editeur/recuperations']:
    ajouter_commun(pid, 'commun/verification-par-courrier')
cv = partie('cabinet/verification')
cv['description'] = (
    'Vérification du cabinet : code d’activité 69.20Y ou 69.20Z, inscription au tableau de l’Ordre déclarée, sa '
    'revérification et son attestation, suspension, révocation et radiation (données propres au cabinet, table cabinets) ; '
    'la page montre aussi les blocs du courrier recommandé de la société du cabinet (où en est le courrier, destinataire, '
    'saisir le code, le courrier n’arrive pas), dont les règles sont dans commun/verification-par-courrier et les règles de '
    'l’Ordre dans commun/cabinets-et-liens.')
D['societe']['remarques'].append(
    'Réécritures de renvois devenus faux par commun/verification-par-courrier (même forme que la remarque des réécritures '
    'ci-dessus : id, texte exact avant, texte exact après) : administration-de-l-editeur.md:49, avant « (voir « Inscription '
    'et vérification de la société ») », après « (voir `commun/verification-par-courrier.md`, « Courrier recommandé ») » ; '
    'donnees-personnelles.md:45, avant « (voir « Inscription et vérification de la société ») », après « (voir '
    '`commun/verification-par-courrier.md`, « Courrier recommandé ») ». Les autres renvois au thème « Inscription et '
    'vérification de la société » visent des lignes restées dans societe/verification ou dans acces/inscription.')
D['cabinet']['remarques'].append(
    'Vérification : cabinet/verification reste une partie du cabinet, à côté de societe/verification. Les deux pages montrent '
    'le courrier recommandé de la société et son code (mêmes règles, inscription-et-verification.md:24-46, mises dans le '
    'fichier commun commun/verification-par-courrier), mais « Vérification du cabinet » ouvre en plus des données propres au '
    'cabinet, qu’aucune société n’a : code d’activité exigé, inscription à l’Ordre déclarée, sa revérification et son '
    'attestation, suspension, révocation et radiation du cabinet (table cabinets, cabinets.md:18-35 dans '
    'commun/cabinets-et-liens, S232 de L46). Deux boutons qui ouvrent des données différentes : deux parties.')

# ---------------------------------------------------------------- 9. identité du cabinet dans societe/identite
retirer_partie('cabinet/identite-du-cabinet')
si = partie('societe/identite')
ajouter_liste('societe/identite', 'vient_de', ['cabinet/identite-du-cabinet'])
ajouter_liste('societe/identite', 'lots', ['L46'])
ajouter_bouton('societe/identite', 'Identité du cabinet (menu du cabinet)', 'entrée de menu',
               'Propriétaire du cabinet (gestes) ; chaque membre du cabinet en lecture')
ajouter_liste('societe/identite', 'paths', ['app/Filament/Cabinet/Pages/IdentiteDuCabinet*', 'app/Domain/Cabinets/**/Identite*',
                                            'tests/Feature/Cabinets/Identite*', 'tests/Browser/Cabinet/IdentiteDuCabinet*'])
ajouter_liste('societe/identite', 'communs', ['commun/cabinets-et-liens', 'commun/equipe-du-cabinet',
                                              'commun/cabinet-hors-des-etablissements'])
si['description'] += (
    ' Dans l’espace du cabinet, « Identité du cabinet » (N13.2, N13.3, R13.5) ouvre la même identité, celle de la société du '
    'cabinet, que le propriétaire du cabinet modifie et que chaque membre lit, avec en lecture le code d’activité et '
    'l’inscription à l’Ordre (données de cabinet/verification) et la liste de ses établissements, où il facture ses honoraires.')
for c in ['images-module-13/N13.2-page-identite-cabinet-vue-lg-garnier.html',
          'images-module-13/N13.2-page-identite-cabinet-vue-sv-sarah-v.html',
          'images-module-13/N13.3-page-identite-cabinet-vue-ib-ines-b.html',
          'images-module-13/R13.5-identite-du-cabinet-membre.html',
          'images-module-13/R13.5-identite-du-cabinet.html']:
    set_ecran(f'en-cours/{c}', 'societe/identite', 'cabinet')
ajouter_pda('cabinet', 'Identité du cabinet (menu du cabinet)', 'societe/identite',
            'Même écran sur les mêmes données que « Identité » de la société (table societes, '
            'societe-et-etablissements.md:64-67) : l’identité légale et le siège de la société du cabinet ; les blocs du code '
            'd’activité et de l’Ordre y sont en lecture.')

# ---------------------------------------------------------------- 10. journal d'audit du cabinet dans societe/journal-d-audit
retirer_partie('cabinet/journal-d-audit')
ajouter_liste('societe/journal-d-audit', 'vient_de', ['cabinet/journaux-d-audit'])
ajouter_bouton('societe/journal-d-audit', 'Journal d’audit (menu du cabinet)', 'entrée de menu', 'Propriétaire du cabinet seul')
ajouter_liste('societe/journal-d-audit', 'paths', ['app/Filament/Cabinet/Pages/JournalDAudit*',
                                                   'tests/Feature/Cabinets/JournalDAudit*',
                                                   'tests/Browser/Cabinet/JournalDAudit*'])
ajouter_liste('societe/journal-d-audit', 'communs', ['commun/equipe-du-cabinet', 'commun/cabinets-et-liens'])
sja['description'] += (
    ' Dans l’espace du cabinet, « Journal d’audit » (R13.6, R25.1) ouvre le même journal, celui de la société du cabinet, '
    'actes de l’éditeur et événements des liens compris, au seul propriétaire du cabinet ; le « Journal des dossiers » reste '
    'cabinet/journal-des-dossiers.')
for c in ['images-module-13/R13.6-journal-d-audit-periode-vide.html', 'images-module-13/R13.6-journal-d-audit.html',
          'images-module-25/R25.1-journal-du-cabinet-actes-de-l-editeur.html']:
    set_ecran(f'en-cours/{c}', 'societe/journal-d-audit', 'cabinet')
ajouter_pda('cabinet', 'Journal d’audit (menu du cabinet)', 'societe/journal-d-audit',
            'Même table journal_audit et mêmes colonnes (Date, Catégorie, Qui, Quoi, Sur quoi) que le journal de la société : '
            'le cabinet est une société, son journal est celui de sa société.')
D['cabinet']['remarques'].append(
    'Identité du cabinet et journal d’audit du cabinet : fondus dans societe/identite et societe/journal-d-audit, qui ont '
    'chacune un bouton « (menu du cabinet) ». Ils ouvrent le même écran sur les mêmes données que la page de la société '
    '(table societes pour l’identité ; journal_audit pour le journal), le cabinet étant une société. Les écrans N13.2-'
    'page-identite-cabinet*, N13.3-page-identite-cabinet*, R13.5 vont à societe/identite ; R13.6 et R25.1 à '
    'societe/journal-d-audit ; « Journal des dossiers » (N16, R16.7), qui lit d’autres données, reste '
    'cabinet/journal-des-dossiers.')

# ---------------------------------------------------------------- 11. commun/stock
sv = commun('commun/stock-des-ventes')
sc = commun('commun/stock-comptage-et-etat')
lignes_stock = plage('achats-et-stock.md', 61, 65) + plage('achats-et-stock.md', 67, 88) + ['achats-et-stock.md:94',
                                                                                             'achats-et-stock.md:95']
sc['id'] = 'commun/stock'
sc['vient_de'] = list(sv['vient_de'])
sc['paths'] = sv['paths'] + [x for x in sc['paths'] if x not in sv['paths']]
sc['sujet'] = (
    'Stock des établissements : grand livre du stock et ses mouvements (vente, avoir, achat, inventaire, livre de police) et '
    'vente au-delà du stock disponible (achats-et-stock.md:61-65, :67-71) ; ajustement du stock à la main, comptage, casse '
    'et don, état du stock à une date (:72-88), limites (:94) et isolation du stock avancé (:95). Nommé par les parties '
    'qui font bouger le stock (etablissement/caisse, factures, avoirs, produits, factures-d-achat, avoirs-fournisseur, '
    'inventaire-d-ouverture, livre-de-police) et par celles qui le lisent (etablissement/telecharger-les-documents, '
    'societe/stock-et-occasions, societe/etablissements, cabinet/ventes-et-achats).')
sc['taille_estimee'] = taille(lignes_stock)
D['etablissement']['communs_proposes'] = [c for c in D['etablissement']['communs_proposes']
                                          if c['id'] != 'commun/stock-des-ventes']
for i in lignes_stock:
    set_regle(i, 'commun/stock', 'societe')
for g in GROUPES:
    for p in D[g]['parties']:
        nouv = []
        for c in p['communs']:
            c2 = 'commun/stock' if c in ('commun/stock-des-ventes', 'commun/stock-comptage-et-etat') else c
            if c2 not in nouv:
                nouv.append(c2)
        p['communs'] = nouv
for pid in ['etablissement/caisse', 'etablissement/factures', 'etablissement/avoirs', 'etablissement/produits',
            'etablissement/factures-d-achat', 'etablissement/avoirs-fournisseur', 'etablissement/inventaire-d-ouverture',
            'etablissement/livre-de-police', 'societe/etablissements', 'societe/stock-et-occasions',
            'etablissement/telecharger-les-documents', 'cabinet/ventes-et-achats']:
    ajouter_commun(pid, 'commun/stock')


def remplacer_partout(ancien, nouveau):
    for g in GROUPES:
        d = D[g]
        d['remarques'] = [r.replace(ancien, nouveau) for r in d['remarques']]
        for p in d['parties']:
            p['description'] = p['description'].replace(ancien, nouveau)
        for c in d['communs_proposes']:
            c['sujet'] = c['sujet'].replace(ancien, nouveau)
        for x in d['parties_d_autres_espaces']:
            x['raison'] = x['raison'].replace(ancien, nouveau)


remarque_remplacer('etablissement', 17,
                   'si `commun/stock-comptage-et-etat` (relecture du groupe de la société) se crée, le générateur de ce '
                   'groupe-ci le nomme dans `etablissement/produits` ; ',
                   '')
remplacer_partout('commun/stock-comptage-et-etat', 'commun/stock')
remplacer_partout('commun/stock-des-ventes', 'commun/stock')
remarque_remplacer('etablissement', 4, ' ; `commun/stock` (`achats-et-stock.md:61` à `:65` et `:67` à `:71`).',
                   '. L’ancien `commun/stock-des-ventes` (`achats-et-stock.md:61` à `:65` et `:67` à `:71`) est fondu dans '
                   '`commun/stock`, proposé par le groupe de la société avec `:72` à `:88`, `:94` et `:95`.')
D['societe']['remarques'].append(
    'Stock : commun/stock-comptage-et-etat (société) et commun/stock-des-ventes (établissement) se recouvraient ; ils ne font '
    'plus qu’un fichier commun, commun/stock (achats-et-stock.md:61-65, :67-88, :94, :95), proposé ici, nommé par chaque '
    'partie qui fait bouger le stock ou le lit, dont etablissement/telecharger-les-documents (état du stock, E5.12 et E14.3) '
    'et cabinet/ventes-et-achats (colonne « Stock fin de mois »). Les demandes de la remarque « À faire par le groupe du '
    'cabinet » ci-dessus sur ce commun, sur commun/lecture-seule-et-fermeture et sur les sous-onglets de « Comptabilité » '
    'sont faites dans cabinet.json et etablissement.json.')

remarque_remplacer('societe', 14, 'achats-et-stock.md:40 et :62, avant', 'achats-et-stock.md:40, avant')
remarque_remplacer('societe', 14, '« voir `commun/stock.md`, « Comptage, casse et don » ».',
                   '« voir `commun/stock.md`, « Comptage, casse et don » » ; :62 n’en a pas besoin, étant dans commun/stock '
                   'avec « Comptage, casse et don ».')

# ---------------------------------------------------------------- 12. lecture seule et fermeture
for pid in ['etablissement/caisse', 'etablissement/les-caisses', 'etablissement/reglages-de-la-caisse',
            'etablissement/clotures-de-caisse', 'etablissement/clients', 'etablissement/devis', 'etablissement/lien-du-devis',
            'etablissement/factures', 'etablissement/avoirs', 'etablissement/paiements', 'etablissement/e-reporting',
            'etablissement/telecharger-les-documents', 'etablissement/chantiers', 'etablissement/retenues-a-encaisser',
            'etablissement/taxe-de-sejour', 'etablissement/sejours-en-cours', 'etablissement/contrats-de-location',
            'etablissement/produits', 'etablissement/services', 'etablissement/factures-d-achat',
            'etablissement/commandes-aux-fournisseurs', 'etablissement/avoirs-fournisseur',
            'etablissement/inventaire-d-ouverture', 'etablissement/livre-de-police', 'etablissement/equipe-de-l-etablissement',
            'etablissement/factures-et-devis', 'etablissement/prix-de-vente', 'etablissement/relances',
            'etablissement/paiement-en-ligne', 'etablissement/lien-de-paiement', 'cabinet/dossiers', 'cabinet/fiche']:
    ajouter_commun(pid, 'commun/lecture-seule-et-fermeture')

# ---------------------------------------------------------------- 13. facture électronique
for pid in ['etablissement/factures', 'etablissement/avoirs']:
    ajouter_commun(pid, 'commun/facture-electronique')

# ---------------------------------------------------------------- 17. lignes mères-titres
MERES = ['comptes-et-equipe.md:16', 'comptes-et-equipe.md:19', 'inscription-et-verification.md:18',
         'inscription-et-verification.md:64', 'connexion-et-securite.md:20', 'connexion-et-securite.md:68',
         'outillage.md:23', 'emails-audit-fichiers.md:14', 'emails-audit-fichiers.md:77', 'achats-et-stock.md:21',
         'caisse-et-clotures.md:16', 'catalogue.md:18', 'societe-et-etablissements.md:36', 'societe-et-etablissements.md:64',
         'declaration-de-tva.md:12', 'documents-de-vente.md:16', 'paiements-et-avoirs.md:14', 'prix-et-tva.md:22',
         'hebergement-chantiers-location.md:23', 'hebergement-chantiers-location.md:65', 'livre-de-police-et-occasion.md:14',
         'devis.md:16', 'prix-et-tva-des-achats.md:14']
for m in MERES:
    assert m in LIGNES, m
assert len(set(MERES)) == len(MERES)
D['autres']['meres_titres'] = MERES
D['autres']['remarques'][5] = (
    'Lignes mères-titres : la clé « meres_titres » (lue par outils/appliquer_decoupage.py dans tous les fichiers du '
    'découpage) liste les 23 lignes « Nom du thème : … », tête d’un thème ou d’un sous-thème, dont les sous-puces forment des '
    'blocs qui se lisent seuls et peuvent aller dans d’autres parties ; la porte refuse toute autre sous-puce séparée de sa '
    'mère. Liste unique, réunie des remarques des quatre groupes, plus prix-et-tva-des-achats.md:14 (« Achats », titre seul), '
    'chaque mère relue avec ses sous-puces. Une mère qui porte aussi une règle à elle la garde dans sa partie. '
    'societe-et-etablissements.md:64 (« Identité et réglages communs ») y est, quoique sa sous-puce :68 commence par « Elle '
    'porte aussi les réglages fiscaux communs » : « Elle » est la société, ce que dit la page de la société qui la porte '
    '(societe/parametres-fiscaux) ; ramener :68 et ses sous-points dans societe/identite viderait « Paramètres fiscaux » de '
    'ses règles. Restent hors de la liste : integrations-et-paiement-en-ligne.md:44, dont toutes les sous-puces sont avec '
    'elle dans commun/lien-de-paiement, et tableau-de-bord.md:13, qui est une règle (qui vend) et dont le bloc est entier '
    'dans commun/a-faire.')
remarque_remplacer('etablissement', 3, '(sa sous-puce `:48` est dans `societe/banque`)',
                   '(sa sous-puce `:48` la suit dans `commun/lien-de-paiement`, ce n’est donc pas une mère-titre)')
remarque_remplacer('etablissement', 3, 'Le script `appliquer_decoupage.py` a besoin d’une exception pour ces lignes de niveau 0.',
                   'Ces lignes de niveau 0, sauf `integrations-et-paiement-en-ligne.md:44` et `tableau-de-bord.md:13`, sont '
                   'dans la clé « meres_titres » de `decoupage/autres.json`, que lit `appliquer_decoupage.py`.')
remarque_remplacer('societe', 15,
                   'ils ont besoin de la liste d\'exceptions des lignes mères-titres que propose le groupe des autres espaces '
                   '(« Parentes-titres »), à laquelle s\'ajoutent societe-et-etablissements.md:36 et :64 et '
                   'declaration-de-tva.md:12.',
                   'ces mères sont dans la clé « meres_titres » de decoupage/autres.json, que lit appliquer_decoupage.py.')
remarque_remplacer('societe', 18, 'et figure dans la liste « Parentes-titres » de ce groupe, sans laquelle la porte refuse '
                                  'cette sous-puce', 'et figure dans la clé « meres_titres » de decoupage/autres.json, sans '
                                                     'laquelle la porte refuse cette sous-puce')

# ---------------------------------------------------------------- 18. double authentification du cabinet
for pid in ['cabinet/membres-et-equipes', 'cabinet/mission', 'cabinet/conseil-et-is']:
    ajouter_commun(pid, 'commun/double-authentification')

# ---------------------------------------------------------------- 19. trésorerie et TVA sur la marge
ajouter_commun('cabinet/conseil-et-is', 'commun/tresorerie-et-impots')
for pid in ['societe/stock-et-occasions', 'societe/tva']:
    ajouter_commun(pid, 'commun/tva-sur-la-marge')

# ---------------------------------------------------------------- 20. boutons cités par un renvoi
pda('societe', 'Le dossier vu par le cabinet (sous-menu « Mon cabinet »)')
ajouter_bouton('cabinet/synthese', 'Le dossier vu par le cabinet (sous-menu « Mon cabinet »)', 'sous-menu',
               'Propriétaire et administrateur de tous les établissements de la société cliente liée, en lecture seule ; le '
               'miroir s’ouvre sur l’onglet « Synthèse »')
ajouter_liste('cabinet/synthese', 'lots', ['L70'])  # L70 code la vue miroir, que ce bouton ouvre
remarque_remplacer('societe', 18, 'L70 à cabinet/synthese ; ', '')
pda('societe', 'Poser une question sur cet écran (miroir « Le dossier vu par le cabinet »)')
ajouter_bouton('cabinet/echanges', 'Poser une question sur cet écran (miroir « Le dossier vu par le cabinet »)',
               'page hors menu',
               'Propriétaire et administrateur de tous les établissements de la société cliente liée, depuis un onglet du '
               'miroir')
pda('autres', 'Mes établissements (menu du compte)')
ajouter_bouton('etablissement/tableau-de-bord', 'Mes établissements (menu du compte)', 'entrée de menu',
               'Comptes de l’espace de la société (propriétaire, administrateurs), chacun pour les seuls établissements de sa '
               'portée ; la session passe dans le panneau de l’établissement choisi')
pda('autres', 'Postes reconnus (lien du profil)')
ajouter_bouton('etablissement/postes-reconnus', 'Postes reconnus (lien du profil)', 'page hors menu',
               'Propriétaire, responsable de l’établissement et administrateur autorisé à nommer et retirer les responsables, '
               'depuis leur profil ; le profil ne montre les postes qu’en lecture')
for page, pid in [('Identité', 'societe/identite'), ('Paramètres fiscaux', 'societe/parametres-fiscaux'),
                  ('Charges', 'societe/charges'), ('TVA', 'societe/tva'), ('Comptabilité', 'societe/comptabilite')]:
    lib = f'Cadre rouge d’une ouverture : {page}'
    assert pda('autres', lib)['partie'] == pid
    ajouter_bouton(pid, lib, 'page hors menu',
                   'Opérateur de l’éditeur qui a pris l’ouverture, en lecture seule, 24 heures au plus (la page s’ouvre '
                   'depuis editeur/ouvertures, où sont les écrans N25.11-cadre-rouge-*)')
    ajouter_commun(pid, 'commun/ouvertures-de-l-editeur')
D['autres']['remarques'].append(
    'Cadre rouge d’une ouverture : les quatre écrans N25.11-cadre-rouge-* (identité, paramètres fiscaux, charges, TVA) restent '
    'dans editeur/ouvertures, qui ouvre la lecture, la trace et la referme ; chaque page de la société qu’une ouverture peut '
    'montrer (societe/identite, societe/parametres-fiscaux, societe/charges, societe/tva, societe/comptabilite) a le bouton '
    '« Cadre rouge d’une ouverture : … » et nomme commun/ouvertures-de-l-editeur, dont les règles disent ce que la page '
    'montre et cache en lecture seule (administration-de-l-editeur.md:40-46).')

# ---------------------------------------------------------------- 21. sous-onglets de « Comptabilité » du dossier
cpt = pda('cabinet', 'Comptabilité (onglet du dossier en « Tenue dans PILIQI », espace du cabinet), et ses sous-onglets')
cpt['bouton'] = 'Comptabilité (onglet du dossier en « Tenue dans PILIQI », espace du cabinet)'
cpt['raison'] = cpt['raison'].replace(
    'Ses 10 écrans', 'L’onglet ouvre d’abord le sous-onglet « Écritures » ; chaque autre sous-onglet a son renvoi ci-dessous. '
                     'Ses 10 écrans')
for lib, pid in [
        ('Lettrage (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'societe/lettrage'),
        ('Grand livre et Balance (sous-onglets de « Comptabilité » du dossier en « Tenue dans PILIQI »)',
         'societe/grand-livre-et-balance'),
        ('Immobilisations (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI »)', 'societe/immobilisations'),
        ('Travaux d’inventaire, Clôture, Comptes annuels et liasse (sous-onglets de « Comptabilité » du dossier en '
         '« Tenue dans PILIQI »)', 'societe/cloture-de-l-exercice')]:
    assert any(b['libelle'] == lib for b in partie(pid)['boutons']), (pid, lib)
    ajouter_pda('cabinet', lib, pid,
                'En « Tenue dans PILIQI », le cabinet tient la comptabilité de la société dans les pages de la société '
                '(cabinet-hors-des-etablissements.md:40, :44) : ce sous-onglet est la page de la société du même nom.')
remarque_remplacer('societe', 18,
                   'dans parties_d_autres_espaces, remplacer « Comptabilité (onglet du dossier en « Tenue dans PILIQI »), et '
                   'ses sous-onglets » → societe/ecritures par un renvoi par sous-onglet : Écritures → societe/ecritures, '
                   'Lettrage → societe/lettrage, Grand livre et Balance → societe/grand-livre-et-balance, Immobilisations → '
                   'societe/immobilisations, Travaux d\'inventaire, Clôture, Comptes annuels et liasse → '
                   'societe/cloture-de-l-exercice, Fichier des écritures → societe/fichier-des-ecritures ; ',
                   '')

# ---------------------------------------------------------------- 22. attestations d'assurance et bilan d'ouverture
att = pda('etablissement', 'Identité · Attestations d’assurance (espace de la société)')
assert att['partie'] == 'societe/identite'
ajouter_bouton('societe/identite', 'Identité · Attestations d’assurance (espace de la société)', 'page hors menu',
               'Propriétaire et administrateur de tous les établissements, qui déposent l’attestation d’assurance décennale '
               'et choisissent les établissements couverts (onglet de « Identité »)')
ajouter_bouton('societe/tenue-de-l-exercice', 'Bilan d’ouverture (dossier en « Tenue dans PILIQI »)', 'page hors menu',
               'Équipe du dossier du cabinet lié qui tient la comptabilité de la société')
ajouter_pda('cabinet', 'Bilan d’ouverture (dossier en « Tenue dans PILIQI »)', 'societe/tenue-de-l-exercice',
            'En « Tenue dans PILIQI », le cabinet tient la comptabilité de la société (production-comptable-du-cabinet.md:16, '
            'cabinet-hors-des-etablissements.md:40) : le bilan d’ouverture est celui de la société (N11.14, table '
            'imports_ecritures), validé par qui tient la comptabilité (comptabilite-cloture-banque-et-tresorerie.md:24-28).')
remplacer(partie('cabinet/bilan-d-ouverture'), 'description', 'contrôlé puis validé.',
          'contrôlé puis validé. Elle ne sert qu’aux dossiers dont le cabinet tient la comptabilité dans le dossier (client '
          'non lié, exercice « Tenue par mon cabinet », production-comptable-du-cabinet.md:16) ; en « Tenue dans PILIQI », '
          'le bilan d’ouverture est celui de la société, societe/tenue-de-l-exercice (renvoi dans parties_d_autres_espaces).')

# ---------------------------------------------------------------- 23. sujets des communs
pce = commun('commun/plan-de-comptes-et-editions')
pce['sujet'] = (
    'Plan de comptes de la société, subdivisions et désignations des comptes de PILIQI '
    '(comptabilite-cloture-banque-et-tresorerie.md:55-61, la ligne mère et toutes ses sous-puces). Lu par « Grand livre » et '
    '« Balance » de la société (bouton « Plan de comptes »), par la saisie des écritures, et par les onglets « Comptes » et '
    '« Écritures » du dossier et « Méthodes du cabinet » (plan standard). Les éditions du livre-journal et du grand livre '
    '(comptabilite.md:35-36) sont dans commun/ecritures-comptables. Vient de societe/grand-livre-et-balance.')
eqc = commun('commun/equipe-du-cabinet')
remplacer(eqc, 'sujet', 'comptes des membres, double authentification, qualités',
          'comptes des membres, rappel de la double authentification obligatoire (equipe-du-cabinet.md:17, dont les règles '
          'sont dans commun/double-authentification), qualités')
for pid in ['societe/grand-livre-et-balance']:
    for c in ['commun/ecritures-comptables', 'commun/plan-de-comptes-et-editions']:
        assert c in partie(pid)['communs'], (pid, c)

# ---------------------------------------------------------------- 24. lots transversaux
D['autres']['lots_transversaux'] = [
    {'lot': 'L85', 'sujet': 'Analyse statique au plus strict (Larastan, Psalm), couverture et tests de mutation sur tout le '
                            'code, par la CI : aucun écran ni aucune table.'},
    {'lot': 'L89', 'sujet': 'Passage de toute la suite de tests sous faketime aux changements d’heure et d’année, par la CI : '
                            'aucun écran ni aucune table.'},
    {'lot': 'L109', 'sujet': 'Hébergement chez Scaleway, sauvegardes chiffrées et test de restauration trimestriel : '
                             'infrastructure, aucun écran ni aucune table.'},
]
for pid in ['commun/menu-du-compte', 'commun/coquille-des-ecrans', 'commun/recherche']:
    ajouter_liste(pid, 'lots', ['L86'])

# ---------------------------------------------------------------- 25. pages du site public hors du relevé
SP = [('SP1-accueil', 'site-public/accueil'), ('SP2-ce-que-fait-piliqi', 'site-public/ce-que-fait-piliqi'),
      ('SP3-facture-electronique', 'site-public/facture-electronique'),
      ('SP4-caisse-securisee', 'site-public/caisse-securisee'),
      ('SP5-pour-votre-activite', 'site-public/pour-votre-activite'), ('SP6-cabinets', 'site-public/cabinets'),
      ('SP7-securite-et-donnees', 'site-public/securite-et-donnees'), ('SP8-abonnements', 'site-public/abonnements'),
      ('SP9-commencer', 'site-public/commencer'), ('SP10-aide-et-contact', 'site-public/aide-et-contact'),
      ('SP11-demonstration', 'site-public/demonstration'), ('SP13-avec-votre-comptable', 'site-public/avec-votre-comptable'),
      ('SP14-aide', 'site-public/aide'), ('SP14-aide-page-introuvable', 'site-public/aide'),
      ('SP14-aide-recherche-sans-reponse', 'site-public/aide'),
      ('SP15-aide-emettre-les-factures-repetees', 'site-public/aide'),
      ('SP16-aide-enregistrer-un-paiement-recu', 'site-public/aide')]
D['autres']['ecrans_hors_releve'] = [{'chemin': f'en-cours/site-public/{n}.html', 'partie': pid} for n, pid in SP]
for e in D['autres']['ecrans_hors_releve']:
    assert existe(e['partie']), e
    open(f"{M}/{e['chemin']}", encoding='utf-8').close()
D['autres']['remarques'][1] = (
    'Site public : une partie par page, comme le veulent les consignes. Les pages ne sont pas dans le relevé des écrans '
    '(ecrans-par-partie.tsv) ; la clé « ecrans_hors_releve » les range (chemin → partie), et outils/appliquer_decoupage.py '
    'les compte pour leur partie : SP1 à SP11 et SP13 chacune dans la partie de son nom, SP14 (sommaire, page introuvable, '
    'recherche sans réponse), SP15 et SP16 dans site-public/aide. SP12 (en-cours/site-public/SP12-etat-du-service.html) n’a '
    'pas de partie : décidé, sans page ni lien « État du service » (outillage.md:79-80, L110, S264) ; le code suit la règle, '
    'l’image de SP12 et les liens « État du service » des pieds et de la carte « Après une panne » de SP7 ne se codent pas.')
D['autres']['remarques'][2] = (
    'Parties du site public sans ligne de règle : site-public/accueil, ce-que-fait-piliqi, facture-electronique, '
    'caisse-securisee, pour-votre-activite, cabinets, securite-et-donnees, commencer, avec-votre-comptable et site-public/aide '
    'n’ont aucune ligne propre (leurs règles sont dans commun/site-public, commun/outillage et commun/ecrans-et-gestes) ; '
    'leurs pages, rangées par « ecrans_hors_releve », font qu’elles ne sont pas vides. Aucune ligne n’y est rangée pour '
    'cacher un signalement.')
remarque_remplacer('autres', 3, 'Fichiers communs : 17 ', 'Fichiers communs de ce groupe : 17 ')
remarque_remplacer('autres', 4, 'un oubli resterait muet.', 'un oubli resterait muet. C’est fait dans les quatre groupes '
                                                             '(aucune partie ne nomme plus commun/calculs).')
D['autres']['remarques'].append(
    'Clés lues par outils/appliquer_decoupage.py en plus des parties, des écrans et des lignes : « meres_titres » (lignes '
    'mères-titres), « ecrans_hors_releve » (pages du site public hors du relevé) et « lots_transversaux » (lots de cahier/5 '
    'sans écran ni table : L85, L89, L109 ; un fichier commun ne porte pas de lot). L86 code des écrans (menu du compte, '
    'pages du serveur, palette Ctrl K) : il est dans les lots de commun/menu-du-compte, commun/coquille-des-ecrans et '
    'commun/recherche, sa matrice de tests couvrant en plus chaque écran de tout le logiciel. La porte refuse un lot de cahier/5 '
    'qui n’est ni dans une partie ni dans « lots_transversaux », hors les lots retirés (L81, L101), et range dans la partie '
    '« retirée » un écran dont l’ancienne partie est « aucune (retirée) » (API, transferts et notifications retirés), sauf '
    's’il est réaffecté.')

def lecteurs(cid):
    return sorted(p['id'] for g in GROUPES for p in D[g]['parties'] if cid in p['communs'])


remarque_remplacer('autres', 3, 'commun/ouvertures-de-l-editeur par editeur/ouvertures, editeur/societes et editeur/a-traiter ; '
                                'commun/double-authentification par acces/connexion et acces/profil ;',
                   'commun/ouvertures-de-l-editeur par ' + ', '.join(lecteurs('commun/ouvertures-de-l-editeur')) + ' ; '
                   'commun/double-authentification par ' + ', '.join(lecteurs('commun/double-authentification')) + ' ;')
remplacer(partie('editeur/ouvertures'), 'description',
          'et la page « Assistance de PILIQI » de la société (societe/assistance).',
          ', la page « Assistance de PILIQI » de la société (societe/assistance) et les cinq pages de la société lues dans '
          'le cadre rouge (societe/identite, societe/parametres-fiscaux, societe/charges, societe/tva, societe/comptabilite).')

# ---------------------------------------------------------------- contrôles et écriture
ids_communs = {c['id'] for g in GROUPES for c in D[g]['communs_proposes']}
ids_parties = {p['id'] for g in GROUPES for p in D[g]['parties']}
for g in GROUPES:
    for p in D[g]['parties']:
        assert len(p['communs']) == len(set(p['communs'])), p['id']
        for c in p['communs']:
            assert c in ids_communs, (p['id'], c)
    for x in D[g]['parties_d_autres_espaces']:
        assert x['partie'] in ids_parties | ids_communs, x
for mort in ['commun/calculs', 'commun/stock-des-ventes', 'commun/stock-comptage-et-etat', 'cabinet/identite-du-cabinet',
             'cabinet/journal-d-audit']:
    for g in GROUPES:
        for p in D[g]['parties']:
            assert mort not in p['communs'] and p['id'] != mort, (mort, p['id'])
        for c in D[g]['communs_proposes']:
            assert c['id'] != mort
        for r in D[g]['regles']:
            assert r['partie'] != mort, (mort, r)
        for e in D[g]['ecrans']:
            assert e['partie'] != mort, (mort, e)
        for x in D[g]['parties_d_autres_espaces']:
            assert x['partie'] != mort, (mort, x)

for g in GROUPES:
    chemin = f'{P}/decoupage/{g}.json'
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(D[g], f, ensure_ascii=False, indent=1)
        f.write('\n')
    json.load(open(chemin, encoding='utf-8'))
print('écrit :', ', '.join(GROUPES))
