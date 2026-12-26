import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20i')
from lib import *

DEP_F1410 = 'images-module-1d/images-module-17-F17.12-F14.10-tva-du-mois-votre-tableau-de-bord.html'
CICON_DANGER = svg_of('images-module-10/N10.1-confirmation-supprimer-charge-charge-valider-cha.html', '<div class="cicon danger">')

def fi_window(titre, corps, pied, taille='w2', conf=False):
    if conf:
        tete = '<div class="mh"><div style="width:100%%">%s<h2>%s</h2></div><button aria-label="Fermer" class="ib" data-a="mclose" style="position:absolute;right:16px;top:16px" type="button">%s</button></div>' % ('<div class="cicon danger">' + CICON_DANGER + '</div>', titre, CLOSE_SVG)
        cls = 'mod fi-mod sm conf'; st = ' style="position: relative;"'
    else:
        tete = '<div class="mh"><h2>%s</h2><button aria-label="Fermer" class="ib" data-a="mclose" type="button">%s</button></div>' % (titre, CLOSE_SVG)
        cls = 'mod fi-mod ' + taille; st = ''
    return '<div class="voile voile--centre voile--maquette"><div aria-label="%s" aria-modal="true" class="%s" role="dialog"%s>%s<div class="mb">%s</div><div class="mf">%s</div></div></div>' % (titre, cls, st, tete, corps, pied)

# ------------------------------------------------------------------ E020
def E020():
    n = 'N17.12-apercu-piece-charge'
    s = rd(DEP_F1410)
    corps = ('<p class="w20-meta">Pièce 1 sur 1 · facture-garage-du-port.pdf</p><div class="w20-lec"><div class="w20-feuille" role="document" aria-label="Aperçu de la pièce">'
      '<div class="w20-entete"><div><h3>Garage du Port</h3><small>Entretien et réparation automobile</small></div><div style="text-align:right"><p><b>Facture N° GP-27-3310</b></p><p>du 25/11/2027</p></div></div>'
      '<p><small>Facturé à</small></p><p><b>SARL Troc Multimédia</b> · SIREN 006 679 310</p>'
      '<table><thead><tr><th>Désignation</th><th class="r">Qté</th><th class="r">HT</th><th class="r">TVA 20 %</th><th class="r">TTC</th></tr></thead>'
      '<tbody><tr><td>Révision et remplacement des plaquettes, véhicule de tourisme</td><td class="r">1</td><td class="r">355,00 €</td><td class="r">71,00 €</td><td class="r">426,00 €</td></tr></tbody>'
      '<tfoot><tr><td colspan="4">Total TTC</td><td class="r">426,00 €</td></tr></tfoot></table></div>'
      '<div class="w20-det"><h3>La charge</h3><dl><dt>Type</dt><dd>Entretien d’un véhicule de tourisme</dd><dt>Fournisseur</dt><dd>Garage du Port</dd><dt>N° de la pièce</dt><dd>GP-27-3310</dd><dt>Date de la pièce</dt><dd>25/11/2027</dd>'
      '<dt>Établissement</dt><dd>Toute la société</dd><dt>Mois de TVA</dt><dd>Novembre 2027 · à confirmer au paiement</dd><dt>Saisie</dt><dd>du client · J. Masson</dd><dt>HT</dt><dd>355,00 €</dd><dt>TVA</dt><dd>71,00 € (20 %)</dd><dt>TTC</dt><dd>426,00 €</dd><dt>TVA déductible</dt><dd>0,00 € · un véhicule de tourisme et son entretien : TVA non récupérable</dd></dl></div></div>')
    pied = '<button class="fi-btn gray" data-a="mclose" type="button">Fermer</button>'
    s = need_w20(s)
    s = add_window(s, fi_window('La pièce', corps, pied, 'w4'))
    lien(n, 'Fermer', 'depart')
    finish('images-module-17', n, s, 'Charges · la pièce d’une charge', bande=[
      nouveau('Charges · la pièce d’une charge', 'fenêtre « La pièce » ouverte par « Voir la pièce : facture-garage-du-port.pdf » : la pièce déposée, lue à côté du détail de la charge', 'charges-et-tva.md l. 29–30'),
      ajout('la pièce d’une charge se lit avant sa validation : pièce facultative au dépôt, obligatoire pour valider, jusqu’à dix fichiers dans leur ordre', 'charges-et-tva.md l. 29–30'),
      ajout('la TVA déductible de la ligne est à 0,00 € avec la phrase grise qui dit pourquoi : l’entretien d’un véhicule de tourisme ne récupère aucune TVA', 'charges-et-tva.md l. 32 et l. 61'),
      ajout('le mois de TVA d’un service est celui de la pièce, « à confirmer au paiement » tant que le paiement n’est pas saisi', 'charges-et-tva.md l. 75')])


FLASH_SVG = svg_of('images-module-10/N10.1-confirmation-supprimer-charge-charge-valider-cha-apres.html', '<div class="flash"')
def flash(titre, texte):
    return '<div class="flash" role="status"><span class="flash__icone">%s</span><div class="flash__corps"><p class="flash__titre">%s</p><p class="flash__texte">%s</p></div></div>' % (FLASH_SVG, titre, texte)

def row_by_attr(s, attr):
    """renvoie (début, fin) de la <tr> qui porte attr (texte exact)."""
    i = s.find(attr); assert i > 0 and s.count(attr) == 1, attr
    j = s.rfind('<tr', 0, i); k = s.find('</tr>', i) + 5
    return j, k

# ------------------------------------------------------------------ E060
def E060():
    n = 'N17.12-suppression-charge-confirmation'
    s = rd(DEP_F1410)
    corps = ('<div class="fi-form"><p class="fi-desc">La charge « Entretien d’un véhicule de tourisme » de Garage du Port (pièce N° GP-27-3310 du 25/11/2027, 426,00 € TTC) n’est pas encore validée : elle et sa pièce s’effaceront, et rien ne sera compté dans la TVA du mois. Une charge validée ne s’efface jamais ; celle-ci peut encore l’être.</p>'
             '<p class="fi-desc">Ce geste s’inscrit au journal d’audit de la société.</p></div>')
    pied = '<button class="fi-btn danger" type="button">Supprimer</button><button class="fi-btn gray" data-a="mclose" type="button">Annuler</button>'
    s = need_voile_maq(s)
    s = add_window(s, fi_window('Supprimer la charge', corps, pied, conf=True))
    lien(n, 'Supprimer', '17:' + n + '-apres')
    lien(n, 'Annuler', 'depart')
    lien(n, 'Fermer', 'depart')
    finish('images-module-17', n, s, 'Charges · supprimer la charge', bande=[
      nouveau('Charges · supprimer la charge', 'confirmation de la suppression d’une charge « à valider » du client : la charge et sa pièce s’effacent, le geste s’inscrit au journal d’audit', 'charges-et-tva.md l. 46'),
      ajout('avant la validation, qui a déposé la charge ou qui valide la supprime ; validée, elle ne s’efface jamais, ni sa pièce', 'charges-et-tva.md l. 46'),
      ajout('chaque geste s’inscrit au journal d’audit de la société, catégorie « opérations », avec les anciennes et les nouvelles valeurs, et porte son jeton de demande répétée', 'charges-et-tva.md l. 48')])

def E060a():
    n = 'N17.12-suppression-charge-confirmation-apres'
    s = rd(DEP_F1410)
    s = rep(s, '<main class="main" id="main">', '<main class="main" id="main">' + flash('Charge supprimée', 'La charge « Entretien d’un véhicule de tourisme » de Garage du Port et sa pièce sont effacées. Le geste est inscrit au journal d’audit de la société.'))
    s = rep(s, '<dd class="v pc-wa">3</dd>', '<dd class="v pc-wa">2</dd>')
    a, b = row_by_attr(s, '<tr data-type-de-charge="entretien_vehicule_tourisme">'); s = s[:a] + s[b:]
    a, b = row_by_attr(s, '<tr class="chx-r" data-charge="pc41">'); s = s[:a] + s[b:]
    s = rep(s, '<td class="r" data-l="TTC">4\u202f714,80 €</td>', '<td class="r" data-l="TTC">4\u202f288,80 €</td>')
    finish('images-module-17', n, s, 'Charges · charge supprimée', bande=[
      nouveau('Charges · charge supprimée', 'la page des charges après la suppression : la ligne a disparu de la liste et du tableau, le compteur « À valider » et le total du mois suivent, la TVA estimée ne change pas puisque cette charge ne déduisait aucune TVA', 'charges-et-tva.md l. 46'),
      ajout('le type « Entretien d’un véhicule de tourisme », sans plus aucune charge de l’année et non « habituel », n’a plus de ligne dans le tableau', 'charges-et-tva.md l. 27')])

# ------------------------------------------------------------------ E102
def champ(lb, inner, hp='', full=False, dis=False):
    return '<label class="fi-fld%s"><span class="lb">%s</span><span class="fi-in%s">%s</span>%s</label>' % (' full' if full else '', lb, ' dis' if dis else '', inner, ('<span class="hp">%s</span>' % hp) if hp else '')
def inp(v, name='', extra=''):
    return '<input autocomplete="off" name="%s" type="text" value="%s"%s/>' % (name, v, extra)
def sel(opts, cur):
    return '<select>' + ''.join('<option%s>%s</option>' % (' selected=""' if o == cur else '', o) for o in opts) + '</select>'
TAUX = ['20 %', '10 %', '8,5 %', '5,5 %', '2,1 %', '0 % ou sans TVA']

def E102():
    n = 'N17.12-saisie-chiffres-piece-deposee-sans-chiffres-form'
    s = rd(DEP_F1410)
    form = ('<form class="fi-form" novalidate="">'
      '<div class="fi-grid full" style="--cols:3">'
      + champ('Type de charge<sup aria-hidden="true">*</sup>', sel(['Entretien d’un véhicule de tourisme', 'Location d’un véhicule de tourisme', 'Carburant'], 'Entretien d’un véhicule de tourisme'))
      + champ('Fournisseur', inp('Garage du Port', 'four'))
      + champ('N° de la pièce', inp('GP-27-3310', 'num'))
      + champ('Date de la pièce<sup aria-hidden="true">*</sup>', inp('25/11/2027', 'dt'))
      + champ('Date de paiement', inp('', 'dp', ' placeholder="jj/mm/aaaa"'))
      + champ('Mois de TVA proposé', inp('Novembre 2027', 'mtva', ' disabled=""'), 'À confirmer au paiement : le comptable fixe le mois définitif.', dis=True)
      + champ('Établissement concerné', sel(['Toute la société', 'Nantes · Talensac'], 'Toute la société'))
      + '</div>'
      '<div class="fi-fld full"><span class="lb">Une ligne par taux</span><div class="fi-rep" data-n="1"><div class="fi-rep-i" data-ligne="0">'
      + champ('Taux<sup aria-hidden="true">*</sup>', sel(TAUX, '20 %'))
      + champ('HT', '<input inputmode="decimal" type="text" value="355,00"/>')
      + champ('TVA', '<input inputmode="decimal" type="text" value="71,00"/>')
      + champ('TTC', '<input inputmode="decimal" type="text" value="426,00"/>')
      + champ('TVA déductible proposée', '<input disabled="" type="text" value="0,00"/>', '<span class="why">Véhicule de tourisme : la TVA de son entretien n’est pas récupérable.</span>', dis=True)
      + champ('Nature de la ligne', sel(['Toute la TVA de la ligne', 'Véhicule de tourisme (0 %)', 'Véhicule utilitaire (100 %)'], 'Véhicule de tourisme (0 %)'))
      + '</div></div></div>'
      + champ('Note', '<textarea maxlength="1000" name="note" rows="2"></textarea>', full=True)
      + '</form>')
    corps = '<p class="fi-desc">La pièce est lue à côté du formulaire. Écrivez ses chiffres, ligne par ligne : la TVA et le TTC se calculent depuis le HT, et se recopient de la pièce à un centime près sans question.</p>' + form
    pied = '<button class="fi-btn" type="button">Enregistrer les chiffres</button><button class="fi-btn gray" data-a="mclose" type="button">Annuler</button>'
    s = need_voile_maq(s)
    s = add_window(s, fi_window('Écrire les chiffres de la pièce', corps, pied, 'w4'))
    lien(n, 'Enregistrer les chiffres', '17:' + n + '-apres')
    lien(n, 'Annuler', 'depart'); lien(n, 'Fermer', 'depart')
    for lb in ['Entretien d’un véhicule de tourisme', 'Toute la société', 'Date de paiement', 'Une ligne par taux', 'Nature de la ligne', 'Note']:
        pass
    finish('images-module-17', n, s, 'Charges · écrire les chiffres de la pièce', bande=[
      nouveau('Charges · écrire les chiffres de la pièce', 'formulaire de saisie des chiffres d’une charge déposée par le client : type, fournisseur, numéro et date de la pièce, une ligne par taux avec sa TVA déductible proposée, que le comptable saisit avant de la valider', 'charges-et-tva.md l. 29 et l. 37'),
      ajout('le comptable qui valide saisit les charges à valider, pièces sans chiffres comprises, avant de les valider', 'charges-et-tva.md l. 55'),
      ajout('une ligne par taux : la TVA (HT × taux, arrondie une fois) et le TTC se calculent depuis le HT, et se recopient de la pièce à un centime près sans question', 'charges-et-tva.md l. 37'),
      ajout('la TVA déductible de la ligne est proposée avec une phrase grise qui dit pourquoi ; le mois de TVA d’un service est « à confirmer au paiement »', 'charges-et-tva.md l. 61 et l. 75')])

def E102a():
    n = 'N17.12-saisie-chiffres-piece-deposee-sans-chiffres-form-apres'
    s = rd(DEP_F1410)
    s = rep(s, '<main class="main" id="main">', '<main class="main" id="main">' + flash('Chiffres enregistrés', 'Les chiffres de la charge « Entretien d’un véhicule de tourisme » de Garage du Port sont saisis : elle reste « à valider ». Le geste est inscrit au journal d’audit de la société.'))
    s = rep(s, '<b>Garage du Port</b><small>N° GP-27-3310</small><small>Saisie du client · J. Masson</small>', '<b>Garage du Port</b><small>N° GP-27-3310</small><small>Saisie du client · J. Masson</small><small>Chiffres saisis par Jean P. le 03/12/2027</small>')
    finish('images-module-17', n, s, 'Charges · chiffres de la pièce saisis', bande=[
      nouveau('Charges · chiffres de la pièce saisis', 'la liste du mois après l’enregistrement des chiffres : la charge reste « à valider », avec la mention de qui a saisi ses chiffres', 'charges-et-tva.md l. 44 et l. 55'),
      ajout('chaque geste porte son jeton de demande répétée et s’inscrit au journal d’audit de la société avec les anciennes et les nouvelles valeurs', 'charges-et-tva.md l. 48')])


DEP_E141 = 'images-module-1d/images-module-17-F17.12-E14.1-charges-expert-comptable.html'
NB = '\u202f'

# ------------------------------------------------------------------ E042
def E042():
    n = 'N17.12-correction-charge-validee-formulaire-charge-edit'
    s = rd(DEP_E141)
    corps = ('<p class="fi-desc">La charge « Loyer » de SCI Talensac (pièce N° LOY-11 du 01/11/2027, 2' + NB + '520,00 € TTC) est validée : elle ne change jamais. La correction crée une extourne et une charge nouvelle, liées à elle et que la société voit, toutes deux au mois de TVA de la charge (novembre 2027).</p>'
      '<form class="fi-form" novalidate="">'
      + champ('Motif<sup aria-hidden="true">*</sup>', '<textarea maxlength="1000" name="motif" required="" rows="3">Le loyer de novembre est de 2' + NB + '000,00 € HT : la pièce portait une régularisation de charges de 2026 déjà passée.</textarea>', 'Obligatoire : il est inscrit au journal d’audit de la société.', full=True)
      + '<div class="fi-grid full" style="--cols:3">'
      + champ('Type de charge<sup aria-hidden="true">*</sup>', sel(['Loyer', 'Électricité', 'Assurances'], 'Loyer'))
      + champ('Fournisseur', inp('SCI Talensac', 'four'))
      + champ('N° de la pièce', inp('LOY-11', 'num'))
      + champ('Date de la pièce<sup aria-hidden="true">*</sup>', inp('01/11/2027', 'dt'))
      + champ('Mois de TVA', inp('Novembre 2027', 'mtva', ' disabled=""'), 'Celui de la charge corrigée.', dis=True)
      + champ('Établissement concerné', sel(['Toute la société', 'Nantes · Talensac'], 'Nantes · Talensac'))
      + '</div>'
      '<div class="fi-fld full"><span class="lb">Une ligne par taux</span><div class="fi-rep" data-n="1"><div class="fi-rep-i" data-ligne="0">'
      + champ('Taux<sup aria-hidden="true">*</sup>', sel(TAUX, '20 %'))
      + champ('HT', '<input inputmode="decimal" type="text" value="2' + NB + '000,00"/>')
      + champ('TVA', '<input inputmode="decimal" type="text" value="400,00"/>')
      + champ('TTC', '<input inputmode="decimal" type="text" value="2' + NB + '400,00"/>')
      + champ('TVA déductible proposée', '<input disabled="" type="text" value="400,00"/>', '<span class="why">Toute la TVA de la ligne : un loyer de locaux professionnels.</span>', dis=True)
      + '</div></div></div></form>')
    pied = '<button class="fi-btn" type="button">Corriger</button><button class="fi-btn gray" data-a="mclose" type="button">Annuler</button>'
    s = need_voile_maq(s)
    s = add_window(s, fi_window('Corriger avec un motif', corps, pied, 'w4'))
    lien(n, 'Corriger', '17:' + n + '-apres'); lien(n, 'Annuler', 'depart'); lien(n, 'Fermer', 'depart')
    finish('images-module-17', n, s, 'Charges · corriger une charge validée', bande=[
      nouveau('Charges · corriger une charge validée', 'fenêtre « Corriger avec un motif » d’une charge validée : le motif obligatoire, puis le formulaire de la charge nouvelle, préremplie, qui prend la place de celle d’origine par une extourne', 'charges-et-tva.md l. 46'),
      ajout('validée, une charge ne se modifie ni ne s’efface jamais ; « Corriger », par qui valide et avec un motif, crée une extourne et une charge nouvelle, liées à elle et que la société voit, au mois de TVA de la charge', 'charges-et-tva.md l. 46'),
      ajout('une ligne par taux : la TVA (HT × taux, arrondie une fois) et le TTC se calculent depuis le HT', 'charges-et-tva.md l. 37'),
      ajout('le geste porte son jeton de demande répétée et s’inscrit au journal d’audit de la société, motif compris', 'charges-et-tva.md l. 48')])

def E042a():
    n = 'N17.12-correction-charge-validee-formulaire-charge-edit-apres'
    s = rd(DEP_E141)
    s = rep(s, '<main class="main" id="main">', '<main class="main" id="main">' + flash('Charge corrigée', 'La charge « Loyer » de SCI Talensac est corrigée : son extourne et la charge nouvelle sont liées à elle, au mois de TVA de novembre 2027. Le geste est inscrit au journal d’audit de la société.'))
    s = rep(s, '<dd class="v">46' + NB + '943,84 €</dd><dd class="s">Hors taxes · 92 charges validées</dd>', '<dd class="v">46' + NB + '843,84 €</dd><dd class="s">Hors taxes · 94 charges validées</dd>')
    s = rep(s, '<dd class="v">8' + NB + '717,50 €</dd>', '<dd class="v">8' + NB + '697,50 €</dd>')
    a, b = row_by_attr(s, '<tr class="chx-r" data-charge="e869">')
    old = s[a:b]
    def ligne(etat, sous, ttc, tva, charge, nota, btn=''):
        return ('<tr class="chx-r" data-charge="%s">\n<td class="chx-et"><span class="piliqi-charges__etat"><span aria-hidden="true" class="piliqi-charges__case piliqi-charges__case--validee">✓</span>%s</span><small>%s</small></td>\n'
          '<td class="chx-d pcl-ty" data-l="Type et date"><b>Loyer</b><small>Pièce du 01/11/2027</small></td>\n'
          '<td class="chx-four" data-l="Fournisseur et n°"><b>SCI Talensac</b><small>N° LOY-11</small><small>%s</small></td>\n'
          '<td class="chx-d" data-l="Établissement">Nantes · Talensac</td>\n<td class="r chx-ttc" data-l="TTC"><b>%s</b></td>\n<td class="r chx-d" data-l="TVA déductible">%s</td>\n<td class="chx-a">%s</td>\n</tr>') % (charge, etat, sous, nota, ttc, tva, btn)
    nouv = (ligne('Validée', 'Validée par le cabinet', '2' + NB + '520,00 €', '420,00 €', 'e869', 'Corrigée le 03/12/2027 : extourne et charge nouvelle ci-dessous')
      + ligne('Extourne', 'Extourne de la charge LOY-11, par Jean P.', '−2' + NB + '520,00 €', '−420,00 €', 'e869x', 'Liée à la charge corrigée')
      + ligne('Validée', 'Validée par Jean P. le 03/12/2027', '2' + NB + '400,00 €', '400,00 €', 'e869n', 'Remplace la charge LOY-11 · motif : régularisation de charges de 2026 déjà passée', '<button class="fi-btn gray" type="button">Corriger</button>'))
    s = s[:a] + nouv + s[b:]
    s = rep(s, '<td class="r" data-l="TTC">4' + NB + '714,80 €</td><td class="r" data-l="TVA déductible">728,56 €</td>', '<td class="r" data-l="TTC">4' + NB + '594,80 €</td><td class="r" data-l="TVA déductible">708,56 €</td>')
    # TVA du mois et du trimestre, avec 20 € de TVA déductible en moins
    s = rep(s, '<dd class="v">1' + NB + '426,00 €</dd><dd class="s">achats 876,00 € + charges validées 550,00 €</dd>', '<dd class="v">1' + NB + '406,00 €</dd><dd class="s">achats 876,00 € + charges validées 530,00 €</dd>')
    s = rep(s, '<dd class="v">-148,89 €</dd>', '<dd class="v">-128,89 €</dd>')
    s = rep(s, '<dd class="v">-244,89 €</dd>', '<dd class="v">-224,89 €</dd>')
    s = rep(s, '3' + NB + '387,59 €</td><td class="piliqi-credit__montant" data-l="TVA du trimestre">1' + NB + '910,41 €</td><td class="piliqi-credit__montant" data-l="Crédit reporté de la période d’avant">600,00 €</td><td class="piliqi-credit__montant" data-l="TVA à payer">1' + NB + '310,41 €</td>',
                 '3' + NB + '367,59 €</td><td class="piliqi-credit__montant" data-l="TVA du trimestre">1' + NB + '930,41 €</td><td class="piliqi-credit__montant" data-l="Crédit reporté de la période d’avant">600,00 €</td><td class="piliqi-credit__montant" data-l="TVA à payer">1' + NB + '330,41 €</td>')
    s = rep(s, '3' + NB + '566,15 €</td><td class="piliqi-credit__montant" data-l="TVA du trimestre">1' + NB + '814,41 €</td><td class="piliqi-credit__montant" data-l="Crédit reporté de la période d’avant">600,00 €</td><td class="piliqi-credit__montant" data-l="TVA à payer">1' + NB + '214,41 €</td>',
                 '3' + NB + '546,15 €</td><td class="piliqi-credit__montant" data-l="TVA du trimestre">1' + NB + '834,41 €</td><td class="piliqi-credit__montant" data-l="Crédit reporté de la période d’avant">600,00 €</td><td class="piliqi-credit__montant" data-l="TVA à payer">1' + NB + '234,41 €</td>')
    s = rep(s, 'TVA du trimestre 1' + NB + '910,41 € − crédit reporté 600,00 € = 1' + NB + '310,41 € à payer.', 'TVA du trimestre 1' + NB + '930,41 € − crédit reporté 600,00 € = 1' + NB + '330,41 € à payer.')
    lien(n, 'Corriger', '17:N17.12-correction-charge-validee-formulaire-charge-edit')
    finish('images-module-17', n, s, 'Charges · charge corrigée', bande=[
      nouveau('Charges · charge corrigée', 'la liste du mois après « Corriger avec un motif » : la charge d’origine, son extourne et la charge nouvelle, liées, avec les totaux et la TVA du mois qui suivent', 'charges-et-tva.md l. 46'),
      ajout('l’extourne et la charge nouvelle se montrent à la société sous la charge d’origine, toutes deux au mois de TVA de la charge', 'charges-et-tva.md l. 46'),
      ajout('la TVA déductible du mois baisse de 20,00 € (420,00 € extournés, 400,00 € de la charge nouvelle) et la TVA du mois et du trimestre suivent', 'charges-et-tva.md l. 46 et l. 70')])


DEP_E171 = 'images-module-1d/images-module-17-E17.1-tva-de-la-societe-en-attente-de-votre-accord.html'
MOD_SVG = svg_of('images-module-1d/images-module-17-F17.4-E14.2-noter-une-ca3.html', 'data-a="crmod"')
MOIS27 = ['Janvier 2027', 'Février 2027', 'Mars 2027', 'Avril 2027', 'Mai 2027', 'Juin 2027', 'Juillet 2027', 'Août 2027', 'Septembre 2027', 'Octobre 2027']

def alerte_info(txt):
    svg = svg_of('images-module-10/N10.3-fenetre-modifier-credit-tva-depart.html', '<div class="alerte alerte--info"')
    return '<div class="alerte alerte--info" role="status">%s<div class="alerte__texte"><p>%s</p></div></div>' % (svg, txt)

# ------------------------------------------------------------------ E033
def E033():
    n = 'N17.1-saisie-ou-modification-credit-tva-societe-son-pr'
    s = rd(DEP_E171)
    corps = ('<p class="fi-desc">Indiquez le crédit de TVA de l’une de vos déclarations déposées, depuis le mois d’arrivée (janvier 2027), une fois ce mois terminé. PILIQI calcule votre TVA à partir du mois qui suit celui de la déclaration.</p><div class="fi-form">'
      + champ('Déclaration', sel(MOIS27, 'Octobre 2027'), full=True)
      + champ('Solde de la déclaration (€)', '<input inputmode="decimal" name="solde" type="text" value="0,00"/>', 'Négatif pour un crédit, 0,00 sans crédit. Un montant positif est refusé.', full=True)
      + alerte_info('Faites vérifier ce montant par votre expert-comptable : il figure à la ligne « Crédit de TVA à reporter » de votre déclaration. Une erreur fausse toute la TVA à payer qui suit.')
      + '</div>')
    pied = '<button class="fi-btn" type="button">Enregistrer</button><button class="fi-btn gray" data-a="mclose" type="button">Annuler</button>'
    s = need_voile_maq(s)
    s = add_window(s, fi_window('Indiquer mon crédit de TVA', corps, pied, 'w2'))
    lien(n, 'Enregistrer', '17:' + n + '-apres'); lien(n, 'Annuler', 'depart'); lien(n, 'Fermer', 'depart')
    lien(n, 'Déclaration', 'affichage'); lien(n, 'Solde de la déclaration (€)', 'affichage')
    finish('images-module-17', n, s, 'TVA · indiquer mon crédit de TVA', bande=[
      nouveau('TVA · indiquer mon crédit de TVA', 'fenêtre de saisie du crédit de TVA de départ par le propriétaire : la déclaration déposée choisie et son solde, négatif pour un crédit, 0,00 € sans crédit', 'charges-et-tva.md l. 106–107'),
      ajout('seules les périodes déjà déposées, depuis celle de l’arrivée, se proposent ; un solde positif est refusé avec sa phrase', 'charges-et-tva.md l. 106–107'),
      ajout('saisi par le propriétaire, le crédit est « à vérifier par votre comptable » quand la société en a un', 'charges-et-tva.md l. 114'),
      ajout('le geste porte son jeton de demande répétée et s’inscrit au journal d’audit de la société', 'charges-et-tva.md l. 115')])

def E033a():
    n = 'N17.1-saisie-ou-modification-credit-tva-societe-son-pr-apres'
    s = rd(DEP_E171)
    haut = ('<div class="piliqi-credit__message piliqi-credit__message--info" data-message-de-la-tva="a_verifier" role="status"><p class="piliqi-credit__titre">Crédit de TVA saisi : 0,00 € (déclaration d’octobre 2027), à vérifier par votre comptable</p><p>Il compte déjà dans votre TVA. Votre comptable le confirme ou le corrige.</p></div>')
    s = rep_re(s, r'<div class="piliqi-credit__message piliqi-credit__message--warning" data-message-de-la-tva="a_saisir".*?</div></div>', haut)
    table = ('<div class="pc-rep"><table data-declarations-du-credit=""><thead><tr><th>Déclaration</th><th class="num">Solde</th><th>État</th><th>Gestes</th><th><span class="sr">Actions</span></th></tr></thead><tbody>'
      '<tr data-declaration="cr1"><td><b>Octobre 2027</b><small class="blk">point de départ du report</small></td><td class="piliqi-credit__montant">0,00 €</td><td><span class="fi-badge info">À vérifier par votre comptable</span></td>'
      '<td class="pc-gestes"><span>Saisi par J. Morel (propriétaire) le 03/12/2027.</span></td><td><div class="pc-acts"><button class="fi-btn gray sm" data-a="crmod" data-d="0427" type="button">%s Modifier</button></div></td></tr></tbody></table></div>' % MOD_SVG)
    s = rep(s, '<p class="pc-txt">Aucun crédit de TVA indiqué pour le moment : tant qu’il manque, la TVA à payer est une estimation sans crédit.</p>', table)
    s = rep_re(s, r'<div class="pc-acts" style="margin-top:12px"><button class="fi-btn" data-a="crdecl".*?</button></div>', '')
    s = rep(s, 'Pour changer', 'Pour changer', 0) if False else s
    lien(n, 'Modifier', '17:N17.1-saisie-ou-modification-credit-tva-societe-son-pr')
    finish('images-module-17', n, s, 'TVA · crédit de TVA indiqué', bande=[
      nouveau('TVA · crédit de TVA indiqué', 'la page TVA après l’enregistrement du crédit de départ : le message « à saisir » laisse place à « à vérifier par votre comptable », la ligne du crédit montre son solde, son état et qui l’a saisi', 'charges-et-tva.md l. 114'),
      ajout('le crédit saisi compte déjà dans la TVA, que le comptable confirme ou corrige ; la CA3 de novembre ne change pas, son report étant de 0,00 €', 'charges-et-tva.md l. 108 et l. 114'),
      ajout('le propriétaire le change par « Modifier », et il repasse alors à vérifier', 'charges-et-tva.md l. 111 et l. 114')])


M1_MODEL = 'images-module-17/N17.8-retirer-un-compte-de-paiement-fenetre.html'
_w = model_window(M1_MODEL)
_svgs = re.findall(r'<svg.*?</svg>', _w, flags=re.S)
M1_ICON, M1_CLOSE, M1_ALERT, M1_LOCK, M1_BTN = _svgs[0], _svgs[1], _svgs[2], _svgs[3], _svgs[4]

def m1_window(titre, sous, corps, pied, large=False):
    return ('<div class="pile-m__voile modal-m"><div class="voile voile--centre"><section class="fenetre%s" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
      '<div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">%s</h2><p class="fenetre__sous-titre">%s</p></div>'
      '<button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div><div class="fenetre__corps">%s</div><div class="fenetre__pied">%s</div></section></div></div>') % (
      ' fenetre--large' if large else '', M1_ICON, titre, sous, M1_CLOSE, corps, pied)

def m1_alerte(txt, kind='info'):
    return '<div class="alerte alerte--%s" role="note">%s<div class="alerte__texte"><p>%s</p></div></div>' % (kind, M1_ALERT, txt)

def m1_code(aide):
    return ('<div class="confirmation">%s<div class="confirmation__corps"><div class="champ"><label class="champ__libelle" for="confirmation">Code de votre application d’authentification</label>'
      '<input class="champ__saisie champ__saisie--chiffres" id="confirmation" name="confirmation" type="text" value="" inputmode="numeric" placeholder="000 000" aria-describedby="confirmation-aide">'
      '<p class="champ__aide" id="confirmation-aide">%s</p></div></div></div>') % (M1_LOCK, aide)

def m1_champ(lb, val, aide='', ro=False, iid=''):
    iid = iid or 'c-' + re.sub(r'\W+', '', lb.lower())[:10]
    return ('<div class="champ"><label class="champ__libelle" for="%s">%s</label><input class="champ__saisie" id="%s" type="text" value="%s"%s>%s</div>') % (
      iid, lb, iid, val, ' readonly' if ro else '', ('<p class="champ__aide">%s</p>' % aide) if aide else '')

def m1_btn(txt, kind='principal', svg=True):
    return '<a class="bouton bouton--%s" href="#">%s%s</a>' % (kind, M1_BTN if (svg and kind == 'principal') else '', txt)

DEP_N174 = 'images-module-17/N17.4-mon-temps-saisie-et-semaine.html'
APRES_TEMPS = '17:N17.4-mon-temps-corrigee-retiree-facturee'

# ------------------------------------------------------------------ E071
def E071():
    n = 'N17.4-correction-saisie-temps-ligne-semaine-edition'
    s = rd(DEP_N174)
    corps = ('<div style="display:grid;gap:12px">' + m1_champ('Dossier', '0512 Hôtel des Tilleuls', ro=True) + m1_champ('Mission', 'Comptabilité', ro=True)
      + m1_champ('Date', '29/11/2027') + m1_champ('Durée', '1 h 45', 'Par exemple 1 h 45 ou 1,75 : la durée se contrôle ici, sans attendre le serveur.')
      + m1_champ('Note (facultatif)', 'Rapprochement')
      + m1_alerte('La correction garde l’ancienne valeur : la saisie se lira « Corrigée le 02/12/2027 · avant : 1 h 15 ». Une saisie reprise dans une facture d’honoraires émise ne se corrige pas.') + '</div>')
    pied = m1_btn('Annuler', 'secondaire') + m1_btn('Enregistrer la correction')
    s = add_window(s, m1_window('Corriger la saisie de temps', 'Hôtel des Tilleuls · lun. 29/11/2027', corps, pied))
    lien(n, 'Enregistrer la correction', APRES_TEMPS); lien(n, 'Annuler', 'depart'); lien(n, 'Fermer', 'depart')
    finish('images-module-17', n, s, 'Mon temps · corriger une saisie', bande=[
      nouveau('Mon temps · corriger une saisie', 'fenêtre de correction d’une ligne de la semaine : la durée passe de 1 h 15 à 1 h 45, l’ancienne valeur est gardée', 'equipe-du-cabinet.md l. 43'),
      ajout('chacun corrige ses seules saisies de temps, en ajout seul : la correction garde l’ancienne valeur', 'equipe-du-cabinet.md l. 43'),
      ajout('un temps repris dans une facture d’honoraires émise ne se corrige ni ne se retire', 'equipe-du-cabinet.md l. 43'),
      ajout('la correction porte son jeton de demande répétée et s’inscrit au journal d’audit du cabinet', 'demandes-repetees.md l. 26')])

# ------------------------------------------------------------------ E072
def E072():
    n = 'N17.4-retrait-saisie-temps-confirmation'
    s = rd(DEP_N174)
    corps = ('<div style="display:grid;gap:12px"><p><b>Atelier Morel · Paie et DSN</b><br><small class="muted">mar. 30/11/2027 · 0 h 45 · Bulletin de novembre</small></p>'
      + m1_alerte('La saisie reste dans la semaine, marquée « Retirée le 01/12/2027 » : elle ne s’efface pas, et le total ne la compte plus.') + '</div>')
    pied = m1_btn('Annuler', 'secondaire') + m1_btn('Retirer la saisie')
    s = add_window(s, m1_window('Retirer la saisie de temps', 'Atelier Morel · mar. 30/11/2027', corps, pied))
    lien(n, 'Retirer la saisie', APRES_TEMPS); lien(n, 'Annuler', 'depart'); lien(n, 'Fermer', 'depart')
    finish('images-module-17', n, s, 'Mon temps · retirer une saisie', bande=[
      nouveau('Mon temps · retirer une saisie', 'confirmation du retrait d’une saisie de temps : la saisie est marquée « Retirée le JJ/MM/AAAA » sans être effacée', 'equipe-du-cabinet.md l. 43'),
      ajout('chacun retire ses seules saisies de temps, en ajout seul : le retrait marque la saisie « Retirée le JJ/MM/AAAA » sans l’effacer', 'equipe-du-cabinet.md l. 43'),
      ajout('le retrait porte son jeton de demande répétée et s’inscrit au journal d’audit du cabinet', 'demandes-repetees.md l. 26')])


DEP_R142 = 'images-module-17/F17.12-R14.2-charges-collaboratrice.html'
def m1_select(lb, val):
    return '<div class="champ"><span class="champ__libelle">%s</span><span class="select13"><span>%s</span>%s</span></div>' % (lb, val, M1_SEL)
M1_SEL = svg_of(DEP_R142, 'class="select13"')

# ------------------------------------------------------------------ E142
def E142():
    n = 'N17.12-modification-charge-formulaire-edition'
    s = rd(DEP_R142)
    corps = ('<div style="display:grid;gap:12px"><p class="petit13">La charge est « à valider » : vous la modifiez avant de la valider. Chaque changement s’inscrit au journal d’audit de la société.</p>'
      '<div class="grille-champs">' + m1_select('Type de charge', 'Transport de marchandises') + m1_champ('Fournisseur', 'Fret Express (transitaire)') + m1_champ('N° de la pièce', 'FE-27-4410')
      + m1_champ('Date de la pièce', '14/11/2027') + m1_champ('Date de paiement', '26/11/2027', 'Le mois de TVA d’un service est celui du paiement : novembre 2027, plus « à confirmer au paiement ».')
      + m1_select('Établissement concerné', 'Toute la société') + '</div>'
      '<div class="grille-champs">' + m1_select('Taux', '20 %') + m1_champ('HT', '185,00') + m1_champ('TVA', '37,00') + m1_champ('TTC', '222,00')
      + m1_champ('TVA déductible proposée', '37,00', 'Toute la TVA de la ligne : un transport de marchandises.', ro=True) + '</div>'
      + m1_champ('Note', '') + '</div>')
    pied = m1_btn('Annuler', 'secondaire') + m1_btn('Enregistrer')
    s = add_window(s, m1_window('Modifier la charge', 'SAS Lebrun Mobile · novembre 2027', corps, pied, large=True))
    lien(n, 'Enregistrer', '17:' + n + '-apres'); lien(n, 'Annuler', 'depart'); lien(n, 'Fermer', 'depart')
    finish('images-module-17', n, s, 'Charges · modifier une charge', bande=[
      nouveau('Charges · modifier une charge', 'formulaire d’une charge « à valider » en modification : type, fournisseur, numéro et date de la pièce, date de paiement, établissement et une ligne par taux', 'charges-et-tva.md l. 33–37'),
      ajout('une ligne par taux : la TVA et le TTC se calculent depuis le HT ; la TVA déductible est proposée avec sa phrase grise', 'charges-et-tva.md l. 37 et l. 61'),
      ajout('le mois de TVA d’un service est celui du paiement quand il est saisi', 'charges-et-tva.md l. 75'),
      ajout('le geste porte son jeton de demande répétée et s’inscrit au journal d’audit de la société avec les anciennes et les nouvelles valeurs', 'charges-et-tva.md l. 48')])

def E142a():
    n = 'N17.12-modification-charge-formulaire-edition-apres'
    s = rd(DEP_R142)
    s = rep(s, '<main class="main" id="main">', '<main class="main" id="main">' + flash('Charge modifiée', 'La charge « Transport de marchandises » de Fret Express (transitaire) est enregistrée : elle reste « à valider ». Le geste est inscrit au journal d’audit de la société.'))
    s = rep(s, '<span class="petit13">N° FE-27-4410</span><span class="petit13">Plateforme agréée</span>', '<span class="petit13">N° FE-27-4410</span><span class="petit13">Plateforme agréée</span><span class="petit13">Modifiée par Inès B. le 03/12/2027</span>')
    finish('images-module-17', n, s, 'Charges · charge modifiée', bande=[
      nouveau('Charges · charge modifiée', 'la liste du mois après l’enregistrement de la modification : la charge reste « à valider », avec la mention de qui l’a modifiée', 'charges-et-tva.md l. 44 et l. 48')])


DEP_N134 = 'images-module-17/F17.12-N13.4-comptabilite-double-authentification.html'
DEP_FEC = 'images-module-17/F17.12-N13.4-comptabilite-remise-du-fec.html'
def ecritures_sans_fenetre():
    s = rd(DEP_N134)
    return remove_window(s)

def th(x): return x.replace(' ', NB)

# ------------------------------------------------------------------ E119
def E119():
    n = 'N17.12-saisie-ecriture-formulaire-nouvelle-ecriture'
    s = ecritures_sans_fenetre()
    ligne = lambda cpt, lib, aux, d, c: ('<tr><td><input class="champ__saisie" type="text" value="%s" aria-label="Compte"></td><td><span class="petit13">%s</span></td><td><input class="champ__saisie" type="text" value="%s" aria-label="Compte auxiliaire" placeholder="Compte de tiers seulement"></td>'
      '<td><input class="champ__saisie" type="text" value="%s" aria-label="Débit"></td><td><input class="champ__saisie" type="text" value="%s" aria-label="Crédit"></td></tr>') % (cpt, lib, aux, d, c)
    corps = ('<div style="display:grid;gap:12px"><p class="petit13">L’écriture naît au brouillard : vous pouvez la modifier ou la supprimer, et un rôle qui valide la valide. Validée, elle ne change plus.</p>'
      '<div class="grille-champs"><div class="champ"><span class="champ__libelle">Exercice</span><span class="select13"><span>Exercice 2027 · du 01/01/2027 au 31/12/2027</span>' + M1_SEL + '</span></div>'
      '<div class="champ"><span class="champ__libelle">Journal</span><span class="select13"><span>OD · Opérations diverses</span>' + M1_SEL + '</span></div>'
      + m1_champ('Date', '30/11/2027', 'D’un mois ouvert de l’exercice.') + m1_champ('Libellé', 'Commission bancaire de novembre') + '</div>'
      '<div class="grille-champs"><div class="champ"><span class="champ__libelle">Pièce</span><span class="select13"><span>Pièce interne</span>' + M1_SEL + '</span></div>'
      + m1_champ('Libellé de la pièce', 'Relevé des frais bancaires de novembre', 'PILIQI la numérote sans trou par exercice : PI-2027-0001.') + '</div>'
      '<div class="tab-ecr" style="overflow-x:auto"><table style="width:100%;border-collapse:collapse"><thead><tr><th style="text-align:left">Compte</th><th style="text-align:left">Intitulé</th><th style="text-align:left">Compte auxiliaire</th><th style="text-align:left">Débit</th><th style="text-align:left">Crédit</th></tr></thead><tbody>'
      + ligne('627', 'Frais bancaires', '', '18,50', '') + ligne('512', 'Banques', '', '', '18,50') + '</tbody></table></div>'
      '<p class="petit13"><b>Débit 18,50 € · Crédit 18,50 € · équilibrée.</b> Une ligne tient d’un seul côté, au moins deux lignes, des comptes de la liste en vigueur ; le débit égale le crédit au centime.</p></div>')
    pied = m1_btn('Annuler', 'secondaire') + m1_btn('Enregistrer au brouillard')
    s = add_window(s, m1_window('Saisir une écriture', 'SAS Lebrun Mobile · dossier <span class="nombre-fixe">0633</span>', corps, pied, large=True))
    lien(n, 'Enregistrer au brouillard', '17:' + n + '-apres'); lien(n, 'Annuler', 'depart'); lien(n, 'Fermer', 'depart')
    for lb in ['Exercice', 'Journal', 'Date', 'Libellé', 'Pièce', 'Libellé de la pièce', 'Compte', 'Compte auxiliaire', 'Débit', 'Crédit']:
        lien(n, lb, 'affichage')
    finish('images-module-17', n, s, 'Écritures · saisir une écriture', bande=[
      nouveau('Écritures · saisir une écriture', 'formulaire d’une écriture saisie d’un dossier « Tenue dans PILIQI » : journal, date, libellé, pièce, lignes au débit et au crédit', 'comptabilite.md l. 27–29'),
      ajout('une écriture saisie naît au brouillard, que son auteur modifie ou supprime et qu’un rôle qui valide valide ; validée, elle ne change plus', 'comptabilite.md l. 27'),
      ajout('sa validation exige sa pièce, ici une pièce interne que PILIQI numérote sans trou par exercice (« PI-2027-0001 »), avec son libellé et son calcul', 'comptabilite.md l. 29'),
      ajout('au moins deux lignes, chacune d’un seul côté et non nulle, le débit égal au crédit au centime, des comptes de la liste en vigueur et une date d’un exercice ouvert', 'comptabilite.md l. 29'),
      ajout('le collaborateur comptable saisit, valide, extourne et lettre ; le chef de mission a les droits de ceux qui le suivent', 'comptabilite.md l. 21 ; equipe-du-cabinet.md l. 25')])

def E119a():
    n = 'N17.12-saisie-ecriture-formulaire-nouvelle-ecriture-apres'
    s = ecritures_sans_fenetre()
    flash_html = flash('Écriture enregistrée au brouillard', 'La commission bancaire de novembre est au brouillard du journal OD, avec la pièce interne PI-2027-0001. Elle n’entre dans aucun état ni dans le FEC avant sa validation.')
    s = rep(s, '<main class="main" id="main">', '<main class="main" id="main">' + flash_html)
    s = rep(s, 'Toutes<span class="filtre__nombre">143</span>', 'Toutes<span class="filtre__nombre">144</span>')
    s = rep(s, 'Brouillards<span class="filtre__nombre">1</span>', 'Brouillards<span class="filtre__nombre">2</span>')
    s = rep_re(s, r'143 écritures · 2[\s\u202f\u00a0]024[\s\u202f\u00a0]418,73 € au débit\. Cliquez', lambda m: '144 écritures · 2' + m.group(0)[15] + '024' + m.group(0)[15] + '437,23 € au débit. Cliquez')
    nouvelle = ('<div class="ecriture13"><div class="ecriture13__tete"><span style="font-variant-numeric:tabular-nums">30/11</span><span class="code13">OD</span><span><b>Commission bancaire de novembre</b>'
      '<span class="ecriture13__qui">PI-2027-0001 · pièce interne · Paul R., Cabinet Exemple</span></span><span class="pastille pastille--attention"><span class="pastille__point"></span>Brouillard</span><span class="ecriture13__montant">18,50 €</span></div></div>')
    s = rep(s, '<div class="liste-ecritures13">', '<div class="liste-ecritures13">' + nouvelle)
    finish('images-module-17', n, s, 'Écritures · écriture au brouillard', bande=[
      nouveau('Écritures · écriture au brouillard', 'la liste des écritures après l’enregistrement : la nouvelle écriture est au brouillard, avec sa pièce interne et son auteur, et les compteurs suivent', 'comptabilite.md l. 27–29'),
      ajout('un brouillard n’entre ni dans un état ni dans le FEC ; il montre son auteur', 'comptabilite.md l. 27')])

# ------------------------------------------------------------------ E171
def E171():
    n = 'N17.12-mois-novembre-fige-confirmation-etat-fige'
    s = ecritures_sans_fenetre()
    s = rep(s, '<main class="main" id="main">', '<main class="main" id="main">' + flash('Novembre 2027 est figé', 'Le mois ne reçoit plus aucune écriture, hors celles d’inventaire de l’exercice. Le geste est tracé au journal du dossier.'))
    s = rep(s, '<span class="mois13--courant">Nov.<small>Ouvert</small></span><span>Déc.<small>Ouvert</small></span>', '<span class="mois13--fige">Nov.<small>Figé</small></span><span class="mois13--courant">Déc.<small>Ouvert</small></span>')
    s = rep_re(s, r'<a class="bouton bouton--secondaire" href="#"><svg.*?</svg>Figer novembre</a>', '')
    finish('images-module-17', n, s, 'Écritures · novembre figé', bande=[
      nouveau('Écritures · novembre figé', 'la page des écritures après le geste « Figer novembre » : novembre passe à « Figé », décembre devient le mois ouvert, le bouton disparaît', 'comptabilite.md l. 33'),
      ajout('chaque mois se fige d’un geste de qui tient la comptabilité, ici le chef de mission ; un mois figé ne reçoit plus aucune écriture, hors les écritures d’inventaire de son exercice', 'comptabilite.md l. 33 ; comptabilite.md l. 21'),
      ajout('le geste est tracé au journal du dossier et porte son jeton de demande répétée', 'production-comptable-du-cabinet.md l. 17')])

# ------------------------------------------------------------------ E302
def E302():
    n = 'N17.12-fec-produit-dossier-telechargement-etat-fec-prod'
    s = ecritures_sans_fenetre()
    s = rep(s, '<main class="main" id="main">', '<main class="main" id="main">' + flash('Écritures de l’exercice 2027 produites', 'L’extraction a passé les contrôles ; elle est gardée avec son empreinte, sa date et son auteur. Le geste est tracé au journal du dossier.'))
    cols = '--cols:minmax(0,1.5fr) minmax(0,1fr) minmax(0,1.2fr) minmax(0,1.6fr) 260px'
    bloc = ('<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Écritures de l’exercice en cours · exercice 2027</h2></div>'
      '<p class="petit13" style="margin:0">Tant que l’exercice n’est pas clos, la même extraction s’appelle « Écritures de l’exercice en cours », sans le nom d’un FEC. Elle compte les écritures validées, jamais le brouillard.</p>'
      '<div class="tab13 tab14" style="%s" role="table"><div class="tab13__tete" role="row"><span role="columnheader">Extraction</span><span role="columnheader">Produite le</span><span role="columnheader">Par</span><span role="columnheader">Empreinte et contrôle</span><span role="columnheader"></span></div>'
      '<div class="tab13__ligne" role="row"><div data-l="Extraction" role="cell"><span><b style="font-weight:600">142 écritures validées</b><span class="petit13">du 01/01/2027 au 30/11/2027</span></span></div>'
      '<div data-l="Produite le" role="cell">03/12/2027</div><div data-l="Par" role="cell">Paul R., Cabinet Exemple</div>'
      '<div data-l="Empreinte et contrôle" role="cell"><span><span class="petit13">SHA-256 3f9a4c…b71e</span><span class="pastille pastille--ok"><span class="pastille__point"></span>Contrôles passés</span></span></div>'
      '<div data-l="" role="cell" class="tab13__droite"><a class="bouton bouton--secondaire" href="#">Télécharger</a><a class="bouton bouton--secondaire" href="#">Produire de nouveau</a></div></div></div>'
      '<p class="petit13">Avant sa production, PILIQI contrôle chaque écriture équilibrée, les numéros continus par journal, les dates dans l’exercice, la pièce de chaque écriture et l’absence de ligne sans compte. « Télécharger » rend toujours le fichier déjà produit, à l’identique ; « Produire de nouveau » en donne un nouveau, gardé à côté.</p></section>') % cols
    s = rep(s, '<div><a class="bouton bouton--secondaire" href="#">Afficher 131 de plus</a></div></section>', '<div><a class="bouton bouton--secondaire" href="#">Afficher 131 de plus</a></div></section>' + bloc)
    lien(n, 'Télécharger', 'affichage'); lien(n, 'Produire de nouveau', 'depart')
    finish('images-module-17', n, s, 'Écritures · extraction produite', bande=[
      nouveau('Écritures · extraction produite', 'la page des écritures après « Produire le FEC » avec le code de double authentification : l’extraction est produite, gardée avec son empreinte, sa date, son auteur et son contrôle, et se télécharge', 'comptabilite.md l. 71–76'),
      ajout('exercice 2027 encore ouvert : la règle ne donne le nom de FEC qu’à un exercice clos, la même extraction s’appelle « Écritures de l’exercice en cours »', 'comptabilite.md l. 72 et l. 74'),
      ajout('chaque extraction se garde avec son empreinte, sa date, son auteur et son contrôle ; « Télécharger » rend toujours celle déjà produite, « Produire de nouveau » en donne une nouvelle, gardée à côté ; la page liste chaque production de l’exercice', 'comptabilite.md l. 76'),
      ajout('contrôles avant la production : écritures équilibrées, numéros continus par journal, dates dans l’exercice, pièce remplie, aucune ligne sans compte', 'comptabilite.md l. 75'),
      ajout('le chef de mission produit, avec la double authentification ; le geste est tracé au journal du dossier', 'comptabilite.md l. 21')])

# ------------------------------------------------------------------ E303
def E303():
    n = 'N17.12-fec-produit-remis-societe-etat-fec-remis'
    s = remove_window(rd(DEP_FEC))
    s = rep(s, '<main class="main" id="main">', '<main class="main" id="main">' + flash('FEC remis à la société', 'Le FEC de l’exercice 2027 a passé les contrôles et se lit désormais dans la société. Le geste est tracé au journal du dossier.'))
    s = rep(s, '<span class="petit13" style="align-self:center">Aucun FEC remis à ce jour : l’exercice 2026 a été tenu dans PILIQI</span>',
            '<span class="petit13" style="align-self:center">FEC de l’exercice 2027 remis par Cabinet Exemple le 03/12/2027 · Paul R. · empreinte SHA-256 8c1d5e…40aa · la société lit « FEC de l’exercice 2027 remis par Cabinet Exemple le 03/12/2027 »</span>')
    s = rep(s, 'Produire et remettre le FEC</a>', 'Produire et remettre un nouveau FEC</a>')
    lien(n, 'Produire et remettre un nouveau FEC', 'depart')
    finish('images-module-17', n, s, 'Écritures · FEC remis à la société', bande=[
      nouveau('Écritures · FEC remis à la société', 'la section « Remise du FEC à la société » après le geste : le FEC de l’exercice est remis, avec son auteur, sa date et son empreinte, et devient celui de la société', 'production-comptable-du-cabinet.md l. 25'),
      ajout('le FEC remis passe, avant sa remise, les contrôles du FEC de la société ; sa copie dans la société garde le fichier, son empreinte, sa description, l’exercice, le nom de son auteur et la date', 'production-comptable-du-cabinet.md l. 25'),
      ajout('la société le lit « FEC de l’exercice [AAAA] remis par [cabinet] le JJ/MM/AAAA » ; un livrable remis ne change plus, une correction est un nouveau livrable', 'production-comptable-du-cabinet.md l. 25 et l. 37')])


# ------------------------------------------------------------------ E300
DEP_R11 = 'images-module-17/R17.1-tva-noter-le-depot.html'
def E300():
    n = 'N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de'
    s = remove_window(rd(DEP_R11))
    s = rep(s, '<main class="main" id="main">', '<main class="main" id="main">' + flash('Dépôt noté', 'La CA3 de novembre 2027 est notée « déposée le 17/12/2027 », TVA nette due 7 855 €, avec l’accusé accuse-2027-12-0719.pdf en pièce jointe. La note ne s’efface jamais ; une erreur se corrige par une nouvelle note avec un motif.'))
    s = rep(s, '<span class="chiffre__valeur">Validée</span><span class="chiffre__detail">Circuit en six étapes</span>', '<span class="chiffre__valeur">Déposée</span><span class="chiffre__detail">Notée le 17/12/2027 par Claire D.</span>')
    s = rep(s, '<li class=""><span class="n17">4</span><b>Accord du client</b></li><li class=""><span class="n17">5</span><b>Télétransmise</b></li><li class=""><span class="n17">6</span><b>Accusé DGFiP</b></li>',
            '<li class="fait"><span class="n17">4</span><b>Déposée et notée</b><small>Déposée le 17/12/2027 par le cabinet, hors de PILIQI</small></li>')
    i = s.find('<div class="gestes13">'); j = div_end(s, i)
    assert 'Noter le dépôt' in s[i:j]
    s = s[:i] + s[j:]
    s = rep(s, '<span class="petit13">Déclaration de la période en cours</span>', '<span class="petit13">Déposée le 17/12/2027 · notée par le cabinet</span>')
    s = rep(s, '<span class="pastille pastille--ok"><span class="pastille__point"></span>Validée</span>', '<span class="pastille pastille--ok"><span class="pastille__point"></span>Déposée</span>')
    finish('images-module-17', n, s, 'TVA · CA3 déposée et notée', bande=[
      nouveau('TVA · CA3 déposée et notée', 'la page TVA d’un dossier non lié après la note du dépôt : la CA3 est « Déposée », la ligne de la période porte la date, et le bouton « Noter le dépôt » disparaît', 'declaration-de-tva.md l. 32'),
      ajout('la note de dépôt ne s’efface jamais ; une erreur se corrige par une nouvelle note avec un motif', 'declaration-de-tva.md l. 52'),
      ajout('dans la maquette, la fenêtre de départ dit 1 842 € et la page dit 7 855 € (7 854,70 €) : cette page garde le montant de la page', 'declaration-de-tva.md l. 32')])


# ------------------------------------------------------------------ E301
def E301():
    n = 'N17.2-feuille-maitresse-cycle-revision'
    s = rd('images-module-17/R17.2-revision-cycles-et-visas.html')
    i = s.index('<main class="main" id="main">'); j = s.index('</main>', i) + 7
    s = s[:i] + '<main class="main" id="main"><div class="empty"><b>Page introuvable.</b><p>Cette page n’existe pas ou n’est pas dans votre périmètre.</p></div></main>' + s[j:]
    finish('images-module-17', n, s, 'Révision · feuille maîtresse', bande=[
      nouveau('Révision · feuille maîtresse', 'le geste « Ouvrir la feuille maîtresse » d’un cycle de révision mène à la page de refus du serveur : la feuille maîtresse attend les définitions de l’éditeur et ne se dessine ni ne se code d’ici là', 'equipe-du-cabinet.md l. 52'),
      ajout('question ouverte (QW15-11) : le bouton « Ouvrir la feuille maîtresse » de la page de révision est dessiné ; il reste dans la page de départ tant que l’éditeur n’a pas tranché', 'equipe-du-cabinet.md l. 52')])


# ------------------------------------------------------------------ E304
DEP_N175 = 'images-module-1d/images-module-17-N17.5-honoraires-a-facturer-liste.html'
def E304():
    n = 'N17.5-honoraires-facturer-apres-emission-cinq-factures'
    s = rd(DEP_N175)
    a = s.index('<div class="tab13__ligne"'); b = s.index('<div class="barre17">')
    zone = s[a:b]
    # le tableau finit par </div> (tab13) : on découpe les lignes
    lignes = re.split(r'(?=<div class="tab13__ligne")', zone)
    lignes = [x for x in lignes if x]
    assert len(lignes) == 6, len(lignes)
    dernier = lignes[-1]
    fin_tab = '</div>'
    assert dernier.endswith(fin_tab)
    gardee = [l for l in lignes if 'À préciser' in l]
    assert len(gardee) == 1
    emises = [l for l in lignes if 'Prête' in l]
    assert len(emises) == 5
    gardee = gardee[0]
    if not gardee.endswith(fin_tab + fin_tab) and lignes.index(gardee) != len(lignes) - 1:
        pass
    # ligne gardée : on retire le </div> du tableau éventuellement collé à la dernière ligne
    def nettoie(x):
        return x[:-len(fin_tab)] if x is dernier else x
    nums = ['000295', '000296', '000297', '000298', '000299']
    new_rows = ''
    for l, num in zip(emises, nums):
        l = nettoie(l)
        l = rep(l, '<span class="pastille pastille--ok"><span class="pastille__point"></span>Prête</span>', '<span class="pastille pastille--ok"><span class="pastille__point"></span>Émise</span>')
        i = l.index('<div data-l="" role="cell" class="tab13__droite">')
        l = l[:i] + '<div data-l="" role="cell" class="tab13__droite"><span class="code13">FAC-CAB-2027-%s</span></div></div>' % num
        new_rows += l
    garde = nettoie(gardee)
    gabarit = s[s.index('<div class="tab13 tab14"'):a]
    carte_emises = ('<section class="carte"><div class="carte__tete"><h2 class="carte__titre"><svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>Émises à l’instant · 5 factures</h2></div>'
        + gabarit + new_rows + '</div>'
        + '<p class="petit13">Émises le 03/12/2027 dans la série « FAC » de Cabinet Exemple · Lyon 2e, chacune avec son jeton de demande ; elles ne changent plus, une erreur se corrige par un avoir.</p></section>')
    # l'ancien tableau : on ne garde que la ligne « À préciser »
    s = s[:a] + garde + '</div>' + s[b:]
    # on retire le bouton d'émission en lot (plus aucune ligne prête)
    i = s.index('<div class="barre17">'); j = div_end(s, i)
    assert 'Émettre les 5 factures prêtes' in s[i:j]
    s = s[:i] + s[j:]
    s = rep(s, 'À émettre · 6 lignes', 'À émettre · 1 ligne')
    # la carte des factures émises se pose avant la carte « À émettre »
    k = s.index('<section class="carte"><div class="carte__tete"><h2 class="carte__titre"><svg')
    s = s[:k] + carte_emises + s[k:]
    s = rep(s, '<main class="main" id="main">', '<main class="main" id="main">' + flash('5 factures émises', 'Les cinq factures prêtes sont émises dans la série « FAC » de Cabinet Exemple · Lyon 2e, de FAC-CAB-2027-000295 à FAC-CAB-2027-000299. Il reste une ligne à préciser : le temps de Mobile Express (0641).'))
    finish('images-module-17', n, s, 'Honoraires · cinq factures émises', bande=[
      nouveau('Honoraires · cinq factures émises', 'la page « Honoraires à facturer » après l’émission en lot : les cinq factures prêtes sont émises avec leur numéro de la série « FAC », la ligne « À préciser » reste à émettre', 'production-comptable-du-cabinet.md l. 28'),
      ajout('plusieurs factures prêtes s’émettent d’un geste, chacune avec son jeton ; la facture d’honoraires est une facture ordinaire de l’établissement, dans sa série « FAC » continue', 'production-comptable-du-cabinet.md l. 28 et l. 29'),
      ajout('données fixes : les numéros FAC-CAB-2027-000295 à 000299 suivent le dernier numéro montré (000294) ; aucune image n’en montre plus loin', 'production-comptable-du-cabinet.md l. 29')])


# ------------------------------------------------------------------ E305
DEP_N177 = 'images-module-17/N17.7-lettre-de-mission-signature-du-client.html'
def E305():
    n = 'N17.7-lecture-pdf-lettre-mission-version-2'
    s = remove_window(rd(DEP_N177))
    corps = ('<p class="w20-meta">lettre-de-mission-2028-v2.pdf · version 2 · 3 pages</p><div class="w20-lec" style="grid-template-columns:minmax(0,1fr)"><div class="w20-feuille" role="document" aria-label="Lettre de mission 2028, version 2">'
      '<div class="w20-entete"><div><h3>Cabinet Exemple</h3><small>Expert-comptable · Claire D., tableau de l’Ordre de Lyon, n° 14-0042871 · SIREN 009 900 119</small></div>'
      '<div style="text-align:right"><p><b>Lettre de mission 2028</b></p><p>Version 2 · du 02/12/2027</p></div></div>'
      '<p><small>Client</small></p><p><b>SAS Atelier Morel</b> · SIREN 001 122 332</p>'
      '<p><b>1. Missions</b></p><p>Présentation des comptes annuels ; paie et DSN (7 bulletins) ; juridique annuel. Pour la présentation des comptes, la mission a pour nature et pour objectif d’établir les comptes annuels sur la base des éléments fournis ; le référentiel est le plan comptable général ; la répartition des travaux est celle de la mission. Elle ne vise pas à déceler les fraudes.</p>'
      '<p><b>2. Honoraires</b></p><p>890,00 € HT par mois, facturés dans la série « FAC » de Cabinet Exemple · Lyon 2e.</p>'
      '<p><b>3. Mandat de télétransmission</b></p><p>Le cabinet télétransmet les CA3 de la société par [partenaire EDI], après son accord pour chacune, avec le télérèglement qu’elle choisit. Aucun identifiant ni mot de passe de votre espace professionnel n’est demandé.</p>'
      '<p><b>4. Droits et obligations</b></p><p>Les droits et les obligations de chaque partie sont ceux des règles professionnelles de l’Ordre des experts-comptables, auxquelles la lettre renvoie. Les clauses de l’article 28 du RGPD s’appliquent à la paie.</p>'
      '<p><b>5. Durée et renouvellement</b></p><p>Une année civile, renouvelée par tacite reconduction, sauf dénonciation selon les règles professionnelles.</p>'
      '<p><b>6. Déclaration de l’article 163</b></p><p>☑ Ce client n’avait pas d’autre expert-comptable (décret n° 2012-432, art. 163), case cochée par le cabinet avant sa signature.</p>'
      '<p><small>Signée par le cabinet le 02/12/2027 à 16:20 par Claire D., expert-comptable, tableau de l’Ordre de Lyon, n° 14-0042871.</small></p></div></div>')
    pied = m1_btn('Fermer', 'secondaire')
    s = need_w20(s)
    s = add_window(s, m1_window('Lire la lettre de mission', 'Cabinet Exemple · SAS Atelier Morel · version 2', corps, pied, large=True))
    lien(n, 'Fermer', 'depart')
    finish('images-module-17', n, s, 'Lettre de mission · lecture du PDF', bande=[
      nouveau('Lettre de mission · lecture du PDF', 'la lettre de mission (PDF, version 2) lue dans une fenêtre : identité du cabinet avec le tableau de l’Ordre et son numéro, missions, honoraires, mandat de télétransmission, droits et obligations, durée et renouvellement', 'equipe-du-cabinet.md l. 67'),
      ajout('pour la présentation des comptes : nature et objectif, référentiel, répartition des travaux, mention qu’elle ne vise pas à déceler les fraudes ; pour la paie, les clauses de l’article 28 du RGPD', 'equipe-du-cabinet.md l. 67'),
      ajout('le téléchargement n’est pas un écran : la fenêtre en montre le contenu ; « [partenaire EDI] » est la convention de la maquette', 'equipe-du-cabinet.md l. 67')])


# ------------------------------------------------------------------ E306 (et bandeaux .co)
def co(kind, titre, texte):
    if kind == 'ok':
        ic = '<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5" stroke-width="2"/></svg>'
    else:
        ic = '<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.25M12 7.75h.01" stroke-width="2"/></svg>'
    return '<div class="co %s" role="status">%s<div class="cot"><b>%s</b><p>%s</p></div></div>' % (kind, ic, titre, texte)

DEP_Q177 = 'images-module-17/Q17.7-arreter-les-comptes-option-a.html'
def E306():
    n = 'N17.7-comptes-arretes-apres-enregistrement-arrete-prop'
    s = remove_window(rd(DEP_Q177))
    i = s.index('</header>', s.index('<main class="main" id="main">')) + len('</header>')
    bloc = (co('ok', 'Comptes arrêtés par Gérant le 15/04/2028', 'L’arrêté de l’exercice 2027 est enregistré avec la double authentification. Les comptes de l’exercice ne changent plus : une correction passe par l’exercice suivant. Le rappel d’approbation des comptes dans les six mois de la clôture, et du dépôt au greffe, part de cet enregistrement.')
        + co('info', 'Question ouverte : l’option a ne s’applique pas', 'La décision de l’éditeur du 12/12/2026 s’applique en attendant : « Arrêter les comptes » est fait par qui tient la comptabilité. Cet écran montre le résultat de l’option a, sans plus.'))
    s = s[:i] + bloc + s[i:]
    finish('images-module-17', n, s, 'Comptabilité · comptes arrêtés', bande=[
      nouveau('Comptabilité · comptes arrêtés', 'la comptabilité du propriétaire après l’enregistrement de l’arrêté (option a de Q17.7) : « Comptes arrêtés par Gérant le 15/04/2028 », l’exercice 2027 ne change plus', 'comptabilite-cloture-banque-et-tresorerie.md l. 15'),
      ajout('question ouverte : l’option a (le comptable fige, le propriétaire enregistre l’arrêté de ses dirigeants) ne s’applique pas ; la décision du 12/12/2026 vaut en attendant, et cet écran n’est dessiné que pour qu’elle puisse se trancher', 'comptabilite-cloture-banque-et-tresorerie.md l. 15'),
      ajout('le rappel d’approbation des comptes, et du dépôt au greffe, part de l’arrêté', 'comptabilite-cloture-banque-et-tresorerie.md l. 18')])


# ------------------------------------------------------------------ crédit de départ : E200, E201, E205, E206
DEP_E142_14 = 'images-module-1d/images-module-14-E14.2-noter-une-ca3.html'
DEP_E142_17 = 'images-module-1d/images-module-17-F17.4-E14.2-noter-une-ca3.html'
_w = rd(DEP_E142_14); _a, _b = find_window(_w); _w = _w[_a:_b]
M14_CLOSE = _w[_w.index('<svg', _w.index('class="ib"')):_w.index('</svg>', _w.index('class="ib"')) + 6]
M14_OK = _w[_w.index('<svg', _w.index('<button type="button" class="b p">')):_w.index('</svg>', _w.index('<button type="button" class="b p">')) + 6]

def m14_window(titre, corps, pied):
    return ('<div class="pile-m__voile modal-m"><div class="ov"><div class="mod" role="dialog" aria-modal="true" aria-label="%s"><div class="mh"><h2>%s</h2>'
      '<button class="ib" data-a="mclose" aria-label="Fermer" type="button">%s</button></div><div class="mb">%s</div><div class="mf">%s</div></div></div></div>') % (titre, titre, M14_CLOSE, corps, pied)

def credit_corps(motif_lb):
    return ('<div class="stack">' + co('info', 'Crédit de TVA de départ · 3e trimestre 2027', 'Saisi par J. Masson (propriétaire) le 04/10/2027 : -600,00 €. Ce que vous saisissez naît vérifié ; le motif est obligatoire et s’inscrit au journal d’audit de la société.')
      + '<div class="fgrid"><label class="fl sm"><span>Déclaration</span><input name="decl" value="3e trimestre 2027" readonly></label>'
      '<label class="fl sm"><span>Solde de la déclaration (€)</span><input name="solde" value="-613,89" inputmode="decimal"><small class="lp-aide">Négatif pour un crédit, 0,00 sans crédit. Un montant positif est refusé.</small></label></div>'
      '<label class="fl"><span>' + motif_lb + '</span><input name="motif" value="Ligne 27 de la CA3 déposée le 19/10/2027 : crédit à reporter de 613,89 €."><small class="lp-aide">Obligatoire : sans motif, le geste est refusé.</small></label></div>')

def credit_pied(txt):
    return '<button type="button" class="b q">Annuler</button><button type="button" class="b p">' + M14_OK + txt + '</button>'

def credit_fenetre(dep, n, titre_fen, motif_lb, bouton, apres, titre_page, bande):
    s = remove_window(rd(dep))
    s = add_window(s, m14_window(titre_fen, credit_corps(motif_lb), credit_pied(bouton)))
    lien(n, bouton, apres); lien(n, 'Annuler', 'depart'); lien(n, 'Fermer', 'depart')
    return s, titre_page, bande

def credit_apres(dep, mode, titre_page, bande):
    """mode 'corrige' (crédit changé) ou 'confirme' (crédit gardé)."""
    s = remove_window(rd(dep))
    i = s.index('<div class="piliqi-credit__message piliqi-credit__message--info" data-message-de-la-tva="a_verifier"')
    j = div_end(s, i)
    # le bandeau « à vérifier » du haut est retiré
    k0 = s.rfind('<div class="pc-credit-haut">', 0, i)
    assert s[k0:i] == '<div class="pc-credit-haut">'
    k1 = div_end(s, k0)
    s = s[:k0] + s[k1:]
    if mode == 'corrige':
        msg = co('ok', 'Crédit corrigé et vérifié', 'Le crédit de TVA de départ du 3e trimestre 2027 est de -613,89 €, corrigé par Jean P. le 03/12/2027 avec son motif. Il est vérifié : ce que saisit le comptable naît vérifié.')
        montant_old, montant = '-600,00 €', '-613,89 €'
        badge = '<span class="fi-badge success">Vérifié par Jean P.</span>'
        gestes = '<span>Saisi par J. Masson (propriétaire) le 04/10/2027.</span><span>Corrigé par Jean P. le 03/12/2027.</span><span>Motif : ligne 27 de la CA3 du 19/10/2027.</span>'
    else:
        msg = co('ok', 'Crédit confirmé', 'Le crédit de TVA de départ du 3e trimestre 2027, -600,00 €, est marqué vérifié par Jean P. le 03/12/2027. Le bandeau « à vérifier » est retiré.')
        montant_old, montant = '-600,00 €', '-600,00 €'
        badge = '<span class="fi-badge success">Vérifié par Jean P.</span>'
        gestes = '<span>Saisi par J. Masson (propriétaire) le 04/10/2027.</span><span>Confirmé par Jean P. le 03/12/2027.</span>'
    h = s.index('</header>', s.index('<main class="main" id="main">')) + len('</header>')
    s = s[:h] + msg + s[h:]
    s = rep(s, '<p class="piliqi-credit__titre">Faites vérifier ce montant par votre expert-comptable.</p><p>Il figure à la ligne « Crédit de TVA à reporter » de votre déclaration. Une erreur fausse toute la TVA à payer qui suit.</p>',
            '<p class="piliqi-credit__titre">Ce montant est vérifié par votre expert-comptable.</p><p>Il figure à la ligne « Crédit de TVA à reporter » de votre déclaration. Une erreur fausse toute la TVA à payer qui suit.</p>')
    s = rep(s, '<td class="piliqi-credit__montant">' + montant_old + '</td>', '<td class="piliqi-credit__montant">' + montant + '</td>')
    s = rep(s, '<span class="fi-badge info">À vérifier par votre comptable</span>', badge)
    s = rep(s, '<span>Saisi par J. Masson (propriétaire) le 04/10/2027.</span>', gestes)
    return s


R112 = 'charges-et-tva.md l. 112'
def _finish_credit(dossier, n, s, titre, bande):
    finish(dossier, n, s, titre, bande=bande)

def E200():
    n = 'N14.2-tva-apres-confirmer-credit-bandeau-verifier-reti'
    s = credit_apres(DEP_E142_14, 'confirme', '', [])
    finish('images-module-14', n, s, 'TVA · crédit confirmé', bande=[
      nouveau('TVA · crédit confirmé', 'la page TVA après « Confirmer le crédit » : le bandeau « à vérifier » du haut est retiré et le crédit de départ est marqué vérifié par le comptable, avec sa date', R112),
      ajout('le comptable confirme ou corrige le crédit saisi par le propriétaire ; ce qu’il confirme ou saisit naît vérifié, et son état se lit à chaque affichage', R112),
      ajout('le geste porte son jeton de demande répétée et s’inscrit au journal d’audit de la société avec les anciennes et les nouvelles valeurs', 'charges-et-tva.md l. 115')])

def E201():
    n = 'N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob'
    s, t, b = credit_fenetre(DEP_E142_14, n, 'Corriger le crédit de TVA de départ', 'Motif de la correction', 'Enregistrer la correction', '14:' + n + '-apres', '', [])
    finish('images-module-14', n, s, 'TVA · corriger le crédit de départ', bande=[
      nouveau('TVA · corriger le crédit de départ', 'fenêtre « Corriger » du crédit de TVA de départ, vue par l’expert-comptable : le solde de la déclaration et un motif obligatoire', R112),
      ajout('un solde positif est refusé : « Une TVA à payer de votre déclaration a été payée avec elle : elle ne se reporte pas. Saisissez votre crédit en négatif, ou 0 € si vous n’en avez pas. »', 'charges-et-tva.md l. 107'),
      ajout('le motif est obligatoire ; ce que le comptable saisit naît vérifié ; aucun code de double authentification n’est demandé par la règle', R112)])

def E201a():
    n = 'N14.2-fenetre-corriger-credit-tva-depart-avec-motif-ob-apres'
    s = credit_apres(DEP_E142_14, 'corrige', '', [])
    finish('images-module-14', n, s, 'TVA · crédit de départ corrigé', bande=[
      nouveau('TVA · crédit de départ corrigé', 'la page TVA après la correction du crédit de départ : -613,89 €, vérifié, avec l’auteur, la date et le motif', R112)])

def E205():
    n = 'N17.4-correction-credit-tva-depart-champ-edition'
    s, t, b = credit_fenetre(DEP_E142_17, n, 'Corriger le crédit de TVA de départ', 'Motif de la correction', 'Enregistrer la correction', '17:' + n + '-apres', '', [])
    finish('images-module-17', n, s, 'TVA · correction du crédit de départ', bande=[
      nouveau('TVA · correction du crédit de départ', 'fenêtre ouverte par « Corriger » sur le bandeau du crédit « à vérifier » : le solde de la déclaration en édition et un motif obligatoire', R112),
      ajout('un solde positif est refusé : « Une TVA à payer de votre déclaration a été payée avec elle : elle ne se reporte pas. Saisissez votre crédit en négatif, ou 0 € si vous n’en avez pas. »', 'charges-et-tva.md l. 107'),
      ajout('le motif est obligatoire ; ce que le comptable saisit naît vérifié', R112)])

def E205a():
    n = 'N17.4-correction-credit-tva-depart-champ-edition-apres'
    s = credit_apres(DEP_E142_17, 'corrige', '', [])
    finish('images-module-17', n, s, 'TVA · crédit corrigé par le comptable', bande=[
      nouveau('TVA · crédit corrigé par le comptable', 'la page TVA après la correction : crédit de -613,89 €, vérifié, avec l’auteur, la date et le motif ; le bandeau « à vérifier » est retiré', R112)])

def E206():
    n = 'N17.4-modification-credit-tva-depart-expert-comptable'
    s, t, b = credit_fenetre(DEP_E142_17, n, 'Modifier le crédit de TVA de départ', 'Motif de la modification', 'Enregistrer la modification', '17:' + n + '-apres', '', [])
    finish('images-module-17', n, s, 'TVA · modifier le crédit de départ', bande=[
      nouveau('TVA · modifier le crédit de départ', 'fenêtre ouverte par « Modifier » sur la ligne du crédit, vue par l’expert-comptable déclaré : le solde de la déclaration en édition et un motif obligatoire', R112),
      ajout('l’expert-comptable déclaré indique et change le crédit de départ comme le comptable du cabinet lié ; ce qu’il saisit naît vérifié', 'charges-et-tva.md l. 111 et l. 112'),
      ajout('un solde positif est refusé : « Une TVA à payer de votre déclaration a été payée avec elle : elle ne se reporte pas. Saisissez votre crédit en négatif, ou 0 € si vous n’en avez pas. »', 'charges-et-tva.md l. 107')])

def E206a():
    n = 'N17.4-modification-credit-tva-depart-expert-comptable-apres'
    s = credit_apres(DEP_E142_17, 'corrige', '', [])
    for a, b in [('Crédit corrigé et vérifié', 'Crédit modifié et vérifié'), ('corrigé par Jean P.', 'modifié par Jean P.'), ('Corrigé par Jean P.', 'Modifié par Jean P.')]:
        s = rep(s, a, b)
    finish('images-module-17', n, s, 'TVA · crédit modifié par le comptable', bande=[
      nouveau('TVA · crédit modifié par le comptable', 'la page TVA après la modification du crédit de départ : -613,89 €, vérifié, avec l’auteur, la date et le motif', 'charges-et-tva.md l. 112')])

PAGES = {k: v for k, v in globals().items() if re.match(r'^E\d+a?$', k)}
if __name__ == '__main__':
    for a in sys.argv[1:]:
        PAGES[a]()
    merge_liens()
