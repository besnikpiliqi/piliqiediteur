"""Écrit etude-u/etats-et-couleurs.md à partir de lexique.json (mots d'état lus dans la maquette) et des choix ci-dessous."""
import json
L = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-u/scripts/lexique.json'))
# Couleur choisie pour les mots qui en ont plusieurs aujourd'hui, avec la raison.
CHOIX = {
 'Brouillon': ('neutre', 'pas encore émis ni validé : rien ne compte encore (documents-de-vente.md l. 25)'),
 'Caution': ('neutre', 'la caution bancaire remplace la retenue : rien à encaisser'),
 'Départ passé': ('orange', 'le séjour reste à facturer'),
 'Déposée': ('vert', 'déposée auprès de l’administration ou de la plateforme : fait (comptabilite.md l. 79, facture-electronique.md l. 108 et l. 114)'),
 'Dépôt à rendre': ('orange', 'le dépôt de garantie reste à rendre'),
 'Désactivé': ('rouge', 'coupé, comme « Révoqué » et « Désactivée »'),
 'En cours': ('bleu', 'commencé, pas fini, rien à faire tout de suite'),
 'En retard': ('rouge', 'échéance passée : en rouge dès le lendemain (tableau-de-bord.md l. 54 et l. 63)'),
 'En échec': ('rouge', 'l’envoi ou l’appel a échoué'),
 'Envoyé': ('bleu', 'parti, la réponse du destinataire reste à venir'),
 'Expirée': ('neutre', 'n’est plus valable, comme « Expiré »'),
 'Importée': ('vert', 'entrée dans PILIQI : fait'),
 'Opposition': ('rouge', 'le paiement est bloqué par une opposition'),
 'Ouvert': ('bleu', 'pas encore clos'),
 'Ouverte': ('bleu', 'pas encore close'),
 'Pièce manquante': ('orange', 'une pièce reste à déposer'),
 'Préparée': ('bleu', 'prête, la validation ou le dépôt reste à venir'),
 'Refusée': ('rouge', 'refusée : un refus, comme « Refusé »'),
 'Rejetée': ('rouge', 'rejetée par l’administration ou la plateforme (declaration-de-tva.md, facture-electronique.md l. 114)'),
 'Renvoyée': ('orange', 'renvoyée pour être refaite'),
 'Retiré': ('neutre', 'retiré : n’a plus d’accès, rien à faire'),
 'Reçue': ('bleu', 'arrivée, pas encore traitée (echanges-cabinet-client.md l. 17, donnees-personnelles.md l. 22)'),
 'Suspendu': ('orange', 'arrêté pour un temps'),
 'Terminée': ('neutre', 'finie, rien à faire'),
 'Transmise': ('vert', 'transmise : fait de notre côté'),
 'Validée': ('vert', 'validée : fait'),
 'À affecter': ('orange', 'reste à affecter'),
 'À classer': ('orange', 'reste à classer'),
 'À faire': ('orange', 'reste à faire'),
 'À venir': ('bleu', 'prévu, pas encore commencé'),
 'Échue': ('orange', 'l’échéance est arrivée : reste à encaisser (« Retenue de garantie échue : à encaisser. », tableau-de-bord.md l. 38)'),
}
# Sens des mots à une seule couleur (court).
SENS = {
 'Abandonné': 'abandonné en cours de route', 'Accepté': 'accepté par le client', 'Acceptée': 'acceptée', 'Actif': 'en service', 'Active': 'en service',
 'Affectée': 'rattachée à son document', 'Annoncée': 'annoncée, pas encore faite', 'Annulé': 'annulé, ne compte plus', 'Archivée': 'rangée, ne sert plus',
 'Attestation attendue': 'une attestation reste à recevoir', 'Avoir': 'corrigée par un avoir', 'Cachée à la société': 'pas montrée à la société',
 'Chèque impayé': 'chèque revenu impayé', 'Clos': 'fini et fermé', 'Close': 'finie et fermée', 'Confirmée': 'confirmée', 'Consignée': 'consignée chez un tiers jusqu’à l’échéance',
 'Contesté': 'contesté', 'Contestée': 'contestée, à régler', 'Courrier envoyé': 'courrier parti, réponse à venir', 'Dans le barème': 'prix dans le barème',
 'Demandée': 'demandée, réponse à venir', 'Due': 'à payer', 'Dédouanement à compléter': 'dédouanement à compléter', 'Désactivée': 'coupée',
 'En attente de 15:': 'en attente d’une heure donnée', 'En attente de code': 'en attente du code', 'En attente de confirmation': 'en attente d’une confirmation',
 'En cours de traitement': 'en cours de traitement', 'En dépôt': 'objet en dépôt-vente', 'En litige': 'en litige, à régler', 'En vigueur': 'valable aujourd’hui',
 'Encaissé': 'encaissé', 'Envoyé · code valable 30 jours': 'code envoyé, réponse à venir', 'Envoyée': 'partie, réponse à venir', 'Expire': 'expire bientôt',
 'Expiré': 'n’est plus valable', 'Extournée': 'annulée par une écriture inverse', 'Facture à recevoir': 'facture du fournisseur attendue', 'Faite': 'faite',
 'Faite en partie': 'faite en partie', 'Fermée par le propriétaire': 'fermée', 'Finit dans 30 jours': 'finit bientôt', 'Hors barème, confirmé': 'hors barème, à surveiller',
 'Importée en charge': 'entrée en charge', 'Indisponible': 'indisponible', 'Inscrite': 'inscrite', 'Invité': 'invitation partie, réponse à venir', 'Lu': 'lu',
 'Marquée · dans « Recettes »': 'marquée', 'Non lu': 'pas encore lu', 'Non transmise': 'pas transmise, à reprendre', 'Non valide': 'refusée au contrôle',
 'Nouvel essai à 04/12 06:50 (essai 7 sur': 'nouvel essai prévu', 'Nouvel essai à 07:50 (essai 6 sur': 'nouvel essai prévu', 'Opposition en cours': 'opposition à traiter',
 'Partiellement payée': 'payée en partie', 'Pas encore due': 'échéance pas encore arrivée', 'Payée': 'payée', 'Prix à fixer': 'prix à fixer', 'Prolongée': 'délai prolongé',
 'Proposée pour le Morbihan': 'proposée, à confirmer', 'Prélèvement prévu': 'prélèvement à venir', 'Question du comptable': 'question à laquelle répondre',
 'Rectifiée': 'rectifiée', 'Refusé': 'refusé', 'Refusé : adresse inconnue': 'refusé', 'Remis au serveur du destinataire': 'remis', 'Remplacé': 'remplacé par un autre',
 'Rendu le 02/': 'rendu', 'Retirée': 'retirée', 'Reçu': 'reçu (somme ou objet)', 'Réceptionné': 'travaux reçus', 'Réglé le 02/': 'réglé', 'Résiliée': 'résiliée, finie',
 'Rétracté': 'le client s’est rétracté', 'Réussi': 'réussi', 'Révoqué': 'coupé', 'Sans objet': 'ne s’applique pas', 'Signé': 'signé', 'Signée': 'signée',
 'Sociétés prévenues': 'prévenues, suite à venir', 'Soldé': 'payé en entier, fini', 'Suspendu avec la société': 'arrêté avec la société', 'Suspendue par l’éditeur': 'arrêtée par l’éditeur',
 'TVA à vérifier': 'TVA à vérifier', 'TVA étrangère à régulariser': 'TVA à régulariser', 'Traitée par la société': 'traitée', 'Transformé': 'devenu un autre document',
 'Transformé en facture': 'devenu une facture', 'Transmis': 'transmis', 'Valide': 'valable', 'Validé': 'validé', 'Validé par Paul R.': 'validé', 'Validée par Paul R.': 'validée',
 'Vendu, à régler': 'vendu, à régler au déposant', 'Vérifié par le comptable': 'vérifié', 'À l’échéance': 'payé à l’échéance', 'À marquer': 'à marquer', 'À revoir': 'à revoir',
 'À saisir': 'à saisir', 'À traiter': 'à traiter', 'À transmettre': 'à transmettre', 'À transmettre avant le 10/': 'à transmettre', 'À valider': 'à valider',
 'À vérifier par votre comptable': 'chez le comptable, réponse à venir', 'À émettre': 'à émettre', 'Émis': 'émis',
}
# Mots dont le sens diffère dans une partie : le mot change là.
NOUVEAU = {
 'Déposée': ('« À valider » pour une note de frais déposée par un salarié et pas encore validée (parties 10 et 20) : là, « Déposée » ne dit pas « fait » mais « à valider »', ['10', '20'], 'À valider'),
 'Échue': ('« Expirée » pour une ouverture de l’éditeur arrivée à son terme ou une demande d’assistance pas prise dans les sept jours (partie 25) : là, « Échue » ne dit pas « reste à encaisser » mais « n’est plus valable », comme « Expirée » ; administration-de-l-editeur.md l. 39 dit « sinon échue » dans sa phrase, sans mot d’écran entre guillemets', ['25'], 'Expirée'),
}
# Mots d'état lus seulement sans pastille (contrôle « sans pastille » du lancement U0) : couleur choisie par sa famille.
SANS_PASTILLE = {
 'Attribuée à l’établissement': ('vert', 'rattachée à son établissement : fait, comme « Affectée »', ['9', '20']),
 'En préparation': ('bleu', 'en cours de préparation, comme « En cours »', ['9']),
 'En stock': ('vert', 'en stock, prêt à la vente, comme « Actif »', ['5', '12', '22']),
 'Relance automatique': ('orange', 'nouvel envoi prévu par PILIQI, comme « Nouvel essai à … »', ['9']),
 'Réservé': ('bleu', 'mis de côté pour un client : la vente reste à venir', ['5', '12']),
 'Vendu': ('neutre', 'vendu, fini, rien à faire, comme « Soldé »', ['5', '12', '22']),
}
for mot, (coul, sens, parties) in SANS_PASTILLE.items():
    assert mot not in L, mot
    L[mot] = {coul: {'pages': 0, 'parties': parties, 'ex': []}}
    SENS[mot] = sens
lignes = []
for mot in sorted(L, key=lambda s: s.lower()):
    cs = L[mot]
    parties = sorted({p for v in cs.values() for p in v['parties']}, key=lambda x: (len(x), x))
    if mot in CHOIX:
        coul, raison = CHOIX[mot]
        avant = ', '.join('%s %d' % (k, v['pages']) for k, v in sorted(cs.items(), key=lambda kv: -kv[1]['pages']))
        sens = raison
        note = 'aujourd’hui : ' + avant
    else:
        assert len(cs) == 1, mot
        coul = next(iter(cs))
        sens = SENS[mot]
        note = 'lu sans pastille seulement' if mot in SANS_PASTILLE else ''
    nv = NOUVEAU.get(mot, ('', [], ''))[0]
    lignes.append('| %s | %s | %s | %s | %s | %s |' % (mot, sens, coul, ', '.join(parties), nv or '—', note or '—'))
entete = """# États et couleurs de PILIQI (étude U)

Source des contrôles : `controles/c-etats.py` et `controles/registre.py` lisent ce tableau. Chaque mot d'état a une seule couleur dans tout PILIQI (`ecrans.md` l. 64 : « chaque état a une couleur et un mot »).

Critère : un mot qui veut dire la même chose pour l'utilisateur dans deux parties est le même état, d'une seule couleur ; un mot qui veut dire autre chose dans une partie y change de mot (colonne « Nouveau mot »).

Familles de couleur : vert = fait, en règle ; orange = à faire, à surveiller ; rouge = refus, échec, retard, blocage ; bleu = en cours, parti, attente d'un tiers, à venir ; neutre = brouillon, fini sans suite, ne s'applique pas. Pas de couleur « accent » pour un état.

Question : QM94 (option a = ce tableau, décision de Claude, option recommandée).

Lecture par les contrôles : la première colonne est le mot (clé), la troisième la couleur ; la cinquième, quand elle n'est pas « — », donne le nouveau mot, et les parties où l'ancien mot change sont entre parenthèses (« parties 10 et 20 »).

| Mot | Ce qu'il veut dire | Couleur | Parties où il paraît | Nouveau mot là où le sens diffère | Couleurs lues à l'étude (pages) |
|---|---|---|---|---|---|
"""
open('/tmp/claude-0/s/776445562285/scratchpad/etude-u/etats-et-couleurs.md', 'w').write(entete + '\n'.join(lignes) + '\n')
print(len(lignes), 'mots')
