"""Reprise du 20/12/2026 (politique « Autre exemple ») : repart de decisions.avant-reprise.json et réécrit decisions.json."""
import sys, json
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from decisions import *
nn = '23'
inv = lire_json(os.path.join(dossier_sortie(nn), 'inventaire.json'))
dec = json.load(open(os.path.join(dossier_sortie(nn), 'outils', 'decisions.avant-reprise.json'), encoding='utf8'))
final, err, st = fusionner(inv, dec)
pages = {p['page']: p for p in inv['pages']}
sys.path.insert(0, os.path.join(dossier_sortie(nn), 'outils'))
from ctx import contexte
ents = list(dec['elements'])
index = {(x['page'], x['index']): k for k, x in enumerate(ents)}

def poser(n, i, libelle, **kw):
    ent = {'page': n, 'index': i, 'libelle': libelle}
    ent.update(kw)
    if (n, i) in index:
        ents[index[(n, i)]] = ent
    else:
        ents.append(ent); index[(n, i)] = len(ents) - 1

def ctx_nom(n):
    return pages[n]['compte']

# 1. les cinq « Fermer » / « Annuler » vers la page d'erreur : la page d'où l'on vient la plus proche
FERMER = {
    ('E23.2-modele-relance-payer-en-ligne', 'Fermer'): ('E23.3-facture-relancer-lien',
        "l'aperçu du message de relance s'ouvre depuis la fenêtre « Relancer : joindre le lien de paiement » : c'est la page d'où l'on vient"),
    ('E23.8-rembourser-paiement-en-ligne', None): ('E23.1-fiche-facture-remboursement-a-noter',
        "la fiche de l'avoir sous la fenêtre n'est pas dessinée dans la partie ; la fenêtre « Rembourser » s'ouvre aussi depuis la fiche de facture « remboursement à noter » : état dessiné le plus proche"),
    ('E23.8-rembourser-prerempli-depuis-la-facture', None): ('E23.1-fiche-facture-remboursement-a-noter',
        "la fenêtre « Rembourser » préremplie s'ouvre depuis « Noter le remboursement » de cette fiche de facture : c'est la page d'où l'on vient"),
}
for (n, lib), (cible, raison) in FERMER.items():
    for e in pages[n]['elements']:
        if e['zone'] == 'fenetre' and e['libelle'] in ('Fermer', 'Annuler') and (lib is None or e['libelle'] == lib):
            x = final[n][e['i']]
            if x['action'] == 'page' and 'introuvable' in x['cible']:
                poser(n, e['i'], e['libelle'], decision='page', cible=cible, au_plus_proche=True, raison=raison)

# 2. les autres éléments « à dessiner »
HORS = {
    'Lire l’annonce': ('21:N21.1-sous-traitants-de-piliqi-nouveau-sous-traitant-annonce', "carte « Nouveau sous-traitant » : annonce dessinée en partie 21"),
    'Lire l’avis': ('21:N21.7-avis-de-violation-non-lu', "carte « Violation de données signalée » : avis non lu dessiné en partie 21"),
}
for n, p in pages.items():
    for e in p['elements']:
        x = final[n][e['i']]
        if x['action'] != 'a_dessiner':
            continue
        ec, lib, z = x['ecran'], e['libelle'], e['zone']
        ctxt = ''
        if lib in HORS and z == 'contenu':
            c, r = HORS[lib]
            poser(n, e['i'], lib, decision='hors', cible_hors=c, raison=r)
        elif lib.startswith('TK-MTR-') and ec.startswith('Fiche d’un ticket de caisse'):
            if p['compte'].startswith('SH'):
                poser(n, e['i'], lib, decision='hors', cible_hors='06:F6.10-fiche-ticket-sans-bouton-avoir',
                      raison="fiche d'un ticket de caisse, dessinée en partie 06 pour le même compte (S. Haddad)")
            else:
                poser(n, e['i'], lib, decision='hors', cible_hors='06:E6.3-fiche-ticket-transformer-et-reimprimer',
                      raison="fiche d'un ticket de caisse, dessinée en partie 06 pour le même compte (H. Perrin)")
        elif ec.startswith('Affecter une opération : versement du compte Stripe de la société'):
            poser(n, e['i'], lib, decision='page', cible='E23.7-affecter-versement-du-prestataire-choix', au_plus_proche=True,
                  raison="même fenêtre « Affecter une opération » d'un versement de Stripe, dessinée pour le versement du prestataire (même compte, autres montants) : état dessiné le plus proche")
        elif ec.startswith('Fiche de la facture FAC-MTR-2027-000415') and lib == 'Fermer':
            poser(n, e['i'], lib, decision='page', cible='E23.1-fiche-facture-contestation', au_plus_proche=True,
                  raison="comme l'autre « Fermer » de la même fenêtre : la fiche de facture sous la fenêtre n'est pas dessinée, la plus proche est celle-ci")
        elif ec.startswith('Fiche de la facture FAC-MTR-2027-000391 (en retard) sans fenêtre') and lib == 'Annuler':
            poser(n, e['i'], lib, decision='page', cible='E23.1-fiche-facture-paiement-en-ligne-recu', au_plus_proche=True,
                  raison="comme « Fermer » de la même fenêtre « Relancer » : la fiche de facture sous la fenêtre n'est pas dessinée, la plus proche est celle-ci")
        elif lib == 'Ouvrir' and ec.startswith('Écran résultat de « Ouvrir »'):
            if n.startswith('R23.2'):
                poser(n, e['i'], lib, decision='hors', cible_hors='13:N13.4-comptabilite-tenue-par-le-cabinet-banque',
                      raison="« Ouvrir » un relevé arrêté du dossier : comptabilité du dossier, onglet banque, dessinée en partie 13 pour le même compte de cabinet (Inès B.)")
            else:
                t = contexte(n, [e['i']], 60)[e['i']][1]
                if t.startswith('Urgent Données personnelles'):
                    poser(n, e['i'], lib, decision='hors', cible_hors='21:N21.1-donnees-personnelles-demandes-ouvertes',
                          raison="carte « Données personnelles · demandes ouvertes » : page des demandes, dessinée en partie 21")
                elif t.startswith('PL Plateforme'):
                    poser(n, e['i'], lib, decision='hors', cible_hors='09:N9.1-plateforme-connectee',
                          raison="ligne « Plateforme agréée » : l'onglet « Plateforme » de la facture électronique, dessiné en partie 09")
                elif t.startswith('BA Banque'):
                    poser(n, e['i'], lib, decision='page', cible='E23.7-banque-versements-du-prestataire',
                          raison="ligne « Banque » : la page « Banque » dessinée dans la partie pour le propriétaire (S. Haddad, même société), même écran : autre exemple")
        elif lib == 'Ouvrir' and ec.startswith('Compte Stripe propre de Créteil'):
            t = contexte(n, [e['i']], 80)[e['i']][1]
            if 'Vincennes' in t and 'En erreur' not in t:
                poser(n, e['i'], lib, decision='page', cible='N23.12-compte-d-un-etablissement', au_plus_proche=True,
                      raison="même écran « Compte Stripe d'un établissement », dessiné pour Montreuil · Croix-de-Chavaux (même société, état connecté, autres données) : état dessiné le plus proche")
        elif lib == 'Paiements' and z == 'menu':
            poser(n, e['i'], lib, decision='hors', cible_hors='06:E6.5-paiements-modes-et-cloture',
                  raison="liste des paiements d'un établissement : écran dessiné en partie 06 (autre compte, règle 7)")
        elif z == 'menu' and (lib.startswith('MO MOBILE EXPRESS') or lib == 'Tableau de bord') and p['compte'].startswith('AB'):
            poser(n, e['i'], lib, decision='hors', cible_hors='11:F11.4-graphiques-et-tva-d-un-administrateur',
                  raison="tableau de bord d'un administrateur : écran dessiné en partie 11 (administrateur d'une sélection)")
        elif z == 'menu' and lib.startswith('PA Paris 11e'):
            poser(n, e['i'], lib, decision='hors', cible_hors='11:E11.1-tableau-de-bord-du-proprietaire',
                  raison="tableau de bord d'un établissement : écran dessiné en partie 11")
dec['elements'] = ents
dec['reprise'] = '20/12/2026 : politique « Autre exemple »'
json.dump(dec, open(os.path.join(dossier_sortie(nn), 'decisions.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('éléments décidés :', len(ents))
