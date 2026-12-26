import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20o')
from lib import *

def chemin_fleche():
    return icone(I_FLECHE, 16)

def construire(apres):
    p = Page('images-module-08/N8.7-contrats-de-location.html')
    p.titre('Contrats de location · à émettre' if not apres else 'Loyer émis · à émettre')
    p.nettoyer().css_marque()
    css_ok(p)
    fil = ('<nav aria-label="Fil d’Ariane" class="fi-bc"><button type="button">Contrats de location</button>%s<span>À émettre</span></nav>' % chemin_fleche())
    if not apres:
        acts = ('<div class="acts"><div class="barre-boutons"><a class="bouton bouton--principal" href="#">%sÉmettre la sélection (1)</a></div></div>' % icone(I_ECLAIR))
        corps = ('<div class="apercu "><table class="apercu__table"><thead><tr><th class="">Facture</th><th class="">Client</th><th class="">Origine</th><th class="">Préparé le</th><th class="">Échéance</th><th class="num">TTC</th></tr></thead><tbody><tr class="">'
                 '<td class="" data-l="Facture"><label class="choix choix--case" for="ae-1"><input type="checkbox" name="ae" id="ae-1" value="ae-1" checked><span class="choix__marque" aria-hidden="true"></span><span class="choix__corps"><span class="choix__nom">Brouillon · Loyer de décembre 2027</span></span></label></td>'
                 '<td class="" data-l="Client">Atelier Menuiserie Le Gall</td>'
                 '<td class="" data-l="Origine">Contrat CTR-LOR-2027-000014</td>'
                 '<td class="" data-l="Préparé le">01/12/2027</td><td class="" data-l="Échéance">01/12/2027</td>'
                 '<td class="num" data-l="TTC">480,00 €</td></tr></tbody></table></div>'
                 '<p class="phrase-grise">Un brouillon n’est pas une vente : il est numéroté à son émission. Aucune facture de loyer ne s’émet sans ce geste ; l’envoi au client se fait comme pour toute facture.</p>')
    else:
        acts = '<div class="acts"></div>'
        corps = (alerte_ok('La facture FAC-LOR-2027-000200 est émise : Atelier Menuiserie Le Gall · Loyer de décembre 2027 · 480,00 € TTC.') +
                 '<div class="vide-carte">%s<p>Aucun brouillon de facture à émettre.</p></div>' % icone('M9 12.75 11.25 15 15 9.75M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z', 28))
    main = ('<div class="page-m1 nouveau-ecran"><header class="fi-hd"><div class="tt">%s<h1>À émettre</h1></div>%s</header>'
            '<div class="fi-stack"><div class="pile-m5">%s</div></div></div>' % (fil, acts, corps))
    remplacer_main(p, main)
    return p

R1 = 'documents-de-vente.md l. 121 ; hebergement-chantiers-location.md l. 115'
p = construire(False)
p.bande([
    li_nouveau('À émettre · brouillons de factures de l’établissement', 'la liste réunit les brouillons de facture de Lorient · Location (ici le loyer de décembre 2027 préparé le 01/12/2027 pour le contrat CTR-LOR-2027-000014) ; « Émettre la sélection » en émet un ou plusieurs d’un geste', R1),
    li_ajout('colonnes : facture (brouillon, sans numéro), client, origine (contrat, modèle ou saisie à la main), date de préparation, échéance, TTC', 'documents-de-vente.md l. 25 et l. 121'),
    li_ajout('« Un brouillon n’est pas une vente : il est numéroté à son émission » ; « Aucune facture de loyer ne s’émet sans ce geste »', 'documents-de-vente.md l. 25 ; hebergement-chantiers-location.md l. 115'),
])
print(p.ecrire('images-module-08', 'N8.7-liste-emettre-brouillons-factures-etablissement'))
a = construire(True)
a.bande([
    li_nouveau('À émettre · après l’émission', 'le loyer de décembre est émis (FAC-LOR-2027-000200) et la liste se vide', R1),
    li_ajout('bandeau de réussite et liste vide : l’émission numérote la facture, calculée une seule fois', 'documents-de-vente.md l. 25 et l. 121'),
])
print(a.ecrire('images-module-08', 'N8.7-liste-emettre-brouillons-factures-etablissement-apres'))
