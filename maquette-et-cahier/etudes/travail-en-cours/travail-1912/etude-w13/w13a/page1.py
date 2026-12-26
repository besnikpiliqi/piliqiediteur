import sys; sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/etude-w13/w13a")
from lib import *

SRC = "images-module-1d/images-module-06-E6.9-facture-remise-sur-le-total.html"
DST = "images-module-1d/images-module-06-E6.15-creer-facture-debours.html"

t = lire(SRC)
t = titre(t, "Créer Facture · débours")

# Client choisi
t = une_fois(
    t,
    '<span class="ph">Sélectionnez une option</span>',
    '<span class="">SAS Nettoyage Pro Est</span>',
)

# Lignes : un service et un débours
service = (
    '<li class="pv-item" data-ligne="0"><div class="pv-item-h"><span class="pv-lab">Service</span><span class="pv-sp"></span></div>'
    '<div class="pv-grid">'
    + champ("Service", desactive("text", "MO-REP · Main-d’œuvre de réparation"), 4)
    + champ("Quantité", saisie("Quantité", "number", "1"), 1, True)
    + champ("PU HT", desactive("number", "100.00"), 1)
    + champ("PU TTC", saisie("PU TTC", "number", "120.00"), 1, True)
    + champ("TVA %", desactive("number", "20"), 1)
    + champ("Remise %", '<span class="fi-in"><input type="number" value=""/></span>', 1)
    + "</div></li>"
)
debours = (
    '<div class="ajout ajout--sans-marge" data-etiquette="Ajout">'
    '<li class="pv-item" data-ligne="1"><div class="pv-item-h"><span class="pv-lab">Débours</span><span class="pv-sp"></span></div>'
    '<div class="pv-grid">'
    + champ("Référence de la pièce", saisie("Référence de la pièce", "text", "Reçu n° 2027-118734"), 4, True)
    + champ("Montant", saisie("Montant", "text", "29,76"), 2, True)
    + '</div><span class="hp" style="display:block;padding:0 16px 16px">Payé au nom et pour le compte du client, refacturé au centime près sur justificatif : sans TVA ni remise, hors chiffre d’affaires.</span>'
    "</li></div>"
)
t = une_fois(
    t,
    '<ul class="pv-rep" data-repeteur="fact:new"></ul>',
    '<ul class="pv-rep" data-repeteur="fact:new">' + service + debours + "</ul>",
)

# Bouton « Ajouter un débours »
t = une_fois(
    t,
    'type="button">Ajouter un service</button></div>',
    'type="button">Ajouter un service</button>'
    '<div class="ajout ajout--inline" data-etiquette="Ajout"><button class="fi-btn gray sm" type="button">Ajouter un débours</button></div></div>',
)

# Remise sur le total : aide changée, champ vidé pour que les totaux restent justes
t = une_fois(
    t,
    '<span class="hp">Répartie sur les lignes au centime près ; la remise ne dépasse jamais le total.</span>',
    '<span class="hp">Répartie sur les lignes de vente au centime près, jamais sur les débours ; la remise ne dépasse jamais le total.</span>',
)
t = une_fois(t, '<input autocomplete="off" name="rem" placeholder="" value="10"/>', '<input autocomplete="off" name="rem" placeholder="" value=""/>')

# Totaux
t = une_fois(
    t,
    '<div class="fi-ro">Total HT 0,00 € · TVA 0,00 € · Total TTC 0,00 €</div>',
    '<div class="fi-ro">Total HT 100,00 € · TVA 20,00 € · Total TTC 120,00 € · '
    '<span class="ajout ajout--inline" data-etiquette="Ajout">Débours 29,76 € (hors TVA) · Net à payer 149,76 €</span></div>',
)

LIGNES = [
    '<li><b class="marque marque--ajout">Ajout</b> · 067 « Créer Facture » : une ligne « Débours », avec la référence de sa pièce et son montant, sans TVA ni remise, et sa rangée dans les totaux, hors base et hors TVA, comptée dans le net à payer (prix-et-tva.md l. 141 ; prix-et-tva.md l. 80 ; documents-de-vente.md l. 71 ; documents-de-vente.md l. 132).</li>',
    '<li><b>Ajout</b> · bouton « Ajouter un débours », dans toute facture de tout établissement (prix-et-tva.md l. 141).</li>',
    '<li><b>Changé</b> · « Répartie sur les lignes au centime près ; la remise ne dépasse jamais le total. » → « Répartie sur les lignes de vente au centime près, jamais sur les débours ; la remise ne dépasse jamais le total. » (prix-et-tva.md l. 77).</li>',
    '<li><b>Données fixes</b> · l’exemple de la règle : main-d’œuvre de 120,00 € TTC à 20 % (TVA 20,00 €) et carte grise de 29,76 € : net à payer 149,76 € ; le numéro du reçu est inventé (prix-et-tva.md l. 141).</li>',
    '<li><b>Ajout</b> · la ligne de débours n’a que ce que la règle lui donne : la référence de sa pièce et son montant ; ni quantité, ni taux, ni remise (documents-de-vente.md l. 132 ; prix-et-tva.md l. 80).</li>',
    '<li><b>Ajout</b> · QW13-1, option a : un devis ne porte pas de débours ; ils s’ajoutent à la facture, avec leur pièce. Cette page ne vaut donc que pour 067.</li>',
    '<li><b>Changé</b> · « Remise sur le total » de 10 % à vide : les totaux montrés sont ceux des deux lignes seules, sans remise (prix-et-tva.md l. 77).</li>',
    '<li><b>Repris</b> · l’en-tête, le menu et les couleurs de images-module-06-E6.9-facture-remise-sur-le-total, avec les corrections que dit sa bande.</li>',
]
t = bande(t, LIGNES)
ecrire(DST, t)
print("ok", len(t))
