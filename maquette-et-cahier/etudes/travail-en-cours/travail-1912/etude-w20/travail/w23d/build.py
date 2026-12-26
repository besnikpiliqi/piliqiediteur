import re, sys, os

EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
DEP = EC + '/images-module-14/R14.1-suivi-des-pieces.html'
src = open(DEP, encoding='utf-8').read()

SVG = ('<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
       'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>')
D_MAIL = 'M21.75 6.75v10.5a2.25 2.25 0 0 1-2.25 2.25h-15a2.25 2.25 0 0 1-2.25-2.25V6.75m19.5 0A2.25 2.25 0 0 0 19.5 4.5h-15a2.25 2.25 0 0 0-2.25 2.25m19.5 0v.243a2.25 2.25 0 0 1-1.07 1.916l-7.5 4.615a2.25 2.25 0 0 1-2.36 0L3.32 8.91a2.25 2.25 0 0 1-1.07-1.916V6.75'
D_X = 'M6 18 18 6M6 6l12 12'
D_SEND = 'M6 12 3.269 3.125A59.769 59.769 0 0 1 21.485 12 59.768 59.768 0 0 1 3.27 20.875L5.999 12Zm0 0h7.5'
D_CAL = 'M6.75 3v2.25M17.25 3v2.25M3 18.75V7.5a2.25 2.25 0 0 1 2.25-2.25h13.5A2.25 2.25 0 0 1 21 7.5v11.25m-18 0A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75m-18 0v-7.5A2.25 2.25 0 0 1 5.25 9h13.5A2.25 2.25 0 0 1 21 11.25v7.5'
D_CHECK = 'm4.5 12.75 6 6 9-13.5'
D_WARN = 'M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.007v.008H12v-.008Z'

CSS_NEW = """<style>
.date15{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:0 14px;border-radius:10px;background:var(--sf);box-shadow:inset 0 0 0 1px var(--m1-bord-etat);font:600 14px/20px var(--f-b);color:var(--tx)}
.date15 .i{width:16px;height:16px;color:var(--tx2)}
.qpiece{display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 10px;margin:0;padding:10px 12px;border-radius:10px;background:var(--m1-fond-doux);box-shadow:inset 0 0 0 1px var(--m1-bord-etat);font-size:14px;line-height:20px;color:var(--tx);min-width:0}
.qpiece b{font-weight:700}
.qpiece span{color:var(--tx2)}
.qpieces{display:grid;gap:6px;margin:0;padding:0;list-style:none}
.qtexte{height:auto;min-height:104px;padding:10px 12px;line-height:1.45;resize:vertical}
.qexige{color:var(--m1-dan-texte);font-weight:700}
.fenetre-q{width:min(560px,100%)}
.fenetre-q .fenetre__corps{padding:4px 0 6px}
@media (max-width:640px){.voile--centre:has(.fenetre-q){padding-top:24px}.fenetre-q{max-height:calc(100dvh - 48px);overflow-y:auto}}
</style>"""

PHRASE = 'Le client la reçoit dans son espace ; la pièce reste « Question au client » jusqu’à ce que vous la marquiez traitée.'

PIECE1 = ('F-2027-1011', 'Nantes · Talensac', '12/11/2027')
PIECES3 = [('DV-NTE-2027-0031', 'Nantes · Talensac', '08/11/2027'),
           ('RB-NTE-2027-0415', 'Nantes · Talensac', '05/11/2027'),
           ('RB-NTE-2027-0412', 'Nantes · Talensac', '02/11/2027')]
QUESTION_EX = 'Pouvez-vous nous envoyer le bon de livraison de cette facture ?'


def fenetre(plusieurs=False, manquant=False):
    if plusieurs:
        pieces = ('<ul class="qpieces" aria-label="Pièces choisies">' + ''.join(
            '<li class="qpiece"><b>%s</b><span>%s · %s</span></li>' % p for p in PIECES3) + '</ul>')
        intro = '<p class="petit13">Chaque pièce reçoit la même question.</p>'
    else:
        pieces = '<p class="qpiece"><b>%s</b><span>%s · %s</span></p>' % PIECE1
        intro = ''
    if manquant:
        champ = ('<div class="champ"><label class="champ__libelle" for="qt">Votre question <span class="qexige" aria-hidden="true">*</span></label>'
                 '<textarea class="champ__saisie champ__saisie--erreur qtexte" id="qt" rows="4" required aria-required="true" aria-invalid="true" aria-describedby="qt-err" placeholder="Ce que vous voulez demander au client…"></textarea>'
                 '<p class="champ__erreur" id="qt-err" role="alert">' + SVG % (16, 16, D_WARN) + 'Écrivez votre question.</p></div>')
    else:
        champ = ('<div class="champ"><label class="champ__libelle" for="qt">Votre question <span class="qexige" aria-hidden="true">*</span></label>'
                 '<textarea class="champ__saisie qtexte" id="qt" rows="4" required aria-required="true" placeholder="Ce que vous voulez demander au client…"></textarea></div>')
    date = ('<div class="champ"><label class="champ__libelle" for="dt">Réponse attendue le</label>'
            '<span class="date15" id="dt">' + SVG % (16, 16, D_CAL) + '10/12/2027</span>'
            '<p class="champ__aide">Proposée sept jours après aujourd’hui ; vous pouvez la changer.</p></div>')
    return ('<div class="voile voile--centre"><section class="fenetre fenetre-q" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
            '<div class="fenetre__tete"><span class="fenetre__icone">' + SVG % (22, 22, D_MAIL) + '</span>'
            '<div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Poser une question au client</h2></div>'
            '<button type="button" class="bouton-fermer" aria-label="Fermer">' + SVG % (20, 20, D_X) + '</button></div>'
            '<div class="fenetre__corps" style="display:grid;gap:14px">' + pieces + intro +
            '<p class="petit13">' + PHRASE + '</p>' + champ + date + '</div>'
            '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a>'
            '<a class="bouton bouton--principal" href="#">' + SVG % (18, 18, D_SEND) + 'Envoyer la question</a></div>'
            '</section></div>')


def marques_retirees(h):
    # retire les marques de travail du corps (hors bande)
    a = h.find('<aside class="annotation"')
    b = h.find('</aside>', a) + len('</aside>')
    head, aside, body = h[:a], h[a:b], h[b:]
    body = re.sub(r' data-etiquette="[^"]*"', '', body)
    return head + aside + body


def bande(h, items):
    a = h.find('<ul class="annotation__liste">')
    b = h.find('</ul>', a)
    return h[:a] + '<ul class="annotation__liste">' + ''.join('<li>%s</li>' % i for i in items) + h[b:]


def unique(h, old, new):
    assert h.count(old) == 1, (h.count(old), old[:80])
    return h.replace(old, new)


def base(titre, items):
    h = src
    h = unique(h, '<title>Ventes et achats · suivi des pièces</title>', '<title>%s · PILIQI</title>' % titre)
    h = marques_retirees(h)
    h = bande(h, items)
    h = unique(h, '</head>', CSS_NEW + '</head>')
    return h


def ajouter_fenetre(h, f):
    marque = '</main></div></div></body></html>'
    assert h.count(marque) == 1
    return h.replace(marque, '</main></div>' + f + '</div></body></html>')


NOUVEAU = '<b class="marque marque--nouveau">Nouvel écran</b>'
R23 = 'cabinet-hors-des-etablissements.md l. 23'
R29 = 'cabinet-hors-des-etablissements.md l. 29'
JETON = 'demandes-repetees.md l. 24'

pages = {}

# 1 : fenêtre
items = [
    NOUVEAU + ' · Poser une question au client : la fenêtre que « Question » ouvre aussitôt sur la pièce F-2027-1011 (facture d’achat À traiter du suivi de novembre 2027), champ vide, date de réponse proposée (' + R23 + ').',
    '<b>Ajout</b> · Pièce visée (numéro, établissement, date), phrase « ' + PHRASE + ' », « Votre question » exigée (astérisque), « Réponse attendue le » proposée sept jours après le jour de la question (03/12/2027 → 10/12/2027), que l’auteur change, « Envoyer la question » et « Annuler » (' + R23 + ').',
    '<b>Ajout</b> · La pièce reste « Question » jusqu’à ce que le cabinet la marque « Traitée », même après la réponse du client (' + R29 + ').',
    '<b>Ajout</b> · « Envoyer la question » porte un jeton unique, lié au contenu de la demande, et s’inscrit au journal d’audit de la société de la pièce, au nom du compte du cabinet (' + JETON + ').',
]
pages['R14.1-fenetre-poser-une-question'] = ajouter_fenetre(base('Poser une question au client', items), fenetre())

# 2 : texte manquant
items = [
    NOUVEAU + ' · Poser une question au client, texte manquant : après « Envoyer la question » sans texte, le champ « Votre question » passe en rouge et « Écrivez votre question. » s’affiche dessous (' + R23 + ').',
    '<b>Ajout</b> · Ce contrôle se fait dans la page, sans appel au serveur : rien ne s’envoie, aucun jeton n’est pris, la fenêtre reste ouverte (ecrans.md l. 26 ; ' + JETON + ').',
    '<b>Ajout</b> · Même fenêtre qu’à l’ouverture : pièce, phrase, « Réponse attendue le » proposée le 10/12/2027, « Annuler » (' + R23 + ').',
]
pages['R14.1-fenetre-poser-une-question-texte-manquant'] = ajouter_fenetre(base('Poser une question au client · texte manquant', items), fenetre(manquant=True))

# 3 : plusieurs pièces
items = [
    NOUVEAU + ' · Poser une question au client, sur plusieurs pièces : la fenêtre ouverte par « Poser une question » sur les trois pièces choisies, qui listent chacune leur numéro, leur établissement et leur date, et reçoivent la même question (' + R23 + ').',
    '<b>Ajout</b> · « Chaque pièce reçoit la même question. » puis la phrase de la règle, « Votre question » exigée, « Réponse attendue le » proposée au 10/12/2027, « Envoyer la question » et « Annuler » (' + R23 + ').',
    '<b>Ajout</b> · Chaque pièce posée reste « Question » jusqu’à ce que le cabinet la marque « Traitée » (' + R29 + ').',
    '<b>Ajout</b> · « Envoyer la question » porte un jeton unique, lié au contenu de la demande, et s’inscrit au journal d’audit de la société de chaque pièce (' + JETON + ').',
]
pages['R14.1-fenetre-poser-une-question-plusieurs'] = ajouter_fenetre(base('Poser une question au client · plusieurs pièces', items), fenetre(plusieurs=True))

# 4 : après
h = base('Question envoyée au client', [
    NOUVEAU + ' · Suivi des pièces après l’envoi de la question : F-2027-1011 passe « Question au client », la question se lit sous elle, « Traitée » reste son seul geste, les nombres des onglets suivent et le message « Question envoyée au client. » s’affiche (' + R23 + ').',
    '<b>Ajout</b> · « À traiter » passe de 4 à 3, « Questions au client » de 1 à 2, « Toutes » reste à 7 (' + R23 + ').',
    '<b>Ajout</b> · La pièce reste « Question au client » jusqu’à ce que le cabinet la marque « Traitée », même après la réponse du client ; sa réponse viendra sous la question (' + R29 + ').',
    '<b>Ajout</b> · Le client est prévenu par la cloche et par un e-mail sans texte ; il lit la question sur la fiche de la pièce (echanges-cabinet-client.md l. 18 et l. 26). Le geste a porté son jeton unique et laissé son entrée au journal d’audit (' + JETON + ').',
])
# onglet « Suivi des pièces » : 4 -> 3
m = re.search(r'(Suivi des pièces<small>)4(</small>)', h)
assert m and len(re.findall(r'Suivi des pièces<small>4</small>', h)) == 1
h = h.replace('Suivi des pièces<small>4</small>', 'Suivi des pièces<small>3</small>')
h = unique(h, 'À traiter<span class="n">4</span>', 'À traiter<span class="n">3</span>')
h = unique(h, 'Questions au client<span class="n">1</span>', 'Questions au client<span class="n">2</span>')
# la ligne F-2027-1011
i = h.find('aria-label="Sélectionner F-2027-1011"')
assert i > 0
li0 = h.rfind('<li class="cpt-it todo">', 0, i)
li1 = h.find('</li>', i) + 5
li = h[li0:li1]
li = li.replace('<li class="cpt-it todo">', '<li class="cpt-it q">', 1)
assert li.count('<span class="chip warn s">À traiter</span>') == 1
li = li.replace('<span class="chip warn s">À traiter</span>', '<span class="chip qp s">Question au client</span>')
# gestes : « Traitée » seul
j0 = li.find('<span class="cpt-ac">')
ac = li[j0:]
k = ac.find('<button type="button" class="fi-btn gray sm">' , ac.find('Traitée</button>'))
assert 'Question</button>' in ac
btn_q_start = ac.rfind('<button', 0, ac.find('Question</button>'))
ac2 = ac[:btn_q_start] + ac[ac.find('Question</button>') + len('Question</button>'):]
li = li[:j0] + ac2
qq = ('<p class="cpt-qq">' + SVG % (14, 14, D_MAIL) +
      'Question posée le 03/12 : « ' + QUESTION_EX + ' » · Réponse attendue le 10/12</p>')
anchor = '</p></div><span class="cpt-m">'
assert li.count(anchor) == 1
li = li.replace(anchor, '</p>' + qq + '</div><span class="cpt-m">')
h = h[:li0] + li + h[li1:]
# message bref sous le titre de la carte
anchor = '<div class="cpt-hd">'
assert h.count(anchor) == 1
h = h.replace(anchor, '<div class="alerte alerte--ok" role="status">' + SVG % (20, 20, D_CHECK) + '<div class="alerte__texte"><p>Question envoyée au client.</p></div></div>' + anchor)
pages['R14.1-fenetre-poser-une-question-apres'] = h

if __name__ == '__main__':
    for nom, contenu in pages.items():
        p = EC + '/images-module-14/' + nom + '.html'
        if os.path.exists(p) and '--force' not in sys.argv:
            print('existe déjà', p); continue
        open(p, 'w', encoding='utf-8').write(contenu)
        print('écrit', nom, len(contenu))
