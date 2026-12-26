"""Tour 2 : met à jour textes_proposition.py depuis sa copie d'avant (avant-correction-tour2/textes_proposition.py).

Usage : python3 -I corriger_textes_tour2.py
Chaque remplacement est exact et unique. La section des corrections du tour 2 est dans textes_tour2.py.
"""

import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(ICI)
t = open(os.path.join(D, 'avant-correction-tour2', 'textes_proposition.py'), encoding='utf-8').read()


def rempl(ancien, nouveau):
    global t
    n = t.count(ancien)
    if n != 1:
        sys.exit(f'« {ancien[:80]} » trouvé {n} fois')
    t = t.replace(ancien, nouveau)


# --- À signaler à l'éditeur
rempl("ensuite sa société est en lecture seule et le reste se règle hors de PILIQI.",
      "ensuite, tant que sa société est en lecture seule, le reste se règle hors de PILIQI.")
rempl("Chaque client est prévenu dès la confirmation, avec la date d'effet ;",
      "Chaque client est prévenu dès la confirmation, avec la date d'effet, et un client lié après la confirmation "
      "l'est à la naissance du lien ;")
rempl("Elle devient caduque, « Close » sans la raison, comme le disent déjà les règles.",
      "Elle devient caduque dès la création de la société qui prend le SIREN, avant sa validation, « Close » sans la "
      "raison, comme le disent déjà les règles.")
rempl("le message du départ ne promet que ce qui est remis.",
      "la confirmation de la fin du lien ne promet que ce qui est remis, et seul le message du départ dit que le reste "
      "se transmet hors de PILIQI.")

# --- Écrans
rempl("à l'annulation et au jour d'effet (« Votre cabinet [dénomination] a quitté PILIQI… »).",
      "à l'annulation et au jour d'effet (« Votre cabinet [dénomination] a quitté PILIQI… »), et à la naissance d'un "
      "lien après la confirmation ; la date du départ sur la page de l'invitation, la page de rattachement, la "
      "fenêtre où une société ajoute « Votre comptable » et celle où le cabinet accepte une demande.")

# --- Tables et base
rempl("colonne du montant à régler depuis la fin du lien, en centimes, positive ou nulle, nulle tant que le dossier "
      "est lié, changée par incrément dans la transaction de chaque geste qui la change, la fin du lien, la reliaison "
      "et chaque geste sur une fiche du dossier verrouillant la ligne du dossier en écriture avant d'en lire l'état, "
      "contrôlée chaque nuit pour un dossier au lien terminé d'un cabinet qui n'est pas en lecture seule,",
      "colonne du montant à régler depuis la fin du lien, en centimes, positive ou nulle, limitée pour un dossier lié "
      "à ses parts rendues notées qui attendent leur avoir d'acompte, comptée dans les seuls établissements qui ne "
      "sont pas fermés, changée par incrément dans la transaction de chaque geste qui la change (fermeture et "
      "réouverture d'un établissement comprises), recalculée à la levée d'une suspension et à la réactivation du "
      "cabinet, mise à zéro au départ et à la révocation, chaque geste verrouillant le dossier en écriture avant d'en "
      "lire l'état, contrôlée chaque nuit sauf tant que la société du cabinet est en lecture seule,")
rempl("- **Verrous du départ** : la naissance d'un lien verrouille en partage la société du cabinet, après la société "
      "cliente ; « Quitter PILIQI », son annulation et la tâche du départ la verrouillent en écriture ; chaque lien "
      "finit dans sa propre transaction.",
      "- **Verrous du départ** : la naissance d'un lien verrouille en partage la société du cabinet, après la société "
      "cliente, et relit la date d'un départ confirmé ; « Quitter PILIQI », son annulation et la tâche du départ la "
      "verrouillent en écriture ; chaque lien finit dans sa propre transaction, qui verrouille la société cliente, le "
      "lien puis le dossier ; le montant à régler des autres dossiers se met à zéro, un dossier par transaction.\n"
      "- **Verrous d'un dossier** : ordre société cliente, société du cabinet, lien, dossier, plusieurs dossiers par "
      "`id` croissant ; `verrouiller_lien_actif` appelée avant le verrou du dossier ; le dossier, table de niveau "
      "Cabinet, verrouillé et écrit par la politique de la société du cabinet, dans le contexte de chacun de ses "
      "établissements, quel que soit son établissement de facturation ; aucune ligne rendue vaut refus.")

# --- Tests
rempl("un SIREN qui s'inscrit avant d'accepter : invitation caduque, « Close » sans la raison,",
      "un SIREN qui s'inscrit avant d'accepter : invitation caduque dès la création de la société, avant sa "
      "validation, « Close » sans la raison,")
rempl("fermé pour ce qui reste dans un établissement fermé ;",
      "sans ce qui reste dans un établissement fermé, qui y revient à sa réouverture ;")
rempl("reliaison qui remet le montant à zéro ; contrôle de nuit du montant à régler.",
      "reliaison qui ramène le montant à la part rendue déjà notée, jusqu'à son avoir d'acompte ; contrôle de nuit du "
      "montant à régler, sans écart après la suspension de la société du cabinet puis sa levée, un départ ou une "
      "révocation avec un dossier au lien déjà terminé, la fermeture puis la réouverture d'un établissement, sa "
      "fermeture pendant sa suspension par l'éditeur, et la réactivation d'un cabinet parti ; verrou du dossier par "
      "un compte sans rôle dans le dossier, depuis un ancien établissement de facturation compris, et sans la "
      "politique de la société du cabinet, qui refuse.")
rempl("chaque client prévenu à la confirmation, à l'annulation et au jour d'effet ;",
      "chaque client prévenu à la confirmation, à l'annulation et au jour d'effet ; un client lié après la "
      "confirmation, par chaque chemin, prévenu à la naissance du lien, la date du départ sur les pages où un lien se "
      "décide, aucune invitation fermée à la confirmation ;")
rempl("départ et naissance d'un lien ;",
      "départ et naissance d'un lien ; confirmation du départ et acceptation d'une invitation ; fin du lien et "
      "facture qui impute une provision, sans interblocage ; fermeture d'un établissement et avoir ;")
rempl("« Quitter PILIQI » et « Effacer maintenant » d'un cabinet parti.",
      "« Quitter PILIQI », la date d'un départ confirmé sur la page de l'invitation, la page de rattachement, la "
      "fenêtre « Votre comptable » et celle où le cabinet accepte une demande, et « Effacer maintenant » d'un "
      "cabinet parti.")

open(os.path.join(ICI, 'textes_proposition.py'), 'w', encoding='utf-8').write(t)
print(f'textes_proposition.py écrit ({len(t)} caractères)')
