# Remplacements exacts (une seule occurrence chacun) : résultats de l'essai final (F10b, F15d, T1 à T5, G05, G09) et tables proposées.
import sys
B = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/'
R = {
'tableau-de-bord.donnees-2.md': [
 ("| `devis` (devis) | `devis_a_suivre_idx`, demandé (F04) |",
  "| `devis` (devis) | `devis_a_suivre_idx`, demandé (F04) |"),
 ("| Modèle répété à revoir | etablissement/factures | point ouvert 14 |",
  "| Modèle répété à revoir | `preparations_modele_repete` (factures, proposée : point ouvert 14) | `preparations_modele_repete_a_revoir_idx`, demandé (T4) |"),
 ("| taxe-de-sejour ; `totaux_a_encaisser`, nature retenue ; attestations-d-assurance ; contrats-de-location | retenue : `totaux_a_encaisser_ouverts_idx` (B14) ; autres : point ouvert 14 |",
  "| taxe-de-sejour : `periodes_taxe_sejour` ; `totaux_a_encaisser`, nature retenue, qu'une opposition notée retire (chantiers : `oppositions_retenue`, non lue ici) ; attestations-d-assurance : `attestations_assurance_etablissements`, `attestations_assurance` ; contrats-de-location : `depots_garantie`, `contrats_location` ; tables proposées (point ouvert 14) | retenue : `totaux_a_encaisser_ouverts_idx` (B14) ; taxe : `periodes_taxe_sejour_a_suivre_idx` (T1) ; attestation : unicité des désignations, puis l'attestation par sa clé (T2) ; dépôt : `depots_garantie_a_rendre_idx`, puis le contrat par sa clé (T3b), jamais par les dépôts ouverts joints aux contrats (T3) |"),
 ("| Dépôt-vente échu, somme due au déposant | etablissement/livre-de-police | point ouvert 14 |",
  "| Dépôt-vente échu, somme due au déposant | `contrats_depot`, `rachats.nature` (livre-de-police, proposées : point ouvert 14) | `contrats_depot_a_echeance_idx`, demandé (T5) |"),
 ("`bordereaux_detaxe_a_viser_idx` (F10) | qui note les preuves",
  "`bordereaux_detaxe_a_viser_idx`, visa et annulation cherchés pour chaque bordereau (F10b) | qui note les preuves"),
 ("| partiel des particuliers inactifs (F14) ; anonymisation devenue possible : partiel demandé (F15) |",
  "| partiel des particuliers inactifs (F14) ; anonymisation devenue possible : partiel demandé, puis facture ouverte et devis en cours cherchés pour chaque fiche par `factures_client_ouvertes_idx` et `devis_client_en_cours_idx`, demandés (F15d) |"),
 ("lancement `lancer-essai.sh`, code de sortie 0)",
  "lancement `lancer-essai.sh`, codes de sortie `essai.codes.txt` : psql 0, arrêt 0, espace 0, effacement 0, dossier effacé ; 76 lectures, aucun parcours complet, 17 refus attendus)"),
 ("92 000 clients, quatre ans de totaux ;",
  "92 000 clients, 36 000 bordereaux de détaxe (1 800 annulés), 26 fiches à l'anonymisation refusée et leurs 1 680 factures soldées, quatre ans de totaux ; tables proposées de point ouvert 14 en squelette, avec leur sécurité au niveau des lignes : 20 000 contrats de location, 72 000 préparations de modèles répétés, 20 000 contrats de dépôt, 48 000 désignations d'attestations dans l'établissement lu ;"),
 ("| entrées des devis, le seuil des 7 jours comparé à la lecture ; fiches à anonymiser devenues possibles | passe (F04 : 50 lignes, 7 tampons ; F15) |",
  "| entrées des devis, le seuil des 7 jours comparé à la lecture | passe (F04 : 50 lignes, 7 tampons) ; lu pour l'anonymisation devenue possible, il écarte 420 lignes (F15) : là, les deux index ci-dessous |"),
 ("(G09b : 63 696 lignes, 18,6 ms ; G09c, un mois : 3 280, 1 ms)",
  "(G09b : 63 696 lignes, 18,6 à 25 ms selon le passage ; G09c, un mois : 3 280, 1 à 1,5 ms)"),
 ("| etablissement/clients | anonymisation devenue possible | passe (F15) |",
  "| etablissement/clients | anonymisation devenue possible | passe avec les deux suivants (F15d : 26 fiches) |\n"
  "| `factures_client_ouvertes_idx ON factures (etablissement_id, client_id) WHERE restant_du > 0 OR statut = 'brouillon'` | etablissement/factures | facture due ou brouillon d'une fiche dont l'anonymisation a été refusée | passe (F15d : une recherche par fiche, 123 tampons) ; sans lui, `factures_client_idx` relit les 1 725 factures soldées de ces fiches (F15c : 1 781 tampons) ; lu par une jointure, il rend les 1 307 factures ouvertes de l'établissement (F15b) |\n"
  "| `devis_client_en_cours_idx ON devis (etablissement_id, client_id) WHERE statut IN ('brouillon', 'envoye')`, valeurs que fixe la partie | etablissement/devis | devis envoyé sans réponse ou brouillon d'une telle fiche | passe (F15d) ; par `devis_a_suivre_idx`, 65 à 420 lignes écartées (F15c, F15) |\n"
  "| `periodes_taxe_sejour_a_suivre_idx ON periodes_taxe_sejour (etablissement_id, fin) WHERE reversement_note_le IS NULL`, avec sa table | etablissement/taxe-de-sejour | état à établir, reversement en retard | passe (T1 : 2 lignes, 2 tampons) |\n"
  "| `depots_garantie_a_rendre_idx ON depots_garantie (etablissement_id, contrat_clos_le) WHERE solde_le IS NULL AND contrat_clos_le IS NOT NULL`, avec sa table et la date de clôture copiée | etablissement/contrats-de-location | dépôts à rendre | passe (T3b : 19 dépôts, contrat par sa clé, 77 tampons) ; par les dépôts ouverts joints aux contrats, 19 499 contrats relus (T3) |\n"
  "| `preparations_modele_repete_a_revoir_idx ON preparations_modele_repete (etablissement_id, date_prevue) WHERE issue = 'a_revoir' AND revue_le IS NULL`, avec sa table | etablissement/factures | modèles répétés à revoir | passe (T4 : 50 lignes, 51 tampons, sur 72 000) |\n"
  "| `contrats_depot_a_echeance_idx ON contrats_depot (etablissement_id, date_fin) WHERE clos_le IS NULL`, avec sa table | etablissement/livre-de-police | dépôts-vente arrivés à échéance | passe (T5 : 50 lignes, 43 tampons, sur 20 000) |"),
 ("`factures_client_idx`, `bordereaux_detaxe_a_viser_idx`, partiels",
  "`factures_client_idx`, `bordereaux_detaxe_a_viser_idx` avec visas et annulations par leur unicité, cherchés pour chaque bordereau (F10b : 124 bordereaux, 502 tampons ; lus par `NOT EXISTS`, la base relit les 5 253 visas et 279 annulations de l'établissement, F10), partiels"),
 ("Tables proposées (`reprises_totaux`, `fins_exercice`) : lectures B21, B22 et refus de leurs contraintes et déclencheurs essayés (partie 5 de l'essai).",
  "Tables proposées (`reprises_totaux`, `fins_exercice`) : lectures B21, B22 et refus de leurs contraintes et déclencheurs essayés (partie 5 de l'essai) ; celles du point ouvert 14 : lectures T1 à T5 (partie 4 ter), refus de leurs clés composées et contraintes (partie 5) ; attestations : unicité (etablissement_id, attestation_assurance_id) et clé de l'attestation (T2 : 8 désignations, 27 tampons)."),
 ("(G05, 127 ms) ; le classement des dix premiers par période en prend 0,65 à 1,3 s",
  "(G05, 127 à 137 ms selon le passage) ; le classement des dix premiers par période en prend 0,65 à 1,3 s (0,65 et 0,84 s au dernier passage)"),
 ("demandes d'une personne par le partiel des ouvertes ; questions du comptable sans le lien, par l'index de la règle.",
  "demandes d'une personne par le partiel des ouvertes ; questions du comptable sans le lien, par l'index de la règle ; bordereaux sans visa et fiches dont l'anonymisation devient possible, la ligne liée cherchée pour chaque bordereau ou fiche (F10b, F15d), jamais par `NOT EXISTS` sur tout l'établissement ; dépôts de garantie par la date de clôture copiée (T3b)."),
],
'tableau-de-bord.donnees.md': [
 ("| `devis_a_suivre_idx`, demandé (F04) |\n",
  "| `devis_a_suivre_idx`, demandé (F04) ; anonymisation devenue possible : `devis_client_en_cours_idx`, demandé (F15d) |\n"),
 ("anonymisation devenue possible : colonne et partiel demandés (point ouvert 15, F15) |",
  "anonymisation devenue possible : colonne et partiel demandés (point ouvert 15), avec `factures_client_ouvertes_idx` et `devis_client_en_cours_idx` (F15d) |"),
 ("visas et annulations par leur unicité (F10) |",
  "visas et annulations par leur unicité, cherchés pour chaque bordereau (F10b ; `NOT EXISTS` relit tous les visas, F10) |"),
 ("(essais G01 à G08 : passent, de 0,2 à 26 ms, meilleurs produits 127 ms)",
  "(essais G01 à G08 : passent, de 0,2 à 26 ms, meilleurs produits 127 à 137 ms)"),
],
'tableau-de-bord.md': [
 ("`tableau-de-bord.tables-proposees.json`, huit entrées :",
  "`tableau-de-bord.tables-proposees.json`, dix-huit entrées :"),
 ("`devis.uuid`) (point ouvert 15). Chaque lecture",
  "`devis.uuid`) (point ouvert 15) ; dix pour les sources sans table (point ouvert 14). Chaque lecture"),
 ("modèles répétés (factures), dépôts-vente échus (livre-de-police), aucune dans `cahier/2` ni dans le découpage. Proposition : chaque entrée vient avec la table de sa partie ; jusque-là elle ne se code pas.",
  "modèles répétés (factures), dépôts-vente échus (livre-de-police), opposition à une retenue (chantiers), aucune dans `cahier/2` ni dans le découpage. Proposition : tables et index proposés à ces parties (`tableau-de-bord.tables-proposees.json`, essais T1 à T5) ; chaque entrée vient avec eux ; jusque-là elle ne se code pas."),
 ("essais F04, F08b, F09, F12, F15) ;", "essais F04, F08b, F09, F12, F15d) ;"),
 ("108 700 lignes (G05, 127 ms)", "108 700 lignes (G05, 127 à 137 ms)"),
],
}
erreurs = 0
for f, rs in R.items():
    t = open(B + f).read()
    for a, b in rs:
        n = t.count(a)
        if n != 1:
            print('COMPTE', n, f, a[:90]); erreurs += 1
        elif a != b:
            t = t.replace(a, b)
    if '--ecrire' in sys.argv and not erreurs:
        open(B + f, 'w').write(t)
print('erreurs', erreurs)
