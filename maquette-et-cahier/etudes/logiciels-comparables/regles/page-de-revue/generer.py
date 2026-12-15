"""Page de revue « Fonctions des logiciels comparables » : l'état des 26 fonctions QL, ce que la relecture
a changé, et les 16 questions (réponses dans la base de la page, collections questions et remarques).
Usage : python3 -I generer.py (écrit fonctions-ql.html)."""
import html
import json
import re

R = '/tmp/claude-0/s/776445562285/scratchpad/'
ICI = R + 'page-ql/'
QTXT = open(R + 'comparaison/logiciels/regles/questions-ql.txt', encoding='utf-8').read()
PROP = open(R + 'comparaison/logiciels/propositions.md', encoding='utf-8').read()
CSS = open(ICI + '_css.txt', encoding='utf-8').read()
JS = open(ICI + '_js.txt', encoding='utf-8').read()


def e(t):
    return html.escape(str(t), quote=True)


def inline(t):
    t = e(t.replace('`', ''))
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)


def questions(texte, attendus):
    res = []
    for bloc in re.split(r'(?:^|\n)### ', texte)[1:]:
        tete, _, corps = bloc.partition('\n')
        qid, _, titre = tete.partition(' · ')
        paras, opts = [], []
        for l in corps.strip().split('\n'):
            l = l.strip()
            if not l:
                continue
            m = re.match(r'- \*\*([abcd])\b[^*]*\*\* : (.*)$', l)
            if m:
                opts.append((m.group(1), m.group(2)))
            elif opts:
                raise SystemExit('paragraphe après les options : ' + qid)
            else:
                paras.append(l)
        if len(opts) < 2 or [o for o, _ in opts] != list('abcd'[:len(opts)]):
            raise SystemExit('options de ' + qid)
        if 'option recommandée' not in tete + corps.split('\n- **a')[1].split('\n')[0]:
            raise SystemExit('option a sans la mention : ' + qid)
        res.append({'id': qid.strip(), 'titre': titre.strip(), 'paras': paras, 'opts': opts})
    if [q['id'] for q in res] != attendus:
        raise SystemExit('questions attendues : ' + ', '.join(attendus) + ' ; lues : ' + ', '.join(q['id'] for q in res))
    return res


ATTENDUS = ['QL1.1', 'QL3.1', 'QL4.1'] + ['QL6.%d' % n for n in range(1, 10)] + ['QL8.1', 'QL8.2', 'QL8.3', 'QL16.1']
QS = questions(QTXT, ATTENDUS)

# Les 26 fonctions, titres lus dans l'étude.
TITRES = {}
for m in re.finditer(r'^### (QL[0-9]+) · (.+)$', PROP, re.M):
    TITRES[m.group(1)] = m.group(2).strip()
assert sorted(TITRES, key=lambda k: int(k[2:])) == ['QL%d' % n for n in range(1, 27)], sorted(TITRES)

FAIT = {
    'QL1': 'Un modèle prépare le brouillon à chaque date prévue ; l’établissement le relit et l’émet. Rien ne s’émet seul.',
    'QL2': 'Les tailles et couleurs d’un même article se regroupent sous un modèle ; chaque déclinaison reste une fiche.',
    'QL3': 'Treize semaines d’entrées et de sorties déjà connues ; échéance et « Noter le paiement » des factures d’achat.',
    'QL4': 'Une commande au fournisseur, proposée depuis le stock bas, puis reprise dans la facture d’achat.',
    'QL5': 'Le logo de l’établissement sur ses PDF A4 et sur la page du lien d’un devis.',
    'QL6': 'Les trajets avec son véhicule, remboursés au barème kilométrique, le véhicule et sa carte grise dans le profil.',
    'QL7': 'Un bon de livraison imprimé, sans prix ni numéro, signé par le client sur papier.',
    'QL8': 'Une remise proposée quand un client atteint son seuil d’achats HT.',
    'QL9': 'L’aide publique, une page par geste, ouverte depuis la bulle « i » d’un écran.',
    'QL10': '« Écrire à l’éditeur » dans le menu du compte, sans aucune donnée de la société.',
    'QL11': 'Le paiement d’une facture par un lien, avec Stripe : vos questions QP1 à QP3 sont sur la page des formules.',
}
ETATS = {}
for n in range(1, 27):
    k = 'QL%d' % n
    if n <= 11:
        ETATS[k] = 'fait'
    elif k == 'QL16':
        ETATS[k] = 'retire'
    else:
        ETATS[k] = 'ecarte'
assert sum(1 for v in ETATS.values() if v == 'fait') == 11
assert sum(1 for v in ETATS.values() if v == 'ecarte') == 14

LIB = {'fait': 'Retenue, dans les règles', 'retire': 'Retirée par la relecture (QL16.1)', 'ecarte': 'Écartée par vous le 15/12/2026'}


def tuiles():
    out = []
    for n in range(1, 27):
        k = 'QL%d' % n
        s = ETATS[k]
        out.append('<li class="t t--%s"><span class="t__id">%s</span><span class="t__nom">%s</span><span class="t__etat">%s</span></li>' % (
            s, e(k), e(TITRES[k]), e(LIB[s])))
    return ''.join(out)


def faites():
    return ''.join('<li><b>%s · %s</b><span>%s</span></li>' % (e(k), e(TITRES[k]), e(FAIT[k])) for k in FAIT)


def bloc_questions(liste):
    out = []
    for q in liste:
        paras = ''.join('<p>%s</p>' % inline(p) for p in q['paras'])
        opts = []
        for lettre, texte in q['opts']:
            rec = lettre == 'a'
            opts.append(
                '<button type="button" class="opt%s" data-q="%s" data-l="%s" aria-pressed="false">'
                '<span class="lettre">%s</span><span class="otexte">%s%s</span></button>' % (
                    ' rec' if rec else '', e(q['id']), lettre, lettre,
                    '<span class="badge">Recommandée, appliquée sans réponse</span>' if rec else '', inline(texte)))
        out.append(
            '<article class="q" id="%s"><header class="q__tete"><span class="q__id">%s</span><h3>%s</h3>'
            '<span class="q__etat" data-etat="%s">Sans réponse : a s’applique</span></header>'
            '<div class="q__corps">%s</div><div class="opts" role="group" aria-label="Options de %s">%s</div>'
            '<label class="rq"><span>Remarque (facultative)</span><textarea id="rq-%s" data-rq="%s" rows="2" '
            'placeholder="Écrivez ici ce que vous voulez changer"></textarea></label></article>' % (
                e(q['id']), e(q['id']), e(q['titre']), e(q['id']), paras, e(q['id']), ''.join(opts), e(q['id']), e(q['id'])))
    return ''.join(out)


GROUPES = [
    ('Factures répétées (QL1)', ['QL1.1']),
    ('Paiement d’un achat (QL3)', ['QL3.1']),
    ('Commande au fournisseur (QL4)', ['QL4.1']),
    ('Indemnités kilométriques (QL6)', ['QL6.%d' % n for n in range(1, 10)]),
    ('Remise de fidélité (QL8)', ['QL8.1', 'QL8.2', 'QL8.3']),
    ('Ouverture du lien d’un devis (QL16)', ['QL16.1']),
]


def toutes_questions():
    par_id = {q['id']: q for q in QS}
    out = []
    for titre, ids in GROUPES:
        out.append('<h3 class="groupe">%s</h3>' % e(titre))
        out.append(bloc_questions([par_id[i] for i in ids]))
    assert sum(len(i) for _, i in GROUPES) == len(QS)
    return ''.join(out)


def nav_questions():
    return ''.join('<a href="#%s" data-nav="%s">%s</a>' % (e(q['id']), e(q['id']), e(q['id'])) for q in QS)


plan = {'questions': [{'id': q['id'], 'titre': q['titre'], 'opts': [l for l, _ in q['opts']]} for q in QS]}

MODELE = '''<title>Fonctions des logiciels comparables</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
/* VOICE work : un relevé de décisions que l'éditeur relit et tranche
   IDEA le tableau d'affichage d'un atelier : 26 fiches épinglées, chacune avec son état
   PICTURE la grille des 26 fonctions, colorée par état (retenue, retirée, écartée)
   COLOUR fond blanc, encre vert-noir, vert PILIQI pour retenu, ambre pour retiré, gris pour écarté
   TYPE IBM Plex Sans
   LAYOUT titre et décompte en haut, la grille pleine largeur dessous ; au téléphone titre, décompte, grille */
%%CSS%%
.decompte{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.decompte > div{border-top:5px solid;padding-top:8px;min-width:0}
.decompte .df{border-color:var(--ac)} .decompte .dr{border-color:var(--warn)} .decompte .de{border-color:var(--ink2)}
.decompte b{display:block;font-size:clamp(30px,4vw,44px);font-weight:700;letter-spacing:-.03em;font-variant-numeric:tabular-nums;line-height:1}
.decompte span{display:block;font-size:14px;color:var(--ink2);margin-top:4px}
.grille26{list-style:none;padding:0;margin:22px 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:8px}
.t{display:flex;flex-direction:column;gap:3px;padding:10px 12px;border-radius:10px;border:1.5px solid var(--ln);border-left-width:6px;min-width:0}
.t--fait{border-left-color:var(--ac);background:var(--ac-s)}
.t--retire{border-left-color:var(--warn);background:var(--warn-s)}
.t--ecarte{border-left-color:var(--ln);color:var(--ink2)}
.t__id{font-weight:700;font-size:13px;font-variant-numeric:tabular-nums}
.t--fait .t__id{color:var(--ac)} .t--retire .t__id{color:var(--warn)}
.t__nom{font-size:15px;font-weight:600;line-height:1.3}
.t--ecarte .t__nom{font-weight:500}
.t__etat{font-size:13px}
.faites{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.faites li{display:grid;gap:2px}
.faites span{color:var(--ink2);font-size:15px}
.chg{margin:0;padding-left:20px} .chg li{margin-bottom:8px}
h3.groupe{font-size:22px;margin-top:30px}
</style>

<div class="page">
  <header class="tete">
    <div>
      <div class="tete__sur">Logiciels comparables · revue du 15/12/2026</div>
      <h1>Onze fonctions reprises, chacune relue contre vos règles et la loi</h1>
      <p class="tete__intro">J’ai lu ce que font les logiciels comme PILIQI, sans rien copier. Vous avez gardé le paiement par Stripe et écarté le reste de la liste « pas maintenant ». Les dix autres fonctions retenues sont écrites dans les règles, après une relecture indépendante. Sans réponse de votre part, l’option a de chaque question s’applique.</p>
    </div>
    <div>
      <div class="decompte">
        <div class="df"><b>11</b><span>retenues</span></div>
        <div class="dr"><b>1</b><span>retirée par la relecture</span></div>
        <div class="de"><b>14</b><span>écartées par vous</span></div>
      </div>
      <div class="etat-base">
        <span class="statut" id="statut" data-s="attente">Lecture des réponses…</span>
        <span class="compte"><b id="c-rep">0</b> question répondue sur %%NQ%%</span>
      </div>
    </div>
  </header>

  <ul class="grille26" aria-label="Les 26 fonctions et leur état">%%TUILES%%</ul>

  <section class="deux" aria-labelledby="t-faites">
    <div>
      <h2 id="t-faites">Ce que font les fonctions retenues</h2>
      <ul class="faites">%%FAITES%%</ul>
    </div>
    <div>
      <h2>Ce que la relecture a changé</h2>
      <ul class="chg">
        <li>Une facture répétée pour une période passée part dès la fin de la période, pas « au plus tard à sa fin ».</li>
        <li>La tâche qui prépare les brouillons passe toutes les heures, au calendrier de chaque établissement ; un brouillon supprimé ne revient pas.</li>
        <li>Les achats à payer se lisent dans une table de totaux, jamais document par document, comme le veut votre décision sur la vitesse.</li>
        <li>« Noter le paiement » refuse les espèces, et la banque confirme ensuite la mention.</li>
        <li>Le cumul des kilomètres suit l’immatriculation : un véhicule remplacé ne fait pas payer deux fois le début du barème.</li>
        <li>Un demi-centime s’arrondit au centime supérieur, comme partout dans PILIQI.</li>
        <li>« Lien ouvert le … » est retiré : vos règles ne mesurent aucune ouverture, et la loi demanderait l’accord du client (QL16.1).</li>
      </ul>
      <p class="note-bas">31 lignes ajoutées dans 15 fichiers de règles : les 30 lignes relues, et celle qui ôte « Lien ouvert le … » des formules. Aucune ligne existante n’est réécrite ; chaque fichier reste sous 40 000 caractères.</p>
    </div>
  </section>

  <section aria-labelledby="t-questions">
    <h2 id="t-questions">Vos %%NQ%% questions</h2>
    <p style="max-width:78ch">Touchez une option pour la choisir, touchez-la de nouveau pour revenir à l’option a. Votre choix s’enregistre sur cette page et je le lis à chaque tour.</p>
    <nav class="qnav" aria-label="Aller à une question">%%NAVQ%%</nav>
    %%QUESTIONS%%
    <div class="resume" aria-labelledby="t-resume">
      <h3 id="t-resume" style="margin-bottom:8px">Résumé de vos réponses</h3>
      <pre id="resume-texte">Aucune réponse : les options a s’appliquent.</pre>
      <button type="button" class="bouton" id="copier">Copier le résumé</button> <span id="copie-etat" class="note-bas"></span>
    </div>
  </section>

  <section class="suite" aria-labelledby="t-suite">
    <h2 id="t-suite">Ce qui suit</h2>
    <p style="max-width:78ch">Les écrans de ces fonctions se dessinent après les lots du plan U, qui corrigent d’abord toute la maquette : environ 25 écrans nouveaux et 25 pages à compléter, chacune montrée « Tel qu’il est » à côté de « Ce que je vais faire ». Les pages de l’aide publique se font avec le site public, idées puis image acceptées par vous.</p>
  </section>
</div>

<script type="application/json" id="plan">%%PLAN%%</script>
%%JS%%
'''

page = (MODELE
        .replace('%%CSS%%', CSS)
        .replace('%%JS%%', JS)
        .replace('%%TUILES%%', tuiles())
        .replace('%%FAITES%%', faites())
        .replace('%%QUESTIONS%%', toutes_questions())
        .replace('%%NQ%%', str(len(QS)))
        .replace('%%NAVQ%%', nav_questions())
        .replace('%%PLAN%%', json.dumps(plan, ensure_ascii=False).replace('<', '\\u003c')))
reste = re.findall(r'%%[A-Z_]+%%', page)
if reste:
    raise SystemExit('marques restantes : ' + ', '.join(reste))
open(ICI + 'fonctions-ql.html', 'w', encoding='utf-8').write(page)
print('ok', len(page), 'questions', len(QS))
