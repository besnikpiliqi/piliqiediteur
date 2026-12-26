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
        QUESTIONS.append({'id': _q['id'], 'titre': _q['titre'].replace("'", '’'), 'contexte': _q['contexte'].replace("'", '’'),
                          'opts': [{'l': o['l'], 'texte': o['texte'].replace("'", '’')} for o in _q['options']]})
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
QUESTIONS.sort(key=lambda q: int(q['id'].split('-')[1]))
