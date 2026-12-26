import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
s = lire('images-module-1c/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html')
s = nettoie(s)
s = rep(s, '1 compte à confirmer, 1 facture avec un autre compte</p>', '1 compte à confirmer</p>')
s = rep(s, '<a class="p20-btn p20-btn--p" href="#"><svg aria-hidden="true" class="i" fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="20"><path d="m4.5 12.75 6 6 9-13.5"></path></svg>Confirmer</a>', '<span class="p20-gris">Seul le propriétaire le confirme.</span>') if False else s
# bouton Confirmer : seul le propriétaire confirme
m = re.search(r'<a class="p20-btn p20-btn--p" href="#">(?:<svg.*?</svg>)?Confirmer</a>', s, re.S)
assert m
s = s[:m.start()] + '<span class="p20-gris">Seul le propriétaire le confirme.</span>' + s[m.end():]
m = re.search(r'<div class="p20-faire__g"><h4>Factures avec un autre compte</h4>.*?Vérifié après appel</a></div></div>', s, re.S)
assert m
s = s[:m.start()] + s[m.end():]
assert 'Vérifié après appel' not in corps_sans_bande(s)
assert '.p20-gris' in s
s = titre(s, 'Alerte vérifiée après appel')
s = marques_css(s)
s = bande(s, [
 NOUV + 'Alerte « Vérifié après appel » : la facture quitte la carte « Comptes bancaires à vérifier » de l’« À faire » ; l’administrateur, qui ne confirme pas le compte, garde le seul groupe « À confirmer » (tableau-de-bord.md l. 44 ; facture-electronique.md l. 51).',
 '<b>Ajout</b> · le geste porte son jeton et s’inscrit au journal d’audit de la société ; aucune règle ne demande de confirmation ni de message (demandes-repetees.md l. 29).',
 '<b>Ajout</b> · « Seul le propriétaire le confirme. » à la place de « Confirmer » : un compte de fournisseur ne se confirme ni ne se refuse que par le propriétaire (tableau-de-bord.md l. 44 ; catalogue.md l. 105).',
])
ecrire('images-module-24', 'N24-confirmation-verifie-apres-appel-alerte', s)
liens('E030', [])
