import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20a')
from lib import *
DEP='images-module-1d/images-module-15-E15.3-090-fil-paie.html'
DOS='images-module-15'
NOM='N15.3-fenetre-nouveau-fil-client-j-morel-j-masson-suje'
SUJ='Acompte de la facture Martel du 18/11'
MSG='Bonjour, l’acompte de 30 % a été versé le 20/11 par virement. Pouvez-vous le rapprocher sur le relevé du Crédit Mutuel ? Merci.'
ATT='<div class="attrow"><label class="b q s filebtn">'+svg(ICO_CLIP,16)+'Joindre des fichiers<input type="file" multiple accept=".pdf,.jpg,.jpeg,.png,.heic"></label><span class="fname sf15-mut">PDF, JPEG, PNG ou photo d’iPhone · dix fichiers au plus · 10 Mo chacun</span></div>'
FEN=('<section class="fenetre" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
 '<div class="fenetre__tete"><span class="fenetre__icone">'+svg('M7.5 8.25h9m-9 3H12m-9.75 1.51c0 1.6 1.123 2.994 2.707 3.227 1.129.166 2.27.293 3.423.379.35.026.67.21.865.501L12 21l2.755-4.133a1.14 1.14 0 0 1 .865-.501 48.172 48.172 0 0 0 3.423-.379c1.584-.233 2.707-1.626 2.707-3.228V6.741c0-1.602-1.123-2.995-2.707-3.228A48.394 48.394 0 0 0 12 3c-2.392 0-4.744.175-7.043.513C3.373 3.746 2.25 5.14 2.25 6.741v6.018Z',22)+'</span>'
 '<div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Nouveau fil</h2><p class="fenetre__sous-titre">Conversation avec le Cabinet Exemple</p></div>'
 '<button type="button" class="bouton-fermer" aria-label="Fermer">'+svg(ICO_X,20)+'</button></div>'
 '<div class="fenetre__corps" style="display:grid;gap:14px">'
 '<div class="champ"><label class="champ__libelle" for="sj">Sujet</label><input class="champ__saisie" id="sj" type="text" value="'+SUJ+'"><p class="champ__aide">Le sujet est obligatoire : il nomme le fil dans la liste.</p></div>'
 '<div class="champ"><label class="champ__libelle" for="pm">Premier message</label><textarea class="champ__saisie" id="pm" rows="4" placeholder="">'+MSG+'</textarea></div>'
 +ATT+
 '<label class="case13"><input type="checkbox"><span>Concerne la paie<small>La marque « Paie » ne s’enlève jamais. Seuls le propriétaire et les comptes qui ont l’autorisation « Paie » lisent ce fil, du côté de la société ; du côté du cabinet, le gestionnaire de paie et le signataire du dossier.</small></span></label>'
 '</div><div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">'+svg(ICO_AVION,18)+'Créer le fil</a></div></section>')
BANDE=[nouveau('Nouveau fil','la fenêtre qui s’ouvre depuis « Nouveau fil » de « Messages » de « Mon cabinet », au-dessus de l’écran 090 gardé tel qu’il est ; un sujet, un premier message, des fichiers, la case « Concerne la paie » (echanges-cabinet-client.md l. 16 et l. 21)')+'.',
 '<b>Ajout</b> · le sujet est obligatoire : chaque sujet a son fil (echanges-cabinet-client.md l. 16, « un fil par sujet »).',
 '<b>Ajout</b> · la case « Concerne la paie » : la marque « Paie » ne s’enlève jamais ; le fil n’est lu, côté société, que par le propriétaire et les comptes qui ont l’autorisation « Paie », le propriétaire seul y écrivant (echanges-cabinet-client.md l. 21).',
 '<b>Ajout</b> · fichiers joints : PDF, JPEG, PNG ou photo d’iPhone, dix fichiers au plus par envoi, 10 Mo chacun, refusés avant l’envoi (emails-audit-fichiers.md l. 99).']
def fin(s):
    return s
def faire():
    s=nouvelle(DEP,'Messages de Mon cabinet · nouveau fil')
    s=nettoie(s)
    if '.marque--nouveau{' not in s: s=ajoute_css(s,CSSM)
    elif '.marque{' not in s: s=ajoute_css(s,'.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}')
    s=bande(s,BANDE)
    s=empile(s,FEN)
    return s
if __name__=='__main__':
    p=ecrire(DOS,NOM,faire()); print(p)
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Créer le fil','15:'+NOM+'-apres'),('Joindre des fichiers','affichage'),('Concerne la paie','affichage'))
