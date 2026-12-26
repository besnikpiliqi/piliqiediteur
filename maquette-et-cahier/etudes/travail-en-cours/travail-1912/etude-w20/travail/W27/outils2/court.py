import sys,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils2')
from corps import corps
MENU=set("Tableau de bord|Charges de l’établissement|La société|Ventes|Caisse|Ma caisse|Clients|Devis|Factures|Avoirs|Paiements|Les caisses|Clôtures de caisse|E-reporting|Caisse sécurisée|Télécharger les documents|Catalogue|Produits|Services|Achats|Fournisseurs|Factures d’achat|Avoirs fournisseur|Inventaire d’ouverture|Stock|Équipe de l’établissement|Réglages de l’établissement|Réglages de la caisse|Paiement en ligne|Cabinet comptable|Comptes|Vérification|Identité|Établissements|Paramètres fiscaux|Recettes|Achats et dépenses|Stock et occasions|Charges|TVA|Facture électronique|Journal d’audit|Banque|Trésorerie|Impôts et taxes|Rémunérations|Associés et dividendes|Tenue de l’exercice|Écritures|Grand livre|Balance|Lettrage|Immobilisations|Contrôles|Clôture de l’exercice|Fichier des écritures|Données personnelles|Intégrations|Abonnement|Assistance de PILIQI|Rechercher|Ctrl K|P|PILIQI|Mon cabinet|Réglages|Postes reconnus|Factures et devis|Prix de vente|Relances|Créer|Menu".split('|'))
n=int(sys.argv[1])
for p in sys.argv[2:]:
    l=[x.strip() for x in corps(p).split('\n') if x.strip() and x.strip() not in MENU]
    print('##',p.split('/')[-1]); print(' | '.join(l)[:n]); print()
