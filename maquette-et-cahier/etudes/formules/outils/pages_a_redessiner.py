"""Écrit pages-a-redessiner.json : chaque page existante que les formules touchent, groupée par écran, avec ce qui change,
puis les nouvelles pages. Usage : python3 -I pages_a_redessiner.py pages-relevees.json ../pages-a-redessiner.json"""
import json, re, sys
src, out = sys.argv[1], sys.argv[2]
pages = json.load(open(src, encoding='utf-8'))
CHANGE = {
    'SP8': ("redessiner", "La phrase « 49 € HT par établissement ouvert et par mois, tout compris » devient le tableau des trois formules (Légère 15 €, Étendue 29 €, Complète 49 € HT par établissement compté et par mois), chacune avec son TTC à 20 %, à 8,5 % et sans TVA, sa limite de factures, le supplément de 0,20 € HT et son plafond, et ses fonctions en plus. Le calculateur demande aussi les factures du mois et donne le prix de chaque formule, sans appeler le serveur. « Tout est dans le prix » devient « Dans chaque formule » (caisse sécurisée et clôtures, factures et facture électronique, comptabilité, courrier recommandé, comptes et caisses sans limite, export complet au départ). L'exemple de trois établissements montre les trois formules. Pas de « dès », pas de badge « populaire »."),
    'SP1': ("redessiner", "Le prix unique devient « Trois formules : 15 €, 29 € ou 49 € HT par établissement et par mois », avec le lien vers « Abonnements » ; jamais « dès »."),
    'E24.1': ("redessiner", "« Votre abonnement commence » nomme la formule choisie, sa limite, le supplément et son plafond, le prix HT et TTC par établissement ; le propriétaire voit « Changer de formule » jusqu'à la validation ; l'administrateur lit sans bouton."),
    'E24.3': ("redessiner", "L'annotation seule : le prix de 49 € devient celui de la formule Complète, nommée ; la réactivation propose la dernière formule."),
    'E24.5': ("redessiner", "« Dès son ouverture, cet établissement est compté » dit le prix de la formule de la société et sa limite de factures."),
    'E24.6': ("redessiner", "L'« À faire » du changement de prix nomme la formule dont le prix change."),
    'E24.8': ("redessiner", "« Premières étapes » : « Rien n'est facturé avant la validation » ; une étape « Choisir votre formule » (Légère choisie si rien n'est choisi)."),
    'E24.9': ("redessiner", "Les conditions générales, partie « Abonnement » : les trois formules, leurs limites, le supplément et son plafond, le passage d'une formule à l'autre, la garantie de prix des douze premiers mois pour chaque formule."),
    'EM24.11': ("redessiner", "« Le prix de votre abonnement change » nomme la formule et dit les prix des autres formules."),
    'EM24.2': ("relire", "Les montants restent justes si la société de l'exemple est en Complète (49 €) ; rien d'autre ne change."),
    'EM24.3': ("relire", "Même raison."),
    'EM24.4': ("relire", "Même raison."),
    'EM24.6': ("relire", "Même raison."),
    'E25.3': ("relire", "« 58,80 € TTC restent dus » reste juste en Complète ; rien d'autre ne change."),
    'N24.1': ("redessiner", "L'en-tête « Un seul prix, sans limite : caisses, comptes, documents, plateforme agréée et export au départ » devient la carte de la formule : nom, prix HT et TTC, limite, supplément ; sous elle, le compte du mois de chaque établissement (« 32 factures sur 50 ») ; « Changer de formule » pour le propriétaire seul ; « Comptes et caisses sans limite » reste. Pour le cabinet, la ligne « Espace du cabinet » dit le prix de sa formule."),
    'N24.2': ("redessiner", "Chaque ligne de la facture nomme la formule ; la liste montre un supplément quand il y en a un."),
    'N24.3': ("redessiner", "La page « Abonnement » derrière la fenêtre prend la carte de la formule."),
    'N24.4': ("redessiner", "Même chose ; la fenêtre de la résiliation ne change pas."),
    'N24.5': ("redessiner", "La réactivation propose la dernière formule et laisse en choisir une autre."),
    'N24.6': ("redessiner", "La facture et l'avoir de PILIQI : la ligne de chaque établissement nomme sa formule (« Complète, 31 jours sur 31 ») ; la ligne « Factures au-delà de la limite » quand il y en a."),
    'N24.8': ("redessiner", "Le bandeau du changement de prix nomme la formule (« Le prix de la formule Complète passe à … »)."),
    'N25.16': ("redessiner", "Côté éditeur : la facture, l'avoir et la vue du mois nomment la formule de chaque ligne et montrent le supplément."),
}
def ecran(p):
    m = re.search(r"(SP\d+|EM\d+\.\d+|[EFNR]\d+\.\d+)", p.split('/')[-1].replace('images-module-24-', '').replace('images-module-25-', ''))
    return m.group(1) if m else '?'
groupes = {}
for p in pages:
    e = ecran(p['page'])
    if e not in CHANGE:
        sys.exit(f"ERREUR : écran sans description : {e} ({p['page']})")
    g = groupes.setdefault(e, {'ecran': e, 'action': CHANGE[e][0], 'ce_qui_change': CHANGE[e][1], 'pages': []})
    g['pages'].append({'page': p['page'], 'montre_49': p['montre_49']})
NOUVELLES = [
    ("E24.8-premieres-etapes-choisir-votre-formule", "Premières étapes, avec l'étape « Choisir votre formule » ouverte : les trois formules, leurs limites, le supplément."),
    ("N24.10-fenetre-choisir-la-formule-avant-la-validation", "La fenêtre du choix avant la validation, sans double authentification puisque rien n'est facturé."),
    ("N24.10-fenetre-changer-de-formule-monter", "Monter : effet aujourd'hui, ce jour à la nouvelle formule, fonctions ouvertes aussitôt ; double authentification."),
    ("N24.10-fenetre-changer-de-formule-descendre", "Descendre : date d'effet (fin du jour choisi), ce que coûtera le mois en cours d'après les factures déjà émises, ce qui se cache ; double authentification."),
    ("N24.10-refus-poste-reconnu", "« L'abonnement ne se gère pas depuis un poste reconnu. »"),
    ("N24.1-abonnement-changement-de-formule-a-venir", "La descente programmée, annulable jusqu'à sa date."),
    ("N24.1-abonnement-limite-proche", "Le bandeau « Boutique du port a émis 40 des 50 factures de la formule Légère ce mois-ci » et le compte de chaque établissement."),
    ("N24.1-abonnement-au-dela-de-la-limite", "Le compte au-delà de la limite, le supplément prévu à ce jour et le plafond atteint ou non."),
    ("E24.6-a-faire-limite-proche-et-depassee", "Les deux lignes de l'« À faire » de l'espace de la société, pour le propriétaire et l'administrateur de tous les établissements."),
    ("N24.6-facture-de-piliqi-avec-supplement", "Une ligne d'établissement en Légère, puis « Factures au-delà de la limite : 30 × 0,20 € = 6,00 € HT », et le plafond quand il joue."),
    ("N24.6-facture-de-piliqi-deux-formules-dans-le-mois", "Une ligne « Légère du 01 au 19, Étendue du 20 au 31 » arrondie une fois (20,42 € HT)."),
    ("EM24.13-email-limite-proche", "L'e-mail du seuil de 80 %, un par établissement et par mois, au propriétaire et à l'administrateur de tous les établissements."),
    ("EM24.14-email-limite-depassee", "L'e-mail de la première facture au-delà, avec le supplément et son plafond."),
    ("EM24.15-email-formule-changee", "La confirmation du changement de formule, avec sa date d'effet et le prix."),
]
redessiner = sum(len(g['pages']) for g in groupes.values() if g['action'] == 'redessiner')
relire = sum(len(g['pages']) for g in groupes.values() if g['action'] == 'relire')
doc = {
    'etude': "Étude des formules d'abonnement, Claude, 14/12/2026",
    'methode': "outils/relever_49.py lit le texte visible de chaque page HTML de en-cours/ (hors depart-* et index), garde « 49 € » quand un mot de l'abonnement est à moins de 160 caractères avant ou 80 après ; outils/relever_pages.py ajoute les pages qui montrent le prix unique, son TTC (58,80 €, 53,17 €), un exemple chiffré, un prix par établissement ou le prix de l'abonnement, en écartant les relevés de banque. Un relevé large de « 49 € » trouve 184 fichiers, parce qu'il prend aussi 126,49 € ou 1 249,00 € : ce chiffre ne compte pas.",
    'comptes': {
        'pages_existantes_touchees': len(pages),
        'qui_montrent_49_euros': sum(p['montre_49'] for p in pages),
        'dont_le_prix_dans_la_page': 48,
        'dont_le_prix_dans_l_annotation_seule': 2,
        'a_redessiner': redessiner,
        'a_relire_seulement': relire,
        'nouvelles_pages': len(NOUVELLES),
        'ecrans_existants': len(groupes),
    },
    'hypothese': "La société des exemples déjà dessinés passe en Complète (49 € HT) : ses montants, factures et TTC restent justes ; seuls le nom de la formule et l'en-tête du prix unique changent.",
    'fonctions_proposees': "Hors de ces comptes : les écrans des fonctions proposées par l'étude des logiciels (QL1 à QL10 et QL16) se dessinent avec elles, si l'éditeur les retient. Trois ont un état de plus, en Légère, où leur part réservée ne paraît pas : l'onglet « Semaines à venir » de la « Trésorerie » (QL3), le bouton « Proposer depuis le stock bas » des commandes (QL4), la remise de fidélité proposée à la caisse et à la facture (QL8).",
    'ecrans': sorted(groupes.values(), key=lambda g: g['ecran']),
    'nouvelles_pages': [{'page': n, 'ce_qu_elle_montre': t} for n, t in NOUVELLES],
}
json.dump(doc, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(doc['comptes'], ensure_ascii=False))
