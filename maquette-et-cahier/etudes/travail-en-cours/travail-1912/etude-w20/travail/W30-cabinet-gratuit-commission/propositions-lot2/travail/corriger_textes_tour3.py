"""Tour 3 : met à jour textes_proposition.py depuis sa copie d'avant (avant-correction-tour3/textes_proposition.py).

Usage : python3 -I corriger_textes_tour3.py
Chaque remplacement est exact et unique. La section des corrections du tour 3 est dans textes_tour3.py.
"""

import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(ICI)
t = open(os.path.join(D, 'avant-correction-tour3', 'textes_proposition.py'), encoding='utf-8').read()

FICHE = "la fiche du cabinet choisi dans la page où une société désigne elle-même un cabinet"


def rempl(ancien, nouveau):
    global t
    n = t.count(ancien)
    if n != 1:
        sys.exit(f'« {ancien[:80]} » trouvé {n} fois')
    t = t.replace(ancien, nouveau)


# --- À signaler à l'éditeur (T3-3)
rempl("et seul le message du départ dit que le reste se transmet hors de PILIQI.",
      "et seul le message du départ dit que le reste se règle avec le cabinet hors de PILIQI, sans rien promettre en son "
      "nom.")

# --- Écrans (T3-6)
rempl("la date du départ sur la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute « Votre "
      "comptable » et celle où le cabinet accepte une demande.",
      "la date du départ sur la page de l'invitation, la page de rattachement, la fenêtre où une société ajoute « Votre "
      "comptable », " + FICHE + " et la fenêtre où le cabinet accepte une demande.")

# --- Tables et base (T3-1, T3-2)
rempl("changée par incrément dans la transaction de chaque geste qui la change (fermeture et réouverture d'un "
      "établissement comprises), recalculée à la levée d'une suspension et à la réactivation du cabinet, mise à zéro au "
      "départ et à la révocation,",
      "posée par la fin du lien, quelle qu'en soit la cause, au montant relu dans les documents, sans l'y ajouter, "
      "changée par incrément par les autres gestes (fermeture et réouverture d'un établissement comprises), recalculée "
      "à la levée d'une suspension et à la réactivation du cabinet, jamais mise à zéro au départ ni à la révocation,")
rempl("; le montant à régler des autres dossiers se met à zéro, un dossier par transaction.",
      ", et tient le montant à régler de son dossier, sans toucher aux autres dossiers.")

# --- Verrous d'un dossier (T3-5, T3-7)
rempl("`verrouiller_lien_actif` appelée avant le verrou du dossier ;",
      "le dossier avant toute ligne des documents (acompte, facture, crédit) et avant la série de numérotation ; "
      "`verrouiller_lien_actif` appelée avant le verrou du dossier ; un envoi du cabinet lié verrouille d'abord en "
      "partage la ligne de la société cliente dans `societes`, puis relit sous verrou le cabinet et le lien, la ligne "
      "de la société dans `place_documents` restant la dernière ;")

# --- Tests (T3-1, T3-2, T3-4, T3-5, T3-6, T3-7)
rempl("depuis un ancien établissement de facturation compris, et sans la politique de la société du cabinet, qui "
      "refuse.",
      "depuis un ancien établissement de facturation compris, et sans la politique de la société du cabinet, qui "
      "refuse ; seconde fin du lien après une reliaison, la part rendue notée comptée une seule fois, sans écart à la "
      "nuit ; fermeture d'un établissement d'un cabinet parti ou révoqué, une provision y restant, permise et sans "
      "erreur, puis réactivation du cabinet parti sans écart.")
rempl("chaque lecture de la fin du lien et du départ sur son index.",
      "chaque lecture de la fin du lien et du départ sur son index ; les lectures qui tiennent le montant à régler (fin "
      "du lien, reliaison, levée de la suspension, réactivation, contrôle de chaque nuit) depuis le contexte de la "
      "société du cabinet, établissement par établissement.")
rempl("fermeture d'un établissement et avoir ;",
      "note de la répartition et avoir d'acompte du même acompte ; fin du lien et envoi d'un document du cabinet chez "
      "son client, sans interblocage ; réactivation d'un cabinet parti pendant la tâche du départ, sans écart ; "
      "fermeture d'un établissement et avoir ;")
rempl("la date d'un départ confirmé sur la page de l'invitation, la page de rattachement, la fenêtre « Votre comptable » "
      "et celle où le cabinet accepte une demande,",
      "la date d'un départ confirmé sur la page de l'invitation, la page de rattachement, la fenêtre « Votre "
      "comptable », " + FICHE + " et la fenêtre où le cabinet accepte une demande,")

open(os.path.join(ICI, 'textes_proposition.py'), 'w', encoding='utf-8').write(t)
print('textes_proposition.py écrit')
