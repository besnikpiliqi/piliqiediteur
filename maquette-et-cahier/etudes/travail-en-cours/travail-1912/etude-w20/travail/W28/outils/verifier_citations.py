import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from corps import corps
EC = "/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/"
R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "coquilles.json"), encoding="utf-8"))
def texte(p):
    if p.endswith(".md"):
        return open(EC + p, encoding="utf-8").read().replace("’", "'")
    b, a = corps("en-cours/" + p)
    raw = open(EC + p, encoding="utf-8").read()
    return (b + " " + raw).replace("’", "'")
def nav(p):
    r = R.get("en-cours/" + p)
    return [x.replace("’", "'") for x in r["nav"]] if r else None
T = "images-module-1d/"
def tw(p):
    d, n = p.split("/", 1)
    return T + d + "-" + n
present = {
 "images-module-26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses.html": ["Nouveau devis", "Ventes du jour", "Panier moyen", "Aucune caisse ouverte", "LY2", "aucune vente de comptoir"],
 "images-module-2d/VC3-courrier-attente.html": ["Saisir le code", "En attente du code"],
 "images-module-04/E4.3-fiche-client-reprendre-l-identite.html": ["H. Perrin", "Paris · Siège", "Nettoyage Pro Est", "Nouveau devis", "Livre de police", "Prix de vente", "Inventaire d'ouverture"],
 tw("images-module-04/E4.3-fiche-client-reprendre-l-identite.html"): ["H. Perrin", "Paris · Siège", "Nettoyage Pro Est", "Nouveau devis"],
 "images-module-17/N17.5-honoraires-lecture-sans-droit-de-vendre.html": ["Votre rôle ne permet pas d'émettre une facture dans l'établissement de facturation."],
 tw("images-module-17/N17.5-honoraires-lecture-sans-droit-de-vendre.html"): ["Votre rôle ne permet pas d'émettre une facture dans l'établissement de facturation."],
 "images-module-26/N25.2-administration-societe-cabinet-vue-proprietaire.html": ["1 compte a encore son identifiant", "00990011900016", "00990011900024"],
 "images-module-13/R13.1-regime-de-tva-societe-du-cabinet.html": ["Régime simplifié agricole", "Remboursement forfaitaire agricole", "Activité exonérée", "ne peut vendre", "vente de marchandises"],
 "images-module-13/R13.1-regime-de-tva-societe-du-cabinet-apres.html": ["vente de marchandises"],
 "images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine.html": ["vendre, encaisser, acheter et stocker", "devis en ligne", "Votre comptable", "Essentielle"],
 "images-module-24/N24.1-fenetre-changer-votre-formule-vos-options-cabine-apres.html": ["Formule Étendue · chaque mois · tout de l'Essentielle, plus"],
 "images-module-24/N24.1-abonnement-cabinet.html": ["Essentielle"],
 tw("images-module-24/N24.1-abonnement-cabinet.html"): ["Essentielle"],
 "images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html": ["tout de l'Essentielle"],
 tw("images-module-24/N24.1-abonnement-cabinet-espace-du-cabinet.html"): ["tout de l'Essentielle"],
 "images-module-21/N21.1-fenetre-noter-demande-espace-cabinet.html": ["Au comptoir"],
 "donnees-fixes-des-images.md": ["Claire D. voit « Caisse »"],
 "images-module-2/D5-2fa-obligatoire.html": ["Delmas"],
 tw("images-module-2/D5-2fa-obligatoire.html"): ["Delmas"],
 "images-module-2b/D6-2fa-plus-de-code-cabinet.html": ["Delmas"],
 tw("images-module-2b/D6-2fa-plus-de-code-cabinet.html"): ["Delmas"],
 "images-module-2/A2-inscription-cabinet.html": ["Votre vente"],
 "images-module-2/A2-cabinet-code.html": ["Votre vente"],
 "images-module-2/A3-inscription-proprietaire.html": ["Votre vente"],
 "images-module-17/N17.5-honoraires-a-facturer-liste.html": ["À préciser", "temps de 0641 est à préciser"],
 tw("images-module-17/N17.5-honoraires-a-facturer-liste.html"): ["À préciser"],
 "images-module-17/N17.5-honoraires-emettre-une-facture.html": ["À préciser"],
 tw("images-module-17/N17.5-honoraires-emettre-une-facture.html"): ["À préciser"],
 "images-module-17/N17.5-honoraires-mettre-de-cote.html": ["À préciser"],
 "images-module-17/N17.5-honoraires-facturer-apres-emission-cinq-factures.html": ["Il reste une ligne à préciser"],
 "images-module-17/N17.5-honoraires-facturer-apres-emission-cinq-factures.html": ["À préciser"],
 "images-module-13/R13.5-etablissements-societe-du-cabinet.html": ["Créer un établissement", "Gérer"],
}
absent = {
 "site-public/SP6-cabinets.html": ["€ HT", "Complète", "Étendue"],
}
navs = {
 "images-module-04/E4.3-fiche-client-reprendre-l-identite.html": ["Caisse", "Devis", "Les caisses", "Produits", "Fournisseurs", "Avoirs fournisseur", "Inventaire d'ouverture", "Livre de police", "Postes reconnus", "Prix de vente"],
 "images-module-26/N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet.html": ["Accueil"],
 T + "REF-13-menu-proprietaire-panneau-du-cabinet.html": ["Caisse", "Les caisses", "Réglages de la caisse", "Produits", "Devis", "Postes reconnus", "Clôtures de caisse", "Caisse sécurisée", "Factures et devis"],
 T + "REF-14-menu-proprietaire-administration-du-cabinet.html": ["Les caisses", "Fournisseurs", "Achats et dépenses"],
 T + "NC3-factures-d-achat-recues-cabinet.html": ["Caisse", "Les caisses", "Réglages de la caisse", "Produits", "Devis", "Postes reconnus"],
 "images-module-2c/PR6-postes-reconnus-etablissement-cabinet.html": ["Postes reconnus"],
}
err = 0
for p, l in present.items():
    if not os.path.isfile(EC + p):
        print("ABSENTE", p); err += 1; continue
    t = texte(p)
    for s in l:
        if s not in t:
            print("PAS TROUVÉ", p, "::", s); err += 1
for p, l in absent.items():
    t = texte(p)
    for s in l:
        if s in t:
            print("PRÉSENT (devrait manquer)", p, "::", s); err += 1
for p, l in navs.items():
    n = nav("" + p)
    if n is None:
        print("NAV INCONNUE", p); err += 1; continue
    for s in l:
        if s not in n:
            print("PAS DANS LE MENU", p, "::", s); err += 1
print("erreurs", err)
