"""Fabrique la page de revue de la partie 8 (oui/non et questions) à partir
de donnees.json (écrans et points) et questions.json (Q9.1 à Q9.6)."""
import html
import json
import re

GROUPES = json.load(open('donnees.json', encoding='utf-8'))
QUESTIONS = json.load(open('questions.json', encoding='utf-8'))
QPAR = {q['id']: q for q in QUESTIONS}

MARQUES = {
    'Ajout': 'ajout',
    'Correction proposée': 'correction',
    'Nouvel écran': 'nouveau',
    'Contradiction': 'contradiction',
}


def e(t):
    return html.escape(t, quote=True)


def inline_md(t):
    t = e(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'`(.+?)`', r'<code>\1</code>', t)
    return t


def liste_md(texte):
    """Listes à puces imbriquées (deux espaces par niveau) vers du HTML."""
    lignes = [l for l in texte.split('\n') if l.strip()]
    sortie = []
    pile = []  # niveaux ouverts
    for l in lignes:
        retrait = len(l) - len(l.lstrip(' '))
        niveau = retrait // 2
        contenu = l.strip()
        puce = contenu.startswith('- ')
        if puce:
            contenu = contenu[2:]
            while pile and pile[-1] > niveau:
                sortie.append('</li></ul>')
                pile.pop()
            if pile and pile[-1] == niveau:
                sortie.append('</li><li>')
            else:
                sortie.append('<ul><li>')
                pile.append(niveau)
            sortie.append(inline_md(contenu))
        else:
            if pile:
                sortie.append('<br>' + inline_md(contenu))
            else:
                sortie.append('<p>' + inline_md(contenu) + '</p>')
    while pile:
        sortie.append('</li></ul>')
        pile.pop()
    return ''.join(sortie)


def texte_point(t):
    if t.startswith('Nouvel écran · Écran ou e-mail nouveau'):
        return 'Nouvel écran : je l’accepte tel qu’il est dessiné.'
    return t


# Numérotation globale des points, stable dans l'ordre des groupes.
numero = 0
for g in GROUPES:
    for ec in g['ecrans']:
        ec['nums'] = []
        for k, _ in enumerate(ec['points']):
            numero += 1
            ec['nums'].append(numero)
TOTAL = numero
NB_ECRANS = sum(len(g['ecrans']) for g in GROUPES)


def boutons_question(q, contexte_id):
    out = [f'<div class="choix" role="group" aria-label="Votre choix pour {e(q["id"])}">']
    for o in q['options']:
        etiquette = o['lettre'] + (' · recommandé, dessiné' if o['recommandee'] else '')
        out.append(
            f'<button type="button" class="choix__bouton" data-q="{e(q["id"])}" data-choix="{o["lettre"]}" '
            f'aria-pressed="false" id="{contexte_id}-{o["lettre"]}">{e(etiquette)}</button>'
        )
    out.append('</div>')
    return ''.join(out)


def bloc_question(q):
    ecrans = [ec for g in GROUPES for ec in g['ecrans'] if q['id'] in ec['q']]
    liens = ''.join(f'<a href="#{e(ec["id"])}">{e(ec["titre"])}</a>' for ec in ecrans)
    opts = []
    for o in q['options']:
        reco = '<span class="reco">recommandé, dessiné</span> ' if o['recommandee'] else ''
        detail = liste_md(o['detail']) if o['detail'].strip() else ''
        opts.append(
            f'<li class="option"><p class="option__tete"><b class="option__lettre">{o["lettre"]}.</b> {reco}{inline_md(o["tete"])}</p>'
            + (f'<details class="option__detail"><summary>Ce que cela entraîne</summary>{detail}</details>' if detail else '')
            + '</li>'
        )
    ecrans_html = (
        f'<p class="question__ecrans"><span>Écrans qu’elle change :</span> {liens}</p>' if ecrans
        else '<p class="question__ecrans"><span>Aucun écran dans cette partie.</span></p>'
    )
    return (
        f'<article class="question" id="{e(q["id"])}" data-qcarte="{e(q["id"])}">'
        f'<header class="question__tete"><span class="question__num">{e(q["id"])}</span><h3>{e(q["titre"])}</h3></header>'
        f'<details class="question__contexte"><summary>Le contexte</summary>{liste_md(q["contexte"])}</details>'
        f'<ol class="options">{"".join(opts)}</ol>'
        f'{boutons_question(q, "qc-" + q["id"])}'
        f'{ecrans_html}'
        f'<label class="remarque"><span>Votre remarque sur {e(q["id"])} (facultatif)</span>'
        f'<textarea rows="2" data-remarque="{e(q["id"])}" id="rq-{e(q["id"])}"></textarea></label>'
        '</article>'
    )


RACINE = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
FICHIERS = {}


def chemin_source(publie):
    dossier, nom = publie.split('/', 1)
    return RACINE + 'images-module-09-exemples/' + nom


def dim(publie):
    src = chemin_source(publie)
    FICHIERS[publie] = src
    b = open(src, 'rb').read(40)
    if b[12:16] == b'VP8L':
        bits = int.from_bytes(b[21:25], 'little')
        return ((bits & 0x3FFF) + 1) // 2, (((bits >> 14) & 0x3FFF) + 1) // 2
    if b[12:16] == b'VP8X':
        return (int.from_bytes(b[24:27], 'little') + 1) // 2, (int.from_bytes(b[27:30], 'little') + 1) // 2
    raise ValueError(src)


def image(src_1280, src_390, alt, legende):
    l1, h1 = dim(src_1280)
    l3, h3 = dim(src_390)
    return (
        f'<figure class="vue"><figcaption>{e(legende)}</figcaption>'
        f'<button type="button" class="vue__bouton" data-grand="{e(src_1280)}" data-legende="{e(legende)}" aria-label="Agrandir : {e(alt)}">'
        f'<picture><source media="(max-width: 600px)" srcset="{e(src_390)}" width="{l3}" height="{h3}">'
        f'<img src="{e(src_1280)}" alt="{e(alt)}" loading="lazy" decoding="async" width="{l1}" height="{h1}"></picture>'
        '</button></figure>'
    )


def carte_ecran(ec):
    cls = MARQUES[ec['marque']]
    neuf_1280 = f'img/{ec["id"]}-clair-1280.webp'
    neuf_390 = f'img/{ec["id"]}-clair-390.webp'
    if ec['orig']:
        base = ec['orig'].split('/', 1)[1]
        acc_1280 = f'acc/{base}-clair-1280.webp'
        acc_390 = f'acc/{base}-clair-390.webp'
        images = (
            '<div class="images images--paire">'
            + image(acc_1280, acc_390, f'Image acceptée {base}', f'Accepté · {base}')
            + image(neuf_1280, neuf_390, f'Image proposée {ec["id"]}', f'Proposé · {ec["id"]}')
            + '</div>'
        )
    else:
        images = '<div class="images">' + image(neuf_1280, neuf_390, f'Image proposée {ec["id"]}', f'Proposé · {ec["id"]}') + '</div>'

    pts = []
    for k, (t, n) in enumerate(zip(ec['points'], ec['nums'])):
        pid = f'{ec["id"]}--{k}'
        pts.append(
            f'<li class="point" id="p-{e(pid)}" data-point="{e(pid)}">'
            f'<span class="point__num">{n}</span>'
            f'<span class="point__texte">{e(texte_point(t))}</span>'
            f'<span class="oui-non" role="group" aria-label="Point {n}">'
            f'<button type="button" class="on on--oui" data-pid="{e(pid)}" data-r="oui" aria-pressed="false">Oui</button>'
            f'<button type="button" class="on on--non" data-pid="{e(pid)}" data-r="non" aria-pressed="false">Non</button>'
            '</span></li>'
        )

    qhtml = []
    for qid in ec['q']:
        q = QPAR[qid]
        ici = [t for t in ec['qpoints'] if t.startswith(qid + ',')]
        ici_txt = ''
        if ici:
            ici_txt = '<p class="qici__ici">Ici, le choix a montre : ' + e(re.sub(r'^[QC][\d.]+, choix par défaut a : ', '', ici[0])) + '</p>'
        qhtml.append(
            f'<div class="qici"><p class="qici__tete"><a href="#{e(qid)}" class="qici__lien">{e(qid)}</a> {e(q["titre"])}</p>'
            f'{ici_txt}{boutons_question(q, "qi-" + ec["id"] + "-" + qid)}</div>'
        )

    premier, dernier = ec['nums'][0], ec['nums'][-1]
    plage = f'n° {premier}' if premier == dernier else f'n° {premier} à {dernier}'
    phrase = '' if ec['phrase'].startswith('Écran ou e-mail nouveau') else f'<p class="ecran__phrase">{e(ec["phrase"])}</p>'
    return (
        f'<article class="ecran ecran--{cls}{" ecran--paire" if ec["orig"] else ""}" id="{e(ec["id"])}" data-ecran="{e(ec["id"])}">'
        f'<header class="ecran__tete"><span class="marque marque--{cls}">{e(ec["marque"])}</span>'
        f'<h3>{e(ec["titre"])}</h3><span class="ecran__plage">{plage}</span>'
        f'<span class="ecran__etat" data-etat="{e(ec["id"])}">Sans réponse</span></header>'
        f'{phrase}'
        f'<div class="ecran__corps">{images}'
        f'<div class="ecran__reponses">'
        + (f'<p class="ici-image">Ici, seulement l’image : ses textes, leur place, son aspect. La règle se choisit avec {" et ".join(ec["q"])}, à côté ; inutile de répondre deux fois.</p>' if ec['q'] else '')
        + f'<p class="redessin" data-redessin="{e(ec["id"])}" hidden></p>'
        f'<ol class="points">{"".join(pts)}</ol>'
        f'<button type="button" class="tout-oui" data-tout-ecran="{e(ec["id"])}">Oui à tous les points de cet écran</button>'
        f'{"".join(qhtml)}'
        f'<label class="remarque"><span>Votre remarque sur cet écran (facultatif)</span>'
        f'<textarea rows="2" data-remarque="{e(ec["id"])}" id="rq-{e(ec["id"])}"></textarea></label>'
        '</div></div></article>'
    )


def bande_points():
    out = []
    for g in GROUPES:
        cases = ''.join(
            f'<a class="case" href="#p-{e(ec["id"])}--{k}" data-case="{e(ec["id"])}--{k}" title="n° {n}"><span class="sr">n° {n}</span></a>'
            for ec in g['ecrans'] for k, n in enumerate(ec['nums'])
        )
        nb = sum(len(ec['nums']) for ec in g['ecrans'])
        out.append(
            f'<div class="bande__groupe"><a class="bande__nom" href="#{e(g["id"])}">{e(g["titre"])} <span>{nb}</span></a>'
            f'<div class="bande__cases">{cases}</div></div>'
        )
    qcases = ''.join(
        f'<a class="case case--q" href="#{e(q["id"])}" data-qcase="{e(q["id"])}"><span>{e(q["id"][1:] if q["id"].startswith("Q") else q["id"])}</span></a>'
        for q in QUESTIONS
    )
    out.append(f'<div class="bande__groupe"><a class="bande__nom" href="#questions">Les {len(QUESTIONS)} questions <span>{len(QUESTIONS)}</span></a><div class="bande__cases bande__cases--q">{qcases}</div></div>')
    return ''.join(out)


def groupes_html():
    out = []
    for g in GROUPES:
        nb = sum(len(ec['nums']) for ec in g['ecrans'])
        out.append(
            f'<section class="groupe" id="{e(g["id"])}"><header class="groupe__tete"><h2>{e(g["titre"])}</h2>'
            f'<p class="groupe__compte"><span data-compte-groupe="{e(g["id"])}">0</span> sur {nb} points répondus · {len(g["ecrans"])} écrans</p>'
            f'<button type="button" class="tout-oui tout-oui--groupe" data-tout-groupe="{e(g["id"])}">Oui à tous les points sans réponse de ce groupe</button></header>'
            + ''.join(carte_ecran(ec) for ec in g['ecrans'])
            + '</section>'
        )
    return ''.join(out)


def nav_html():
    liens = ['<a href="#questions">Questions</a>']
    for g in GROUPES:
        court = g['titre'].split(' et ')[0] if len(g['titre']) > 26 else g['titre']
        liens.append(f'<a href="#{e(g["id"])}">{e(court)}</a>')
    liens.append('<a href="#resume">Résumé</a>')
    return ''.join(liens)


# Plan des points pour le script : groupe -> écrans -> ids, et numéros.
PLAN = {
    'groupes': [
        {'id': g['id'], 'ecrans': [{'id': ec['id'], 'q': ec['q'], 'pts': [f'{ec["id"]}--{k}' for k in range(len(ec['points']))], 'nums': ec['nums']} for ec in g['ecrans']]}
        for g in GROUPES
    ],
    'questions': [{'id': q['id'], 'lettres': [o['lettre'] for o in q['options']]} for q in QUESTIONS],
    'titres': {ec['id']: ec['titre'] for g in GROUPES for ec in g['ecrans']},
}
plan_json = json.dumps(PLAN, ensure_ascii=False).replace('<', '\\u003c')

modele = open('modele.html', encoding='utf-8').read()
page = (
    modele.replace('%%TOTAL%%', str(TOTAL))
    .replace('%%NB_ECRANS%%', str(NB_ECRANS))
    .replace('%%BANDE%%', bande_points())
    .replace('%%NAV%%', nav_html())
    .replace('%%QUESTIONS%%', ''.join(bloc_question(q) for q in QUESTIONS))
    .replace('%%GROUPES%%', groupes_html())
    .replace('%%PLAN%%', plan_json)
    .replace('%%NBQ%%', str(len(QUESTIONS)))
)
assert '%%' not in page
open('factures-de-frais.html', 'w', encoding='utf-8').write(page)
json.dump(FICHIERS, open('fichiers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('fichiers', len(FICHIERS))
print('points', TOTAL, 'écrans', NB_ECRANS, 'octets', len(page.encode('utf-8')))
