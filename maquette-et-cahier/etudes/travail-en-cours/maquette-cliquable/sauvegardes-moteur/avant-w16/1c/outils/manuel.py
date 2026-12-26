# exécuté par generer.py (même espace de noms) : décisions à la main
def lib_de(page, i):
    return next(e['libelle'] for e in pages[page]['elements'] if e['i'] == i)
def deja(page, i):
    return any(x['page'] == page and x['index'] == i for x in elements)
def ajouter(page, i, decision, raison, **kw):
    if deja(page, i):
        return
    el(page, i, lib_de(page, i), decision, raison, **kw)
    hand.pop((page, i), None)

# --- « Voir tous les contrôles » (carte du dossier vu par le cabinet) : contrôles de la comptabilité (partie 17)
for pg in ('15-F15.7-098-administrateur', '18-F18.9-F17.22-F15.7-098-administrateur', '22-F21b.2-F15.7-098-administrateur-bande'):
    n = 'images-module-' + pg
    ajouter(n, 58, 'hors', 'contrôles de la comptabilité de la société : même écran dessiné pour un autre compte (propriétaire), partie 17 (même décision que F17.22)',
            cible_hors='17:N17.9-controles-de-la-comptabilite-proprietaire')
# --- vérification d'une société
ajouter(P('2c', 'VS1-verification-administrateur-attente'), 15, 'page',
        'revérifier auprès de l\'INSEE : le second établissement passe à « Contrôlé », l\'écran de la société validée (même compte, J. Bonnet, mêmes établissements)',
        cible=P('2c', 'VS1-verification-administrateur-valide'), au_plus_proche=True)
# --- N10.6 : documents d'une liste de ventes (fiches dessinées pour un établissement)
for pg in ('10-N10.6-recettes-sans-banque', '10-N10.6-ventes-portee-limitee'):
    n = 'images-module-' + pg
    for e in pages[n]['elements']:
        if e['zone'] != 'contenu' or e['decision']['etat'] == 'decide':
            continue
        L = e['libelle']
        if L.startswith('FAC-'):
            ajouter(n, e['i'], 'hors', 'numéro d\'une facture de vente : sa fiche, dessinée en partie 06 (autre compte, même côté)', cible_hors='06:E6.3-fiche-facture-acomptes-deduits')
        elif L.startswith('AV-'):
            ajouter(n, e['i'], 'hors', 'numéro d\'un avoir de vente : sa fiche, dessinée en partie 06 (autre compte, même côté)', cible_hors='06:E6.4-fiche-avoir-d-annulation')
        elif L.startswith('TK-'):
            ajouter(n, e['i'], 'hors', 'numéro d\'un ticket : sa fiche, dessinée en partie 06 (autre compte, même côté)', cible_hors='06:E6.3-fiche-ticket-transformer-et-reimprimer')
# --- E21.3 : pièces d'un salarié
ajouter(P('21', 'E21.3-084-remunerations-administrateur-d-une-selection'), 19, 'hors',
        'préparer les pièces d\'un salarié : la fenêtre « Pièces d\'un salarié », dessinée en partie 21 pour un autre compte du même côté',
        cible_hors='21:E21.3-084-remunerations-pieces-d-un-salarie-fenetre')
# --- E25.8 : « À faire » des actes de l'éditeur, administrateur
E258 = P('25', 'E25.8-a-faire-actes-de-l-editeur-administrateur')
ajouter(E258, 27, 'hors', 'déconnexion : l\'écran de connexion, partie 2 (même décision qu\'en E24.6)', cible_hors='2:C1-connexion')
ajouter(E258, 28, 'page', 'carte « Récupération du propriétaire » : l\'opposition en cours vue par L. Fontaine (même compte)', cible=P('25', 'N25.20-opposition-en-cours-administrateur'))
ajouter(E258, 29, 'hors', 'carte « Mise en demeure de l\'éditeur » : l\'écran de la mise en demeure, dessiné en partie 25 pour le propriétaire (autre compte du même côté)', cible_hors='25:E25.2-societe-mise-en-demeure')
ajouter(E258, 30, 'hors', 'carte « Attestation de l\'éditeur » : l\'attestation, dessinée en partie 25', cible_hors='25:E25.9-attestation-version-majeure-et-signataire')
ajouter(E258, 31, 'hors', 'carte « Ajoutez un moyen de paiement » : la fenêtre « Moyen de paiement », dessinée en partie 24 (autre compte du même côté)', cible_hors='24:N24.3-fenetre-carte')
ajouter(E258, 32, 'hors', 'carte « Votre carte expire » : la fenêtre « Moyen de paiement : carte », partie 24', cible_hors='24:N24.3-fenetre-carte')
ajouter(E258, 33, 'hors', 'carte « Mandat de prélèvement révoqué » : la fenêtre « Moyen de paiement : prélèvement SEPA », partie 24', cible_hors='24:N24.3-fenetre-prelevement-sepa')
for i in (34, 35, 36, 37, 38, 39, 40, 43, 44, 45):
    f = rep.get('%s|%d' % (P('24', 'E24.6-a-faire-vue-de-l-administrateur'), i - 6))
    assert f and f['lib'] == lib_de(E258, i), (i, f and f['lib'], lib_de(E258, i))
    f = f['f']
    if f['action'] == 'hors':
        ajouter(E258, i, 'hors', 'même carte qu\'en E24.6 (partie 24) : ' + f['motif'], cible_hors=f['cible_hors'])
    else:
        ajouter(E258, i, 'a_dessiner', 'même carte qu\'en E24.6 (partie 24) : ' + f['motif'], ecran=f['ecran'])
ajouter(P('25', 'N25.20-opposition-en-cours-administrateur'), 18, 'hors',
        'je m\'oppose : l\'écran « Opposée », dessiné en partie 25 pour le propriétaire (autre compte du même côté)', cible_hors='25:N25.20-opposition-opposee')

# --- « Comptabilité » du menu de L. Fontaine : le groupe s'ouvre sur « Tenue de l'exercice » (même compte, page de la partie)
from commun import meme_compte
REF = pages[P('11', 'N11.1-lecture-seule')]['compte']
for n, p in pages.items():
    if n == P('11', 'N11.1-lecture-seule') or not meme_compte(p['compte'], REF):
        continue
    for e in p['elements']:
        if e['zone'] == 'menu' and norm(e['libelle']).lower() == 'comptabilité' and e['decision'].get('action') == 'hors':
            ajouter(n, e['i'], 'page', 'menu : le groupe « Comptabilité » s\'ouvre, pour L. Fontaine (même compte), sur « Tenue de l\'exercice », page de la partie',
                    cible=P('11', 'N11.1-lecture-seule'))
