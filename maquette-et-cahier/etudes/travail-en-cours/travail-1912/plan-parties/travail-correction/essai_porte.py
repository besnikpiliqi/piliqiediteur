"""Essais de la porte du découpage : chaque essai copie decoupage/ et les données lues par la porte dans
travail-correction/essai/<essai>/, change seulement cette copie, lance la porte sur la copie et vérifie qu'elle
signale le problème attendu. Les fichiers decoupage/*.json réels ne sont jamais écrits."""
import json
import os
import shutil
import subprocess

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
ESSAIS = f'{P}/travail-correction/essai'
PORTE = f'{P}/outils/appliquer_decoupage.py'
DONNEES = ['lignes-regles.tsv', 'tables.json', 'tables-citees-sans-fichier.tsv']
GROUPES = ['autres', 'cabinet', 'etablissement', 'societe']


def copie(nom):
    racine = f'{ESSAIS}/{nom}'
    shutil.rmtree(racine, ignore_errors=True)
    os.makedirs(f'{racine}/decoupage')
    os.makedirs(f'{racine}/donnees')
    for g in GROUPES:
        shutil.copy(f'{P}/decoupage/{g}.json', f'{racine}/decoupage/{g}.json')
    for f in DONNEES:
        shutil.copy(f'{P}/donnees/{f}', f'{racine}/donnees/{f}')
    return racine


def lire(racine):
    return {g: json.load(open(f'{racine}/decoupage/{g}.json', encoding='utf-8')) for g in GROUPES}


def ecrire(racine, G):
    for g in GROUPES:
        chemin = f'{racine}/decoupage/{g}.json'
        with open(chemin, 'w', encoding='utf-8') as f:
            json.dump(G[g], f, ensure_ascii=False, indent=1)
        json.load(open(chemin, encoding='utf-8'))


def entree(G, pid):
    for g in GROUPES:
        for p in G[g]['parties'] + G[g].get('communs_proposes', []):
            if p['id'] == pid:
                return p
    raise KeyError(pid)


def m_mere_titre_regle(G):
    G['autres']['meres_titres'].append('catalogue.md:18')


def m_renvoi_inutile(G):
    entree(G, 'etablissement/factures').setdefault('meres_en_renvoi', []).append('catalogue.md:18')


def m_renvoi_double(G):
    entree(G, 'etablissement/produits')['meres_en_renvoi'].append('catalogue.md:18')


def m_renvoi_inconnu(G):
    entree(G, 'etablissement/produits')['meres_en_renvoi'].append('catalogue.md:99999')


def m_sous_puce_non_lue(G):
    entree(G, 'etablissement/commandes-aux-fournisseurs')['communs'].remove('commun/stock')


def m_sous_puce_sans_renvoi(G):
    entree(G, 'societe/identite')['meres_en_renvoi'].remove('societe-et-etablissements.md:36')


def m_table_etrangere_commun(G):
    a, b = entree(G, 'etablissement/paiements'), entree(G, 'commun/demandes-repetees')
    a['tables'].remove('paiements')
    a['paths'].remove('database/migrations/*_create_paiements_table.php')
    b['tables'].append('paiements')
    b['paths'].append('database/migrations/*_create_paiements_table.php')


def m_table_de_tous_hors(G):
    a, b = entree(G, 'commun/emails-audit-et-fichiers'), entree(G, 'societe/journal-d-audit')
    a['tables'].remove('journal_audit')
    a['paths'].remove('database/migrations/*_create_journal_audit_table.php')
    b['tables'].append('journal_audit')
    b['paths'].append('database/migrations/*_create_journal_audit_table.php')


def m_motif_large_commun(G):
    entree(G, 'commun/stock')['paths'].append('database/migrations/*')


def m_motif_large_partie(G):
    entree(G, 'etablissement/factures')['paths'].append('database/**')


def m_motif_autre_table(G):
    entree(G, 'etablissement/avoirs')['paths'].append('database/migrations/*_create_factures*')


def m_raison_sans_table(G):
    next(x for x in G['autres']['tables_retirees'] if x['table'] == 'jetons_api')['raison'] = 'ecrans.md:24'


def m_citation_inventee(G):
    x = next(x for x in G['autres']['tables_retirees'] if x['table'] == 'connexions_bancaires')
    x['raison'] += ' ; « phrase qui n’est nulle part »'


def m_registre_non_range(G):
    G['autres']['tables_retirees'] = [x for x in G['autres']['tables_retirees'] if x['table'] != 'registre.liens']


def m_table_deux_places(G):
    b = entree(G, 'etablissement/tableau-de-bord')
    b['tables'].append('totaux_ventes_jour')
    b['paths'].append('database/migrations/*_create_totaux_ventes_jour_table.php')


def m_table_sans_motif(G):
    entree(G, 'etablissement/factures')['paths'].remove('database/migrations/*_create_totaux_ventes_jour_table.php')


ESSAIS_LISTE = [
    ('mere-titre-regle', m_mere_titre_regle, 'mère-titre qui porte une règle'),
    ('renvoi-inutile', m_renvoi_inutile, 'renvoi de mère inutile'),
    ('renvoi-double', m_renvoi_double, 'renvoi de mère en double'),
    ('renvoi-inconnu', m_renvoi_inconnu, 'renvoi vers une mère inconnue'),
    ('sous-puce-non-lue', m_sous_puce_non_lue, 'sous-puce achats-et-stock.md:113 dans etablissement/commandes-aux-fournisseurs'),
    ('sous-puce-sans-renvoi', m_sous_puce_sans_renvoi, 'sous-puce societe-et-etablissements.md:64 dans societe/identite'),
    ('table-etrangere-commun', m_table_etrangere_commun, 'table qui n’est pas une table de tous de ce fichier commun'),
    ('table-de-tous-hors', m_table_de_tous_hors, 'table de tous hors de son fichier commun : journal_audit'),
    ('motif-large-commun', m_motif_large_commun, 'motif qui couvre toute migration'),
    ('motif-large-partie', m_motif_large_partie, 'motif qui couvre toute migration'),
    ('motif-autre-table', m_motif_autre_table, 'etablissement/avoirs'),
    ('raison-sans-table', m_raison_sans_table, 'raison de retrait qui ne nomme pas la table : jetons_api'),
    ('citation-inventee', m_citation_inventee, 'citation introuvable'),
    ('registre-non-range', m_registre_non_range, 'table sans partie propriétaire (ni technique ni retirée) : registre.liens'),
    ('table-deux-places', m_table_deux_places, 'table à plus d’une place : totaux_ventes_jour'),
    ('table-sans-motif', m_table_sans_motif, 'table sans son motif de migration : etablissement/factures'),
]

echecs = 0
for nom, changer, attendu in [('temoin', lambda G: None, None)] + ESSAIS_LISTE:
    racine = copie(nom)
    G = lire(racine)
    changer(G)
    ecrire(racine, G)
    r = subprocess.run(['python3', '-I', PORTE, racine], capture_output=True, text=True, timeout=300)
    texte = open(f'{racine}/donnees/porte-decoupage.txt', encoding='utf-8').read()
    resume = texte.split('\n', 1)[0]
    if attendu is None:
        bon = r.returncode == 0 and ' 0 problème(s)' in resume
    else:
        bon = r.returncode != 0 and attendu in texte
    echecs += not bon
    print(f"{'ok ' if bon else 'ÉCHEC'} {nom} · code {r.returncode} · {resume}")
    if not bon:
        print('\n'.join(l for l in texte.split('\n')[3:12]))
    shutil.rmtree(racine)
print('essais en échec :', echecs)
