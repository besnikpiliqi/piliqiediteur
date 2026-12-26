import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W21")
from h import *
# B5
p='images-module-06/N6.5-fiche-d-un-mois-rupture-trouvee'
s=lire(p)
s=rep(s,'ne correspond pas. L’éditeur est prévenu.</p>','ne correspond pas. PILIQI en recherche la cause : rien n’est à faire de votre côté.</p>')
s=sans_marques(s)
s=repl_li(s,'la seule écriture de la vérification est l’alerte de la rupture','<li><b>Ajout</b> · la seule écriture de la vérification est l’alerte de la rupture, que le propriétaire reçoit aussi dans son « À faire » ; l’écran ne dit jamais que l’éditeur est prévenu ; la clôture ne se modifie ni ne se supprime (caisse-et-clotures.md l. 64 ; ecrans.md l. 24).</li>')
s=li_en_tete(s,'<li><b>Corrigé le 20/12/2026</b> · le message de la rupture finit par « PILIQI en recherche la cause : rien n’est à faire de votre côté. » ; la ligne « Ajout » ne dit plus que l’éditeur est prévenu (caisse-et-clotures.md l. 64).</li>')
ecrire(p,s)
# B6
p='images-module-06/N6.6-archives-echec'
s=lire(p)
s=rep(s,'<p>Cette archive ne se vérifie pas : l’éditeur est prévenu.</p>','<p>Cette archive ne se vérifie pas : PILIQI en recherche la cause, rien n’est à faire de votre côté.</p>')
s=sans_marques(s)
s=repl_li(s,'Une archive dont la vérification échoue','<li><b class="marque marque--nouveau">Nouveau</b> · <b>N6.6</b> · Une archive dont la vérification échoue : l’alerte dit que PILIQI en recherche la cause et que rien n’est à faire de la part de la société, la puce « Vérification échouée » (caisse-et-clotures.md l. 120 ; ecrans.md l. 24).</li>')
s=li_en_tete(s,'<li><b>Corrigé le 20/12/2026</b> · l’alerte dit « Cette archive ne se vérifie pas : PILIQI en recherche la cause, rien n’est à faire de votre côté. » (caisse-et-clotures.md l. 120).</li>')
ecrire(p,s)
# B7
p='images-module-1d/images-module-06-E6.8-registre-chaine-rompue'
s=lire(p)
s=rep(s,'La chaîne est rompue à l’enregistrement n° 861 : l’éditeur est prévenu.','La chaîne est rompue à l’enregistrement n° 861 : PILIQI en recherche la cause, rien n’est à faire de votre côté.')
s=sans_marques(s)
s=repl_li(s,'Quand un maillon est rompu, la vérification le dit sans détour','<li><b class="marque marque--ajout">Ajout</b> · <b>E6.8</b> · Quand un maillon est rompu, la vérification le dit sans détour : le numéro de l’enregistrement, que PILIQI en recherche la cause et que rien n’est à faire de la part de la société ; une chaîne intacte garde son message actuel (caisse-et-clotures.md l. 120 ; ecrans.md l. 24).</li>')
s=li_en_tete(s,'<li><b>Corrigé le 20/12/2026</b> · le message de la chaîne rompue finit par « PILIQI en recherche la cause, rien n’est à faire de votre côté. » ; le bouton « Vérifier l’intégrité » était déjà sur le registre ; le liseré « Ajout » du message part (caisse-et-clotures.md l. 120).</li>')
ecrire(p,s)
