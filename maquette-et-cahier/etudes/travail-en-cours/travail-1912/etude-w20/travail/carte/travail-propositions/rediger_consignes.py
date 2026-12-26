"""Rédige consignes-ecrans.md (passage à la carte) depuis releve-ecrans.json et calculs.json.
Lancer : python3 -I rediger_consignes.py (après calcul_carte.py)."""
import json
import os

ICI = os.path.dirname(os.path.abspath(__file__))
CARTE = os.path.dirname(ICI)
M = "/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours"
R = json.load(open(os.path.join(CARTE, "releve-ecrans.json"), encoding="utf-8"))
C = {c["nom"]: c for c in json.load(open(os.path.join(ICI, "calculs.json"), encoding="utf-8"))}
ECR = {x["chemin"]: x for x in R["ecrans"]}


def calc(debut):
    k = [n for n in C if n == debut] or [n for n in C if n.startswith(debut)]
    assert len(k) == 1, (debut, k)
    return C[k[0]]


def tot(debut):
    c = calc(debut)
    return f"{c['ht']} HT, TVA {c['tva']}, {c['ttc']} TTC"


def cts(m):
    """« 1 234,56 € » en centimes."""
    return int(m.replace("€", "").replace("\u202f", "").replace("\xa0", "").replace(" ", "").replace(",", ""))


def eur(c):
    e, r = divmod(c, 100)
    return f"{e:,}".replace(",", " ") + f",{r:02d} €"


def bases(debut):
    c = calc(debut)
    return ", ".join(f"{v} à {t}" if t != "hors TVA" else f"{v} hors TVA" for t, v in c["bases"].items())


def lignes_hors_fonctions(debut):
    c = calc(debut)
    return ", ".join(l.replace(" (20 %)", "").replace(" (8,5 %)", " à 8,5 %").replace(" (hors TVA)", " hors TVA")
                     for l in c["lignes"] if l.startswith(("Établissement", "Comptes", "Factures", "Plafond")))


ME_PRIX_ANNONCE = eur(cts(calc("Mobile Express · décembre 2027")["ht"]) + 500)
AM_DU = eur(sum(cts(calc("Atelier Morel · facture de " + m)["ttc"]) for m in ("septembre", "novembre")) + cts(calc("Atelier Morel · facture d'octobre")["ttc"]))
ME_RESTE_DU = eur(cts(calc("Mobile Express · facture d'octobre")["ttc"]) - 2400)


# Changements du relevé corrigés : « Stock » n'est plus une fonction (la case est « Stockage »),
# la caisse reste dans le forfait (décision de l'éditeur, commit e1a783f2), le refus nomme la fonction.
CORRIGE = {
    "images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html": "« 270,00 € dus depuis le 15/11/2027 » devient « " + ME_RESTE_DU + " dus depuis le 15/11/2027 », le reste dû de Mobile Express à la carte, comme les pages N24.9 ; rien d'autre ne change.",
    "images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html": "« 270,00 € dus depuis le 15/11/2027 » devient « " + ME_RESTE_DU + " dus depuis le 15/11/2027 », comme les pages N24.9 ; rien d'autre ne change.",
    "images-module-24/N24-confirmation-verifie-apres-appel-alerte.html": "« K7Q2XD9M4PTH8WRC-000010 · 270,00 € dus depuis le 15/11/2027 » devient « K7Q2XD9M4PTH8WRC-000010 · " + ME_RESTE_DU + " dus depuis le 15/11/2027 », comme les pages N24.9 ; rien d'autre ne change.",
    "images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html": "« 50,40 € TTC restent dus » devient « " + calc("Troc Multimédia")["ttc"] + " TTC restent dus » (T5N9XW2K7QDV4M8R-000011) ; l'annotation dit « les neuf fonctions, au plafond, et 3 comptes en plus, du 01 au 15/11/2027 : " + calc("Troc Multimédia")["ht"] + " HT » au lieu de « la Complète et 1 compte en plus … 42,00 € HT » (données fixes ci-dessous), et ses renvois (abonnements-formules.md l. 49, l. 53) visent les lignes « Plafond » et « Comptes du forfait » de la règle de la carte (abonnements-formules.md) ; l'image ne change pas autrement.",
    "images-module-24/N24.10-changer-votre-formule-fenetre.html":
        "Devient C01, « Changer vos fonctions et vos options » : forfait 13 € HT, puis les neuf fonctions cochables, chacune avec son prix, ce qu'elle ajoute et ce qu'elle coûte de plus ce jour-là (« 0 € de plus » au plafond) ; « Charges » ajoutée d'elle-même ; total en direct avec le plafond de 79 € ; rangées « Des établissements en plus », « Des comptes en plus » (1 compris), « Des factures en plus » (30 à 480, « Demander un devis » au-delà) ; « dès quand » sous chaque changement (ajout : aujourd'hui ; retrait d'une fonction ou de factures en plus : le 1er du mois suivant, ou à la fin de l'année payée pour un paiement à l'année, annulable jusque-là ; établissement fermé et compte retiré : comme le disent leurs règles). Aucune formule, aucun « Ce qu'il vous faut », rien coché d'office.",
    "images-module-24/N24.11-premieres-etapes-votre-formule.html":
        "Devient C13 : le forfait d'office, puis les neuf fonctions à cocher, aucune cochée, avec leurs prix ; « Comptabilité » grisée au micro (C04b) ; plafond ; paiement ; factures ; établissements ; comptes (1 compris) ; total. Ni formule ni « Ce qu'il vous faut ».",
    "site-public/SP2-ce-que-fait-piliqi.html":
        "« avec la fonction « Paiement par lien » » ; dire que les fonctions s'ajoutent au forfait (lien vers « Abonnements ») ; la caisse de chaque établissement reste dans le forfait ; le stock, ses commandes et la remise de fidélité restent dans le forfait (« Le stock naît des achats » inchangé) ; « Stockage » : la place sans limite pour les pièces déposées, 1 Go compris.",
    "site-public/SP9-commencer.html":
        "Dire la fonction de chacun : crédit de TVA avec « TVA en temps réel », bilan d'ouverture avec « Comptabilité » (lien vers « Abonnements ») ; l'inventaire d'ouverture et le livre de police restent dans le forfait.",
    "site-public/SP1-accueil.html":
        "« Un forfait à 13 € HT par mois, et les fonctions que vous ajoutez, jamais plus de 79 € HT par mois » au lieu de « Quatre formules… » ; « votre forfait, vos fonctions et vos options » au lieu de « votre formule et vos options » ; « Acheter et stocker » et « Encaisser » (la caisse de chaque établissement et la caisse sécurisée) restent dans le forfait, sans changement ; l'image de l'abonnement refaite d'après `N24.1-abonnement-actif` redessinée.",
    "images-module-24/N24.1-abonnement-formule-propre.html":
        "« Formule propre » devient « Forfait propre » : Logistique Rivage, en vigueur depuis le 01/01/2028 (devis n° 2027-0412), 190,00 € HT par mois pour le forfait et les fonctions qu'il garde, nommées une à une (« Devis en ligne », « TVA en temps réel », « Charges », « Chiffres clés », « Trésorerie »), plafond du devis 230,00 € HT par mois (montant fictif de l'exemple), 800 factures comprises par mois, 0,25 € HT la facture au-delà, 1 établissement et 3 comptes compris, puis les options à leur prix (5 établissements en plus, 6 comptes en plus) : " + tot("Logistique Rivage") + " par mois ; son nombre de factures et son paiement ne changent que par un nouveau devis (« Demander un devis »), sans rangée « Des factures en plus » : « au plus 480 factures en plus » ne vaut qu'après son retrait.",
    "images-module-24/N24.10-changer-votre-formule-formule-propre.html":
        "Fenêtre d'une société au forfait propre : en tête « Votre forfait propre » (prix, plafond du devis, factures, paiement, qui ne changent ici que par « Demander un devis ») ; les fonctions qu'il garde cochées, « Dans votre forfait propre » ; les autres fonctions à leur prix public, chacune avec ce qu'elle coûte de plus sous le plafond du devis de 230,00 € HT par mois ; une fonction retirée l'est au 1er du mois suivant ; options à leur prix ; aucune rangée « Des factures en plus ».",
    "images-module-25/N25.21-ecrire-formule-propre.html":
        "« Écrire un forfait propre » : « Fonctions comprises » (cases des neuf fonctions, celles de la société cochées d'office, qu'il garde), prix mensuel HT, plafond mensuel HT du devis, factures comprises par mois, prix de la facture au-delà, prix des options, établissements et comptes compris, paiement (chaque mois ou à l'année), date d'entrée en vigueur, pièce (le devis accepté) ; deux opérateurs ; exemple : Logistique Rivage, 190,00 € HT, plafond 230,00 € HT, 800 factures, 0,25 € HT au-delà.",
    "images-module-25/N25.21-fiche-abonnement-formule-propre-en-vigueur.html":
        "« Forfait propre · En vigueur » au lieu de « Formule propre » ; les fonctions qu'il garde, nommées une à une, et son plafond du devis au lieu de « Formule de base : Étendue » ; ses prix ne s'y lisent pas (ils se lisent dans le geste à deux qui l'a écrit et dans « Factures de PILIQI »).",
    "images-module-25/N25.21-fiche-abonnement-sans-formule-propre.html":
        "« Aucun forfait propre » et « Écrire un forfait propre » ; la fiche montre le forfait et les fonctions prises.",
    "images-module-25/N25.21-geste-formule-propre-en-attente.html":
        "« Forfait propre en attente d'approbation » au lieu de « formule propre » ; le récapitulatif nomme les fonctions qu'il garde et son plafond.",
    "images-module-25/N25.21-geste-formule-propre-refus-meme-operateur.html":
        "Même refus, mots « forfait propre » au lieu de « formule propre ».",
    "site-public/SP8-abonnements.html":
        "Refaite entière d'après la section « Page publique des abonnements » ci-dessous.",
}


import re  # noqa: E402

# Les « (Qn) » du relevé suivent la numérotation du relevé, pas celle de questions.md : on les retire
# (la table « Questions du relevé » ci-dessous dit où chacune est tranchée).
def sans_q_releve(t):
    t = re.sub(r"\s*\((?:Q\d+(?:, )?)+\)", "", t)
    t = t.replace(", à confirmer.", ".").replace(" à confirmer.", ".")
    t = t.replace("tarif propre", "forfait propre")
    return sans_caisse(t)


# Le relevé suivait l'étude W27 (caisse en option) ; l'éditeur l'a retirée (commit e1a783f2) :
# la caisse reste dans le forfait, ces mots du relevé tombent.
CAISSE_RELEVE = [
    (" ; ajouter la caisse par établissement à caisse ouverte (20 € HT, W27), hors plafond", ""),
    ("Recalculer avec les 15 % sur le prix plafonné, les comptes au-delà de 1 et la caisse (à l’année moins 15 % : W27, QW27-1).", "Recalculer avec les 15 % sur le prix plafonné et les comptes au-delà de 1."),
    ("15 % sur le prix plafonné et sur la caisse (W27, QW27-1).", "15 % sur le prix plafonné."),
    ("Fonctions prises avec leur prix, plafond, caisses ;", "Fonctions prises avec leur prix, plafond ;"),
    ("le total et la caisse (N24.15 de W27) ;", "et le total ;"),
    (" ; avec la caisse proposée et son prix (W27).", "."),
    (" ; puces de caisse (W27).", "."),
    (", caisse en option,", ","),
    ("(plafond, comptes, caisse)", "(plafond, comptes)"),
    ("caisses par établissement, ", ""),
    ("« Forfait + [fonctions] · chaque mois », plafond, caisses.", "« Forfait + [fonctions] · chaque mois », plafond."),
    (" ; caisse (W27).", "."),
    ("Rien à changer pour la carte (W27 y ajoute les caisses).", "Rien à changer pour la carte."),
    ("Rien à changer pour la carte (SP11 : entrée « sans caisse » de W27).", "Rien à changer pour la carte."),
    ("Aucune formule à l’écran ; la caisse de l’établissement est traitée par W27.", "Aucune formule à l’écran."),
]


def sans_caisse(t):
    for a, b in CAISSE_RELEVE:
        t = t.replace(a, b)
    return t


# Pages ajoutées aux lots avec une consigne propre (le relevé n'y voyait rien à changer).
AJOUTES_TEXTE = {
    "images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html": "Page retirée : le stock bas est dans le forfait, ce refus « dans la Simple ou l'Essentielle » n'existe plus. Retirer aussi les liens qui y mènent : maquette cliquable, `moteur/parties/05/decisions.json` (élément de la page `N5.13-proposer-depuis-le-stock-bas`, lien n° 34 « Proposer depuis le stock bas », qui garde la fenêtre N5.13 ordinaire), `moteur/parties/05/sortie/N5.13-proposer-depuis-le-stock-bas.html` et `moteur/parties/05/sortie/index.html`, puis relancer l'intégration de la partie 05 ; maquette : sa vignette de `images-module-05/index.html` et sa mention dans `images-module-1d/LISEZMOI-ECH-W2.md`.",
    "images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html": "« Facture de PILIQI réglée : K7Q2XD9M4PTH8WRC-000009, 235,20 € » : le montant devient " + calc("Mobile Express · factures de juin à septembre 2027, mois de 30")["ttc"] + " (facture de septembre 2027 de Mobile Express à la carte, données fixes) ; l'heure répétée et le reste ne changent pas.",
    "images-module-26/E26.6-journal-d-audit-heure-repetee.html": "Même consigne que sa copie `images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html` : 235,20 € devient " + calc("Mobile Express · factures de juin à septembre 2027, mois de 30")["ttc"] + ".",
    "images-module-25/N25.18-statistiques-jour.html": "Ajouter les fonctions prises, chacune comptée (« moins de 10 » sous 10) ; le reste ne change pas (le relevé n'y voyait rien à changer pour la carte).",
}
for _p in ("enregistrement-en-cours", "moyen-enregistre", "moyen-refuse", "paiement-en-cours-de-confirmation", "rien-enregistre"):
    AJOUTES_TEXTE["images-module-24/N24.9-" + _p + ".html"] = "Le montant de 270,00 € devient le reste dû de Mobile Express (données fixes ci-dessous) ; rien d'autre ne change."


# Annotations et index qui citent une formule, image inchangée (critique, défaut 6).
ANNOTATIONS = [
    ("images-module-1d/images-module-06-E6.11-paiement-en-ligne-choisi.html", "« dans la Complète » devient « avec « Paiement par lien » »."),
    ("images-module-1d/images-module-06-E6.11-paiement-en-ligne-sans-compte-stripe.html", "« dans la Complète » et « hors de la Complète, il ne se montre pas » deviennent « avec « Paiement par lien » » et « sans « Paiement par lien », il ne se montre pas » ; « la société a la Complète » devient « la société a « Paiement par lien » »."),
    ("images-module-11/N11.14-bilan-d-ouverture-apres-le-micro.html", "« état illustratif dans la Complète » devient « état illustratif avec « Comptabilité » »."),
    ("images-module-11/N11.15-faire-r-lemoine-sans-rappel-formules-passage-ree.html", "« jusqu'au passage à la Complète » devient « jusqu'à l'ajout de « Comptabilité » »."),
    ("images-module-1d/images-module-05-E5.9-prix-de-vente.html", "la remise de fidélité « dans les formules qui l'ont » devient « dans le forfait »."),
    ("images-module-1d/images-module-05-E5.9-prix-de-vente-lecture-seule.html", "« dans les formules qui l'ont » devient « dans le forfait »."),
    ("images-module-1d/images-module-05-E5.4-liste-achats.html", "« (le bon de commande est dans chaque formule) » devient « (le bon de commande est dans le forfait) »."),
    ("images-module-1d/images-module-05-E5.4-liste-achats-lecture-seule.html", "même consigne : le bon de commande est dans le forfait."),
    ("images-module-1d/images-module-05-E5.4-liste-achats-vide.html", "« (le bon de commande est dans chaque formule) » devient « (le bon de commande est dans le forfait) »."),
    ("images-module-07/N7.15-guichet-unique-oss.html", "le guichet unique est dans le forfait ; « là où la formule l'a, depuis la page « TVA » » devient « avec « TVA en temps réel », depuis la page « TVA » »."),
    ("images-module-1d/images-module-07-E7.9-tva-de-la-societe-guichet-unique.html", "« là où la formule a la page « TVA » » devient « avec « TVA en temps réel » »."),
    ("images-module-24/N24.11-societe-invitee-par-son-cabinet.html", "« la Complète choisie d'office » devient « « Votre comptable » cochée d'office » ; le bloc retiré se dit « Vos fonctions » et le renvoi « Changer vos fonctions et vos options »."),
    ("images-module-05/index.html", "la vignette de N5.13-proposer-depuis-le-stock-bas-formule-legere se retire avec la page (CARTE-7) ; « les trois formules d'arrondi » (F5.6) parle du calcul d'un prix et reste."),
    ("images-module-11/index.html", "chaque description qui cite une formule se réécrit avec « Comptabilité » ou le forfait, comme les pages qu'elle décrit."),
    ("images-module-13/index.html", "« le compte et la formule », « avec la Complète ou sans elle », « abonnement sans la Complète » et « une autre formule que la Complète » se disent avec « Votre comptable » (« avec « Votre comptable » ou sans elle »), comme les pages N13.5 (CARTE-8)."),
    ("images-module-24/index.html", "chaque description qui cite une formule ou ses prix (dont « Le prix de la formule Complète passe à 84,00 € » et « 877,20 € HT … au lieu de 1 032,00 € HT ») se réécrit avec le forfait, les fonctions et les montants des pages qu'elle décrit (CARTE-2 à CARTE-6)."),
    ("images-module-25/index.html", "chaque description qui cite une formule ou une « formule propre » se réécrit avec les fonctions et le « forfait propre », comme les pages N25 (CARTE-8)."),
]


# Pages que le relevé ne changeait que pour la caisse en option : sans changement.
SANS_OBJET_CAISSE = {
    "site-public/SP4-caisse-securisee.html": "le relevé y mettait la caisse en option à 20 € HT ; la page ne parle ni de formule ni de prix.",
    "site-public/SP5-pour-votre-activite.html": "le relevé y mettait « avec l'option Caisse de l'établissement » ; la page ne parle ni de formule ni de prix.",
    "site-public/SP7-securite-et-donnees.html": "le relevé y mettait « de chaque établissement » au lieu de « les archives signées de chaque caisse », un établissement pouvant être sans caisse ; chaque établissement a sa caisse, et la page ne parle ni de formule ni de prix.",
}


def changement(chemin):
    return sans_q_releve(CORRIGE.get(chemin, ECR[chemin]["changement"]))


LOTS = []


def lot(code, titre, intro, pages, nouveaux, donnees):
    LOTS.append((code, titre, intro, pages, nouveaux, donnees))


ME_DEC = tot("Mobile Express · décembre 2027")
lot("CARTE-1", "Page publique des abonnements, site public et conditions générales",
    "La page publique, les pages du site qui parlent de l'abonnement, et les conditions générales réécrites pour la carte (forfait, neuf fonctions et leurs prix, plafond, « Charges » ajoutée d'elle-même, comptes, factures, place de 1 Go et « Stockage », ajout tout de suite et retrait le mois suivant, prix gardés douze mois). Les pages `site-public/*` gardent l'aspect du site public, sans annotation ni note de travail dans la page (les notes vont dans la bande, comme d'habitude) ; la page des conditions générales de l'application et leurs PDF gardent leur aspect.",
    ["site-public/SP8-abonnements.html", "site-public/SP1-accueil.html", "site-public/SP2-ce-que-fait-piliqi.html", "site-public/SP9-commencer.html", "site-public/SP10-aide-et-contact.html",
     "site-public/SP13-avec-votre-comptable.html", "images-module-2b/N24.9-apercu-pdf-conditions-generales-version-03-12-20.html",
     "images-module-2b/N24.9-apercu-pdf-version-acceptee-conditions-generales.html", "images-module-24/N24.9-apercu-pdf-version-conditions-generales.html",
     "images-module-1d/images-module-24-E24.9-conditions-generales-abonnement.html"],
    [], "Prix de la carte seuls ; calculateur de SP8 : voir la section « Page publique des abonnements ».")

lot("CARTE-2", "Choisir ses fonctions",
    "La fenêtre « Changer vos fonctions et vos options », ses états, les premières étapes et le paiement à l'année. Tout geste qui ne change que l'affichage (cocher, décocher, plus, moins) n'appelle pas le serveur.",
    ["images-module-24/N24.10-changer-votre-formule-fenetre.html", "images-module-24/N24.10-changer-votre-formule-sous-la-complete.html",
     "images-module-24/N24.10-changer-votre-formule-formule-propre.html", "images-module-24/N24.10-changer-votre-formule-refus-poste-reconnu.html",
     "images-module-24/N24.10-prendre-plus-de-factures-a-l-annee.html", "images-module-24/N24.11-premieres-etapes-votre-formule.html",
     "images-module-1d/images-module-24-E24.8-premieres-etapes-rien-n-est-facture.html", "images-module-24/N24.13-passer-a-l-annee-fenetre.html",
     "images-module-24/N24.13-revenir-au-mois-fenetre.html"],
    [("C02", "La fenêtre, plafond de 79 € atteint", "EI Studio Marchal en décembre 2027 : forfait, « Charges », « Comptabilité », « Votre comptable », « Paiement par lien », « TVA en temps réel » et « Trésorerie » ; lignes 84,00 €, total « 79,00 € HT, plafond atteint » ; chaque fonction non prise dit « 0 € de plus »."),
     ("C03", "La fenêtre, « Charges » ajoutée d'elle-même", "Au clic sur « TVA en temps réel » : « Charges » se coche et se verrouille, « Ajoutée avec « TVA en temps réel » », son prix compté ; décocher « TVA en temps réel » la décoche aussi, sauf si elle était prise pour elle-même."),
     ("C04", "La fenêtre, « Comptabilité » grisée au micro", "EI Atelier Lemoine, au régime micro : « Comptabilité » grisée, « Au régime micro, la loi vous en dispense : vos livres du micro-entrepreneur sont dans votre forfait. »"),
     ("C04b", "Premières étapes d'un micro-entrepreneur", "EI Atelier Lemoine à l'inscription : même ligne grisée ; total 13,00 € HT (15,60 € TTC) par mois."),
     ("C06", "Confirmation du retrait d'une fonction", "Remplace N24.10-changer-votre-formule-sous-la-complete : SAS Mobile Express retire « Devis en ligne » le 03/12/2027 ; effet le 01/01/2028 ; ses devis déjà envoyés restent acceptables jusqu'à leur date ; plafond toujours atteint : « 0 € de moins » ; double authentification."),
     ("C28", "Fenêtre « Ajouter [fonction] »", "SARL Boulangerie des Quais ajoute « Votre comptable » le 16/12/2027 : 15,00 € HT par mois, 7,74 € HT pour décembre (16 jours sur 31), total du mois " + tot("Boulangerie des Quais · « Votre comptable » ajoutée") + " ; effet tout de suite ; double authentification.")],
    "Mobile Express (les neuf fonctions) : forfait et fonctions 102,00 € ramenés à 79,00 € ; à l'année " + tot("Mobile Express · passer à l'année") + ", au lieu de " + calc("Mobile Express · passer à l'année")["sans_remise"] + " HT, " + calc("Mobile Express · passer à l'année")["economie"] + " de moins. Hôtel des Tilleuls : hausse du 03/12/2027 à 50 factures par mois (30 en plus, le plus petit nombre permis ; la ligne devient « Factures en plus · de 0 à 30 par mois ») : " + calc("Hôtel des Tilleuls · hausse")["par_an"] + " HT par an, " + tot("Hôtel des Tilleuls · hausse") + " pour les 65 jours qui restent.")

lot("CARTE-3", "Page « Abonnement »",
    "Chaque état de la page « Abonnement » de la société : le forfait et une ligne par fonction prise, la ligne « Plafond de 79 € HT par mois » quand il joue, les établissements en plus, les comptes en plus (1 compris), les factures, la place des fichiers déposés (« 812 Mo sur 1 Go », ou « Sans limite, avec « Stockage » »).",
    ["images-module-1d/images-module-24-N24.1-abonnement-vue-de-l-administrateur.html", "images-module-24/N24.1-abonnement-a-l-annee.html",
     "images-module-24/N24.1-abonnement-actif.html", "images-module-24/N24.1-abonnement-annee-qui-se-renouvelle.html",
     "images-module-24/N24.1-abonnement-au-dela-du-nombre.html", "images-module-24/N24.1-abonnement-baisse-a-venir.html",
     "images-module-24/N24.1-abonnement-carte-expire.html", "images-module-24/N24.1-abonnement-en-retard.html",
     "images-module-24/N24.1-abonnement-formule-propre.html", "images-module-24/N24.1-abonnement-mandat-revoque.html",
     "images-module-24/N24.1-abonnement-nombre-de-factures-proche.html", "images-module-24/N24.1-abonnement-paiement-echoue.html",
     "images-module-24/N24.1-abonnement-poste-reconnu.html", "images-module-24/N24.1-abonnement-resiliation-a-venir.html",
     "images-module-24/N24.1-abonnement-resiliee.html", "images-module-24/N24.1-abonnement-suspendue-par-l-editeur.html",
     "images-module-24/N24.1-abonnement-suspendue-pour-impaye.html", "images-module-24/N24.1-abonnement-suspension-annoncee.html",
     "images-module-24/N24.1-abonnement-prix-annonce.html"],
    [("C17", "Page « Abonnement » au forfait seul", "EI Atelier Lemoine : 13,00 € HT (15,60 € TTC) par mois, aucune fonction, « Ajouter des fonctions » ; place « 37 Mo sur 1 Go »."),
     ("C18", "Page « Abonnement » : fonction ajoutée en cours de mois", "SARL Boulangerie des Quais, « Votre comptable » ajoutée le 16/12/2027 : ligne « Votre comptable · du 16/12 au 31/12 · 16 jours sur 31 · 7,74 € » ; décembre prévu " + tot("Boulangerie des Quais · « Votre comptable » ajoutée") + "."),
     ("C26", "Page « Abonnement » : place des fichiers à 80 %", "SARL Boulangerie des Quais, sans « Stockage » : « Place des fichiers déposés : 812 Mo sur 1 Go (81 %) », bandeau et « Ajouter « Stockage » »." )],
    "Mobile Express, décembre 2027 prévu : " + ME_DEC + " (bases : " + bases("Mobile Express · décembre 2027") + "). Baisse à venir à 130 factures (« Baisse à venir » devient « Retrait à venir ») : " + tot("Mobile Express · après la baisse") + " à partir du 01/01/2028. Prix annoncé : le plafond passe de 79 € à 84 € HT, « Prix fictif » : Mobile Express paie alors " + ME_PRIX_ANNONCE + " HT par mois (forfait et fonctions 84,00 € au lieu de 79,00 €). Atelier Morel suspendue : " + calc("Atelier Morel · facture de septembre")["ttc"] + " TTC (septembre) + " + calc("Atelier Morel · facture d'octobre")["ttc"] + " TTC (octobre) + " + calc("Atelier Morel · facture de novembre")["ttc"] + " TTC (novembre, 13 jours) = " + AM_DU + " TTC restent dus. Hôtel des Tilleuls, à l'année : " + tot("Hôtel des Tilleuls · facture de l'année") + " pour l'année payée le 06/02/2027 ; après la hausse du 03/12/2027 (30 factures en plus, 50 factures par mois au lieu de « 20 factures en plus », que la règle ne permet pas) : " + tot("Hôtel des Tilleuls · à l'année après") + " pour douze mois (au lieu de 846,60 € HT), « Vos factures ce mois-ci : 4 sur 50 ». Logistique Rivage : son forfait propre garde ce qu'il a écrit le 03/12/2027 (devis n° 2027-0412, en vigueur au 01/01/2028) : les fonctions de l'Étendue (« Devis en ligne », « TVA en temps réel », « Charges », « Chiffres clés », « Trésorerie »), 190,00 € HT par mois, plafond du devis 230,00 € HT (montant fictif de l'exemple), 800 factures, 0,25 € HT la facture au-delà, 1 établissement et 3 comptes compris ; 5 établissements en plus et 6 comptes en plus : " + tot("Logistique Rivage") + ", inchangé ; seuls les mots changent (« Forfait propre » au lieu de « Formule propre »).")

lot("CARTE-4", "Factures de PILIQI et paiement",
    "La facture de PILIQI : une ligne pour le forfait, une par fonction à son prix, la ligne « Plafond de 79 € HT par mois » en négatif, seulement quand un jour compté dépasse 79 €, puis les établissements en plus (chacun au taux de son territoire), les comptes en plus, les factures en plus et au-delà ; aucune ligne de caisse.",
    ["images-module-24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html", "images-module-24/N24.6-avoir-de-piliqi.html",
     "images-module-24/N24.6-facture-de-l-annee.html", "images-module-24/N24.6-facture-de-piliqi-deux-territoires.html",
     "images-module-24/N24.6-facture-factures-au-dela.html", "images-module-24/N24.6-facture-hausse-en-cours-d-annee.html",
     "images-module-25/N25.16-avoir-de-piliqi.html", "images-module-25/N25.16-facture-de-piliqi.html",
     "images-module-24/N24.3-fenetre-carte.html", "images-module-24/N24.3-fenetre-code-incorrect.html",
     "images-module-24/N24.3-fenetre-prelevement-sepa.html", "images-module-24/N24.3-regler-maintenant-choix.html",
     "images-module-24/N24.3-regler-maintenant-rien-a-payer.html", "images-module-24/N24.3-regler-maintenant-virement.html",
     "images-module-1d/images-module-24-E24.7-a-attribuer-facture-de-piliqi.html", "images-module-1d/images-module-24-E24.7-importer-en-charge-facture-de-piliqi.html",
     "images-module-24/N24.9-enregistrement-en-cours.html", "images-module-24/N24.9-moyen-enregistre.html",
     "images-module-24/N24.9-moyen-refuse.html", "images-module-24/N24.9-paiement-en-cours-de-confirmation.html",
     "images-module-24/N24.9-rien-enregistre.html", "images-module-24/N24-confirmation-verifie-apres-appel-alerte.html",
     "images-module-1d/images-module-26-E26.6-journal-d-audit-heure-repetee.html", "images-module-26/E26.6-journal-d-audit-heure-repetee.html"],
    [],
    "Mobile Express, facture de novembre 000012 : " + tot("Mobile Express · facture de novembre") + " (bases " + bases("Mobile Express · facture de novembre") + " ; TVA " + " + ".join(v for t, v in calc("Mobile Express · facture de novembre")["tva_par_taux"].items() if t != "hors TVA") + ") ; lignes : forfait 13,00 €, les neuf fonctions (89,00 €), puis " + lignes_hors_fonctions("Mobile Express · facture de novembre") + " (SDE 19 jours sur 30, CAY 29 jours sur 30, factures au-delà 14 × 0,30 €). Octobre 000010 : " + tot("Mobile Express · facture d'octobre") + " ; avoir 000011 −20,00 € HT, −24,00 € TTC (CRS compté deux fois) ; reste dû " + ME_RESTE_DU + " TTC, montant que reprennent les cinq pages N24.9, N24-confirmation et les deux pages E24.6 (au lieu de 270,00 €). Juin à septembre : " + tot("Mobile Express · factures de juin à septembre 2027, mois de 30") + " chacune (forfait et fonctions au plafond, MTR, VIN, CRS en plus ; elles remplacent 196,00 € HT, 235,20 € TTC : la facture de septembre 000009, réglée, prend ce montant TTC dans les deux pages E26.6). Hôtel des Tilleuls, facture de l'année : forfait 12 × 13,00 €, chaque fonction × 12, plafond, puis « 15 % de moins » −142,20 € : " + tot("Hôtel des Tilleuls · facture de l'année") + ". Facture de la hausse : " + tot("Hôtel des Tilleuls · hausse") + ".")

lot("CARTE-5", "E-mails et changement de prix",
    "Les e-mails de l'abonnement et l'annonce d'un changement de prix, avec les conditions qui changent avec lui, réécrits pour la carte ; le texte des conditions générales lui-même est celui du lot CARTE-1.",
    ["images-module-24/EM24.1-email-votre-facture-carte.html", "images-module-24/EM24.1-email-votre-facture-prelevement.html",
     "images-module-24/EM24.11-email-le-prix-change.html", "images-module-24/EM24.15-email-formule-ou-options-changees.html",
     "images-module-24/EM24.16-email-annee-qui-se-renouvelle.html", "images-module-24/EM24.2-email-paiement-refuse.html",
     "images-module-24/EM24.3-email-facture-en-retard.html", "images-module-24/EM24.4-email-rappel-facture-carte.html",
     "images-module-24/EM24.4-email-rappel-facture.html", "images-module-24/EM24.5-email-mise-en-demeure-resolution.html",
     "images-module-24/EM24.5-email-mise-en-demeure.html", "images-module-24/EM24.6-email-societe-suspendue-pour-impaye.html",
     "images-module-24/EM24.7-email-societe-de-nouveau-active.html", "images-module-1d/images-module-24-E24.6-a-faire-changement-de-prix.html",
     "images-module-24/N24.8-changement-de-prix.html", "images-module-1d/images-module-24-E24.9-conditions-changent-prix.html"],
    [("EM-C1", "E-mail « Votre place de fichiers est presque pleine »", "SARL Boulangerie des Quais, à 80 % : « Vos fichiers déposés occupent 812 Mo sur 1 Go. » avec « Ajouter « Stockage » » ; aucun nom d'établissement.")],
    "EM24.15 devient « Vos fonctions ou vos options ont changé » : SARL Boulangerie des Quais, « Votre comptable » ajoutée le 16/12/2027, avant " + calc("Boulangerie des Quais · sans « Votre comptable », par mois")["ht"] + " HT par mois, après " + calc("Boulangerie des Quais · avec « Votre comptable », par mois")["ht"] + " HT par mois. Atelier Morel (EM24.2 à EM24.6) : " + AM_DU + " TTC restent dus ; les textes gardent « clôturer vos caisses ». Mobile Express (EM24.1, EM24.16) : " + ME_DEC + ".")

lot("CARTE-6", "États de la société, résiliation et passage au régime réel",
    "Les états de la société (suspendue, résiliée, révoquée), la résiliation et la réactivation, la page retirée du paiement en ligne et le passage au régime réel. Le refus d'une fonction s'écrit « [Fonction] n'est pas dans votre abonnement. », le nom entre guillemets, avec « Ajouter cette fonction » pour le propriétaire seul.",
    ["images-module-1d/images-module-24-E24.6-a-faire-retard-et-suspension.html", "images-module-1d/images-module-24-E24.6-a-faire-vue-de-l-administrateur.html",
     "images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi.html",
     "images-module-06/N6.11-ecran-page-retiree-sp16-aide-enregistrer-paiemen.html", "site-public/SP16-aide-enregistrer-un-paiement-recu.html",
     "images-module-11/N11.1-tenue-sortie-du-micro.html", "images-module-11/N11.15-a-faire-passage-au-reel-formule.html",
     "images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-administrateur.html", "images-module-1d/images-module-24-E24.2-societe-suspendue-pour-impaye-proprietaire.html",
     "images-module-1d/images-module-24-E24.3-societe-resiliee-factures-et-reactivation.html", "images-module-1d/images-module-25-E25.3-societe-revoquee.html",
     "images-module-24/N24.4-resilier-a-l-annee.html", "images-module-24/N24.4-resilier-date-future.html",
     "images-module-24/N24.4-resilier-fenetre.html", "images-module-24/N24.4-resilier-refus-code.html",
     "images-module-24/N24.4-resilier-refus-nom.html", "images-module-24/N24.4-resilier-refus-poste-reconnu.html",
     "images-module-24/N24.5-reactiver-fenetre.html", "images-module-24/N24.5-reactiver-refus-societe-effacee.html",
     "images-module-24/N24.5-reactiver-refus-societe-revoquee.html"],
    [],
    "N11.15 : le message « Important » de regime-micro-et-reel.md l. 29 (« Votre entreprise passe au régime réel : la loi lui demande une comptabilité. Dans PILIQI, « Comptabilité » la tient, et « Votre comptable » la partage avec votre comptable. Ajoutez les fonctions qui vous conviennent. ») avec « Changer vos fonctions et vos options » et « J'ai compris » ; N11.1 : « Votre entreprise n'est plus au régime micro : la loi lui demande une comptabilité, que PILIQI tient avec « Comptabilité ». » avec « Ajouter cette fonction ».")

lot("CARTE-7", "Sans une fonction, après un retrait, place pleine, établissements et validation",
    "Les écrans nouveaux de la carte (ce que voit une société sans une fonction, après un retrait, et quand sa place de 1 Go est pleine), puis les établissements et la validation. Chacun montre la société de ses données fixes, sans prix dans un écran d'établissement.",
    ["images-module-1d/images-module-24-E24.5-creation-derniere-etape-apres-la-validation.html", "images-module-1d/images-module-24-E24.5-etablissements-compte-ce-mois.html",
     "images-module-24/N24.5-liste-etablissements-maison-ferrand-avec-nouvel.html", "images-module-1b/N1.1-etablissements-indiquer-comme-principal.html",
     "images-module-1b/N1.3-ne-plus-indiquer-etablissement-comme-principal-c.html", "images-module-1d/images-module-24-E24.1-verification-validee-abonnement-administrateur.html",
     "images-module-1d/images-module-24-E24.1-verification-validee-abonnement-proprietaire.html",
     "images-module-05/N5.13-proposer-depuis-le-stock-bas-formule-legere.html"],
    [("C08", "Page d'une fonction non prise, propriétaire", "EI Atelier Lemoine ouvre l'adresse de « Charges » : « « Charges » n'est pas dans votre abonnement. » et « Ajouter cette fonction »."),
     ("C08b", "La même, autre compte", "Un administrateur de SARL Boulangerie des Quais ouvre « Comptabilité » : même message, sans bouton."),
     ("C10", "Fiche d'un devis sans « Devis en ligne »", "EI Atelier Lemoine : « Émettre », imprimer, noter l'accord ou le refus ; ni « Envoyer par e-mail » ni lien."),
     ("C10b", "Fiche d'une facture sans « Paiement par lien »", "SARL Boulangerie des Quais : aucun mode « Lien de paiement »."),
     ("C11", "Menu et tableau de bord de la société au forfait seul", "EI Atelier Lemoine : ni « TVA », ni « Charges », ni « Trésorerie », ni « Cabinet comptable », ni comptabilité, ni chiffres clés ; le stock, ses commandes, l'inventaire, la remise de fidélité, les objets d'occasion et le livre de police restent (forfait)."),
     ("C11b", "Menu d'un établissement au forfait seul", "EI Atelier Lemoine · son établissement : ni « Charges », ni « Paiement en ligne », ni chiffres clés ; stock, commandes, inventaire et stock bas restent."),
     ("C12", "Autorisations d'une fonction non prise", "Fenêtre des autorisations d'un compte de SARL Boulangerie des Quais : les autorisations de « Comptabilité » grisées, « Hors de votre abonnement »."),
     ("C20", "« Charges » en lecture seule après son retrait", "Charges, notes de frais et indemnités lisibles et téléchargeables, sans ajout ; bandeau et « Ajouter cette fonction »."),
     ("C21", "CA3 notées lisibles après le retrait de « TVA en temps réel »", "Déclarations déjà notées seules, sans TVA en temps réel."),
     ("C22", "« Comptabilité » en lecture seule après son retrait", "Exercices et mois tenus lisibles et téléchargeables, exercice en cours « Tenue hors de PILIQI »."),
     ("C23", "Dépôt d'une pièce refusé, place pleine", "Remplace le C23 du relevé (« Stock », qui n'existe plus) : SARL Boulangerie des Quais, place 998,4 Mo sur 1 Go, pièce de 4,2 Mo d'une facture d'achat refusée : « Votre place de 1 Go est pleine : ajoutez « Stockage » pour déposer ce fichier. » avec « Ajouter cette fonction » ; l'achat se valide sans sa pièce, marqué « pièce du fournisseur manquante »."),
     ("C24", "« À faire » : place des fichiers à 80 %", "Remplace le C24 du relevé : SARL Boulangerie des Quais, « Vos fichiers déposés occupent 812 Mo sur 1 Go. » avec « Ajouter « Stockage » » pour le propriétaire ; l'administrateur le voit sans bouton."),
     ("C25", "« Trésorerie » sans « TVA en temps réel »", "Banque, espèces, factures à encaisser, sans TVA estimée ni échéance de CA3."),
     ("C27", "Charge en attente de sa pièce, place pleine", "SARL Boulangerie des Quais : la charge reste « À valider » : « Sans sa pièce, cette charge ne se valide pas. »")],
    "E24.1 : SAS Brasserie du Quai, validée le 06/12/2027, les neuf fonctions, 2 établissements dont 1 compris, 3 comptes dont 1 compris : " + tot("Brasserie du Quai · par mois") + " par mois ; première facture du 06/12 au 31/12 : " + tot("Brasserie du Quai · 1re facture") + ". Aucune caisse n'est proposée ni comptée à la validation : chaque établissement a la sienne, dans le forfait.")

lot("CARTE-8", "Cabinet (côté société) et espace de l'éditeur",
    "L'invitation d'un cabinet, la société sans « Votre comptable », et l'espace de l'éditeur. Les pages de l'abonnement du cabinet lui-même attendent sa page dédiée (section suivante).",
    ["images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete.html", "images-module-13/N13.5-invitation-du-cabinet-votre-abonnement-commence.html",
     "images-module-13/N13.5-invitation-du-cabinet.html", "images-module-24/N24.14-a-faire-cabinet-attend-votre-lien.html",
     "images-module-24/N24.14-changer-votre-formule-prendre-la-complete.html", "images-module-24/N24.14-dossiers-invitation-en-attente.html",
     "images-module-24/N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne.html", "images-module-24/N24.14-refuser-l-invitation-fenetre.html",
     "images-module-1d/images-module-24-R24.1-inviter-sur-piliqi-qui-paie.html", "images-module-24/R24.1-dossiers-invitations-envoyees-qui-paie.html",
     "images-module-25/N25.16-virement-recu.html", "images-module-25/N25.16-vue-du-mois.html",
     "images-module-25/N25.21-ecrire-formule-propre.html", "images-module-25/N25.21-fiche-abonnement-formule-propre-en-vigueur.html",
     "images-module-25/N25.21-fiche-abonnement-sans-formule-propre.html", "images-module-25/N25.21-geste-formule-propre-en-attente.html",
     "images-module-25/N25.21-geste-formule-propre-refus-meme-operateur.html", "images-module-25/N25.4-fiche-societe-validee-abonnement.html",
     "images-module-25/N25.18-statistiques-jour.html"],
    [("C14", "Invitation du cabinet : choisir ses fonctions", "SARL Boulangerie des Quais : « Votre comptable » cochée d'office, les autres fonctions proposées avec ce qu'elles apportent au cabinet ; total " + calc("Boulangerie des Quais · avec « Votre comptable », par mois")["ht"] + " HT par mois avec elle."),
     ("C15", "Désigner un cabinet sans « Votre comptable »", "« « Votre comptable » n'est pas dans votre abonnement. » et « Ajouter cette fonction »."),
     ("C15b", "Demande de rattachement reçue sans « Votre comptable »", "« Ajouter « Votre comptable » et accepter » en un geste, avec la double authentification."),
     ("C16", "Dossier du cabinet : client sans « Charges »", "Le cabinet voit ce qu'il ne peut pas faire (valider les charges, préparer la CA3), sans aucun prix du client ; à revoir avec la page dédiée du cabinet.")],
    "Boulangerie des Quais sans « Votre comptable » : " + tot("Boulangerie des Quais · sans « Votre comptable », par mois") + " par mois, première facture du 06/12 au 31/12/2027 : " + tot("Boulangerie des Quais · sans « Votre comptable », 1re facture") + " ; avec « Votre comptable » : " + tot("Boulangerie des Quais · avec « Votre comptable », par mois") + " par mois, première facture " + tot("Boulangerie des Quais · avec « Votre comptable », 1re facture") + ". N24.14-changer-votre-formule-prendre-la-complete devient « Ajouter « Votre comptable » ». N25.21 : « forfait propre » au lieu de « formule propre », « Fonctions de base : celles de l'Étendue » nommées une à une, Logistique Rivage inchangée (190,00 € HT par mois, 800 factures, 1 établissement et 3 comptes compris). N25.4 : « Forfait + 9 fonctions · chaque mois · plafond atteint ». N25.16-vue-du-mois : Mobile Express 000012 " + calc("Mobile Express · facture de novembre")["ttc"] + " TTC (au lieu de 308,12 €) et 000010 " + calc("Mobile Express · facture d'octobre")["ttc"] + " TTC (au lieu de 294,00 €), la différence étant les 2 comptes que la Complète comprenait et que le forfait ne comprend pas ; Maison Ferrand rejetée : " + calc("Maison Ferrand")["ttc"] + " TTC (199,70 € dans la maquette, plus 2 comptes en plus, 12,00 € TTC). N25.18 : voir sa consigne ci-dessus.")

# contrôle de couverture
dans_lots = [p for l in LOTS for p in l[3]]
assert len(dans_lots) == len(set(dans_lots)), "page en double"
a_modifier = {x["chemin"] for x in R["ecrans"] if x["action"] == "modifier"} - set(SANS_OBJET_CAISSE)
assert set(SANS_OBJET_CAISSE) <= {x["chemin"] for x in R["ecrans"] if x["action"] == "modifier"}
assert not set(SANS_OBJET_CAISSE) & {p for l in LOTS for p in l[3]}
manque = a_modifier - set(dans_lots)
assert not manque, manque
for p in dans_lots:
    assert os.path.exists(os.path.join(M, p)), p
attend = [x for x in R["ecrans"] if x["action"] == "attend W28"]
sans = [x for x in R["ecrans"] if x["action"] == "aucun changement"] + [ECR[p] for p in SANS_OBJET_CAISSE]
ajoutes = [p for p in dans_lots if p not in a_modifier]

o = []
w = o.append
w("# Passage à la carte : consignes de dessin")
w("")
w("Rien ne se dessine maintenant : ces consignes servent au lot de dessin qui suivra l'accord de l'éditeur sur les règles (`propositions-regles.json`) et les questions (`questions.md`). La caisse reste dans le forfait (décision de l'éditeur, commit e1a783f2) : aucune page ne montre d'option, de prix, de case, de compteur ni de ligne de facture pour la caisse ; les mots du relevé qui suivaient l'étude W27 (caisse en option) sont retirés.")
w("")
w("Chaque lot compte de 10 à 25 pages. Les chemins sont relatifs à `" + M + "/` ; chaque page part de son fichier, gardé tel quel hors ce qui change. Une page nouvelle (« C… ») se dessine à côté de sa page de départ, dans le même dossier, avec un nom qui dit ce qu'elle montre.")
w("")
w(f"Relevé : {len(R['ecrans'])} écrans lus ; {len(a_modifier)} à modifier, tous dans un lot ; {len(ajoutes)} ajoutés aux lots pour aligner leurs montants ; {len(attend)} attendent la page dédiée de l'abonnement du cabinet ; {len(sans) - len([p for p in ajoutes if p in {x['chemin'] for x in sans}])} restent sans changement, dont {len(SANS_OBJET_CAISSE)} que le relevé ne changeait que pour la caisse en option.")
w("")
w("## Ce qui vaut pour toutes les pages")
w("")
for t in [
    "Plus aucune formule : « Forfait » (13 € HT par mois : 1 établissement, 1 compte en plus du propriétaire, 20 factures par mois, 1 Go de place pour les fichiers déposés) et les neuf fonctions : « TVA en temps réel » 8 €, « Charges » 8 €, « Chiffres clés » 5 €, « Trésorerie » 5 €, « Stockage » 5 €, « Devis en ligne » 8 €, « Comptabilité » 15 €, « Votre comptable » 15 €, « Paiement par lien » 20 €, HT par mois ; forfait et fonctions jamais plus de 79 € HT par mois.",
    "« Stock et fidélité » et « Stock » n'existent plus : le stock, les commandes aux fournisseurs, les quantités proposées depuis le stock bas, l'inventaire, la casse et la remise de fidélité sont dans le forfait ; « Stockage » est la place sans limite des fichiers déposés.",
    "Dans le forfait, sans option ni prix à part : la caisse de chaque établissement (une par établissement, et une caisse personnelle pour chaque vendeur), la caisse sécurisée, le stock et la remise de fidélité.",
    "Options, hors du plafond : établissement en plus 20 €, compte en plus 5 €, factures en plus par 10 de 30 à 480 (0,20 € chacune), au-delà 0,30 € la facture, plus de 500 factures par mois sur devis.",
    "Le bouton s'appelle « Changer vos fonctions et vos options » ; le total payé est « l'abonnement du mois » ; « Retrait à venir » remplace « Baisse à venir ».",
    "Refus d'une fonction : « [Fonction] n'est pas dans votre abonnement. », avec « Ajouter cette fonction » pour le propriétaire seul ; autorisations grisées « Hors de votre abonnement ».",
    "Facture de PILIQI : forfait, une ligne par fonction, « Plafond de 79 € HT par mois » en négatif, seulement quand un jour compté dépasse 79 €, puis les options ; chaque ligne = prix × jours comptés ÷ jours du mois, arrondie une fois ; la TVA par taux, sur le total de chaque taux ; le forfait, les fonctions, le plafond, les comptes et les factures au taux du siège, chaque établissement en plus au taux de son territoire.",
    "Aucun écran d'un établissement ne montre de prix ; aucune page ne nomme un autre établissement à qui ne voit pas toute la société.",
    "Un cabinet ne voit jamais « Votre comptable » pour lui-même ; la page publique renvoie les cabinets à leur page dédiée (SP6).",
    "Les annotations et les index de partie qui citent une formule se réécrivent avec la fonction, sans toucher à l'image : « Paiement par lien » pour E6.11, « Comptabilité » pour N11.14 et N11.15, le forfait pour E5.9 et E5.4, pour N7.15 et E7.9 le guichet unique dans le forfait et la page « TVA » avec « TVA en temps réel », « Votre comptable » cochée d'office pour N24.11 ; liste dans la section « Annotations et index à réécrire ».",
    "Chaque montant ci-dessous a été calculé par `travail-propositions/calcul_carte.py` (sortie : `travail-propositions/calculs.json`) ; un montant nouveau se calcule avec le même script, jamais à la main.",
]:
    w("- " + t)
w("")
w("## Données fixes")
w("")
w("Les sociétés fictives de la maquette gardent leurs noms, SIREN, établissements, comptes et dates. Chacune garde ce qu'elle faisait : une société de la Complète prend les neuf fonctions, une société de l'Étendue prend « Devis en ligne », « TVA en temps réel », « Charges », « Chiffres clés » et « Trésorerie ». Comme le forfait ne comprend qu'un compte en plus du propriétaire, ses autres comptes se paient.")
w("")
w("| Société | Ce qu'elle a | Montants (calculés) |")
w("|---|---|---|")
rows = [
    ("SAS Mobile Express", "Les neuf fonctions ; siège PAR ; établissements en plus MTR, VIN, SDE (La Réunion, 8,5 %), CAY (Guyane, hors TVA), CRS fermé le 30/11/2027 ; 13 comptes (12 en plus) ; 200 factures (180 en plus)", "Décembre 2027 prévu : " + ME_DEC + " ; novembre 000012 : " + tot("Mobile Express · facture de novembre") + " ; octobre 000010 : " + tot("Mobile Express · facture d'octobre") + " ; reste dû " + ME_RESTE_DU + " TTC ; juin à septembre : " + tot("Mobile Express · factures de juin à septembre 2027, mois de 30") + " par mois ; à l'année : " + tot("Mobile Express · passer à l'année")),
    ("SAS Atelier Morel", "Les neuf fonctions ; 1 établissement (Grands Champs, ATM) ; 4 comptes (3 en plus) ; suspendue pour impayé le 14/11/2027", "Septembre et octobre : " + tot("Atelier Morel · facture de septembre") + " chacune ; novembre (13 jours) : " + tot("Atelier Morel · facture de novembre") + " ; " + AM_DU + " TTC restent dus"),
    ("SAS Brasserie du Quai", "Les neuf fonctions ; 2 établissements (1 en plus) ; 3 comptes (2 en plus) ; validée le 06/12/2027", "Par mois : " + tot("Brasserie du Quai · par mois") + " ; 1re facture : " + tot("Brasserie du Quai · 1re facture")),
    ("SARL Boulangerie des Quais", "« Devis en ligne », « TVA en temps réel », « Charges », « Chiffres clés », « Trésorerie » ; Lyon 2e (compris) et Villeurbanne ; 1 compte en plus du propriétaire (compris) ; sans « Stockage », place 812 Mo sur 1 Go", "Sans « Votre comptable » : " + tot("Boulangerie des Quais · sans « Votre comptable », par mois") + " par mois ; avec : " + tot("Boulangerie des Quais · avec « Votre comptable », par mois") + " ; « Votre comptable » ajoutée le 16/12 : décembre " + tot("Boulangerie des Quais · « Votre comptable » ajoutée")),
    ("EI Studio Marchal", "Déclaration contrôlée ; « Charges », « Comptabilité », « Votre comptable », « Paiement par lien » ; « TVA en temps réel » et « Trésorerie » ajoutées le 16/11/2027", "Novembre : lignes 77,50 €, plafond −2,50 €, " + tot("Studio Marchal · novembre") + " ; décembre : " + tot("Studio Marchal · décembre") + " (plafond atteint)"),
    ("EI Atelier Lemoine", "Régime micro ; forfait seul ; « Comptabilité » grisée ; place 37 Mo sur 1 Go", tot("Atelier Lemoine · forfait seul") + " par mois"),
    ("SARL Hôtel des Tilleuls", "Les neuf fonctions, à l'année depuis le 06/02/2027 ; 1 compte en plus du propriétaire (compris) ; 50 factures par mois (30 en plus) depuis le 03/12/2027", "Année : " + tot("Hôtel des Tilleuls · facture de l'année") + " ; hausse : " + tot("Hôtel des Tilleuls · hausse") + " ; douze mois après la hausse : " + calc("Hôtel des Tilleuls · à l'année après")["ht"] + " HT"),
    ("SAS Logistique Rivage", "Forfait propre écrit le 03/12/2027 (devis n° 2027-0412), en vigueur au 01/01/2028 : « Devis en ligne », « TVA en temps réel », « Charges », « Chiffres clés », « Trésorerie », 190,00 € HT par mois, plafond du devis 230,00 € HT (montant fictif de l'exemple), 800 factures, 0,25 € HT la facture au-delà, 1 établissement et 3 comptes compris ; 6 établissements (5 en plus), 9 comptes (6 en plus)", tot("Logistique Rivage") + " par mois, inchangé"),
    ("SARL Troc Multimédia", "Les neuf fonctions (elle avait la Complète) ; 1 établissement ; 4 comptes en plus du propriétaire (la Complète en comprenait 3, elle en payait 1 en plus ; à la carte, 3 en plus) ; partie le 15/11/2027", "Facture du 01 au 15/11/2027 : " + tot("Troc Multimédia") + ", qui reste due après le départ (E24.10, au lieu de 42,00 € HT, 50,40 € TTC)"),
    ("SAS Maison Ferrand", "Les neuf fonctions (elle avait la Complète) ; au moins 3 comptes en plus du propriétaire, dont 1 compris", "Facture de novembre vue par l'éditeur : " + calc("Maison Ferrand")["ttc"] + " TTC"),
    ("Cabinet Exemple", "Abonnement du cabinet : attend sa page dédiée", "Inchangé"),
]
for a, b, c in rows:
    w(f"| {a} | {b} | {c} |")
w("")
w("Maison Ferrand : sa facture de novembre n'est dessinée que par son montant ; il vaut celui de la maquette (199,70 € TTC, `N25.16-vue-du-mois`) plus les 2 comptes que la Complète comprenait (10,00 € HT, 12,00 € TTC). Une société de la Complète paie à la carte le même forfait et les mêmes fonctions (79,00 € HT, plafond atteint) et 2 comptes de plus quand elle en a au moins 3 en plus du propriétaire ; une société de l'Étendue paie 47,00 € HT au lieu de 45,00 €, et 2 comptes de plus de la même façon.")
w("")
w("## Page publique des abonnements (`site-public/SP8-abonnements.html`)")
w("")
w("Elle devient la page de la carte, d'après la page de l'éditeur (version 8, `/tmp/claude-0/s/776445562285/scratchpad/etude-w/formules-editeur/abonnements-a-la-carte-v8.html`) et sa version avec « Stockage » (`/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/proposition-stock/abonnements-a-la-carte-v9-stockage.html`), à l'aspect du site public (mêmes en-tête, pied, polices, couleurs, thème clair et sombre, largeurs 1280 et 390), sans annotation, sans note de travail, sans rien de barré ni « nouveau » dans la page.")
w("")
for t in [
    "En tête : « Un forfait, et les fonctions que vous ajoutez » ; « 13 € HT par mois, jamais plus de 79 € HT par mois pour le forfait et vos fonctions » ; « Chaque mois, sans engagement, ou à l'année avec 15 % de moins ».",
    "« Dans votre forfait » : Vendre (factures, avoirs, relances, factures répétées, bons de commande et de livraison, remise de fidélité, logo), Devis (émis, acomptes, chantiers), Encaisser (« Caisse sécurisée : ticket Z chaque jour, clôtures du mois et de l'exercice, attestation de l'éditeur » ; « Une caisse par établissement, et une caisse personnelle pour chaque vendeur » au lieu de « Autant de caisses que vous voulez », que la règle ne permet pas : questions.md, Q17 ; modes de paiement, code-barres, ticket transformé en facture, retours, comme la version 9), Acheter et stocker (factures d'achat avec leur pièce, stock, commandes aux fournisseurs avec les quantités proposées depuis le stock bas, marchandise reçue avant sa facture, inventaire, casse), Facture électronique, Équipe et établissements (« Chaque établissement chez lui : sa caisse, son stock, sa numérotation », comme la version 9), Votre activité, Garder (documents par période en PDF dans un ZIP ou en CSV, fichier prêt 7 jours et refait quand vous voulez ; factures, avoirs, devis et tickets faits dans PILIQI sans limite, gardés dix ans ; « Vos pièces et documents déposés, en PDF ou en photo, jusqu'à dix fichiers par pièce et 10 Mo au plus par fichier : 1 Go compris, gardés dix ans » ; journal d'audit ; courrier recommandé ; export complet au départ). Déposer une pièce, d'un achat, d'une charge, d'une note de frais ou pour le comptable, est dans le forfait.",
    "« Vos fonctions en plus » : les neuf cases dans l'ordre de la version 8, « Stockage » à la place de « Stock et fidélité ». Sa case ne dit que la place qu'elle ajoute, jamais un geste du forfait : « Place sans limite pour vos pièces et documents déposés, au-delà du 1 Go du forfait », puis trois lignes, « Pièces des factures d'achat et des avoirs de vos fournisseurs », « Pièces de vos charges et de vos notes de frais », « Documents déposés pour votre comptable, et documents de vos fournisseurs », sans répéter les limites par fichier, qui sont dans « Garder ». Une ligne n'est jamais à la fois dans le forfait et dans une case : une case dit ce qu'elle ajoute au forfait.",
    "« Charges » se coche d'elle-même avec « TVA en temps réel » ou « Comptabilité » (geste d'affichage, sans appel au serveur) ; « Comptabilité » n'est grisée nulle part sur cette page, qui ne lit aucune donnée.",
    "« Vos établissements, vos comptes, vos factures » : « Des établissements en plus » (1 compris, 20 € HT chacun) ; « Des comptes en plus » (1 compris, 5 € HT chacun) ; « Des factures en plus » (par 10, de 30 à 480, 0,20 € HT chacune ; au-delà de 480 : « Demander un devis », qui mène à « Aide et contact ») ; ni case, ni compteur, ni prix de caisse.",
    "Récapitulatif : forfait, chaque fonction cochée, la ligne « Plafond de 79 € HT par mois » quand il joue, « N établissements en plus », « N comptes en plus », « N factures en plus », total HT et TTC par mois, ou à l'année (15 % de moins sur tout, factures au-delà à 0,30 € HT sans remise).",
    "Tableau des prix : forfait, les neuf fonctions, plafond, « Établissement en plus : 20 € HT », « Compte en plus : 5 € HT », « Factures en plus : 0,20 € HT », « Facture au-delà : 0,30 € HT », « Plus de 500 factures par mois : sur devis ».",
    "« Ce qui compte » : les factures émises et reçues de toute la société ; jamais les avoirs, les factures d'acompte, les tickets, les devis ni les factures de PILIQI.",
    "« Cabinets d'expertise comptable » : un encart court qui renvoie à leur page (SP6), sans prix.",
    "Calculateur (calcul sur la page, rien envoyé), montants à montrer : forfait seul " + calc("Page publique · forfait seul")["ht"] + " HT ; 3 établissements " + calc("Page publique · 3 établissements")["ht"] + " HT ; ramené à 2 établissements " + calc("Page publique · ramené")["ht"] + " HT ; toutes les fonctions " + calc("Page publique · toutes les fonctions")["ht"] + " HT (102,00 € sans le plafond) ; toutes les fonctions et 30 factures en plus " + calc("Page publique · toutes les fonctions et 30 factures")["ht"] + " HT ; toutes les fonctions à l'année " + calc("Page publique · toutes les fonctions à l'année")["ht"] + " HT par an.",
]:
    w("- " + t)
w("")
for code, titre, intro, pages, nouveaux, donnees in LOTS:
    w(f"## {code} · {titre} ({len(pages) + len(nouveaux)} pages)")
    w("")
    w(intro)
    w("")
    w("Pages existantes :")
    w("")
    for p in pages:
        if p in ECR and ECR[p]["action"] == "modifier":
            ch = changement(p)
        elif p in AJOUTES_TEXTE:
            ch = AJOUTES_TEXTE[p]
        elif p in ECR:
            ch = "Aligner ses montants sur les données fixes ci-dessous (relevé : « " + sans_q_releve(ECR[p]["changement"]) + " »)."
        else:
            ch = "À aligner."
        w(f"- `{p}` : {ch}")
    if nouveaux:
        w("")
        w("Pages nouvelles :")
        w("")
        for i, n, d in nouveaux:
            w(f"- {i} · {n} : {d}")
    w("")
    w("Données fixes : " + donnees)
    w("")
w("## Annotations et index à réécrire")
w("")
w("L'image de ces pages ne montre aucune formule : seule leur annotation (ou, pour un index, la description d'une page) en cite une. Chacune se réécrit avec la fonction ou le forfait ; l'image ne change pas.")
w("")
for p, ch in ANNOTATIONS:
    assert os.path.exists(os.path.join(M, p)), p
    w(f"- `{p}` : {ch}")
w("")
w("## Pages qui attendent la page dédiée de l'abonnement du cabinet")
w("")
w("L'étude W28 (`W28-abonnement/proposition.md`) attend les réponses de l'éditeur : ces pages ne se dessinent pas avec la carte.")
w("")
for x in attend:
    w(f"- `{x['chemin']}`")
w("")
w("## Questions du relevé des écrans")
w("")
w("Le relevé (`releve-ecrans.json`) numérote ses propres questions ; elles sont retirées du texte des pages ci-dessus. Où chacune est tranchée :")
w("")
w("| Relevé | Sujet | Où c'est tranché |")
w("|---|---|---|")
for q, sujet, ou in [
    ("Q1", "Nom du bouton", "Règle : « Changer vos fonctions et vos options »"),
    ("Q2", "Compte compris en plus du propriétaire", "Décision de l'éditeur : oui"),
    ("Q3", "Arrêt plus tôt d'une année payée", "Règle gardée : permis, sans remboursement"),
    ("Q4", "Invitation d'un cabinet", "questions.md, Q13"),
    ("Q5", "Plafond sur la facture", "Règle : une ligne par fonction, puis « Plafond de 79 € HT par mois » en négatif, seulement quand un jour compté dépasse 79 € ; questions.md, Q6"),
    ("Q6", "Fonction ajoutée en cours de mois", "questions.md, Q6"),
    ("Q7", "Message d'une fonction non prise", "Règle : « [Fonction] n'est pas dans votre abonnement. » ; questions.md, Q18"),
    ("Q8", "Au-delà de 500 factures", "Règle : forfait propre ; questions.md, Q10"),
    ("Q9", "Prix fictif annoncé", "Sur le plafond, 79 → 84 €, toujours « Prix fictif » (décision de Claude, option recommandée)"),
    ("Q10", "Plafond atteint", "Règle : rien n'est ajouté d'office, « 0 € de plus »"),
    ("Q11", "Banque", "questions.md, Q7"),
    ("Q12", "CA3 préparée par le cabinet", "questions.md, Q16"),
    ("Q13", "Fonctions grisées quand elles ne servent pas", "questions.md, Q11"),
    ("Q14", "Client lié sans « Comptabilité »", "Règle : « Tenue hors de PILIQI » ; questions.md, Q8 et Q9"),
    ("Q15 à Q18", "Case « Stock »", "Sans objet : le stock est dans le forfait, la case est « Stockage » (questions.md, Q1 à Q3)"),
]:
    w(f"| {q} | {sujet} | {ou} |")
w("")
w("## Pages sans changement")
w("")
w("Les autres pages du relevé (`releve-ecrans.json`, action « aucun changement ») ne parlent pas de formule ; elles restent telles quelles. Celles-ci, que le relevé ne changeait que pour la caisse en option, restent aussi telles quelles (la caisse est dans le forfait) :")
w("")
for p, r in SANS_OBJET_CAISSE.items():
    w(f"- `{p}` : {r}")
w("")
import sys  # noqa: E402
sys.path.insert(0, ICI)
texte = "\n".join(o)
# Aucune trace de la caisse en option (décision de l'éditeur, commit e1a783f2), hors des phrases qui disent qu'elle est retirée.
CAISSE_OPTION = re.compile(r"periodes_caisse|prix_caisse|Caisse de l'établissement|Caisse de l’établissement|qui a sa caisse|sans caisse|vos caisses, vos|caisses? (?:ajoutée|retirée)|Caisse · |N caisses|caisses? actives?|Des caisses|Caisse en option|caisse en option à|par établissement qui a|tarif propre|fd76b5d0|245,40|437,19|390,00 €|332,88|378,00|360,00")
for ligne in texte.split("\n"):
    for m in CAISSE_OPTION.finditer(ligne):
        assert "relevé ne changeait que pour la caisse en option" in ligne or "le relevé y mettait" in ligne or "W27 (caisse en option)" in ligne, (m.group(0), ligne[:200])
with open(os.path.join(CARTE, "consignes-ecrans.md"), "w", encoding="utf-8") as fh:
    fh.write(texte)
print("lots :", [(l[0], len(l[3]) + len(l[4])) for l in LOTS])
print("pages ajoutées :", ajoutes)
