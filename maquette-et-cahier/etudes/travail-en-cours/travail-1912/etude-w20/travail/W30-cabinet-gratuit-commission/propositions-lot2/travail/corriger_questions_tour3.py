"""Tour 3 : met à jour questions-lot2.md depuis sa copie d'avant (avant-correction-tour3/questions-lot2.md).

Usage : python3 -I corriger_questions_tour3.py
Chaque remplacement est exact et unique : T3-3 (QW30-12, options a et c).
"""

import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(ICI)
t = open(os.path.join(D, 'avant-correction-tour3', 'questions-lot2.md'), encoding='utf-8').read()


def rempl(ancien, nouveau):
    global t
    n = t.count(ancien)
    if n != 1:
        sys.exit(f'« {ancien[:80]} » trouvé {n} fois')
    t = t.replace(ancien, nouveau)


# T3-3 : QW30-12, option a, le message du départ ne promet rien au nom du cabinet
rempl("sans rien promettre d'autre ; seul le message du départ dit aussi que le cabinet transmet hors de PILIQI ce qu'il "
      "n'a pas encore remis.",
      "sans rien promettre d'autre ; le message du départ dit seulement, en plus, que ce que le cabinet n'a pas encore "
      "remis se règle avec lui hors de PILIQI, sans rien promettre en son nom.")

# T3-3 : QW30-12, option c, ce que dit l'art. 168
rempl("une remise que le décret n° 2012-432, art. 168, lui permet de retenir faute de paiement de ses honoraires, après "
      "en avoir informé le président du conseil régional de l'ordre :",
      "une remise que le cabinet peut retenir faute de paiement de ses honoraires, le décret n° 2012-432, art. 168, lui "
      "demandant d'en informer d'abord le président du conseil régional de l'ordre :")

open(os.path.join(D, 'questions-lot2.md'), 'w', encoding='utf-8').write(t)
print('questions-lot2.md écrit')
