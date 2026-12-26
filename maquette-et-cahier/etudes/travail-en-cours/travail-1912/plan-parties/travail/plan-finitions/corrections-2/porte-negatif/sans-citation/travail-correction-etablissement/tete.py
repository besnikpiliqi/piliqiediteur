"""Découpage par bouton de l'espace de l'établissement : écrit decoupage/etablissement.json."""
import csv, json, re, collections

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
W = f'{P}/travail-etablissement'
lignes = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
ecrans = list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
labels = json.load(open(f'{W}/labels-etab.json', encoding='utf-8'))
E = 'etablissement/'

# ---------------------------------------------------------------- rôles vus dans les menus
def role(a):
    if 'Propriétaire' in a and 'Cabinet' in a:
        return 'propriétaire d’un cabinet (établissement du cabinet)'
    for mot, r in (('Propriétaire', 'propriétaire'), ('Administrateur', 'administrateur'), ('Responsable', 'responsable'),
                   ('Vendeur', 'vendeur'), ('Observateur', 'observateur')):
        if mot in a:
            return r
    return 'autre'

ORDRE = ['propriétaire', 'administrateur', 'responsable', 'vendeur', 'observateur', 'propriétaire d’un cabinet (établissement du cabinet)']
def vus(label):
    rs = {role(a) for a in labels.get(label, [])}
    return ', '.join(r for r in ORDRE if r in rs)

def comptes(label, precision):
    v = vus(label)
    return (f'Menus de la maquette : {v}. Accès : ' if v else 'Accès : ') + precision

def b(label, precision, sorte='entrée de menu'):
    return {'libelle': label, 'sorte': sorte, 'comptes': comptes(label, precision)}

# ---------------------------------------------------------------- chemins (cahier/5 § 2.4 et 2.5, en-têtes des règles)
def mig(*tables):
    return [f'database/migrations/*_create_{t}_table.php' for t in tables]

def chemins(domaines=(), mots=(), tables=(), autres=()):
    out = []
    for d in domaines:
        out.append(f'app/Domain/{d}/**')
    for m in mots:
        out += [f'app/Filament/App/**/*{m}*', f'app/Policies/*{m}*', f'tests/**/*{m}*']
    out += mig(*tables)
    out += list(autres)
    return out

BASE = ['commun/isolation', 'commun/developpement-et-securite', 'commun/ecrans-et-gestes', 'commun/vitesse-et-tables-de-totaux',
        'commun/emails-audit-et-fichiers', 'commun/conservation', 'commun/outillage', 'commun/organisation']
VENTE = ['commun/documents-de-vente', 'commun/calcul-des-ventes', 'commun/tva-sur-la-marge', 'commun/ventes-hors-de-france',
         'commun/calculs', 'commun/versions-des-regles-fiscales', 'commun/demandes-repetees']

def communs(*extra):
    seen, out = set(), []
    for c in list(BASE) + [x for e in extra for x in (e if isinstance(e, list) else [e])]:
        if c not in seen:
            seen.add(c); out.append(c)
    return out

VEND = ('qui peut vendre dans l’établissement : responsable, vendeur, propriétaire seulement là où il a coché « Je vends moi-même ici », '
        'administrateur ou observateur seulement avec les autorisations de vente cochées (`comptes-et-equipe.md`, `tableau-de-bord.md`)')
AUT = 'selon les autorisations d’établissement cochées (`comptes-et-equipe.md`)'
