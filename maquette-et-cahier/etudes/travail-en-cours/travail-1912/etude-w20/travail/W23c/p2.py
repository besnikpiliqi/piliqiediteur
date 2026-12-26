import re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W23c')
from lib import *

PAGE = EC + 'images-module-17/R17.1-tva-a-preparer.html'
av = open(T + 'avant/R17.1-tva-a-preparer.html', encoding='utf-8').read()
tete, queue = decouper(av, '<div class="bandeau">')
assert tete.endswith('</p>'), tete[-80:]

c = contenu_modele('modele-tva-cabinet.html', '<div class="pc-credit-haut">')
c = c.replace('\u202f', ' ').replace('\xa0', '&nbsp;')
N = '&nbsp;'

# --- en-tête de la CA3 : échéance « vers le JJ » et sa bulle (declaration-de-tva.md l. 34)
BULLE = ('<details class="bulle-i"><summary class="bulle-i__bouton" aria-label="Explication : échéance de la CA3">i</summary>'
         '<div class="bulle-i__texte" role="note"><p>La date exacte change selon les mois : vérifiez-la dans votre espace professionnel sur impots.gouv.fr.</p>'
         '<p>Sans jour saisi par la société : « à la date de votre espace professionnel sur impots.gouv.fr ».</p></div></details>')
c = sub(c, '<p class="sub">novembre 2027 · échéance le mardi 21 décembre 2027</p>', '<p class="sub">novembre 2027 · échéance vers le 21 décembre 2027 ' + BULLE + '</p>')

# --- tuiles : mots et montants de la page
i = c.index('<div class="tiles">'); j = c.index('<ol class="steps">')
tuiles = ('<div class="tiles">'
  '<div class="tile "><div class="tl">TVA de la période</div><div class="tv">7 854,70' + N + '€</div><div class="ts">À payer · ventes, achats et charges validés</div></div>'
  '<div class="tile warn"><div class="tl">Estimation avec les charges à valider</div><div class="tv">7 361,90' + N + '€</div><div class="ts">5' + N + 'charges à valider · leur TVA n’entre dans la déclaration qu’une fois validées</div></div>'
  '<div class="tile warn"><div class="tl">État de la déclaration</div><div class="tv">À préparer</div><div class="ts">Circuit en six étapes</div></div>'
  '<div class="tile "><div class="tl">Échéance</div><div class="tv">vers le 21</div><div class="ts">décembre 2027 · dans 18' + N + 'jours</div></div>'
  '</div>')
c = c[:i] + tuiles + c[j:]
# --- étapes : qui prépare
c = sub(c, '<span class="sl">À préparer</span>', '<span class="sl">À préparer<small class="blk muted">Par Inès B. ou Paul R.</small></span>')
# --- bandeau « charges à valider » et gestes du cabinet
i = c.index('<div class="co warn">'); j = c.index('<div class="acts">')
svg_co = re.search(r'<div class="co warn">(<svg.*?</svg>)', c[i:j], re.S).group(1)
co = ('<div class="co warn">' + svg_co + '<div class="cot"><b>5' + N + 'charges de la période sont à valider.</b>'
      '<p>Leur TVA n’entre dans la déclaration qu’une fois validées : validez-les avant de préparer, ou préparez maintenant ; la déclaration se recalcule si un montant change avant la télétransmission.</p></div></div>')
c = c[:i] + co + c[j:]
# gestes : préparer, puis voir les charges à valider
i = c.index('<div class="acts">'); j = c.index('<div class="grid g2w">')
acts = c[i:j]
assert acts.endswith('</button></div>')
voir = '<button type="button" class="b q" data-a="go" data-r="{&quot;v&quot;:&quot;dos&quot;,&quot;d&quot;:&quot;0427&quot;,&quot;t&quot;:&quot;charges&quot;}">Voir les charges à valider</button>'
c = c[:i] + acts[:-len('</div>')] + voir + '</div>' + c[j:]

# --- carte de la CA3 : titre de la page, lignes en euros entiers (declaration-de-tva.md l. 68)
c = sub(c, '<h3>Déclaration CA3 · calculée en direct depuis la comptabilité</h3>', '<h3>TVA de la période, calculée par PILIQI sur les ventes et les charges enregistrées</h3>')
i = c.index('<table class="t ca3">'); j = c.index('</table>', i)
t = c[i:j]
for a, b in [('71 430,00&nbsp;€', '71 430&nbsp;€'), ('14 286,00&nbsp;€', '14 286&nbsp;€'), ('3 700,00&nbsp;€', '3 700&nbsp;€'), ('2 731,30&nbsp;€', '2 731&nbsp;€'),
             ('0,00&nbsp;€', '0&nbsp;€'), ('6 431,30&nbsp;€', '6 431&nbsp;€'), ('7 854,70&nbsp;€', '7 855&nbsp;€')]:
    assert a in t, a
    t = t.replace(a, b)
t = sub(t, 'Prélevé sur le compte de la société à l’échéance.', 'Payé par le télérèglement joint à la déclaration, sur le compte que J. Morel choisira dans son accord.')
c = c[:i] + t + c[j:]
# --- « Comment ce montant est calculé » : les lignes de la page (sans achats de marchandises)
i = c.index('<ul class="kv vb">'); j = c.index('</ul>', i) + 5
kv = ('<ul class="kv vb"><li class=""><span>TVA collectée à 20 %</span><b>14 286,00' + N + '€</b></li>'
      '<li class="sub"><span>= TVA due</span><b>14 286,00' + N + '€</b></li>'
      '<li class=""><span>− TVA récupérée sur les charges<small class="blk muted">Charges validées par le cabinet, règles de récupération appliquées</small></span><b>2 731,30' + N + '€</b></li>'
      '<li class=""><span>− TVA récupérée sur les investissements</span><b>3 700,00' + N + '€</b></li>'
      '<li class="tot"><span>= TVA à payer</span><b>7 854,70' + N + '€</b></li></ul>')
c = c[:i] + kv + c[j:]
c = sub(c, ' Chiffre d’affaires déclaré = chiffre d’affaires comptabilisé, à chaque période.</p>',
        ' Chiffre d’affaires déclaré = chiffre d’affaires comptabilisé, à chaque période.</p><p class="muted small">Estimation en centimes ; la CA3 se prépare arrondie à l’euro le plus proche, une fois.</p>')
# --- crédit : la ligne 26 que la page garde
c = sub(c, '<div class="pc-acts" style="margin-top:12px">', '<p class="pc-txt">Ligne 26 · remboursement demandé : aucune demande de remboursement notée pour 2027.</p><div class="pc-acts" style="margin-top:12px">')
# --- déclarations de l'année : période en cours, dates de dépôt, état visible
i = c.index('<table class="t"><thead><tr><th class="">Période</th>'); j = c.index('</table>', i)
tab = c[i:j]
c_ok_svg = re.search(r'<span class="sti ok">(<svg.*?</svg>)</span>', tab, re.S).group(1)
lignes = [
 ('octobre 2027', '71 500', '14 300', '6 982', '7 318', '19/11/2027'),
 ('septembre 2027', '76 800', '15 360', '10 865', '4 495', '19/10/2027'),
 ('août 2027', '28 400', '5 680', '3 068', '2 612', '20/09/2027'),
 ('juillet 2027', '63 200', '12 640', '8 745', '3 895', '19/08/2027'),
 ('juin 2027', '81 600', '16 320', '11 349', '4 971', '20/07/2027'),
 ('mai 2027', '74 300', '14 860', '11 899', '2 961', '18/06/2027'),
 ('avril 2027', '68 900', '13 780', '11 646', '2 134', '19/05/2027'),
 ('mars 2027', '72 400', '14 480', '12 688', '1 792', '20/04/2027'),
 ('février 2027', '61 800', '12 360', '10 291', '2 069', '19/03/2027'),
 ('janvier 2027', '54 200', '10 840', '4 615', '6 225', '20/02/2027'),
]
def etat(classe, titre, libelle, svg):
    return ('<td class="" data-l="État"><span title="%s" style="display:inline-flex;align-items:center;gap:6px"><span class="sti %s">%s</span><span>%s</span></span></td>' % (titre, classe, svg, libelle))
def ligne(per, sous, v, col, ded, pay, et):
    return ('<tr class=""><td class="" data-l="Période">%s<small class="blk muted">%s</small></td><td class="num" data-l="Ventes HT">%s&nbsp;€</td><td class="num" data-l="Collectée">%s&nbsp;€</td>'
            '<td class="num" data-l="Déductible">%s&nbsp;€</td><td class="num" data-l="Payée ou crédit">%s&nbsp;€</td>%s</tr>' % (per, sous, v, col, ded, pay, et))
horloge = '<svg class="i" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"></circle><path d="M12 7v5l3 2"></path></svg>'
rows = ligne('novembre 2027', 'Déclaration de la période en cours', '71 430', '14 286', '6 431', '7 855', etat('warn', 'À préparer', 'À préparer', horloge))
for per, v, col, ded, pay, dep in lignes:
    rows += ligne(per, 'Déposée le %s · copiée dans la société' % dep, v, col, ded, pay, etat('ok', 'Déposée et payée', 'Déposée', c_ok_svg))
k = tab.index('<tbody>')
tab = tab[:k] + '<tbody>' + rows + '</tbody>'
tab = sub(tab, '<th class=""><span class="sr">État</span></th>', '<th class="">État</th>')
c = c[:i] + tab + c[j:]

# --- bande
BANDE0 = '<li><b>Corrigé le 20/12/2026</b> · même écran que la page de la société, celui de la maquette unique, avec tout ce que l’écran modernisé y avait ajouté ; seuls les gestes suivent les droits du rôle (declaration-de-tva.md l. 22).</li>'
tete = sub(tete, '<ul class="annotation__liste">', '<ul class="annotation__liste">' + BANDE0)
DF = ('<li><b>Données fixes</b> · aucun montant nouveau : l’écran de la maquette reprend les chiffres de la page (7 854,70 €, 7 361,90 €, lignes de la CA3, déclarations de 2027) ; seules les dates de dépôt de chaque mois sont celles de la page (donnees-fixes-des-images.md, section « W23c · Charges et TVA du cabinet »).</li>')
tete = sub(tete, '<li><b>Données fixes</b> · le menu « Mes dossiers » de Paul R.', DF + '<li><b>Données fixes</b> · le menu « Mes dossiers » de Paul R.')
CSS = patch_sombre(av)
c = re.sub(r'(\d) (\d{3})(?!\d)', lambda m: m.group(1) + TH + m.group(2), c)
c = c.replace('&nbsp;€', '\xa0€')
nouveau = tete + CSS + c + queue
open(PAGE, 'w', encoding='utf-8').write(nouveau)
print(len(av), len(nouveau))
