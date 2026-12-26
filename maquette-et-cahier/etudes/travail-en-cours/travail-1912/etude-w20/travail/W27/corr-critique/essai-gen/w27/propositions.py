"""Construit propositions-regles.json et .md du lot W27 depuis etude-regles.json,
avec les choix de l'architecte, les vérifie sur les règles et les applique à une copie."""
import json, os, sys, shutil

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

CHANGE[('caisse-et-clotures.md', 126)] = (
    "  - Proposition, qui ne bloque jamais rien (décision de l'éditeur, précisée par Claude, option recommandée) : à la validation, l'écran « Votre abonnement commence » montre au propriétaire une case non cochée par établissement ouvert, avec son prix, et « Activer la caisse », qui ouvre la fenêtre de l'activation ; une société invitée par son cabinet coche ces cases sur la page de son invitation, avec sa formule, et ses caisses s'activent à l'acceptation, qui la valide, sans autre code ; les premières étapes, la page « Vérification » et la création d'un établissement en disent seulement le prix ; un établissement créé ou rouvert dans une société validée se voit proposer sa caisse dans l'« À faire », une fois son contrôle au répertoire Sirene concluant.",
    "Choix de l'architecte : la caisse se propose dans « Votre abonnement commence », sans étape à part (QW27-3) ; la page de l'invitation garde ses cases, activées à l'acceptation comme la formule choisie sur cette page ; un établissement créé après la validation passe par l'« À faire ».")
CHANGE[('caisse-et-clotures.md', 127)] = (
    "  - Tant qu'un établissement ouvert d'une société validée n'a ni caisse active ni réponse « Pas de caisse ici », l'« À faire » de l'espace de la société le dit au propriétaire, « [Établissement] vend-il au comptoir ? Sa caisse coûte [prix] HT par mois. », avec « Activer la caisse » et « Pas de caisse ici », qui retire la ligne sans rien changer à l'abonnement, et à l'administrateur qui a accès à tous les établissements, sans bouton, avec « Seul le propriétaire active la caisse. » ; pour un établissement « Restauration », la ligne ajoute que les tables et l'addition demandent la caisse ; la cloche n'en dit rien ; la liste et la fiche des établissements gardent « Activer la caisse » (décision de Claude, option recommandée).",
    "La ligne de l'« À faire » est la proposition faite à un établissement créé ou rouvert après la validation, ou laissé sans réponse à la validation ; la vue de l'administrateur suit la règle des autres lignes de l'abonnement.")
CHANGE[('caisse-et-clotures.md', 128)] = (
    "  - Le propriétaire seul l'active et la désactive, sur ces écrans, sur la liste et la fiche des établissements de l'espace de la société ou dans « Changer votre formule et vos options », avec les gardes d'une option (voir « Abonnements · formules », « Changer la formule ») : double authentification redemandée, jamais depuis un poste reconnu, jeton, journal d'audit de la société, journal des événements de l'établissement et e-mail au propriétaire ; les cases de la page de l'invitation suivent la formule choisie sur cette page ; un administrateur lit la proposition sans case, « Seul le propriétaire active la caisse. » ; dans une société ou un établissement en lecture seule, l'activer est refusé, la désactiver reste permis (décision de Claude, option recommandée).",
    "Les gardes d'une option, sauf sur la page de l'invitation, où rien ne se paie avant l'acceptation (comme la formule choisie avant la validation).")
CHANGE[('caisse-et-clotures.md', 129)] = (
    "  - L'activation prend effet aussitôt ; la désactivation à la fin du jour, au calendrier de l'établissement, après sa clôture du jour, qui ferme les caisses personnelles encore ouvertes et abandonne paniers et tables, sans jamais être refusée, et elle s'annule jusque-là ; le jour compte dans les deux cas (décision de Claude, option recommandée).",
    "La désactivation n'est jamais refusée : la clôture de minuit ferme d'office les caisses personnelles, comme elle le fait chaque jour (QW27-4).")
CHANGE[('abonnements-formules.md', 55)] = (
    "  - Écrans (décision de l'éditeur, précisée par Claude, option recommandée) : « Changer votre formule et vos options » a une rangée « Caisses au comptoir », qui liste les établissements ouverts, chacun avec son interrupteur et son prix, puis le total ; les premières étapes et la page « Vérification » en disent le prix, sans case : « Vous choisirez à la validation les établissements qui ont une caisse. », la page de l'invitation d'un cabinet ayant une case par établissement ; la page publique des formules, qui ne fait que montrer, ajoute à « Vos options » « Des caisses au comptoir », un nombre de 0 au nombre d'établissements choisi, 0 par défaut, compté dans le total de chaque formule sans rien envoyer, et à son tableau la ligne « Caisse au comptoir, par établissement : 20,00 € HT par mois » ; « Dans chaque formule » y dit « Caisse sécurisée et clôture du jour, avec ou sans caisse au comptoir » au lieu de « Autant de caisses que vous voulez », et sa partie « Cabinets » qu'un cabinet n'a pas de caisse au comptoir.",
    "Le vrai choix se fait dans l'espace de la société ; la page publique ne fait que montrer (demande de l'éditeur).")
CHANGE[('demandes-repetees.md', 14)] = None  # traité plus bas par remplacement dans le texte de l'étude

AJOUT.append(('abonnements-formules.md',
    "- Ce qui ne sert pas à une société (décision de l'éditeur, précisée par Claude, option recommandée) : aucune formule ne se bloque ; sur « Changer votre formule et vos options » et aux premières étapes, une fonction qui ne sert pas à la société ce jour-là se grise, avec sa raison, sa case de « Ce qu'il vous faut » ne se cochant pas, et la formule proposée ne la compte pas : la comptabilité générale au régime micro sans régime réel à venir (« Au régime micro, la loi vous en dispense. ») ; la TVA de chaque mois et la CA3 en franchise en base sans sortie à venir (« En franchise en base, vous ne déclarez pas de TVA. »), ou quand aucun établissement n'est dans un territoire de la TVA ; les quantités proposées depuis le stock bas quand aucun établissement n'a coché « Revente d'articles » ; choisir une formule plus haute que la formule proposée, dont une fonction est grisée, ouvre une fenêtre qui dit ce qui ne sert pas et ce qui sert encore, avec « Garder la [formule proposée] » et « Choisir la [formule] », sans rien bloquer ; la page publique, qui ne lit aucune donnée d'une société, ne grise rien.",
    "Consigne de l'éditeur du 22/12 (« les formules qui lui sert rien alors il faut la bloquer ») : réponse a, appliquée sans autre réponse (QW27-6) ; aucune formule n'est entièrement inutile (la Complète donne aussi le lien avec un cabinet et le paiement par un lien)."))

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

# Construction
sortie = []
raisons = []
vus = set()
fin_par_fichier = {}
for x in etude:
    f, n = x['fichier'], x['ligne']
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
md.append('# Lot W27 · Propositions de règles : la caisse au comptoir en option\n')
md.append("Règles sous `/home/user/piliqiediteur/.claude/rules/`, lues seulement. Chaque changement donne la ligne, son texte actuel entier et son texte nouveau entier ; aucune ligne n'est gagnée ni perdue, sauf les lignes nouvelles en fin de fichier. Le même contenu, pour un script, est dans `propositions-regles.json` ({fichier, ligne, actuel, nouveau} pour une ligne changée, {fichier, fin: true, nouveau} pour une ligne ajoutée, dans l'ordre où elles s'ajoutent). Les tailles sont comptées en caractères, comme `wc -m`, sur une copie appliquée (`archi/regles-apres/`).\n")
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
