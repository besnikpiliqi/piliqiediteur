import sys; sys.path.insert(0,'.')
from lib_c import *
f94 = rd(ec('images-module-09/F9.4-dossier-du-cabinet-date-de-l-obligation.html'))
base = strip_marques(f94)
base = ensure_css(base, MARQUES_CSS, '.marque--nouveau{')

# balance de clôture 2026 de la SARL (exemple), en centimes ; chaque ligne : compte, libellé, auxiliaire, débit, crédit
L = [
 ('2135', 'Installations générales, agencements', '', 21500_00, 0),
 ('2154', 'Matériel industriel', '', 38400_00, 0),
 ('2183', 'Matériel de bureau et matériel informatique', '', 4200_00, 0),
 ('2184', 'Mobilier', '', 6800_00, 0),
 ('28154', 'Amortissements du matériel industriel', '', 0, 14200_00),
 ('28183', 'Amortissements du matériel de bureau et du matériel informatique', '', 0, 3150_00),
 ('28184', 'Amortissements du mobilier', '', 0, 2450_00),
 ('31', 'Matières premières', '', 3150_00, 0),
 ('411', 'Clients', 'Mairie de Villeurbanne', 1860_00, 0),
 ('411', 'Clients', 'Traiteur Les Quais', 640_00, 0),
 ('44566', 'TVA déductible sur autres biens et services', '', 1275_00, 0),
 ('512', 'Banque', '', 24318_55, 0),
 ('530', 'Caisse', '', 420_00, 0),
 ('401', 'Fournisseurs', 'Grands Moulins du Rhône', 0, 4920_00),
 ('401', 'Fournisseurs', 'Crèmerie Lyonnaise', 0, 1380_00),
 ('421', 'Personnel, rémunérations dues', '', 0, 6120_00),
 ('431', 'Sécurité sociale', '', 0, 4980_00),
 ('44571', 'TVA collectée', '', 0, 2340_00),
 ('164', 'Emprunts auprès des établissements de crédit', '', 0, 28000_00),
 ('101', 'Capital', '', 0, 8000_00),
 ('1068', 'Autres réserves', '', 0, 5000_00),
 ('110', 'Report à nouveau (solde créditeur)', '', 0, 12000_00),
]
td = sum(x[3] for x in L); tc = sum(x[4] for x in L)
res = td - tc
assert res > 0
L.append(('120', 'Résultat de l’exercice (bénéfice)', '', 0, res))
td = sum(x[3] for x in L); tc = sum(x[4] for x in L)
assert td == tc, (td, tc)
print('total', fmt(td), 'resultat', fmt(res))

def e(c):
    return fmt(c) if c else '–'
def lignes():
    out = []
    for cpt, lib, aux, deb, cre in L:
        out.append('<tr><td>%s</td><td>%s</td><td>%s</td><td class="num">%s</td><td class="num">%s</td></tr>' % (cpt, lib, aux or '–', e(deb), e(cre)))
    return ''.join(out)
def table():
    return ('<div class="tw"><table class="t"><thead><tr><th>Compte</th><th>Libellé</th><th>Auxiliaire</th><th class="num">Débit</th><th class="num">Crédit</th></tr></thead><tbody>'
            + lignes() + '</tbody><tfoot><tr><td colspan="3">Totaux</td><td class="num">%s</td><td class="num">%s</td></tr></tfoot></table></div>' % (fmt(td), fmt(tc)))

CHECK = '<svg class="i" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>'
REDO = '<svg class="i" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.023 9.348h4.992V4.356M2.985 19.644v-4.992h4.992m-4.993 0 3.181 3.183a8.25 8.25 0 0 0 13.803-3.7M4.031 9.865a8.25 8.25 0 0 1 13.803-3.7l3.181 3.182m0-4.991v4.99"/></svg>'

def tabp(contenu):
    a = f94.find('<div class="tabp">')
    return a

def remplace_tabp(d, contenu):
    a = d.find('<div class="tabp">')
    b = d.find('</main>')
    assert a > 0 and b > a
    return d[:a] + '<div class="tabp">' + contenu + '</div>' + d[b:]

source = ('<section class="card"><div class="ch"><h3>Source du bilan d’ouverture</h3></div><div class="ckl">'
          '<label class="ck"><input name="src" type="radio"><span><b>FEC de l’exercice précédent</b><br><span class="muted small">PILIQI en lit les soldes des classes 1 à 5, par compte et par compte auxiliaire.</span></span></label>'
          '<label class="ck"><input name="src" type="radio" checked><span><b>Balance (CSV)</b><br><span class="muted small">Compte, libellé, auxiliaire, débit, crédit.</span></span></label>'
          '<label class="ck"><input name="src" type="radio"><span><b>Saisie</b><br><span class="muted small">Vous saisissez chaque compte et son solde.</span></span></label></div></section>')
fichier = ('<section class="card"><div class="ch"><h3>Fichier</h3><div class="cx"><span class="chip ok s">Contrôlé</span></div></div><ul class="kv">'
           '<li><span>Fichier</span><span>balance-2026-boulangerie-des-quais.csv</span></li>'
           '<li><span>Déposé le</span><span>03/12/2027 par Claire D.</span></li>'
           '<li><span>Exercice repris</span><span>01/01/2026 – 31/12/2026</span></li></ul></section>')
apercu = ('<section class="card"><div class="ch"><h3>Aperçu des comptes</h3><div class="cx"><span class="chip ok s">Équilibrée</span></div></div>' + table() +
          '<p class="muted small">Le résultat de l’exercice précédent reste en 120 jusqu’à son affectation. Les comptes de tiers gardent leurs comptes auxiliaires, pour le lettrage des factures émises avant PILIQI.</p></section>')
controle = ('<section class="card"><div class="ch"><h3>Contrôle d’équilibre</h3></div><ul class="kv">'
            '<li><span>Total des débits</span><span>%s €</span></li><li><span>Total des crédits</span><span>%s €</span></li><li><span>Écart</span><span>0,00 €</span></li></ul></section>' % (fmt(td), fmt(tc)))
pied = '<p class="muted small">Chaque geste de ce formulaire porte un jeton unique, lié à son contenu : un envoi répété ne crée jamais deux fois la même écriture.</p>'

tete = ('<div class="ph2"><div><h2>Bilan d’ouverture</h2><p class="sub">Premier exercice tenu dans PILIQI : il s’ouvre par le bilan de clôture de l’exercice précédent, tenu ailleurs.</p></div>'
        '<div class="pha"><button class="b q" type="button">' + REDO + 'Recommencer</button><button class="b p" type="button">' + CHECK + 'Valider le bilan d’ouverture</button></div></div>')
d = remplace_tabp(base, tete + '<div style="height:14px"></div>' + source + fichier + apercu + controle + pied)
d = set_title(d, 'Bilan d’ouverture · dossier 0719')
d = bande(d, [
 nouvel('Bilan d’ouverture du dossier 0719', 'la page que « Préparer le bilan d’ouverture » ouvre sur l’étape 3 de la mise en place de SARL Boulangerie des Quais, pour Claire D., propriétaire du cabinet : la société tenait sa comptabilité ailleurs ; une balance importée, contrôlée équilibrée, est prête à valider par le cabinet qui tient la comptabilité (comptabilite-cloture-banque-et-tresorerie.md l. 24 à 28).'),
 ajout('le premier exercice tenu dans PILIQI d’une société qui tenait sa comptabilité ailleurs s’ouvre par un bilan d’ouverture égal au bilan de clôture précédent (C. com., L. 123-19), importé d’un FEC ou d’une balance, ou saisi (comptabilite-cloture-banque-et-tresorerie.md l. 24 et l. 25).'),
 ajout('le contrôle d’équilibre : total des débits égal au total des crédits, écart 0,00 € ; le résultat de l’exercice précédent reste en 120 jusqu’à son affectation ; les comptes de tiers gardent leurs comptes auxiliaires (comptabilite-cloture-banque-et-tresorerie.md l. 25 à 27).'),
 ajout('validé par qui tient la comptabilité, il donne l’écriture d’à-nouveaux au journal AN ; aucune écriture saisie de l’exercice ne se valide avant lui ; le geste porte son jeton unique (comptabilite-cloture-banque-et-tresorerie.md l. 26).'),
 ajout('le dossier garde son en-tête, son menu et ses onglets : l’étape 3 de « Mise en place » y mène, d’où l’onglet « Mise en place » allumé ; le modèle N11.14 est celui de l’espace de la société, repris ici dans le dossier du cabinet (production-comptable-du-cabinet.md l. 16).'),
])
wr(ec('images-module-09/R9.4-bilan-d-ouverture-du-dossier.html'), d)

# après
S = [x for x in L]
ecr = ('<section class="card"><div class="ch"><h3>Écriture d’à-nouveaux</h3><div class="cx"><span class="chip ok s">Validé</span></div></div><ul class="kv">'
       '<li><span>Numéro</span><span>AN 000001</span></li><li><span>Date</span><span>01/01/2027</span></li><li><span>Pièce</span><span>Bilan d’ouverture</span></li>'
       '<li><span>Validée le</span><span>03/12/2027 · Claire D.</span></li></ul></section>')
detail = ('<section class="card"><div class="ch"><h3>Détail</h3></div>' + table() +
          '<p class="muted small">Les comptes de tiers gardent leurs comptes auxiliaires, pour le lettrage des factures émises avant PILIQI.</p></section>')
prog = ('<div class="onbm"><span aria-valuemax="100" aria-valuemin="0" aria-valuenow="17" class="meter" role="meter"><i style="width:17%"></i></span><span><b>1 sur 6</b> étapes faites</span></div>')
tete2 = '<div class="ph2"><div><h2>Bilan d’ouverture</h2><p class="sub">Étape 3 de la mise en place : faite.</p></div></div><div style="height:14px"></div>'
a = remplace_tabp(base, tete2 + prog + bandeau_ok('Bilan d’ouverture validé', 'Écriture AN 000001 au journal des à-nouveaux.') + ecr + detail)
a = once(a, '<span class="chip warn">Mise en place · 0/6</span>', '<span class="chip warn">Mise en place · 1/6</span>', 'chip')
a = set_title(a, 'Bilan d’ouverture validé · dossier 0719')
a = bande(a, [
 nouvel('Bilan d’ouverture validé', 'le bilan d’ouverture du dossier 0719 après « Valider le bilan d’ouverture » : le message cite l’écriture AN 000001, au journal AN, en premiers numéros, pièce « Bilan d’ouverture » ; l’étape 3 de la mise en place est faite, « 1 sur 6 étapes faites » (comptabilite-cloture-banque-et-tresorerie.md l. 24 à 26).'),
 ajout('validée, l’écriture ne change plus et se corrige par une extourne ; ni « Valider » ni « Recommencer » ne restent (comptabilite.md l. 27).'),
])
wr(ec('images-module-09/R9.4-bilan-d-ouverture-du-dossier-apres.html'), a)
print('ok')
