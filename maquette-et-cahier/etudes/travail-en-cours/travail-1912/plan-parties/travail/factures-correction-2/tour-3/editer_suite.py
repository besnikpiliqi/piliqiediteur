import pathlib, sys, re
S = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement')

def rep(nom, old, new, n=1):
    p = S / nom
    t = p.read_text(encoding='utf-8')
    c = t.count(old)
    if c != n:
        sys.exit(f'{nom}: {c} occurrence(s) au lieu de {n} pour : {old[:90]!r}')
    p.write_text(t.replace(old, new), encoding='utf-8')

# 1. Principal : avertissements et lots déplacés dans factures.ecrans.md ; point 23 sans « essayée »
F = 'factures.md'
AVERT = " L'entité publique sans n° d'engagement ni code service avertit sans bloquer (`documents-de-vente.md`:48) ; une vente de 10 000 € ou plus en « Objets d'occasion » avertit sans bloquer (`activites-et-limites.md`:61, E12.6) ; la vente à distance avertit à 8 000 € (`territoires-et-ventes-hors-de-france.md`:73, `isolation-espace-de-la-societe.md`:29)."
rep(F, AVERT, " Avertissements sans blocage : `factures.ecrans.md`, « Créer Facture ».")
LOTS = "- Lots qui ajoutent à ces écrans les gestes de leur partie : L22 paiements, L24 caisse, L27 envois et relances, L30 restauration, L31 hébergement, L32 chantiers, L39 factures électroniques émises, L43 objets d'occasion, L45 guichet unique, L82 lien de paiement, L95 garantie légale, L97 devis signé hors de l'établissement."
rep(F, LOTS, "- Lots qui ajoutent à ces écrans les gestes de leur partie : `factures.ecrans.md`, « Gestes ajoutés par d'autres lots ».")
rep(F, "Proposition, appliquée et essayée : il n'y entre jamais (`AjouterAuxTotauxDesVentes` saute sa fiche), ses ventes comptant dans les autres totaux.",
       "Proposition, appliquée dans l'essai, à tester en Pest sur `AjouterAuxTotauxDesVentes` : il n'y entre jamais (cette action saute sa fiche, `app:verifier-totaux` aussi), ses ventes comptant dans les autres totaux.")

E = 'factures.ecrans.md'
p = S / E
t = p.read_text(encoding='utf-8')
m = re.search(r'\n### Autres écrans et tâche des modèles\n', t)
assert m and t.count('\n### Autres écrans et tâche des modèles\n') == 1
t = t[:m.start()] + "\n- Avertissements de l'émission, sans blocage :" + AVERT + "\n" + t[m.start():]
assert t.count('\n## Familles de boutons\n') == 1
t = t.replace('\n## Familles de boutons\n', "\n### Gestes ajoutés par d'autres lots\n\n" + LOTS.replace("- Lots qui ajoutent à ces écrans les gestes de leur partie : ", "- Ils ajoutent à ces écrans les gestes de leur partie : ") + "\n\n## Familles de boutons\n")
p.write_text(t, encoding='utf-8')

# 2. Fiche totaux_clients_jour et tests
D2 = 'factures.donnees-2.md'
rep(D2, "- Le client comptoir n'y entre jamais : `AjouterAuxTotauxDesVentes` saute sa fiche (`clients.est_comptoir`), ses ventes comptant dans les trois autres tables de totaux (section 9, point 23 ; `catalogue.md`:83 ne cumule que pour un client identifié).",
        "- Le client comptoir n'y entre jamais : `AjouterAuxTotauxDesVentes` saute sa fiche (`clients.est_comptoir`), et le contrôle de la nuit (`app:verifier-totaux`) la saute aussi, sans quoi il signalerait un faux écart ; ses ventes comptent dans les trois autres tables de totaux (section 9, point 23 ; `catalogue.md`:83 ne cumule que pour un client identifié). Aucune contrainte de la base ne refuse sa ligne : l'essai remplit la table sans lui et vérifie qu'elle n'en a aucune ; le test Pest le vérifie sur `AjouterAuxTotauxDesVentes` et sur le contrôle de la nuit.")
rep(D2, "remise à zéro de la nuit, aucune ligne du client comptoir après 100 000 tickets anonymes (essayés) ;",
        "remise à zéro de la nuit (essayés) ; ticket du client comptoir émis : aucune ligne ajoutée, et le contrôle de la nuit ne signale aucun écart (section 9, point 23, en Pest) ;")

# 3. Honoraires : volumes réellement essayés ; « Client comptoir » pour un ticket
D3 = 'factures.donnees-3.md'
rep(D3, "sur 20 000 factures du client et 20 000 d'un autre : première page de 25, page suivante après l'uuid de la 25e, sans recouvrement, uuid d'une facture d'un autre dossier comme curseur : première page ;",
        "sur 20 000 factures émises au client d'un second dossier : le premier dossier n'en lit que sa seule facture ; pour le second, première page de 25, page suivante après l'uuid de la 25e, sans recouvrement ; uuid d'une facture du second dossier pris comme curseur par le premier : sa première page seulement ;")
rep(D3, "(curseur `(date_emission, id) <`, essayé sur 20 000 factures du client) |",
        "(curseur `(date_emission, id) <`, essayé sur 20 000 factures émises au client d'un dossier) |")
rep(D3, "; « Client comptoir » y met la fiche du client comptoir de l'établissement, que le sélecteur ne propose jamais (`catalogue.md`:63) ;",
        "; pour un ticket, « Client comptoir » y met la fiche du client comptoir de l'établissement, que le sélecteur ne propose jamais (`catalogue.md`:63, :64) ;")

D4 = 'factures.donnees-4.md'
rep(D4, "aucune ligne du client comptoir dans `totaux_clients_jour` après 100 000 tickets (section 9, point 23) ;",
        "`totaux_clients_jour` rempli sans le client comptoir et vérifié sans aucune de ses lignes (section 9, point 23 : l'exclusion par `AjouterAuxTotauxDesVentes` et par `app:verifier-totaux` reste à tester en Pest) ;")
rep(D4, "- `factures_honoraires_de_la_mission(p_dossier uuid, p_apres uuid)` par pages de 25 : sur 20 000 factures du client du dossier et 20 000 d'un autre client, plan `Index Scan using factures_client_idx`, condition `ROW(date_emission, id) < …`, sans tri ; page suivante après l'uuid de la 25e, sans recouvrement ; uuid d'une facture d'un autre dossier : première page ;",
        "- `factures_honoraires_de_la_mission(p_dossier uuid, p_apres uuid)` par pages de 25 : 20 000 factures émises au client d'un second dossier ; le premier dossier n'en lit que sa seule facture ; pour le second, plan `Index Scan using factures_client_idx`, condition `ROW(date_emission, id) < …`, sans tri, page suivante après l'uuid de la 25e sans recouvrement ; uuid d'une facture du second dossier pris comme curseur par le premier : sa première page seulement ;")

ECARTS = """## Écarts avec cahier/2

Comparaison colonne par colonne, nom par nom, de cahier/2 et du SQL essayé : `plan-parties/travail/factures-correction-2/tour-3/comparaison-cahier2.txt` (script `comparer_cahier2.py`), complétée à la main pour les contraintes de même nom dont l'expression change. Aucun écart ne change une décision ; chaque groupe nomme sa règle.

- Toutes les tables : `societe_id` ajouté, avec la clé composée vers l'établissement (protocole, point 2) ; `uuid` `uuidv7()` ajouté (`tables-de-la-base.md:61`), sauf aux tables de totaux (`:60`) ; `varchar(n)` devenu `text` avec une contrainte de longueur nommée, parfois plus large (`client_nom` 255, codes postaux 20 ; règles communes de `factures.donnees.md`) ; `created_at`, `updated_at` `timestamptz NOT NULL DEFAULT now()` (`tables-de-la-base.md:78`) ; non nuls, leur absence n'ayant aucun sens (`:83`) : `cree_par`, `cree_par_nom`, `note_par`, `note_par_nom`, `annulee_par`, `annulee_par_nom`, `date_document` d'une preuve (`territoires-et-ventes-hors-de-france.md:95`), `client_etabli_en_france` (`true`) ; « magasin » renommé « établissement » (`societe-et-etablissements.md`).
- Gardes d'ajout seul : les trois déclencheurs `<table>_ajout_seul_delete`, `_truncate`, `_update` de cahier/2 deviennent `<table>_ajout_seul` (BEFORE UPDATE OR DELETE) et `<table>_sans_vidage` (BEFORE TRUNCATE), sur la fonction commune `garde_ajout_seul()` (section 9, point 16 ; conservation de dix ans, `conservation-et-effacements.md`) : `preuves_operation`, `annulations_preuve_operation`, `bordereaux_detaxe`, `annulations_bordereau_detaxe`, `visas_detaxe`.
- `sequences_documents` : `type_document`, `period_key`, `prefixe` remplacés par `serie` (`^[A-Z]{1,4}$`) et `annee` (nulle pour une série sans année), numérotation continue et sans trou par série (`documents-de-vente.md`, numérotation ; fiche `sequences_documents`) ; `sequences_documents_unique` devient `sequences_documents_serie_annee_unique (etablissement_id, serie, annee)` ; `BelongsToEtablissement` au lieu de « sans scope » (protocole, point 2).
- `factures`, colonnes retirées ou changées : `devise` retirée, aucune règle ne prévoyant d'autre monnaie que l'euro (montants en centimes entiers, `prix-et-tva.md:147`) ; `client_id` nul seulement pour une vente sans fiche nominative (`factures_client_requis`, `donnees-personnelles.md:46`), le ticket anonyme visant la fiche du client comptoir (`catalogue.md`:61–64) ; `restant_du`, `total_paye`, `total_credite`, `etat_transmission` enregistrés pour les tris et les filtres (`tables-de-la-base.md:101`), « En retard » calculé, jamais enregistré.
- `factures`, colonnes ajoutées, par règle : `nature_document` (ticket, facture, facture et reçu d'acompte, `documents-de-vente.md:109`–`:112`) ; `sans_fiche_nominative` (`donnees-personnelles.md:46`) ; `lettre_mission_id` (provision d'un cabinet, `documents-de-vente.md:109`, `cabinets.md:101`) ; `facture_remplacee_id` (« Annuler et refaire », `abonnements-formules.md:39`) ; `retenue_creditee` (section 9, point 12) ; `categorie_operation`, `option_debits` (mentions du pied, `documents-de-vente.md:62` ; `prix-et-tva.md:126`) ; `mode_restauration` (`prix-et-tva.md:50`) ; `livraison_en_corse` (`prix-et-tva.md:42`) ; `travaux_urgence`, `certification_sur_la_facture`, `immeuble_adresse`, `nature_travaux` (`prix-et-tva.md:64`, `hebergement-chantiers-location.md:88`) ; `client_numero_tgca` (`territoires-et-ventes-hors-de-france.md:24`) ; `facturation_*` (`documents-de-vente.md:19`) ; `votre_reference`, `numero_engagement`, `code_service` (`documents-de-vente.md:48`) ; émetteur figé en colonnes typées `emetteur_*` et `etablissement_*` (`documents-de-vente.md:45`, `:62`), `mention_*` (`:46`) ; `jour_emission` (jour au calendrier du territoire, `outillage.md:43`, `:44`) ; `remise_sur_le_total` (`prix-et-tva.md:77`) ; `total_ttc_marge` (`tva-sur-la-marge.md:27`) ; `total_debours`, `total_taxe_sejour` (`prix-et-tva.md:80`) ; `retenue_garantie`, `retenue_payee` (`hebergement-chantiers-location.md:69`, `:75`) ; `acomptes_deduits_ttc`, `acomptes_deduits_tva` (`hebergement-chantiers-location.md:77`, `tva-exigible-et-regimes.md:39`) ; `net_a_payer` (`documents-de-vente.md:69`) ; `client_nom_recherche`, générée (`tables-de-la-base.md:106`).
- `factures`, contraintes et déclencheurs : `factures_devis_d_origine` permet `devis_accepte_le` nul avec un devis (acompte avant l'acceptation, `documents-de-vente.md:109`) ; `factures_ticket_transforme_autre` exige aussi `nature_document = 'facture'` (un ticket se transforme en facture, `documents-de-vente.md:122`) ; unicité `(facture_rectifiee_id)` limitée à l'établissement (protocole, point 2) ; `garde_documents_emis_factures` et `factures_cloture_caisse_id_figee` réunis dans `factures_document_emis` (une facture émise ne change plus, `documents-de-vente.md`) ; `garde_vente_factures` remplacé par `factures_auteur` et `factures_garde_emission`, qui permet la vente du propriétaire là où il a coché « Je vends moi-même ici » (`comptes-et-equipe.md`).
- `lignes_facture`, colonnes : `prix_unitaire_ht` devenu `prix_unitaire_ht_millioniemes` (six décimales, `prix-et-tva.md:94`) ; `montant_marge` remplacé par `base_marge` et `part_hors_marge` (`tva-sur-la-marge.md:21`, `:29`, `:30`) ; `montant_ht`, `montant_tva`, `montant_ttc` nuls dans un brouillon (`documents-de-vente.md:121`) ; `prix_unitaire_ttc`, `taux_tva`, `taux_tva_du_prix` à 0 par défaut, `remise_pourcentage` nulle sans défaut (pas de remise), `ordre` sans défaut, posé par l'action, au moins 1 (`documents-de-vente.md:121`, le brouillon ne gardant que la saisie ; `tables-de-la-base.md:83`).
- `lignes_facture`, colonnes ajoutées, par règle : `territoire_tva` (`prix-et-tva.md:41`), `pays_tva` (`guichet-unique-oss.md:15`) ; `motif_exoneration`, `mention_exoneration` (`documents-de-vente.md:69`, `territoires-et-ventes-hors-de-france.md:22`) ; `remise`, `part_remise_totale` (`prix-et-tva.md:77`), `remise_fidelite` (`catalogue.md:83`) ; `eco_contribution`, `copie_privee` (`prix-et-tva.md:77`, `:78`) ; `chiffre_affaires_ht`, `cout_sortie` (`vitesse-et-tables-de-totaux.md:23`, `:27`) ; `mode_restauration` (`prix-et-tva.md:50`) ; `travaux_logement`, `reparation_entretien`, `travaux_decennale` (`prix-et-tva.md:64`, `hebergement-chantiers-location.md:88`) ; `operation_metier` (`societe-et-etablissements.md:83`) ; `cession_bien_investissement` (`declaration-de-tva.md:63`) ; `tva_sur_prix_total` (`tva-sur-la-marge.md:33`) ; `reference_piece_debours` (`prix-et-tva.md:141`).
- `lignes_facture`, contraintes, clé et déclencheur : `lignes_facture_marge_d_un_objet` change d'expression sous le même nom : cahier/2 `(regime_tva = 'marge') = (prix_achat_objet IS NOT NULL AND montant_marge IS NOT NULL)` ; ici, une ligne normale sans prix d'achat ni base et avec `part_hors_marge` 0, une ligne sur la marge seulement d'un bien, en quantité 1 (`tva-sur-la-marge.md:29`), sans « TVA sur le prix total » (`:33`), sa base vide dans un brouillon ou égale à `GREATEST(montant_ttc - prix_achat_objet, 0)` (`:21`, `:23`) et à `montant_ht + montant_tva` ; clé vers `factures` `ON DELETE CASCADE` devenue `RESTRICT` (rien ne se supprime en cascade, règles communes de `factures.donnees.md`), la suppression d'un brouillon retirant d'abord ses lignes ; `garde_documents_emis_lignes_facture` devient `lignes_facture_document_emis`.
- `preuves_operation` : `preuves_operation_emetteur_ecrit` devient `preuves_operation_emetteur_requis` (≤ 150). `annulations_preuve_operation` : `annulations_preuve_operation_motif_ecrit` devient `annulations_preuve_operation_motif_requis` (≤ 500) (`territoires-et-ventes-hors-de-france.md:95`).
- `bordereaux_detaxe` : `facture_id` retiré, les tickets d'un bordereau étant dans `tickets_bordereau_detaxe` (découpage) ; ajoutées : `total_ttc`, `premier_ticket_le`, `dernier_ticket_le` (un ou plusieurs tickets sur trois jours calendaires au plus, leur TTC total gardé, `territoires-et-ventes-hors-de-france.md:103`) et `visa_au_plus_tard_le` (fin du troisième mois, `:105`). `annulations_bordereau_detaxe` : `note_par`, `note_par_nom` renommés `annulee_par`, `annulee_par_nom`, non nuls ; `annulations_bordereau_detaxe_numero_ecrit` devient `annulations_bordereau_detaxe_nouveau_forme` (≤ 30).
"""
p = S / D4
t = p.read_text(encoding='utf-8')
a = t.index('## Écarts avec cahier/2\n')
b = t.index('- `visas_detaxe` : `visas_detaxe_bordereau_non_annule` devient')
t = t[:a] + ECARTS + t[b:]
p.write_text(t, encoding='utf-8')
print('suite : fait')
