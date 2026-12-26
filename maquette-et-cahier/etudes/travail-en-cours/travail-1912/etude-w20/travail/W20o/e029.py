import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

D = 'images-module-1d/images-module-09-E9.7-charges-a-valider-d-une-facture-recue.html'
REG = 'charges-et-tva.md l. 46 ; emails-audit-fichiers.md l. 95'

# la fenêtre de confirmation
p = Page(D)
p.titre('Supprimer une charge · confirmation')
p.nettoyer().css_marque()
corps = ('<div style="padding-top:18px"><p>Supprimer la charge <b>Carburant · Station du Canal</b> (84,00 € TTC, pièce du 27/11/2027) ? Sa pièce « ticket-station-du-canal.jpg » est effacée avec elle.</p>'
         '<p>Elle n’est pas encore validée : seule une charge validée ne s’efface jamais.</p></div>')
fen = ('<section class="fenetre" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre"><div class="fenetre__tete"><span class="fenetre__icone">%s</span>'
       '<div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Supprimer la charge</h2><p class="fenetre__sous-titre">Montreuil · Croix-de-Chavaux · novembre 2027</p></div>'
       '<button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div><div class="fenetre__corps">%s</div>'
       '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--danger" href="#">%sSupprimer</a></div></section>'
       % (icone('m14.74 9-.346 9m-4.788 0L9.26 9m9.968-3.21c.342.052.682.107 1.022.166m-1.022-.165L18.16 19.673a2.25 2.25 0 0 1-2.244 2.077H8.084a2.25 2.25 0 0 1-2.244-2.077L4.772 5.79m14.456 0a48.108 48.108 0 0 0-3.478-.397m-12 .562c.34-.059.68-.114 1.022-.165m0 0a48.11 48.11 0 0 1 3.478-.397m7.5 0v-.916c0-1.18-.91-2.164-2.09-2.201a51.964 51.964 0 0 0-3.32 0c-1.18.037-2.09 1.022-2.09 2.201v.916m7.5 0a48.667 48.667 0 0 0-7.5 0', 20), SVG_FERMER, corps,
          icone('m14.74 9-.346 9m-4.788 0L9.26 9m9.968-3.21c.342.052.682.107 1.022.166m-1.022-.165L18.16 19.673a2.25 2.25 0 0 1-2.244 2.077H8.084a2.25 2.25 0 0 1-2.244-2.077L4.772 5.79m14.456 0a48.108 48.108 0 0 0-3.478-.397m-12 .562c.34-.059.68-.114 1.022-.165m0 0a48.11 48.11 0 0 1 3.478-.397m7.5 0v-.916c0-1.18-.91-2.164-2.09-2.201a51.964 51.964 0 0 0-3.32 0c-1.18.037-2.09 1.022-2.09 2.201v.916m7.5 0a48.667 48.667 0 0 0-7.5 0', 18) + ' '))
p.voile(fen)
p.bande([
    li_nouveau('Confirmation « Supprimer » une charge à valider', 'la fenêtre qui demande de confirmer la suppression de la charge Carburant · Station du Canal, non validée, avec « Annuler » et « Supprimer »', REG),
    li_ajout('avant la validation, qui a déposé la charge ou qui valide la supprime ; ses fichiers sont effacés avec elle', REG),
])
print(p.ecrire('images-module-09', 'N9.7-confirmation-supprimer-charge-valider'))

# la page d'après
a = Page(D)
a.titre('Charge supprimée · charges de novembre')
a.nettoyer().css_marque()
css_ok(a)
a.rem_re(r'<tr class="chx-r" data-charge="pc33">.*?</tr>', '')
a.rem('<dd class="v">6</dd>', '<dd class="v">5</dd>')
a.rem_re(r'<button aria-label="Carburant, novembre 2027 : À valider"[^>]*>!</button>',
         '<button aria-label="Carburant, novembre 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0641" data-m="soc" data-ty="carburant" data-ym="2027-11" title="Rien de saisi : ajouter une charge carburant, novembre 2027" type="button">·</button>')
a.rem('<div class="fi-stack">', '<div class="fi-stack">' + alerte_ok('Charge supprimée : Carburant · Station du Canal, 84,00 € TTC. Sa pièce est effacée avec elle.'))
a.bande([
    li_nouveau('Charges · après la suppression d’une charge', 'la charge Carburant · Station du Canal a quitté la liste de novembre, « À valider par le cabinet » passe de 6 à 5 et la case de carburant de novembre redevient « rien de saisi »', REG),
    li_ajout('bandeau de réussite : la charge et sa pièce sont supprimées', REG),
])
print(a.ecrire('images-module-09', 'N9.7-confirmation-supprimer-charge-valider-apres'))
