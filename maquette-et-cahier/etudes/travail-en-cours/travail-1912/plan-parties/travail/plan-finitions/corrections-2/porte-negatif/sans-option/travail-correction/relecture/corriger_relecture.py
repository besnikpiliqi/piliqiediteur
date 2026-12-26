"""Applique les constats de la relecture adversariale au découpage (decoupage/*.json).

Relançable : part toujours de travail-correction/sauvegarde-avant-relecture/ et réécrit decoupage/*.json.
Chaque fichier écrit est relu par json.load.
"""
import json
import sys

P = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
SAUVE = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail-correction/sauvegarde-avant-relecture'
GROUPES = ['autres', 'cabinet', 'etablissement', 'societe']
G = {g: json.load(open(f'{SAUVE}/{g}.json', encoding='utf-8')) for g in GROUPES}


def partie(pid):
    for g in GROUPES:
        for p in G[g]['parties']:
            if p['id'] == pid:
                return p
    raise KeyError(pid)


def commun(cid):
    for g in GROUPES:
        for c in G[g].get('communs_proposes', []):
            if c['id'] == cid:
                return c
    raise KeyError(cid)


def entree(pid):
    try:
        return partie(pid)
    except KeyError:
        return commun(pid)


def motif(t):
    return f'database/migrations/*_create_{t}_table.php'


def deplacer_table(t, de, vers):
    a, b = partie(de), partie(vers)
    assert t in a['tables'], (t, de)
    a['tables'].remove(t)
    a['paths'].remove(motif(t))
    assert t not in b['tables'], (t, vers)
    b['tables'].append(t)
    b['tables'].sort()
    b['paths'].append(motif(t))


def ajouter_lot(pid, lot):
    p = partie(pid)
    if lot not in p['lots']:
        p['lots'].append(lot)


def ajouter_commun(pid, cid):
    p = partie(pid)
    if cid not in p['communs']:
        p['communs'].append(cid)


def ranger_regle(i, cible):
    """Range la ligne i dans cible : met à jour les réaffectations qui la citent, sinon en ajoute une au groupe de la cible."""
    vus = 0
    for g in GROUPES:
        for r in G[g].get('regles', []):
            if r['id'] == i:
                r['partie'] = cible
                vus += 1
    if not vus:
        for g in GROUPES:
            ids = {p['id'] for p in G[g]['parties']} | {c['id'] for c in G[g].get('communs_proposes', [])}
            if cible in ids:
                G[g].setdefault('regles', []).append({'id': i, 'partie': cible})
                return
        raise KeyError(cible)


def remplacer(texte, avant, apres):
    assert texte.count(avant) == 1, (avant[:90], texte.count(avant))
    return texte.replace(avant, apres)


def remarque(g, debut):
    """Indice de la remarque du groupe g qui commence par debut (une seule)."""
    idx = [i for i, r in enumerate(G[g]['remarques']) if isinstance(r, str) and r.startswith(debut)]
    assert len(idx) == 1, (g, debut, idx)
    return idx[0]


def changer_remarque(g, debut, avant, apres):
    i = remarque(g, debut)
    G[g]['remarques'][i] = remplacer(G[g]['remarques'][i], avant, apres)


def poser_remarque(g, debut, texte):
    i = remarque(g, debut)
    G[g]['remarques'][i] = texte


# ---------------------------------------------------------------------------------------------------------------
# Constat 1 : mères-titres réduites aux titres seuls ; cinq mères qui portent une règle vont dans leur commun ;
# les autres sont citées en renvoi (clé « meres_en_renvoi ») par la partie ou le commun de chaque sous-puce séparée.
TITRES_SEULS = ['connexion-et-securite.md:20', 'societe-et-etablissements.md:64', 'declaration-de-tva.md:12',
                'hebergement-chantiers-location.md:23', 'hebergement-chantiers-location.md:65', 'devis.md:16',
                'prix-et-tva-des-achats.md:14']
G['autres']['meres_titres'] = TITRES_SEULS
for i, c in [('achats-et-stock.md:21', 'commun/stock'), ('caisse-et-clotures.md:16', 'commun/journee-de-caisse'),
             ('paiements-et-avoirs.md:14', 'commun/encaissements'),
             ('livre-de-police-et-occasion.md:14', 'commun/livre-de-police'),
             ('inscription-et-verification.md:18', 'commun/verification-par-courrier')]:
    ranger_regle(i, c)
ajouter_commun('etablissement/commandes-aux-fournisseurs', 'commun/stock')
ajouter_commun('etablissement/caisse-securisee', 'commun/journee-de-caisse')
ajouter_commun('etablissement/reglages-de-la-caisse', 'commun/journee-de-caisse')
ajouter_commun('etablissement/relances', 'commun/encaissements')
RENVOIS = {
    # mères qui restent dans une partie (leur règle est de cette partie)
    'catalogue.md:18': ['etablissement/produits', 'etablissement/services', 'etablissement/taxe-de-sejour',
                        'etablissement/relances', 'societe/fournisseurs', 'commun/encaissements',
                        'commun/ecrans-et-gestes', 'commun/calcul-des-ventes'],
    'comptes-et-equipe.md:16': ['acces/inscription', 'etablissement/equipe-de-l-etablissement', 'societe/remunerations',
                                'commun/documents-de-vente', 'etablissement/caisse', 'commun/emails-audit-et-fichiers'],
    'comptes-et-equipe.md:19': ['commun/conditions-generales', 'societe/cabinet-comptable'],
    'connexion-et-securite.md:68': ['etablissement/postes-reconnus'],
    'inscription-et-verification.md:64': ['etablissement/la-societe'],
    'societe-et-etablissements.md:36': ['societe/parametres-fiscaux', 'societe/identite'],
    # mères rangées dans un commun, dont une sous-puce est dans un commun plus lu que le leur
    'achats-et-stock.md:21': ['commun/vitesse-et-tables-de-totaux'],
    'caisse-et-clotures.md:16': ['commun/encaissements', 'commun/documents-de-vente', 'commun/conservation'],
    'paiements-et-avoirs.md:14': ['commun/lien-de-paiement'],
    'livre-de-police-et-occasion.md:14': ['commun/tva-sur-la-marge'],
}
for m, pids in RENVOIS.items():
    for pid in pids:
        e = entree(pid)
        e.setdefault('meres_en_renvoi', [])
        if m not in e['meres_en_renvoi']:
            e['meres_en_renvoi'].append(m)

# ---------------------------------------------------------------------------------------------------------------
# Constat 4 : commun/lecture-seule-et-fermeture
for pid in ['societe/charges', 'societe/tva', 'societe/declaration-ca3', 'societe/comptes']:
    ajouter_commun(pid, 'commun/lecture-seule-et-fermeture')

# Constat 7 : commun/verification-par-courrier lu par acces/connexion
ajouter_commun('acces/connexion', 'commun/verification-par-courrier')
c = commun('commun/verification-par-courrier')
c['sujet'] = remplacer(c['sujet'], 'acces/inscription (courrier qui part à la création de la société), ',
                       'acces/inscription (courrier qui part à la création de la société), acces/connexion (test '
                       'anti-robot de « Mot de passe oublié » et adresse de connexion qui ne sert qu’une fois '
                       'confirmée, :32, :45, :46), ')
c['sujet'] = remplacer(c['sujet'], '(inscription-et-verification.md:24-46, trois blocs entiers, sous leur ligne mère-titre :18)',
                       '(inscription-et-verification.md:18, ligne mère qui porte la règle du SIREN unique, et :24-46, '
                       'trois blocs entiers)')

# Constat 8 : commun/organisation dans chaque partie de la société
for p in G['societe']['parties']:
    if 'commun/organisation' not in p['communs']:
        p['communs'].append('commun/organisation')

# ---------------------------------------------------------------------------------------------------------------
# Constat 13 (avec 6) : tables de tous dans leur fichier commun (organisation-du-travail.md:54). Les deux communs qui
# ont leurs règles deviennent des entrées « commun/… » de « parties », même id, mêmes lignes, sans bouton.
def commun_en_partie(cid, tables, lots, communs, description):
    groupe = next(g for g in GROUPES if any(c['id'] == cid for c in G[g].get('communs_proposes', [])))
    c = commun(cid)
    G[groupe]['communs_proposes'] = [x for x in G[groupe]['communs_proposes'] if x['id'] != cid]
    p = {'id': cid, 'titre': c['sujet'], 'espace': 'commun', 'boutons': [], 'vient_de': c['vient_de'],
         'description': description, 'paths': list(c['paths']), 'communs': communs, 'lots': lots, 'tables': []}
    if c.get('meres_en_renvoi'):
        p['meres_en_renvoi'] = c['meres_en_renvoi']
    G[groupe]['parties'].append(p)
    return p


commun_en_partie(
    'commun/demandes-repetees', [], ['L08', 'L34', 'L84'],
    ['commun/isolation', 'commun/developpement-et-securite', 'commun/emails-audit-et-fichiers', 'commun/conservation',
     'commun/vitesse-et-tables-de-totaux', 'commun/outillage', 'commun/organisation'],
    'Fichier commun des demandes répétées (demandes-repetees.md:14-37) : jeton unique lié au contenu de la demande, '
    'gestes qui le portent, réponse déjà enregistrée rendue sans doublon. Il tient les tables de tous des jetons '
    '(organisation-du-travail.md:54) : actions_traitees (jetons d’un établissement, L08), '
    'actions_traitees_de_la_societe (jetons de l’espace de la société, L34) et actions_traitees_editeur (jetons de '
    'l’espace de l’éditeur, L84) ; chaque partie qui porte un geste de la liste les lit et les écrit par les actions '
    'de ce fichier. Sans bouton.')
commun_en_partie(
    'commun/emails-audit-et-fichiers', [], ['L05'],
    ['commun/isolation', 'commun/developpement-et-securite', 'commun/conservation', 'commun/vitesse-et-tables-de-totaux',
     'commun/outillage', 'commun/organisation', 'commun/demandes-repetees'],
    'Fichier commun des e-mails, du journal d’audit, des exports, des téléchargements et des fichiers reçus. Il tient '
    'les tables de tous du journal d’audit (organisation-du-travail.md:54), nées en L05 : journal_audit, '
    'tetes_journal_audit et traces_audit ; chaque partie y inscrit ses gestes par les actions de ce fichier ; la page '
    '« Journal d’audit » qui les montre est societe/journal-d-audit. Sans bouton.')
for t, de in [('actions_traitees', 'etablissement/caisse'),
              ('actions_traitees_de_la_societe', 'societe/tableau-de-bord'),
              ('actions_traitees_editeur', 'editeur/a-traiter')]:
    deplacer_table(t, de, 'commun/demandes-repetees')
for t in ['journal_audit', 'tetes_journal_audit', 'traces_audit']:
    deplacer_table(t, 'societe/journal-d-audit', 'commun/emails-audit-et-fichiers')
p = partie('etablissement/caisse')
p['description'] = remplacer(
    p['description'],
    'Elle est propriétaire de la table des jetons uniques de l’établissement (`actions_traitees`), que lisent et '
    'écrivent toutes les parties qui portent un geste de la liste de `demandes-repetees.md`.',
    'Ses gestes portent leur jeton unique dans `actions_traitees`, table de tous de `commun/demandes-repetees`, qu’elle '
    'écrit par les actions de ce fichier commun.')
p = partie('societe/journal-d-audit')
p['description'] += (' Les tables journal_audit, tetes_journal_audit et traces_audit sont les tables de tous de '
                     'commun/emails-audit-et-fichiers (organisation-du-travail.md:54) : la page les lit, et chaque '
                     'partie y écrit par les actions de ce fichier commun.')
for pid in ['etablissement/caisse', 'societe/tableau-de-bord', 'editeur/a-traiter']:
    ajouter_commun(pid, 'commun/demandes-repetees')
p = partie('editeur/a-traiter')
p['description'] = p['description'].replace('Tables : gestes_a_deux, actions_traitees_editeur',
                                            'Tables : gestes_a_deux, changements_fin_exercice ; ses jetons dans '
                                            'actions_traitees_editeur, table de tous de commun/demandes-repetees')

# ---------------------------------------------------------------------------------------------------------------
# Constats 10 et 11 (et 5 pour totaux_pieces_jour) : chaque table de totaux à la partie qui porte le lot de son
# premier écrivain (feuille-de-route.md:21, cahier/5 L91).
for t, vers in [('totaux_ventes_jour', 'etablissement/factures'), ('totaux_ventes_taux_jour', 'etablissement/factures'),
                ('totaux_produits_jour', 'etablissement/factures'), ('totaux_clients_jour', 'etablissement/factures'),
                ('totaux_encaissements_jour', 'etablissement/paiements'),
                ('totaux_a_encaisser', 'etablissement/paiements'),
                ('totaux_achats_jour', 'etablissement/factures-d-achat'),
                ('totaux_stock_jour', 'etablissement/produits')]:
    deplacer_table(t, 'etablissement/tableau-de-bord', vers)
deplacer_table('totaux_pieces_jour', 'cabinet/ventes-et-achats', 'etablissement/factures-d-achat')
p = partie('etablissement/tableau-de-bord')
p['description'] = remplacer(
    p['description'],
    'Elle tient les tables de totaux que plusieurs parties écrivent et que ses graphiques montrent (ventes, ventes par '
    'taux, encaissements, produits, clients, achats, stock, factures à encaisser).',
    'Elle lit les tables de totaux et n’en tient aucune : chacune est à la partie qui porte le lot de son premier '
    'écrivain (ventes, ventes par taux, produits et clients à etablissement/factures ; encaissements et factures à '
    'encaisser à etablissement/paiements ; achats à etablissement/factures-d-achat ; stock à etablissement/produits).')
p = partie('cabinet/ventes-et-achats')
p['description'] += (' totaux_pieces_jour est une table de etablissement/factures-d-achat, écrite par les gestes du '
                     'client ; la partie la lit par le lien actif (vitesse-et-tables-de-totaux.md:37-38).')

# Constat 14 : changements_fin_exercice à la procédure de l'éditeur
deplacer_table('changements_fin_exercice', 'societe/parametres-fiscaux', 'editeur/a-traiter')
ajouter_lot('editeur/a-traiter', 'L26')

# Constat 15 : lots de création manquants chez le propriétaire
for pid, lots in [('societe/stock-et-occasions', ['L42', 'L44']), ('societe/tableau-de-bord', ['L29']),
                  ('societe/fournisseurs', ['L78']), ('societe/charges', ['L79']), ('societe/identite', ['L03']),
                  ('etablissement/inventaire-d-ouverture', ['L78']), ('etablissement/les-caisses', ['L42']),
                  ('cabinet/identification-du-client', ['L69']), ('societe/grand-livre-et-balance', ['L54']),
                  ('cabinet/echanges', ['L67'])]:
    for lot in lots:
        ajouter_lot(pid, lot)
p = partie('etablissement/livre-de-police')
p['description'] = remplacer(p['description'], 'sont des tables de `societe/stock-et-occasions`.',
                             'sont des tables de `societe/stock-et-occasions`, qui porte L42 et L44.')

# Constat 17 : echanges_interfaces au premier écrivain (répertoire Sirene, L09)
deplacer_table('echanges_interfaces', 'societe/facture-electronique', 'societe/verification')
# Constat 18 : codes_confirmation à la partie qui montre et refait le code
deplacer_table('codes_confirmation', 'acces/inscription', 'societe/verification')
p = partie('acces/inscription')
p['paths'] = [x.replace('{Inscription,DemandeInscription,CodeConfirmation,ConditionsGenerales,TypeActivite,Sirene}',
                        '{Inscription,DemandeInscription,ConditionsGenerales,TypeActivite,Sirene}') for x in p['paths']]
p['description'] = remplacer(p['description'], 'Tables : demandes_inscription, codes_confirmation ; crée societes',
                             'Tables : demandes_inscription ; le premier code du courrier naît par l’action de '
                             'societe/verification, qui tient codes_confirmation ; crée societes')
p = partie('societe/verification')
p['paths'] += ['app/Domain/Tenancy/**/CodeConfirmation*', 'tests/**/CodeConfirmation*',
               'app/Integrations/**/EchangeInterface*', 'tests/**/EchangeInterface*']
p['description'] = (p['description'] + ' Tables : verifications_societe, pieces_verification, ecarts_sirene, '
                    'codes_confirmation (le premier code naît à la création de la société par acces/inscription, ceux '
                    'des motifs recuperation et transfert_force par editeur/recuperations, chacun par l’action de cette '
                    'partie) et echanges_interfaces, journal à part des échanges de chaque interface '
                    '(emails-audit-fichiers.md:45), que le contrôle au répertoire Sirene écrit le premier (L09) et que '
                    'les autres interfaces écrivent par l’action de cette partie.')
p = partie('societe/facture-electronique')
p['description'] += (' Ses échanges avec la plateforme agréée s’inscrivent dans echanges_interfaces, table de '
                     'societe/verification, par l’action de cette partie.')

# ---------------------------------------------------------------------------------------------------------------
# Constat 19 : tables des bases du registre et de la démonstration, retirées avec l'ancien site de démonstration
RAISON_DEMO = ('demonstration.md:18 : la maquette « remplace le site de démonstration (copies, bases modèles, lien de '
               'chaque société, registre, messages signés, mode d\'entraînement de la caisse), qui n\'existe plus » ; '
               'demonstration.md:19 : « le premier lot du code supprime ce site » ; cahier/2, 0-tables-supprimees.md ; '
               'cahier/5 l. 335 : « L01 retire leurs migrations existantes, avec l\'ancien site de démonstration »')
for n in ['registre.modeles', 'registre.copies', 'registre.liens', 'registre.temoins', 'registre.messages_recus',
          'registre.archives', 'registre.jobs', 'registre.job_batches', 'registre.failed_jobs', 'registre.cache',
          'registre.cache_locks', 'demonstration.comptes_du_bandeau', 'demonstration.courriels_de_la_demonstration']:
    G['autres']['tables_retirees'].append({'table': n, 'raison': RAISON_DEMO})

# Constat 21 : citations recopiées exactement de leur source
for x in G['autres']['tables_retirees']:
    x['raison'] = x['raison'].replace('aucune route /api, aucun jeton', 'aucune route `/api`, aucun jeton')
    x['raison'] = x['raison'].replace('« connexions_bancaires ne se crée pas »', '« `connexions_bancaires` ne se crée pas »')

# Motifs du code des tables déplacées : le modèle va avec la table
def deplacer_motif(m, de, vers):
    a, b = entree(de), entree(vers)
    assert m in a['paths'], (m, de)
    a['paths'].remove(m)
    if m not in b['paths']:
        b['paths'].append(m)


deplacer_motif('app/Domain/**/*ActionTraitee*', 'etablissement/caisse', 'commun/demandes-repetees')
p = partie('editeur/a-traiter')
p['paths'] = [x.replace('{GesteADeux,ProcedureEditeur,ProcedureDeLEditeur,ActionTraitee,ModeleProcedure}',
                        '{GesteADeux,ProcedureEditeur,ProcedureDeLEditeur,ModeleProcedure}') for x in p['paths']]
deplacer_motif('app/Domain/Tenancy/**/ChangementFinExercice*', 'societe/parametres-fiscaux', 'editeur/a-traiter')
for m in ['app/Domain/Tenancy/**/JournalAudit*', 'app/Domain/Tenancy/**/TeteJournalAudit*',
          'app/Domain/Tenancy/**/TraceAudit*']:
    deplacer_motif(m, 'societe/journal-d-audit', 'commun/emails-audit-et-fichiers')

exec(open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail-correction/relecture/remarques_relecture.py',
          encoding='utf-8').read())

for g in GROUPES:
    chemin = f'{P}/decoupage/{g}.json'
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(G[g], f, ensure_ascii=False, indent=1)
        f.write('\n')
    json.load(open(chemin, encoding='utf-8'))
print('découpage corrigé')
