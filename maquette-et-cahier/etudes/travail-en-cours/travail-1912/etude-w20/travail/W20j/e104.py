import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
DEP = 'images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html'
NOM = 'N24.1-retrait-invitation-envoyee-cabinet-confirmation'
# --- fenêtre
s = nettoie(lire(DEP))
corps = ('<div class="p21-bloc"><p class="p24-sous">Vous retirez l’invitation envoyée à cette entreprise, qui n’a pas encore répondu.</p>'
 '<ul class="liste-donnees"><li><span>Entreprise invitée</span> <b>SARL Boulangerie des Quais · SIREN <span class="nombre-fixe">004 981 270</span></b></li>'
 '<li><span>Envoyée le</span> <b>28/11/2027</b></li><li><span>Expire le</span> <b>05/12/2027</b></li></ul>'
 + alerte('info', 'Retirée, l’invitation prend fin : l’entreprise ne peut plus l’accepter, et aucun lien n’en naît.') + '</div>')
s = fenetre(s, 'poubelle', 'Retirer l’invitation', 'Cabinet Exemple', corps, 'Annuler', 'Retirer l’invitation', danger=True)
s = titre(s, 'Retrait d’une invitation du cabinet')
s = marques_css(s)
s = bande(s, [
 NOUV + 'Retrait d’une invitation envoyée par le cabinet : la confirmation que le propriétaire du cabinet voit en cliquant « Retirer » sur une invitation sans réponse, avec « Annuler » et « Retirer l’invitation » (cabinets.md l. 43 et l. 45).',
 '<b>Ajout</b> · seul le propriétaire du cabinet retire une invitation, tant qu’aucun lien n’en est né (cabinets.md l. 43 ; cabinets.md l. 45).',
 '<b>Ajout</b> · la fenêtre rappelle l’entreprise invitée, son SIREN et les dates de l’invitation, déjà lues dans la liste « Invitations envoyées » (cabinets.md l. 45).',
])
ecrire('images-module-24', NOM, s)
# --- après
s = nettoie(lire(DEP))
m = re.search(r'<li><span class="liste13__icone[^>]*>(?:(?!</li>).)*?SARL Boulangerie des Quais.*?</li>', s, re.S)
assert m and m.group(0).count('<li>') == 1
s = s[:m.start()] + s[m.end():]
s = rep(s, '<br/>Invitation envoyée le 28/11/2027 · expire le 05/12/2027</small>', '<br/>dossier non lié</small>')
s = rep(s, '<span class="pastille pastille--info"><span class="pastille__point"></span>Invitation envoyée</span>', '<span class="pastille pastille--neutre"><span class="pastille__point"></span>Non lié</span>')
assert 'pastille--neutre{' in s
s = flash(s, 'Invitation retirée', 'L’invitation à SARL Boulangerie des Quais est retirée : aucun lien n’en naîtra.')
s = titre(s, 'Invitation du cabinet retirée')
s = marques_css(s)
s = bande(s, [
 NOUV + 'Invitation retirée : après « Retirer l’invitation », la ligne de SARL Boulangerie des Quais a quitté la liste « Invitations envoyées » et un bandeau le dit (cabinets.md l. 43 et l. 45).',
 '<b>Ajout</b> · le cabinet retire l’invitation tant qu’aucun lien n’en est né ; une invitation retirée n’est plus ouverte (cabinets.md l. 45).',
 '<b>Ajout</b> · le dossier 0719 de SARL Boulangerie des Quais n’est plus « en invitation » : il redevient « Non lié », puisqu’un dossier est non lié, en invitation, lié ou au lien terminé (equipe-du-cabinet.md l. 61).',
])
ecrire('images-module-24', NOM + '-apres', s)
liens('E104', [
 {"page": NOM, "libelle": "Annuler", "cible": "depart"},
 {"page": NOM, "libelle": "Fermer", "cible": "depart"},
 {"page": NOM, "libelle": "Retirer l’invitation", "cible": "24:" + NOM + "-apres"},
])
