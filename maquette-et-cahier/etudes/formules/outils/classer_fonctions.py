"""Classe chacune des 185 fonctions de l'inventaire pour les formules d'abonnement.

Classes :
- « loi » : une loi l'exige ; elle est dans chaque formule.
- « règle » : une règle de PILIQI la protège (sécurité, isolation, liste « Ni un impayé… », liste « sans case ») ;
  elle est dans chaque formule.
- « réservable » : ni loi ni règle ne l'impose ; la règle des formules (`abonnements.md` l. 24) permet de la réserver ;
  la colonne « Proposition » dit où Claude la met.
- « changement de règle » : elle ne se réserve qu'en changeant la ligne nommée.

Usage : python3 -I classer_fonctions.py fonctions.json classement.json classement.md
Le script s'arrête en erreur si une fonction n'a pas de classe ou si une classe vise un numéro absent."""
import json, sys

src, out_json, out_md = sys.argv[1], sys.argv[2], sys.argv[3]
fonctions = json.load(open(src, encoding='utf-8'))

AB67 = "`abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais »)"
SANS_CASE = "`societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case »)"
FACT = "CGI, art. 289, I, 1, a et 3 ; art. 1737, I, 3"
CAISSE = "CGI, art. 286, I, 3° bis (CIBS, L. 216-40) et 1770 duodecies"
EFACT = "CGI, art. 289 bis et 1737, IV bis"
EREP = "CGI, art. 290 et 290 A ; art. 1788 D"
CONSERV = "C. com., L. 123-22 ; LPF, L. 102 B ; CGI, art. 289, I, 4"
SOCLE = "règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre"
COMPTABLE = "côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit"

loi = {
    'P03-01': "CGI, art. 293 B et suivants (régime) ; " + SANS_CASE,
    'P03-02': "lois publiées (protocole 9 du projet)",
    'P03-03': "CGI, art. 278 et suivants, 294 et 296 (taux des territoires)",
    'P04-05': "CGI, art. 262 ter (livraison exonérée dans l'Union)",
    'P05-01': CONSERV + " (pièce justificative)",
    'P05-04': "C. com., L. 123-12 (inventaire)",
    'P05-06': "C. com., L. 123-12 (inventaire, stocks de clôture)",
    'P06-02': "CGI, art. 289, I, 5 (l'avoir vaut facture) ; " + SANS_CASE,
    'P06-04': FACT + " (le client professionnel a droit à sa facture)",
    'P06-05': "CGI, art. 289, I, 1, c (facture d'acompte)",
    'P06-06': "CGI, art. 289, I, 5 ; " + SANS_CASE,
    'P06-07': CAISSE + " ; " + AB67,
    'P06-08': CAISSE,
    'P06-09': CAISSE,
    'P07-05': "CGI, art. 262 ter et 262, I (preuve de l'exonération)",
    'P07-06': "CGI, art. 262, I, 2° (détaxe)",
    'P07-07': "CGI, art. 289 B (état récapitulatif)",
    'P08-01': "CGI, art. 278-0 bis et 279 (taux de la restauration)",
    'P08-02': "CGCT, L. 2333-29 et suivants (taxe de séjour)",
    'P08-04': "CGI, art. 256 et 266 (le dépôt de garantie n'est pas une recette)",
    'P08-05': "CGI, art. 256 (réservation non honorée)",
    'P09-01': EFACT,
    'P09-02': EFACT + " ; " + AB67,
    'P09-06': EREP + " ; " + AB67,
    'P09-07': EREP,
    'P10-06': "CGI, art. 287 (déclaration de la TVA)",
    'P11-07': "LPF, L. 47 A (fichier des écritures comptables)",
    'P11-09': "CGI, art. 50-0 et 102 ter ; C. com., L. 123-28 (livre des recettes)",
    'P12-01': "C. pén., art. 321-7 (livre de police)",
    'P12-02': "C. pén., art. 321-7 (déclaration préalable)",
    'P12-04': "CGI, art. 297 A (TVA sur la marge)",
    'P17-07': "lettre de mission de l'expert-comptable (`equipe-du-cabinet.md`, art. 151 cité)",
    'P18-01': "C. trav., L. 3243-4 (double du bulletin)",
    'P21-01': "RGPD, art. 28 (contrat de sous-traitance)",
    'P21-02': "RGPD, art. 12 à 22 ; " + AB67,
    'P21-03': "RGPD, art. 20 ; " + AB67 + " ; `abonnements.md` l. 76",
    'P21-04': CONSERV + " ; `caisse-et-clotures.md` l. 110",
    'P21-05': "RGPD, art. 15 et 20 ; C. trav., L. 3243-4",
}
regle = {
    'P01-01': SANS_CASE + " ; " + FACT,
    'P01-02': AB67 + " (la gestion de l'équipe)",
    'P01-03': AB67 + " (la gestion de l'équipe)",
    'P01-04': SOCLE,
    'P01-05': "`abonnements.md` l. 36 (l'« À faire » dit ce que l'abonnement attend)",
    'P01-06': AB67 + " (consultation de tout journal)",
    'P01-07': SOCLE, 'P01-08': SOCLE,
    'P02-01': SOCLE, 'P02-02': SOCLE, 'P02-03': SOCLE, 'P02-04': SOCLE, 'P02-05': SOCLE,
    'P02-06': COMPTABLE, 'P02-07': SOCLE, 'P02-08': SOCLE,
    'P03-04': COMPTABLE, 'P03-05': COMPTABLE,
    'P04-01': FACT + " (la facture d'un nouveau client ne se refuse pas)",
    'P04-03': "`catalogue.md` l. 82 (fournisseurs de la société)",
    'P04-04': SANS_CASE,
    'P04-06': SOCLE,
    'P05-02': "`achats-et-stock.md` l. 22 et rappel du projet (naissance d'un produit suivi en stock)",
    'P05-03': "`prix-et-tva.md` l. 22 (calcul une seule fois)",
    'P05-05': "`achats-et-stock.md` l. 61 (chaque mouvement garde son document)",
    'P05-08': AB67 + " (consultation de tout document)",
    'P05-09': COMPTABLE, 'P05-10': COMPTABLE,
    'P06-01': SANS_CASE + " (paiements)",
    'P06-03': "`prix-et-tva.md` l. 72 (calcul une seule fois)",
    'P06-10': AB67 + " (consultation de tout document)",
    'P06-11': COMPTABLE,
    'P07-02': SANS_CASE + " (devis, factures)",
    'P07-03': "`emails-audit-fichiers.md` l. 23 (envoi gardé) ; " + AB67,
    'P07-08': COMPTABLE,
    'P08-03': "`hebergement-chantiers-location.md` l. 65 (chantier et situations : CGI, art. 289)",
    'P08-06': COMPTABLE,
    'P09-03': AB67 + " (la réception des factures)",
    'P09-04': AB67 + " (la réception des factures)",
    'P09-05': AB67 + " (la réception des factures)",
    'P09-08': COMPTABLE, 'P09-09': COMPTABLE,
    'P10-01': SANS_CASE + " (charges)",
    'P10-02': SANS_CASE + " (charges)",
    'P10-03': SANS_CASE + " (charges)",
    'P10-04': SANS_CASE + " (charges)",
    'P10-05': SANS_CASE + " (charges, équipe)",
    'P10-07': "`declaration-de-tva.md` l. 52",
    'P10-08': "`charges-et-tva.md` l. 101",
    'P10-11': COMPTABLE, 'P10-12': COMPTABLE, 'P10-13': COMPTABLE, 'P10-14': COMPTABLE,
    'P10-15': "`declaration-de-tva.md` l. 36",
    'P10-16': COMPTABLE, 'P10-17': COMPTABLE, 'P10-18': COMPTABLE,
    'P11-01': "`abonnements.md` l. 36 ; `tableau-de-bord.md` l. 16 (l'« À faire » porte les obligations)",
    'P11-03': AB67 + " (téléchargement de tout document) ; " + SANS_CASE + " (téléchargements)",
    'P11-05': "`comptabilite.md` l. 25 (écriture dans la transaction du document)",
    'P11-06': "`comptabilite.md` l. 14",
    'P11-10': COMPTABLE, 'P11-11': SOCLE, 'P11-12': COMPTABLE,
    'P12-03': "`livre-de-police-et-occasion.md` l. 72",
    'P12-05': COMPTABLE,
    'P13-03': SOCLE,
    'P13-06': "`cabinets.md` l. 91 (le lien prend fin quand le propriétaire le veut)",
    'P13-07': SOCLE, 'P13-08': COMPTABLE, 'P13-09': COMPTABLE, 'P13-10': COMPTABLE, 'P13-11': COMPTABLE,
    'P14-01': COMPTABLE, 'P14-02': COMPTABLE, 'P14-03': COMPTABLE, 'P14-04': COMPTABLE,
    'P14-06': AB67 + " (consultation de tout journal)",
    'P14-07': COMPTABLE, 'P14-08': COMPTABLE,
    'P15-01': COMPTABLE, 'P15-04': COMPTABLE, 'P15-07': COMPTABLE,
    'P15-09': "`echanges-cabinet-client.md` l. 27 (copie figée à la fin du lien)",
    'P16-01': COMPTABLE, 'P16-02': COMPTABLE, 'P16-03': COMPTABLE, 'P16-05': COMPTABLE, 'P16-06': COMPTABLE,
    'P17-01': COMPTABLE, 'P17-03': COMPTABLE, 'P17-04': COMPTABLE, 'P17-05': COMPTABLE, 'P17-06': COMPTABLE,
    'P18-02': COMPTABLE, 'P18-03': COMPTABLE, 'P18-04': COMPTABLE, 'P18-05': COMPTABLE, 'P18-06': COMPTABLE,
    'P19-01': "`achats-et-stock.md` l. 72 (ajustement par fiche numérotée)",
    'P19-02': "`achats-et-stock.md` l. 89 : sans transfert, le stock ne passe pas d'un établissement à l'autre (une société ne se vend pas à elle-même)",
    'P19-05': "`societe-et-etablissements.md` (cession)",
    'P19-06': COMPTABLE,
    'P20-01': "`charges-et-tva.md` l. 30",
    'P20-02': SOCLE, 'P20-03': SOCLE, 'P20-04': SOCLE,
    'P21-06': COMPTABLE + " ; conservation dix ans",
    'P22-02': SOCLE, 'P23-02': SOCLE,
    'P24-01': "l'abonnement lui-même", 'P24-02': "l'abonnement lui-même", 'P24-03': "`abonnements.md` l. 71",
    'P24-04': AB67 + " (la réception des factures)", 'P24-05': "`abonnements.md` l. 29",
    'P25-01': AB67 + " (consultation de tout journal)",
    'P25-02': SOCLE, 'P25-03': SOCLE,
    'P26-01': "`ecrans.md` l. 24 et rappel du projet", 'P26-02': "`ecrans.md` l. 47", 'P26-03': "`ecrans.md` l. 36 (accessibilité)",
    'P26-04': SOCLE,
}
# Réservables : (proposition de Claude, ligne de la règle de la fonction)
reservable = {
    'P04-02': ("toutes", "`catalogue.md` l. 75 ; l'import aide l'arrivée d'une société : le réserver la freinerait"),
    'P05-07': ("toutes", "`tableau-de-bord.md` l. 42 ; elle évite de payer deux fois une même pièce"),
    'P10-10': ("Étendue et Complète", "`comptabilite.md` l. 103 (une vue de ce que PILIQI tient déjà, la TVA restant sur la page « TVA »)"),
    'P11-02': ("Étendue et Complète", "`tableau-de-bord.md` l. 84 (graphiques et chiffres clés lisent des tables de totaux ; les pages « Ventes » et « Recettes » restent)"),
    'P13-01': ("toutes", "`cabinets.md` l. 79 ; le lien porte les obligations comptables et fiscales du client"),
    'P13-02': ("toutes", "`cabinets.md` l. 96 ; même raison"),
    'P13-04': ("toutes", "`cabinets.md` l. 84 ; même raison"),
    'P13-05': ("toutes", "`cabinets.md` l. 86 ; même raison"),
    'P14-05': ("toutes", "`cabinets.md` l. 39 ; même raison"),
    'P15-02': ("toutes", "`echanges-cabinet-client.md` l. 24 ; le comptable en a besoin pour ses obligations"),
    'P15-03': ("toutes", "`echanges-cabinet-client.md` l. 24 ; même raison"),
    'P15-05': ("toutes", "`echanges-cabinet-client.md` l. 18 ; même raison"),
    'P15-06': ("toutes", "`echanges-cabinet-client.md` l. 22 ; même raison"),
    'P15-08': ("toutes", "`echanges-cabinet-client.md` l. 26 ; même raison"),
    'P16-04': ("toutes", "`cabinets.md` l. 40 ; la société lit sa propre comptabilité"),
    'P17-02': ("toutes", "`production-comptable-du-cabinet.md` l. 32 ; les échéances sont des obligations"),
    'P19-03': ("toutes", "`achats-et-stock.md` l. 41 ; l'arrivée d'une société"),
    'P19-04': ("toutes", "`catalogue.md` l. 81 ; l'affichage du prix est une obligation (C. consom., L. 112-1) : l'outil qui l'aide reste partout"),
    'P22-01': ("Complète (si l'éditeur accepte l'API)", "`api-et-webhooks.md` l. 21"),
    'P23-01': ("Complète (si l'éditeur accepte le prestataire)", "`integrations-et-paiement-en-ligne.md` l. 29 ; un lien déjà envoyé reste payable après un passage à une formule plus petite"),
}
changement = {
    'P07-01': "`societe-et-etablissements.md` l. 117 (« devis ») et `devis.md` l. 38",
    'P07-04': "`societe-et-etablissements.md` l. 117 (« relances ») et `emails-audit-fichiers.md` l. 16",
    'P10-09': "`comptabilite.md` l. 12 (« rapprochement bancaire ») et l. 90",
    'P11-04': "`comptabilite.md` l. 12 (« PILIQI tient toute la comptabilité générale de chaque société ») et l. 25",
    'P11-08': "`comptabilite.md` l. 12 et l. 68",
}

numeros = {f['n'] for f in fonctions}
toutes_classes = {}
for nom, d in (('loi', loi), ('règle', regle), ('réservable', reservable), ('changement de règle', changement)):
    for n in d:
        if n not in numeros:
            sys.exit(f"ERREUR : {n} ({nom}) n'est pas dans l'inventaire")
        if n in toutes_classes:
            sys.exit(f"ERREUR : {n} a deux classes ({toutes_classes[n]} et {nom})")
        toutes_classes[n] = nom
manque = sorted(numeros - set(toutes_classes))
if manque:
    sys.exit("ERREUR : fonctions sans classe : " + ', '.join(manque))

sortie = []
for f in fonctions:
    n = f['n']
    c = toutes_classes[n]
    if c == 'loi':
        raison, prop = loi[n], 'toutes'
    elif c == 'règle':
        raison, prop = regle[n], 'toutes'
    elif c == 'réservable':
        prop, raison = reservable[n]
    else:
        raison, prop = "à changer : " + changement[n], 'toutes (Claude ne propose pas de changer la règle)'
    sortie.append({'n': n, 'qui': f['qui'], 'fonction': f['fonction'], 'classe': c, 'raison': raison, 'proposition': prop})
json.dump(sortie, open(out_json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

compte = {}
for s in sortie:
    compte[s['classe']] = compte.get(s['classe'], 0) + 1
reservees = [s for s in sortie if not s['proposition'].startswith('toutes')]
with open(out_md, 'w', encoding='utf-8') as m:
    m.write(f"Fonctions classées : {len(sortie)} (" + ', '.join(f"{k} : {v}" for k, v in compte.items()) + ").\n\n")
    m.write(f"Fonctions que Claude réserve à une formule : {len(reservees)} ("
            + ', '.join(f"{s['n']} → {s['proposition']}" for s in reservees) + ").\n\n")
    m.write("| N° | Qui | Fonction | Classe | Loi ou ligne | Formules |\n|---|---|---|---|---|---|\n")
    for s in sortie:
        m.write(f"| {s['n']} | {s['qui']} | {s['fonction']} | {s['classe']} | {s['raison']} | {s['proposition']} |\n")
print(len(sortie), 'fonctions classées :', compte, '; réservées :', [s['n'] for s in reservees])
