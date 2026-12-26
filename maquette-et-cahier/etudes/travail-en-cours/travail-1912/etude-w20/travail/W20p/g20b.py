import sys; sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20p')
from lib import *

CH = 'charges-et-tva.md'
AS = 'achats-et-stock.md'
P206 = 'images-module-1d/images-module-20-E20.6-charges-lecture-d-une-piece-en-plusieurs-fichiers.html'
P202 = 'images-module-20/F20.2-E10.1-ajouter-une-charge-carburant-pieces.html'
P5 = 'images-module-20b/F20b.2-E5.5-acquisition-ue-piece.html'


def base(chemin, voile=True):
    s = preparer_fenetre(nettoyer(lire(chemin)))
    if voile and '<div class="voile' in s:
        s = sans_voile(s)
    return s


def bandeau_main(s, texte):
    m = re.search(r'<main[^>]*>', s)
    assert m
    return s[:m.end()] + '<div style="margin:0 0 16px">' + alerte('ok', texte) + '</div>' + s[m.end():]


def fi_champ(libelle, nom, valeur, aide='', lecture=False):
    ro = ' readonly' if lecture else ''
    h = '<span class="hp">%s</span>' % aide if aide else ''
    return ('<label class="fi-fld"><span class="lb">%s</span><span class="fi-in"><input autocomplete="off" name="%s" type="text" value="%s"%s></span>%s</label>'
            % (libelle, nom, valeur, ro, h))


# ------------------------------------------------------------------ E003 écrire les chiffres
def e003():
    s = base(P206)
    s = titre(s, 'Écrire les chiffres d’une charge', 'PILIQI · module 20b · image proposée de la fenêtre « Écrire les chiffres » d’une charge déposée sans chiffres.')
    corps = ('<div class="fenetre__corps"><div class="fenetre__corps-liste">'
             '<dl class="donnees13" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px 22px;margin:0">'
             '<div><dt>Type</dt><dd>Carburant</dd></div><div><dt>Fournisseur</dt><dd>Station du Canal</dd></div>'
             '<div><dt>N° de la pièce</dt><dd>SC-0091877</dd></div><div><dt>Date de la pièce</dt><dd>27/11/2027</dd></div></dl>'
             '<div class="fi-fld"><span class="lb">Une ligne par taux</span></div>'
             '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:12px">'
             '<label class="fi-fld"><span class="lb">Taux<sup aria-hidden="true">*</sup></span><span class="fi-in"><select><option selected>20 %</option><option>10 %</option><option>8,5 %</option><option>5,5 %</option><option>2,1 %</option><option>0 % ou sans TVA</option></select></span></label>'
             '<label class="fi-fld"><span class="lb">HT</span><span class="fi-in"><input inputmode="decimal" type="text" value="70,00"><span class="sfx">€</span></span></label>'
             '<label class="fi-fld"><span class="lb">TVA</span><span class="fi-in"><input inputmode="decimal" type="text" value="14,00"><span class="sfx">€</span></span></label>'
             '<label class="fi-fld"><span class="lb">TTC</span><span class="fi-in"><input inputmode="decimal" type="text" value="84,00"><span class="sfx">€</span></span></label></div>'
             '<p class="fenetre__texte" id="texte-fenetre">Les chiffres s’écrivent comme sur la pièce. La charge reste « à valider » : le comptable les contrôle avant de la valider.</p>'
             '</div></div>')
    s = avant_fin_app(s, fenetre('Écrire les chiffres', 'Carburant · Station du Canal · pièce du 27/11/2027', icone('document'), '', corps,
        [('Annuler', 'secondaire', ''), ('Enregistrer les chiffres', 'principal', icone('coche', 18))], role='dialog', large=640, texte_id=True))
    s = bande(s, [
        nouvel('Écrire les chiffres d’une charge', 'fenêtre ouverte par « Écrire les chiffres » sur la charge de carburant de la Station du Canal, déposée par H. Perrin', CH + ' l. 56'),
        ajout('une charge déposée par le client est « à valider » ou « pièce sans chiffres » ; les chiffres s’écrivent avant la validation, une ligne par taux : taux, HT, TVA, TTC, comme dans « Ajouter une charge »', CH + ' l. 44 ; ' + CH + ' l. 56'),
        donnees('Station du Canal, ticket SC-0091877 du 27/11/2027, 70,00 € HT, 14,00 € de TVA, 84,00 € TTC, comme la ligne de la liste du mois.')])
    ecrire('images-module-20b', 'N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif', s)
    liens('N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Enregistrer les chiffres', '20b:N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif-apres')])


def e003_apres():
    s = base(P206)
    s = titre(s, 'Chiffres de la charge écrits', 'PILIQI · module 20b · image proposée de la liste des charges après l’écriture des chiffres d’une charge déposée sans chiffres.')
    s = rep_re(s, r'<button class="fi-btn gray sm" data-a="chsc"(?:(?!</button>).)*?Écrire les chiffres</button>', '')
    s = bandeau_main(s, 'Les chiffres sont écrits : la charge attend sa validation.')
    s = bande(s, [
        nouvel('Charges après l’écriture des chiffres', 'la charge de carburant garde l’état « À valider » ; son geste « Écrire les chiffres » a disparu, « Voir la pièce » et « Supprimer » restent', CH + ' l. 56'),
        ajout('la charge reste « à valider » : le comptable la valide ; avant la validation, qui l’a déposée ou qui valide la supprime', CH + ' l. 46')])
    ecrire('images-module-20b', 'N20.6-fenetre-ecrire-chiffres-charge-deposee-sans-chif-apres', s)


# ------------------------------------------------------------------ E004 supprimer
def e004():
    s = base(P206)
    s = titre(s, 'Supprimer une charge à valider', 'PILIQI · module 20b · image proposée de la confirmation de suppression d’une charge à valider.')
    corps = ('<div class="fenetre__corps"><div class="fenetre__corps-liste">'
             '<p class="fenetre__texte" id="texte-fenetre">La charge de carburant de la Station du Canal, pièce du 27/11/2027, 84,00 € TTC, n’est pas validée : elle se supprime, avec ses fichiers.</p>'
             + alerte('info', 'Une charge validée ne se supprime plus jamais ; elle se corrige.')
             + '</div></div>')
    s = avant_fin_app(s, fenetre('Supprimer la charge', 'Carburant · Station du Canal · 27/11/2027', icone('retirer'), 'danger', corps,
        [('Annuler', 'secondaire', ''), ('Supprimer la charge', 'principal', icone('fermer', 18))], role='alertdialog', texte_id=True))
    s = bande(s, [
        nouvel('Suppression d’une charge à valider', 'confirmation ouverte par « Supprimer » sur la charge de carburant de la Station du Canal, qui n’est pas validée', CH + ' l. 46'),
        ajout('avant la validation, qui a déposé la charge ou qui la valide la supprime ; ses fichiers s’effacent avec elle', CH + ' l. 46 ; conservation-et-effacements.md l. 46'),
        ajout('une charge validée ne se modifie ni ne s’efface jamais : elle se corrige', CH + ' l. 46'),
        donnees('charge de la Station du Canal, ticket SC-0091877, 84,00 € TTC, comme la liste du mois.')])
    ecrire('images-module-20b', 'N20.6-confirmation-suppression-charge-valider', s)
    liens('N20.6-confirmation-suppression-charge-valider', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Supprimer la charge', '20b:N20.6-confirmation-suppression-charge-valider-apres')])


def e004_apres():
    s = base(P206)
    s = titre(s, 'Charge supprimée', 'PILIQI · module 20b · image proposée de la liste des charges après la suppression d’une charge à valider.')
    s = rep_re(s, r'<tr class="chx-r" data-charge="pc33">.*?</tr>', '')
    s = rep(s, '<td class="r" data-l="TTC">3\u202f810,00 €</td><td class="r" data-l="TVA déductible">632,20 €</td>', '<td class="r" data-l="TTC">3\u202f726,00 €</td><td class="r" data-l="TVA déductible">621,00 €</td>')
    s = rep_re(s, r'<button aria-label="Carburant, novembre 2027 : À valider"(?:(?!</button>).)*?</button>',
               '<button aria-label="Carburant, novembre 2027 : rien de saisi, ajouter une charge" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="0641" data-m="etab" data-ty="carburant" data-ym="2027-11" title="Rien de saisi : ajouter une charge carburant, novembre 2027" type="button">·</button>')
    s = rep(s, '<dd class="v pc-wa">1</dd><dd class="s">Déposées par la société</dd>', '<dd class="v">0</dd><dd class="s">Aucune</dd>')
    s = rep(s, '<dt>TVA déductible des charges à valider</dt><dd class="v">11,20 €</dd>', '<dt>TVA déductible des charges à valider</dt><dd class="v">0,00 €</dd>')
    s = bandeau_main(s, 'La charge est supprimée.')
    s = bande(s, [
        nouvel('Charges après la suppression d’une charge à valider', 'la ligne de la Station du Canal a quitté la liste de novembre ; le total du mois passe à 3 726,00 € TTC et 621,00 € de TVA déductible', CH + ' l. 46'),
        donnees('3 810,00 € moins 84,00 € = 3 726,00 € ; 632,20 € moins 11,20 € = 621,00 € ; « À valider par le cabinet » passe à 0 et la case « Carburant · novembre » redevient vide.')])
    ecrire('images-module-20b', 'N20.6-confirmation-suppression-charge-valider-apres', s)


# ------------------------------------------------------------------ E034 types de charge
def e034():
    s = base(P202)
    s = titre(s, 'Types de charge de la société', 'PILIQI · module 20b · image proposée de la fenêtre « Types de charge » : la liste des types que la société a ajoutés.')

    def ligne(nom, precise, compte, n, etat):
        pas = ('<span class="pastille pastille--ok"><span class="pastille__point"></span>Actif</span>' if etat == 'actif'
               else '<span class="pastille pastille--neutre"><span class="pastille__point"></span>Archivé</span>')
        return ('<li style="display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 0;border-top:1px solid var(--ring,rgba(0,0,0,.08))">'
                '<span style="display:grid;gap:2px;min-width:0"><b>%s</b><small>Précise « %s » · compte %s · %s</small></span>%s</li>') % (nom, precise, compte, n, pas)
    tab = ('<ul style="list-style:none;margin:0;padding:0">'
           + ligne('Réparations sous-traitées (écrans)', 'Sous-traitance', '604', '14 charges', 'actif')
           + ligne('Réparations sous-traitées (anciennes)', 'Sous-traitance', '604', '3 charges', 'archive')
           + ligne('Sacs et emballages', 'Fournitures', '606', 'aucune charge', 'actif')
           + '</ul>')
    corps = ('<div class="fenetre__corps"><div class="fenetre__corps-liste">'
             '<p class="fenetre__texte" id="texte-fenetre">Chaque type de la société précise un type de PILIQI et en reprend, sans le changer, le compte, la nature proposée et la marque « achat ». Un type qu’aucune charge ne porte se supprime ; un type qui sert s’archive.</p>'
             + tab +
             '<p class="hp">Le propriétaire de la société ou l’administrateur coché complète la liste ; le comptable ne touche pas aux types.</p>'
             '</div></div>')
    s = avant_fin_app(s, fenetre('Types de charge', 'SAS Mobile Express · les types ajoutés à la liste de PILIQI', icone('document'), '', corps,
        [('Fermer', 'secondaire', '')], role='dialog', large=760, texte_id=True))
    s = bande(s, [
        nouvel('Types de charge de la société', 'fenêtre ouverte par « Types de charge » sur la page « Charges » de S. Haddad, propriétaire : les types que la société a ajoutés à la liste de PILIQI', CH + ' l. 31'),
        ajout('la liste de PILIQI, que la société complète de ses types, par son propriétaire ou l’administrateur coché, jamais par le comptable', CH + ' l. 31'),
        ajout('un type de la société précise un type de PILIQI et en reprend le compte ; un type qu’aucune charge ne porte se supprime, un type qui sert s’archive', CH + ' l. 31'),
        donnees('« Réparations sous-traitées (écrans) » est le type de la société déjà cité par les autres images « Ajouter une charge » ; ses 14 charges, l’archivé et « Sacs et emballages » sont des exemples ; les comptes 604 et 606 sont ceux de « Sous-traitance » et de « Fournitures ».')])
    ecrire('images-module-20b', 'N20.2-fenetre-types-charge-societe-liste-types-societe', s)
    liens('N20.2-fenetre-types-charge-societe-liste-types-societe', [('Fermer', 'depart')])


# ------------------------------------------------------------------ E051 reprendre une commande
def e051():
    s = base(P5)
    s = preparer_fenetre(s)
    s = css_si_absent(s, '.choix-motif{', '.choix-motif{display:grid;gap:10px;border:0;margin:0;padding:0;min-width:0}')
    s = titre(s, 'Reprendre une commande', 'PILIQI · module 20b · image proposée de la fenêtre « Reprendre une commande » d’une facture d’achat : le choix de la commande du fournisseur.')
    corps = ('<div class="fenetre__corps"><div class="fenetre__corps-liste"><fieldset class="choix-motif"><legend class="champ__libelle">Commandes envoyées à Mobilteile Großhandel GmbH, avec des lignes non reçues</legend>'
             '<label class="choix-motif__option"><input checked name="cmd" type="radio" value="bc2"><span>BC-MTR-2027-000002<small>Envoyée le 24/11/2027 · 1 ligne non reçue : SMS-A15 · 4</small></span></label>'
             '<label class="choix-motif__option"><input name="cmd" type="radio" value="bc3"><span>BC-MTR-2027-000003<small>Envoyée le 29/11/2027 · 1 ligne non reçue : SMS-RN13 · 6</small></span></label></fieldset>'
             '<p class="mention">La facture d’achat reprend les lignes non reçues de la commande, et son numéro se recopie dans « N° du bon de commande ».</p></div></div>')
    s = avant_fin_app(s, fenetre('Reprendre une commande', 'Nouvelle facture d’achat de Mobilteile Großhandel GmbH', icone('caddie'), '', corps,
        [('Annuler', 'secondaire', ''), ('Reprendre la commande', 'principal', icone('coche', 18))], role='dialog'))
    s = bande(s, [
        nouvel('Reprendre une commande', 'fenêtre ouverte par « Reprendre une commande » dans une nouvelle facture d’achat de Mobilteile Großhandel GmbH : le choix de la commande à recevoir', AS + ' l. 113'),
        ajout('« Reprendre une commande » remplit une facture d’achat des lignes non reçues d’une commande du fournisseur et recopie son numéro dans le champ du bon de commande', AS + ' l. 113'),
        donnees('deux commandes envoyées à Mobilteile Großhandel GmbH, de la série « BC » de Montreuil · Croix-de-Chavaux ; la première porte la ligne SMS-A15 · 4 de la facture ; les dates et la seconde commande sont des exemples.')])
    ecrire('images-module-20b', 'N20b.2-fenetre-reprendre-commande-choix-commande-fourni', s)
    liens('N20b.2-fenetre-reprendre-commande-choix-commande-fourni', [('Annuler', 'depart'), ('Fermer', 'depart'), ('Reprendre la commande', '20b:N20b.2-fenetre-reprendre-commande-choix-commande-fourni-apres')])


def e051_apres():
    s = base(P5)
    s = titre(s, 'Commande reprise', 'PILIQI · module 20b · image proposée de la facture d’achat après la reprise d’une commande du fournisseur.')
    s = rep(s, '<input autocomplete="off" maxlength="50" name="numBC" type="text" value=""/>', '<input autocomplete="off" maxlength="50" name="numBC" type="text" value="BC-MTR-2027-000002"/>')
    s = bandeau_main(s, 'La commande est reprise : la facture reprend ses lignes non reçues.')
    s = bande(s, [
        nouvel('Facture d’achat après la reprise d’une commande', 'le champ « N° du bon de commande » porte BC-MTR-2027-000002 et la ligne SMS-A15 · 4 de la commande est reprise', AS + ' l. 113'),
        ajout('chaque ligne d’achat vise la ligne de la commande qu’elle reprend ; la commande ne fait ni stock, ni TVA, ni écriture avant l’achat validé', AS + ' l. 113')])
    ecrire('images-module-20b', 'N20b.2-fenetre-reprendre-commande-choix-commande-fourni-apres', s)


if __name__ == '__main__':
    for f in (e003, e003_apres, e004, e004_apres, e034, e051, e051_apres):
        f(); print(f.__name__, 'ok')
