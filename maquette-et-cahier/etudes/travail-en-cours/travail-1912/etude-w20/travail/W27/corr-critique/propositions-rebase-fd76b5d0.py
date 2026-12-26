"""Construit propositions-regles.json et .md du lot W27 depuis etude-regles.json,
avec les choix de l'architecte, les vérifie sur les règles et les applique à une copie."""
import json, os, re, sys, shutil

R = '/home/user/piliqiediteur/.claude/rules/'
T = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/'
COPIE = T + 'archi/regles-apres/'

etude = json.load(open(T + 'etude-regles.json', encoding='utf-8'))

def lignes(f):
    with open(R + f, encoding='utf-8') as h:
        txt = h.read()
    assert txt.endswith('\n'), f
    return txt[:-1].split('\n')

# Changements de l'architecte, par (fichier, ligne) : texte nouveau entier, raison.
CHANGE = {}
AJOUT = []   # (fichier, nouveau, raison), ajoutés après ceux de l'étude, dans l'ordre

# Rebase sur HEAD fd76b5d0 (« Caisse de l'établissement », décision de l'éditeur du 22/12) : HEAD écrit déjà l'option
# (abonnements-formules.md l. 20, 27, 33, 35, 54 à 57 ; caisse-et-clotures.md l. 16, 17, 18, 38, 84, 85, 108, 119, 121 à 129).
# Les entrées de l'étude sur ces lignes, et ses lignes de fin dans ces deux fichiers, sont retirées ; ce qui manque à HEAD
# se propose plus bas, sur le texte de HEAD. « Ce qui ne sert pas à une société » attend le lot de la carte (en-attente-carte.md).
RETIRE_LIGNES = {('abonnements-formules.md', n) for n in (20, 27, 33, 35)} | {('caisse-et-clotures.md', n) for n in (16, 17, 18, 38, 84, 85, 108, 119)}
RETIRE_FIN = {'abonnements-formules.md', 'caisse-et-clotures.md'}

def retiree(x):
    if (x['fichier'], x['ligne']) in RETIRE_LIGNES:
        return True
    return x['fichier'] in RETIRE_FIN and x['actuel'] == ''

CHANGE[('demandes-repetees.md', 14)] = None  # traité plus bas par remplacement dans le texte de l'étude

def remplace(f, n, ancien, nouveau, raison):
    CHANGE[(f, n)] = ('REMPLACE', ancien, nouveau, raison)

remplace('facture-electronique.md', 100,
    "  - Les ventes aux particuliers sont déclarées par clôture journalière ayant des opérations, suivies jusqu'à l'accusé de réception, journées manquées rattrapées.",
    "  - Les ventes aux particuliers sont déclarées par journée ayant des opérations, à la date de chaque vente, et les paiements par jour d'encaissement, jamais d'après le contenu d'une clôture, avec ou sans caisse au comptoir (décision de Claude, option recommandée) ; elles sont suivies jusqu'à l'accusé de réception, journées manquées rattrapées.",
    "Les fiches de la DGFiP demandent des données par jour, pas par clôture de caisse ; sans caisse au comptoir, la règle reste juste (étude de droit, R7).")
remplace('lois-a-relire.md', 64,
    "(loi n° 2026-103, art. 125 ; ACTU-2026-00073).",
    "(loi n° 2026-103, art. 125 ; ACTU-2026-00073). L. 216-40 est le numéro de l'ordonnance n° 2026-671 ; l'art. 286 du CGI reste en vigueur (ordonnance n° 2025-1247, art. 15 ; BOI-RES-TVA-000253, § 2.1 et 2.3) ; l'art. 1770 duodecies réécrit et le LPF, L. 80 O, ne nomment que le « certificat ».",
    "Ce que l'étude de droit du lot a lu le 22/12/2026 ; la question reste ouverte.")

# Lignes que HEAD n'écrit pas encore, proposées sur son texte (critique indépendante et rebase)
def ajoute(f, n, ancien, nouveau, raison):
    CHANGE[(f, n)] = ('REMPLACE', ancien, nouveau, raison)

ajoute('caisse-et-clotures.md', 52,
    "puis leur net, qui est la base de l'e-reporting, moins les lignes",
    "puis leur net, que l'e-reporting de la journée recoupe, moins les lignes",
    "L'e-reporting se fait par journée, à la date de chaque vente, jamais d'après le contenu d'une clôture (facture-electronique.md l. 100, proposition de ce lot) : le net de la clôture le recoupe, il n'en est pas la base (critique, constat 3).")
ajoute('caisse-et-clotures.md', 124,
    "il vend par factures, sans ticket, « Sur place » et « À emporter » compris ;",
    "il vend par factures, sans ticket, « Sur place » et « À emporter » compris ; ses menus nomment la caisse sécurisée « Registre sécurisé », ses clôtures « Clôtures » et ses moyens de paiement « Moyens de paiement », sans « Caisse », « Ma caisse », « Les caisses » ni « Ventes en attente » ;",
    "HEAD dit ce que garde un établissement sans caisse, pas le nom de ses menus ; les écrans du panneau sans caisse (W27h) en ont besoin (QW27-5).")
ajoute('caisse-et-clotures.md', 127,
    "un ticket se transforme encore en facture, reçoit son avoir, se paie s'il reste dû et se réimprime depuis sa fiche ;",
    "un ticket se transforme encore en facture, reçoit son avoir, se paie ou se contre-passe s'il reste dû et se réimprime depuis sa fiche ; le visa d'un bordereau de détaxe et son remboursement se notent encore ;",
    "Un bordereau de détaxe émis avant le retrait se vise et se rembourse encore après ; un paiement saisi par erreur se contre-passe comme partout (proposition de l'étude W27 que HEAD ne reprend pas).")
ajoute('administration-de-l-editeur.md', 32,
    "au plus 490 en plus",
    "au plus 480 en plus",
    "HEAD (commit 78026949) met les factures en plus à 480 au plus (500 par mois) ; cette ligne disait encore 490 (critique, constat 1).")
ajoute('tableau-de-bord.md', 15,
    "  - Le relevé de caisse de chaque compte qui vend",
    "  - Là où l'établissement a sa caisse, le relevé de caisse de chaque compte qui vend",
    "Sans caisse, il n'y a ni caisse personnelle ni relevé de caisse (caisse-et-clotures.md l. 124) (critique, constat 10).")
ajoute('comptes-et-equipe.md', 39,
    "fixe le prix de référence d'un service au catalogue, clôture la journée et ferme la caisse d'un vendeur.",
    "fixe le prix de référence d'un service au catalogue et, là où l'établissement a sa caisse, clôture la journée et ferme la caisse d'un vendeur.",
    "Sans caisse, la journée se clôt d'elle-même à minuit, sans bouton, et il n'y a pas de caisse de vendeur (caisse-et-clotures.md l. 124) (critique, constat 11).")
ajoute('cabinet-hors-des-etablissements.md', 16,
    "« Clôtures de caisse : voir toutes celles de l'établissement »",
    "« Clôtures : voir toutes celles de l'établissement »",
    "Un établissement sans caisse a ses clôtures, faites d'elles-mêmes à minuit ; la case garde sa clé et dit ce qu'elle ouvre (critique, constat 14).")
ajoute('cabinets.md', 64,
    "« Clôtures de caisse : voir toutes celles de l'établissement »",
    "« Clôtures : voir toutes celles de l'établissement »",
    "Même nom que cabinet-hors-des-etablissements.md l. 16 (critique, constat 14).")
ajoute('comptabilite.md', 17,
    "des avoirs, des clôtures de caisse, des factures d'achat",
    "des avoirs, des clôtures, des factures d'achat",
    "Même nom que cabinet-hors-des-etablissements.md l. 16 (critique, constat 14).")

# Construction
sortie = []
raisons = []
vus = set()
fin_par_fichier = {}
for x in etude:
    f, n = x['fichier'], x['ligne']
    if retiree(x):
        continue
    L = lignes(f)
    k = (f, n)
    vus.add(k)
    if n <= len(L):
        actuel = L[n - 1]
        assert x['actuel'] == actuel, ('écart', f, n)
        nouveau, raison = x['nouveau'], x['raison']
        if k in CHANGE and CHANGE[k] is not None:
            c = CHANGE[k]
            if c[0] == 'REMPLACE':
                assert c[1] in nouveau, (f, n)
                nouveau, raison = nouveau.replace(c[1], c[2], 1), raison + ' ' + c[3]
            else:
                nouveau, raison = c
        if f == 'demandes-repetees.md' and n == 14:
            a = "activation ou désactivation d'une caisse"
            assert a in nouveau
            nouveau = nouveau.replace(a, "activation, désactivation d'une caisse au comptoir ou annulation de sa désactivation", 1)
        assert nouveau != actuel, (f, n)
        sortie.append({'fichier': f, 'ligne': n, 'actuel': actuel, 'nouveau': nouveau})
        raisons.append(raison)
    else:
        assert x['actuel'] == '', (f, n)
        attendu = len(L) + 1 + fin_par_fichier.get(f, 0)
        assert n == attendu, ('fin', f, n, attendu)
        fin_par_fichier[f] = fin_par_fichier.get(f, 0) + 1
        nouveau, raison = x['nouveau'], x['raison']
        if k in CHANGE and CHANGE[k] is not None:
            nouveau, raison = CHANGE[k]
        sortie.append({'fichier': f, 'fin': True, 'nouveau': nouveau})
        raisons.append(raison)
# Changements hors de l'étude
for k, c in CHANGE.items():
    if k in vus or c is None:
        continue
    f, n = k
    L = lignes(f)
    actuel = L[n - 1]
    assert c[0] == 'REMPLACE' and actuel.count(c[1]) == 1, k
    sortie.append({'fichier': f, 'ligne': n, 'actuel': actuel, 'nouveau': actuel.replace(c[1], c[2], 1)})
    raisons.append(c[3])
for f, nouveau, raison in AJOUT:
    sortie.append({'fichier': f, 'fin': True, 'nouveau': nouveau})
    raisons.append(raison)

# Vocabulaire de HEAD (« Caisse de l'établissement », ajouter, retirer, « un établissement qui a sa caisse ») : chaque
# remplacement ne touche que le texte ajouté par ce lot (jamais présent dans le texte actuel de la ligne).
VOCAB_LIGNE = {
    ('abonnements-formules.md', 42): [("hors la désactivation d'une caisse au comptoir, à la fin de son jour", "hors le retrait de la caisse d'un établissement, à la fin de son jour")],
    ('abonnements-formules.md', 51): [("et de caisses actives atteint", "et de caisses des établissements atteint"), ("ou une caisse activée qui", "ou une caisse ajoutée qui")],
    ('abonnements-formules.md', 52): [("désactive une caisse,", "retire la caisse d'un établissement,")],
    ('abonnements.md', 20): [("chaque caisse active se paie de même d'après ses périodes", "la caisse de chaque établissement se paie de même d'après ses périodes")],
    ('abonnements.md', 27): [("quand elle a été active à un moment de ce jour", "quand elle a servi à un moment de ce jour")],
    ('abonnements.md', 30): [("établissement, caisse au comptoir ou compte ajouté", "établissement, caisse d'un établissement ou compte ajouté")],
    ('abonnements.md', 31): [("ligne de sa caisse au comptoir,", "ligne de sa caisse,")],
    ('abonnements.md', 34): [("; elle dit aussi le prix de sa caisse au comptoir, si le propriétaire l'active (« Caisse au comptoir : 20 € HT par mois, si vous l'activez »)",
                              "; hors d'un cabinet d'expertise comptable, elle dit aussi le prix de sa caisse, si le propriétaire l'ajoute (« Caisse de l'établissement : 20 € HT par mois, si vous l'ajoutez »)")],
    ('abonnements.md', 45): [("chaque caisse active (son établissement nommé", "la caisse de chaque établissement qui l'a (son établissement nommé")],
    ('abonnements.md', 81): [("les caisses au comptoir actives", "les caisses de ses établissements")],
    ('abonnements.md', 91): [("les périodes actives de leur caisse", "les périodes de leur caisse")],
    ('administration-de-l-editeur.md', 46): [("caisse active ou non,", "avec ou sans caisse,")],
    ('administration-de-l-editeur.md', 97): [("ses caisses actives,", "les caisses de ses établissements,")],
    ('comptes-et-equipe.md', 33): [("et, là où la caisse de l'établissement est active, une caisse personnelle", "et, là où l'établissement a sa caisse, une caisse personnelle"),
                                   ("et la décoche quand sa caisse y est fermée", "et la décoche quand sa caisse personnelle, s'il en a une, y est fermée", 'texte de HEAD changé exprès (critique, constat 12)')],
    ('demandes-repetees.md', 14): [("activation, désactivation d'une caisse au comptoir ou annulation de sa désactivation", "ajout ou retrait de la caisse d'un établissement ou annulation de son retrait")],
    ('emails-audit-fichiers.md', 38): [("l'activation de leur caisse", "l'ajout et le retrait de leur caisse")],
    ('inscription-et-verification.md', 51): [("aucune caisse au comptoir ne s'active avant la validation", "aucune caisse d'un établissement ne s'ajoute avant la validation")],
    ('paiements-et-avoirs.md', 66): [("quand la caisse a été désactivée depuis le ticket", "quand la caisse a été retirée depuis le ticket")],
    ('paiements-et-avoirs.md', 69): [("la caisse désactivée,", "la caisse retirée,")],
    ('societe-et-etablissements.md', 21): [("ou désactiver sa caisse", "ou retirer sa caisse"), ("activation de sa caisse,", "ajout de sa caisse,")],
    ('societe-et-etablissements.md', 96): [("sa caisse quand elle est active,", "sa caisse quand il l'a,")],
    ('demonstration.md', None): [("un établissement avec caisse au comptoir et un établissement sans caisse, chacun avec son menu, et la page publique des formules son option « Caisse au comptoir »",
                                  "un établissement qui a sa caisse et un établissement sans caisse, chacun avec son menu, et la page publique des abonnements son option « Caisse de l'établissement »")],
    ('isolation-espace-de-la-societe.md', None): [("l'état de la caisse au comptoir de chaque établissement de sa portée (active ou non, depuis quand, désactivation à venir)",
                                                   "si chaque établissement de sa portée a sa caisse (depuis quand, retrait à venir)")],
    ('lois-a-relire.md', None): [("### Caisse en option (lot qui la code)", "### Caisse de l'établissement (lot qui la code)")],
}
VOCAB = [("dont la caisse est active", "qui a sa caisse"), ("là où la caisse est active", "là où l'établissement a sa caisse"),
         ("là où elle est active", "là où l'établissement l'a"), ("sans caisse active", "sans caisse"),
         ("caisse au comptoir", "caisse de l'établissement"), ("Caisse en option", "Caisse de l'établissement")]
INTERDITS = [r"caisses? au comptoir", r"Caisses? au comptoir", r"Caisse en option", r"caisses? actives?", r"(?<!société )\b[Aa]ctiv(e|es|é|ée|ées|és|er|ez|ent|ation|ations)\b", r"[Dd]ésactiv"]
FAITS = set()
for x in sortie:
    k = (x['fichier'], None if x.get('fin') else x['ligne'])
    act = x.get('actuel', '')
    for v in VOCAB_LIGNE.get(k, []):
        a, b = v[0], v[1]
        if k[1] is None and a not in x['nouveau']:
            continue
        assert x['nouveau'].count(a) == 1 and (len(v) > 2 or a not in act), ('vocabulaire', k, a[:50])
        x['nouveau'] = x['nouveau'].replace(a, b, 1)
        FAITS.add((k, a))
    for a, b in VOCAB:
        if a in x['nouveau']:
            assert a not in act, ('vocabulaire dans le texte actuel', k, a)
            x['nouveau'] = x['nouveau'].replace(a, b)
    for m in INTERDITS:
        assert len(re.findall(m, x['nouveau'])) <= len(re.findall(m, act)), ('mot d\'avant le commit fd76b5d0', k, m, x['nouveau'][:80])
for k, vs in VOCAB_LIGNE.items():
    for v in vs:
        assert (k, v[0]) in FAITS, ('vocabulaire non appliqué', k, v[0][:50])

RAISONS_VOCAB = [("la caisse ne s'active pas ; la désactiver", "la caisse ne s'ajoute pas ; la retirer"), ("quand la caisse n'est plus active", "quand la caisse a été retirée"),
                 ("caisse au comptoir", "caisse de l'établissement"), ("Caisse en option", "Caisse de l'établissement"), ("sans caisse active", "sans caisse"),
                 ("dont la caisse est active", "qui a sa caisse"), ("désactivation", "retrait"), ("désactivée", "retirée"), ("activation", "ajout")]
for i, r in enumerate(raisons):
    for a, b in RAISONS_VOCAB:
        r = r.replace(a, b)
    raisons[i] = r

# Ordre : par fichier, lignes changées puis lignes ajoutées dans leur ordre
ordre = sorted(range(len(sortie)), key=lambda i: (sortie[i]['fichier'], 1 if sortie[i].get('fin') else 0, sortie[i].get('ligne', 0), i))
sortie = [sortie[i] for i in ordre]
raisons = [raisons[i] for i in ordre]

# Application à une copie et contrôles
if os.path.isdir(COPIE):
    shutil.rmtree(COPIE)
os.makedirs(COPIE)
fichiers = sorted({x['fichier'] for x in sortie})
bilan = {}
numeros = []  # numéro de ligne de chaque entrée dans le fichier après
for f in fichiers:
    L = lignes(f)
    avant_txt = '\n'.join(L) + '\n'
    N = list(L)
    for x in sortie:
        if x['fichier'] != f:
            continue
        if x.get('fin'):
            N.append(x['nouveau'])
        else:
            assert N[x['ligne'] - 1] == x['actuel']
            N[x['ligne'] - 1] = x['nouveau']
    txt = '\n'.join(N) + '\n'
    with open(COPIE + f, 'w', encoding='utf-8') as h:
        h.write(txt)
    nfin = sum(1 for x in sortie if x['fichier'] == f and x.get('fin'))
    assert len(N) == len(L) + nfin
    assert len(txt) < 40000, (f, len(txt))
    bilan[f] = (len(L), len(N), len(avant_txt), len(txt))
compte_fin = {}
for x in sortie:
    f = x['fichier']
    if x.get('fin'):
        compte_fin[f] = compte_fin.get(f, 0) + 1
        numeros.append(bilan[f][0] + compte_fin[f])
    else:
        numeros.append(x['ligne'])

json.dump(sortie, open(T + 'propositions-regles.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'numeros': numeros, 'bilan': bilan}, open(T + 'archi/numeros-apres.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# Markdown
md = []
md.append('# Lot W27 · Propositions de règles : la caisse de l\'établissement, sur HEAD fd76b5d0\n')
md.append("Règles sous `/home/user/piliqiediteur/.claude/rules/`, lues seulement. Chaque changement donne la ligne, son texte actuel entier et son texte nouveau entier ; aucune ligne n'est gagnée ni perdue, sauf les lignes nouvelles en fin de fichier. Le même contenu, pour un script, est dans `propositions-regles.json` ({fichier, ligne, actuel, nouveau} pour une ligne changée, {fichier, fin: true, nouveau} pour une ligne ajoutée, dans l'ordre où elles s'ajoutent). Les tailles sont comptées en caractères, comme `wc -m`, sur une copie appliquée (`archi/regles-apres/`).\n")
md.append("Ces propositions partent des règles au commit fd76b5d0 (« Caisse de l'établissement », décision de l'éditeur du 22/12) : l'option, sa proposition, son prix, ce que garde un établissement sans elle et le cabinet sans caisse y sont déjà écrits (`abonnements-formules.md` l. 54 à 57, `caisse-et-clotures.md` l. 121 à 129). Ce lot n'ajoute que ce qui leur manque, avec leur vocabulaire : « caisse de l'établissement », l'ajouter, la retirer, « un établissement qui a sa caisse ». « Ce qui ne sert pas à une société » attend le lot de la carte (`en-attente-carte.md`).\n")
md.append('## Bilan par fichier\n')
md.append('| Fichier | Lignes avant | Lignes après | Caractères avant | Caractères après |')
md.append('|---|---|---|---|---|')
for f in fichiers:
    a, b, c, d = bilan[f]
    md.append(f'| `{f}` | {a} | {b} | {c} | {d} |')
md.append('')
for f in fichiers:
    md.append(f'## `{f}`\n')
    for x, r, num in zip(sortie, raisons, numeros):
        if x['fichier'] != f:
            continue
        if x.get('fin'):
            md.append(f'### Ligne nouvelle {num} (fin du fichier)\n')
            md.append('Nouveau :\n')
            md.append('```text\n' + x['nouveau'] + '\n```\n')
        else:
            md.append(f'### Ligne {num}\n')
            md.append('Actuel :\n')
            md.append('```text\n' + x['actuel'] + '\n```\n')
            md.append('Nouveau :\n')
            md.append('```text\n' + x['nouveau'] + '\n```\n')
        md.append('Raison : ' + r + '\n')
open(T + 'propositions-regles.md', 'w', encoding='utf-8').write('\n'.join(md))
print(len(sortie), 'entrées')
for f in fichiers:
    print(f, bilan[f])
