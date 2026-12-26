"""Donne à chaque table une seule partie propriétaire et aligne les chemins des migrations.

Repart toujours des copies de travail-correction/avant-tables/ (idempotent).
Écrit decoupage/*.json ; ne touche à rien d'autre.
"""
import csv
import json
import re
import sys

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
AVANT = f'{P}/travail-correction/avant-tables'
FICHIERS = ['autres', 'cabinet', 'etablissement', 'societe']

# --- liste complète des tables -------------------------------------------------
t = json.load(open(f'{P}/donnees/tables.json'))
cahier2 = {x['table']: x for x in t['tables']}
anciens_noms = {}
for x in t['tables']:
    ne = x['nom_existant'].strip('`')
    if ne and 'aucun' not in ne and ne != x['table']:
        anciens_noms[ne] = x['table']
complete = set(cahier2)
for m in t['migrations']:
    if m not in cahier2 and m not in anciens_noms:
        complete.add(m)
citees = {r['table'] for r in csv.DictReader(open(f'{P}/donnees/tables-citees-sans-fichier.tsv'), delimiter='\t')}
complete |= citees

# --- tables techniques de Laravel ----------------------------------------------
TECHNIQUES = [
    {'table': 'jobs', 'decrite_par': 'commun/outillage', 'raison': 'file des tâches de Laravel'},
    {'table': 'job_batches', 'decrite_par': 'commun/outillage', 'raison': 'lots de tâches de Laravel'},
    {'table': 'failed_jobs', 'decrite_par': 'commun/outillage', 'raison': 'tâches échouées de Laravel'},
    {'table': 'cache', 'decrite_par': 'commun/outillage', 'raison': 'cache de Laravel'},
    {'table': 'cache_locks', 'decrite_par': 'commun/outillage', 'raison': 'verrous du cache de Laravel'},
    {'table': 'migrations', 'decrite_par': 'commun/outillage', 'raison': 'suivi des migrations de Laravel'},
    {'table': 'sessions', 'decrite_par': 'acces/connexion', 'raison': 'sessions du navigateur, garde de Laravel ; leurs règles (durée, « Rester connecté ») sont à acces/connexion'},
    {'table': 'password_reset_tokens', 'decrite_par': 'acces/connexion', 'raison': 'jetons du mot de passe oublié, table de Laravel ; leurs règles sont à acces/connexion'},
]

# --- tables retirées par une règle ---------------------------------------------
API = 'api-et-webhooks.md:16 : « L\'API publique, ses webhooks et OAuth 2.0 ne se font pas : aucune route /api, aucun jeton, aucune adresse de webhook »'
DEMO = 'demonstration.md:18 : la maquette « remplace le site de démonstration (copies, bases modèles, lien de chaque société, registre, messages signés, mode d\'entraînement de la caisse), qui n\'existe plus » ; cahier/2, 0-tables-supprimees.md'
PAIE = 'missions-du-cabinet.md:19 : « PILIQI ne calcule aucun bulletin et n\'en remet aucun à un salarié » ; cahier/2 : « ne se crée pas » (Q18.1) ; les pièces et les montants sont dans pieces_paie et lignes_paie_mois de la société'
DSN = 'missions-du-cabinet.md:27 (DSN) et :20 : la DSN d\'un mois et d\'un établissement employeur est dans dsn_societe de la société ; cahier/2 : « ne se crée pas » (D2, Q18.3)'
REGISTRES = 'missions-du-cabinet.md:34 : « PILIQI ne tient pas les registres légaux et ne fait signer aucun procès-verbal » ; cahier/2 : « ne se crée pas »'
FOYER = 'missions-du-cabinet.md:47 : le dossier du foyer « ne tient que des pièces, des notes et des échéances » ; « PILIQI n\'y calcule ni l\'impôt sur le revenu ni l\'impôt sur la fortune immobilière, n\'y fait aucun inventaire du patrimoine » ; cahier/2 : « ne se crée pas »'
SECTEURS = 'missions-du-cabinet.md:48 : « les référentiels des secteurs particuliers (sociétés civiles immobilières, location meublée, associations, exploitations agricoles, groupes) n\'entrent pas dans le premier PILIQI » ; cahier/2 : « ne se crée pas dans le premier PILIQI » (Q18.6)'
BANQUE = 'integrations-et-paiement-en-ligne.md:55 : l\'agrégateur bancaire reste « hors de PILIQI tant que l\'éditeur ne les a pas acceptés » ; comptabilite-cloture-banque-et-tresorerie.md:35 : la banque entre « par l\'import de ses relevés, sans aucun service extérieur ni clé de banque » ; cahier/5, L82 et L103 : « connexions_bancaires ne se crée pas »'
SIGNATURE = 'integrations-et-paiement-en-ligne.md:55 : la signature électronique par un service extérieur reste « hors de PILIQI tant que l\'éditeur ne les a pas acceptés » ; la table exige un prestataire ; la signature de la lettre de mission se garde dans les colonnes signee_cabinet_* et signee_client_* de lettres_mission'
RETIREES = {}
for n in ['jetons_api', 'adresses_webhooks', 'appels_api', 'autorisations_jetons_api', 'envois_webhooks']:
    RETIREES[n] = API
for n in ['site_de_la_base', 'demonstrations', 'messages_vers_la_demonstration']:
    RETIREES[n] = DEMO
for n in ['salaries', 'contrats_travail', 'bulletins_paie', 'lignes_bulletin', 'conventions_collectives', 'parametres_paie']:
    RETIREES[n] = PAIE
RETIREES['declarations_sociales'] = DSN
for n in ['registres_juridiques', 'mouvements_titres']:
    RETIREES[n] = REGISTRES
RETIREES['revenus_foyer'] = FOYER
for n in ['biens_immobiliers', 'fonds_dedies', 'perimetres_consolidation', 'quotes_parts']:
    RETIREES[n] = SECTEURS
RETIREES['connexions_bancaires'] = BANQUE
RETIREES['signatures_electroniques'] = SIGNATURE

# --- propriétaires décidés ici (ceux qui changent ou qui n'en avaient pas) ------
DECIDE = {
    # critique 3 à 6 : une seule partie
    'liens_cabinet': 'societe/cabinet-comptable',
    'dossiers_cabinet': 'cabinet/dossiers',
    'demandes_personnes': 'societe/donnees-personnelles',
    'declarations_prealables': 'societe/stock-et-occasions',
    'pieces_declaration_prealable': 'societe/stock-et-occasions',
    # critique 14 : tables du dossier (niveau Cabinet), jamais à un commun
    'ecritures': 'cabinet/ecritures',
    'lignes_ecriture': 'cabinet/ecritures',
    'periodes_comptables': 'cabinet/ecritures',
    'imports_ecritures': 'cabinet/ecritures',
    'travaux_inventaire': 'cabinet/ecritures',
    'fec_generes': 'cabinet/ecritures',
    'soldes_comptes_dossier_jour': 'cabinet/ecritures',
    'pcg_comptes': 'societe/grand-livre-et-balance',
    'comptes_dossier': 'cabinet/comptes',
    'tiers_dossier': 'cabinet/comptes',
    'journaux_dossier': 'cabinet/comptes',
    'lettrages': 'cabinet/comptes',
    'lignes_lettrage': 'cabinet/comptes',
    'comptes_bancaires_dossier': 'cabinet/banque',
    'operations_bancaires_dossier': 'cabinet/banque',
    'releves_bancaires': 'cabinet/banque',
    'rapprochements_bancaires': 'cabinet/banque',
    # critique 16 : tables propres au cabinet
    'pieces_dossier': 'cabinet/pieces',
    'propositions_ecriture': 'cabinet/pieces',
    'modeles_ecriture': 'cabinet/methodes-du-cabinet',
    'regles_affectation': 'cabinet/methodes-du-cabinet',
    'cycles_revision': 'cabinet/methodes-du-cabinet',
    'revisions_cycle': 'cabinet/controles',
    'controles_revision': 'cabinet/controles',
    'visas_revision': 'cabinet/controles',
    'feuilles_travail': 'cabinet/controles',
    'points_en_suspens': 'cabinet/controles',
    'clotures_exercice_dossier': 'cabinet/controles',
    'beneficiaires_effectifs': 'cabinet/identification-du-client',
    'vigilances_lcbft': 'cabinet/identification-du-client',
    'exercices_dossier': 'cabinet/fiche',
    'parametres_fiscaux_dossier': 'cabinet/fiche',
    'lettres_mission': 'cabinet/mission',
    'missions_dossier': 'cabinet/mission',
    'honoraires_dossier': 'cabinet/mission',
    'paiements_sous_mandat': 'cabinet/mission',
    'honoraires_a_facturer': 'cabinet/honoraires-a-facturer',
    'temps_passes': 'cabinet/mon-temps',
    'totaux_temps_jour': 'cabinet/mon-temps',
    'echeances_dossier': 'cabinet/echeancier',
    'taches_dossier': 'cabinet/echeancier',
    'declarations_fiscales': 'cabinet/echeancier',
    'valeurs_declaration': 'cabinet/echeancier',
    'transmissions_edi': 'cabinet/echeancier',
    'estimations_is': 'cabinet/conseil-et-is',
    'travaux_conseil': 'cabinet/conseil-et-is',
    'plaquettes': 'cabinet/conseil-et-is',
    'attestations': 'cabinet/conseil-et-is',
    'chronologies_controle': 'cabinet/conseil-et-is',
    'formulaires_fiscaux': 'cabinet/conseil-et-is',
    'cases_formulaires': 'cabinet/conseil-et-is',
    'correspondances_liasse': 'cabinet/conseil-et-is',
    'correspondances_liasse_cabinet': 'cabinet/conseil-et-is',
    'operations_juridiques': 'cabinet/juridique',
    'formalites': 'cabinet/juridique',
    'foyers_fiscaux': 'cabinet/foyer-fiscal',
    'membres_foyer': 'cabinet/foyer-fiscal',
    'fils_messages': 'cabinet/echanges',
    'messages': 'cabinet/echanges',
    'demandes_documents': 'cabinet/echanges',
    'questions_dossier': 'cabinet/echanges',
    'pieces_jointes_cabinet': 'cabinet/echanges',
    # critique 15 : tables laissées sans partie
    'lectures_fils': 'cabinet/echanges',
    'documents_remis': 'cabinet/echanges',
    'pieces_deposees': 'cabinet/echanges',
    'demandes_declaration': 'cabinet/echanges',
    'fils_declaration': 'cabinet/echanges',
    'messages_declaration': 'cabinet/echanges',
    'questions_dossier_declaration': 'cabinet/echanges',
    'variables_paie': 'cabinet/echanges',
    'totaux_paie_mois': 'societe/remunerations',
    'lignes_paie_mois': 'societe/remunerations',
    'dsn_societe': 'societe/remunerations',
    'reglages_missions_societe': 'societe/associes-et-dividendes',
    'estimations_is_societe': 'societe/impots-et-taxes',
    'etablissements_cabinet': 'societe/cabinet-comptable',
    'referentiel_partages_dossier': 'societe/cabinet-comptable',
    'referentiel_autorisations_cabinet': 'societe/cabinet-comptable',
    'referentiel_autorisations_etablissement': 'etablissement/equipe-de-l-etablissement',
    'fichiers_en_controle_societe': 'societe/charges',
    'echanges_interfaces': 'societe/facture-electronique',
    'taux_tva_territoires': 'societe/parametres-fiscaux',
    # tables citées par les règles sans fichier dans cahier/2
    'connexions_stripe_en_cours': 'societe/integrations',
    'paiements_en_ligne_a_verser': 'etablissement/paiement-en-ligne',
    'soldes_comptes_jour': 'societe/ecritures',
    'lignes_a_lettrer': 'societe/lettrage',
    'totaux_ventes_jour': 'etablissement/tableau-de-bord',
    'totaux_ventes_taux_jour': 'etablissement/tableau-de-bord',
    'totaux_encaissements_jour': 'etablissement/tableau-de-bord',
    'totaux_produits_jour': 'etablissement/tableau-de-bord',
    'totaux_clients_jour': 'etablissement/tableau-de-bord',
    'totaux_achats_jour': 'etablissement/tableau-de-bord',
    'totaux_stock_jour': 'etablissement/tableau-de-bord',
    'totaux_a_encaisser': 'etablissement/tableau-de-bord',
    'totaux_avoirs_ouverts': 'etablissement/avoirs',
    'totaux_a_payer': 'etablissement/factures-d-achat',
    'totaux_depots_jour': 'societe/stock-et-occasions',
    'totaux_pieces_jour': 'cabinet/ventes-et-achats',
}

MOTIF = re.compile(r'database/migrations/\*_(?:create_)?(.+?)(?:_table)?\*?\.php')


def charger():
    return {f: json.load(open(f'{AVANT}/{f}.json')) for f in FICHIERS}


def main():
    docs = charger()
    parties = {}
    communs = {}
    for f, d in docs.items():
        for p in d.get('parties', []):
            parties[p['id']] = (f, p)
        for c in d.get('communs_proposes', []):
            communs[c['id']] = (f, c)
    # propriétaires d'avant, lus dans les motifs des parties
    avant = {}
    for pid, (f, p) in parties.items():
        for pa in p.get('paths', []):
            m = MOTIF.fullmatch(pa)
            if m:
                n = anciens_noms.get(m.group(1), m.group(1))
                avant.setdefault(n, set()).add(pid)
    tech = {x['table'] for x in TECHNIQUES}
    proprio = {}
    erreurs = []
    for n in sorted(complete):
        if n in tech or n in RETIREES:
            if n in DECIDE:
                erreurs.append(f'{n} : décidée et retirée ou technique')
            continue
        if n in DECIDE:
            proprio[n] = DECIDE[n]
        elif n in avant and len(avant[n]) == 1:
            proprio[n] = next(iter(avant[n]))
        else:
            erreurs.append(f'{n} : sans propriétaire ({sorted(avant.get(n, []))})')
    for n, pid in proprio.items():
        if pid not in parties:
            erreurs.append(f'{n} : partie inconnue {pid}')
    for n in DECIDE:
        if n not in complete:
            erreurs.append(f'{n} : table inconnue')
    for n in RETIREES:
        if n not in complete:
            erreurs.append(f'{n} : retirée mais inconnue')
    if erreurs:
        print('\n'.join(erreurs))
        sys.exit(1)
    par_partie = {}
    for n, pid in proprio.items():
        par_partie.setdefault(pid, []).append(n)
    # parties : clé tables et motifs exacts
    for pid, (f, p) in parties.items():
        tabs = sorted(par_partie.get(pid, []))
        autres = [pa for pa in p.get('paths', []) if not pa.startswith('database/migrations/')]
        p['paths'] = autres + [f'database/migrations/*_create_{n}_table.php' for n in tabs]
        p['tables'] = tabs
    # communs : aucun motif de migration
    for cid, (f, c) in communs.items():
        nouv = []
        for pa in c.get('paths', []):
            if pa == 'database/migrations/**':
                if 'database/**' not in c['paths']:
                    nouv.append('database/**')
            elif pa.startswith('database/migrations/'):
                continue
            else:
                nouv.append(pa)
        c['paths'] = nouv
    docs['autres']['tables_techniques'] = TECHNIQUES
    docs['autres']['tables_retirees'] = [{'table': n, 'raison': RETIREES[n]} for n in sorted(RETIREES)]
    textes(docs, parties, communs)
    for f, d in docs.items():
        chemin = f'{P}/decoupage/{f}.json'
        with open(chemin, 'w', encoding='utf-8') as fh:
            json.dump(d, fh, ensure_ascii=False, indent=2)
            fh.write('\n')
        json.load(open(chemin))
    compte = {}
    for n, pid in proprio.items():
        compte[pid.split('/')[0]] = compte.get(pid.split('/')[0], 0) + 1
    print('tables', len(complete), 'propriétaires', len(proprio), 'techniques', len(tech), 'retirées', len(RETIREES))
    print('par espace', dict(sorted(compte.items())))


def remplacer(texte, ancien, nouveau, ou):
    if ancien not in texte:
        raise SystemExit(f'texte introuvable dans {ou} : {ancien[:80]}')
    return texte.replace(ancien, nouveau)


def textes(docs, parties, communs):
    from textes_tables import appliquer
    appliquer(docs, parties, communs, remplacer)


if __name__ == '__main__':
    sys.path.insert(0, f'{P}/travail-correction')
    main()
