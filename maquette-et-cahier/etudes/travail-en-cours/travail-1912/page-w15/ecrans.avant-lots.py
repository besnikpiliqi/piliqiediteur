import json as _json
_TRI = '/tmp/claude-0/s/776445562285/scratchpad/tri-code/tri.json'
# Écrans du lot W15 : (clé, chemin sous EC sans suffixe, nouveau ?, titre, phrase), par groupe ; rempli quand les lots sont dessinés.
LOTS = []
H1 = 'Écrans qui manquaient pour le code : @@NNOUV@@ écrans nouveaux, tous acceptés sauf refus'
INTRO = ('Le code ne peut faire un écran que si son image existe. Ces écrans manquaient : ils sont dessinés selon les règles. '
         'Touchez « Je refuse cet écran » seulement si l’un ne vous va pas ; touchez une image pour l’ouvrir en grand.')
# Option a de QW15-6 revue par Claude (les deux entrées du menu restent, comme sur les écrans du cabinet) : texte écrit dans ecrans.md l. 100.
_REMPLACE = {
    'QW15-6': [
        {'l': 'a', 'texte': '« Portefeuille » liste les seuls dossiers où le membre tient lui-même un rôle, avec son rôle et ce que lit la liste '
                            '« Dossiers », sans autre chiffre ; « Dossiers » reste la liste de tous les dossiers qu’il ouvre (tous pour le '
                            'propriétaire) ; les deux entrées restent au menu, comme sur les 437 écrans du cabinet.'},
        {'l': 'b', 'texte': '« Portefeuille » est une page de synthèse à part, à côté de « Dossiers » : honoraires, budgets et échéances par dossier.'}],
    'QW15-5': [
        {'l': 'a', 'texte': '« Justificatifs » liste en lecture, par mois, les dépôts de la société que le compte lit (ceux d’une demande que le compte lit et, '
                            'sous le partage « justificatifs déposés », ceux faits hors d’une demande), avec leur état, nouveau ou utilisé ; un dépôt '
                            'retiré par la société quitte la liste, comme il quitte les listes du comptable ; chaque fichier se télécharge en pièce '
                            'jointe ; leurs gestes se font depuis « Pièces ».'},
        {'l': 'b', 'texte': 'Pas de page : l’entrée quitte le menu ; les dépôts se lisent seulement dans « Pièces » tant qu’ils attendent un geste, et dans « Échanges ».'}],
    'QW15-17': [
        {'l': 'a', 'texte': '28 types, chacun avec son compte officiel du plan comptable : les 23 de l’ancien PILIQI, dont « Véhicule de tourisme '
                            '(achat, location, entretien) » coupé en « Location d’un véhicule de tourisme » et « Entretien d’un véhicule de tourisme », '
                            'parce que l’achat d’une voiture n’est pas une charge mais une immobilisation, déjà gérée par la case « Immobilisation », '
                            'et que location et entretien vont dans deux comptes différents ; plus « Matières premières et fournitures », « Autres '
                            'approvisionnements » et « Indemnités kilométriques », déjà prévus par les règles, et « Impôts et taxes », pour que la taxe '
                            'de séjour au forfait aille dans un compte d’impôt et non dans « Autres ». L’eau garde le mois de sa facture, comme vous '
                            'l’avez décidé (voir QW15-19).'},
        {'l': 'b', 'texte': 'Garder les 23 types tels quels, « Véhicule de tourisme (achat, location, entretien) » compris, et ajouter seulement '
                            'les trois types déjà prévus par les règles. Plus simple, mais l’achat d’une voiture tomberait dans un compte de charges, '
                            'sa location et son entretien dans un seul compte, et la taxe de séjour au forfait dans « Autres » au lieu d’un compte d’impôt.'}],
    'QW15-13': [
        {'l': 'a', 'texte': 'Comme les demandes et les questions : du côté du comptable, tout membre de l’équipe du dossier sauf la consultation, '
                            'ou l’expert-comptable déclaré, clôt un fil ; la société ne clôt pas un fil ; un fil clos se lit sans plus recevoir '
                            'de message, marqué « Fil clos le JJ/MM/AAAA par [nom] », et un nouveau fil reprend le sujet.'},
        {'l': 'b', 'texte': 'Les deux côtés clôturent et rouvrent un fil.'}],
}
QUESTIONS = []
for _t in _json.load(open(_TRI, encoding='utf-8')):
    _q = _t.get('question')
    if not _q:
        continue
    _ctx = _q['contexte'].replace("'", '’')
    if _q['id'] == 'QW15-6':
        _ctx = ('Le menu du cabinet a deux entrées, « Dossiers » et « Portefeuille », sur les 437 écrans de l’espace du cabinet ; '
                'aucun écran ne dessine la page « Portefeuille », et aucune règle ne dit ce qu’elle montre.')
    _opts = _REMPLACE.get(_q['id']) or [{'l': o['l'], 'texte': o['texte'].replace("'", '’')} for o in _q['options']]
    QUESTIONS.append({'id': _q['id'], 'titre': _q['titre'].replace("'", '’'), 'contexte': _ctx, 'opts': _opts})
# QW15-16 et QW15-17 (type d'une charge importée, liste des types de PILIQI) : écrites par l'agent dans types-de-charge/questions.json.
import os as _os
_TC = '/tmp/claude-0/s/776445562285/scratchpad/types-de-charge/questions.json'
if _os.path.exists(_TC):
    for _q in _json.load(open(_TC, encoding='utf-8')):
        _o = [{'l': o['l'], 'texte': o['texte'].replace("'", '’').replace('Recommandée. ', '', 1)} for o in _q['options']]
        QUESTIONS.append({'id': _q['id'], 'titre': _q['titre'].replace("'", '’'), 'contexte': _q['contexte'].replace("'", '’'),
                          'opts': _REMPLACE.get(_q['id']) or _o})
# QW15-19 : l'eau reste dans les biens (décision de l'éditeur du 14/11/2026) ; la question reste ouverte, rien ne s'applique sans réponse.
QUESTIONS.append({
    'id': 'QW15-19',
    'ouverte': True,
    'titre': 'L’eau : mois de TVA de la facture ou du paiement ?',
    'contexte': ('Le 14/11/2026, vous avez rangé l’eau avec les biens : sa TVA se propose au mois de la facture. La loi traite l’eau '
                 'comme l’électricité et le gaz, que PILIQI propose déjà au mois du paiement : leur TVA devient récupérable à la fin de '
                 'la période facturée ou au paiement d’une mensualité, jamais avant (BOI-TVA-BASE-20-40, § 40 à 80). Une facture de '
                 'mensualité de l’eau, payée le mois suivant, ferait donc récupérer sa TVA un mois trop tôt. Votre décision reste '
                 'appliquée tant que vous ne répondez pas.'),
    'opts': [
        {'l': 'a', 'texte': 'L’eau suit l’électricité et le gaz : sa TVA se propose au mois du paiement, s’il est saisi, sinon au mois de la '
                            'facture, « à confirmer au paiement » ; le comptable corrige toujours.'},
        {'l': 'b', 'texte': 'Garder ma décision du 14/11/2026 : l’eau propose le mois de sa facture.'}],
})
# QW15-18 (T40) : les idées de la page d'aide ouverte par « En savoir plus » des bulles de la date de réception d'un paiement.
QUESTIONS.append({
    'id': 'QW15-18',
    'titre': 'Page d’aide « Enregistrer un paiement reçu »',
    'contexte': ('La bulle de la date de réception d’un paiement finit par « En savoir plus », qui ouvre la page d’aide du geste ; '
                 'cette page n’existe pas encore. Une page d’aide se fait comme toute page du site public : d’abord ses idées, '
                 'en points numérotés, puis son image (ecrans.md l. 43). Voici les idées, tirées des seules règles :'),
    'points': [
        'Titre « Enregistrer un paiement reçu », rangé sous « Aide · Ventes » ; chapeau : un paiement note l’argent reçu d’un client '
        'et le répartit sur une ou plusieurs de ses factures, le montant reçu égal au total réparti ; PILIQI ne fait aucune opération de banque.',
        'Les modes : espèces, carte bancaire, chèque, virement, prélèvement, titres-restaurant, chèques-vacances ; plusieurs modes '
        'd’un seul geste, chaque part étant un paiement ; le paiement en ligne s’enregistre de lui-même, jamais à la main.',
        'La date de réception, mode par mode, dans un encadré : chèque, le jour où il est remis ou arrive par la poste ; carte, le jour '
        'de l’opération ; virement, le jour où il arrive sur le compte ; espèces, titre-restaurant et chèque-vacances, le jour de leur remise. '
        'Elle n’est jamais après le jour de la saisie, ni avant la date du document qu’il règle, sauf un acompte reçu avant tout document ; à la caisse, c’est toujours le jour même.',
        'Pourquoi elle compte : elle fixe le mois de la TVA des prestations de services ; un virement reçu le 31/01 et saisi le 02/02 compte '
        'en janvier ; si ce mois est déjà déclaré, il va dans la déclaration en cours.',
        'Espèces : au-delà de 1 000 € TTC, une vente ne se paie pas en espèces, même en partie (10 000 € pour un particulier sans domicile '
        'fiscal en France, justificatif vu) ; les espèces restent toujours acceptées.',
        'Titres-restaurant, « Bon à savoir » : PILIQI avertit sans bloquer au-delà du plafond journalier, et le dimanche ou un jour férié ; '
        'les produits qu’ils paient, datés (jusqu’au 31/12/2026, tout produit alimentaire ; à partir du 01/01/2027, repas, préparations '
        'directement consommables, fruits et légumes) ; PILIQI ne contrôle pas les produits, vous en répondez ; un établissement qui ne les '
        'accepte pas retire le mode dans les réglages de sa caisse.',
        'Une erreur : un paiement ne se supprime pas ; il se corrige par une contre-passation, avec son motif et la date du rejet '
        '(chèque impayé, par exemple).',
        'Fin de page comme « Émettre les factures répétées » : « Une question ? Écrivez à l’éditeur », « Toute l’aide », « Texte à jour au … » ; '
        'ni droits ni rôles ; à 390 px, une colonne.'],
    'opts': [
        {'l': 'a', 'texte': 'Ces idées, puis la page dessinée dans l’aspect d’« Émettre les factures répétées » au prochain lot de dessin ; '
                            'rien ne se dessine en W15.'},
        {'l': 'b', 'texte': 'Pas de page d’aide pour ce geste : « En savoir plus » quitte cette bulle.'}],
})
# QW15-20 : registre des achats en franchise en base (emails-audit-fichiers.md l. 65), écrit dans les règles (dbdf91ad).
QUESTIONS.append({
    'id': 'QW15-20',
    'titre': 'Le registre des achats d’un micro-entrepreneur en franchise de TVA',
    'contexte': ('PILIQI tient le registre des achats d’un micro-entrepreneur avec ses factures d’achat et ses seules charges '
                 'd’achat de marchandises, de denrées ou de fournitures. En franchise de TVA, la loi lui demande le détail de tous '
                 'ses achats, biens et services (CGI, art. 286, II, 1 ; BOI-TVA-DECLA-40-10-20, § 290).'),
    'opts': [
        {'l': 'a', 'texte': 'En franchise de TVA, le registre reprend aussi toutes les autres charges validées et leurs avoirs (loyer, '
                            'téléphone, honoraires…), avec les mêmes colonnes ; hors franchise, il ne change pas.'},
        {'l': 'b', 'texte': 'Le registre garde les seules factures d’achat et charges d’achat, même en franchise.'}],
})
QUESTIONS.sort(key=lambda q: int(q['id'].split('-')[1]))
