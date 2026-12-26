"""Matrice compte (membre et rôle) × dossier × onglet → page qui s'ouvre (W26a)."""
import json, os, re, sys, collections
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
TROIS = ['Paie et DSN', 'Juridique', 'Conseil et IS']
CLE = {'Paie et DSN': 'paie', 'Juridique': 'juridique', 'Conseil et IS': 'conseil'}

# Équipes des dossiers : images-module-13/R13.4-equipes-des-dossiers (données fixes, l. 66)
EQUIPES = {
    '0427': {'Claire D.': ['Signataire'], 'Paul R.': ['Chef de mission'], 'Inès B.': ['Collaboratrice comptable'], 'Sarah V.': ['Assistante', 'Gestionnaire de paie'], 'Marc L.': ['Juriste']},
    '0512': {'Claire D.': ['Signataire'], 'Paul R.': ['Chef de mission'], 'Inès B.': ['Collaboratrice comptable'], 'Marc L.': ['Juriste']},
    '0633': {'Claire D.': ['Signataire'], 'Paul R.': ['Chef de mission'], 'Inès B.': ['Collaboratrice comptable'], 'Marc L.': ['Juriste']},
    '0641': {'Paul R.': ['Signataire'], 'Claire D.': ['Chef de mission'], 'Inès B.': ['Collaboratrice comptable'], 'Sarah V.': ['Gestionnaire de paie'], 'Marc L.': ['Juriste']},
    '0655': {'Claire D.': ['Signataire'], 'Paul R.': ['Chef de mission'], 'Inès B.': ['Collaboratrice comptable'], 'Sarah V.': ['Gestionnaire de paie']},
    '0702': {'Paul R.': ['Chef de mission'], 'Inès B.': ['Collaboratrice comptable'], 'Sarah V.': ['Gestionnaire de paie'], 'Marc L.': ['Juriste']},
    '0719': {'Claire D.': ['Signataire']},
    '0731': {'Claire D.': ['Signataire'], 'Paul R.': ['Chef de mission'], 'Inès B.': ['Collaboratrice comptable']},
}
NOMS = {'0427': 'SAS Atelier Morel', '0512': 'SARL Hôtel des Tilleuls', '0633': 'SAS Lebrun Mobile', '0641': 'SAS Mobile Express',
        '0655': 'SARL Troc Multimédia', '0702': 'SAS Maison Ferrand', '0719': 'SARL Boulangerie des Quais', '0731': 'SARL Café Rivoli'}

def role_norm(r):
    r = r.strip()
    return {'Collaborateur comptable': 'Collaboratrice comptable', 'Assistant': 'Assistante'}.get(r, r)

ROLES_DOSSIER = {'Signataire', 'Chef de mission', 'Collaboratrice comptable', 'Assistante', 'Consultation', 'Gestionnaire de paie', 'Juriste'}

def lecture(onglet, roles, proprio):
    """'lit', 'proprietaire' (droits de lecture propres du propriétaire du cabinet) ou 'refus-role' (missions-du-cabinet.md l. 15)."""
    rs = set(roles)
    if onglet == 'Paie et DSN':
        ok = bool(rs & {'Signataire', 'Gestionnaire de paie'})
    elif onglet == 'Juridique':
        ok = bool(rs & {'Signataire', 'Juriste'})
    else:
        ok = bool(rs & {'Signataire', 'Chef de mission', 'Collaboratrice comptable', 'Assistante'})
    if ok:
        return 'lit'
    return 'proprietaire' if proprio else 'refus-role'

def personne(compte):
    return compte.split(' · ')[0] if compte else None

def num(dossier):
    m = re.match(r'(\d{4})', dossier or '')
    return m.group(1) if m else None

def roles_de(x):
    if x['roles']:
        rs = [role_norm(r) for r in x['roles'] if role_norm(r) in ROLES_DOSSIER]
        if rs:
            return tuple(rs), 'page'
    n = num(x['dossier'])
    return tuple(EQUIPES.get(n, {}).get(personne(x['compte']), [])), 'R13.4'

def etat_page(x):
    """État que montre une page dont l'onglet allumé est l'un des trois."""
    t = x.get('texte', '')
    if 'n’est pas ouverte à votre compte' in t or "n'est pas ouverte à votre compte" in t: return 'refus-role'
    if 'ne prévoit pas' in t and 'lettre de mission de ce dossier' in t: return 'mission-non-prevue'
    if re.search(r'ne partage pas (sa|son) ', t): return 'partage-refuse'
    if 'a pris fin le' in t and 'ne se lit plus ici' in t: return 'lien-termine'
    if 'Page introuvable' in t: return 'introuvable'
    return 'contenu'
