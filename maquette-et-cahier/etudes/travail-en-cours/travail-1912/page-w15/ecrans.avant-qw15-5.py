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
QUESTIONS.sort(key=lambda q: int(q['id'].split('-')[1]))
