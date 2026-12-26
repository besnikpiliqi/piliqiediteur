"""Essai du dessin W1, sur la copie hors de la maquette (etude-w/essai-dessin/depot) : la page à part de E5.6-fiche-achat reçoit
ses trois changements du plan W (Z009, Z010, Z011) et leurs lignes de bande ; puis l'écran nouveau N5.10-noter-le-paiement-vide se
crée depuis elle (bande vidée, « Nouvel écran · … », une ligne par changement, fenêtre « Noter le paiement »).

Usage : python3 -I changer_w1_essai.py <dossier en-cours de la copie>
"""
import html
import json
import os
import re
import sys

EC = sys.argv[1].rstrip('/') + '/'
if '/etude-w/essai-dessin/' not in os.path.abspath(EC) + '/':
    raise SystemExit('essai : seulement dans etude-w/essai-dessin/')
PLAN = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w/plan.json', encoding='utf-8'))
T = {x['page']: x for xs in PLAN['lots'].values() for x in xs}
FICHE = 'images-module-1d/images-module-05-E5.6-fiche-achat.html'
N510 = 'images-module-05/N5.10-noter-le-paiement-vide.html'


def une_fois(t, avant, apres):
    if t.count(avant) != 1:
        raise SystemExit('introuvable ou en double : ' + avant[:80])
    return t.replace(avant, apres)


def li(bande):
    etiquette, reste = bande.split(' · ', 1)
    return '<li><b>%s</b> · %s</li>' % (html.escape(etiquette, quote=False), html.escape(reste, quote=False))


t = open(EC + FICHE, encoding='utf-8').read()
t = une_fois(t, '<div><dt>Date de la facture du fournisseur</dt><dd>13/11/2027</dd></div>',
             '<div><dt>Date de la facture du fournisseur</dt><dd>13/11/2027</dd></div><div><dt>Échéance</dt><dd>13/12/2027</dd></div>')
t = une_fois(t, '<div class="ajout ajout--sans-marge" data-etiquette="Ajout"><dt>Total après avoirs fournisseur</dt><dd>1 037,71 €</dd></div>',
             '<div class="ajout ajout--sans-marge" data-etiquette="Ajout"><dt>Total après avoirs fournisseur</dt><dd>1 037,71 €</dd></div>'
             '<div><dt>Restant à payer</dt><dd><b>864,76 €</b> <details class="bulle-i bulle-i--vers-la-gauche"><summary class="bulle-i__bouton" '
             'aria-label="À propos du restant à payer">i</summary><div class="bulle-i__texte" role="note">Ce que demande la facture du '
             'fournisseur : son HT, la TVA étant autoliquidée, net de ses avoirs fournisseur (926,62 € − 61,86 €).</div></details></dd></div>')
t = une_fois(t, '<button class="fi-btn gray" data-a="avfnew" data-id="ac2" type="button">Créer un avoir fournisseur</button>',
             '<button class="fi-btn gray" data-a="avfnew" data-id="ac2" type="button">Créer un avoir fournisseur</button>'
             '<button class="fi-btn gray" data-a="achpay" data-id="ac2" type="button">Noter le paiement</button>')
fin_bande = '</ul></aside>'
t = une_fois(t, fin_bande, ''.join(li(c['bande']) for c in T[FICHE]['changements']) + fin_bande)
open(EC + FICHE, 'w', encoding='utf-8').write(t)

# écran nouveau : recopie de la page de départ après ses changements, bande vidée puis réécrite
n = t
m = re.search(r'(<ul class="annotation__liste">)(.*?)(</ul></aside>)', n, re.S)
x = T[N510]
premiere = re.search(r'« Nouvel écran · (.*?) »,', x['facon_texte']).group(1)
lignes = '<li><b class="marque marque--nouveau">Nouvel écran</b> · %s</li>' % html.escape(premiere, quote=False)
lignes += ''.join(li(c['bande']) for c in x['changements'])
n = n[:m.start(2)] + lignes + n[m.end(2):]
n = re.sub(r'<title>.*?</title>', '<title>N5.10 · Noter le paiement (vide) · PILIQI</title>', n, count=1, flags=re.S)
fenetre = ('<div style="position:fixed;inset:0;z-index:60;display:grid;place-items:center;background:rgb(15 23 42 / .5)">'
           '<section role="dialog" aria-modal="true" aria-labelledby="t-np" style="box-sizing:border-box;width:min(520px,calc(100% - 32px));'
           'padding:20px;border-radius:12px;background:var(--sf);color:var(--tx);box-shadow:0 10px 30px rgb(0 0 0 / .25)">'
           '<h2 id="t-np" style="margin:0 0 4px;font-size:18px">Noter le paiement</h2>'
           '<p style="margin:0 0 16px;color:var(--tx2)">ACH-MTR-2027-000088 · Mobilteile Großhandel GmbH</p>'
           '<p style="margin:0 0 16px"><b>Restant à payer 864,76 €</b></p>'
           '<label for="np-date" style="display:block;font-weight:600;margin:0 0 4px">Date du paiement</label>'
           '<input id="np-date" type="text" inputmode="numeric" placeholder="jj/mm/aaaa" style="box-sizing:border-box;width:100%;'
           'padding:8px 10px;border:1px solid var(--m1-bord-etat);border-radius:8px;background:var(--bg);color:var(--tx)">'
           '<fieldset style="border:0;margin:16px 0 0;padding:0"><legend style="font-weight:600;margin:0 0 4px">Mode</legend>'
           + ''.join('<label style="display:block;margin:4px 0"><input type="radio" name="np-mode"> %s</label>' % m_
                     for m_ in ('Virement', 'Prélèvement', 'Chèque', 'Carte')) +
           '</fieldset><div style="display:flex;justify-content:flex-end;gap:8px;margin-top:20px">'
           '<button class="fi-btn gray" type="button">Annuler</button><button class="fi-btn" type="button">Noter le paiement</button>'
           '</div></section></div>')
n = une_fois(n, '</body>', fenetre + '</body>')
os.makedirs(os.path.dirname(EC + N510), exist_ok=True)
open(EC + N510, 'w', encoding='utf-8').write(n)
print('écrit :', FICHE, '(3 changements)', 'et', N510)
