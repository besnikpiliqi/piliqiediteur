"""Garde commune des scripts W25 : une décision « page » (lien dans la partie) n'est gardée que si verifier.py l'accepte :
entrée de menu ou d'en-tête vers une page du même compte (ou sans compte, ou d'un compte de la même sorte, marquée « Autre exemple ») ; lien de contenu ou de fenêtre jamais entre un
compte de cabinet et un compte de société."""
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I  # noqa: E402
from commun import meme_compte, norm, autre_exemple, menu_autre_exemple  # noqa: E402


def page_permise(nn, page, zone, cible):
    a = I.P(nn).pages[page]['compte']
    b = I.P(nn).pages[cible]['compte']
    if zone in ('menu', 'entete'):
        return not norm(b) or meme_compte(a, b) or menu_autre_exemple(a, b)
    return autre_exemple(a, b) is not None
