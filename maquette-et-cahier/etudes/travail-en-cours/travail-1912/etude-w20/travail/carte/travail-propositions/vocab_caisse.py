"""Mots de la caisse de l'établissement, communs à construire.py et rediger_md.py."""

# Mots de la caisse : ceux des règles écrites au commit fd76b5d0 (« Caisse de l'établissement », ajoutée et retirée).
VOCAB = [
    ("« Caisse et clôtures », « Sans caisse active, l'établissement garde »", "« Caisse et clôtures », « Caisse de l'établissement »"),
    ("« Caisse en option »", "« Caisse de l'établissement »"),
    ("### Caisse en option", "### Caisse de l'établissement"),
    ("l'option « Des caisses »", "l'option « Caisse de l'établissement »"),
    ("« Des caisses »", "« Caisse de l'établissement »"),
    ("plus la caisse au comptoir (décision de l'éditeur, W27)", "plus la caisse de l'établissement (décision de l'éditeur)"),
    ("un établissement avec caisse au comptoir et un établissement sans caisse", "un établissement qui a sa caisse et un établissement sans caisse"),
    ("avec ou sans caisse au comptoir active", "avec ou sans caisse de l'établissement"),
    ("activation, désactivation d'une caisse au comptoir ou annulation de sa désactivation", "ajout ou retrait de la caisse d'un établissement ou annulation de son retrait"),
    ("une caisse au comptoir désactivée", "une caisse d'établissement retirée"),
    ("une caisse activée qui ne dépasse pas", "une caisse ajoutée qui ne dépasse pas"),
    ("désactive une caisse au comptoir", "retire la caisse d'un établissement"),
    ("si le propriétaire l'active (« Caisse au comptoir : 20 € HT par mois, si vous l'activez »)", "si le propriétaire l'ajoute (« Caisse de l'établissement : 20 € HT par mois, si vous l'ajoutez »)"),
    ("dont la caisse est active", "qui a sa caisse"),
    ("et ceux de la caisse au comptoir là où elle est active", "et ceux de la caisse de l'établissement là où il l'a"),
    ("l'activation de leur caisse", "l'ajout et le retrait de leur caisse"),
    ("aucune caisse au comptoir ne s'active avant la validation", "aucune caisse d'établissement ne s'ajoute avant la validation"),
    ("l'état de la caisse au comptoir de chaque établissement de sa portée (active ou non, depuis quand, désactivation à venir)", "l'état de la caisse de chaque établissement de sa portée (ajoutée ou non, depuis quand, retrait à venir)"),
    ("quand la caisse a été désactivée depuis le ticket", "quand la caisse a été retirée depuis le ticket"),
    ("ou, la caisse désactivée, sur une facture", "ou, la caisse retirée, sur une facture"),
    ("fermer un établissement ou désactiver sa caisse reste permis", "fermer un établissement ou retirer sa caisse reste permis"),
    ("activation de sa caisse, « Je vends", "ajout de sa caisse, « Je vends"),
    ("« Caisse » là où elle est active", "« Caisse » là où l'établissement a sa caisse"),
    ("- Caisse, là où elle est active :", "- Caisse, là où l'établissement a sa caisse :"),
    ("la caisse au comptoir de chaque établissement", "la caisse de chaque établissement"),
    ("sa caisse au comptoir", "sa caisse"),
    ("leur caisse au comptoir", "leur caisse"),
    ("caisses au comptoir actives", "caisses des établissements"),
    ("caisse au comptoir active", "caisse de l'établissement"),
    ("caisses au comptoir", "caisses des établissements"),
    ("caisse au comptoir", "caisse de l'établissement"),
    ("ni caisse active ni", "ni caisse ni"),
    ("caisse active ou non", "caisse ou non"),
    ("là où la caisse de l'établissement est active", "là où l'établissement a sa caisse"),
    ("là où la caisse est active", "là où l'établissement a sa caisse"),
    ("Chacun garde sa caisse quand elle est active,", "Chacun garde sa caisse s'il en a une,"),
    ("un jour compte de même quand elle a été active à un moment de ce jour", "un jour compte de même quand l'établissement l'a eue à un moment de ce jour"),
    ("les périodes actives de leur caisse", "les périodes de leur caisse"),
    ("sans caisse active", "sans caisse"),
    ("Sans caisse active", "Sans caisse"),
    ("caisses actives", "caisses"),
]
VOCAB_INTERDIT = ("caisse est active", "caisse de l'établissement est active", "périodes actives de leur caisse", "n'est pas activée", "Des caisses", "caisse au comptoir", "caisses au comptoir", "caisse active", "caisses active", "Caisse en option", "Sans caisse active")

def vocab(t):
    for a, b in VOCAB:
        t = t.replace(a, b)
    return t
