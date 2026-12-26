import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
def faire(annule):
    s = lire('images-module-05/N5.9-carte-achats-a-verifier.html')
    s = nettoie(s)
    n0 = s.count('data-a-faire="nomination"')
    assert n0 == 1
    s = re.sub(r'<li data-a-faire="nomination".*?</li>', '', s, count=1, flags=re.S)
    assert 'data-a-faire="nomination"' not in s
    if annule:
        s = flash(s, 'La nomination est annulée', 'K. Benali redevient vendeur, avec ses autorisations d’avant. Votre choix est inscrit au journal d’audit.')
        nom = 'N5.9-annulation-nomination-administrateur'; t = 'Nomination annulée'
        bande_ = [
         NOUV + 'Annulation de la nomination d’un administrateur : la carte « En attente » de K. Benali disparaît de l’« À faire » et un bandeau dit que la nomination est annulée (comptes-et-equipe.md l. 43 et l. 44).',
         '<b>Ajout</b> · la nomination reste dans l’« À faire » jusqu’à ce que le propriétaire l’annule ou la garde : une fois annulée, sa carte part (comptes-et-equipe.md l. 43).',
         '<b>Ajout</b> · le compte redevient ce qu’il était, vendeur, avec ses autorisations d’avant ; le choix est inscrit au journal d’audit (comptes-et-equipe.md l. 43 et l. 44).',
        ]
    else:
        s = flash(s, 'La nomination est gardée', 'K. Benali reste responsable de Paris 11e · Oberkampf. Votre choix est inscrit au journal d’audit.')
        nom = 'N5.9-nomination-administrateur-gardee'; t = 'Nomination gardée'
        bande_ = [
         NOUV + 'Nomination d’un administrateur gardée : la carte « En attente » de K. Benali disparaît de l’« À faire » et un bandeau dit que la nomination est gardée (comptes-et-equipe.md l. 43 et l. 44).',
         '<b>Ajout</b> · la nomination reste dans l’« À faire » jusqu’à ce que le propriétaire l’annule ou la garde : une fois gardée, sa carte part (comptes-et-equipe.md l. 43).',
         '<b>Ajout</b> · le compte garde son rôle de responsable ; le choix est inscrit au journal d’audit (comptes-et-equipe.md l. 43 et l. 44).',
        ]
    s = titre(s, t)
    s = marques_css(s)
    s = bande(s, bande_)
    ecrire('images-module-24', nom, s)
    liens('E013' if annule else 'E014', [])
faire(True); faire(False)
