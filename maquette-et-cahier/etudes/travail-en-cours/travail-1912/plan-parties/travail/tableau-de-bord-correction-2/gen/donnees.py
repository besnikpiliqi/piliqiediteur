import re
T = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/tableau-de-bord-correction-2'
S = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement'
t = open(f'{T}/avant/tableau-de-bord.donnees.md', encoding='utf-8').read()
p = open(f'{T}/avant/tableau-de-bord.md', encoding='utf-8').read()
assert t.startswith('---\n')
t = t[t.index('\n---\n', 4) + 5:]
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:90], t.count(old))
    t = t.replace(old, new)
# Rôle × bloc et le paragraphe des activités, déplacés du fichier principal (section 5)
i = p.index('### Rôle × bloc\n'); j = p.index('### Geste × rôle\n')
role = p[i:j].rstrip('\n')
role = role.replace('### Rôle × bloc', '## Rôle × bloc', 1)
role = role.replace("(point ouvert 21)", "(écart de la maquette, E11.1)")
role = role.replace("(`abonnements-formules.md:31`, point ouvert 6)", "(`abonnements-formules.md:27`, point ouvert 2)")
role = role.replace("graphiques des achats : point ouvert 22", "graphiques des achats : point ouvert 5")
role = role.replace("(`ecrans.md:101`, `cabinets.md:101` ; cabinet : point ouvert 28)", "(`ecrans.md:101`, `cabinets.md:101` ; cabinet : point ouvert 7)")
assert 'point ouvert 6' not in role and 'point ouvert 2' in role and 'point ouvert 21' not in role and 'point ouvert 28' not in role
rep("Un compte d'un cabinet lié et l'expert-comptable déclaré n'ouvrent jamais le panneau (`tableau-de-bord.md:33`) : aucun bloc ne leur est montré.\n",
    "Un compte d'un cabinet lié et l'expert-comptable déclaré n'ouvrent jamais le panneau (`tableau-de-bord.md:33`) : aucun bloc ne leur est montré.\n\n" + role + "\n")
# Blocs
rep("| `totaux_ventes_jour` (factures), `totaux_encaissements_jour` (paiements), relevés (les-caisses) | `tableau-de-bord.md:27`, `:28` |",
    "| `totaux_ventes_jour` (factures), `totaux_encaissements_jour` (paiements) ; état des caisses : dernier relevé (les-caisses), puis vente (factures) ou encaissement (paiements) postérieur (point ouvert 9) | `tableau-de-bord.md:27`, `:28` |")
rep("| forfait | `totaux_a_encaisser`, nature facture (paiements) ; lignes : `factures` | `vitesse-et-tables-de-totaux.md:34` |",
    "| forfait | `totaux_a_encaisser`, nature facture, lignes non soldées (paiements) ; lignes : `factures` | `vitesse-et-tables-de-totaux.md:34` |")
rep("| « Chiffres clés » ; établissement d'un cabinet : sans elle (point ouvert 6) |", "| « Chiffres clés » ; établissement d'un cabinet : sans elle (point ouvert 2) |")
rep("`abonnements-formules.md:24`, `:31` |", "`abonnements-formules.md:24`, `:27` |")
# Fonction × bloc
rep("TVA avec « Chiffres clés » et « TVA en temps réel » (point ouvert 5) |", "TVA avec « Chiffres clés » et « TVA en temps réel » (point ouvert 1) |")
rep("chiffres clés et graphiques montrés tant que la page de son abonnement ne dit pas ce qu'il prend (`:31`, point ouvert 6) |",
    "chiffres clés et graphiques montrés tant que la page de son abonnement ne dit pas ce qu'il prend (`:27`, point ouvert 2) |")
# Tables lues
rep("| `totaux_a_encaisser` | etablissement/paiements | nombre, restant dû, dont contre-passé, par vendeur, jour d'échéance, facture ou retenue ; retard calculé à la lecture | factures et retenues à encaisser, restant dû, ancienneté, entrée « en retard » | `vitesse-et-tables-de-totaux.md:34` ; `tableau-de-bord.md:34`–`36` | unicité (etablissement_id, vendeur_id, jour_echeance, nature) |",
    "| `totaux_a_encaisser` | etablissement/paiements | nombre, restant dû, dont contre-passé, par vendeur, jour d'échéance, facture ou retenue ; retard calculé à la lecture ; lignes non soldées seulement (`nombre > 0`) | factures et retenues à encaisser, restant dû, ancienneté, entrée « en retard » | `vitesse-et-tables-de-totaux.md:34` ; `tableau-de-bord.md:34`–`36` | unicité (etablissement_id, vendeur_id, jour_echeance, nature), qui relit les lignes soldées gardées à zéro (essai B10) ; lecture : `totaux_a_encaisser_ouverts_idx`, demandé |")
rep("| avoirs non utilisés, entrée | `vitesse-et-tables-de-totaux.md:35` ; `tableau-de-bord.md:65`–`66` | unicité (etablissement_id, avoir ou client) |",
    "| avoirs non utilisés, entrée | `vitesse-et-tables-de-totaux.md:35` ; `tableau-de-bord.md:65`–`66` | unicité (etablissement_id, avoir ou client), qui relit les bons soldés (B18) ; lecture : `totaux_avoirs_ouverts_restants_idx`, demandé |")
rep("| `tableau-de-bord.md:72`, `:85` ; point ouvert 23 | celles de societe/tva, filtrées par l'établissement |", "| `tableau-de-bord.md:72`, `:85` ; point ouvert 6 | celles de societe/tva, filtrées par l'établissement |")
rep("| « Écart des prix d'achat », seul graphique qui lit des lignes | `tableau-de-bord.md:81`–`83` ; `vitesse-et-tables-de-totaux.md:94` | à demander (« Index à demander ») |",
    "| « Écart des prix d'achat », seul graphique qui lit des lignes | `tableau-de-bord.md:81`–`83` ; `vitesse-et-tables-de-totaux.md:94` | demandés (« Index à demander ») : les achats validés de la période, puis leurs seules lignes par leur clé (`facture_achat_id = ANY`, G09b) ; jamais une jointure, qui relit toutes les lignes de l'établissement (G09) |")
rep("| `factures` (tickets compris) | etablissement/factures | uuid, numéro, nom du client figé, `date_emission`, `cree_par`, TTC, statut, `restant_du`, `date_echeance` | dernières ventes (six), lignes à encaisser, brouillons, entrée « en retard » | `tableau-de-bord.md:20`, `:30`, `:34` | `factures_liste_idx (etablissement_id, date_emission DESC NULLS FIRST, id DESC)` ; vendeur : `factures_vendeur_idx (etablissement_id, cree_par, …)` ; brouillons : `factures_statut_idx (etablissement_id, statut, …)` ; `factures_a_encaisser_idx (etablissement_id, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL` |",
    "| `factures` (tickets compris) | etablissement/factures | uuid, numéro, nom du client figé, `client_id`, `date_emission`, `cree_par`, TTC, statut, `restant_du`, `date_echeance`, `etat_transmission` | dernières ventes (six), lignes à encaisser, brouillons, entrées « en retard », « facture rejetée, refusée ou non transmise » (`tableau-de-bord.md:64`) et trop-perçu, vente après le dernier relevé, documents d'une fiche à anonymiser | `tableau-de-bord.md:20`, `:30`, `:34`, `:64` | `factures_liste_idx (etablissement_id, date_emission DESC NULLS FIRST, id DESC)` avec `date_emission IS NOT NULL` (B08) ; vendeur : `factures_vendeur_idx` (B09, B05d) ; brouillons : `factures_brouillons_idx` et `factures_brouillons_vendeur_idx` (F02, F03), jamais `factures_statut_idx` ; `factures_a_encaisser_idx (etablissement_id, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL` (B12), vendeur : `factures_a_encaisser_vendeur_idx`, demandé (B13d) ; `factures_tri_transmission_idx` (F11) ; `factures_tri_restant_du_idx` (trop-perçu, F12) ; `factures_client_idx` (F14) |")
rep("| `devis` | etablissement/devis | uuid, numéro, statut, `date_validite`, `accepte_le` | entrées des devis | `tableau-de-bord.md:20` | à demander |",
    "| `devis` | etablissement/devis | uuid (colonne demandée, point ouvert 15), numéro, statut, `date_validite`, `accepte_le` | entrées des devis | `tableau-de-bord.md:20` | `devis_a_suivre_idx`, demandé (F04) |")
rep("| (etablissement_id, dernier_comptage_le) (`cahier/2`) ; stock à surveiller : à demander |",
    "| (etablissement_id, dernier_comptage_le) (`cahier/2`) ; stock à surveiller : `produits_stock_a_surveiller_idx`, demandé (B16, B17), la requête répétant tout le prédicat de l'index (sinon B16b : 18 200 lignes relues) |")
rep("| `vitesse-et-tables-de-totaux.md:94` ; `caisse-et-clotures.md:84` ; point ouvert 9 | à demander |",
    "| `vitesse-et-tables-de-totaux.md:94` ; `caisse-et-clotures.md:84` ; point ouvert 9 | `clotures_caisse_personnelles_derniere_idx`, demandé : un `LATERAL … ORDER BY jusqu_au DESC LIMIT 1` par vendeur affecté (B05d), jamais `DISTINCT ON` (B05b) |\n| `paiements` | etablissement/paiements | `cree_par`, `created_at` : un encaissement après le dernier relevé du vendeur | « caisses encore ouvertes », « Caisse à fermer » | `caisse-et-clotures.md:84` ; point ouvert 9 | `paiements_vendeur_idx (etablissement_id, cree_par, created_at DESC)`, demandé (B05d) |")
rep("| partiel (etablissement_id, derniere_activite_le) des particuliers non anonymisés (`cahier/2`) |",
    "| partiel (etablissement_id, derniere_activite_le) des particuliers non anonymisés (`cahier/2`, F14) ; anonymisation devenue possible : colonne et partiel demandés (point ouvert 15, F15) |")
rep("| état : `etats_preuve_facture`, partiel (etablissement_id, etat, echeance), proposé par etablissement/factures ; `bordereaux_detaxe_a_viser_idx (etablissement_id, visa_au_plus_tard_le, id)` |",
    "| état : `etats_preuve_facture`, partiel (etablissement_id, etat, echeance), proposé par etablissement/factures (point ouvert 15, F09) ; `bordereaux_detaxe_a_viser_idx (etablissement_id, visa_au_plus_tard_le, id)`, visas et annulations par leur unicité (F10) |")
rep("| `transmissions_pdp` (Établissement) | societe/facture-electronique | factures émises rejetées, refusées ou non transmises | entrée | `tableau-de-bord.md:64` | à demander |",
    "| `transmissions_pdp` (Établissement) | societe/facture-electronique | rien : l'état d'une facture émise (rejetée, refusée, non transmise) se lit sur `factures.etat_transmission`, que tient etablissement/factures (ligne `factures` ci-dessus, F11) ; l'index `transmissions_pdp_a_suivre_idx` n'est plus demandé | — | `tableau-de-bord.md:64` | — |")
rep("| remboursements à noter ou en échec, contestations | entrées du paiement par lien | `tableau-de-bord.md:58` | partiels (etablissement_id, signale_le), (etablissement_id, conteste_le) (`vitesse-et-tables-de-totaux.md:87`) |",
    "| remboursements à noter ou en échec (colonne de l'échec demandée, point ouvert 15), contestations | entrées du paiement par lien | `tableau-de-bord.md:58` | partiels (etablissement_id, signale_le), (etablissement_id, conteste_le) (`vitesse-et-tables-de-totaux.md:87`, F12) |")
rep("| `isolation-cabinets.md:82`–`83` ; `echanges-cabinet-client.md:26` | (societe_id, lien_id, etablissement_id, statut) (`vitesse-et-tables-de-totaux.md:45`) |",
    "| `isolation-cabinets.md:82`–`83` ; `echanges-cabinet-client.md:26` | (societe_id, lien_id, etablissement_id, statut) (`vitesse-et-tables-de-totaux.md:45`) : le panneau la lit sans le lien, par le saut de PostgreSQL 18 (F08b, N15.5) ; `etablissement_id` absent de `cahier/2` (point ouvert 15) |")
rep("| entrée du responsable | `tableau-de-bord.md:55` | (societe_id, etablissement_id) (`vitesse-et-tables-de-totaux.md:78`) |",
    "| entrée du responsable | `tableau-de-bord.md:55` | (societe_id, etablissement_id) (`vitesse-et-tables-de-totaux.md:78`) relit les demandes closes (F13 : 1 600 lues pour 2) ; partiel demandé (F13b) |")
rep("| clé primaire (societe_id, id) |", "| clé primaire (societe_id, id) |")
rep("| `tableau-de-bord.md:72` ; `societe-et-etablissements.md:60` | celui de sa partie |", "| `tableau-de-bord.md:72` ; `societe-et-etablissements.md:60` | celui de sa partie, essayé sous la forme (societe_id, date_effet DESC, created_at DESC) (B19, F16) |")
rep("| période « Exercice » | `tableau-de-bord.md:75`–`76` | aucune table : point ouvert 25 |", "| période « Exercice » | `tableau-de-bord.md:75`–`76` | aucune table : point ouvert 13 ; `fins_exercice` proposée, deux dernières lignes (B21) |")
rep("| `tableau-de-bord.md:88` | unicité (societe_id, user_id, ecran) |", "| `tableau-de-bord.md:88` | unicité (societe_id, user_id, ecran) (B20) |")
rep("| `abonnements-formules.md:55` ; point ouvert 12 | celui de la garde |", "| `abonnements-formules.md:55` ; point ouvert 3 | celui de la garde |")
rep("à l'« À faire » de l'espace de la société (point ouvert 19).", "à l'« À faire » de l'espace de la société (point ouvert 4).")
# Chiffres clés et graphiques
rep("| `TvaDeLaPeriode`, filtrée par l'établissement (point ouvert 23) | societe/tva |", "| `TvaDeLaPeriode`, filtrée par l'établissement (point ouvert 6) | societe/tva |")
rep("| Meilleurs produits ; meilleurs clients (à qui voit les fiches clients) | `totaux_produits_jour`, `totaux_clients_jour` | etablissement/factures |",
    "| Meilleurs produits ; meilleurs clients (à qui voit les fiches clients) | `totaux_produits_jour`, `totaux_clients_jour` ; à l'ouverture, les dix premiers de chaque période, calculés par la base (point ouvert 16) | etablissement/factures |")
rep("| lignes des achats validés de la période, par un index, seule exception | etablissement/factures-d-achat |", "| lignes des achats validés de la période, lues par leur clé (G09b), seule exception | etablissement/factures-d-achat |")
rep("« Achats » et « Meilleurs fournisseurs » proposés à zéro (point ouvert 22).", "« Achats » et « Meilleurs fournisseurs » proposés à zéro (point ouvert 5).")
rep("Tables d'établissement, lues dans l'établissement de la session pour la seule période affichée (`vitesse-et-tables-de-totaux.md:18`, `:94`).",
    "Tables d'établissement, lues dans l'établissement de la session pour la seule période affichée (`vitesse-et-tables-de-totaux.md:18`, `:94`) ; à l'ouverture, depuis le 1er janvier de l'année précédente comparée (`tableau-de-bord.md:75`, `:87`), chacune par son unicité (essais G01 à G08 : passent, de 0,2 à 26 ms, meilleurs produits 127 ms).")
# Entrées
rep("| `totaux_a_encaisser`, nature facture, échéance avant le jour de l'établissement (paiements) ; liste : `factures_a_encaisser_idx` | unicité de la table |",
    "| `totaux_a_encaisser`, nature facture, échéance avant le jour de l'établissement (paiements) ; liste : `factures_a_encaisser_idx` | `totaux_a_encaisser_ouverts_idx`, demandé (F01) |")
rep("| `factures_statut_idx`, `statut = 'brouillon'` |", "| `factures_brouillons_idx` ; vendeur : `factures_brouillons_vendeur_idx` (F02, F03) |")
rep("| Brouillon de devis, devis envoyé à 7 jours de sa fin, devis accepté (En attente) | `devis` (devis) | à demander |", "| Brouillon de devis, devis envoyé à 7 jours de sa fin, devis accepté (En attente) | `devis` (devis) | `devis_a_suivre_idx`, demandé (F04) |")
rep("| partiel (etablissement_id, date_facture) où `piece_manquante` (`cahier/2`) ; brouillons : à demander |", "| partiel (etablissement_id, date_facture) où `piece_manquante` (`cahier/2`) ; brouillons : `factures_achat_brouillons_idx`, demandé (F05) |")
rep("| Produits en stock bas (Pour information) | `produits` (produits) | à demander |", "| Produits en stock bas (Pour information) | `produits` (produits) | `produits_stock_a_surveiller_idx`, demandé (B16) |")
rep("| partiels brouillon et don ; (etablissement_id, complet, valide_le) ; (etablissement_id, dernier_comptage_le) |", "| partiels brouillon et don ; (etablissement_id, complet, valide_le) ; (etablissement_id, dernier_comptage_le) ; première entrée en stock : première ligne de `totaux_stock_jour` (F06) |")
rep("| Avoirs non utilisés (Pour information) | `totaux_avoirs_ouverts` (avoirs) | unicité de la table |", "| Avoirs non utilisés (Pour information) | `totaux_avoirs_ouverts` (avoirs) | `totaux_avoirs_ouverts_restants_idx`, demandé (B18b) |")
rep("| Caisse à fermer ; caisses encore ouvertes (Pour information) | `clotures_caisse_personnelles`, `totaux_encaissements_jour` (les-caisses, paiements) | à demander ; point ouvert 9 |",
    "| Caisse à fermer ; caisses encore ouvertes (Pour information) | `clotures_caisse_personnelles` (les-caisses), `factures` (factures), `paiements` (paiements) ; un total du jour ne dit pas l'heure du relevé | `clotures_caisse_personnelles_derniere_idx`, `factures_vendeur_idx`, `paiements_vendeur_idx` (B05d) ; point ouvert 9 |")
rep("| etablissement/factures | point ouvert 27 |", "| etablissement/factures | point ouvert 14 |")
rep("| retenue : unicité de la table ; autres : point ouvert 27 |", "| retenue : `totaux_a_encaisser_ouverts_idx` (B14) ; autres : point ouvert 14 |")
rep("| etablissement/livre-de-police | point ouvert 27 |", "| etablissement/livre-de-police | point ouvert 14 |")
rep("| Questions de votre comptable | `questions_pieces` (cabinet/ventes-et-achats) | (societe_id, lien_id, etablissement_id, statut) |", "| Questions de votre comptable | `questions_pieces` (cabinet/ventes-et-achats) | (societe_id, lien_id, etablissement_id, statut) (F08b) |")
rep("| partiel (etablissement_id, etat, echeance) ; `bordereaux_detaxe_a_viser_idx` | qui note les preuves (`societe-et-etablissements.md:19`) | N12l | L29 (point ouvert 13) |",
    "| partiel (etablissement_id, etat, echeance) (F09, table proposée : point ouvert 15) ; `bordereaux_detaxe_a_viser_idx` (F10) | qui note les preuves (`societe-et-etablissements.md:19`) | N12l | L29 (`tableau-de-bord.md`, section 8) |")
rep("| Facture rejetée, refusée ou non transmise | `transmissions_pdp` (societe/facture-electronique) | à demander |", "| Facture rejetée, refusée ou non transmise | `factures.etat_transmission` (factures) | `factures_tri_transmission_idx` (F11) |")
rep("| partiels (etablissement_id, conteste_le), (etablissement_id, signale_le) |", "| partiels (etablissement_id, conteste_le), (etablissement_id, signale_le) ; trop-perçu : `factures_tri_restant_du_idx` (F12) |")
rep("| Demande d'une personne notée depuis une fiche | `demandes_personnes` (societe/donnees-personnelles) | (societe_id, etablissement_id) |", "| Demande d'une personne notée depuis une fiche | `demandes_personnes` (societe/donnees-personnelles) | partiel des demandes ouvertes, demandé (F13b) |")
rep("| `clients` (clients) | partiel des particuliers inactifs |", "| `clients` (clients) | partiel des particuliers inactifs (F14) ; anonymisation devenue possible : partiel demandé (F15) |")
rep("| `regimes_tva_societe` (societe/parametres-fiscaux) | celui de sa partie |", "| `regimes_tva_societe` (societe/parametres-fiscaux) | celui de sa partie (F16) |")
rep("(`ecrans.md:101`) ; cabinet : point ouvert 28 |", "(`ecrans.md:101`) ; cabinet : point ouvert 7 |")
open(f'{T}/gen/donnees-etape1.md', 'w', encoding='utf-8').write(t)
print(len(t))
