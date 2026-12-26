import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20n')
from lib import *
DOS='images-module-23'
CIT='integrations-et-paiement-en-ligne.md'

# ---------- E345 : fiche FAC-MTR-2027-000394 après la contre-passation à la main ----------
def e345():
    NOM='N23.13-fiche-facture-fac-mtr-2027-000394-apres-contre-p'
    s=nouvelle('images-module-23/N23.13-contre-passer-un-paiement-en-ligne-fenetre.html','Fiche de la facture · paiement en ligne contre-passé')
    s=nettoie(s); s=marques(s); s=retire_bloc(s,'<div class="voile voile--centre">')
    s=une(s,'<span class="fi-badge success">Payée</span>','<span class="fi-badge warning">Partiellement payée</span>')
    s=une(s,'<dt>Payé</dt><dd>295,10 €</dd>','<dt>Payé</dt><dd>118,04 €</dd>')
    s=une(s,'<dt>Restant dû</dt><dd><b>0,00 €</b></dd>','<dt>Restant dû</dt><dd><b>177,06 €</b></dd>')
    # la ligne du paiement en ligne n'a plus de « Contre-passer » ; la contre-passation s'ajoute
    s=re_une(s,r'(<td>Paiement en ligne</td><td class="r num rf-auto">177,06 €</td><td>PS-7Q2F-0A91</td><td>RP-MTR-2027-000002</td>)<td><div class="ra">.*?</div></td></tr>',
             r'\1<td><div class="ra"></div></td></tr><tr><td>Contre-passation</td><td>03/12/2027</td><td>Paiement en ligne</td><td class="r num rf-auto">−177,06 €</td><td>PS-7Q2F-0A91 · motif : Paiement en ligne contesté</td><td>—</td><td><div class="ra"></div></td></tr>')
    s=pose_flash(s,'Paiement en ligne contre-passé','La facture FAC-MTR-2027-000394 est de nouveau due de 177,06 €. La contre-passation est inscrite au journal d’audit à votre nom.')
    s=bande(s,[nouveau('Fiche de la facture, paiement en ligne contre-passé','la facture après « Contre-passer » sur un paiement en ligne du compte Stripe débranché : restant dû rétabli, ligne « Contre-passation » au motif « Paiement en ligne contesté » (%s l. 46)'%CIT)+'.',
      '<b>Ajout</b> · cette contre-passation reste sans vendeur, hors de toute caisse personnelle, en mode « Paiement en ligne », son auteur inscrit au journal d’audit (%s l. 46).'%CIT,
      '<b>Ajout</b> · un paiement en ligne n’a qu’une contre-passation : « Contre-passer » ne se montre plus sur sa ligne (%s l. 46).'%CIT])
    s=s.replace('<td class="r num rf-auto">177,06 €</td><td>PS-7Q2F-0A91</td>','<td class="r num rf-auto">177,06 €</td><td>PS-7Q2F-0A91</td>')
    p=ecrire(DOS,NOM,s); print(p)

# ---------- E342 : fiche FAC-MTR-2027-000391 après la relance ----------
def e342():
    NOM='N23.3-fiche-facture-fac-mtr-2027-000391-apres-relance'
    s=nouvelle('images-module-1d/images-module-23-E23.3-facture-relancer-lien.html','Fiche de la facture · après la relance')
    s=nettoie(s); s=marques(s)
    s=retire_bloc(s,'<div class="ov" data-a="mclose-bg">')
    envois=('<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Envois</h3></div></div><div class="sb"><div class="pg-tw"><table class="pg-t"><thead><tr><th class="">Date et heure</th><th class="">Nature</th><th class="">Destinataire</th><th class="">État</th><th class=""></th></tr></thead><tbody>'
      '<tr><td class="">03/12/2027 à 10:12</td><td class="">Relance, avec le lien de paiement</td><td class="">compta@operateurmobil.example</td><td class=""><span class="pastille pastille--ok pastille--petite">Remis au serveur du destinataire</span></td><td class=""><a class="lien-action" href="#">Voir le message envoyé</a></td></tr>'
      '</tbody></table></div></div></section>')
    k=s.find('<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Transmission électronique</h3>'); assert k>0
    s=s[:k]+envois+s[k:]
    s=pose_flash(s,'Relance envoyée','La relance part à compta@operateurmobil.example avec le lien de paiement en ligne ; elle est gardée dans les envois de la facture.')
    s=bande(s,[nouveau('Fiche de la facture après la relance','la facture FAC-MTR-2027-000391 après « Relancer » : confirmation et ligne dans « Envois » (%s l. 34)'%CIT)+'.',
      '<b>Ajout</b> · la relance part avec le lien de paiement quand la case « Joindre le lien de paiement en ligne » est cochée ; elle se garde dans les envois de la facture et compte dans les plafonds (%s l. 34).'%CIT])
    p=ecrire(DOS,NOM,s); print(p)
    liens(NOM,('Voir le message envoyé','23:E23.2-modele-relance-payer-en-ligne'))

# ---------- E346 : notice des traceurs de Stripe ----------
def e346():
    NOM='N23.3-notice-savoir-plus-ces-traceurs-stripe-texte-ou'
    s=nouvelle('images-module-23/N23.3-page-publique-a-payer.html','Traceurs de Stripe')
    s=nettoie(s); s=marques(s)
    main=('<main class="lp-corps" id="main"><section class="lp-carte"><h1 class="lp-titre">Les traceurs de Stripe sur cette page</h1><p>Cette page vous mène à la page de paiement de Stripe, qui reçoit votre paiement. Stripe propose d’y déposer sur votre appareil des traceurs ; ils ne se posent qu’avec votre accord.</p></section>'
     '<section class="lp-carte"><h2>À quoi ils servent</h2><p>À la lutte contre la fraude au paiement par carte, et à la sécurité du paiement. Stripe déclare n’en faire que cela.</p></section>'
     '<section class="lp-carte"><h2>Ce qu’ils lisent</h2><p>Votre appareil, votre navigateur, votre activité sur la page et votre adresse IP.</p></section>'
     '<section class="lp-carte"><h2>Les traceurs, leur nom et leur durée</h2><div class="lp-recap"><span><code>__stripe_mid</code></span><b>un an</b><span><code>__stripe_sid</code></span><b>30 minutes</b><span><code>m</code>, de m.stripe.com</span><b>deux ans</b><span>Stockage de session de m.stripe.network</span><b>la durée de la session</b></div></section>'
     '<section class="lp-carte"><h2>Qui en est responsable</h2><p>L’éditeur de PILIQI, qui sert cette page, et Stripe, conjointement. Les traceurs ne se posent que si vous cliquez sur « Accepter » ; que vous acceptiez ou non, vous pouvez payer sur la page de Stripe. Votre choix ne se garde pas : la page le redemande à chaque ouverture.</p></section>'
     '<section class="lp-carte"><h2>Vos droits</h2><p>Vous pouvez demander l’accès à vos données, leur rectification ou leur effacement, vous opposer à leur traitement ou en demander la limitation, et saisir la CNIL. Pour les exercer auprès de Stripe, lisez sa politique de confidentialité et ses réglages des témoins.</p><div class="lp-btns"><a class="lp-btn lp-btn--sec" href="#">Politique de confidentialité de Stripe</a><a class="lp-btn lp-btn--sec" href="#">Réglages des témoins de Stripe</a></div></section>'
     '<section class="lp-carte"><div class="lp-btns"><a class="lp-btn" href="#">Retour à la page de paiement</a></div></section></main>')
    s=remplace_main(s,main)
    s=bande(s,[nouveau('Notice sur les traceurs de Stripe','la mention d’information que lie « En savoir plus sur ces traceurs » : finalité, données lues, noms et durées des traceurs, responsables, droits, liens vers Stripe (donnees-personnelles.md l. 39)')+'.',
      '<b>Ajout</b> · les traceurs listés : __stripe_mid (un an), __stripe_sid (30 minutes), m de m.stripe.com (deux ans), stockage de session de m.stripe.network (ecrans.md l. 41).',
      '<b>Ajout</b> · le choix ne se garde pas, chaque ouverture de la page le redemandant ; sans choix ou après « Refuser », rien de Stripe ne se charge et le client peut payer (integrations-et-paiement-en-ligne.md l. 19).'])
    p=ecrire(DOS,NOM,s); print(p)
    liens(NOM,('Politique de confidentialité de Stripe','affichage'),('Réglages des témoins de Stripe','affichage'),('Retour à la page de paiement','depart'))
if __name__=='__main__':
    e345(); e342(); e346()
