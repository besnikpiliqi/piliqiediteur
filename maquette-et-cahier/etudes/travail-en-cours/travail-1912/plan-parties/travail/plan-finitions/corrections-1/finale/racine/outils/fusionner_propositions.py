"""Fusionne les propositions des agents des parties dans les données communes du plan, que seul Claude écrit
(CONSIGNES.md, « Noms partagés », « Tables proposées », « Index demandés »).

Entrées, pour chaque partie <espace>/<nom> de sortie/ (toutes, ou celles données en argument) :
- <nom>.noms.tsv : noms partagés, en-tête « # nom\tsorte\tsignature\tpartie\tlot\tetat\tsource », 7 colonnes, lot
  obligatoire ;
- <nom>.tables-proposees.json : [{"table", "partie_proprietaire", "niveau", "regle", "extrait", "colonnes", "raison",
  "colonne_seule"?}, ...] ;
- le texte de la partie et de ses annexes, pour les index et unicités demandés aux tables d'autres parties :
  « `nom ON table (colonnes) …` » n'importe où, et les colonnes « Index » des tableaux « Tables d'autres parties ».
Et donnees/noms-partages.tsv, tables-par-partie.tsv, parties.json, tables-proposees.tsv, index-demandes.tsv.

Contrôles :
- noms : un nom a un seul propriétaire, une seule sorte, un seul lot et une seule signature, que le propriétaire
  l'ait fixée ou non (deux signatures différentes sont un conflit) ; forme de chaque .noms.tsv et du registre
  (en-tête, 7 colonnes, lot, paramètres en tête de signature, « nom à confirmer ») ; noms voisins (avis) ;
- tables : une table proposée par une partie qui n'en est pas propriétaire est refusée (gardée « demandée » à son
  propriétaire) ; une table du découpage n'est jamais reproposée ; une table a un seul niveau et un seul propriétaire ;
  une clé vers une table inconnue est un conflit ; un niveau qui ne va pas avec l'espace de la partie est un avis ;
- index : chaque index ou unicité demandé est comparé à la fiche de la partie propriétaire (mêmes colonnes, citées
  pareil) : conforme, absent de la fiche, différent, ou propriétaire pas encore écrit.

Sorties, avec --ecrire (dans donnees/ et decoupage/, seulement quand la fusion ne dit plus aucun conflit ; une copie
d'avant de chaque fichier changé, numérotée, dans retires/fusion/ pour le plan, ou dans <racine>/retires-fusion/ pour
une racine d'essai) ou --ecrire-dans DIR (dans DIR seulement, pour un essai, même avec des conflits, chaque nom ou
table en conflit y étant marqué « conflit » ; ni le découpage ni les clés n'y sont touchés) ; sans l'une ou l'autre,
rien n'est écrit :
- noms-partages.tsv (registre des noms), tables-proposees.tsv (registre des tables proposées, une ligne par table),
  index-demandes.tsv (registre des index demandés), colonnes-demandees.tsv ;
- avec --ecrire seulement : decoupage/autres.json « tables_proposees », la liste « tables » du propriétaire, et
  donnees/cles-des-parties.tsv, pour chaque table proposée par son propriétaire sans conflit.

Usage : python3 -I fusionner_propositions.py [--racine DIR] [--ecrire | --ecrire-dans DIR] [<espace>/<nom> ...]
Sort en 1 s'il y a un conflit (avec --ecrire, rien n'est alors écrit).
"""
import glob
import json
import os
import re
import shutil
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_commun as pc  # noqa: E402

ARGV = sys.argv[1:]
P = pc.racine(ARGV)
RETIRES = '/tmp/claude-0/s/776445562285/scratchpad/retires'
ECRIRE = '--ecrire' in ARGV
ECRIRE_DANS = os.path.abspath(pc.option(ARGV, '--ecrire-dans')) if pc.option(ARGV, '--ecrire-dans') else None
if ECRIRE and ECRIRE_DANS:
    sys.exit('--ecrire et --ecrire-dans ensemble : choisir l’un')
CIBLES = pc.arguments_libres(ARGV, {'--racine', '--ecrire-dans'})

conflits, formes, avis, actions = [], [], [], []
parties = json.load(open(f'{P}/donnees/parties.json', encoding='utf-8'))['parties']
decoupage = {r['table']: (pc.partie_de_la_table(r['partie']), r.get('niveau', ''))
             for r in pc.lire_tsv(f'{P}/donnees/tables-par-partie.tsv')}


def parties_lues():
    out = []
    for f in sorted(glob.glob(f'{P}/sortie/*/*.md')):
        base = os.path.basename(f)[:-3]
        if '.' in base:
            continue
        out.append(os.path.relpath(f, f'{P}/sortie')[:-3])
    for f in sorted(glob.glob(f'{P}/sortie/*/*.noms.tsv') + glob.glob(f'{P}/sortie/*/*.tables-proposees.json')):
        pid = re.sub(r'\.(noms\.tsv|tables-proposees\.json)$', '', os.path.relpath(f, f'{P}/sortie'))
        if pid not in out:
            out.append(pid)
    if CIBLES:
        for c in CIBLES:
            if c not in out:
                conflits.append(f'{c} : partie demandée en argument, absente de sortie/')
        return [p for p in out if p in CIBLES]
    return out


PARTIES = parties_lues()


def norm(s):
    return re.sub(r'\s+', ' ', s.strip())


def a_confirmer(sig):
    return 'à confirmer' in sig


def source_nommee(partie, source):
    """Vrai si la colonne des sources nomme la partie par son identifiant entier, jamais par une sous-chaîne :
    « etablissement/factures » n'est pas nommée par « etablissement/factures-d-achat », ni « etablissement/caisse »
    par « etablissement/caisse-securisee » ; « societe/charges (renvoi) » ou « … ; societe/charges » la nomment."""
    return re.search(rf'(?<![\w/-]){re.escape(partie)}(?![\w/-])', source) is not None


# ---------------------------------------------------------------- 1. noms partagés
REG = f'{P}/donnees/noms-partages.tsv'
registre, ordre = {}, []
entete_reg = None
for l in open(REG, encoding='utf-8'):
    l = l.rstrip('\n')
    if l.startswith('#'):
        entete_reg = l
        continue
    if not l.strip():
        continue
    x = l.split('\t')
    if len(x) != 7:
        formes.append(f'registre : {x[0]} : {len(x)} colonnes au lieu de 7')
    x = (x + [''] * 7)[:7]
    registre[x[0]] = x
    ordre.append(x[0])
if entete_reg != pc.ENTETE_NOMS:
    formes.append(f'registre : en-tête « {entete_reg} » au lieu de « {pc.ENTETE_NOMS} »')
for nom, x in registre.items():
    if not x[4].strip():
        formes.append(f'registre : {nom} sans lot')
    if a_confirmer(x[2]):
        formes.append(f'registre : {nom} : signature « nom à confirmer »')
    elif x[1] in pc.SORTES_A_PARAMETRES and not x[2].lstrip().startswith('('):
        formes.append(f'registre : {nom} ({x[1]}) : signature sans ses paramètres « (…) » en tête : « {x[2][:70]} »')

entrees = {}  # nom -> [(demandeur, x)]
for pid in PARTIES:
    esp, nom_p = pid.split('/', 1)
    f = f'{P}/sortie/{esp}/{nom_p}.noms.tsv'
    if not os.path.exists(f):
        continue
    brut = [l.rstrip('\n') for l in open(f, encoding='utf-8') if l.strip()]
    if not brut or brut[0] != pc.ENTETE_NOMS:
        formes.append(f'{pid} : en-tête du .noms.tsv « {(brut[0] if brut else "").replace(chr(9), " | ")[:70]} » au lieu '
                      f'de « {pc.ENTETE_NOMS.replace(chr(9), " | ")} »')
    for l in brut:
        if l.startswith('#') or l.lower().startswith('nom\t'):
            continue
        x = l.split('\t')
        if len(x) != 7:
            formes.append(f'{pid} : {x[0]} : {len(x)} colonnes au lieu de 7')
        x = (x + [''] * 7)[:7]
        nom, sorte, sig, prop, lot, etat, src = x
        if prop not in parties:
            conflits.append(f'{pid} : {nom} : partie propriétaire inconnue « {prop} »')
            continue
        if not lot.strip():
            formes.append(f'{pid} : {nom} sans lot : refusé au registre')
        if a_confirmer(sig):
            formes.append(f'{pid} : {nom} : signature « nom à confirmer »')
        elif sorte in pc.SORTES_A_PARAMETRES and not sig.lstrip().startswith('('):
            formes.append(f'{pid} : {nom} ({sorte}) : signature sans ses paramètres « (…) » en tête')
        if etat not in ('fixé', 'demandé'):
            formes.append(f'{pid} : {nom} : état « {etat} » (fixé ou demandé)')
        if etat == 'fixé' and pid != prop:
            formes.append(f'{pid} : {nom} « fixé » par une partie qui n’en est pas propriétaire ({prop})')
        entrees.setdefault(nom, []).append((pid, x))

noms_en_conflit = set()
for nom, es in sorted(entrees.items()):
    r = registre.get(nom)
    toutes = [(d, x) for d, x in es] + ([('registre', r)] if r else [])
    props = sorted({x[3] for _, x in toutes})
    if len(props) > 1:
        conflits.append(f'{nom} : {len(props)} propriétaires : ' + ' ; '.join(f'{d} → {x[3]}' for d, x in toutes))
        noms_en_conflit.add(nom)
    sortes = sorted({x[1].strip() for _, x in toutes if x[1].strip()})
    if len(sortes) > 1:
        conflits.append(f'{nom} : {len(sortes)} sortes : ' + ' ; '.join(f'{d} « {x[1]} »' for d, x in toutes))
        noms_en_conflit.add(nom)
    lots = sorted({x[4].strip() for _, x in toutes if x[4].strip()})
    if len(lots) > 1:
        conflits.append(f'{nom} : {len(lots)} lots : ' + ' ; '.join(f'{d} {x[4] or "—"}' for d, x in toutes))
        noms_en_conflit.add(nom)
    prop = props[0] if len(props) == 1 else None
    fixe = [(d, x) for d, x in es if d == x[3] and x[5] == 'fixé']
    if r and r[5] == 'fixé':
        fixe.append(('registre', r))
    if fixe:
        ref = norm(fixe[0][1][2])
        fixees = {norm(x[2]) for _, x in fixe}
        if len(fixees) > 1:
            reg_sig = norm(r[2]) if r and r[5] == 'fixé' else None
            prop_sig = next((norm(x[2]) for d, x in fixe if d != 'registre'), None)
            conflits.append(f'{nom} : signature fixée au registre différente de celle du propriétaire : registre '
                            f'« {(reg_sig or "—")[:90]} », {prop or "propriétaire"} « {(prop_sig or "—")[:90]} » '
                            '(la partie reprend celle du registre, ou Claude corrige le registre à la main)')
            noms_en_conflit.add(nom)
        autres = [(d, x) for d, x in toutes if norm(x[2]) != ref and (d, x) not in fixe]
        for d, x in autres:
            conflits.append(f'{nom} : {d} l’appelle avec « {x[2][:90]} », fixé « {ref[:90]} » par {fixe[0][0]}')
        if autres:
            noms_en_conflit.add(nom)
    else:
        sigs = {}
        for d, x in toutes:
            sigs.setdefault(norm(x[2]), []).append(d)
        if len(sigs) > 1:
            params = {re.match(r'\(([^)]*)\)', s).group(1) if re.match(r'\(([^)]*)\)', s) else '—' for s in sigs}
            quoi = 'paramètres différents' if len(params) > 1 else 'mêmes paramètres, textes différents'
            conflits.append(f'{nom} : {len(sigs)} signatures différentes ({quoi}), sans signature fixée par '
                            f'{prop or "son propriétaire"} : ' + ' ; '.join(f'{", ".join(ds)} « {s[:80]} »'
                                                                            for s, ds in sigs.items()))
            noms_en_conflit.add(nom)

# noms voisins (deux noms pour une même chose)
par_forme = {}
for nom in set(entrees) | set(registre):
    par_forme.setdefault(pc.nom_normalise(nom), set()).add(nom)
for forme, ns in sorted(par_forme.items()):
    if len(ns) > 1:
        detail = []
        for n in sorted(ns):
            qui = sorted({d for d, _ in entrees.get(n, [])}) + (['registre'] if n in registre else [])
            pr = (entrees.get(n) or [(None, registre.get(n))])[0][1][3]
            detail.append(f'{n} (à {pr} ; {", ".join(qui)})')
        avis.append(f'noms voisins « {forme} » : {" ; ".join(detail)} : un seul nom pour une même chose, ou la '
                    'différence dite en section 9')

# registre mis à jour
for nom, es in entrees.items():
    for d, x in es:
        nom_, sorte, sig, prop, lot, etat, src = x
        if not lot.strip():
            continue
        if nom not in registre:
            y = list(x)
            y[5] = 'conflit' if nom in noms_en_conflit else ('fixé' if etat == 'fixé' and d == prop else 'demandé')
            # la partie qui déclare le nom est sa source dès l'ajout : une seule passe écrit le registre entier
            y[6] = src if source_nommee(d, src) else (src + ' ; ' if src else '') + d
            registre[nom] = y
            ordre.append(nom)
            actions.append(f'nom ajouté : {nom} · {sorte} · {prop} · {lot} · {y[5]} (de {d})')
            continue
        r = registre[nom]
        if nom in noms_en_conflit:
            if r[5] != 'conflit':
                r[5] = 'conflit'
                actions.append(f'nom mis en conflit : {nom}')
            continue
        if d == prop and etat == 'fixé' and (norm(r[2]) != norm(sig) or r[5] != 'fixé' or r[4] != lot):
            r[2], r[5], r[4] = sig, 'fixé', lot
            actions.append(f'nom fixé par sa partie : {nom} · {lot} · {sig[:70]}')
        if not r[4].strip():
            r[4] = lot
            actions.append(f'lot donné : {nom} · {lot} (de {d})')
        if not source_nommee(d, r[6]):
            r[6] = (r[6] + ' ; ' if r[6] else '') + d
            actions.append(f'source ajoutée : {nom} ← {d}')

# ---------------------------------------------------------------- 2. tables proposées et colonnes demandées
REG_T = f'{P}/donnees/tables-proposees.tsv'
reg_tables = {x[0]: list(x) for x in pc.lire_registre(REG_T, 8)}
connues = set(decoupage) | set(reg_tables)
propositions = {}
extraits = {}
colonnes = []
for pid in PARTIES:
    esp, nom_p = pid.split('/', 1)
    f = f'{P}/sortie/{esp}/{nom_p}.tables-proposees.json'
    if not os.path.exists(f):
        continue
    try:
        liste = json.load(open(f, encoding='utf-8'))
    except ValueError as e:
        conflits.append(f'{pid} : .tables-proposees.json illisible ({e})')
        continue
    for e in liste:
        t = e.get('table', '')
        regle, extrait = e.get('regle', ''), e.get('extrait', '')
        try:
            fich, n = regle.rsplit(':', 1)
            ligne = (pc.lignes_au_commit(None, fich) or [])[int(n) - 1]
        except (ValueError, IndexError):
            conflits.append(f'{pid} : {t} : règle introuvable « {regle} »')
            ligne = None
        if ligne is not None and extrait not in ligne:
            conflits.append(f'{pid} : {t} : extrait absent de {regle} (« {extrait[:60]} »)')
        if e.get('colonne_seule'):
            if t not in decoupage and t not in reg_tables:
                conflits.append(f'{pid} : colonne demandée à une table inconnue « {t} »')
                continue
            prop_t = decoupage[t][0] if t in decoupage else reg_tables[t][2]
            if e.get('partie_proprietaire') and e['partie_proprietaire'] != prop_t:
                conflits.append(f'{pid} : colonne de {t} demandée à {e["partie_proprietaire"]}, table de {prop_t}')
            colonnes.append([t, prop_t, e.get('colonnes', ''), pid, regle, e.get('raison', '')])
            actions.append(f'colonne demandée : {t} · {e.get("colonnes", "")[:60]} à {prop_t} (de {pid})')
            continue
        propositions.setdefault(t, []).append((pid, e))

for t, ps in sorted(propositions.items()):
    niveaux = sorted({e.get('niveau', '') for _, e in ps})
    props = sorted({e.get('partie_proprietaire', '') for _, e in ps})
    if t in decoupage:
        pd, nd = decoupage[t]
        for d, e in ps:
            if d != pd:
                conflits.append(f'{d} : {t} est au découpage, à {pd} : une partie qui n’en est pas propriétaire ne la '
                                'propose pas (colonne ou index à demander)')
            else:
                avis.append(f'{d} : {t} proposée alors qu’elle est déjà au découpage')
            if e.get('niveau', '') and e.get('niveau', '') != nd:
                conflits.append(f'{d} : {t} proposée au niveau « {e.get("niveau", "")} », au découpage « {nd} »')
        continue
    if len(niveaux) > 1:
        conflits.append(f'{t} : {len(niveaux)} niveaux proposés : '
                        + ' ; '.join(f'{d} « {e.get("niveau", "")} »' for d, e in ps))
    if len(props) > 1:
        conflits.append(f'{t} : {len(props)} propriétaires proposés : '
                        + ' ; '.join(f'{d} → {e.get("partie_proprietaire", "")}' for d, e in ps))
    for p in props:
        if p not in parties:
            conflits.append(f'{t} : partie propriétaire inconnue « {p} »')
    par_prop = [(d, e) for d, e in ps if d == e.get('partie_proprietaire')]
    hors = [(d, e) for d, e in ps if d != e.get('partie_proprietaire')]
    for d, e in hors:
        conflits.append(f'{d} : {t} refusée, proposée par une partie qui n’en est pas propriétaire '
                        f'({e.get("partie_proprietaire", "")}) : gardée « demandée » à sa partie')
    for d, e in ps:
        pr, nv = e.get('partie_proprietaire', ''), e.get('niveau', '')
        if (pr.startswith('etablissement/') and nv not in ('Établissement',)) or \
           (pr.startswith('cabinet/') and not (nv.startswith('Cabinet') or nv.startswith('Lien'))) or \
           (pr.startswith('societe/') and nv not in ('Société', 'Établissement', 'Lien (société cliente)')):
            avis.append(f'{d} : {t} au niveau « {nv} » pour une partie de l’espace {pr.split("/")[0]} ({pr}) : '
                        'niveau ou propriétaire à revoir')
        for cible in re.findall(r'\bvers ([a-z][a-z0-9_]*)\b', e.get('colonnes', '')):
            if cible not in decoupage and cible not in reg_tables and cible not in propositions:
                conflits.append(f'{d} : {t} : clé vers une table inconnue « {cible} »')
    ref = (par_prop or ps)[0]
    extraits[t] = ref[1].get('extrait', '')
    etat = 'conflit' if len(niveaux) > 1 or len(props) > 1 else ('proposée' if par_prop else 'demandée')
    ligne = [t, ref[1].get('niveau', ''), ref[1].get('partie_proprietaire', ''), etat,
             ', '.join(sorted({d for d, _ in par_prop})), ', '.join(sorted({d for d, _ in hors})),
             ref[1].get('regle', ''), ref[0]]
    if t in reg_tables:
        ancien = reg_tables[t]
        if ancien[1] != ligne[1] or ancien[2] != ligne[2]:
            conflits.append(f'{t} : au registre « {ancien[1]} » à {ancien[2]}, proposée « {ligne[1]} » à {ligne[2]}')
            ligne[3] = 'conflit'
        for k in (4, 5):
            vus = [x for x in (ancien[k] + ', ' + ligne[k]).split(', ') if x]
            ligne[k] = ', '.join(dict.fromkeys(vus))
    reg_tables[t] = ligne
    actions.append(f'table {etat} : {t} → {ligne[2]} ({ligne[1]}) ; par {ligne[4] or "—"} ; demandée par {ligne[5] or "—"}')

# ---------------------------------------------------------------- 3. index et unicités demandés
proprietaires = {t: v[0] for t, v in decoupage.items()}
for t, x in reg_tables.items():
    proprietaires.setdefault(t, x[2])
RE_ON = re.compile(r'`([a-z][a-z0-9_]*) ON ([a-z][a-z0-9_]*)\s*(?:USING \w+\s*)?(\([^`]*)`')
RE_UNICITE = re.compile(r'unicités?\s*((?:\([^()]*\)(?:\s*,\s*|\s+et\s+)?)+)')
RE_NOMME = re.compile(r'`([a-z][a-z0-9_]*)\s*(?:NULLS NOT DISTINCT\s*)?(\([^`]*\))`')
_fiches_cache = {}


def fiche_du_proprietaire(prop, table):
    """(écrit ?, {nom: colonnes}, [(nom, colonnes)] des unicités) de la fiche de table chez sa partie."""
    if prop not in _fiches_cache:
        fs = pc.fichiers_de_la_partie(P, prop)
        _fiches_cache[prop] = (bool(fs), '\n'.join(open(f, encoding='utf-8').read() for _, f in fs))
    ecrit, texte = _fiches_cache[prop]
    if not ecrit:
        return False, None, None
    fi = pc.fiches(texte, {table}).get(table)
    if not fi:
        return True, None, None
    t = '\n'.join(fi)
    return True, pc.index_de_fiche(t), pc.unicites_de_fiche(t)


demandes = []
for pid in PARTIES:
    for suf, f in pc.fichiers_de_la_partie(P, pid):
        texte = open(f, encoding='utf-8').read()
        ou = os.path.basename(f)
        for m in RE_ON.finditer(texte):
            nom_i, table, cols = m.group(1), m.group(2), pc.colonnes_normalisees(m.group(3))
            if proprietaires.get(table, pid) != pid:
                demandes.append((nom_i, table, cols, pid, f'{ou}:{pc.numero_de_ligne(texte, m.start())}', 'index'))
        for niv, titre, d, fin in pc.sections(texte):
            if "d'autres parties" not in titre and not re.match(r'(?i)tables lues$', titre):
                continue
            for k0, ent, rangs in pc.tableaux_markdown(texte[d:fin]):
                if 'Index' not in ent or 'Table' not in ent:
                    continue
                it, ix = ent.index('Table'), ent.index('Index')
                for r in rangs:
                    if len(r) <= max(it, ix):
                        continue
                    tables = [x for x in re.findall(r'`([a-z][a-z0-9_]*)`', re.sub(r'\([^()]*\)', '', r[it]))
                              if x in proprietaires and proprietaires[x] != pid]
                    if not tables:
                        continue
                    cell = r[ix]
                    lieu = f'{ou}, tableau « {titre} », ligne {", ".join(tables)}'
                    uns = []
                    for mu in RE_UNICITE.finditer(cell):
                        uns += [pc.colonnes_normalisees(g) for g in re.findall(r'\([^()]*\)', mu.group(1))]
                    if uns:
                        if len(uns) == len(tables):
                            paires = list(zip(tables, uns))
                        elif len(tables) == 1:
                            paires = [(tables[0], u) for u in uns]
                        else:
                            avis.append(f'{pid} : {lieu} : {len(uns)} unicité(s) pour {len(tables)} tables, à ranger '
                                        'une par table')
                            paires = []
                        for tb, u in paires:
                            demandes.append(('unicité', tb, u, pid, lieu, 'unicité'))
                    for mn in RE_NOMME.finditer(cell):
                        if ' ON ' in mn.group(0):
                            continue
                        tb = next((x for x in tables if mn.group(1).startswith(x)), tables[0] if len(tables) == 1 else None)
                        if tb:
                            demandes.append((mn.group(1), tb, pc.colonnes_normalisees(mn.group(2)), pid, lieu, 'index'))

REG_I = f'{P}/donnees/index-demandes.tsv'
reg_index = {}
for x in pc.lire_registre(REG_I, 7):
    reg_index[(x[0], x[1], x[3])] = list(x)
vus_index = set()
for nom_i, table, cols, dem, lieu, sorte in demandes:
    cle = (nom_i if sorte == 'index' else f'unicité ({cols})', table, dem)
    if cle in vus_index:
        continue
    vus_index.add(cle)
    prop = proprietaires.get(table, '')
    ecrit, idx, uns = fiche_du_proprietaire(prop, table)
    if not ecrit:
        etat = f'propriétaire pas encore écrit ({prop})'
        avis.append(f'{dem} : {cle[0]} sur {table} : {etat}')
    elif idx is None:
        if table in decoupage:
            etat = f'fiche de {table} absente chez {prop}'
            conflits.append(f'{dem} : {cle[0]} sur {table} : {etat}')
        else:
            etat = f'table proposée, sans fiche chez {prop} : l’index entre dans sa fiche'
            avis.append(f'{dem} : {cle[0]} sur {table} : {etat}')
    elif sorte == 'unicité':
        if any(c == cols for _, c in uns):
            etat = 'conforme'
        else:
            dites = '; '.join(f'{n} ({c})' for n, c in uns) or 'aucune unicité'
            etat = f'différent : la fiche de {prop} dit {dites}'
            conflits.append(f'{dem} : unicité ({cols}) de {table} ({lieu}) : {etat}')
    elif nom_i in idx:
        if not idx[nom_i] or idx[nom_i] == cols:
            etat = 'conforme'
        else:
            etat = f'différent : la fiche de {prop} dit {nom_i} ({idx[nom_i]})'
            conflits.append(f'{dem} : {nom_i} ({cols}) sur {table} ({lieu}) : {etat}')
    else:
        memes = [n for n, c in idx.items() if c == cols and re.search(r'_(idx|unique|uniq|cle|key)$', n)]
        etat = (f'absent de la fiche ; mêmes colonnes sous {", ".join(memes)}' if memes
                else 'absent de la fiche')
        conflits.append(f'{dem} : {nom_i} ({cols}) sur {table}, demandé à {prop} ({lieu}) : {etat}')
    reg_index[cle] = [cle[0], table, prop, dem, cols, etat, lieu]
    if etat != 'conforme':
        actions.append(f'index demandé : {cle[0]} sur {table} à {prop} (de {dem}) : {etat}')

# ---------------------------------------------------------------- sortie
for a in actions:
    print('ACTION\t' + a)
for c in formes:
    print('FORME\t' + c)
for c in avis:
    print('AVIS\t' + c)
for c in conflits:
    print('CONFLIT\t' + c)
print(f'{len(PARTIES)} partie(s) lue(s) ; {len(actions)} action(s), {len(formes)} défaut(s) de forme, {len(avis)} avis, '
      f'{len(conflits)} conflit(s)' + ('' if (ECRIRE or ECRIRE_DANS) else ' — rien écrit (sans --ecrire ni --ecrire-dans)'))


ECRITS = []


def ecrire_registres(dossier, garder):
    os.makedirs(dossier, exist_ok=True)
    fichiers = {
        'noms-partages.tsv': (pc.ENTETE_NOMS, [registre[n] for n in ordre]),
        'tables-proposees.tsv': (pc.ENTETE_TABLES_PROPOSEES, [reg_tables[t] for t in sorted(reg_tables)]),
        'index-demandes.tsv': (pc.ENTETE_INDEX_DEMANDES, [reg_index[k] for k in sorted(reg_index)]),
    }
    def poser(chemin, contenu):
        """Écrit le fichier seulement s'il change, après sa copie d'avant."""
        if os.path.exists(chemin) and open(chemin, encoding='utf-8').read() == contenu:
            return
        if garder and os.path.exists(chemin):
            garder(chemin)
        with open(chemin, 'w', encoding='utf-8') as out:
            out.write(contenu)
        ECRITS.append(os.path.relpath(chemin, P) if chemin.startswith(P) else chemin)
        print(f'ÉCRIT\t{ECRITS[-1]}')

    for nomf, (ent, lignes) in fichiers.items():
        poser(os.path.join(dossier, nomf), ent + '\n' + ''.join(
            '\t'.join(c.replace('\t', ' ').replace('\n', ' ') for c in x) + '\n' for x in lignes))
    if colonnes:
        chemin = os.path.join(dossier, 'colonnes-demandees.tsv')
        anciennes = []
        if os.path.exists(chemin):
            anciennes = [l.rstrip('\n').split('\t') for l in open(chemin, encoding='utf-8')
                         if l.strip() and not l.startswith('#')]
        contenu = '# table\tpartie_proprietaire\tcolonne\tdemandeur\tregle\traison\n'
        vues = set()
        for c in anciennes + colonnes:
            cle = tuple(c[:5])
            if cle in vues:
                continue
            vues.add(cle)
            contenu += '\t'.join(x.replace('\t', ' ').replace('\n', ' ') for x in c) + '\n'
        poser(chemin, contenu)


if ECRIRE_DANS:
    ecrire_registres(ECRIRE_DANS, None)
    print(f'registres écrits dans {ECRIRE_DANS} (découpage et clés non touchés)')
elif ECRIRE and conflits:
    print(f'rien écrit : {len(conflits)} conflit(s) à régler d’abord (--ecrire-dans DIR pour un registre d’essai)')
elif ECRIRE:
    GARDE = f'{RETIRES}/fusion' if os.path.realpath(P) == os.path.realpath(pc.PLAN) else f'{P}/retires-fusion'

    def garder(chemin):
        """Copie d'avant du fichier, sous son chemin relatif, numérotée ; aucune copie si la dernière est la même."""
        if not os.path.exists(chemin):
            return
        rel = os.path.relpath(os.path.realpath(chemin), os.path.realpath(P))
        base = os.path.join(GARDE, rel)
        os.makedirs(os.path.dirname(base), exist_ok=True)
        n = 1
        while os.path.exists(f'{base}.avant-fusion-{n}'):
            n += 1
        contenu = open(chemin, 'rb').read()
        if n > 1 and open(f'{base}.avant-fusion-{n - 1}', 'rb').read() == contenu:
            return
        shutil.copy2(chemin, f'{base}.avant-fusion-{n}')

    ecrire_registres(f'{P}/donnees', garder)
    a_poser = [x for x in reg_tables.values() if x[3] == 'proposée']
    if a_poser:
        DEC = {os.path.basename(f)[:-5]: f for f in glob.glob(f'{P}/decoupage/*.json')}
        bruts = {k: open(v, encoding='utf-8').read() for k, v in DEC.items()}
        decs = {k: json.loads(b) for k, b in bruts.items()}
        deja = {x['table'] for d in decs.values() for x in d.get('tables_proposees', [])}
        nouvelles = [x for x in a_poser if x[0] not in deja]
        if nouvelles:
            decs['autres'].setdefault('tables_proposees', [])
            for x in nouvelles:
                decs['autres']['tables_proposees'].append({'table': x[0], 'niveau': x[1], 'regle': x[6],
                                                           'raison': f'proposée par {x[4]} (fusion des propositions)',
                                                           'extrait': extraits.get(x[0], '')})
                migration = f'database/migrations/*_create_{x[0]}_table.php'
                for d in decs.values():
                    for p in d.get('parties', []):
                        if p['id'] == x[2]:
                            if x[0] not in p['tables']:
                                p['tables'].append(x[0])
                            if migration not in p.setdefault('paths', []):
                                p['paths'].append(migration)
            for k, v in DEC.items():
                neuf = json.dumps(decs[k], ensure_ascii=False, indent=1) + ('\n' if bruts[k].endswith('\n') else '')
                if neuf != bruts[k]:
                    garder(v)
                    open(v, 'w', encoding='utf-8').write(neuf)
                    ECRITS.append(os.path.relpath(v, P))
                    print(f'ÉCRIT\t{ECRITS[-1]}')
            CLES = f'{P}/donnees/cles-des-parties.tsv'
            garder(CLES)
            with open(CLES, 'a', encoding='utf-8') as out:
                for x in nouvelles:
                    for c in {'Établissement': ['etablissements', 'societes'], 'Société': ['societes']}.get(x[1], []):
                        out.write(f'{x[0]}\t{c}\t{x[2]}\tniveau {x[1]} (fusion des propositions)\n')
            ECRITS.append(os.path.relpath(CLES, P))
            print(f'ÉCRIT\t{ECRITS[-1]}')
            print(f'{len(nouvelles)} table(s) posée(s) au découpage : relancer outils/appliquer_decoupage.py')
    print(f'{len(ECRITS)} fichier(s) écrit(s)' + (' : ' + ', '.join(ECRITS) if ECRITS else ' : registres déjà à jour'))
sys.exit(1 if conflits else 0)
