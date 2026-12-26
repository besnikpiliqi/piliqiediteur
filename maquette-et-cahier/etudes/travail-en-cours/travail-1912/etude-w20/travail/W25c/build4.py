import sys; sys.path.insert(0,'.')
from lib_c import *
n17 = rd(ec('images-module-17/N17.4-mon-temps-saisie-et-semaine.html'))
r17 = rd(ec('images-module-17/R17.1-tva-noter-le-depot.html'))

nav = get_nav(r17)
# la page de départ a une fenêtre ouverte : son menu est « inert » ; ici rien n'est ouvert
nav = allume(nav, 'Mon temps')
hdr = get_header(r17).replace('<header class="top" inert>', '<header class="top">')
base = replace_header(n17, hdr)
base = replace_nav(base, nav)
base = ensure_css(base, MARQUES_CSS, '.marque--nouveau{')
assert 'inert' not in base[base.find('<body'):]

ROW = ('<div class="tab13__ligne" role="row"><div data-l="Date" role="cell">%s</div><div data-l="Dossier" role="cell">%s</div><div data-l="Mission" role="cell">%s</div>'
       '<div data-l="Durée" role="cell"><b>%s</b></div><div data-l="Note" role="cell">%s</div><div data-l="" role="cell" class="tab13__droite">'
       '<a class="bouton bouton--secondaire" href="#">Corriger</a><a class="bouton bouton--secondaire" href="#">Retirer</a></div></div>')
semaine = [
 ('lun. 29/11', 'Atelier Morel', 'Comptabilité', '1 h 30', 'Visa de la révision de novembre', 90),
 ('mar. 30/11', 'Hôtel des Tilleuls', 'Comptabilité', '0 h 45', 'Relecture de la CA3 d’octobre', 45),
 ('mer. 01/12', 'Mobile Express', 'Comptabilité', '2 h 15', 'Revue des comptes de novembre', 135),
 ('jeu. 02/12', 'Boulangerie des Quais', 'Comptabilité', '1 h 00', 'Identification du client', 60),
 ('ven. 03/12', 'Atelier Morel', 'Comptabilité', '0 h 30', 'Questions au client', 30),
]
def hm(mn):
    return '%d h %02d' % (mn // 60, mn % 60)

def page(rows, total_mn, saisie, banniere=None):
    m = get_main(n17)
    m = once(m, ' (equipe-du-cabinet.md l. 43)', '', 'citation')
    m = sub1(m, r'(<div class="tab13__tete" role="row">.*?</div>)(<div class="tab13__ligne".*)(</div></div><p class="petit13"><b>Total : [^<]*</b></p>)',
             lambda x: x.group(1) + ''.join(ROW % r[:5] for r in rows) + x.group(3), 'lignes')
    m = once(m, '<b>Total : 10 h 45</b>', '<b>Total : %s</b>' % hm(total_mn), 'total')
    dossier, mission, date, duree, note = saisie
    m = once(m, '<span>0427 Atelier Morel</span>', '<span>%s</span>' % dossier, 'dossier')
    m = once(m, 'id="t-du" type="text" value="1 h 45"', 'id="t-du" type="text" value="%s"' % duree, 'duree')
    m = once(m, 'id="t-nt" type="text" value="Questions au client"', 'id="t-nt" type="text" value="%s"' % note, 'note')
    if banniere:
        m = once(m, '<div class="page-m1">', '<div class="page-m1">' + banniere, 'banniere')
    return m

# ---- page 4
m = page(semaine, 360, ('0512 Hôtel des Tilleuls', 'Comptabilité', '03/12/2027', '1 h 15', 'Rapprochement bancaire'))
d = strip_marques(replace_main(base, m))
d = set_title(d, 'Mon temps · propriétaire du cabinet')
d = bande(d, [
 nouvel('Mon temps de Claire D.', 'la page « Mon temps » de Claire D., propriétaire du cabinet, dans l’espace du cabinet : sa saisie du temps passé et sa semaine, sur les dossiers où elle a un rôle (equipe-du-cabinet.md l. 43).'),
 ajout('chacun saisit son temps passé, que le signataire et le chef de mission lisent pour leur dossier ; Claire D. est signataire de 0427, 0512 et 0719 et chef de mission de 0641, et la page ne montre que ses saisies, aucun membre ne lisant le temps d’un autre (equipe-du-cabinet.md l. 43 ; donnees-fixes-des-images.md l. 334).'),
 ajout('chacun corrige ou retire ses seules saisies, en ajout seul : la correction garde l’ancienne valeur, le retrait marque la saisie « Retirée le JJ/MM/AAAA » sans l’effacer, et un temps repris dans une facture d’honoraires émise ne se corrige ni ne se retire (equipe-du-cabinet.md l. 43).'),
 ajout('la durée se contrôle dans la page, sans appel au serveur ; chaque saisie porte son jeton de demande répétée (paiements-et-avoirs.md l. 102).'),
 ajout('en-tête de Claire D. et menu de son espace du cabinet de la page de départ, « Mon temps » allumé ; la semaine du 29/11 au 03/12/2027 totalise 6 h 00 (1 h 30 + 0 h 45 + 2 h 15 + 1 h 00 + 0 h 30).'),
])
wr(ec('images-module-17/R17.1-mon-temps-proprietaire-du-cabinet.html'), d)

# ---- après : la saisie ajoutée
rows2 = semaine + [('ven. 03/12', 'Hôtel des Tilleuls', 'Comptabilité', '1 h 15', 'Rapprochement bancaire', 75)]
m2 = page(rows2, 435, ('0512 Hôtel des Tilleuls', 'Comptabilité', '03/12/2027', '', ''),
          '<div style="margin:0 0 16px">' + ok_alert('Temps ajouté : 1 h 15 sur le dossier 0512 Hôtel des Tilleuls.') + '</div>')
a = strip_marques(replace_main(base, m2))
a = set_title(a, 'Temps ajouté · mon temps du propriétaire du cabinet')
a = bande(a, [
 nouvel('Temps ajouté', '« Mon temps » de Claire D. après « Ajouter le temps » : la saisie du 03/12/2027 (1 h 15, dossier 0512 Hôtel des Tilleuls, « Rapprochement bancaire ») est dans la semaine, qui totalise 7 h 15 (equipe-du-cabinet.md l. 43).'),
 ajout('la saisie est en ajout seul : elle ne se corrige ni ne se retire qu’en gardant l’ancienne valeur ; 6 h 00 + 1 h 15 = 7 h 15 (equipe-du-cabinet.md l. 43).'),
])
a = ensure_css(a, '.alerte--ok{background:var(--m1-ok-fond);color:var(--m1-ok-texte)}', '.alerte--ok{')
wr(ec('images-module-17/R17.1-mon-temps-proprietaire-du-cabinet-apres.html'), a)
print('ok')
