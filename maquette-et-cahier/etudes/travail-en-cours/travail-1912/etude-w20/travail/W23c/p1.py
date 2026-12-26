import re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W23c')
from lib import *

PAGE = EC + 'images-module-14/R14.2-charges-collaboratrice.html'
av = open(T + 'avant/R14.2-charges-collaboratrice.html', encoding='utf-8').read()
tete, queue = decouper(av, '<div class="chiffres">')
# la tête s'arrête avant les tuiles ; elle doit finir par la ligne du rôle
assert tete.endswith('</p>'), tete[-80:]

c = contenu_modele('modele-charges-cabinet.html', '<div class="fi-stack">')

# --- tuiles : mots de la page (collaboratrice du cabinet)
c = sub(c, 'Déposées, à vous de valider', 'Déposées, à valider par le cabinet')
# --- gestes : le comptable ne touche pas aux types de charge (charges-et-tva.md l. 31)
m = re.search(r'<button type="button" class="fi-btn gray " data-a="chtypes".*?</button>', c, re.S); assert m
c = c.replace(m.group(0), '')
m = re.search(r'<button type="button" class="fi-btn gray " data-a="chtyadd".*?</button>', c, re.S); assert m
c = c.replace(m.group(0), '')
# --- numéro de la facture d'honoraires
c = sub(c, 'N° CE-2027-11-0633', 'N° FAC-CAB-2027-000290')
# --- « Pièce » sur chaque charge validée
mv = re.search(r'<button type="button" class="chx-ib" data-a="chview" data-d="0633" data-id="pc21".*?</button>', c, re.S); assert mv
modele_vue = mv.group(0)
pieces = {'e286': 'SCI-LOY-11-2027', 'e290': 'EL-2027-130522', 'e295': 'TP-11-2027-LM', 'e288': 'ACP-2027-11', 'e294': 'FAC-CAB-2027-000290', 'e287': 'CPS-2711'}
for i, num in pieces.items():
    b = modele_vue.replace('data-id="pc21"', 'data-id="%s"' % i).replace('data-k="p:pc21"', 'data-k="e:%s"' % i)
    b = b.replace('FE-27-4410.xml', num + '.xml')
    cle = '<span><button type="button" class="fi-btn gray sm" data-a="chcorr" data-d="0633" data-id="%s"' % i
    c = sub(c, cle, '<span>' + b + cle[len('<span>'):])
# --- chiffres du mois de TVA : ceux de la page
c = sub(c, 'Telle que votre tableau de bord la compte', 'Telle que le tableau de bord de la société la compte')
rempl = [
 ('5 879,28', '14 312,00'), ('4 614,80', '9 025,00'), ('3 908,00', '8 318,20'),
 ('1 264,48', '5 287,00'), ('1 227,48', '4 916,00'),
]
for a, b in rempl:
    c = sub(c, a.replace(' ', TH), b.replace(' ', TH))
c = sub(c, 'avec 99,21 € de TVA de charges à valider', 'avec les 2 charges à valider')
# tableau du trimestre : octobre (13 480,00 collectée, 8 760,00 déductible) + novembre
tab = [
 ('13 646,17', '27 792,00'), ('9 430,69', '17 785,00'), ('4 215,48', '10 007,00'),
 ('13 708,38', '27 792,00'), ('9 529,90', '18 156,00'), ('4 178,48', '9 636,00'),
]
# les montants du tableau se répètent (TVA du trimestre = TVA à payer) : on remplace ligne par ligne
def ligne(c, cle, vals):
    i = c.index('data-ligne-du-report="%s"' % cle); j = c.index('</tr>', i)
    seg = c[i:j]
    cells = re.findall(r'(<td class="piliqi-credit__montant" data-l="[^"]*">)([^<]*)(</td>)', seg)
    assert len(cells) == 6
    new = seg
    for (o, v, f), n in zip(cells, vals):
        new = new.replace(o + v + f, o + '@@' + n + f, 1)
    new = new.replace('@@', '')
    return c[:i] + new + c[j:]
c = ligne(c, 'reelle', [eur('27 792,00'), eur('17 785,00'), eur('10 007,00'), eur('0,00'), eur('10 007,00'), eur('0,00')])
c = ligne(c, 'estimee', [eur('27 792,00'), eur('18 156,00'), eur('9 636,00'), eur('0,00'), eur('9 636,00'), eur('0,00')])
c = sub(c, 'TVA du trimestre 4' + TH + '215,48 € − crédit reporté 0,00 € (non déclaré).', 'TVA du trimestre 10' + TH + '007,00 € − crédit reporté 0,00 € = 10' + TH + '007,00 € à payer (crédit non déclaré).')

CSS = patch_sombre(av)[:-len('}</style>')] + ':root:not([data-theme="light"]) .pc-grid td:first-child{color:var(--g200)}:root:not([data-theme="light"]) .piliqi-charges__rien{color:var(--g300)}}</style>'
MOBILE = '<style>.pc-grid th .m1{display:none}@media (max-width:640px){.pc-grid table{table-layout:fixed;font-size:12px}.pc-grid th,.pc-grid td{padding:3px 0}.pc-grid th:first-child,.pc-grid td:first-child{width:76px;padding-right:4px;font-size:11.5px;line-height:14px}.pc-grid .piliqi-charges__case{min-width:0;width:18px;padding:0;font-size:11px;height:22px}.pc-grid .piliqi-charges__case span{display:none}.pc-grid .piliqi-charges__rien{min-width:0}.pc-grid th .m4{display:none}.pc-grid th .m1{display:inline}}</style>'
mois = [('Janv.', 'J'), ('Févr.', 'F'), ('Mars', 'M'), ('Avr.', 'A'), ('Mai', 'M'), ('Juin', 'J'), ('Juil.', 'J'), ('Août', 'A'), ('Sept.', 'S'), ('Oct.', 'O'), ('Nov.', 'N'), ('Déc.', 'D')]
for long, court in mois:
    c = sub(c, '<th>%s</th>' % long, '<th><span class="m4">%s</span><span class="m1" aria-hidden="true">%s</span></th>' % (long, court))
c = CSS + MOBILE + c

# --- bande
BANDE0 = '<li><b>Corrigé le 20/12/2026</b> · même écran que la page de la société, celui de la maquette unique, avec tout ce que l’écran modernisé y avait ajouté ; seuls les gestes suivent les droits du rôle (charges-et-tva.md l. 12).</li>'
tete = sub(tete, '<ul class="annotation__liste">', '<ul class="annotation__liste">' + BANDE0)
tete = sub(tete, 'l’écran passe au style de l’espace du cabinet : tuiles en rang, filtres en pastilles, tableau type par mois en cases colorées, liste du mois en fiches au téléphone.',
  'l’écran est celui de la maquette unique : tuiles, filtres « Période », « Vue » et « Établissement », « Ce qui est déjà saisi », charges du mois, « La TVA du mois ».')
tete = sub(tete, 'les gestes de l’ancienne image gardés en boutons : « Pièce », « Modifier », « Renvoyer » (avec un mot pour le client), « Supprimer » avant la validation et « Valider » sur une charge à valider, « Pièce » et « Corriger » sur une charge validée ; filtres d’année, de vue et d’établissement conservés.',
  'les gestes de l’ancienne image gardés sur l’écran de la maquette : « Voir la pièce », « Écrire les chiffres » (ex « Modifier »), « Renvoyer au client » (avec un mot pour le client), « Supprimer » avant la validation et « Valider » sur une charge à valider, « Voir la pièce » et « Corriger » sur une charge validée ; filtres « Période », « Vue » et « Établissement » et « Télécharger » conservés.')
DF = '<li><b>Données fixes</b> · TVA de SAS Lebrun Mobile, 4e trimestre 2027 : octobre, collectée 13 480,00 € et déductible 8 760,00 € ; novembre, collectée 14 312,00 € et déductible 9 025,00 € (achats 8 318,20 € et charges validées 706,80 €) ; tableau du trimestre qui en découle (donnees-fixes-des-images.md, section « W23c · Charges et TVA du cabinet »).</li>'
tete = sub(tete, '<li><b>Données fixes</b> · honoraires de novembre', DF + '<li><b>Données fixes</b> · honoraires de novembre')
nouveau = tete + c + queue
open(PAGE, 'w', encoding='utf-8').write(nouveau)
print(len(av), len(nouveau))
