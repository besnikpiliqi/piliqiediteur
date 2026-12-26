import sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
R = []
def r(a, b): R.append((a, b))

r("`preuves_operation_type_connu` (18 types : mrn, dau_vise, cn23, transport_destination, declaration_importation, document_surveillance, document_accise, …)",
  "`preuves_operation_type_connu` (18 types : mrn, dau_vise, cn23, transport_destination, declaration_importation, document_surveillance, document_accise, cmr, connaissement, lta, facture_transporteur, assurance_transport, paiement_transport, document_officiel, recepisse_entreposage, declaration_acquereur, document_transport, document_debarquement)")

r("- RLS : lecture et ajout. Droits : `SELECT, INSERT`. Tout se fige à l'ajout ; une erreur s'annule par `annulations_preuve_operation`. Conservation dix ans.",
  "- RLS : lecture et ajout. Droits : `SELECT, INSERT`. Lecture permise hors de l'établissement actif : avec la facture qu'elle prouve, dans « Ventes et achats » (`isolation-espace-de-la-societe.md:41`, `isolation-cabinets.md:23`). Tout se fige à l'ajout ; une erreur s'annule par `annulations_preuve_operation`. Conservation dix ans.")

r("- `app:verifier-isolation` : communes ; même requête par `preuve_operation_id` et par auteur.",
  "- `app:verifier-isolation` (essayées) : communes ; `SELECT a.id FROM annulations_preuve_operation a JOIN preuves_operation p ON p.id = a.preuve_operation_id WHERE p.etablissement_id <> a.etablissement_id;` ; `SELECT a.id FROM annulations_preuve_operation a JOIN users u ON u.id = a.annulee_par WHERE u.societe_id <> a.societe_id OR u.role_societe = 'expert_comptable';`.")

r("- Modèle : `BordereauDetaxe`, `$fillable = ['numero']`.\n",
  "- Modèle : `BordereauDetaxe`, `$fillable = ['numero']`.\n- `app:verifier-isolation` (essayée) : communes ; `SELECT b.id FROM bordereaux_detaxe b JOIN users u ON u.id = b.note_par WHERE u.societe_id <> b.societe_id OR u.role_societe = 'expert_comptable';`.\n")

r("Ajout seul. Droits `SELECT, INSERT`. Action seule. Modèle `TicketBordereauDetaxe`, `$fillable = []`.",
  "Ajout seul. Droits `SELECT, INSERT`. Action seule. Modèle `TicketBordereauDetaxe`, `$fillable = []`.\n- `app:verifier-isolation` (essayées) : communes ; `SELECT t.id FROM tickets_bordereau_detaxe t JOIN bordereaux_detaxe b ON b.id = t.bordereau_detaxe_id WHERE b.etablissement_id <> t.etablissement_id;` ; `SELECT t.id FROM tickets_bordereau_detaxe t JOIN factures f ON f.id = t.facture_id WHERE f.etablissement_id <> t.etablissement_id OR f.nature_document <> 'ticket';`.\n- Tests : une facture au lieu d'un ticket, un ticket dans deux bordereaux non annulés, une clôture de B (essayés) ; un ticket non entièrement payé ; un ticket repris dans un nouveau bordereau après l'annulation du premier (permis) ; concurrence : deux bordereaux du même ticket en même temps, un seul passe (verrou du ticket).")

r("- Tests : deuxième annulation ; date avant le premier ticket ou future ; concurrence : visa et annulation du même bordereau en même temps (un seul ordre, sous le verrou des tickets).",
  "- `app:verifier-isolation` (essayées) : communes ; `SELECT a.id FROM annulations_bordereau_detaxe a JOIN bordereaux_detaxe b ON b.id = a.bordereau_detaxe_id WHERE b.etablissement_id <> a.etablissement_id;` ; même requête d'auteur par `annulee_par`.\n- Tests : deuxième annulation ; date avant le premier ticket ou future ; concurrence : visa et annulation du même bordereau en même temps (un seul ordre, sous le verrou des tickets).")

r("- Tests : visa futur, deuxième visa, visa d'un bordereau annulé (essayés), hors délai ; concurrence : deux visas simultanés, un seul.",
  "- `app:verifier-isolation` (essayées) : communes ; `SELECT v.id FROM visas_detaxe v JOIN bordereaux_detaxe b ON b.id = v.bordereau_detaxe_id WHERE b.etablissement_id <> v.etablissement_id;` ; même requête d'auteur par `note_par`.\n- Tests : visa futur, deuxième visa, visa d'un bordereau annulé (essayés), hors délai ; concurrence : deux visas simultanés, un seul.")

r("- `app:verifier-isolation` : communes ; `SELECT t.id FROM totaux_ventes_jour t JOIN users u ON u.id = t.vendeur_id WHERE u.societe_id <> t.societe_id;`.",
  "- `app:verifier-isolation` (essayée) : communes ; `SELECT t.id FROM totaux_ventes_jour t JOIN users u ON u.id = t.vendeur_id WHERE u.societe_id <> t.societe_id;`.")

r("- RLS, droits, modèle (`TotalVentesTauxJour`, `$fillable = []`) : comme ci-dessus.",
  "- RLS, droits, modèle (`TotalVentesTauxJour`, `$fillable = []`) : comme ci-dessus. Lectures permises hors de l'établissement actif, par qui voit la TVA de la société : TVA sur la marge de chaque mois et de chaque taux (`isolation-espace-de-la-societe.md:44`), journées d'e-reporting réunies par période du SIREN (`:47`), sans client ni document. `app:verifier-isolation` : communes.")

r("- RLS, droits, modèle `TotalProduitsJour` : comme ci-dessus. `app:verifier-isolation` : communes et `SELECT t.id FROM totaux_produits_jour t JOIN produits p ON p.id = t.produit_id WHERE p.etablissement_id <> t.etablissement_id;`.",
  "- RLS, droits, modèle `TotalProduitsJour` : comme ci-dessus. `app:verifier-isolation` (essayée) : communes et `SELECT t.id FROM totaux_produits_jour t JOIN produits p ON p.id = t.produit_id WHERE p.etablissement_id <> t.etablissement_id;`.\n- Tests : addition de deux ventes du même produit, produit de B refusé, suppression refusée (essayés) ; retour d'un article par un avoir (quantité et HT retranchés) ; vérification de la nuit ; concurrence : deux ventes du même produit le même jour, somme exacte.")

r("- RLS, droits, modèle `TotalClientsJour` : comme ci-dessus. Tests : client de B refusé, suppression refusée, remise à zéro de la nuit (essayés).",
  "- RLS, droits, modèle `TotalClientsJour` : comme ci-dessus. `app:verifier-isolation` (essayée) : communes et `SELECT t.id FROM totaux_clients_jour t JOIN clients c ON c.id = t.client_id WHERE c.etablissement_id <> t.etablissement_id;`.\n- Tests : client de B refusé, suppression refusée, remise à zéro de la nuit (essayés) ; avoir qui retranche ; concurrence : deux factures du même client le même jour, somme exacte.")

r("- Droits : aucun pour `piliqi_app` (lecture et écriture directe refusées, essayé) ; politiques `TO piliqi_migrations` ; `SELECT` pour `piliqi_controle`.",
  "- Droits : aucun pour `piliqi_app` (lecture et écriture directe refusées, essayé) ; politiques `TO piliqi_migrations` ; `SELECT` pour `piliqi_controle`.\n- `app:verifier-isolation` (essayées) : communes ; `SELECT 1 WHERE has_table_privilege('piliqi_app', 'totaux_factures_jour', 'SELECT') OR has_table_privilege('piliqi_app', 'totaux_factures_jour', 'INSERT');` ; et, pour la version (a), la même requête de société que les tables de la société.\n- Tests : une facture comptée, un ticket non compté, lecture et écriture directes refusées à PILIQI (essayés) ; facture d'acompte et reçu non comptés ; nombre qui baisse et suppression refusés ; facture reçue « À attribuer » comptée sur la ligne sans établissement ; brouillon supprimé non compté ; concurrence : deux émissions le même jour dans deux établissements, nombre exact par établissement.")

for a, b in R:
    n = t.count(a)
    if n != 1:
        print('ECHEC', n, a[:90]); sys.exit(1)
    t = t.replace(a, b)
open(dst, 'w', encoding='utf-8').write(t)
print(len(t))
