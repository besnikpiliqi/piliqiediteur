import json
L = []
def l(page, libelle, cible): L.append({'page': page, 'libelle': libelle, 'cible': cible})
# fenêtres de lecture : « Fermer » mène à la page de départ
for p in ['N8.1-apercu-pdf-etat-taxe-sejour',
          'N8.10-apercu-pdf-attestation-assurance-deposee',
          'N8.8-apercu-pdf-contrat-location',
          'N8.5-apercu-avant-emission-situation-travaux-ou-factu',
          'N8.11-apercu-pdf-note-provisoire-sejour',
          'N25.9-pdf-attestation-individuelle-editeur-version-maj',
          'N25.9-piece-demandeur-ouverte-dans-page-kbis-piece-ide',
          'N25.15-pdf-modele-attestation-editeur-version-majeure-1',
          'N9.6-accuse-reception-periode-e-reporting-fichier']:
    l(p, 'Fermer', 'depart')
# E035
P = 'N8.7-liste-emettre-brouillons-factures-etablissement'
l(P, 'Contrats de location', '08:N8.7-contrats-de-location')
l(P, 'Émettre la sélection (1)', '08:' + P + '-apres')
l(P, 'Brouillon · Loyer de décembre 2027', 'affichage')
l(P + '-apres', 'Contrats de location', '08:N8.7-contrats-de-location')
# E028
l('N9.7-lecture-piece-charge-ecran-lecture-pieces', 'Télécharger', 'affichage')
l('N9.7-lecture-piece-charge-ecran-lecture-pieces', 'Fermer', 'depart')
# E029
P = 'N9.7-confirmation-supprimer-charge-valider'
l(P, 'Annuler', 'depart')
l(P, 'Supprimer', '09:' + P + '-apres')
# E092
P = 'N9.12-fiche-gestion-etablissement-bouton-gerer'
for q in (P, P + '-apres'):
    l(q, 'Établissements', '09:E9.12-etablissements-adresse-de-reception')
    l(q, 'Équipe', '1:B-equipe')
    l(q, 'Changer de SIRET', '1b:N1.2-etablissements-changer-de-siret')
    l(q, 'Fermer l’établissement', '24:E24.5-fermer-un-etablissement-fenetre')
    l(q, 'Céder l’établissement', '19:E19.9-ceder-etablissement')
l(P, 'Enregistrer', '09:' + P + '-apres')
l(P, 'Enregistrer les activités', '09:' + P + '-apres')
l(P + '-apres', 'Enregistrer', 'affichage')
l(P + '-apres', 'Enregistrer les activités', 'affichage')
# E353 / E354
A = 'N25.2-assistance-piliqi-cabinet-vue-proprietaire-cabin'
B = 'N25.2-assistance-piliqi-cabinet-acces-ferme-vu-proprie'
l(A, 'Pages lues', 'affichage')
l(A, 'Fermer l’accès', '25:' + B)
l(B, 'Pages lues', 'affichage')
# E355
P = 'N25.14-ajouter-adresse-ip-autorisee-formulaire-geste-de'
l(P, 'Préparer', '25:' + P + '-apres')
l(P, 'Annuler', 'depart')
l(P + '-apres', 'Retirer ma préparation', 'depart')
# E066
P = 'N9.1-cabinet-comptable-societe-vu-proprietaire'
l(P, 'Enregistrer', 'affichage')
l(P, 'Mettre fin au lien', '13:E13.2-fin-du-lien')
l(P, 'Déclarer un autre expert-comptable', '13:E13.2-declarer-un-autre-expert-comptable')
l(P, 'L’inviter à créer son espace', '13:R13.3-inviter-sur-piliqi')
l('N8.1-caisse-apres-abandon-vente', 'Ajouter un produit', '08:N8.1-caisse-apres-abandon-vente')
json.dump(L, open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/W20o-liens.json', 'w'), ensure_ascii=False, indent=1)
print(len(L))
