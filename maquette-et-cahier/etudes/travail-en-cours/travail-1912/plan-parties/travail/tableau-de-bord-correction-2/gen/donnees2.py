T = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/tableau-de-bord-correction-2'
S = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement'
t = open(f'{T}/gen/donnees-etape1.md', encoding='utf-8').read()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:90], t.count(old))
    t = t.replace(old, new)
# Champs des écrans
rep("| État des caisses | relevés et encaissements du jour par vendeur | point ouvert 9 |", "| État des caisses | dernier relevé de chaque vendeur affecté, puis vente ou encaissement postérieur | `clotures_caisse_personnelles_derniere_idx`, `factures_vendeur_idx`, `paiements_vendeur_idx` (B05d) ; point ouvert 9 |")
rep("| Dernières ventes | `factures` | `factures_liste_idx` (vendeur : `factures_vendeur_idx`), six lignes |", "| Dernières ventes | `factures` émises (`date_emission IS NOT NULL`) | `factures_liste_idx` (vendeur : `factures_vendeur_idx`), six lignes (B08, B09) |")
rep("| `totaux_a_encaisser`, nature facture ; lignes : `factures` | unicité ; `factures_a_encaisser_idx` |", "| `totaux_a_encaisser`, nature facture, non soldées ; lignes : `factures` | `totaux_a_encaisser_ouverts_idx` (B10c, B11c) ; `factures_a_encaisser_idx`, vendeur `factures_a_encaisser_vendeur_idx` (B12, B13d) |")
rep("| `totaux_a_encaisser`, nature retenue | unicité ; échue calculée à la lecture |", "| `totaux_a_encaisser`, nature retenue, non soldées | `totaux_a_encaisser_ouverts_idx` (B14) ; échue calculée à la lecture |")
rep("| unicité (etablissement_id, jour) |", "| unicité (etablissement_id, jour) (B15) |")
rep("| compte et liste sur `produits_stock_a_surveiller_idx` (à demander) |", "| compte et liste sur `produits_stock_a_surveiller_idx`, demandé (B16, B17) |")
rep("| Avoirs non utilisés : nombre et montant | `totaux_avoirs_ouverts` | unicité |", "| Avoirs non utilisés : nombre et montant | `totaux_avoirs_ouverts` non soldés | `totaux_avoirs_ouverts_restants_idx`, demandé (B18b) |")
rep("| fin de l'exercice en cours gardée (`caisse-et-clotures.md:95`) | point ouvert 25 |", "| fin de l'exercice en cours gardée (`caisse-et-clotures.md:95`) | point ouvert 13 (B21) |")
rep("| trace de la vérification de chaque nuit (L91) | `vitesse-et-tables-de-totaux.md:19` ; point ouvert 24 |", "| `EtatDesTotaux`, sur la trace de chaque reprise (L91) | `vitesse-et-tables-de-totaux.md:19` ; point ouvert 12 (B22) |")
rep("partiel des particuliers inactifs ; compte par l'index des documents du client ; « cochées » dans le navigateur |", "partiel des particuliers inactifs (F14) ; compte par `factures_client_idx` (F14) ; « cochées » dans le navigateur |")
rep("| `questions_pieces`, `factures_achat` | (societe_id, lien_id, etablissement_id, statut) |\n", "| `questions_pieces`, `factures_achat` | (societe_id, lien_id, etablissement_id, statut), sans le lien par le saut de PostgreSQL 18 (N15.5) |\n")
rep("| partiel (etablissement_id, etat, echeance) ; `bordereaux_detaxe_a_viser_idx` ; filtres dans le navigateur |", "| partiel (etablissement_id, etat, echeance) (F09) ; `bordereaux_detaxe_a_viser_idx` (F10) ; filtres dans le navigateur |")
# Index à demander : résultat de l'essai
i = t.index('## Index à demander\n'); j = t.index('## Champs des écrans\n')
index = """## Index à demander et essai

Essai sur une grappe PostgreSQL 18 en mémoire (`plan-parties/travail/tableau-de-bord-correction-2/` : `essai.sql`, sortie `essai.sortie.txt`, résumé `essai.resume.txt`, lancement `lancer-essai.sh`, code de sortie 0) : squelettes des tables lues d'après la fiche de leur partie (`factures.donnees*.md`) ou `cahier/2`, tables de totaux sans fiche d'après `vitesse-et-tables-de-totaux.md:22`–`35` ; 3 sociétés et 5 établissements (un d'un cabinet), plus 3 000 sociétés pour le volume des petites tables ; 415 340 documents (250 300 dans l'établissement lu), 199 200 paiements, 384 000 lignes d'achat, 35 000 produits, 92 000 clients, quatre ans de totaux ; chaque lecture `EXPLAIN (ANALYZE, BUFFERS)` sous le rôle de PILIQI (`NOBYPASSRLS`), sécurité au niveau des lignes et contexte de la session posés, sans `enable_seqscan`. Une lecture passe quand elle suit son index et ne lit que ce qu'elle montre, ou ce qui reste à faire ; « relit l'historique » est un échec.

Prédicats sans date ni fonction variable ; chaque partie propriétaire crée son index dans son lot (point ouvert 10) :

| Index demandé | Partie | Lectures | Essai |
|---|---|---|---|
| `produits_stock_a_surveiller_idx ON produits (etablissement_id, stock_quantite) WHERE suivi_stock AND deleted_at IS NULL AND stock_quantite <= seuil_alerte` | etablissement/produits | sous le seuil, en rupture (stock négatif) sur le même index, `seuil_alerte` étant ≥ 0 et jamais vide, cinq plus bas | passe (B16 : 218 entrées, 2 tampons ; B17) si la requête répète tout le prédicat ; sinon 18 200 lignes relues (B16b) |
| `devis_a_suivre_idx ON devis (etablissement_id, statut, date_validite) WHERE statut IN ('brouillon', 'envoye', 'accepte')`, valeurs que fixe la partie | etablissement/devis | entrées des devis, le seuil des 7 jours comparé à la lecture ; fiches à anonymiser devenues possibles | passe (F04 : 50 lignes, 7 tampons ; F15) |
| `clotures_caisse_personnelles_derniere_idx ON clotures_caisse_personnelles (etablissement_id, vendeur_id, jusqu_au DESC)` | etablissement/les-caisses | dernier relevé de chaque vendeur affecté | passe (B05d : une entrée par vendeur) ; `DISTINCT ON` relit tout (B05b : 9 945) |
| `paiements_vendeur_idx ON paiements (etablissement_id, cree_par, created_at DESC)` | etablissement/paiements | encaissement après le dernier relevé | passe (B05d) avec `created_at > jusqu_au` comparé sans `coalesce` et le cas sans relevé à part ; avec `coalesce`, la date reste un filtre et une caisse fermée relit tout l'historique du vendeur (B05c : 31 287 ventes, 15 000 encaissements) |
| `factures_achat_validees_idx ON factures_achat (etablissement_id, date_validation) WHERE statut = 'validee'` et `lignes_achat_facture_idx ON lignes_achat (etablissement_id, facture_achat_id, produit_id)` | etablissement/factures-d-achat | écart des prix d'achat (mois, 12 mois) | passe lu en deux temps : achats de la période, puis leurs lignes par `facture_achat_id = ANY` (G09b : 63 696 lignes, 18,6 ms ; G09c, un mois : 3 280, 1 ms) ; une jointure relit les 240 000 lignes de l'établissement (G09) |
| `factures_achat_brouillons_idx ON factures_achat (etablissement_id) WHERE statut = 'brouillon'` | etablissement/factures-d-achat | brouillons d'achat | passe (F05) |
| `totaux_a_encaisser_ouverts_idx ON totaux_a_encaisser (etablissement_id, nature, vendeur_id, jour_echeance) INCLUDE (nombre, restant_du, dont_contre_passe) WHERE nombre > 0` | etablissement/paiements | factures et retenues à encaisser, d'un vendeur ou de l'équipe, en retard, ancienneté | passe (B10c : 677 lignes ouvertes au lieu de 11 616 par l'unicité, B10 ; B11c vendeur ; F01, B14, G08) ; avec le vendeur en `INCLUDE` seulement, 594 lignes filtrées (B11) |
| `totaux_avoirs_ouverts_restants_idx ON totaux_avoirs_ouverts (etablissement_id) INCLUDE (nombre, montant_restant) WHERE montant_restant > 0` | etablissement/avoirs | avoirs non utilisés | passe (B18b : 200 au lieu de 6 000, B18) |
| `factures_a_encaisser_vendeur_idx ON factures (etablissement_id, cree_par, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL` | etablissement/factures | lignes à encaisser d'un vendeur | passe (B13c, B13d) ; sans lui, filtre sur les factures ouvertes de l'établissement (B13) |
| `demandes_personnes_ouvertes_etablissement_idx ON demandes_personnes (societe_id, etablissement_id, echeance_le) WHERE etat IN ('transmise', 'recue', 'prolongee')` | societe/donnees-personnelles | demandes notées depuis une fiche de l'établissement | passe (F13b : 2 lignes) ; l'index (societe_id, etablissement_id) de `cahier/2` relit les demandes closes (F13 : 1 600) |
| `clients_anonymisation_refusee_idx ON clients (etablissement_id, anonymisation_refusee_le) WHERE anonymisation_refusee_le IS NOT NULL AND anonymise_le IS NULL`, avec sa colonne | etablissement/clients | anonymisation devenue possible | passe (F15) |
| `etats_preuve_facture_a_suivre_idx ON etats_preuve_facture (etablissement_id, etat, echeance) WHERE etat IN ('a_fournir', 'incomplete')`, avec sa table | etablissement/factures | preuves à suivre, N7.5 | passe (F09 : 169 entrées, 2 tampons) |

Plus demandé : `transmissions_pdp_a_suivre_idx ON transmissions_pdp (etablissement_id, statut_maj_le) WHERE direction` émise `AND statut IN` (rejetée, refusée, non transmise), à societe/facture-electronique, l'état se lisant sur `factures.etat_transmission` (F11) ; un index de `questions_pieces` à côté de celui de la règle (F08b : celui de la règle suffit, par le saut sur `lien_id`).

Index existants qui passent (fiche de leur partie ou `cahier/2`) : unicités des tables de totaux (B01 à B07, B15, G01 à G07), `factures_liste_idx`, `factures_vendeur_idx`, `factures_brouillons_idx`, `factures_brouillons_vendeur_idx`, `factures_a_encaisser_idx`, `factures_tri_transmission_idx`, `factures_tri_restant_du_idx`, `factures_client_idx`, `bordereaux_detaxe_a_viser_idx`, partiels de `fiches_stock`, `clients`, `factures_achat`, `paiements_en_ligne`, `remboursements_signales` (F06, F12, F14), unicité de `preferences_tableau_de_bord` (B20), index de la règle de `questions_pieces` (F08b, N15.5). Tables proposées (`reprises_totaux`, `fins_exercice`) : lectures B21, B22 et refus de leurs contraintes et déclencheurs essayés (partie 5 de l'essai).

À mesurer de nouveau en L29 : les meilleurs produits lisent 108 700 lignes de `totaux_produits_jour` à l'ouverture (G05, 127 ms) ; le classement des dix premiers par période en prend 0,65 à 1,3 s sur des données où 20 000 produits se vendent rarement (G05b, G05c) ; point ouvert 16.

"""
t = t[:i] + index + t[j:]
# coupe : « Entrées », « Index à demander et essai » et « Champs des écrans » vont dans donnees-2
k = t.index("## Entrées de l'« À faire » et de l'« À surveiller »\n")
un, deux = t[:k], t[k:]
un = un.replace("Annexe de `tableau-de-bord.md`, sections 3 et 4.", "Annexe de `tableau-de-bord.md`, sections 3 à 5 ; la suite (entrées de l'« À faire », index à demander et essai, champs des écrans) est dans `tableau-de-bord.donnees-2.md`.", 1)
deux = ("# Tableau de bord de l'établissement · données, suite\n\nSuite de `tableau-de-bord.donnees.md` (portée et lecteurs, tables lues : là). Les codes B, G, F et N15.5 entre parenthèses renvoient aux lectures de l'essai ci-dessous.\n\n" + deux)
open(f'{S}/tableau-de-bord.donnees.md', 'w', encoding='utf-8').write(un)
open(f'{S}/tableau-de-bord.donnees-2.md', 'w', encoding='utf-8').write(deux)
print(len(un), len(deux))
