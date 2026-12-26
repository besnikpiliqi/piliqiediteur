import sys, os, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

AVANT = os.path.dirname(os.path.abspath(__file__)) + '/avant/'
NOMS = ['R14.1-piece-et-questions', 'N14.1-ventes-et-achats-piece-ouverte', 'R14.1-ticket-ouvert']
for n in NOMS:   # copie avant de changer (une seule fois)
    if not os.path.exists(AVANT + n + '.html'): shutil.copy(IM + n + '.html', AVANT + n + '.html')

LIGNE = '<li><b>Corrigé le 21/12/2026</b> · la fenêtre de la pièce suit la disposition de l’écran d’origine (cabinet-hors-des-etablissements.md l. 23).</li>'
def entete_bande(h):
    k = '<ul class="annotation__liste">'
    assert h.count(k) == 1
    return h.replace(k, k + LIGNE)

# ------------------------------------------------------------------ la pièce 0415 (rachat en question), pour le suivi
RB15 = dict(num='RB-NTE-2027-0415', bon='BR-2027-0415', date='05/11/2027', vendeur='Anaïs Bonnet', obj='Console de salon d’occasion', m=9800, ordre='2027-0415')
FIL15 = [('IB', 'Vous', '03/12 à 10:12', 'Le bon de rachat n° 0415 est resté sans papier signé. Pouvez-vous le retrouver ?'),
         ('TM', 'Troc Multimédia', '03/12 à 15:40 · <span class="petit13" style="display:inline">Réponse reçue</span>', 'Bon retrouvé, il est ajouté à la pièce.')]

def doc_rachat(r, etat_html):
    tab = table([('Désignation', 0), ('Qté', 1), ('Prix d’achat', 1), ('TVA', 1)], [[esc(r['obj']), '1', eur(r['m']), '—']])
    bon = ('<div class="d23__piece"><span class="d23__pic">%s</span><div><b>Bon de rachat n° %s</b>'
           '<p class="d23__mu">Signé par le vendeur, qui certifie être propriétaire de l’objet · %s</p>'
           '<p class="d23__mu">Pièce d’identité : carte nationale d’identité · Relevée au livre de police n° %s</p></div></div>'
           '<p class="d23__note">Le numéro de la pièce d’identité n’est pas lu par votre cabinet.</p>') % (svg(D_DOC, 22), r['bon'], r['date'], r['ordre'])
    return ('<div class="d23">' + entete(SOC_NTE, 'Rachat à un particulier', [mono(r['num']), '<p>Du %s</p>' % r['date']]) +
            '<p class="d23__tiers"><span>Vendeur, tel qu’écrit sur la pièce</span><b>%s</b></p>' % esc(r['vendeur']) + tab +
            '<div class="d23__pied"><span></span><div class="d23__tot"><p class="g" style="border-top:0;margin-top:0;padding-top:4px"><span>Total payé</span><b>%s</b></p></div></div>' % eur(r['m']) +
            bon + '</div>' + etat_html)

def remplacer_fenetre(h, nouvelle, debut='<div class="voile voile--centre">'):
    a = h.find(debut); assert a > 0 and h.count(debut) == 1
    fin = '</section></div></div></body></html>'
    assert h.endswith(fin)
    return h[:a] + nouvelle + '</div></body></html>'

# 1. R14.1-piece-et-questions
h = lire(AVANT + 'R14.1-piece-et-questions.html')
etat = '<p class="d23__etat">%s<span>%s</span><span>Réponse reçue</span></p>' % (pastille('q'), LECTURE)
corps = doc_rachat(RB15, etat) + fil(FIL15)
f = fenetre_doc('Rachat n° ' + RB15['num'], 'Troc Multimédia · novembre 2027 · lecture avec le bon de rachat', D_DOC, corps, pied_boutons('q'))
h = remplacer_fenetre(h, f)
h = unique(h, '</head>', CSS_DOC + '</head>')
h = entete_bande(h)
open(IM + 'R14.1-piece-et-questions.html', 'w', encoding='utf-8').write(h)

# 2. N14.1-ventes-et-achats-piece-ouverte (espace de l'expert-comptable déclaré : autres classes, mêmes données)
CSS_N = CSS_DOC.replace('var(--m1-accent-texte)', 'var(--ac-t)').replace('var(--m1-accent-fond)', 'var(--ac-s)') \
    .replace('var(--m1-att-fond)', 'var(--warn-s)').replace('var(--m1-att-texte)', 'var(--warn)').replace('var(--m1-ok-texte)', 'var(--ok)')
CSS_N = CSS_N[:CSS_N.find('.fenetre-doc{')] + '''.d23-mod{width:min(860px,100%)}
#app>.ov{padding-top:calc(7vh + 456px)}
@media (max-width:640px){#app>.ov{padding-top:calc(4vh + 874px)}}
.d23-mod .mb{padding:4px 16px 16px;display:grid;gap:14px}
.d23-mod .d23__etat .chip{margin:0}
.d23-mod .d23__q .av{display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--ac-s);color:var(--ac-t);font:700 10.5px/1 var(--f-b)}
.d23-mod .d23__q small{display:block}
''' + CSS_N[CSS_N.find('.d23{display:grid'):CSS_N.find('@media (max-width:640px)')] + '''@media (max-width:640px){
.d23{padding:10px}
.d23__tete{flex-direction:column;gap:10px}
.d23__droite{text-align:left}
.d23__pied{flex-direction:column;align-items:stretch}
.d23__pied .d23__tw{width:100%}
.d23__tot{min-width:0;width:100%}
.d23__pied .d23__t{min-width:0;width:100%}
.d23__t{font-size:12px;line-height:17px}
.d23__t th,.d23__t td{padding:5px 3px}
.d23__t th{white-space:normal}
}
</style>'''
CSS_N = '<style>\n' + CSS_N.replace('<style>', '', 1) if not CSS_N.startswith('<style>') else CSS_N
def chip_etat(e):
    return {'todo': '<span class="chip warn s">À traiter</span>', 'q': '<span class="chip qp s">Question au client</span>', 'ok': '<span class="chip ok s">Traitée</span>'}[e]
def fil_n(items):
    h = '<p class="d23__qt">Questions et réponses</p><ul class="d23__q">'
    for ini, auteur, quand, texte in items:
        h += '<li><span class="av">%s</span><span><b>%s</b> · %s<small>%s</small></span></li>' % (ini, esc(auteur), quand, esc(texte))
    return h + '</ul>'
h = lire(AVANT + 'N14.1-ventes-et-achats-piece-ouverte.html').rstrip('\n')
FIL15N = [('JP', 'Vous', '03/12 à 10:12', 'Le bon de rachat n° 0415 est resté sans papier signé. Pouvez-vous le retrouver ?'),
          ('TM', 'Troc Multimédia', '03/12 à 15:40 · <span class="muted" style="font-size:12.5px">Réponse reçue</span>', 'Bon retrouvé, il est ajouté à la pièce.')]
etat = '<p class="d23__etat">%s<span>%s</span><span>Réponse reçue</span></p>' % (chip_etat('q'), LECTURE)
corps = doc_rachat(RB15, etat).replace('Le numéro de la pièce d’identité n’est pas lu par votre cabinet.', 'Le numéro de la pièce d’identité n’est pas lu par votre espace.') + fil_n(FIL15N)
mod = ('<div class="ov"><div class="mod d23-mod" role="dialog" aria-modal="true" aria-label="Rachat n° %s"><div class="mh"><h2>Rachat n° %s</h2>'
       '<button class="ib" data-a="mclose" aria-label="Fermer">%s</button></div><div class="mb">%s</div>'
       '<div class="mf"><a class="b q" href="#">Poser une question</a><a class="b p" href="#">%sMarquer traitée</a><a class="b q" href="#">Fermer</a></div></div></div>') % (
       RB15['num'], RB15['num'], svg(D_X, 20), corps, svg(D_CHECK, 16))
a = h.find('<div class="ov">'); assert a > 0 and h.count('<div class="ov">') == 1
fin = '</div></div></div></div></body></html>'
assert h.endswith(fin), h[-80:]
h = h[:a] + mod + '</div></body></html>'
h = unique(h, '</head>', CSS_N + '</head>')
h = entete_bande(h)
open(IM + 'N14.1-ventes-et-achats-piece-ouverte.html', 'w', encoding='utf-8').write(h + '\n')

# 3. R14.1-ticket-ouvert
h = lire(AVANT + 'R14.1-ticket-ouvert.html')
lignes = [['CHG-USBC20', 'Chargeur 20 W', '1', eur(2490), taux_lab(20), eur(2490)]]
tab = table([('Réf.', 0), ('Article', 0), ('Qté', 1), ('PU TTC', 1), ('TVA', 1), ('Total TTC', 1)], lignes)
V = [(20, 2075, 415)]
corps = ('<div class="d23">' + entete(('SAS MOBILE EXPRESS', 'Paris 11e · Oberkampf', '112 rue Oberkampf, 75011 Paris'), 'Ticket', [mono('TK-PAR-2027-008971'), '<p>Le 02/11/2027 à 09:12</p>']) + tab +
         '<p class="d23__tiers"><span>Mode de paiement</span><b>Espèces</b></p>' + pied_taux(V, 2075, 415, 2490) + '</div>' + etat_ligne(None))
pied = '<div class="fenetre__pied">' + bouton('Télécharger le PDF', 'secondaire', D_DL) + bouton('Fermer') + '</div>'
f = fenetre_doc('Ticket TK-PAR-2027-008971', 'Clôture Z-PAR-2027-000228 · lecture seule', D_TICKET, corps, pied)
h = remplacer_fenetre(h, f)
h = unique(h, '</head>', CSS_DOC + '</head>')
h = entete_bande(h)
open(IM + 'R14.1-ticket-ouvert.html', 'w', encoding='utf-8').write(h)
print('corrigé', NOMS)
