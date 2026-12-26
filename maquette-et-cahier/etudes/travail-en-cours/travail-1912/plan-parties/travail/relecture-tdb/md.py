import json
S='sortie/etablissement/'
C=json.load(open(S+'tableau-de-bord.relecture.json',encoding='utf-8'))
from collections import Counter
n=Counter(x['gravite'] for x in C)
L=[]
L.append("# Relecture · etablissement/tableau-de-bord\n")
L.append("Relecture indépendante et adversariale de `tableau-de-bord.md`, `tableau-de-bord.ecrans.md`, `tableau-de-bord.donnees.md` et `tableau-de-bord.regles.json`. Aucun fichier de la partie n'est changé. Constats détaillés : `tableau-de-bord.relecture.json`.\n")
L.append(f"Constats : {len(C)}, dont {n['bloquant']} bloquants, {n['important']} importants, {n['mineur']} mineurs.\n")
L.append("## Bloquants\n")
for x in C:
    if x['gravite']=='bloquant':
        L.append(f"- {x['id']} ({x['section']}) : {x['constat']}")
L.append("")
L.append("## Contrôles faits\n")
L.append("| Contrôle | Résultat |\n|---|---|")
rows=[
("Forme du fichier principal (CONSIGNES.md) : paths, titre, « À lire aussi », sections 1 à 9 dans l'ordre, marqueur des règles","conforme, sauf section 5 sans tableau geste × rôle (R16) et « À lire aussi » incomplet (R18)"),
("Forme des annexes","sans l'en-tête paths (R05)"),
("Tailles (wc -m)","tableau-de-bord.md 31 575 ; ecrans.md 27 607 ; donnees.md 17 431 : sous 40 000"),
("regles.json contre regles-par-partie.tsv","25 lignes, toutes de la partie, chacune une fois, aucune d'une autre partie ; sous-puces 69, 70, 75, 76, 79-83 après leur mère ; sous-titre vide du second groupe (R25)"),
("Boutons du relevé (ecrans.json)","25 écrans, 41 pages, 552 boutons : même multiensemble de libellés dans l'annexe, même compte par écran ; cibles « → » conformes au relevé ; mauvais rangement N14 sur N26.1 et E19.5 (R04)"),
("Boutons X (dessinés dans une autre partie)","33 : caisse 13, factures 10, factures-d-achat 6, produits 4 ; les pages E12.6 de ces boutons sont bien au relevé de caisse, factures, factures-d-achat et produits"),
("Pages de la maquette","les 41 pages existent ; N9.8 est dans images-module-09-exemples (R20)"),
("Données affichées reliées à une colonne, un total ou un calcul","manquent : entrées de l'« À faire » (R03), retenues à encaisser (R14), valeur du stock et rupture (R15), fin d'exercice et établissement (R13), état « Contrôle échoué » (R12)"),
("Index nommés","plusieurs entrées sans index nommé ou avec un index faux (R11)"),
("Fiches de table","la partie n'a aucune table (parties.json : \"tables\": []) : aucune fiche à contrôler"),
("SQL rejoué sur PostgreSQL 18","aucun SQL dans la partie : aucune grappe lancée"),
("Propriétaires des tables lues","conformes à tables-par-partie.tsv (totaux_ventes_jour, totaux_ventes_taux_jour, totaux_produits_jour, totaux_clients_jour → factures ; totaux_encaissements_jour, totaux_a_encaisser → paiements ; totaux_avoirs_ouverts → avoirs ; totaux_stock_jour → produits ; totaux_achats_jour → factures-d-achat ; preferences_tableau_de_bord → societe/tableau-de-bord ; etc.)"),
("Lectures permises citées","citations de ligne exactes, sauf R22, mais la plupart hors des fichiers d'isolation et de vitesse ; questions_pieces sans isolation-cabinets.md:82-83 (R10)"),
("Isolation","fuite de la TVA de toute la société dans le panneau (R02) ; aucune autre lecture hors portée ; aucun nom ni nombre d'autres établissements"),
("Droits par rôle","observateur et vendeur (R06), propriétaire sans « Je vends moi-même ici » (R07), administrateur et « Ouvrir la fiche » (R23)"),
("Tests","manquent les cas de R06 à R09, R12, R17"),
("Décisions silencieuses","aucune décision inventée trouvée ; points ouverts sans option a (R19)"),
("Formules et prix de cabinet","aucune trace de « Simple », « Essentielle », « Étendue », « Complète » ni de « formule » ; aucun prix de cabinet"),
("Totaux","chaque chiffre clé et graphique nomme sa table de totaux et sa partie ; aucun ne lit les documents ; la période et le report de la TVA (R02) et la valeur du stock (R15) restent à relier"),
("Geste « Répondre » (N15.5)","conforme : N13 mène à l'écran N15.5 d'etablissement/factures-d-achat, qui porte jeton et journal (demandes-repetees.md:24) ; rien ne s'écrit ici"),
]
for a,b in rows: L.append(f"| {a} | {b} |")
L.append("")
L.append("## Ce que montre le tableau de bord de l'établissement, selon les règles\n")
L.append("Par fonction prise (abonnements-formules.md:24, :44, :55 ; tableau-de-bord.md:68-89) :\n")
L.append("- Forfait seul : blocs du haut (Aujourd'hui : ventes du jour, encaissé par mode, panier moyen, caisses), chiffre d'affaires de la semaine, du mois et de l'année, dernières ventes, factures à encaisser, avoirs non utilisés, stock à surveiller avec « Revente d'articles », retenues à encaisser avec « Chantiers », et l'« À faire » complet (factures, devis, achats, stock, caisses, preuves et visas, demandes de personnes, anonymisation).")
L.append("- « Chiffres clés » : en plus, les quatre chiffres clés, le filtre de période (12 derniers mois, année civile, exercice) et les graphiques, tous lus dans les tables de totaux ; dans l'établissement d'un cabinet, montrés sans la fonction tant que la page de l'abonnement du cabinet n'existe pas (abonnements-formules.md:31), limités à factures, avoirs et paiements (cabinets.md:102).")
L.append("- « TVA en temps réel » (avec « Chiffres clés ») : le chiffre clé et le graphique de la TVA, par TvaDeLaPeriode, au propriétaire et à l'administrateur de tous les établissements seulement ; période et report du crédit seulement quand la TVA compte toute la société (R02).")
L.append("- « Votre comptable » : l'entrée « questions de votre comptable » (cabinet lié ou expert-comptable déclaré) et l'écran N15.5.")
L.append("- « Paiement par lien » : les entrées de contestation, trop-perçu et remboursement à noter ou en échec, pour qui « Intégrations et paiement en ligne » les nomme ; le compte à reconnecter va à l'« À faire » du propriétaire, la règle laissant le panneau ou l'espace de la société (tableau-de-bord.md:58) : à trancher au point 19, option a dans l'espace de la société (R22).")
L.append("- « Trésorerie », « Charges », « Comptabilité », « Stockage » : rien dans ce panneau.\n")
L.append("Par rôle (tableau-de-bord.md:13-36, :85 ; comptes-et-equipe.md:33, :50-58 ; cabinets.md:99-102) :\n")
L.append("- Propriétaire : tout, graphiques et TVA compris ; sans « Je vends moi-même ici », ni « Caisse » ni « Nouvelle facture » (R07).")
L.append("- Administrateur : les blocs et entrées de ce qu'il voit dans l'établissement ; chiffres clés et graphiques seulement si le propriétaire lui coche « Tableau de bord : voir les graphiques » (comptes-et-equipe.md:56) et s'il voit tous les documents comptés (tableau-de-bord.md:84) ; la TVA seulement s'il est administrateur de tous les établissements (tableau-de-bord.md:85).")
L.append("- Responsable de l'établissement : tous les blocs et entrées de l'établissement ; graphiques seulement si le propriétaire lui coche « Tableau de bord : voir les graphiques » (comptes-et-equipe.md:50, :56) ; jamais la TVA.")
L.append("- Vendeur (case des graphiques refusée par la base, comptes-et-equipe.md:54) : « Mes ventes », ses dernières ventes, ses factures à encaisser (toutes avec « voir celles de toute l'équipe » ou s'il contre-passe), « Ma caisse », ses entrées ; jamais de graphique.")
L.append("- Observateur : comme le vendeur pour ce qu'il voit ; factures à encaisser s'il encaisse ou contre-passe (R06) ; jamais de graphique.")
L.append("- Cabinet, dans l'établissement où il facture : « Honoraires », factures, avoirs, paiements ; jamais de caisse, de devis, d'achat ni de stock ; ses graphiques montrés (R09).\n")
L.append("## Tous les constats\n")
for x in C:
    L.append(f"### {x['id']} · {x['gravite']} · {x['section']}\n")
    L.append(f"- Constat : {x['constat']}")
    L.append(f"- Preuve : {x['preuve']}")
    L.append(f"- Correction : {x['correction']}\n")
open(S+'tableau-de-bord.relecture.md','w',encoding='utf-8').write("\n".join(L))
print(len("\n".join(L)))
