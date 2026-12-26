"""Corrections du site après la vérification des oublis. À lancer une fois : python3 -I site-corrige.py"""
S='/tmp/claude-0/s/776445562285/scratchpad/site-bleu/'
def ed(f,*xs):
    p=S+f; s=open(p,encoding='utf-8').read()
    for a,b in xs:
        n=s.count(a); assert n==1,(f,n,a[:70]); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s); print(f,len(xs))
MIC=('En franchise en base, « TVA en temps réel » non plus : vous ne déclarez pas de TVA.','En franchise en base, « TVA en temps réel » non plus : vos ventes sont sans TVA.')
ed('src/pages/SP8-abonnements.html',MIC)
ed('questions/titres.json',MIC)
ed('src/pages/SP13-avec-votre-comptable.html',
 ('et ne voit que ce que vous lui ouvrez.','et ne lit que les pièces que vous lui ouvrez.'),
 ('justificatifs, factures reçues, paie, juridique.','justificatifs, factures reçues, paie, juridique. Votre stock et vos chiffres de chaque mois se lisent sans case.'))
ed('src/pages/SP5-pour-votre-activite.html',
 ('PILIQI refuse la vente à distance qui dépasserait 10 000 € sur l’année.','PILIQI refuse la vente à distance qui dépasserait 10 000 € sur l’année. Inscrit, vous avez votre déclaration de chaque trimestre toute prête ; vous la déposez vous-même.'),
 ('PILIQI ne fait ni calendrier des disponibilités, ni réservation en ligne, ni empreinte de carte bancaire : seul un débit réel se note.','PILIQI ne fait ni calendrier des disponibilités, ni réservation en ligne, ni empreinte de carte bancaire : seul un débit réel se note. Il facture un loyer de logement, mais ne gère pas le bail d’habitation : quittances, charges, révision du loyer.'),
 ('<div class="regles"><div><h3>Les garde-fous de la loi</h3>','<div class="regles deux"><div><h3>Les garde-fous de la loi</h3>'),
 ('La pièce d’identité est notée, jamais copiée.</p></div><div><h3>Avant votre premier livre</h3><p>Vous saisissez le récépissé de votre déclaration à la préfecture.</p></div>','La pièce d’identité est notée, jamais copiée. Avant le premier rachat, vous saisissez le récépissé de votre déclaration à la préfecture.</p></div><div><h3>Le dépôt-vente aussi</h3><p>Chaque objet confié a son contrat de dépôt signé. À la vente, PILIQI calcule ce que vous devez au déposant.</p></div><div><h3>Une reprise règle la vente</h3><p>L’ancien téléphone de votre client s’inscrit au livre, et son prix règle tout ou partie du nouveau.</p></div>'))
ed('src/pages/SP2-ce-que-fait-piliqi.html',
 ('<li>[[i:oui]]Un nouveau client se crée sans quitter la vente</li>','<li>[[i:oui]]Un nouveau client se crée sans quitter la vente</li><li>[[i:oui]]Un modèle en plusieurs tailles et couleurs : chacune a son stock</li><li>[[i:oui]]La remise de fidélité se propose dès le montant que vous fixez</li>'),
 ('Déposez la pièce : PILIQI propose la TVA déductible selon la loi (véhicule, carburant, cadeau) et dit pourquoi.','Déposez la pièce, choisissez le type de charge et saisissez ses montants : PILIQI propose la TVA déductible selon la loi (véhicule, carburant, cadeau) et dit pourquoi.'),
 ('<li>[[i:oui]]Les pièces de vos fournisseurs comprises</li>','<li>[[i:oui]]Les pièces de vos fournisseurs comprises</li><li>[[i:oui]]Les écritures de vos ventes, achats et paiements, pour votre comptable, même sans « Comptabilité »</li>'))
ed('site/SP1-accueil.html',('Il lit la pièce et vous répond dessus','Il pose sa question sur la pièce'),('Une aide en ligne : une page par geste, rangée comme vos menus','Une aide dans le logiciel : les questions de chaque page et leurs réponses'))
ed('questions/public.py',
 ('Aucune application ne s’installe.','PILIQI s’ouvre dans le navigateur, sans rien à installer ; pour la double authentification, il vous faut une application de codes sur votre téléphone.'),
 ('mais une nouvelle pièce d’achat ou de charge est refusée.','mais un nouveau dépôt de votre société est refusé, jamais celui de votre comptable.'),
 ('Seule la télétransmission de la TVA demande un cabinet lié.','La télétransmission de la TVA, la lettre de mission, les attestations signées et ses honoraires dans PILIQI demandent un cabinet lié.'),
 ('Avant le premier rachat, vous saisissez le récépissé de votre déclaration à la préfecture.\']','Avant le premier rachat, vous saisissez le récépissé de votre déclaration à la préfecture.\',\'Le dépôt-vente aussi : le contrat de dépôt se signe, et PILIQI calcule à la vente ce que vous devez au déposant.\']'),
 ('Validez le cabinet par le courrier recommandé et faites','Cliquez sur « Demander le courrier », saisissez son code, puis faites'))
ed('src/legales.py',
 ("    if k=='N12':\n","        ch('de vos données sur chaque paiement' if 0 else 'Le compte Stripe de plateforme de l’éditeur ne sert qu’à connecter le compte de votre société, à y agir pour elle et à recevoir, sans aucune donnée du payeur, la commission que Stripe retient pour PILIQI sur chaque paiement.','Le compte Stripe de l’éditeur sert à connecter le compte de votre société, à y agir pour elle et à recevoir, sans aucune donnée du payeur, la commission que Stripe retient pour PILIQI sur chaque paiement. Il encaisse aussi votre abonnement : Stripe reçoit alors votre mandat de prélèvement ou votre carte, que PILIQI ne garde pas.')\n        ch('</li><li>La plateforme agréée que','</li><li>le partenaire qui télétransmet votre déclaration de TVA (CA3), quand votre cabinet l’envoie : il reçoit la déclaration et le compte bancaire à débiter.</li><li>La plateforme agréée que')\n        ch('<tr><td data-t=\"Données\">Adresse IP et navigateur','<tr><td data-t=\"Données\">Moyen de paiement de l’abonnement : sa nature, sa référence chez Stripe, la référence du mandat, les quatre derniers chiffres et le mois d’expiration de la carte</td><td data-t=\"Pour quoi\">Encaisser l’abonnement</td><td data-t=\"Base\">Contrat</td><td data-t=\"Gardées\">10 ans après la fin de l’exercice de l’éditeur, avec ses factures</td></tr><tr><td data-t=\"Données\">Adresse IP et navigateur')\n    if k=='N12':\n"),
 ("        ch('le type d’activité de la société'","        ch('valide la société.</li></ol>','valide la société.</li></ol><p>Un cabinet d’expertise comptable ne paie rien : dans les quatorze jours, il clique « Demander le courrier », et le code du courrier le valide. Une société que son cabinet invite est validée dès qu’elle accepte et s’abonne, sans essai ni courrier.</p>')\n        ch('le type d’activité de la société'"))
s=open(S+'src/legales.py',encoding='utf-8').read(); s=s.replace("'de vos données sur chaque paiement' if 0 else ",''); open(S+'src/legales.py','w',encoding='utf-8').write(s)
