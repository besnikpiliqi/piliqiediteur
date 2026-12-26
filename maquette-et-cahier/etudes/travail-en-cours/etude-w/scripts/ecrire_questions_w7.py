"""Écrit etude-w/questions-w7.txt (questions QM210 à QM222 des lots W7 et W8) depuis etude-w/plan.json et scripts/w7_questions.py.

Usage : python3 -I ecrire_questions_w7.py
Chaque question : son contexte, l'option a (décision de Claude, option recommandée, que le plan applique), les autres options, et
« Dans le plan » : ses pages et les identifiants Z des changements qui la portent.
"""
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import w7_questions as Q  # noqa: E402

R = '/tmp/claude-0/s/776445562285/scratchpad/'
PLAN = json.load(open(R + 'etude-w/plan.json', encoding='utf-8'))
SORTIE = R + 'etude-w/questions-w7.txt'

CONTEXTE = {
    'QM210': 'La règle met la connexion, la coupure et la reconnexion de tout compte Stripe dans « Intégrations » de l’espace de la '
             'société, par le propriétaire seul (integrations-et-paiement-en-ligne.md, « Le compte Stripe (décision »), et ne laisse '
             'à un écran d’un établissement que l’état du compte (« Le paiement s\'enregistre dans l\'établissement de la facture » ; '
             'ecrans.md, « “Paiement en ligne” du panneau d\'un établissement »). Les pages N23.1 et les fenêtres N23.6 montrent ces '
             'gestes sur la page « Paiement en ligne » de l’établissement.',
    'QM211': 'Les onglets « Notifications » et « Versements » de N23.1 montrent les notifications de Stripe et les versements du '
             'compte, que la règle ne laisse pas lire à un écran d’un établissement (integrations-et-paiement-en-ligne.md, « Le '
             'paiement s\'enregistre dans l\'établissement de la facture »).',
    'QM212': 'N23.1-compte-poste-reconnu montre le refus de brancher depuis un poste reconnu, et N23.1-compte-societe-suspendue la page '
             'pendant la suspension ; le geste refusé n’est plus sur la page de l’établissement (QM210).',
    'QM213': 'etude-u/etats-et-couleurs.md n’a aucune ligne pour les états du compte Stripe ; aujourd’hui « Branché » est vert, « À '
             'reconnecter » orange, « En attente de vérification » bleu, « En erreur » rouge, « Coupé », « Coupé d’office » et « Non '
             'branché » neutres. Familles du tableau : orange = à faire, à surveiller ; bleu = attente d’un tiers.',
    'QM214': 'Quinze pages d’autres parties (abonnement, suspension, actes de l’éditeur) montrent la liste « À faire » de l’espace de la '
             'société avec l’entrée « Compte de paiement en ligne de Mobile Express · Vincennes : les notifications n’arrivent plus '
             'depuis le 01/12. », que la règle ne connaît plus : une panne des notifications est un incident de l’éditeur, jamais un '
             'état du compte (integrations-et-paiement-en-ligne.md, « États, chacun lu chez Stripe »). Ces pages ne sont dans aucun '
             'lot en cours.',
    'QM215': 'Les journaux d’audit de la société (pages à part E23.11, E24.11, E26.6) ont les entrées « Secret des notifications changé » '
             'et « Compte de paiement en ligne branché » ; la règle n’a plus de secret à changer, et inscrit au journal la connexion, '
             'la confirmation et l’abandon (integrations-et-paiement-en-ligne.md, « Connexion, confirmation, abandon, coupure »).',
    'QM216': 'La règle lit chez Stripe le nom légal, jamais le SIREN, et avertit en rouge sans bloquer quand le nom ne ressemble pas à la '
             'dénomination (integrations-et-paiement-en-ligne.md, « À la connexion, PILIQI lit chez Stripe le nom légal ») ; '
             'N23.6-fenetre-brancher-titulaire-refuse refuse un titulaire au SIREN différent.',
    'QM217': 'Les écrans du régime micro demandent une entreprise individuelle au micro qui en sort, et un BNC à la déclaration '
             'contrôlée dans un exercice « Tenue dans PILIQI », donc dans la Complète (comptabilite.md, « Régime réel, déclaration '
             'contrôlée (BNC) »). EI Atelier Lemoine est déjà dans les données fixes (C11.6, N11.13), dans l’Essentielle.',
    'QM218': 'La page à part E3.1-parametres-fiscaux-micro-entrepreneur montre SAS Lebrun Mobile avec la case « Micro-entrepreneur ». '
             'Le réglage « Régime d’imposition des bénéfices » n’existe que pour une entreprise individuelle à l’impôt sur le revenu '
             '(societe-et-etablissements.md, « Régime d\'imposition des bénéfices »).',
    'QM219': 'La règle met l’alerte du plafond dans l’« À faire » de l’espace de la société (comptabilite.md, « Régime micro, alertes ») '
             'et ne dit rien de la cloche.',
    'QM220': 'Le livre des recettes distingue les ventes de marchandises et les prestations de services quand l’entreprise fait les deux '
             '(emails-audit-fichiers.md, « Le livre des recettes distingue »). N11.13 montre la période du 01/11 au 30/11/2027.',
    'QM221': 'Écrans que la règle décrit, mais que W7 et W8 ne dessinent pas.',
    'QM222': 'verif/porte-lot-w.py n’a pas de façon « galerie » ; etude-abonnements/verif/porte-lot-ab.py l’a (lot AB4, '
             'images-module-24/index.html).',
}


def main():
    out = ['# Questions des lots W7 et W8 de l’étude W (19/12/2026) : Stripe Connect et régime micro', '',
           'Décisions de l’éditeur du 19/12/2026 : S257 et S258 (chaque société connecte son propre compte Stripe par Stripe Connect, '
           'sans clé collée) ; S067 (au régime micro, PILIQI ne tient que les livres du micro ; après le micro, il suit le régime '
           'réel). Chaque option a est la décision de Claude, option recommandée : le plan l’applique tout de suite. Une question de '
           'droit se tranche par la règle écrite.', '']
    for num, q in Q.QUESTIONS.items():
        pq = PLAN['questions'][num]
        out += ['### %s · %s' % (num, q['titre']), '', CONTEXTE[num], '',
                '- **a (décision de Claude, option recommandée)** : %s.' % q['option_a']]
        for autre in q['autres']:
            lettre, texte = autre.split(' : ', 1)
            out.append('- **%s** : %s.' % (lettre, texte))
        z = (' ; changements ' + ', '.join(pq['changements'])) if pq['changements'] else ' ; aucun changement du plan'
        out += ['', 'Dans le plan : %s%s.' % (q['pages'], z), '']
    with open(SORTIE, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out))
    print('écrit : %s (%d questions)' % (SORTIE, len(Q.QUESTIONS)))


main()
