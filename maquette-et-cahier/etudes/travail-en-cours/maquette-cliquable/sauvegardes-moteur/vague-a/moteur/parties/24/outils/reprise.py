"""Reprise du 20/12/2026 (politique « Autre exemple ») : repart de decisions.avant-reprise.json et réécrit decisions.json."""
import sys, json, copy
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from decisions import *
nn = sys.argv[1] if len(sys.argv)>1 else "24"
inv = lire_json(os.path.join(dossier_sortie(nn), 'inventaire.json'))
dec = json.load(open(os.path.join(dossier_sortie(nn), 'outils', 'decisions.avant-reprise.json'), encoding='utf8'))
final, err, st = fusionner(inv, dec)
assert not err, err
pages = {p['page']: p for p in inv['pages']}

FACT = 'N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du'
# (début de l'écran, [libellés], pages ou None) -> décision
T = []
def r(ecran, **kw): T.append((ecran, kw))
r('Page « Abonnement » de la Brasserie du Quai vue par M. Bailly', decision='page', cible='N24.1-abonnement-vue-de-l-administrateur',
  raison="même page « Abonnement » en lecture seule dessinée pour un autre administrateur (L. Fontaine, SAS Mobile Express) : autre exemple")
r('Fenêtre « Changer le moyen de paiement » de SAS Brasserie', decision='page', cible='N24.3-fenetre-carte',
  raison="même fenêtre « Changer le moyen de paiement » dessinée pour S. Haddad (SAS Mobile Express) : autre exemple ; elle s'ouvre sur la page « Abonnement »")
r('Page « Abonnement » de la Brasserie du Quai juste après', decision='page', cible='N24.1-abonnement-actif',
  raison="même page « Abonnement » du propriétaire dessinée pour S. Haddad (SAS Mobile Express, formule choisie, moyen de paiement enregistré) : autre exemple ; la Brasserie du Quai n'a pas encore de moyen de paiement")
r('Fenêtre « Régler maintenant »', decision='page', cible='N24.3-regler-maintenant-choix',
  raison="même fenêtre « Régler maintenant » dessinée pour SAS Mobile Express (270 € dus) : autre exemple")
r('Onglet « Factures de PILIQI » de', decision='page', cible=FACT,
  raison="même onglet « Factures de PILIQI » dessiné pour S. Haddad (SAS Mobile Express, avec factures, avoir et reste dû) : autre exemple", exclu='Cabinet')
r('Fenêtre « Changer le moyen de paiement » de SARL', decision='page', cible='N24.3-fenetre-carte',
  raison="même fenêtre « Changer le moyen de paiement » dessinée pour S. Haddad (SAS Mobile Express) : autre exemple")
r('Fenêtre « Changer le moyen de paiement » de SAS Atelier', decision='page', cible='N24.3-fenetre-carte',
  raison="même fenêtre « Changer le moyen de paiement » dessinée pour S. Haddad (SAS Mobile Express) : autre exemple")
r('Fenêtre « Changer le moyen de paiement » de SAS Logistique', decision='page', cible='N24.3-fenetre-carte',
  raison="même fenêtre « Changer le moyen de paiement » dessinée pour S. Haddad (SAS Mobile Express) : autre exemple")
r('Fenêtre « Changer votre formule et vos options » de l\'Hôtel', decision='page', cible='N24.10-prendre-plus-de-factures-a-l-annee', au_plus_proche=True,
  raison="seule fenêtre « Changer votre formule et vos options » de l'Hôtel des Tilleuls (payé à l'année) ; elle montre 20 factures en plus, pas les 40 de la page source : état dessiné le plus proche, même compte")
r('Fenêtre « Fermer l’établissement » de', decision='page', cible='E24.5-fermer-un-etablissement-fenetre', au_plus_proche=True,
  raison="même fenêtre « Fermer l'établissement » dessinée pour un autre établissement de la Maison Ferrand (Marigot) : état dessiné le plus proche, même compte")
r('Fenêtre « Résilier l’abonnement » de', decision='page', cible='N24.4-resilier-fenetre',
  raison="même fenêtre « Résilier l'abonnement » dessinée pour S. Haddad (SAS Mobile Express) : autre exemple", exclu='Cabinet')
r('Gestion d\'un établissement', decision='hors', cible_hors='1:A-modification',
  raison="« Gérer » ouvre la fiche de l'établissement, dessinée en partie 1 pour la même société (Maison Ferrand, Lyon · Les Halles)")
r('Retour du prestataire : carte', decision='page', cible='N24.9-moyen-enregistre', au_plus_proche=True,
  raison="même écran de retour du prestataire ; le moyen dessiné est un prélèvement SEPA, pas la carte •••• 4242 : état dessiné le plus proche")
r('Aperçu du PDF d\'une facture mensuelle payée', decision='page', cible='N24.6-facture-de-piliqi-deux-territoires', au_plus_proche=True,
  raison="même aperçu de PDF d'une facture de PILIQI du même compte (facture …000012, autre numéro et autre mois) : état dessiné le plus proche")
r('Aperçu du PDF de la facture K7Q2XD9M4PTH8WRC-000010', decision='page', cible='N24.6-facture-de-piliqi-deux-territoires', au_plus_proche=True,
  raison="même aperçu de PDF d'une facture de PILIQI du même compte (facture …000012 ; la …000010 n'est pas dessinée) : état dessiné le plus proche")
r('Aperçu du PDF de la facture T4W8HN2Q6ZKD9R3V-000002', decision='page', cible='N24.6-facture-factures-au-dela', au_plus_proche=True,
  raison="même aperçu de PDF d'une facture de PILIQI du même compte (facture …000003 ; la …000002 n'est pas dessinée) : état dessiné le plus proche")
r('Page « Abonnement » d\'Atelier Morel réactivée', decision='page', cible='N24.1-abonnement-actif',
  raison="même page « Abonnement » d'une société active, dessinée pour S. Haddad (SAS Mobile Express) : autre exemple")
r('Page « Abonnement » de S. Haddad après le passage', decision='page', cible='N24.1-abonnement-baisse-a-venir',
  raison="même compte : le passage à la formule inférieure s'enregistre et la page « Abonnement » montre la baisse à venir (comme « Enregistrer le changement » de N24.10-fenetre)")
r('Page « Abonnement » de S. Haddad payée à l\'année', decision='page', cible='N24.1-abonnement-a-l-annee',
  raison="même page « Abonnement » payée à l'année, dessinée pour l'Hôtel des Tilleuls (SARL, S. Renaud) : autre exemple")
r('Page « Abonnement » de l\'Hôtel des Tilleuls après la résiliation', decision='page', cible='N24.1-abonnement-resiliation-a-venir',
  raison="même page « Abonnement » avec la résiliation à venir, dessinée pour S. Haddad (SAS Mobile Express) : autre exemple")
r('Page « Abonnement » de l\'Hôtel des Tilleuls après « Revenir', decision='page', cible='N24.1-abonnement-actif',
  raison="même page « Abonnement » payée chaque mois, dessinée pour S. Haddad (SAS Mobile Express) : autre exemple")
r('Tableau de bord d\'Atelier Morel', decision='hors', cible_hors='11:E11.5-accueil-de-la-societe',
  raison="tableau de bord d'une société active : écran dessiné en partie 11")

nb = 0
ents = [x for x in dec['elements']]
index = {(x['page'], x['index']): k for k, x in enumerate(ents)}
rapport = []
for n, p in pages.items():
    for e in p['elements']:
        x = final[n][e['i']]
        if x['action'] != 'a_dessiner' or e['zone'] in ('menu', 'entete', 'note'):
            continue
        hit = None
        for ec, kw in T:
            if x['ecran'].startswith(ec) and not (kw.get('exclu') and kw['exclu'] in x['ecran']):
                hit = kw; break
        if hit is None:
            continue
        ent = {'page': n, 'index': e['i'], 'libelle': e['libelle']}
        ent.update({k: v for k, v in hit.items() if k != 'exclu'})
        if (n, e['i']) in index:
            ents[index[(n, e['i'])]] = ent
        else:
            ents.append(ent); index[(n, e['i'])] = len(ents) - 1
        nb += 1
# « Fermer » / « Annuler » des aperçus PDF de l'Hôtel des Tilleuls : la page sous la fenêtre est la liste des factures
for n in ('N24.6-facture-de-l-annee', 'N24.6-facture-factures-au-dela', 'N24.6-facture-hausse-en-cours-d-annee'):
    for e in pages[n]['elements']:
        if e['libelle'] in ('Fermer', 'Annuler') and e['zone'] == 'fenetre':
            ent = {'page': n, 'index': e['i'], 'libelle': e['libelle'], 'decision': 'page', 'cible': FACT, 'au_plus_proche': True,
                   'raison': "la page sous l'aperçu est la liste « Factures de PILIQI », non dessinée pour l'Hôtel des Tilleuls mais dessinée pour S. Haddad (SAS Mobile Express) : autre exemple, état le plus proche"}
            if (n, e['i']) in index:
                ents[index[(n, e['i'])]] = ent
            else:
                ents.append(ent); index[(n, e['i'])] = len(ents) - 1
            nb += 1
dec['elements'] = ents
dec['reprise'] = '20/12/2026 : politique « Autre exemple »'
json.dump(dec, open(os.path.join(dossier_sortie(nn), 'decisions.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('modifiés', nb)
