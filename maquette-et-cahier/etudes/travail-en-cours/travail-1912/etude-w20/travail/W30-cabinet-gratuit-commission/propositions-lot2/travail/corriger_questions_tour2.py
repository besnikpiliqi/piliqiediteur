"""Tour 2 : met à jour questions-lot2.md depuis sa copie d'avant (avant-correction-tour2/questions-lot2.md).

Usage : python3 -I corriger_questions_tour2.py
Chaque remplacement est exact et unique : T2-5 (QW30-12, option a) et T2-7 (QW30-11, moment de la caducité).
"""

import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(ICI)
t = open(os.path.join(D, 'avant-correction-tour2', 'questions-lot2.md'), encoding='utf-8').read()


def rempl(ancien, nouveau):
    global t
    n = t.count(ancien)
    if n != 1:
        sys.exit(f'« {ancien[:80]} » trouvé {n} fois')
    t = t.replace(ancien, nouveau)


# T2-7 : QW30-11, la caducité vient à la création de la société qui prend le SIREN
rempl("Avant d'accepter l'invitation, l'entreprise s'inscrit elle-même par la page publique, puis sa société est "
      "validée. Vos règles disent que seul l'envoi d'une invitation par « Inviter un client » apprend au cabinet que le "
      "SIREN est inscrit, et les règles d'aujourd'hui rendent caduques, à ce moment, les invitations ouvertes des "
      "cabinets pour ce SIREN.",
      "Avant d'accepter l'invitation, l'entreprise s'inscrit elle-même par la page publique : sa société prend le SIREN "
      "dès sa création, avant sa validation. Vos règles disent que seul l'envoi d'une invitation par « Inviter un "
      "client » apprend au cabinet que le SIREN est inscrit, et les règles d'aujourd'hui rendent caduques les "
      "invitations ouvertes des cabinets pour un SIREN désormais inscrit.")
rempl("L'invitation devient caduque à la validation de la société, et le cabinet la voit « Close », sans la raison.",
      "L'invitation devient caduque à la création de la société qui prend le SIREN, avant sa validation, et le cabinet "
      "la voit « Close », sans la raison.")
rempl("L'invitation devient d'elle-même une demande de rattachement, à la validation de la société, sans les "
      "établissements choisis par le cabinet.",
      "L'invitation devient d'elle-même une demande de rattachement, adressée à la société qui a pris le SIREN, sans "
      "les établissements choisis par le cabinet.")

# T2-5 : QW30-12, option a décrit les messages tels que les règles les écrivent
rempl("Le message de fin du lien et celui du départ ne promettent que ce qui a été remis, et disent que le cabinet "
      "transmet le reste hors de PILIQI.",
      "La confirmation de la fin du lien dit seulement ce que chacun garde, dont les livrables déjà remis, sans rien "
      "promettre d'autre ; seul le message du départ dit aussi que le cabinet transmet hors de PILIQI ce qu'il n'a pas "
      "encore remis.")

# T2-5 : l'autre voie, qui touche le droit du cabinet de retenir ses travaux, devient l'option c
rempl("Le client garde tout dans PILIQI, mais le cabinet écrirait chez une société qui n'est plus son client, ce qui "
      "change votre décision et demande une écriture nouvelle hors de son cabinet, avec ses tests d'isolation.",
      "Le client garde tout dans PILIQI, mais le cabinet écrirait chez une société qui n'est plus son client, ce qui "
      "change votre décision et demande une écriture nouvelle hors de son cabinet, avec ses tests d'isolation.\n"
      "- **c)** La confirmation de la fin du lien dit aussi que le cabinet transmet hors de PILIQI ce qu'il n'a pas "
      "encore remis. Le client sait à qui s'adresser, mais PILIQI promettrait, au nom du cabinet, une remise que le "
      "décret n° 2012-432, art. 168, lui permet de retenir faute de paiement de ses honoraires, après en avoir "
      "informé le président du conseil régional de l'ordre : elle n'est donc pas écrite en attendant votre réponse.")

# T2-1 : QW30-7 s'accorde avec le montant recalculé à la réactivation
rempl("Ce qui reste au jour du départ se règle hors de PILIQI, sans note dans PILIQI ;",
      "Ce qui reste au jour du départ se règle hors de PILIQI, sans note dans PILIQI, tant que sa société est en "
      "lecture seule ;")

open(os.path.join(D, 'questions-lot2.md'), 'w', encoding='utf-8').write(t)
print(f'questions-lot2.md écrit ({len(t)} caractères)')
