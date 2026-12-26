import sys; sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/etude-w13/w13a")
from lib import *
import re

SRC = "images-module-1d/images-module-22-E22.8-101-comptes-suspendre-un-compte-jetons.html"
DST = "images-module-1d/images-module-04-E4.13-101-comptes-portee-et-autorisations-de-societe.html"
t = lire(SRC)
t = titre(t, "Comptes · portée et autorisations de société")

d = t.index('<div class="voile voile--centre"')
f = t.index("</section></div></div></body></html>", d)
ancienne = t[d:f]
assert "Suspendre" in ancienne and "jetons" in ancienne

ICONE = ('<svg aria-hidden="true" class="i" fill="none" height="22" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="22">'
         '<path d="M15 19.128a9.38 9.38 0 0 0 2.625.372 9.337 9.337 0 0 0 4.121-.952 4.125 4.125 0 0 0-7.533-2.493M15 19.128v-.003c0-1.113-.285-2.16-.786-3.07M15 19.128v.106A12.318 12.318 0 0 1 8.624 21c-2.331 0-4.512-.645-6.374-1.766l-.001-.109a6.375 6.375 0 0 1 11.964-3.07M12 6.375a3.375 3.375 0 1 1-6.75 0 3.375 3.375 0 0 1 6.75 0Zm8.25 2.25a2.625 2.625 0 1 1-5.25 0 2.625 2.625 0 0 1 5.25 0Z"></path></svg>')

def opt(typ, nom, val, texte, coche, aide=None):
    c = ' checked=""' if coche else ""
    s = "<small>%s</small>" % aide if aide else ""
    return ('<label class="choix-motif__option"><input%s name="%s" type="%s" value="%s"/><span>%s%s</span></label>'
            % (c, nom, typ, val, texte, s))

portee = ('<fieldset class="choix-motif"><legend class="champ__libelle">Accès aux établissements</legend>'
          + opt("radio", "portee", "tous", "Tous les établissements, présents et futurs", True)
          + opt("radio", "portee", "selection", "Une sélection d’établissements", False)
          + "</fieldset>")
auts = ('<fieldset class="choix-motif"><legend class="champ__libelle">Autorisations de société</legend>'
        + opt("checkbox", "aut", "etablissements", "Établissements : créer (avec tous les établissements), modifier, fermer et rouvrir", True)
        + opt("checkbox", "aut", "responsables", "Responsables : nommer et retirer les responsables de ses établissements, créer leur compte et leur redonner l’accès (un responsable a tous les droits de son établissement)", True)
        + opt("checkbox", "aut", "parametres", "Paramètres de la société : identité légale, siège, TVA et fin d’exercice (avec tous les établissements)", True)
        + opt("checkbox", "aut", "acces", "Accès : redonner l’accès aux vendeurs et aux observateurs de ses établissements (la personne présente choisit son mot de passe ; absente, il redevient son identifiant)", True)
        + opt("checkbox", "aut", "fournisseurs", "Gérer les fournisseurs de la société", True,
              "Créer, modifier, archiver et restaurer les fiches des fournisseurs, avec leur compte bancaire et leurs documents ; voir les achats et les avoirs des établissements de sa portée.")
        + "</fieldset>")

nouvelle = (
    '<div class="voile voile--centre" data-a="m1fermerfenetre-fond"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre" role="dialog">'
    '<div class="fenetre__tete"><span class="fenetre__icone">' + ICONE + '</span><div class="fenetre__titres">'
    '<h2 class="fenetre__titre" id="titre-fenetre">Modifier la portée et les autorisations de société</h2>'
    '<p class="fenetre__sous-titre">L. Fontaine · Administrateur</p></div></div>\n'
    '<form data-f="m1adminmod" id="f-m1adminmod" novalidate=""><div class="ajout" data-etiquette="Ajout" style="display:grid;gap:16px;margin-top:26px">'
    + portee + auts +
    '</div><input name="compte" type="hidden" value="7a2498da-79cd-4fb7-b79f-fa0d950eaef9"/><input name="etab" type="hidden" value=""/>'
    '<div aria-live="polite" class="alerte-zone" id="alerte-fenetre"></div></form>\n'
    '<div class="fenetre__pied"><button class="bouton bouton--secondaire" data-a="m1fermerfenetre" type="button">Annuler</button>'
    '<button class="bouton bouton--principal" form="f-m1adminmod" type="submit">Enregistrer</button></div>'
)
t = t[:d] + nouvelle + t[f:]

LIGNES = [
 '<li><b class="marque marque--ajout">Ajout</b> · 101 « Comptes et rôles » : la fenêtre « Modifier la portée et les autorisations de société » d’un administrateur, avec la case « Gérer les fournisseurs de la société » (comptes-et-equipe.md l. 37 ; comptes-et-equipe.md l. 95 ; catalogue.md l. 89).</li>',
 '<li><b>Ajout</b> · « Gérer les fournisseurs de la société » ouvre la page « Fournisseurs » de l’espace de la société, son entrée de menu, le compte bancaire et les documents des fiches ; les achats et avoirs ne se lisent que pour les établissements de sa portée (catalogue.md l. 89 ; catalogue.md l. 102 ; ecrans.md l. 92).</li>',
 '<li><b>Ajout</b> · la fenêtre envoie la portée et les cases lues à son ouverture ; si elles ont changé depuis, l’enregistrement est refusé sans rien écrire : « Ces autorisations ont changé depuis l’ouverture de la fenêtre. Fermez-la et rouvrez-la pour voir leur état. » (comptes-et-equipe.md l. 95).</li>',
 '<li><b>Retiré</b> · la fenêtre « Suspendre » de la page de départ, qui n’appartient pas à cet état.</li>',
 '<li><b>Changé</b> · couleur du bouton « Suspendre » de la fiche, derrière la fenêtre, au contraste AA : fond orange 500 → orange 700 (2,15:1 → 5,02:1 ; ecrans.md l. 64 et l. 65).</li>',
 '<li><b>Changé</b> · couleur du badge « Actif » de la fiche, derrière la fenêtre, au contraste AA : texte vert 600 → vert 700 (3,15:1 → 4,79:1 ; ecrans.md l. 64 et l. 65).</li>',
 '<li><b>Repris</b> · l’en-tête, le menu, la fiche de L. Fontaine et les couleurs de images-module-22-E22.8-101-comptes-suspendre-un-compte-jetons, avec les corrections que dit sa bande.</li>',
]
t = une_fois(t, '</head>', '<style>.fi-btn.warning{background:var(--wa700)}.fi-badge.success{color:var(--ok700)}</style></head>')
t = bande(t, LIGNES)
ecrire(DST, t)
print("ok")
