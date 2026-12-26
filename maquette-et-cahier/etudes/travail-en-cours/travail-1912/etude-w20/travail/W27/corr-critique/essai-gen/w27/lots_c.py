"""Lots W27g (éditeur), W27h (panneau d'un établissement sans caisse au comptoir), W27i (menus et bulles), puis fusion des pages en double."""
import json, os
def remplir(g):
    lot, E, D, C, ch, M, EX, LOTS, W = g['lot'], g['E'], g['D'], g['C'], g['ch'], g['M'], g['EX'], g['LOTS'], g['W']
    R_SANS, R_JOUR = g['R_SANS'], g['R_JOUR']
    # ------------------------------------------------------------------ W27g
    lot('W27g', "Espace de l'éditeur : l'option « caisse au comptoir » dans la formule propre, la vue du mois, les factures de Mobile Express, la fiche d'une société et les statistiques.")
    for i in (61, 62, 63):
        C('W27g', EX[i]['page'], "Nouveau champ, en lecture, « Option « caisse au comptoir » : 20,00 € HT par mois », à côté des options « établissement en plus » et « compte en plus » (même prix dans chaque formule, formule propre comprise : l'opérateur ne le change pas) ; dans « Après » : « caisse au comptoir, 20,00 € HT ». Aucun montant ne change.",
          "abonnements-formules.md l. 54 (même prix dans chaque formule, prix gardés)", app=["caisse au comptoir"])
    C('W27g', EX[65]['page'], "Montants seulement : Mobile Express 000012 : 308,12 → 437,19 € TTC ; 000010 : 294,00 → 390,00 € TTC ; Maison Ferrand R2H7KD5W9CL4P8NA-000011 : 199,70 → 245,40 € TTC (caisses de Lyon · Les Halles, 24,00 € TTC, et de Fort-de-France, 21,70 € TTC) ; Cabinet Exemple 103,20 € TTC, inchangé (aucune caisse).",
      "abonnements-formules.md l. 54 ; isolation-et-lectures.md (lectures de l'éditeur)", remp=[("308,12", "437,19"), ("294,00", "390,00"), ("199,70", "245,40")])
    for p in EX[66]['pages']:
        C('W27g', p, "Factures de SAS Mobile Express vues par l'éditeur : 294,00 → 390,00 € TTC ; reste dû 270,00 → 366,00 € ; l'aperçu de la facture reçoit les lignes « Caisse au comptoir · [établissement] » comme N24.6.", "abonnements-formules.md l. 54",
          opt=[("294,00", "390,00"), ("270,00", "366,00"), ("308,12", "437,19"), ("261,20", "373,20")])
    C('W27g', EX[67]['page'], "Nouvelle ligne sous les établissements : « Caisses au comptoir : 5 actives (PAR, MTR, VIN, SDE, CAY) » (sans montant : la fiche n'en montre aucun).", "abonnements-formules.md l. 54 ; administration-de-l-editeur.md (fiche d'une société)", app=["Caisses au comptoir : 5 actives"])
    C('W27g', EX[68]['page'], "Nouvelle colonne « Avec une caisse au comptoir active » dans « Établissements par territoire et par activité », comptée comme les autres (« moins de 10 » sous 10, aucun nombre par société).", "administration-de-l-editeur.md (statistiques)", app=["Avec une caisse au comptoir active"])
    # ------------------------------------------------------------------ W27h
    lot('W27h', "Panneau d'un établissement sans caisse au comptoir : SAS Logistique Rivage · Lyon · Vaise (LYV), vu par P. Delaunay, responsable (nouveau compte fictif) ; menus « Registre sécurisé », « Clôtures », « Moyens de paiement » ; factures seulement ; espèces notées « Hors des caisses » ; clôture du jour faite d'elle-même à minuit.")
    who = "PD P. Delaunay Responsable · SAS Logistique Rivage"
    cpt = "P. Delaunay, responsable de Logistique Rivage · Lyon · Vaise (nouveau compte fictif, à ajouter aux données fixes : modèle du responsable, « Je vends moi-même ici » sans objet)"
    menu = ("Menu de l'établissement sans caisse au comptoir : ni « Caisse », ni « Ma caisse », ni « Les caisses », ni « Réglages de la caisse », ni « Ventes en attente » ; à leur place « Registre sécurisé » (registre signé, journal des événements, attestation, archives), « Clôtures » (clôtures du jour faites d'elles-mêmes à minuit, du mois et de l'exercice) et « Moyens de paiement » (modes acceptés, plafonds des espèces) ; « Factures », « Devis », « Avoirs », « Paiements », « Clients » restent.")
    nouv = lambda p, lib: {'page': p, 'chemin': 'images-module-06/%s.html' % p if not p.startswith('E11') else 'images-module-11/%s.html' % p, 'compte': cpt, 'libelle': lib, 'menu': 'menu', 'nouvelle': True}
    E('W27h', 'W27h-1', 'E11.7-tableau-de-bord-lyon-vaise-sans-caisse', 'images-module-11',
      "Tableau de bord de l'établissement Logistique Rivage · Lyon · Vaise, vu par P. Delaunay : " + menu + " Carte « Ventes du jour » en factures seulement ; encadré « Pas de caisse au comptoir ici : vos ventes se font en factures. La journée se clôt d'elle-même à minuit. Seul le propriétaire active la caisse. » ; pas de bouton « Clôturer la journée ».",
      {'page': 'SP11-demonstration', 'chemin': 'site-public/SP11-demonstration.html', 'compte': 'visiteur de la démonstration', 'libelle': 'Responsable de Lyon · Vaise (sans caisse)', 'menu': 'contenu'},
      R_SANS + " ; caisse-et-clotures.md l. 128 (« Seul le propriétaire active la caisse. »)", ['11:E11.1-tableau-de-bord-d-un-etablissement'],
      contenu=["Registre sécurisé", "Clôtures", "Moyens de paiement", "Pas de caisse au comptoir ici", "Seul le propriétaire active la caisse."], absent=["Ma caisse", "Les caisses", "Clôturer la journée"], who=who)
    E('W27h', 'W27h-2', 'N6.17-menu-responsable-sans-caisse', 'images-module-06',
      "Menu de l'établissement ouvert (vue étroite, 390 px) pour P. Delaunay : " + menu, nouv('E11.7-tableau-de-bord-lyon-vaise-sans-caisse', 'menu (vue étroite)'), R_SANS,
      ['11:E11.1-tableau-de-bord-d-un-etablissement (menu ouvert)'], contenu=["Registre sécurisé", "Clôtures", "Moyens de paiement"], absent=["Ma caisse", "Les caisses"], who=who)
    E('W27h', 'W27h-3', 'N6.18-moyens-de-paiement-sans-caisse', 'images-module-06',
      "Page « Moyens de paiement » de Logistique Rivage · Lyon · Vaise : modes acceptés : espèces (toujours acceptées, sous leurs plafonds : 1 000 € ; 10 000 € pour un particulier sans domicile fiscal en France qui n'achète pas pour son activité professionnelle, justificatif vu, comme le dit la page d'aide SP16), carte, chèque, virement, et les titres-restaurant et chèques-vacances, que l'établissement qui ne les accepte pas retire ici ; « Refuser des espèces est interdit (code pénal, art. R. 642-3) ; seul un montant au-delà du plafond se refuse. » ; ce que montraient les réglages de la caisse sur ces points, sans fond de caisse ni imprimante de tickets.",
      nouv('E11.7-tableau-de-bord-lyon-vaise-sans-caisse', 'Moyens de paiement'), R_SANS + " ; paiements-et-avoirs.md (plafonds des espèces)", ['06:E6.1-caisse-refus-especes (plafonds)'],
      contenu=["Moyens de paiement", "R. 642-3"], absent=["Fond de caisse"], who=who)
    E('W27h', 'W27h-4', 'N6.19-encaisser-en-especes-sans-caisse', 'images-module-06',
      "Fenêtre « Encaisser » d'une facture de Logistique Rivage · Lyon · Vaise, mode « Espèces » : montant, date, « Reçu par P. Delaunay » ; sous le montant « Noté hors des caisses : ce paiement va dans « Hors des caisses » de la clôture du jour. » ; le plafond des espèces s'applique comme à la caisse ; « Annuler » et « Encaisser ».",
      nouv('E11.7-tableau-de-bord-lyon-vaise-sans-caisse', 'Factures'), "caisse-et-clotures.md l. 132 (tout mouvement en espèces se note depuis sa fiche, au nom de qui le note, « Hors des caisses »)",
      ['06:E6.3-encaisser-refus-especes'], contenu=["Hors des caisses", "Reçu par P. Delaunay"], who=who)
    E('W27h', 'W27h-5', 'N6.20-cloture-du-jour-hors-des-caisses', 'images-module-06',
      "Fiche de la clôture du jour de Logistique Rivage · Lyon · Vaise, faite d'elle-même à minuit : « Clôture faite à minuit par PILIQI » ; totaux des factures, avoirs et paiements par mode ; relevé « Hors des caisses » (le paiement en espèces de N6.19, au nom de P. Delaunay) ; ticket Z, empreinte et numéro sur six chiffres ; aucune caisse personnelle, aucun comptage.",
      nouv('N6.21-clotures-sans-caisse', 'clôture du jour'), R_SANS, ['06:E6.7-fiche-cloture-contenu'],
      contenu=["Hors des caisses", "minuit"], absent=["Compter la caisse"], who=who)
    E('W27h', 'W27h-6', 'N6.21-clotures-sans-caisse', 'images-module-06',
      "Liste « Clôtures » de Logistique Rivage · Lyon · Vaise : onglets du jour, du mois et de l'exercice ; chaque jour clos à minuit par PILIQI ; pas de bouton « Clôturer la journée » ; archives et attestation sous « Registre sécurisé ».",
      nouv('E11.7-tableau-de-bord-lyon-vaise-sans-caisse', 'Clôtures'), R_SANS, ['06:E6.7-clotures-onglets-et-archives'], contenu=["Clôtures", "minuit"], absent=["Clôturer la journée"], who=who)
    E('W27h', 'W27h-7', 'N6.22-caisse-non-activee', 'images-module-06',
      "Page rendue par une route de la caisse (adresse de la caisse tapée ou ancien favori) dans Logistique Rivage · Lyon · Vaise, vue par P. Delaunay : « La caisse au comptoir n'est pas activée dans cet établissement. » ; lien « Revenir au tableau de bord » ; pas de bouton « Activer la caisse » (réservé au propriétaire, qui le lit sur la même page et va à l'espace de la société).",
      nouv('E11.7-tableau-de-bord-lyon-vaise-sans-caisse', '(adresse de la caisse)'), "caisse-et-clotures.md l. 132 (une route de la caisse rend « La caisse au comptoir n'est pas activée dans cet établissement. »)",
      ['06:E6.1-caisse-societe-non-validee (page qui refuse la caisse)'], contenu=["La caisse au comptoir n'est pas activée dans cet établissement."], absent=["Activer la caisse"], who=who)
    E('W27h', 'W27h-8', 'B-equipe-etablissement-sans-caisse', 'images-module-1',
      "Équipe de Logistique Rivage · Lyon · Vaise vue par C. Delmas, propriétaire : la bulle de « Je vends moi-même ici » dit « Cochée, elle vous donne ici les autorisations de vente, pour les factures et leurs paiements ; cet établissement n'a pas de caisse au comptoir. » ; pas de colonne « Caisse personnelle ».",
      {'page': 'N24.1-abonnement-formule-propre', 'chemin': 'images-module-24/N24.1-abonnement-formule-propre.html', 'compte': "C. Delmas, propriétaire de SAS Logistique Rivage", 'libelle': 'Établissements', 'menu': 'menu'},
      "caisse-et-clotures.md l. 132 (« Je vends moi-même ici » vaut pour les factures, sans caisse personnelle)", ['1:B-equipe'],
      contenu=["cet établissement n'a pas de caisse au comptoir"], absent=["Caisse personnelle"], who="CD C. Delmas Propriétaire · SAS Logistique Rivage")
    # ------------------------------------------------------------------ W27i
    lot('W27i', "Menus et bulles : « Les caisses » quitte le menu de l'espace d'une société qui n'a aucune caisse au comptoir active à la date de la page (Brasserie du Quai avant le 06/12/2027, Hôtel des Tilleuls, Logistique Rivage) ; la bulle de « Je vends moi-même ici » ne promet la caisse personnelle que si l'établissement a sa caisse.")
    rel = json.load(open(W + 'travail/W27/archi/releve.json', encoding='utf-8'))
    sans = {'Brasserie du Quai', 'Hôtel des Tilleuls', 'Logistique Rivage'}
    exclus = {'images-module-11/N11.11-page-telecharger-documents-societe-micro-entrepr.html': "fausse alerte : la société est Atelier Rey, « Hôtel des Tilleuls » y est un client",
              'images-module-2c/VS3-verification-propriete-transmise.html': "datée du 09/12/2027, après l'activation des caisses BRA et PQU le 06/12/2027 : le menu garde « Les caisses »",
              'images-module-24/N24.2-factures-de-piliqi-vide.html': "datée du 31/12/2027, après l'activation des caisses BRA et PQU : le menu garde « Les caisses »"}
    menus = sorted(p for p, v in rel.items() if 'menu_les_caisses' in v['hits'] and set(v['societes']) and set(v['societes']) <= sans | {'Cabinet Exemple'} and set(v['societes']) & sans and p not in exclus)
    bulles = sorted(p for p, v in rel.items() if 'bulle_caisse_personnelle' in v['hits'])
    deja, figees = {}, set()
    for nom, d in LOTS.items():
        if nom != 'W27i':
            for e in d['pages_a_corriger']:
                deja[e['chemin']] = e
                figees.update(e['figees'])
    figees -= set(deja)
    for p in sorted(figees & (set(menus) | set(bulles))):
        exclus[p] = "variante figée d'une page corrigée dans un autre sous-lot (texte visible différent de la page vivante) : ne se touche pas"
    menus = [p for p in menus if p not in figees]
    bulles = [p for p in bulles if p not in figees]
    LOTS['W27i']['exclus'] = [{'chemin': k, 'raison': v} for k, v in exclus.items()]
    cm = "Le menu de l'espace de la société perd « Les caisses » : la société n'a aucune caisse au comptoir active à la date de la page. Le reste du menu ne bouge pas."
    cb = "La bulle « Cochée, elle vous donne ici les autorisations de vente (…) et une caisse personnelle. » devient « (…) et, si l'établissement a sa caisse au comptoir, une caisse personnelle. » ; « Elle se décoche quand votre caisse personnelle est fermée » reste. Rien d'autre ne change."
    for p in menus:
        if p in deja:
            e = deja[p]; e['ce_qui_change'] += " " + cm; e['doit_disparaitre'].append({'texte': 'Les caisses'}); e['raison'] += " ; " + R_SANS
        else:
            C('W27i', p, cm, R_SANS, tout=True, dis=["Les caisses"])
    for p in bulles:
        nv = "et, si l'établissement a sa caisse au comptoir, une caisse personnelle"
        if p in deja:
            e = deja[p]; e['ce_qui_change'] += " " + cb; e['doit_apparaitre'].append({'texte': nv})
        else:
            C('W27i', p, cb, "caisse-et-clotures.md l. 132 (« Je vends moi-même ici » sans caisse personnelle sans caisse active)", tout=True, app=[nv])
