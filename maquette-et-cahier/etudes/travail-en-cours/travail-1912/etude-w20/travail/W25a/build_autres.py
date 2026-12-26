import sys; sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25a")
import re, json
from lib import *
from fenetres import *

LIENS = []


def lien(page, libelle, cible):
    LIENS.append({'page': page, 'libelle': libelle, 'cible': cible})


DEPART = 'R14.2-charges-collaboratrice'
COMPTE = 'Inès B., collaboratrice comptable'
d0 = rd(D14 + DEPART + '.html')
d0, _ = strip_etiquettes(d0)

# =============================================================== 5. corriger une charge
N = 'R14.2-fenetre-corriger-une-charge'
c = dict(nom='Loyer', four='SCI du Commerce', num='SCI-LOY-11-2027', date='01/11/2027', ttc0=276000, etab='Lyon 3e · Guillotière',
         motif='Le loyer de novembre est de 2\u202f000,00 € HT : la pièce portait une régularisation de charges déjà passée.',
         ht='2\u202f000,00', tva='400,00', ttc='2\u202f400,00', ded='400,00')
f = fenetre_corriger(c)
w = set_title(d0, 'Corriger une charge validée · collaboratrice comptable')
w = set_annotation(w, [
    nouvel('Corriger une charge validée, vu par %s' % COMPTE,
           'la fenêtre que « Corriger » ouvre sur la charge « Loyer » de novembre 2027 au-dessus de « Charges » du dossier 0633 : le motif obligatoire, puis la charge nouvelle préremplie, qui prend la place de celle d’origine par une extourne (charges-et-tva.md l. 46).'),
    ajout('Validée, une charge ne se modifie ni ne s’efface jamais ; « Corriger », par qui valide et avec un motif, crée une extourne et une charge nouvelle, liées à elle et que la société voit, au mois de TVA de la charge, ou au mois en cours quand celui-ci est déjà déclaré (charges-et-tva.md l. 46).'),
    ajout('Une ligne par taux : la TVA (HT × taux, arrondie une fois) et le TTC se calculent depuis le HT ; la TVA déductible est proposée, le comptable la corrige (charges-et-tva.md l. 37 et l. 60).'),
    ajout('Le geste porte son jeton de demande répétée et s’inscrit au journal d’audit de la société, motif compris (charges-et-tva.md l. 48).'),
])
w = add_style(w, CSS_MAQUETTE)
w = insert_voile(w, f)
wr(D14 + N + '.html', w)
lien(N, 'Fermer', 'depart')
lien(N, 'Annuler', 'depart')
lien(N, 'Corriger', '14:' + N + '-apres')
for lib in ['Motif', 'Type de charge', 'Fournisseur', 'N° de la pièce', 'Date de la pièce', 'Mois de TVA', 'Établissement concerné', 'Taux', 'HT', 'TVA', 'TTC', 'TVA déductible proposée']:
    lien(N, lib, 'affichage')

a = set_title(d0, 'Charge corrigée · collaboratrice comptable')
a = set_annotation(a, [
    nouvel('Charge corrigée, vue par %s' % COMPTE,
           'la liste de novembre 2027 après « Corriger » : la charge d’origine, son extourne et la charge nouvelle, liées, avec les totaux et la TVA du mois qui suivent (charges-et-tva.md l. 46).'),
    ajout('La charge d’origine reste telle quelle ; l’extourne et la charge nouvelle se montrent à la société sous elle, toutes deux au mois de TVA de la charge (charges-et-tva.md l. 46).'),
    ajout('La TVA déductible du mois baisse de 60,00 € (460,00 € extournés, 400,00 € de la charge nouvelle) et la TVA du mois et du trimestre suivent (charges-et-tva.md l. 46).'),
])
m = re.search(r'<tr class="chx-r" data-charge="e286">.*?</tr>', a, flags=re.S)
orig = m.group(0)
orig2 = once(orig, '<small>Plateforme agréée</small>', '<small>Corrigée le 03/12/2027 : extourne et charge nouvelle ci-dessous</small>', 'orig note')
orig2 = sub1(orig2, r'<td class="chx-a">.*?</td>', '<td class="chx-a"><span></span></td>', 'orig gestes')
ext = (
    '<tr class="chx-r" data-charge="e286x">\n'
    '    <td class="chx-et"><span class="piliqi-charges__etat"><span class="piliqi-charges__case piliqi-charges__case--validee" aria-hidden="true">✓</span>Extourne</span><small>Extourne de la charge SCI-LOY-11-2027, par Inès B.</small></td>\n'
    '    <td class="chx-d pcl-ty" data-l="Type et date"><b>Loyer</b><small>Pièce du 01/11/2027</small></td>\n'
    '    <td class="chx-four" data-l="Fournisseur et n°"><b>SCI du Commerce</b><small>N° SCI-LOY-11-2027</small><small>Liée à la charge corrigée</small></td>\n'
    '    <td class="r chx-ttc" data-l="TTC"><b>−2\u202f760,00 €</b></td>\n'
    '    <td class="r chx-d" data-l="TVA déductible">−460,00 €</td>\n'
    '    <td class="chx-a"></td>\n'
    '  </tr>')
nv = cloner_ligne(a, 'e286', dict(id='e286n', ty='loyer', nom='Loyer', date='01/11/2027', four='SCI du Commerce', num='SCI-LOY-11-2027', ttc=240000, ded=40000))
nv = once(nv, '<small>Saisie du comptable</small>', '<small>Remplace la charge SCI-LOY-11-2027 · motif : régularisation de charges déjà passée</small>', 'nouvelle note')
nv = once(nv, '<small>Validée par le cabinet</small>', '<small>Validée par Inès B. le 03/12/2027</small>', 'nouvelle validee')
a = a.replace(orig, orig2 + ext + nv, 1)
assert a.count('data-charge="e286x"') == 1
a = pied_du_mois(a, -36000, -6000)
a = tuile_an(a, 'validees', dv=-30000, dn=2)
a = tuile_an(a, 'tva', dv=-6000)
a = tva_mois(a, -6000, -6000)
a = once(a, '<div class="fi-stack"><dl class="piliqi-charges__tuiles pc-totaux"',
         '<div class="fi-stack">' + bandeau_ok('Charge corrigée', 'La charge « Loyer » de SCI du Commerce est corrigée : son extourne et la charge nouvelle sont liées à elle, au mois de TVA de novembre 2027. Le geste est inscrit au journal d’audit de la société.') + '<dl class="piliqi-charges__tuiles pc-totaux"', 'bandeau')
wr(D14 + N + '-apres.html', a)

# =============================================================== 6. aperçu de la pièce
N = 'R14.2-apercu-piece-charge'
t = fenetre_apercu({})
i = t.find('<div class="mb">')
j = t.find('<div class="mf">')
corps = (
    '<div class="mb"><p class="w20-meta">Pièce 1 sur 1 · FE-27-4410.xml</p><div class="w20-lec"><div class="w20-feuille" role="document" aria-label="Aperçu de la pièce">'
    '<div class="w20-entete"><div><h3>Fret Express</h3><small>Transitaire · transport de marchandises</small></div>'
    '<div style="text-align:right"><p><b>Facture N° FE-27-4410</b></p><p>du 14/11/2027</p></div></div>'
    '<p><small>Facturé à</small></p><p><b>SAS Lebrun Mobile</b> · SIREN 004 459 954</p>'
    '<table><thead><tr><th>Désignation</th><th class="r">HT</th><th class="r">TVA 20 %</th><th class="r">TTC</th></tr></thead>'
    '<tbody><tr><td>Transport de marchandises, tournée de novembre 2027</td><td class="r">185,00 €</td><td class="r">37,00 €</td><td class="r">222,00 €</td></tr></tbody>'
    '<tfoot><tr><td colspan="3">Total TTC</td><td class="r">222,00 €</td></tr></tfoot></table>'
    '<p class="w20-pied">Pièce reçue par une plateforme agréée.</p></div>'
    '<div class="w20-det"><h3>La charge</h3><dl><dt>Type</dt><dd>Transport de marchandises</dd><dt>Fournisseur</dt><dd>Fret Express (transitaire)</dd>'
    '<dt>N° de la pièce</dt><dd>FE-27-4410</dd><dt>Date de la pièce</dt><dd>14/11/2027</dd><dt>Établissement</dt><dd>Toute la société</dd>'
    '<dt>Mois de TVA</dt><dd>Novembre 2027 · à confirmer au paiement</dd><dt>Origine</dt><dd>Plateforme agréée</dd>'
    '<dt>HT</dt><dd>185,00 €</dd><dt>TVA</dt><dd>37,00 € (20 %)</dd><dt>TTC</dt><dd>222,00 €</dd>'
    '<dt>TVA déductible</dt><dd>37,00 € · toute la TVA d’un transport de marchandises</dd></dl></div></div></div>')
t = t[:i] + corps + t[j:]
w = set_title(d0, 'La pièce d’une charge · collaboratrice comptable')
w = set_annotation(w, [
    nouvel('La pièce d’une charge, vue par %s' % COMPTE,
           'la facture du fournisseur FE-27-4410 de la charge « Transport de marchandises » de novembre 2027, lue dans une fenêtre de lecture au-dessus de « Charges » du dossier 0633, avec les chiffres de la charge à côté (charges-et-tva.md l. 20 et l. 29).'),
    ajout('Le cabinet lié voit les charges et leur pièce ; la pièce d’une facture de PILIQI qui nomme des établissements qu’il ne voit pas ne se lit pas (charges-et-tva.md l. 20 et l. 29).'),
    ajout('La pièce vient d’une plateforme agréée : sa facture porte le fournisseur, le n° et la date, le taux et le montant de la TVA, le total TTC (charges-et-tva.md l. 29).'),
])
w = add_style(w, CSS_MAQUETTE + css_w20() + '@media (min-width:761px){.w20-feuille .r{white-space:nowrap}}')
w = insert_voile(w, t)
wr(D14 + N + '.html', w)
lien(N, 'Fermer', 'depart')

# =============================================================== 7. supprimer une charge
N = 'R14.2-fenetre-supprimer-une-charge'
s = dict(nom='Transport de marchandises', four='Fret Express (transitaire)', num='FE-27-4410', date='14/11/2027', ttc=22200)
f = fenetre_suppression(s)
w = set_title(d0, 'Supprimer une charge · collaboratrice comptable')
w = set_annotation(w, [
    nouvel('Supprimer une charge, vu par %s' % COMPTE,
           'la confirmation que le geste « Supprimer » de la charge « Transport de marchandises » à valider ouvre au-dessus de « Charges » du dossier 0633 : « Annuler » et « Supprimer » (charges-et-tva.md l. 46).'),
    ajout('Avant la validation, qui a déposé la charge ou qui valide la supprime ; validée, elle ne s’efface jamais, ni sa pièce (charges-et-tva.md l. 46).'),
    ajout('Le geste porte son jeton de demande répétée et s’inscrit au journal d’audit de la société, avec les anciennes et les nouvelles valeurs (charges-et-tva.md l. 48).'),
])
w = add_style(w, CSS_MAQUETTE)
w = insert_voile(w, f)
wr(D14 + N + '.html', w)
lien(N, 'Fermer', 'depart')
lien(N, 'Annuler', 'depart')
lien(N, 'Supprimer', '14:' + N + '-apres')

a = set_title(d0, 'Charge supprimée · collaboratrice comptable')
a = set_annotation(a, [
    nouvel('Charge supprimée, vue par %s' % COMPTE,
           'la page des charges après la suppression : la ligne a quitté la liste de novembre 2027 et la case du tableau est redevenue vide, le compteur « À valider » et le total du mois suivent (charges-et-tva.md l. 46).'),
    ajout('La TVA estimée du mois remonte de 37,00 € : cette charge à valider n’est plus comptée dans l’estimation, la TVA réelle ne change pas (charges-et-tva.md l. 46).'),
])
a = vider_case(a, 'transport_marchandises', '2027-11', 'Transport de marchandises', 'novembre 2027')
a = retirer_ligne(a, 'pc21')
a = pied_du_mois(a, -22200, -3700)
a = tuile_compte(a, 'a_valider', -1)
a = tva_mois(a, 0, -3700, a_valider_texte=lambda x: bump(x, -3700))
a = once(a, '<div class="fi-stack"><dl class="piliqi-charges__tuiles pc-totaux"',
         '<div class="fi-stack">' + bandeau_ok('Charge supprimée', 'La charge « Transport de marchandises » de Fret Express (transitaire) et sa pièce sont effacées. Le geste est inscrit au journal d’audit de la société.') + '<dl class="piliqi-charges__tuiles pc-totaux"', 'bandeau')
wr(D14 + N + '-apres.html', a)

json.dump(LIENS, open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25a/liens-autres.json', 'w'), ensure_ascii=False, indent=1)
print('ok')
