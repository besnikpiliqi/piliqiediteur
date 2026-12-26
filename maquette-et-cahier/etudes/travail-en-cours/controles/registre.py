"""Registre des données d'exemple : une seule source, lisible par les contrôles (registre.json), et conflits.md.

Usage : python3 -I registre.py [--commit 4f55a495]

Ordre des sources :
 1. les données fixes (`maquette-et-cahier/en-cours/donnees-fixes-des-images.md`), qui priment, ligne citée ; une ligne
    qui en remplace une autre le dit (l. 121 pour l. 100, l. 128 pour l. 126) ;
 2. la base arrêtée `maquette-et-cahier/maquette/demo/fictif/m01.js` (et `numeros-fictifs.json` pour les adresses du
    répertoire Sirene simulé), ligne citée ;
 3. la page de référence d'un rôle que les données fixes désignent (R13.4 pour les équipes des dossiers, l. 66) ;
 4. ce que montrent les pages suivies quand elles concordent.
Chaque désaccord entre les données fixes et m01.js, ou entre pages sans source pour trancher, va dans conflits.md avec ce
qui est montré où et une proposition ; rien n'est tranché dans les pages.
"""
import collections
import datetime
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c
import docs

COMMIT = c.commit_demande()
F_DF = 'maquette-et-cahier/en-cours/donnees-fixes-des-images.md'
F_M01 = 'maquette-et-cahier/maquette/demo/fictif/m01.js'
F_NUM = 'maquette-et-cahier/maquette/demo/fictif/numeros-fictifs.json'
ANCRE = datetime.date(2027, 12, 3)  # jour des images (m01.js, jourAncre ; données fixes l. 103, 121…)
CONFLITS = []


# Conflits réglés par une ligne des données fixes ajoutée par l'étude U (l. 151 et suivantes) : le désaccord reste écrit dans
# conflits.md, sous « Réglés », avec la ligne qui le tranche ; il ne compte plus comme conflit. Une ligne n'est prise que si elle
# existe dans les données fixes lues (motif du début de la ligne) : sans elle, le conflit reste ouvert.
REGLES_U = [
    (r'^Représentant légal de Cabinet Exemple$', r'^- Étude U, conflits C01 à C10 du registre'),
    (r'^Activités de Montreuil', r'^- Étude U, conflits C01 à C10 du registre'),
    (r'^Cases cochées de ', r'^- Étude U, conflits C01 à C10 du registre'),
    (r'^Code MAR porté par deux établissements$', r'^- Étude U, conflit C03 '),
    (r'^(Date|Montant TTC|Client) de ACH-MTR-2027-000091$', r'^- Étude U, conflits C11 et C12 '),
    (r'^(Date|Montant TTC|Client) de AVF-MTR-2027-000008$', r'^- Étude U, conflit C13 '),
    (r'^(Date|Montant TTC|Client) de TK-MTR-2027-008124$', r'^- Étude U, conflit C14 '),
    (r'^Avatar du sélecteur ', r'^- Lettres de l’avatar du sélecteur'),
    (r'^Documents de 2026 de SAS Mobile Express', r'^- Chantiers de Rennes · Rénovation'),
    (r'^Graphie des raisons sociales$', r'^- Étude U, conflit C17 '),
]
REGLES = []


def ligne_u(motif):
    """N° de la ligne des données fixes ajoutée par l'étude U (après la l. 150) qui suit le motif, ou None."""
    rx = re.compile(motif)
    for i, l in enumerate(DF[150:], 151):
        if rx.search(l):
            return i
    return None


def conflit(sujet, montre, proposition, sources):
    for rs, rl in REGLES_U:
        if re.search(rs, sujet):
            n = ligne_u(rl)
            if n:
                REGLES.append({'id': 'R%02d' % (len(REGLES) + 1), 'sujet': sujet, 'montre': montre, 'regle': src_df(n)})
                return 'réglé par %s' % src_df(n)
    CONFLITS.append({'id': 'C%02d' % (len(CONFLITS) + 1), 'sujet': sujet, 'montre': montre, 'proposition': proposition, 'sources': sources})
    return CONFLITS[-1]['id']


# ---------------------------------------------------------------- sources
DF = c.lire_texte_depot(F_DF, COMMIT).split('\n')
M01 = c.lire_texte_depot(F_M01, COMMIT).split('\n')
NUMF = json.loads(c.lire_texte_depot(F_NUM, COMMIT))


def df(motif, debut=0):
    """(n° de ligne, texte) de la première ligne des données fixes qui suit le motif."""
    rx = re.compile(motif)
    for i, l in enumerate(DF[debut:], debut + 1):
        if rx.search(l):
            return i, l
    raise SystemExit('ligne des données fixes introuvable : %s' % motif)


def src_df(n):
    return 'donnees-fixes-des-images.md l. %d' % n


def m01_ligne(motif):
    rx = re.compile(motif)
    for i, l in enumerate(M01, 1):
        if rx.search(l):
            return i, l
    return None, None


def objet_js(txt):
    """Champs simples d'un objet littéral JS sur une ligne : {cle: 'x', age: 3, activites: ['a', 'b'], x: true}."""
    o = {}
    for m in re.finditer(r"(\w+):\s*('(?:[^'\\]|\\.)*'|\[[^\]]*\]|-?\d+|true|false|null|[A-Z_]+)", txt):
        k, v = m.group(1), m.group(2)
        if v.startswith("'"):
            o[k] = v[1:-1].replace("\\'", "'")
        elif v.startswith('['):
            o[k] = re.findall(r"'([^']*)'", v)
        elif v in ('true', 'false'):
            o[k] = v == 'true'
        elif v == 'null':
            o[k] = None
        elif re.fullmatch(r'-?\d+', v):
            o[k] = int(v)
        else:
            o[k] = v
    return o


def bloc_m01(nom):
    """Objets du tableau `const NOM = Object.freeze([...])` de m01.js, chacun avec sa ligne."""
    i0, _ = m01_ligne(r'const %s = Object\.freeze\(\[' % nom)
    out, cur, l0 = [], '', None
    for i in range(i0, len(M01)):
        l = M01[i]
        if l.strip().startswith(']);'):
            break
        if '{' in l and cur == '':
            l0 = i + 1
        if '{' in l or cur:
            cur += ' ' + l.strip()
        if '}' in l and cur:
            o = objet_js(cur)
            o['_ligne'] = l0
            out.append(o)
            cur = ''
    return out


def luhn(s):
    t = 0
    for i, ch in enumerate(reversed(s)):
        d = int(ch)
        if i % 2:
            d *= 2
            if d > 9:
                d -= 9
        t += d
    return t % 10 == 0


def cle_tva(siren):
    return '%02d' % ((12 + 3 * (int(siren) % 97)) % 97)


def jour_avant(n):
    return (ANCRE - datetime.timedelta(days=n)).strftime('%d/%m/%Y')


def initiales(nom):
    t = [x for x in re.findall(r"[A-Za-zÀ-ÿ]+", nom) if x not in ('Dr',)]
    if not t:
        return ''
    return (t[0][0] + (t[-1][0] if len(t) > 1 else '')).upper()


def grouper(n):
    s = str(n)
    return s


# ---------------------------------------------------------------- sociétés
FORME = {'sas': 'SAS', 'sarl': 'SARL', 'ei': 'EI'}
NOMS_AFFICHES = {}  # cle → nom affiché, des données fixes ou de R13.4


def societes():
    out = {}
    for s in bloc_m01('SOCIETES'):
        k = s['cle']
        o = {'cle': k, 'siren': s['siren'], 'raison_m01': s['raison'], 'forme': FORME.get(s['forme'], s['forme']), 'code_activite': s['code'],
             'siege': '%s, %s %s' % (s['adresse'], s['cp'], s['ville']), 'representant': s.get('representant'),
             'capital_euros': (s['capital'] // 100) if s.get('capital') else None, 'regime_tva': s.get('regime'), 'rythme_ca3': s.get('rythme'),
             'validee_le': jour_avant(s['age']), 'creee_le': jour_avant(s['age'] + 2), 'type': s.get('type', 'entreprise'),
             'numero_tva': ('FR' + cle_tva(s['siren']) + s['siren']) if s.get('avecTva') else None,
             'sources': ['m01.js l. %d' % s['_ligne'], 'm01.js l. 50 (validée « age » jours avant le 03/12/2027)']}
        out[k] = o
    # noms affichés (données fixes, R13.4)
    noms = {'0427': ('SAS Atelier Morel', df(r'SAS Atelier Morel : J\. Morel')[0]), '0641': ('SAS Mobile Express', df(r'SAS Mobile Express : créée le')[0]),
            '0633': ('SAS Lebrun Mobile', df(r'SAS Lebrun Mobile : créée le')[0]), '0655': ('SARL Troc Multimédia', df(r'SARL Troc Multimédia au 30/11/2027')[0]),
            '0702': ('SAS Maison Ferrand', df(r'SAS Maison Ferrand \(S\. Marchetti\)')[0]), 'CAB': ('Cabinet Exemple', df(r'^- Cabinet Exemple : SAS')[0]),
            '0512': ('SARL Hôtel des Tilleuls', None), '0388': ('Dr A. K.', None), 'BOU': ('L. Marchand, boulangère', None)}
    for k, (nom, n) in noms.items():
        out[k]['nom'] = nom
        out[k]['sources'].append(src_df(n) if n else 'images-module-13/R13.4-equipes-des-dossiers.html (page de référence des dossiers, données fixes l. %d)' % df(r'R13\.4-equipes-des-dossiers')[0]
                                 if k != 'BOU' else 'm01.js l. %d (« L. MARCHAND, BOULANGERE »)' % m01_ligne(r"cle: 'BOU'")[0])
    # compléments des données fixes
    n, l = df(r'^- Cabinet Exemple : SAS, créée le')
    out['CAB'].update({'creee_le': '26/12/2026', 'validee_le': '28/12/2026', 'president': 'Claire D.', 'numero_ordre': '14-0042871', 'numero_tva_df': 'FR36009900119'})
    out['CAB']['sources'].append(src_df(n))
    if out['CAB']['numero_tva'] != 'FR36009900119':
        conflit('Numéro de TVA de Cabinet Exemple', [{'ou': src_df(n), 'valeur': 'FR36009900119'}, {'ou': 'clé calculée du SIREN 009900119 (m01.js l. 211, Numeros.tvaDuSiren)', 'valeur': out['CAB']['numero_tva']}],
                'garder la clé calculée du SIREN ; corriger la ligne des données fixes', [src_df(n), 'm01.js'])
    if out['CAB'].get('representant') is None:
        conflit('Représentant légal de Cabinet Exemple', [{'ou': 'm01.js l. %d' % m01_ligne(r"cle: 'CAB'")[0], 'valeur': 'representant: null'}, {'ou': src_df(n), 'valeur': 'présidente Claire D.'}],
                'les données fixes priment : Claire D., présidente, sur toutes les pages ; m01.js reste tel quel (base arrêtée)', [src_df(n)])
        out['CAB']['representant'] = 'Claire D.'
    n2, _ = df(r'^- SAS Atelier Morel : J\. Morel en est le président')
    out['0427']['president'] = 'J. Morel'
    out['0427']['sources'].append(src_df(n2))
    n3, _ = df(r'^- SAS Mobile Express : créée le 06/01/2027')
    out['0641'].update({'creee_le': '06/01/2027', 'validee_le': '08/01/2027', 'tenue': 'Tenue dans PILIQI', 'premieres_ventes': '20/03/2027'})
    out['0641']['sources'] += [src_df(n3), src_df(df(r'Premières ventes de SAS Mobile Express')[0])]
    n4, _ = df(r'^- SAS Lebrun Mobile : créée le 10/01/2027')
    out['0633'].update({'creee_le': '10/01/2027', 'validee_le': '12/01/2027'})
    out['0633']['sources'].append(src_df(n4))
    n5, _ = df(r'SARL Troc Multimédia déclare Jean P\.')
    out['0655'].update({'validee_le': '03/02/2027', 'expert_comptable_declare': 'Jean P. (Cabinet Voisin), déclaré le 15/02/2027'})
    out['0655']['sources'].append(src_df(n5))
    n6, _ = df(r'^- Mandats de prélèvement')
    out['0641']['mandat'] = 'RUM PLQ-ME-000417, signé le 08/01/2027, IBAN ••••1234'
    out['CAB']['mandat'] = 'RUM PLQ-CE-000398, signé le 04/01/2027, IBAN ••••7310'
    out['0427']['mandat'] = 'RUM PLQ-AM-000401, signé le 04/01/2027, IBAN ••••4482'
    for k in ('0641', 'CAB', '0427'):
        out[k]['sources'].append(src_df(n6))
    # contrôle des dates de m01 contre les données fixes
    for k, dvf, ncf in (('0641', '08/01/2027', n3), ('0633', '12/01/2027', n4), ('CAB', '28/12/2026', n), ('0655', '03/02/2027', n5)):
        age = next(s['age'] for s in bloc_m01('SOCIETES') if s['cle'] == k)
        if jour_avant(age) != dvf:
            conflit('Date de validation de %s' % out[k]['nom'], [{'ou': 'm01.js (age %d → %s)' % (age, jour_avant(age))}, {'ou': src_df(ncf), 'valeur': dvf}],
                    'les données fixes priment', [src_df(ncf)])
    # sociétés montrées que la base n'a pas (données fixes l. 55-70, 84, 85)
    autres = [('SAS Librairie Vasseur', r'^\| B\. Lacroix'), ('SAS Ferme du Val', r'^\| M\. Brunet'), ('SAS Domaine des Cèdres', r'^\| S\. Carpentier'),
              ('EI Atelier Lemoine', r'^\| R\. Lemoine'), ('SAS Brasserie du Quai', r'C\. Marchand, propriétaire de SAS Brasserie du Quai')]
    for nom, mot in autres:
        out[nom] = {'cle': nom, 'nom': nom, 'sources': [src_df(df(mot)[0])], 'hors_base': True}
    return out


# ---------------------------------------------------------------- établissements
TERR = {'metropole': 'métropole', 'martinique': 'Martinique', 'saint_martin': 'Saint-Martin', 'saint_barthelemy': 'Saint-Barthélemy',
        'saint_pierre_et_miquelon': 'Saint-Pierre-et-Miquelon'}
ACT = {'revente_articles': 'Revente d’articles', 'objets_occasion': 'Objets d’occasion', 'restauration': 'Restauration', 'hebergement': 'Hébergement',
       'chantiers': 'Chantiers', 'location': 'Location'}


def etablissements(S):
    rep = {x['valeur']: x for x in NUMF['siret']}
    out = {}
    for e in bloc_m01('ETABLISSEMENTS'):
        r = rep.get(e['siret'], {}).get('repertoire', {})
        o = {'code': e['code'], 'societe': e['soc'], 'nom': e['nom'], 'siret': e['siret'], 'territoire': TERR.get(e['terr'], e['terr']),
             'activites': [ACT[a] for a in e.get('activites', [])], 'etat': 'fermé temporairement' if e.get('ferme') else 'ouvert',
             'adresse': ('%s, %s %s' % (r.get('adresse'), r.get('code_postal'), r.get('ville'))) if r else None,
             'principal': e.get('principal'), 'email': e.get('email'), 'telephone': e.get('tel'),
             'sources': ['m01.js l. %d' % e['_ligne']] + (['numeros-fictifs.json (répertoire Sirene simulé)'] if r else [])}
        if e.get('ferme'):
            n, _ = m01_ligne(r'fin: ferme \? instant\(40\)')
            o['ferme_le'] = jour_avant(40)
            o['sources'].append('m01.js l. %d (fin : instant(40))' % n)
        out[e['code']] = o
    # Montreuil : activités et adresse (données fixes)
    n, _ = df(r'^\| Montreuil · Croix-de-Chavaux \(MTR\)')
    out['MTR']['activites'] = ['Revente d’articles', 'Objets d’occasion']
    out['MTR']['sources'].append(src_df(n))
    conflit('Activités de Montreuil · Croix-de-Chavaux (MTR)', [{'ou': 'm01.js l. %d' % m01_ligne(r"code: 'MTR'")[0], 'valeur': 'Revente d’articles'},
                                                                 {'ou': src_df(n), 'valeur': 'Revente d’articles et Objets d’occasion'}],
            'les données fixes priment (elles complètent la base sans la changer) : Montreuil a les deux activités', [src_df(n)])
    n2, l2 = df(r'^- Montreuil · Croix-de-Chavaux \(SAS Mobile Express, 0641\) : adresse')
    if out['MTR']['adresse'] and '4 place de la Croix-de-Chavaux' not in out['MTR']['adresse']:
        conflit('Adresse de Montreuil · Croix-de-Chavaux', [{'ou': 'numeros-fictifs.json', 'valeur': out['MTR']['adresse']}, {'ou': src_df(n2), 'valeur': '4 place de la Croix-de-Chavaux, 93100 Montreuil'}],
                'les données fixes priment', [src_df(n2)])
    out['MTR']['adresse'] = '4 place de la Croix-de-Chavaux, 93100 Montreuil'
    out['MTR']['livre_de_police_ouvert_le'] = '08/01/2027'
    out['MTR']['sources'].append(src_df(n2))
    # établissements d'exemple
    n0, _ = df(r'^## Établissements d.exemple')
    for i in range(n0, n0 + 20):
        m = re.match(r'^\| ([^|]+) \| ([A-Z0-9]{3}) \| ([^|]+) \|$', DF[i - 1])
        if not m:
            continue
        nom, code, quoi = m.group(1).strip(), m.group(2), m.group(3).strip()
        acts = [a for a in ACT.values() if a.lower().replace('’', "'") in quoi.lower().replace('’', "'")]
        terr = next((t for t in ('La Réunion', 'Saint-Martin', 'Guyane', 'Corse') if t in quoi), 'métropole')
        o = {'code': code, 'societe': '0641', 'nom': nom, 'territoire': terr, 'activites': acts, 'etat': 'ouvert', 'exemple': True,
             'responsable_montre': 'H. Perrin', 'sources': [src_df(i), src_df(df(r'^Les images d.une activité ou d.un territoire')[0])]}
        if code in out:
            o0 = out[code]
            conflit('Code %s porté par deux établissements' % code,
                    [{'ou': o0['sources'][0], 'valeur': '%s (%s, %s)' % (o0['nom'], S[o0['societe']]['nom'], o0['territoire'])},
                     {'ou': src_df(i), 'valeur': '%s (établissement d’exemple de SAS Mobile Express, %s)' % (nom, terr)},
                     {'ou': src_df(df(r'^- Les Cayes Marine SARL')[0]), 'valeur': 'FAC-MAR-2027-… et DEV-MAR-2027-… de Les Cayes Marine SARL, cliente de « Marigot · Rue de la République (MAR) »'}],
                    'donner à l’établissement d’exemple un autre code (par exemple « MRR »), le code étant unique dans la société et tenu partout ; deux sociétés différentes peuvent garder chacune un MAR, mais une même page ne doit pas les confondre ; à trancher par l’éditeur',
                    [o0['sources'][0], src_df(i)])
            out[code + '@exemple'] = o
        else:
            out[code] = o
    # second établissement de Cabinet Exemple
    n3, l3 = df(r'Cabinet Exemple · Lyon 7e')
    out['LY7'] = {'code': 'LY7', 'societe': 'CAB', 'nom': 'Cabinet Exemple · Lyon 7e', 'siret': '00990011926328', 'territoire': 'métropole', 'activites': [],
                  'etat': 'ouvert', 'exemple': True, 'sources': [src_df(n3)]}
    # contrôles des clés
    for k, e in out.items():
        if e.get('siret'):
            e['siret_luhn'] = luhn(e['siret'])
            if not e['siret_luhn']:
                conflit('SIRET de %s sans clé juste' % e['nom'], [{'ou': e['sources'][-1], 'valeur': e['siret']}],
                        'corriger le numéro à la source (demonstration.md l. 35)', e['sources'])
    return out


# ---------------------------------------------------------------- comptes et personnes
ROLE_SOC = {'proprietaire': 'Propriétaire', 'administrateur': 'Administrateur', 'membre_cabinet': 'Membre du cabinet'}
ROLE_ETAB = {'responsable': 'Responsable de l’établissement', 'vendeur': 'Vendeur', 'observateur': 'Observateur'}


def personnes(S, E):
    out = {}
    for x in bloc_m01('COMPTES'):
        role = ROLE_SOC.get(x['role']) if x['role'] != 'membre' else ROLE_ETAB.get(x.get('roleEtab'), x.get('roleEtab'))
        portee = ('tous les établissements' if x.get('tous') else ('sélection : ' + ', '.join(x['selection']) if x.get('selection') else (x.get('etab') or '')))
        o = {'nom': x['nom'], 'initiales': initiales(x['nom']), 'cle': x['cle'],
             'roles': [{'societe': x['soc'], 'role': role, 'portee': portee, 'statut': x.get('statut', 'actif')}],
             'cases_en_plus': x.get('extra', []), 'sources': ['m01.js l. %d' % x['_ligne']]}
        if x.get('nommePar'):
            o['roles'][0]['nomme_par'] = x['nommePar']
            o['roles'][0]['avant'] = x.get('avantRole')
        out[x['nom']] = o
    # cases en plus des données fixes (l. 41-47)
    n0, _ = df(r'^## Comptes$')
    for i in range(n0, n0 + 12):
        m = re.match(r'^\| ([^|,]+), ([^|]+) \| ([^|]+) \| ([^|]+) \|', DF[i - 1])
        if not m:
            continue
        nom = m.group(1).strip()
        if nom in out:
            out[nom].setdefault('cases_donnees_fixes', []).append(m.group(4).strip())
            out[nom]['sources'].append(src_df(i))
            conflit('Cases cochées de %s' % nom, [{'ou': out[nom]['sources'][0], 'valeur': m.group(3).strip()}, {'ou': src_df(i), 'valeur': 'en plus : ' + m.group(4).strip()}],
                    'les données fixes priment (elles ajoutent des cases sans rien retirer)', [src_df(i)])
    # comptes que la base n'a pas (l. 55-70)
    n1, _ = df(r'^## Comptes que la base n.a pas')
    for i in range(n1, n1 + 25):
        l = DF[i - 1]
        m = re.match(r'^\| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$', l)
        if not m or m.group(1).strip() in ('Compte', '---'):
            continue
        noms = [n.strip() for n in m.group(1).split(',')]
        if len(noms) > 1 and all(re.match(r'^[A-ZÉ][a-zéèï]+ [A-Z]\.$|^[A-Z]\. [A-Z][a-z]+$', n) for n in noms):
            pass
        for nom in noms:
            if nom in out:
                continue
            out[nom] = {'nom': nom, 'initiales': initiales(nom), 'roles': [{'societe': m.group(2).strip(), 'role': m.group(3).strip()}],
                        'cases_en_plus': [m.group(4).strip()], 'sources': [src_df(i)], 'hors_base': True}
    # personnes nommées ailleurs dans les données fixes
    for nom, soc, role, mot in (('C. Martin', 'SAS Mobile Express', 'Expert-comptable de la société (déclaré)', r'son expert-comptable déclaré, C\. Martin'),
                                ('É. Garnier', 'SAS Brasserie du Quai', 'Propriétaire (avant la transmission)', r'É\. Garnier'),
                                ('C. Marchand', 'SAS Brasserie du Quai', 'Propriétaire (après la transmission, état illustratif)', r'C\. Marchand, propriétaire')):
        n, _ = df(mot)
        out.setdefault(nom, {'nom': nom, 'initiales': initiales(nom), 'roles': [{'societe': soc, 'role': role}], 'sources': [src_df(n)], 'hors_base': True})
    return out


# ---------------------------------------------------------------- dossiers du cabinet
def equipes_r134():
    """Équipes des dossiers de la page de référence R13.4 (données fixes l. 66)."""
    rel = 'images-module-13/R13.4-equipes-des-dossiers.html'
    V = c.vues(COMMIT, [rel], quiet=True)
    t = c.ns(V[rel]['main'])
    t = t[t.index('Dossier Signataire Chef de mission Autres rôles') + len('Dossier Signataire Chef de mission Autres rôles'):]
    res = {}
    for bloc in t.split('Équipe du dossier'):
        bloc = bloc.strip()
        m = re.match(r'^(\d{4}) (.+?) (Dossier lié|Demande de lien reçue|Invitation envoyée|Lien terminé) (.*)$', bloc)
        if not m:
            continue
        code, nom, etat, reste = m.groups()
        sig, chef = None, None
        ms = re.match(r'^(?:Sans signataire|[A-Z]{2} ([A-ZÉ][a-zéèï]+ [A-Z]\.)) ?(.*)$', reste)
        if ms:
            sig = ms.group(1)
            reste = ms.group(2)
        mc = re.match(r'^(?:—|[A-Z]{2} ([A-ZÉ][a-zéèï]+ [A-Z]\.)) ?(.*)$', reste)
        if mc:
            chef = mc.group(1)
            reste = mc.group(2)
        autres = re.findall(r'([A-ZÉ][a-zéèï]+(?: [a-zéè]+)*) · ([A-ZÉ][a-zéèï]+ [A-Z]\.)', reste)
        res[code] = {'code': code, 'nom': nom, 'etat_du_lien': etat, 'signataire': sig, 'chef_de_mission': chef,
                     'autres_roles': [{'role': r, 'nom': n} for r, n in autres]}
    return res, rel


def dossiers(S):
    eq, rel = equipes_r134()
    n66, _ = df(r'^\| Paul R\., Inès B\., Sarah V\., Marc L\.')
    n81, _ = df(r'^- Les dossiers 0427 Atelier Morel, 0641 Mobile Express')
    n120, l120 = df(r'^- Série « FAC » de Cabinet Exemple · Lyon 2e en 2027')
    n123, _ = df(r'^- Dossier 0702 Maison Ferrand \(QM72')
    n137, _ = df(r'^- Dossiers 0641 et 0655 : leur paie est tenue par le cabinet')
    n107, _ = df(r'^- Fiche du dossier 0655 vue par Inès B\.')
    n102, _ = df(r'^- Dossier 0702 Maison Ferrand, « Tenue par mon cabinet »')
    n135, _ = df(r'^- Dossier 0641 \(SAS Mobile Express\) : l.exercice 2027')
    n95, _ = df(r'^- Inès B\. est dans l.équipe de sept dossiers')
    soc_de = {'0427': '0427', '0512': '0512', '0388': '0388', '0633': '0633', '0641': '0641', '0655': '0655', '0702': '0702'}
    out = {}
    for code, e in eq.items():
        o = dict(e)
        o['societe'] = soc_de.get(code)
        o['sources'] = ['%s (page de référence, %s)' % (rel, src_df(n66))]
        out[code] = o
    paie = {'0427': True, '0641': True, '0655': True, '0702': True, '0633': False}
    for k, v in paie.items():
        out[k]['paie'] = v
        out[k]['lettre_de_mission_paie'] = v
        out[k]['sources'].append(src_df(n81))
    out['0702'].update({'missions': ['tenue de la comptabilité des cinq établissements', 'TVA mensuelle', 'déclarations OSS trimestrielles (hors de PILIQI)',
                                     'comptes annuels et liasse', 'juridique annuel', 'paie de ses 6 salariés'],
                        'salaries': 6, 'tenue': 'Tenue par mon cabinet', 'dsn_novembre': 'ne se note pas (sans signataire)'})
    out['0702']['sources'] += [src_df(n123), src_df(n102)]
    out['0655'].update({'mission_paie': 'Paie et DSN (2 salariés)', 'salaries': 2,
                        'dsn_novembre': {'etat': 'À déposer avant le 15/12 · PILIQI ne paie rien', 'montant_cotisations_euros': 1836}})
    out['0655']['sources'] += [src_df(n137), src_df(n107)]
    out['0641'].update({'dsn_novembre': {'etat': 'À déposer avant le 15/12 · PILIQI ne paie rien'}, 'tenue': 'Tenue dans PILIQI'})
    out['0641']['sources'] += [src_df(n137), src_df(n135)]
    hon = {'0427': (890, 1068, 'FAC-CAB-2027-000289'), '0633': (780, 936, 'FAC-CAB-2027-000290'), '0655': (650, 780, 'FAC-CAB-2027-000291'),
           '0702': (780, 936, 'FAC-CAB-2027-000292'), '0641': (1100, 1320, 'FAC-CAB-2027-000293')}
    for k, (ht, ttc, num) in hon.items():
        out[k]['honoraires_mensuels'] = {'ht_euros': ht, 'ttc_euros': ttc, 'facture_de_novembre': num}
        out[k]['sources'].append(src_df(n120))
    n168 = ligne_u(r'^- Étude U, dossier 0388 et bordereau de détaxe')
    if n168 and '0388' in out:
        if '220,00 € HT par mois' not in DF[n168 - 1]:
            raise SystemExit('ligne %d des données fixes : honoraires de 0388 absents' % n168)
        out['0388']['honoraires_mensuels'] = {'ht_euros': 220, 'ttc_euros': None, 'facture_de_novembre': None}
        out['0388']['paie'] = False
        out['0388']['lettre_de_mission_paie'] = False
        out['0388']['sources'].append(src_df(n168))
    out['0641']['honoraires_complementaires_novembre'] = {'ht_euros': 450, 'ttc_euros': 540, 'facture': 'FAC-CAB-2027-000294'}
    out['0633']['ecriture_paie'] = 'PA-11 au brouillard, saisie par Inès B. le 01/12/2027 à 10:15 (la lettre ne prévoit pas la paie)'
    out['0633']['sources'].append(src_df(n123))
    # Inès B. dans sept dossiers
    ines = sorted(k for k, d in out.items() if any(a['nom'] == 'Inès B.' for a in d['autres_roles']))
    if ines != ['0427', '0512', '0633', '0641', '0655', '0702', '0731']:
        conflit('Dossiers d’Inès B.', [{'ou': rel, 'valeur': ', '.join(ines)}, {'ou': src_df(n95), 'valeur': '0427, 0512, 0633, 0641, 0655, 0702 et 0731'}],
                'les données fixes priment', [src_df(n95)])
    # vérification R13.4 contre l. 66 et l. 123
    if out['0641']['signataire'] != 'Paul R.':
        conflit('Signataire du dossier 0641', [{'ou': rel, 'valeur': out['0641']['signataire']}, {'ou': src_df(n66), 'valeur': 'Paul R.'}], 'les données fixes priment', [src_df(n66)])
    return out


# ---------------------------------------------------------------- documents des données fixes
MOIS = {'janvier': 1, 'février': 2, 'mars': 3, 'avril': 4, 'mai': 5, 'juin': 6, 'juillet': 7, 'août': 8, 'septembre': 9, 'octobre': 10, 'novembre': 11, 'décembre': 12}
DOCS = {}


def doc(num, src, **champs):
    d = DOCS.setdefault(num, {'num': num, 'type': docs.TYPES.get(num.split('-')[0], num.split('-')[0]), 'sources': []})
    for k, v in champs.items():
        if v is None:
            continue
        if k in d and d[k] != v and k not in ('etat',):
            d.setdefault('remplace', []).append({'champ': k, 'avant': d[k], 'par': src})
        d[k] = v
    if src not in d['sources']:
        d['sources'].append(src)
    return d


ETATS = [
    (r'partiellement payée', 'Partiellement payée'), (r'restant due', 'Restant due'), (r'\bpayée\b', 'Payée'), (r'refusée par le client', 'Refusée par le client'),
    (r'en retard', 'En retard'), (r'\bsoldée\b', 'Soldée'), (r'\béchue\b', 'Échue'), (r'à encaisser', 'À encaisser'), (r'\benvoyée\b', 'Envoyée'),
    (r'\brétracté\b', 'Rétracté'), (r'\bremplacé\b', 'Remplacé'), (r'\brefusé\b', 'Refusé'), (r'transformé en (?:facture|FAC)', 'Transformé en facture'),
    (r'\baccepté\b', 'Accepté'), (r'\benvoyé\b', 'Envoyé'), (r'remboursé', 'Remboursé'),
]
MOTS_PAS_CLIENT = re.compile(r'^(export|livraison|factures? |facture d|émise|envoyée|payée|réglée|échue|restant|relance|chèque|en retard|refusée|partiellement|'
                             r'soldée|non montré|transformé|accepté|remplacé|rétracté|valide|valable|expire|nouvelle version|signé|envoyé|à transformer|reçu|'
                             r'devis|acompte|frais|loyer|forfait|honoraires|avec la facture|avoir|rétractation|réglée|au plus tard|entre|sur |TK-|FAC-|DEV-|'
                             r'premier|vente|chantier|montant|\d)', re.I)


def segment(seg, prefixe, src, flags=None):
    """« 000384 du 08/09/2027, SAS Nettoyage Pro Est, 1 184,40 €, échue le … » → document."""
    flags = flags or {}
    seg = seg.strip().rstrip('.').strip()
    m = re.match(r'^(\d{6})\b(.*)$', seg)
    if not m:
        return None
    num = '%s-%s' % (prefixe, m.group(1))
    reste = m.group(2)
    champs = {}
    md = re.match(r'^,? du (\d{2}/\d{2}/\d{4})(?: (?:à|après|entre|émise au plus tard à) [^,]*)?(.*)$', reste)
    if md:
        champs[flags.get('date', 'date')] = md.group(1)
        mh = re.match(r'^ à (\d{2}:\d{2})', reste[len(' du 00/00/0000') + (1 if reste.startswith(',') else 0):])
        if mh:
            champs['heure'] = mh.group(1)
        reste = md.group(2)
    elif re.match(r'^, (?:au plus tard|entre|avant) ', reste):
        champs['date_approchee'] = re.match(r'^, ((?:au plus tard|entre|avant) [^,;]*)', reste).group(1)
    parts = [p.strip() for p in re.split(r',\s+(?![^()]*\))', reste.strip(' ,')) if p.strip()]
    for p in parts:
        if 'client' not in champs and 'fournisseur' not in champs and not MOTS_PAS_CLIENT.match(p) and not re.search(r'€', p) and re.match(r'^[A-ZÉ]', p):
            champs['fournisseur' if prefixe.startswith(('ACH', 'AVF')) else 'client'] = re.sub(r'\s*\(.*\)$', '', p) if not p.startswith('Éco-organisme') else p
            continue
        mm = c.montants(p)
        if mm and 'ttc' not in champs and not re.search(r'\bHT\b|acompte|TVA|reprise', p):
            champs['facture_ttc' if re.search(r'facturé', p) else flags.get('montant', 'ttc')] = mm[0]
        for rx, etat in ETATS:
            if re.search(rx, p):
                champs['etat'] = etat  # le dernier état écrit est celui du 03/12/2027 (la ligne suit l'ordre des faits)
                break
        mdoc = re.search(r'(TK|FAC|DEV)-[A-Z]{3}-\d{4}-\d{6}', p)
        if mdoc:
            champs.setdefault('lie_a', []).append(mdoc.group(0))
        me = re.search(r'(?:échue|échu|échéance)(?: le)? (\d{2}/\d{2}/\d{4})', p)
        if me:
            champs['echeance'] = me.group(1)
        mht = re.search(r'\(([\d  ]+,\d{2}) € HT\)', p)
        if mht:
            champs['ht'] = c.centimes(mht.group(1))
    if 'heure' in champs and champs.get('date'):
        pass
    champs['texte_source'] = seg[:220]
    return doc(num, src, **champs)


def series_donnees_fixes():
    # FAC-CAB (l. 120)
    n, l = df(r'^- Série « FAC » de Cabinet Exemple · Lyon 2e en 2027')
    s = src_df(n)
    for m in re.finditer(r'(?:FAC-CAB-2027-)?(\d{6}) \((\w+), (?:payée le )?(\d{2}/\d{2})\)', l):
        mo = MOIS[m.group(2)]
        doc('FAC-CAB-2027-' + m.group(1), s, date='18/%02d/2027' % mo, client='SAS Atelier Morel', dossier='0427', ht=89000, tva=17800, ttc=106800,
            echeance='25/%02d/%d' % (mo % 12 + 1, 2027 if mo < 12 else 2028), etat='Payée', paye_le=(m.group(3) + '/2027') if m.group(3) else None)
    doc('FAC-CAB-2027-000289', s, date='18/11/2027', client='SAS Atelier Morel', dossier='0427', ht=89000, tva=17800, ttc=106800, echeance='25/12/2027', etat='Restant due')
    for num, cl, dos, ht, ttc in (('000290', 'SAS Lebrun Mobile', '0633', 78000, 93600), ('000291', 'SARL Troc Multimédia', '0655', 65000, 78000),
                                  ('000292', 'SAS Maison Ferrand', '0702', 78000, 93600), ('000293', 'SAS Mobile Express', '0641', 110000, 132000)):
        doc('FAC-CAB-2027-' + num, s, date='18/11/2027', client=cl, dossier=dos, ht=ht, tva=ttc - ht, ttc=ttc)
    doc('FAC-CAB-2027-000294', s, date='19/11/2027', client='SAS Mobile Express', adresse='Montreuil · Croix-de-Chavaux', dossier='0641', ht=45000, tva=9000, ttc=54000,
        echeance='19/12/2027', mode='virement')
    SERIES['FAC-CAB-2027'] = {'dernier': 294, 'source': s, 'regle': 'aucune facture de 2027 après 000294 ; aucun numéro « CE-… »'}
    # FAC-MTR (l. 124), DEV-MTR et RAC-MTR (l. 125), AV-MTR (l. 131)
    for motif, pref, coupe in ((r'^- Série FAC-MTR-2027 de Montreuil', 'FAC-MTR-2027', None), (r'^- Série DEV-MTR-2027 de Montreuil', 'DEV-MTR-2027', 'Reçus d’acompte RAC-MTR-2027'),
                               (r'^- Série AV-MTR-2027 de Montreuil', 'AV-MTR-2027', None)):
        n, l = df(motif)
        corps = l.split(' : ', 1)[1]
        if coupe:
            corps, rac = corps.split(coupe, 1)
            for seg in re.split(r'(?:,| ;) (?=\d{6} du )', rac.split(' : ', 1)[1]):
                mm = re.match(r'^(\d{6}) du (\d{2}/\d{2}/\d{4}) \(([^,]+), ([\d  ]+,\d{2}) €, pour (\d{6})\)', seg.strip().rstrip('.'))
                if mm:
                    doc('RAC-MTR-2027-' + mm.group(1), src_df(n), date=mm.group(2), client=mm.group(3), ttc=c.centimes(mm.group(4)), devis='DEV-MTR-2027-' + mm.group(5))
        for seg in re.split(r' ; |\. (?=\d{6} )', corps):
            segment(seg, pref, src_df(n))
        mr = re.search(r'Rien après (\d{6})', l)
        SERIES[pref] = {'dernier': int(mr.group(1)) if mr else None, 'source': src_df(n)}
    SERIES['DEV-MTR-2027']['dernier'] = 83
    SERIES['RAC-MTR-2027'] = {'dernier': 10, 'source': src_df(df(r'^- Série DEV-MTR-2027 de Montreuil')[0])}
    n119, _ = df(r'^- Montreuil, devis : DEV-MTR-2027-000082')
    doc('DEV-MTR-2027-000082', src_df(n119), date='02/12/2027', client='SAS Nettoyage Pro Est', ttc=48880, etat='Envoyé', remplace='DEV-MTR-2027-000074')
    doc('DEV-MTR-2027-000074', src_df(n119), etat='Remplacé', remplace_par='DEV-MTR-2027-000082')
    # l. 126 : autres séries, puis l. 128 qui remplace FAC-PAR-…321
    n, l = df(r'^- Autres séries \(QM64 et QM74')
    corps = l.split('. ', 1)[1]
    heads = list(re.finditer(r'(?:^|(?<=\. )|(?<=; ))((FAC|DEV|ACH)-([A-Z]{3})-(\d{4}))(?: [^:]{0,120})? : |Écritures VT-PAR : ', corps))
    for i, h in enumerate(heads):
        fin = heads[i + 1].start() if i + 1 < len(heads) else len(corps)
        if h.group(0).startswith('Écritures'):
            continue
        pref = h.group(1)
        flags = {}
        if 'dates d’acceptation' in h.group(0):
            flags = {'date': 'accepte_le', 'montant': 'facture_ttc'}
        if 'dates des pages sont des échéances' in h.group(0):
            flags = {'date': 'date'}
        for seg in re.split(r' ; ', corps[h.end():fin]):
            d = segment(seg.rstrip('. '), pref, src_df(n), flags)
            if d is not None and pref.startswith('DEV-RRN'):
                ma = re.search(r'accepté le (\d{2}/\d{2}/\d{4})', seg)
                if ma:
                    d['accepte_le'] = ma.group(1)
                if 'date' in d and 'accepte_le' in flags.values():
                    d.pop('date', None)
            if d is not None and pref.startswith('FAC-LYN'):
                mp = re.search(r'(?:réglée par virement|payée en ligne) le (\d{2}/\d{2}/\d{4})', seg)
                if mp:
                    d['paye_le'] = mp.group(1)
                    d.pop('date', None) if d.get('date') == mp.group(1) else None
    n128, _ = df(r'^- FAC-PAR-2027-000321 du 23/11/2027')
    doc('FAC-PAR-2027-000321', src_df(n128), date='23/11/2027', client='Place de marché en ligne', ttc=212350, etat='Payée', paye_le='24/11/2027', mode='virement')
    DOCS['FAC-PAR-2027-000321']['remplace'] = [{'champ': 'paiement', 'avant': 'payée en espèces le 25/11/2027 (%s)' % src_df(n), 'par': src_df(n128)}]
    # l. 133 : Les Cayes Marine (FAC-MAR, DEV-MAR)
    n, l = df(r'^- Les Cayes Marine SARL, cliente de Marigot')
    for m in re.finditer(r'((?:FAC|DEV)-MAR-2027-\d{6}) du (\d{2}/\d{2}/\d{4}) \(([\d  ]+,\d{2}) €, ([^)]+)\)', l):
        etat = next((e for rx, e in ETATS if re.search(rx, m.group(4))), None)
        doc(m.group(1), src_df(n), date=m.group(2), client='Les Cayes Marine SARL', ttc=c.centimes(m.group(3)), etat=etat, etablissement='MAR (exemple)')
    doc('FAC-MAR-2027-000031', src_df(n), date='12/11/2027', client='Karibu Parts SAS', etablissement='MAR (exemple)')
    # lignes isolées
    n, _ = df(r'^- Factures d’Atelier Morel · Grands Champs : série')
    doc('FAC-ATM-2027-000214', src_df(n), date='02/12/2027', client='Crèche Les Lutins', ht=415000, ttc=498000)
    n, _ = df(r'^- SAS Lebrun Mobile, vente sur place de marché en ligne')
    doc('FAC-LYN-2027-000400', src_df(n), date='24/11/2027', ttc=32900, client='Place de marché en ligne')
    doc('FAC-LYN-2027-000399', src_df(n), date='24/11/2027')
    n, _ = df(r'^- Dossier 0702 Maison Ferrand, « Tenue par mon cabinet »')
    doc('FAC-LYO-2027-000812', src_df(n), date='29/11/2027', client='Traiteur Bellecour', ht=105500, tva=21100, ttc=126600)
    n, l = df(r'^- Tickets Z du 21/11/2027')
    doc('Z-NTE-2027-000276', src_df(n), date='21/11/2027', ttc=346880)
    doc('Z-LYN-2027-000313', src_df(n), date='21/11/2027', ttc=943400)
    SERIES['Z-NTE-2027'] = {'premier_jour': '19/02/2027', 'source': src_df(n)}
    SERIES['Z-LYN-2027'] = {'premier_jour': '13/01/2027', 'source': src_df(n)}
    n, _ = df(r'^- Premières ventes de SAS Mobile Express')
    for code in ('PAR', 'MTR', 'VIN'):
        SERIES['Z-%s-2027' % code] = {'regle_numero': 'rang du jour dans l’année moins 78', 'decalage': 78, 'premier_jour': '20/03/2027', 'source': src_df(n)}
    doc('CLE-MTR-2027-000001', src_df(n), periode='du 20/03/2027 au 31/12/2027')
    doc('CLM-MTR-2027-000009', src_df(n), periode='novembre 2027', ttc=4085010)
    SERIES['CLM-MTR-2027'] = {'premier': 1, 'dernier': 10, 'regle_numero': '000001 = mars … 000010 = décembre', 'source': src_df(n)}
    n, _ = df(r'^- FAC-MTR-2027-000413 du 03/12/2027')
    doc('FAC-MTR-2027-000413', src_df(n), date='03/12/2027', heure='09:14', client='Atelier Mobile Bruxelles SRL', ttc=147600, etat='À encaisser')
    # numéros complets suivis de « du <date> » dans toute autre ligne (complément, sans écraser)
    for i, l in enumerate(DF, 1):
        for m in re.finditer(docs.NUM.pattern + r' du (\d{2}/\d{2}/\d{4})', l):
            num = m.group(0).split(' du ')[0]
            d = DOCS.get(num)
            if d is None:
                doc(num, src_df(i), date=m.group(5))
            elif 'date' not in d and 'accepte_le' not in d:
                d['date'] = m.group(5)
                d['sources'].append(src_df(i))
    # numéros dits inexistants
    SERIES['FAC-MTR-2027']['dernier'] = 418
    SERIES['AV-MTR-2027']['dernier'] = 41
    INTERDITS.extend([{'motif': p.pattern, 'attendu': a, 'source': s} for p, a, s in docs.MAUVAISES_FORMES])


SERIES = {}
INTERDITS = []


def lignes_etude_u():
    """Documents fixés par les lignes ajoutées par l'étude U (l. 151 et suivantes) ; numéros remplacés (interdits, avec leur
    remplaçant). Sans la ligne, rien n'est ajouté."""
    n = ligne_u(r'^- Étude U, conflits C11 et C12 ')
    if n:
        REGLES.append({'id': 'R%02d' % (len(REGLES) + 1), 'sujet': 'Date et montant TTC de ACH-MTR-2027-000091 (conflits C11 et C12 du plan T)', 'montre': [], 'regle': src_df(n)})
        doc('ACH-MTR-2027-000091', src_df(n), date='05/11/2027', ttc=208732, fournisseur='Shenzhen Accessoires Ltd', etat='Validée')
    n = ligne_u(r'^- Étude U, conflit C13 ')
    if n:
        REGLES.append({'id': 'R%02d' % (len(REGLES) + 1), 'sujet': 'Date de AVF-MTR-2027-000008 (conflit C13 du plan T)', 'montre': [], 'regle': src_df(n)})
        doc('AVF-MTR-2027-000008', src_df(n), date='26/10/2027', ttc=1034, fournisseur='Distrimobile France')
    n = ligne_u(r'^- Étude U, conflit C14 ')
    if n:
        REGLES.append({'id': 'R%02d' % (len(REGLES) + 1), 'sujet': 'Client de TK-MTR-2027-008124 (conflit C14 du plan T)', 'montre': [], 'regle': src_df(n)})
        doc('TK-MTR-2027-008124', src_df(n), date='29/11/2027', ttc=21890, client='Client comptoir')
    n = ligne_u(r'^- Chantiers de Rennes · Rénovation')
    if n:
        l = DF[n - 1]
        nouveaux = {  # ancien numéro de la l. 126 (ou des pages) → nouveau, client, date d'acceptation ou d'émission
            'DEV-RRN-2026-000040': ('DEV-RRN-2027-000050', 'M. Kerven', '22/03/2027', 1500000),
            'DEV-RRN-2026-000064': ('DEV-RRN-2027-000051', 'Mme Dubreuil', '24/03/2027', 960000),
            'DEV-RRN-2026-000058': ('DEV-RRN-2027-000053', 'SARL Bati Ouest', '25/03/2027', 1400000),
            'DEV-RRN-2026-000071': ('DEV-RRN-2027-000054', 'M. et Mme Guéguen', '29/03/2027', 2480000),
            'FAC-RRN-2026-000163': ('FAC-RRN-2027-000041', 'Mme Dubreuil', None, None),
            'FAC-RRN-2026-000177': ('FAC-RRN-2027-000047', 'SARL Bati Ouest', None, None),
            'FAC-RRN-2026-000188': ('FAC-RRN-2027-000044', 'M. et Mme Guéguen', '03/05/2027', None),
        }
        for ancien, (nv, client, date, ttc) in nouveaux.items():
            if nv not in l:
                raise SystemExit('ligne %d des données fixes : %s absent' % (n, nv))
            DOCS.pop(ancien, None)
            if nv.startswith('DEV'):
                doc(nv, src_df(n), client=client, accepte_le=date, ttc=ttc)
            else:
                doc(nv, src_df(n), client=client, date=date)
            INTERDITS.append({'motif': r'(?<![A-Z0-9-])' + re.escape(ancien) + r'(?![\d-])', 'attendu': nv, 'source': src_df(n), 'genre': 'numéro remplacé'})
    n = ligne_u(r'^- Étude U, numéros et dates sans source')
    if n:
        l = DF[n - 1]
        for i in range(36, 42):
            ancien, nv = 'TK-VGO-2027-0077%02d' % i, 'TK-VGO-2027-0047%02d' % i
            if 'TK-VGO-2027-004736' not in l or 'TK-VGO-2027-004741' not in l:
                raise SystemExit('ligne %d des données fixes : tickets de Vannes absents' % n)
            DOCS.pop(ancien, None)
            doc(nv, src_df(n), date='01/11/2027', client='Client comptoir')
            INTERDITS.append({'motif': r'(?<![A-Z0-9-])' + re.escape(ancien) + r'(?![\d-])', 'attendu': nv, 'source': src_df(n), 'genre': 'numéro remplacé'})
        if 'FAC-RRN-2027-000124, SCI Les Lilas, 4 560,00 €, est du 14/09/2027' not in l:
            raise SystemExit('ligne %d des données fixes : FAC-RRN-2027-000124 absent' % n)
        DOCS.pop('FAC-RRN-2027-000124', None)
        doc('FAC-RRN-2027-000124', src_df(n), date='14/09/2027', client='SCI Les Lilas', ttc=456000)
        REGLES.append({'id': 'R%02d' % (len(REGLES) + 1), 'sujet': 'Tickets de Vannes du 01/11/2027 et date de FAC-RRN-2027-000124 (ordre des séries)', 'montre': [], 'regle': src_df(n)})


# ---------------------------------------------------------------- clients, fournisseurs, produits
def tiers():
    cl, fo = {}, {}
    n, _ = df(r'^- SAS Nettoyage Pro Est, cliente de Mobile Express')
    cl['SAS Nettoyage Pro Est'] = {'nom': 'SAS Nettoyage Pro Est', 'cliente_de': 'SAS Mobile Express', 'adresse': '34 rue du Commerce, 93100 Montreuil', 'siren': '003046893',
                                   'sources': [src_df(n)]}
    n, _ = df(r'^- Les Cayes Marine SARL, cliente de Marigot')
    cl['Les Cayes Marine SARL'] = {'nom': 'Les Cayes Marine SARL', 'cliente_de': 'Marigot · Rue de la République (MAR, exemple de SAS Mobile Express)', 'siren': '006284517',
                                   'adresse': '8 rue de la Liberté, 97150 Marigot', 'email': 'compta@lescayesmarine.example', 'telephone': '0590 87 41 26',
                                   'depuis': '13/01/2027', 'sources': [src_df(n)]}
    for d in DOCS.values():
        if d.get('client') and d['client'] not in cl and not d['num'].startswith(('ACH', 'AVF')):
            cl[d['client']] = {'nom': d['client'], 'sources': list(d['sources'][:1]), 'vu_dans': d['num']}
    for nom, motif in (('Menuiserie Fabre', r'Menuiserie Fabre n.a qu.une facture'), ('Quincaillerie Martel', r'Quincaillerie Martel QM-5631'),
                       ('Scierie Durand', r'Scierie Durand FA-27-1102'), ('Énergie Locale', r'Énergie Locale EL-2027'), ('Télécom Pro', r'Télécom Pro TP-11-2027'),
                       ('Fournitures du Rhône', r'Fournitures du Rhône FR-27-0877'), ('Transports Rapides du Rhône', r'Transports Rapides du Rhône'),
                       ('Froid Pro Lyon', r'Froid Pro Lyon'), ('Restaurant L’Établi', r'Restaurant L’Établi'), ('Station du Pont', r'Station du Pont'),
                       ('Domaine des Terres Dorées', r'Domaine des Terres Dorées'), ('Emballages du Rhône', r'Emballages du Rhône'),
                       ('Accessoires Pro Distribution', r'Accessoires Pro Distribution'), ('Reconditionneur Atlantique', r'Reconditionneur Atlantique'),
                       ('Mobilteile Großhandel GmbH', r'Mobilteile Großhandel GmbH'), ('Distrimobile France', r'Distrimobile France')):
        n, _ = df(motif)
        fo[nom] = {'nom': nom, 'sources': [src_df(n)]}
    return cl, fo


PRODUIT_H = re.compile(r'^(Produit|Désignation|Article|Nom)\b', re.I)
REF_H = re.compile(r'^(Référence|Réf\.?)$', re.I)
REF = re.compile(r'^[A-Z0-9][A-Z0-9]*(?:-[A-Z0-9]+)+$')


def produits(V):
    """Produits vus sur les pages : référence → nom (et code-barres), quand les pages concordent.
    Lectures : paires « Référence », « Code-barres », « Nom » d'une fiche produit ; lignes d'un tableau qui ont une colonne
    « Référence » (ou « Réf. ») et une colonne « Produit », « Article », « Désignation » ou « Nom »."""
    noms = collections.defaultdict(lambda: collections.defaultdict(set))
    eans = collections.defaultdict(lambda: collections.defaultdict(set))
    for p, v in V.items():
        pr = dict((c.ns(k).strip(), c.ns(x).strip()) for k, x in v.get('paires', []))
        if REF.match(pr.get('Référence', '')) and pr.get('Nom'):
            noms[pr['Référence']][pr['Nom']].add(p)
            if re.fullmatch(r'\d{8,15}', pr.get('Code-barres', '')):
                eans[pr['Référence']][pr['Code-barres']].add(p)
        for t in v.get('tableaux', []):
            for l in t['lignes']:
                hs = docs.en_tetes(t, l)
                ir = next((i for i, h in enumerate(hs) if REF_H.match(h)), None)
                ino = next((i for i, h in enumerate(hs) if PRODUIT_H.match(h)), None)
                if ir is None or ino is None or ir >= len(l['c']) or ino >= len(l['c']):
                    continue
                ref = c.ns(l['c'][ir]).strip()
                nom = re.sub(r'\s*\*$', '', re.split(r'\s+(?:Retourné|Remplacé|Reste|Remise|Prix|Avoir)\b', c.ns(l['c'][ino]).strip())[0]).strip()
                if REF.match(ref) and nom and not nom.startswith(('—', '–')):
                    noms[ref][nom].add(p)
                icb = next((i for i, h in enumerate(hs) if re.match(r'^Code-barres$', h)), None)
                if icb is not None and icb < len(l['c']) and re.fullmatch(r'\d{8,15}', c.ns(l['c'][icb]).strip()):
                    eans[ref][c.ns(l['c'][icb]).strip()].add(p)
    out = {}
    for ref, ns_ in noms.items():
        o = sorted(ns_.items(), key=lambda x: (-len(x[1]), x[0]))
        tot = sum(len(x) for x in ns_.values())
        e = {'reference': ref, 'sources': []}
        if len(o) == 1 or all(o[0][0].startswith(n) or n.startswith(o[0][0]) for n, _ in o):
            e['nom'] = max((n for n, _ in o), key=len)
            if len(o) > 1:
                e['variantes'] = [n for n, _ in o]
            e['sources'].append('pages concordantes (%d)' % tot)
        else:
            idc = conflit('Nom du produit %s' % ref, [{'ou': ', '.join(sorted(ps)[:3]) + (' (+%d)' % (len(ps) - 3) if len(ps) > 3 else ''), 'valeur': n} for n, ps in o],
                          'aucune source ne tranche : garder le nom le plus montré (« %s », %d pages) partout, à confirmer' % (o[0][0], len(o[0][1])), ['pages'])
            e['nom'] = None
            e['conflit'] = idc
            e['noms_vus'] = {n: len(ps) for n, ps in o}
        if ref in eans:
            ce = sorted(eans[ref].items(), key=lambda x: -len(x[1]))
            e['code_barres'] = ce[0][0] if len(ce) == 1 else None
            if len(ce) > 1:
                e['codes_barres_vus'] = {k: len(ps) for k, ps in ce}
                e['conflit_code_barres'] = conflit('Code-barres du produit %s' % ref, [{'ou': ', '.join(sorted(ps)[:3]), 'valeur': k} for k, ps in ce],
                                                   'aucune source ne tranche : un seul code-barres par produit, à confirmer', ['pages'])
        out[ref] = e
    return out


def cle_ean(e):
    if len(e) != 13 or not e.isdigit():
        return False
    s = sum(int(d) * (3 if i % 2 else 1) for i, d in enumerate(e[:12]))
    return (10 - s % 10) % 10 == int(e[12])


# ---------------------------------------------------------------- documents vus sur les pages (consensus)
def documents_des_pages(V):
    obs = collections.defaultdict(list)
    for p, v in V.items():
        for o in docs.observations(p, v):
            o['page'] = p
            obs[o['num']].append(o)
    return obs


def consensus(obs):
    """Pour un numéro absent des données fixes : la valeur de chaque champ quand toutes les pages concordent ; sinon un conflit."""
    for num, os_ in sorted(obs.items()):
        if num in DOCS and DOCS[num].get('date') and DOCS[num].get('ttc') and DOCS[num].get('client'):
            continue
        d = DOCS.get(num)
        for champ in ('date', 'ttc', 'client'):
            if d is not None and d.get(champ) is not None:
                continue
            if champ == 'date' and d is not None and d.get('accepte_le'):
                continue
            vals = collections.defaultdict(set)
            for o in os_:
                if o.get(champ) is not None and not o.get('evenement'):
                    vals[o[champ]].add(o['page'])
            if not vals:
                continue
            if len(vals) == 1:
                val, ps = next(iter(vals.items()))
                d = doc(num, 'pages concordantes (%d)' % len(ps), **{champ: val})
            else:
                o = sorted(vals.items(), key=lambda x: (-len(x[1]), str(x[0])))
                montre = [{'ou': ', '.join(sorted(ps)[:3]) + (' (+%d)' % (len(ps) - 3) if len(ps) > 3 else ''),
                           'valeur': c.euros(val) if champ == 'ttc' else val} for val, ps in o]
                idc = conflit('%s de %s' % ({'date': 'Date', 'ttc': 'Montant TTC', 'client': 'Client'}[champ], num), montre,
                              'aucune source ne tranche : garder la valeur la plus montrée (%s, %d pages) et aligner les autres, à confirmer' % (
                                  c.euros(o[0][0]) if champ == 'ttc' else o[0][0], len(o[0][1])), ['pages'])
                d = DOCS.setdefault(num, {'num': num, 'type': docs.TYPES.get(num.split('-')[0]), 'sources': []})
                d.setdefault('conflits', {})[champ] = idc


# ---------------------------------------------------------------- DSN de 0641 : désaccord entre pages
DOSSIER_DE_SOC = {'MOBILE EXPRESS': '0641', 'TROC MULTIMEDIA': '0655', 'TROC MULTIMÉDIA': '0655', 'ATELIER MOREL': '0427', 'MAISON FERRAND': '0702',
                  'LEBRUN MOBILE': '0633', 'HOTEL DES TILLEULS': '0512', 'HÔTEL DES TILLEULS': '0512'}
NOMS_DOSSIERS = (('0641', 'Mobile Express'), ('0655', 'Troc Multimédia'), ('0427', 'Atelier Morel'), ('0702', 'Maison Ferrand'), ('0633', 'Lebrun Mobile'),
                 ('0512', 'Hôtel des Tilleuls'))


def dossier_de_la_page(v):
    """Dossier (code) dont parle une page de société : par le nom de la société dans le menu ou l'en-tête."""
    t = c.ns((v.get('tenant') or {}).get('sous', '') + ' ' + (v.get('tenant') or {}).get('nom', '') + ' ' + v.get('espace', '') + ' ' + v.get('entete', '')).upper()
    for k, d in DOSSIER_DE_SOC.items():
        if k in t:
            return d
    return None


def dsn_vues(V):
    """(dossier, montant, état, page) de chaque « DSN de novembre » montrée avec un montant."""
    out = []
    for p, v in V.items():
        t = c.ns(v.get('ecran', ''))
        for m in re.finditer(r'DSN de novembre(?: et cotisations sociales)?\s+(.{0,90}?)\s(\d{1,3}(?: \d{3})*) €', t):
            avant = t[max(0, m.start() - 60):m.start()]
            dossier = None
            pos = -1
            for code, nom in NOMS_DOSSIERS:
                for x in (code, nom):
                    k = avant.rfind(x)
                    if k > pos:
                        pos, dossier = k, code
            if dossier is None:
                dossier = dossier_de_la_page(v)
            out.append((dossier, m.group(2), c.ns(m.group(1)).strip(), p))
    return out


def main():
    S = societes()
    E = etablissements(S)
    P = personnes(S, E)
    D = dossiers(S)
    series_donnees_fixes()
    cl, fo = tiers()
    suivies = [x['page'] for x in c.pages_suivies()['suivies']]
    V = c.vues(COMMIT, suivies, quiet=True)
    obs = documents_des_pages(V)
    lignes_etude_u()
    consensus(obs)
    PR = produits(V)
    # DSN de novembre par dossier : valeurs vues
    par_dossier = collections.defaultdict(lambda: collections.defaultdict(set))
    for dos, val, etat, p in dsn_vues(V):
        if dos:
            par_dossier[dos][val].add(p)
    for dos, vals in par_dossier.items():
        if len(vals) > 1 and dos in D:
            o = sorted(vals.items(), key=lambda x: -len(x[1]))
            idc = conflit('Montant de la DSN de novembre du dossier %s' % dos,
                          [{'ou': ', '.join(sorted(ps)[:4]) + (' (+%d)' % (len(ps) - 4) if len(ps) > 4 else ''), 'valeur': '%s €' % v} for v, ps in o],
                          'aucune source ne donne ce montant (%s ne donne que l’état) : à fixer par l’éditeur dans les données fixes, puis aligner toutes les pages' % src_df(df(r'^- Dossiers 0641 et 0655 : leur paie')[0]),
                          ['pages', src_df(df(r'^- Dossiers 0641 et 0655 : leur paie')[0])])
            D[dos].setdefault('conflits', []).append(idc)
            D[dos]['dsn_montants_vus'] = {v: len(ps) for v, ps in o}
        elif len(vals) == 1 and dos in D:
            D[dos]['dsn_montant_pages'] = next(iter(vals))
    # Gustavia : date de fermeture
    gus = collections.defaultdict(set)
    for p, v in V.items():
        t = c.ns(v.get('ecran', ''))
        for m in re.finditer(r'Gustavia[^.]{0,120}?ferm[ée]+[^.]{0,40}?(\d{2}/\d{2}/\d{4})', t):
            gus[m.group(1)].add(p)
    if gus and set(gus) != {E['GUS']['ferme_le']}:
        conflit('Date de fermeture de Gustavia · Hôtel (GUS)', [{'ou': 'm01.js (instant(40))', 'valeur': E['GUS']['ferme_le']}] +
                [{'ou': ', '.join(sorted(ps)[:3]), 'valeur': d} for d, ps in sorted(gus.items())],
                'm01.js est la base arrêtée et les données fixes n’en disent rien : %s partout' % E['GUS']['ferme_le'], ['m01.js'])
    # avatar du sélecteur du menu : un même sélecteur montré avec deux avatars, sans règle ni donnée fixe qui tranche
    sel = collections.defaultdict(lambda: collections.defaultdict(set))
    for p, v in V.items():
        tn = v.get('tenant') or {}
        if v.get('sp') in ('soc', 'etab', 'cab') and tn.get('nom') and tn.get('tav'):
            sel[tn['nom']][tn['tav']].add(p)
    SEL = {nom: {'avatars': {a: len(ps) for a, ps in sorted(avs.items(), key=lambda kv: -len(kv[1]))}} for nom, avs in sorted(sel.items())}
    doubles = [(nom, sorted(avs.items(), key=lambda kv: -len(kv[1]))) for nom, avs in sorted(sel.items()) if len(avs) > 1]
    if doubles:
        montre = []
        for nom, o in doubles:
            for a, ps in o:
                montre.append({'ou': '%s : %s' % (nom, ', '.join(sorted(ps)[:3]) + (' (+%d pages)' % (len(ps) - 3) if len(ps) > 3 else '')), 'valeur': '« %s » (%d pages)' % (a, len(ps))})
        idc = conflit('Avatar du sélecteur de ' + ' et de '.join('%s (%s)' % (nom, '/'.join(a for a, _ in o)) for nom, o in doubles), montre,
                      'aucune règle ni donnée fixe ne dit les lettres de l’avatar d’un sélecteur ; garder pour chacun celles que montrent le plus de pages (%s), '
                      'ou fixer une règle pour tous les sélecteurs (initiales des mots, comme « AM », « VH », « LL », ou deux premières lettres, comme « MO », « TR »)'
                      % ', '.join('%s « %s »' % (nom, o[0][0]) for nom, o in doubles), ['pages'])
        for nom, o in doubles:
            SEL[nom]['conflit'] = idc
    # règle des lettres de l'avatar (données fixes, ligne ajoutée par l'étude U) : lettres de chaque société et de chaque établissement
    AV = None
    nav = ligne_u(r'^- Lettres de l’avatar du sélecteur')
    if nav:
        l = DF[nav - 1]
        i_soc = l.index('Dans l’espace d’une société ou d’un cabinet')
        i_et = l.index('Dans le panneau d’un établissement')
        i_fin = l.index('L’espace de l’éditeur')

        def paires(seg):
            seg = seg.split(' : ', 1)[1] if ' : ' in seg else seg
            out = {}
            for m in re.finditer(r'([^«»]+?)\s*«\s*([A-Z]{2})\s*»', seg):
                noms = re.sub(r'^[\s,;.:]+', '', m.group(1))
                noms = re.sub(r'^les deux premières lettres[^:]*:\s*', '', noms)
                for nom in re.split(r', | et ', noms):
                    nom = nom.strip(' ,;.')
                    if nom:
                        out[nom] = m.group(2)
            return out
        AV = {'source': src_df(nav), 'societes': paires(l[i_soc:i_et]), 'etablissements': paires(l[i_et:i_fin]),
              'regle_societe': 'deux premières lettres de la raison sociale sans sa forme, en capitales',
              'regle_etablissement': 'deux premières lettres du code de l’établissement'}
    # documents de 2026 d'un établissement de SAS Mobile Express, validée le 08/01/2027
    n111 = df(r'^- SAS Mobile Express : créée le')[0]
    avant = sorted(num for num in set(DOCS) | set(obs) if re.match(r'[A-Z]+-(RRN|VGO|LOR|LYP|NCO|SDE|CAY|AJA|PAR|MTR|VIN)-2026-', num))
    if avant:
        lignes = sorted({s for num in avant for s in DOCS.get(num, {}).get('sources', []) if 'donnees-fixes' in s})
        montre = [{'ou': src_df(n111) + ' et m01.js l. 70', 'valeur': 'SAS Mobile Express validée le 08/01/2027 ; ses établissements d’exemple (l. 21 à 29) n’ont rien pu émettre avant'}]
        for num in avant:
            ps = sorted({o['page'] for o in obs.get(num, [])})
            montre.append({'ou': ', '.join(DOCS.get(num, {}).get('sources', [])[:2] + ps[:3]) + (' (+%d pages)' % (len(ps) - 3) if len(ps) > 3 else ''),
                           'valeur': '%s%s' % (num, (' du %s' % DOCS[num]['date']) if DOCS.get(num, {}).get('date') else '')})
        conflit('Documents de 2026 de SAS Mobile Express (Rennes · Rénovation)', montre,
                'aucune opération commerciale réelle avant la validation de la société (CLAUDE.md, rappels ; societe-et-etablissements.md) : '
                'dater ces documents en 2027, après la validation du 08/01/2027 (%s ; premières ventes des établissements de la base le 20/03/2027, %s), dans les données fixes (%s) puis dans les pages'
                % (src_df(n111), src_df(df(r'^- Premières ventes de SAS Mobile Express')[0]), ', '.join(lignes) or 'l. 126'), ['donnees-fixes', 'm01.js', 'pages'])
    # noms m01 et noms affichés
    ecarts =[(k, s['raison_m01'], s['nom']) for k, s in S.items() if s.get('raison_m01') and c.ns(s['raison_m01']).upper() != re.sub(r'^(SAS|SARL|EI) ', '', s['nom']).upper()]
    if ecarts:
        conflit('Graphie des raisons sociales', [{'ou': 'm01.js l. 51-88 (répertoire, capitales sans accent)', 'valeur': '; '.join('%s « %s »' % (k, a) for k, a, b in ecarts)},
                                                 {'ou': 'données fixes et R13.4', 'valeur': '; '.join('%s « %s »' % (k, b) for k, a, b in ecarts)}],
                'les écrans écrivent le nom affiché (données fixes) ; la graphie du répertoire ne paraît que là où le répertoire est montré (inscription, vérification)', ['m01.js', 'donnees-fixes'])
    reg = {'commit': COMMIT or 'dossier de travail', 'genere_le': datetime.date.today().isoformat(), 'jour_des_images': '03/12/2027',
           'societes': S, 'etablissements': E, 'personnes': P, 'dossiers': D, 'clients': cl, 'fournisseurs': fo, 'produits': PR,
           'documents': DOCS, 'series': SERIES, 'numeros_interdits': INTERDITS, 'selecteurs': SEL, 'avatars': AV, 'etats': etats_et_couleurs(),
           'conflits_regles': REGLES, 'jours_illustratifs': jours_illustratifs(),
           'observations_pages': {k: len(v) for k, v in obs.items()}}
    c.ecrire_json(os.path.join(c.ICI, 'registre.json'), reg)
    ecrire_conflits()
    print(json.dumps({k: len(v) for k, v in reg.items() if isinstance(v, dict)}, ensure_ascii=False), 'conflits :', len(CONFLITS))


# Jours illustratifs (lignes des données fixes ajoutées par l'étude U) : pour chaque écran nommé par la ligne, le jour de l'état
# qu'il montre. Chaque clé doit être écrite dans la ligne, et le jour aussi : sinon la ligne n'est pas prise.
JOURS_U = [
    (r'^- Retenues échues de Rennes', '16/05/2028', [
        'N8.4-chantier-retenue-echue', 'N8.4-chantier-solde', 'N8.4-chantier-noter-une-opposition-apres-l-echeance', 'N8.6-retenues-a-encaisser',
        'N8.6-retenues-a-encaisser-lecture-seule', 'N8.6-retenues-a-encaisser-echues', 'N8.6-encaisser-la-retenue', 'N8.6-encaisser-la-retenue-consignataire',
        'E8.4-fiche-facture-retenue-echue']),
    (r'^- Exercice 2027 déposé', '12/05/2028', ['N17.10-impots-et-taxes-depot-note']),
    (r'^- Exercice 2027 déposé', '20/07/2028', ['images-module-17-E17.1-declarations-liasse-deposee-et-comptes-au-greffe']),
    (r'^- Exercice 2027 déposé', '04/05/2028', ['N17.3-remettre-au-client']),
    (r'^- Exercice 2027 déposé', '29/04/2028', ['R17.3-declaration-2035-deposee-et-notee']),
    (r'^- États illustratifs d’après le 03/12/2027', '15/02/2028', ['EM24.5-email-mise-en-demeure-resolution']),
    (r'^- États illustratifs d’après le 03/12/2027', '06/12/2027', ['V3-verification-valide', 'VS1-verification-administrateur-valide', 'E24.1-verification-validee-abonnement-']),
    (r'^- États illustratifs d’après le 03/12/2027', '10/12/2027', ['EM25.7-email-']),
    (r'^- États illustratifs d’après le 03/12/2027', '15/12/2027', ['EM25.9-email-la-suspension-est-levee']),
    (r'^- États illustratifs d’après le 03/12/2027', '31/01/2028', ['N21.2-noter-une-demande-reception-le-31-janvier-2028']),
    (r'^- Paiement en ligne avec Stripe', '06/12/2027', ['N23.10-banque-versement-du-compte-de-la-societe']),
    (r'^- États illustratifs du lot W13', '06/12/2027', ['N24.11-societe-invitee-par-son-cabinet']),
    (r'^- États illustratifs du lot W19', '10/01/2028', ['N7.15-declaration-oss-prete']),
    (r'^- États illustratifs du lot W19', '24/01/2028', ['N7.15-declaration-oss-noter-le-depot', 'N7.15-declaration-oss-deposee']),
    (r'^- États illustratifs du lot W19', '25/01/2028', ['N7.15-declaration-oss-noter-le-paiement']),
    (r'^- États illustratifs du lot W19', '03/02/2028', ['N7.15-declaration-oss-en-retard']),
    (r'^- Déclarations de novembre 2027', '31/12/2027', ['R17.1-tva-', 'E17.1-declarations-', 'R18.2-paie-et-dsn-dsn-deposee', 'R18.2-paie-et-dsn-dsn-rejetee',
                                                         'images-module-18-E18.1-paie-dsn-deposee-et-historique']),
]
# VS3 montre l'état d'après la transmission du 09/12/2027 (l. 84, déjà citée par l'exception X01).
JOURS_AVANT_U = [(r'^- T3-transmission-acceptee et VS3-verification-propriete-transmise', '09/12/2027', ['VS3-verification-propriete-transmise'])]


def jours_illustratifs():
    """[{motif de page, jour, source}] : écrans qui montrent un état d'un autre jour que le 03/12/2027 (lignes des données fixes)."""
    out = []
    for motif, jour, pages in JOURS_U + JOURS_AVANT_U:
        n = ligne_u(motif) if motif not in [m for m, _, _ in JOURS_AVANT_U] else df(motif)[0]
        if not n:
            continue
        l = DF[n - 1]
        if jour not in l and not (motif.startswith('^- Déclarations de novembre') and 'jour de leur dernier fait' in l):
            continue
        for pg in pages:
            cle = pg.rstrip('-').replace('images-module-17-', '').replace('images-module-18-', '')
            if cle.split('-')[0] not in l:
                raise SystemExit('ligne %d des données fixes : %s absent' % (n, pg))
            out.append({'page': re.escape(pg) + ('' if pg.endswith('-') else r'(\.html$|$)'), 'jour': jour, 'source': src_df(n)})
    return out


F_ETATS = os.path.join(os.path.dirname(c.ICI), 'etude-u', 'etats-et-couleurs.md')


def etats_et_couleurs():
    """Tableau des états de l'étude U (etude-u/etats-et-couleurs.md, QM94, données fixes l. 160) : mot → couleur unique, et nouveau
    mot dans les parties où le sens diffère. None si le tableau n'existe pas."""
    if not os.path.exists(F_ETATS):
        return None
    out = {'source': 'etude-u/etats-et-couleurs.md (QM94)', 'mots': {}}
    n = ligne_u(r'^- États et couleurs \(QM94')
    if n:
        out['source'] += ' ; ' + src_df(n)
    for l in open(F_ETATS, encoding='utf-8'):
        cs = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(cs) < 6 or cs[0] in ('Mot', '---') or not l.startswith('|'):
            continue
        e = {'couleur': cs[2], 'sens': cs[1]}
        if cs[4] != '—':
            m = re.match(r'«\s*([^»]+?)\s*»', cs[4])
            mp = re.search(r'\(parties? ([\d, et]+)\)', cs[4])
            if m and mp:
                e['nouveau'] = m.group(1)
                e['parties_nouveau'] = re.findall(r'\d+', mp.group(1))
        out['mots'][cs[0]] = e
    return out


def ecrire_conflits():
    L = ['# Conflits du registre', '',
         'Écrit par `registre.py` (commit `%s`). Chaque désaccord entre les données fixes et `m01.js`, ou entre pages sans source pour trancher : ce qui est montré où, et une proposition. Rien n’est tranché dans les pages ; les données fixes priment sur `m01.js` (la ligne est citée).' % (COMMIT or 'dossier de travail'), '']
    for x in CONFLITS:
        L += ['## %s · %s' % (x['id'], x['sujet']), '']
        for m in x['montre']:
            L.append('- %s%s' % (m['ou'], (' : %s' % m['valeur']) if 'valeur' in m else ''))
        L += ['', 'Proposition : %s.' % x['proposition'].rstrip('.'), '']
    if not CONFLITS:
        L += ['Aucun conflit ouvert.', '']
    if REGLES:
        L += ['# Réglés par les données fixes', '', 'Chaque désaccord ci-dessous est tranché par la ligne citée (lignes ajoutées par l’étude U) ; il ne compte plus comme conflit.', '']
        for x in REGLES:
            mo = ' ; '.join('%s%s' % (m.get('ou', ''), (' : %s' % m['valeur']) if 'valeur' in m else '') for m in x['montre'])[:600]
            L.append('- %s · %s : %s.%s' % (x['id'], x['sujet'], x['regle'], (' Montré : %s.' % mo) if mo else ''))
        L.append('')
    with open(os.path.join(c.ICI, 'conflits.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
