"""Durcit outils/appliquer_decoupage.py (relecture adversariale) ; relançable : part de sauvegarde-avant-relecture."""
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
SAUVE = f'{P}/travail-correction/sauvegarde-avant-relecture/appliquer_decoupage.py'
s = open(SAUVE, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:80])
    s = s.replace(old, new)


# racine en argument
rep("P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'\n",
    "# racine du travail : la vraie par défaut, ou une copie donnée en argument (essais de travail-correction/essai_porte.py)\n"
    "P = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'\n")

# en-tête : clés lues
rep("""- « meres_titres » : lignes mères-titres dont une sous-puce peut aller dans une autre partie ; toute autre sous-puce
  séparée de sa mère est un problème, comme une mère de la liste qui n'a aucune sous-puce séparée ;""",
"""- « meres_titres » : lignes mères-titres seules (le texte, sans sa puce, finit par « : » ou n'est qu'un mot), dont une
  sous-puce peut aller dans une autre partie ; une mère de la liste qui porte une règle est un problème, comme une mère de
  la liste qui n'a aucune sous-puce séparée ;
- une sous-puce séparée de sa mère n'est acceptée que dans l'un de ces cas : (a) sa mère est une mère-titre seule ;
  (b) sa mère est dans un commun que sa partie nomme dans « communs » ; (c) elle est dans un commun X, sa mère dans un
  commun que nomme toute partie qui nomme X (au moins une) ; (d) la partie ou le commun qui la tient cite sa mère exacte
  dans sa clé « meres_en_renvoi » (renvoi écrit aussi dans « Points ouverts ») ; un renvoi qui ne sert à aucune
  sous-puce séparée est un problème ;""")

# communs proposés : garder meres_en_renvoi
rep("""        parties[cid] = {'id': cid, 'titre': c.get('sujet', ''), 'espace': 'commun', 'vient_de': c.get('vient_de', []),
                        'paths': c.get('paths', []), '_groupe': g, '_commun': True}""",
"""        parties[cid] = {'id': cid, 'titre': c.get('sujet', ''), 'espace': 'commun', 'vient_de': c.get('vient_de', []),
                        'paths': c.get('paths', []), 'meres_en_renvoi': c.get('meres_en_renvoi', []), '_groupe': g,
                        '_commun': True}""")

# contrôle des sous-puces
rep("""_partie = {r[0]: r[1] for r in sortie_r}
for m in sorted(meres_titres):
    if m not in _partie:
        pb(f'mère-titre inconnue : {m}')
meres_servies = set()
for i, pid in _partie.items():
    fichier, n = i.rsplit(':', 1)
    src = _lignes_fichier(fichier)
    n = int(n)
    if n > len(src):
        pb(f'ligne {i} absente du fichier actuel')
        continue
    ligne = src[n - 1]
    ind = len(ligne) - len(ligne.lstrip(' '))
    if ind == 0 or not ligne.lstrip().startswith(('- ', '* ')):
        continue
    for k in range(n - 2, -1, -1):
        if src[k].strip() and len(src[k]) - len(src[k].lstrip(' ')) < ind:
            mere = f'{fichier}:{k + 1}'
            if _partie.get(mere) != pid:
                if mere in meres_titres:
                    meres_servies.add(mere)
                else:
                    pb(f'sous-puce {i} dans {pid}, sa ligne mère {mere} dans {_partie.get(mere, "aucune partie")}')
            break
for m in sorted(meres_titres - meres_servies):
    if m in _partie:
        pb(f'mère-titre sans sous-puce séparée (à retirer de meres_titres) : {m}')
""",
"""_partie = {r[0]: r[1] for r in sortie_r}
for m in sorted(meres_titres):
    if m not in _partie:
        pb(f'mère-titre inconnue : {m}')


def _texte_ligne(i):
    fichier, n = i.rsplit(':', 1)
    src = _lignes_fichier(fichier)
    return src[int(n) - 1] if int(n) <= len(src) else ''


def titre_seul(i):
    \"\"\"Une mère-titre ne porte aucune règle : son texte, sans sa puce, finit par « : » ou n'est qu'un mot.\"\"\"
    t = re.sub(r'^[-*]\\s+', '', _texte_ligne(i).strip()).strip()
    return t.endswith(':') or len(t.split()) == 1


for m in sorted(meres_titres):
    if m in _partie and not titre_seul(m):
        pb(f'mère-titre qui porte une règle (son texte ne finit pas par « : » et n’est pas un seul mot) : {m}')


def est_commun(pid):
    return pid.startswith('commun/')


def communs_de(pid):
    return set(parties.get(pid, {}).get('communs', []))


lecteurs = defaultdict(set)  # commun -> parties (et parties « commun/… ») qui le nomment
for _pid, _p in parties.items():
    for _c in _p.get('communs', []):
        lecteurs[_c].add(_pid)
renvois = {}  # (partie qui tient la sous-puce, mère citée en renvoi) -> sert-il ?
for _pid, _p in parties.items():
    for _m in _p.get('meres_en_renvoi', []):
        if (_pid, _m) in renvois:
            pb(f'renvoi de mère en double : {_pid} · {_m}')
        renvois[(_pid, _m)] = False
        if _m not in _partie:
            pb(f'renvoi vers une mère inconnue : {_pid} · {_m}')
meres_servies = set()
cas_sous_puces = Counter()
for i, pid in _partie.items():
    fichier, n = i.rsplit(':', 1)
    src = _lignes_fichier(fichier)
    n = int(n)
    if n > len(src):
        pb(f'ligne {i} absente du fichier actuel')
        continue
    ligne = src[n - 1]
    ind = len(ligne) - len(ligne.lstrip(' '))
    if ind == 0 or not ligne.lstrip().startswith(('- ', '* ')):
        continue
    for k in range(n - 2, -1, -1):
        if src[k].strip() and len(src[k]) - len(src[k].lstrip(' ')) < ind:
            mere = f'{fichier}:{k + 1}'
            pm = _partie.get(mere, '')
            if pm != pid:
                if mere in meres_titres and titre_seul(mere):
                    meres_servies.add(mere)
                    cas_sous_puces['a'] += 1
                elif est_commun(pm) and pm in communs_de(pid):
                    cas_sous_puces['b'] += 1
                elif (est_commun(pm) and est_commun(pid) and lecteurs.get(pid)
                      and all(pm in communs_de(q) for q in lecteurs[pid])):
                    cas_sous_puces['c'] += 1
                elif (pid, mere) in renvois:
                    renvois[(pid, mere)] = True
                    cas_sous_puces['d'] += 1
                else:
                    pb(f'sous-puce {i} dans {pid}, sa ligne mère {mere} dans {pm or "aucune partie"}, '
                       f'que {pid} ne lit pas (ni mère-titre seule, ni commun nommé, ni renvoi)')
            break
for m in sorted(meres_titres - meres_servies):
    if m in _partie:
        pb(f'mère-titre sans sous-puce séparée (à retirer de meres_titres) : {m}')
for (pid, m), sert in sorted(renvois.items()):
    if not sert:
        pb(f'renvoi de mère inutile (aucune sous-puce séparée de cette mère dans {pid}) : {m}')
""")

# lots : un commun proposé ne porte pas de lot (inchangé) ; tables de tous : liste fermée
rep("""MIG = re.compile(r'database/migrations/\\*_create_([a-z0-9_]+)_table\\.php')""",
"""# tables de tous (organisation-du-travail.md:54 : « à un fichier commun pour une table de tous (journal d'audit, jetons,
# notifications) ») : seules tables qu'une entrée « commun/… » de « parties » peut tenir, chacune à son fichier commun ;
# versions_des_regles, écrite par migration seulement et lue de tous (developpement.md:50-52)
TABLES_DE_TOUS = {
    'journal_audit': 'commun/emails-audit-et-fichiers',
    'tetes_journal_audit': 'commun/emails-audit-et-fichiers',
    'traces_audit': 'commun/emails-audit-et-fichiers',
    'actions_traitees': 'commun/demandes-repetees',
    'actions_traitees_de_la_societe': 'commun/demandes-repetees',
    'actions_traitees_editeur': 'commun/demandes-repetees',
    'notifications': 'commun/cloche',
    'versions_des_regles': 'commun/veille-et-mises-a-jour',
}
# motifs généraux qu'un fichier commun garde pour que ses règles se chargent sur toute migration ou tout fichier PHP,
# comme les en-têtes de developpement.md, outillage.md, vitesse-et-tables-de-totaux.md, tables-de-la-base.md
# (« database/** ») et laravel-boost.md (« **/*.php ») ; ils ne donnent aucune table : la propriété d'une table est
# le seul motif exact « database/migrations/*_create_<table>_table.php » de sa partie
MOTIFS_GENERAUX_DES_COMMUNS = {'database/**', '**/*.php'}
MIG = re.compile(r'database/migrations/\\*_create_([a-z0-9_]+)_table\\.php')""")

# base du registre et base de démonstration : leurs tables comptent aussi
rep("""for n in _t['migrations']:
    if n not in _cahier2 and n not in _anciens:
        toutes[n] = ('Supprimée (cahier/2, 0-tables-supprimees.md)', 'existe', 'migration existante')""",
"""for n in _t['migrations']:
    if n not in _cahier2 and n not in _anciens:
        toutes[n] = ('Supprimée (cahier/2, 0-tables-supprimees.md)', 'existe', 'migration existante')
# tables des deux autres bases du code existant (registre des démonstrations, base de démonstration), nommées
# « base.table » comme dans cahier/2, 0-tables-supprimees.md
for _base, _dossier in (('registre', 'migrations-registre'), ('demonstration', 'migrations-demonstration')):
    for _f in sorted(glob.glob(f'/home/user/piliqiediteur/database/{_dossier}/*.php')):
        for _n in re.findall(r"Schema::(?:connection\\([^)]*\\)->)?create\\('([a-z0-9_]+)'", open(_f, encoding='utf-8').read()):
            toutes[f'{_base}.{_n}'] = ('Autre base (supprimée, cahier/2, 0-tables-supprimees.md)', 'existe',
                                       f'migration existante (database/{_dossier})')""")

# niveau de soldes_comptes_jour
rep("""    'soldes_comptes_jour': 'Société',""", """    'soldes_comptes_jour': 'Établissement',""")

# contrôle des tables de tous et des entrées commun/… de parties
rep("""for g, d in groupes.items():
    for c in d.get('communs_proposes', []):
        if c.get('tables'):
            pb(f"fichier commun avec des tables : {c['id']}")""",
"""for g, d in groupes.items():
    for c in d.get('communs_proposes', []):
        if c.get('tables'):
            pb(f"fichier commun avec des tables : {c['id']}")
for pid, p in parties.items():
    if est_commun(pid) and not p.get('_commun'):
        for n in p.get('tables', []):
            if TABLES_DE_TOUS.get(n) != pid:
                pb(f'table qui n’est pas une table de tous de ce fichier commun (organisation-du-travail.md:54) : '
                   f'{pid} · {n}')
for n, cid in sorted(TABLES_DE_TOUS.items()):
    if proprietaires.get(n) != [cid]:
        pb(f'table de tous hors de son fichier commun : {n} → {proprietaires.get(n) or "aucune partie"} (attendu {cid})')


# motifs qui couvrent une migration : moteur de motifs des « paths » (« ** » : des dossiers, « * » : dans un nom,
# « ? » : un signe, « {a,b} » : l'un ou l'autre)
def motif_regex(m):
    out, i = '', 0
    while i < len(m):
        if m.startswith('**/', i):
            out += '(?:[^/]*/)*'
            i += 3
        elif m.startswith('**', i):
            out += '.*'
            i += 2
        elif m[i] == '*':
            out += '[^/]*'
            i += 1
        elif m[i] == '?':
            out += '[^/]'
            i += 1
        elif m[i] == '{' and '}' in m[i:]:
            j = m.index('}', i)
            out += '(?:' + '|'.join(re.escape(x) for x in m[i + 1:j].split(',')) + ')'
            i = j + 1
        else:
            out += re.escape(m[i])
            i += 1
    return re.compile(out + r'\\Z')


def chemin_migration(n):
    return f'database/migrations/2026_01_01_000000_create_{n}_table.php'


TYPE_MIGRATION = chemin_migration('x')
_tables_simples = [n for n in toutes if '.' not in n]
for pid, p in sorted(parties.items()):
    propres = {f'database/migrations/*_create_{n}_table.php' for n in p.get('tables', [])}
    for x in p.get('paths', []):
        if x in propres:
            continue
        if est_commun(pid) and x in MOTIFS_GENERAUX_DES_COMMUNS:
            continue
        rx = motif_regex(x)
        if rx.match(TYPE_MIGRATION):
            pb(f'motif qui couvre toute migration (seuls {sorted(MOTIFS_GENERAUX_DES_COMMUNS)} dans un commun) : {pid} · {x}')
            continue
        autres = [n for n in _tables_simples if rx.match(chemin_migration(n)) and n not in p.get('tables', [])]
        if autres:
            pb(f'motif qui couvre la migration d’une table qu’il ne tient pas : {pid} · {x} → {", ".join(sorted(autres)[:5])}')""")

# raison d'un retrait : nommée, dite « ne se crée pas », ou citation exacte
rep("""        refs = re.findall(r'([a-z0-9-]+\\.md):(\\d+)', x.get('raison', ''))
        if not refs:
            pb(f'table retirée sans ligne de règle dans sa raison : {n}')
        for fichier, ligne in refs:
            chemin = f'{REGLES}/{fichier}'
            if not os.path.exists(chemin):
                pb(f'table retirée : fichier de règles introuvable {fichier} ({n})')
            elif int(ligne) > len(open(chemin, encoding='utf-8').read().split('\\n')):
                pb(f'table retirée : ligne introuvable {fichier}:{ligne} ({n})')""",
"""        raison = x.get('raison', '')
        refs = re.findall(r'([a-z0-9-]+\\.md):(\\d+)', raison)
        if not refs:
            pb(f'table retirée sans ligne de règle dans sa raison : {n}')
        lignes_citees = []
        for fichier, ligne in refs:
            chemin = f'{REGLES}/{fichier}'
            if fichier == '0-tables-supprimees.md':
                continue
            if not os.path.exists(chemin):
                pb(f'table retirée : fichier de règles introuvable {fichier} ({n})')
            elif int(ligne) > len(open(chemin, encoding='utf-8').read().split('\\n')):
                pb(f'table retirée : ligne introuvable {fichier}:{ligne} ({n})')
            else:
                lignes_citees.append(open(chemin, encoding='utf-8').read().split('\\n')[int(ligne) - 1])
        # la raison tient si la ligne citée nomme la table entre accents graves, si sa fiche de cahier/2 ou cahier/5 dit
        # qu'elle « ne se crée pas », si cahier/2 la range dans 0-tables-supprimees.md, ou si une citation « … » de la
        # raison est recopiée exactement de la ligne citée ; toute citation doit se trouver dans une ligne citée, dans
        # la fiche de la table, dans cahier/5 ou dans 0-tables-supprimees.md
        fiche = _cahier2.get(n, {}).get('fichier')
        texte_fiche = open(f'{C2}/{fiche}', encoding='utf-8').read() if fiche else ''
        citations = [q for q in re.findall(r'«\\s*(.*?)\\s*»', raison)]
        citation_exacte = any(len(q) >= 15 and any(q in lc for lc in lignes_citees) for q in citations)
        for q in citations:
            if not (any(q in lc for lc in lignes_citees) or q in texte_fiche or q in _texte_cahier5 or q in _supprimees):
                pb(f'table retirée : citation introuvable dans les lignes citées, sa fiche de cahier/2, cahier/5 et '
                   f'0-tables-supprimees.md : {n} · « {q} »')
        if not (any(f'`{n}`' in lc for lc in lignes_citees) or 'ne se crée pas' in texte_fiche
                or f'`{n}` ne se crée pas' in _texte_cahier5 or f'`{n}`' in _supprimees or citation_exacte):
            pb(f'raison de retrait qui ne nomme pas la table : {n}')""")

rep("""techniques = {}
retirees = {}""",
"""techniques = {}
retirees = {}
C2 = f'{M}/cahier/2-base-de-donnees'
_texte_cahier5 = open(CAHIER5, encoding='utf-8').read()
_supprimees = open(f'{C2}/0-tables-supprimees.md', encoding='utf-8').read()""")

# porte : compter les cas des sous-puces
rep("""            f"{len(vus_hors)} pages hors du relevé ; {len(meres_titres)} mères-titres ; \"""",
"""            f"{len(vus_hors)} pages hors du relevé ; {len(meres_titres)} mères-titres ; "
            f"sous-puces séparées : {cas_sous_puces['a']} sous une mère-titre, {cas_sous_puces['b']} par un commun nommé, "
            f"{cas_sous_puces['c']} par les lecteurs de leur commun, {cas_sous_puces['d']} par un renvoi "
            f"({len(renvois)} renvois) ; \"""")

open(f'{P}/outils/appliquer_decoupage.py', 'w', encoding='utf-8').write(s)
print('porte durcie')
