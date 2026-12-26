s=open('gen.py',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
i=s.index("ABO='page « Abonnement »"); j=s.index("add('a','Page « Abonnement »','image',ABO,*")
s=s[:i]+"""ABO='page « Abonnement » : la mention « … votre comptable et le paiement par lien » de la formule disparaît ; à la carte, aucune ligne « Paiement par lien » (20 €) dans les fonctions ni dans le détail ; ligne « Plafond de 79 € » : −3,00 € au lieu de −23,00 € pour un mois entier, à recalculer à l’année ou au prorata ; totaux inchangés (société aux neuf fonctions des données de la carte : forfait et huit fonctions font encore 82,00 €, plafond toujours atteint) ; '+BULLE
"""+s[j:]
i=s.index("add('a','Factures de PILIQI','image',\n 'lignes de la facture"); j=s.index("add('a','Factures de PILIQI','image',\n 'liste « Factures de PILIQI »")
s=s[:i]+"""add('a','Factures de PILIQI','conditionnel',
 'liste « Factures de PILIQI » : le retrait des 20 € ne change aucun montant (sociétés au plafond ; la ligne par fonction est dans le PDF, à la carte) ; la facture des commissions s’ajouterait à la liste (PO6)',
 'm24/N24.6-avoir-de-piliqi','m24/N24.6-facture-de-l-annee','m24/N24.6-facture-de-piliqi-deux-territoires','m24/N24.6-facture-factures-au-dela','m24/N24.6-facture-hausse-en-cours-d-annee')
"""+s[j:]
i=s.index("add('a','E-mails','image',"); j=s.index("add('a','Conditions générales','image',")
s=s[:i]+s[j:]
rep("'« Votre abonnement commence » : aucune ligne « Paiement par lien » ; bulle du forfait ; plafond recalculé si les neuf fonctions y étaient (ligne « Plafond » : −3,00 € au lieu de −23,00 €)'",
    "'« Votre abonnement commence » (SARL Boulangerie des Quais, qui ne prend pas le paiement par lien dans les données de la carte) : « Formule Complète » devient forfait et fonctions, aucune ligne « Paiement par lien », montants de la carte inchangés par la décision (82,00 € HT avec « Votre comptable ») ; bulle du forfait'")
rep("'« Votre abonnement commence » sans « Votre comptable » : aucune ligne « Paiement par lien » ; '+BULLE",
    "'« Votre abonnement commence » sans « Votre comptable » (SARL Boulangerie des Quais, 67,00 € HT à la carte) : aucune ligne « Paiement par lien » ; montants inchangés par la décision ; '+BULLE")
rep("'lignes de la facture d’abonnement (fond et détail) sans « Paiement par lien » ; totaux inchangés par le plafond','m25/N25.16-facture-de-piliqi'",
    "'facture vue par l’éditeur (totaux seuls, sans lignes à l’écran) : inchangée par le retrait des 20 € ; elle sert aussi à voir une facture de commissions (PO6)','m25/N25.16-facture-de-piliqi'")
rep("add('d','Abonnements et factures','image','facture vue","add('d','Abonnements et factures','conditionnel','facture vue") if "add('d','Abonnements et factures','image','facture vue" in s else None
s=s.replace("sans montant sur la fiche (administration-de-l-editeur.md)","sans montant sur la fiche (administration-de-l-editeur.md l. 97 : « jamais […] un montant »)")
s=s.replace("aucun montant ni nombre de commissions ici (règle « aucun montant ») sauf décision","aucun montant de commissions ici sauf décision (administration-de-l-editeur.md l. 69 : la page des statistiques compte « jamais un montant ni une ligne d’un vendeur »)")
# ajouts issus du contrôle à rebours
rep("# ---------------- (c) cabinet et son abonnement","""add('b','Annonce du coût avant un lien','conditionnel','fenêtre « Lien de paiement » en refus : si la ligne du coût est dans la fenêtre de création, elle est aussi au fond de ses refus',
 'm23/E23.1-lien-de-paiement-refus-compte-non-branche','m23/E23.1-lien-de-paiement-refus-devis','m23/E23.1-lien-de-paiement-refus-rien-a-payer','m23/E23.1-fiche-facture-lien-devis-signe-hors-etablissement')
add('b','Annonce du coût avant un lien','conditionnel','page « Intégrations » (là où le propriétaire connecte Stripe) : rappeler sous « Paiement en ligne » les 0,20 € HT par paiement réussi ; facultatif si le coût est annoncé dans la fenêtre de connexion',
 'images-module-1c/images-module-23-N23.5-integrations-administrateur.html','m23/N23.5-integrations-proprietaire')

# ---------------- (c) cabinet et son abonnement""")
open('gen.py','w',encoding='utf-8').write(s)

q=open('queue.md',encoding='utf-8').read()
def rq(a,b):
    global q
    assert q.count(a)==1,a; q=q.replace(a,b)
rq("| 1 (SP17), 2 (SP6), 7 (F3.7), 8 à 14 (abonnement du cabinet) |","| 1 (SP17), 2 (SP6), 6 (conditions générales, partie « Cabinets »), 7 (F3.7), 8 à 14 (abonnement du cabinet) |")
rq("| 3, 30 à 39, 41 (offre de bienvenue « 3 mois offerts ») |","| 3, 30 à 36, 38 à 41 (offre de bienvenue « 3 mois offerts ») |")
rq("| 4, 25, 26, 37 (« 0 € HT pour tout cabinet vérifié ») |","| 4, 25, 26, 37 (phrase au client : « 0 € HT pour tout cabinet vérifié », « PILIQI ne verse rien ») |")
rq("| 40 (« À faire » du moyen de paiement) | à vérifier avec PO3 |\n","")
rq("- Carte v8 (","""- Fiche d’une facture et ses messages : envoi et reçu (`E23.1-message-envoye-*`), paiement en attente, lien retiré (N23.1), fiche après relance (N23.3), page publique indisponible : aucun coût à montrer, le client payeur ne paie rien de plus.
- Modèles « Payer en ligne » (E23.2), e-mail « compte à reconnecter » (EM23.2), journaux d’audit (E23.11, E26.6), « À faire » et bandeaux de la société (E23.9, E25.2, E25.7, E25.8), cookies (N12) : ils nomment le paiement en ligne sans prix ni formule.
- `m23/N23.5-integrations-administrateur` : version précédente de la copie `m1c/`, seule reprise.
- E-mails d’abonnement : EM24.15 (« 150 factures au lieu de 200 ») et EM24.16 (année qui se renouvelle) ne listent aucune fonction, leurs montants ne changent pas ; les autres e-mails EM24 n’ont que des montants à la carte, inchangés par le retrait (sociétés au plafond).
- « Le prix de la formule Complète passe à 84,00 € » (E24.6, EM24.11, N24.8) et « Ajoutez un moyen de paiement » d’une société (E24.6) : relèvent du passage à la carte, pas de cette décision.
- Pages du relevé de la carte non reprises ici (journaux, établissements, états de suspension, fiches de société de l’éditeur, statistiques territoires, autres pages du site dont SP9) : la carte les change ou les garde, la décision du 23/12 n’y ajoute rien.
- Carte v8 (""")
rq("suspension (« vos liens n’acceptent plus de paiement »), cookies (N12), conditions d’utilisation (N11),","suspension (« vos liens n’acceptent plus de paiement »), conditions d’utilisation (N11 et N2b : la commission s’écrit dans les conditions de l’abonnement, E24.9 et N24.9),")
rq("- Journal d’audit (E23.11), notifications","- Notifications")
open('queue.md','w',encoding='utf-8').write(q)
m=open('md.py',encoding='utf-8').read()
m=m.replace("mais change les lignes, et les totaux des sociétés à moins de fonctions","mais change les lignes, et les totaux des seules sociétés qui ont le paiement par lien et restent sous le plafond (EI Studio Marchal dans les données de la carte)")
open('md.py','w',encoding='utf-8').write(m)
