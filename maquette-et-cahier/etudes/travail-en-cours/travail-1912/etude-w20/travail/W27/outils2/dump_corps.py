import json,re,sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils2')
from corps import corps
r=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/outils2/inv.json'))
MENU=set("""Tableau de bord|Cabinet comptable|Comptes|Vérification|Identité|Établissements|Paramètres fiscaux|Les caisses|Ventes|Recettes|Achats et dépenses|Fournisseurs|Stock et occasions|Charges|TVA|Facture électronique|Télécharger les documents|Journal d’audit|Banque|Trésorerie|Impôts et taxes|Rémunérations|Associés et dividendes|Tenue de l’exercice|Écritures|Grand livre|Balance|Lettrage|Immobilisations|Contrôles|Clôture de l’exercice|Fichier des écritures|Données personnelles|Intégrations|Abonnement|Assistance de PILIQI|Vue d’ensemble|Messages|Documents|Comptabilité|Déclarations|Paie|Juridique|Mission et honoraires|Le dossier vu par le cabinet|Liaison et partage|Rechercher|Ctrl K|Administration de la société|P|PILIQI|Guide""".split('|'))
pref=sys.argv[1].split(','); out=sys.argv[2]
with open(out,'w') as f:
    for p in sorted(r):
        if any(p.startswith(x) for x in pref) and r[p]['partie']!='retirée':
            s=corps(p)
            lignes=[l for l in s.split('\n') if l.strip() and l.strip() not in MENU]
            f.write('\n#### '+p+' ['+r[p]['partie']+']\n'+' | '.join(lignes)+'\n')
import os; print(os.path.getsize(out))
