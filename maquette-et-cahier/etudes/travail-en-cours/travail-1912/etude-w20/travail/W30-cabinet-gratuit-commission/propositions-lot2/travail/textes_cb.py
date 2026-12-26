"""Textes exacts des points cb de cabinets.md (lot 2), partagés par generer_plan.py et les essais."""
M = ' (décision de Claude, option recommandée)'
ME = " (décision de l'éditeur, précisée par Claude, option recommandée)"
# (numéro de ligne, ancien passage, nouveau passage) ; None pour l'ancien passage = toute la ligne.
CB = {
    17: (None, "- Le cabinet hors des établissements de son client : voir `cabinet-hors-des-etablissements.md` ; seulement ses clients liés, invitation d'un client, fin d'un lien et départ d'un cabinet : voir `cabinets-suite.md`."),
    24: ('y facture ses honoraires comme', 'y facture ses honoraires à ses seuls clients liés comme'),
    26: (None, "    - La fiche client de son établissement ne naît que du dossier d'un client lié (décision de l'éditeur), avec l'identité du client (dénomination, SIREN, adresse) lue dans son identité légale ; « Nouveau client » n'y propose que « Depuis un dossier », sans saisie à la main ni import (voir `cabinets-suite.md`) (décision de Claude, option recommandée, QW30-10)."),
    31: ("Un cabinet validé crée et travaille ses dossiers non liés avant sa vérification",
         "Un cabinet validé n'a, avant sa première vérification, ni dossier ni client lié"),
    34: ("sa suspension ou sa résiliation suspend seulement l'accès.",
         "sa suspension suspend seulement l'accès ; son départ met fin à tous ses liens (voir `cabinets-suite.md`)" + M + "."),
    35: ("(ci-dessus, « Un cabinet validé crée et travaille »)", "(ci-dessus, « Un cabinet validé »)"),
    39: ("ses dossiers, liés ou non,", "ses dossiers, liés ou au lien terminé,"),
    43: ("et met fin à un lien.",
         "et met fin à un lien, que le signataire finit aussi par le refus de la mission (voir `cabinets-suite.md`)" + M + "."),
    44: ("Il invite depuis le dossier du client, uniquement par son SIREN et l'adresse e-mail à laquelle part le lien, en redonnant",
         "Il invite par « Inviter un client », uniquement par son SIREN, l'adresse e-mail à laquelle part le lien et l'établissement de facturation de son futur dossier" + ME + ", en redonnant"),
    51: ("L'e-mail et le téléphone que le cabinet a saisis dans son dossier ne remplissent que ce que ces registres ne donnent pas ; la personne les voit à l'activation, et le propriétaire les corrige ensuite dans sa société, où il complète ce qui manque encore.",
         "L'adresse de l'invitation ne remplit que l'adresse e-mail ; la personne la voit à l'activation, et le propriétaire la corrige ensuite dans sa société, où il complète ce qui manque encore" + ME + "."),
    71: ("se relance comme toute facture, dans l'établissement du cabinet ;",
         "se relance comme toute facture, dans l'établissement du cabinet, même après la fin du lien" + M + " ;"),
    101: ('Il garde : clients,', 'Il garde : clients liés,'),
}


def appliquer(lignes):
    """Rend {numéro: (avant, après)} ; échoue si un passage n'est pas trouvé une seule fois."""
    sortie = {}
    for n, (ancien, nouveau) in CB.items():
        avant = lignes[n - 1]
        if ancien is None:
            apres = nouveau
        else:
            assert avant.count(ancien) == 1, (n, ancien)
            apres = avant.replace(ancien, nouveau)
        sortie[n] = (avant, apres)
    return sortie
