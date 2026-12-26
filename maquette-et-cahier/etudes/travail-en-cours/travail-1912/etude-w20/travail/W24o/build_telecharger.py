import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24o')
from telecharger import *

D = 'images-module-14'
def av(n): return rd(T + 'avant/%s/%s.html' % (D, n))

def refaire(n, fabrique, premiere, remplacements=(), debut='<section class="carte">'):
    s = av(n)
    assert s.count(debut) == 1
    i = s.index(debut); j = s.rindex('</div></main>')
    s = s[:i] + fabrique(s[i:j]) + s[j:]
    s = avec_style(s)
    s = bande(s, premiere, remplacements)
    wr(EC + D + '/' + n + '.html', s)

R_BANDEAU = ('style de l’espace du cabinet : cases en liste, boutons de période, établissements en cases.',
             'les cartes de l’écran 214 sont reprises (client, période et documents, documents trouvés, format et téléchargement), avec les cases en liste, les boutons de période et les établissements en cases.')
R_LISTE = ('la liste de 1 482 documents choisis un par un n’est plus montrée : le bouton « Préparer le téléchargement » prépare le ZIP en arrière-plan, le lien de 7 jours est dans « Vos téléchargements »',
           'la liste de 1 482 documents choisis un par un revient dans la carte « Documents trouvés » (cases à cocher, « Tout sélectionner », pagination, total de la sélection) : le bouton « Préparer le téléchargement » prépare le ZIP des documents choisis en arrière-plan, le lien de 7 jours est dans « Vos téléchargements »')

refaire('R14.4-telecharger-les-documents', lambda old: contenu(True, False, False), LIGNE_PRINC, [R_BANDEAU, R_LISTE])
refaire('R14.4-clients-du-membre', lambda old: contenu(False, True, False), LIGNE_PRINC)
refaire('R14.4-aucun-dossier', lambda old: contenu(False, False, True), LIGNE_PRINC,
        [('message au lieu du formulaire : aucun dossier', 'message dans la carte du client, les cartes du modèle restant vides et leurs gestes refusés : aucun dossier')])

# ---- page 11 : « Vos téléchargements » dans la carte du modèle
def liste(old):
    lignes = re.findall(r'<div class="tab13__ligne" role="row">(.*?)</div></div></div>(?=<div class="tab13__ligne"|</div><p class="petit13")', old, re.S)
    assert len(lignes) == 5, len(lignes)
    rows = ''
    for l in lignes:
        c1 = re.search(r'data-l="Téléchargement" role="cell">(.*?)</div><div data-l="État"', l, re.S).group(1)
        c2 = re.search(r'data-l="État" role="cell">(.*?)</div><div data-l=""', l, re.S).group(1)
        c3 = re.search(r'class="tab13__droite">(.*)$', l, re.S).group(1)
        rows += '<tr><td>%s</td><td>%s</td><td class="r">%s</td></tr>' % (c1, c2, c3 + '</div>')
    note = re.search(r'<p class="petit13" style="margin-top:10px">.*?</p>', old, re.S).group(0)
    tab = ('<div class="pg-tw defile"><table class="pg-t tl24"><thead><tr><th>Téléchargement</th><th>État</th><th><span class="sr">Action</span></th></tr></thead><tbody>%s</tbody></table></div>' % rows)
    note2 = '<p class="petit13" style="margin-top:6px">La liste se relit d’elle-même tant qu’un téléchargement est en préparation.</p>'
    return '<div class="fi-stack dl24">%s</div>' % sec('Vos téléchargements des sept derniers jours', tab + note.replace('margin-top:10px', 'margin-top:10px') + note2)

refaire('R14.4-telechargement-pret-et-expire', liste, LIGNE_PRINC)
print('ok')
