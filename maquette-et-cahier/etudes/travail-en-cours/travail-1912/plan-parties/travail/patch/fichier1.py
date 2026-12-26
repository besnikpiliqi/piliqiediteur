import sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
R = []
def r(a, b):
    R.append((a, b))

r("Tout le SQL de ces fiches a été essayé sur une base PostgreSQL 18 jetable (`travail/essai-factures.sql`, sortie `travail/essai-factures.sortie.txt` : toutes les instructions passent, 58 refus attendus, 16 égalités vérifiées, plans relevés sous la sécurité des lignes).",
  "Le SQL de ces fiches (tables, contraintes, déclencheurs, politiques, droits, index et requêtes d'`app:verifier-isolation`) a été essayé sur une base PostgreSQL 18 jetable : script `plan-parties/travail/essai-factures.sql`, sortie `plan-parties/travail/essai-factures.sortie.txt` (toutes les instructions passent, 65 refus attendus, 28 égalités vérifiées, dont les huit requêtes d'`app:verifier-isolation`, plans relevés sous la sécurité des lignes). Les tables des autres parties y sont des squelettes (colonnes que lisent les clés et les gardes).")

r("- Rôles : `piliqi_migrations`",
  "- Lectures hors de l'établissement actif : elles passent par la même politique de lecture, l'application ne mettant dans `piliqi.etablissements_lisibles` que les établissements que la lecture permise ouvre, et seulement les colonnes qu'elle nomme ; chaque fiche dit celles qui la concernent. Aucune ne s'ouvre depuis le panneau d'un établissement.\n- Rôles : `piliqi_migrations`")

r("- Conservation : dix ans sans purge ;",
  "- Noms des actions : ceux du code actuel quand il en a (`CreerFactureAction`, `EmettreFactureAction`, `AjouterPreuveOperationAction`, `NoterBordereauDetaxeAction`, `NoterLeVisaDuBordereauAction`, `RegulariserUneExonerationNonProuveeAction`, et pour les autres parties `EnregistrerPaiementAction`, `ContrePasserPaiementAction`, `EmettreAvoirAction`, `EnvoyerDocumentAction`, `RelancerLaTransmissionAction`) ; les autres noms de ces fichiers (`PrendreUnNumero`, `CalculerVente`, `ReporterReglement`, `NoterTransmission`, `NoterUnePreuve`, `RegistreDesTotaux` de cette partie ; ceux des autres parties) sont proposés, à fixer par la partie qui les code.\n- Conservation : dix ans sans purge ;")

r("ce qui rend la série continue et sans trou (C. com. ; `documents-de-vente.md`, « Numérotation »).",
  "ce qui rend la série continue et sans trou (`documents-de-vente.md`, « Numérotation »).")

r("`SELECT s.id FROM sequences_documents s WHERE EXISTS (SELECT 1 FROM factures f WHERE f.etablissement_id = s.etablissement_id AND split_part(f.numero,'-',1) = s.serie",
  "`SELECT s.id FROM sequences_documents s WHERE EXISTS (SELECT 1 FROM factures f WHERE f.etablissement_id = s.etablissement_id AND f.numero IS NOT NULL AND split_part(f.numero,'-',1) = s.serie")

r("| type_client | text | non nul | `factures_type_client_connu` (particulier, professionnel) | lu sur la fiche client ou « Client comptoir » | action seule |\n| client_id | bigint | nul pour un ticket | `factures_client_d_une_facture` | FK `(etablissement_id, client_id) → clients` | formulaire (relu) |",
  "| type_client | text | non nul | `factures_type_client_connu` (particulier, professionnel) | lu sur la fiche client ou « Client comptoir » | action seule |\n| sans_fiche_nominative | boolean | false | `factures_sans_fiche_nominative` (facture à un particulier, sans `client_id` ni `client_nom`) ; garde à l'émission | « Vente sans fiche nominative » (E21.4) : soins à finalité thérapeutique, dont PILIQI ne reçoit jamais l'identité du patient (`donnees-personnelles.md:46`) | formulaire |\n| client_id | bigint | nul pour un ticket ou une vente sans fiche nominative | `factures_client_d_une_facture` (une facture émise a son client, sauf `sans_fiche_nominative`) | FK `(etablissement_id, client_id) → clients` | formulaire (relu) |")

r("| date_operation_debut, date_operation_fin | date | nul | `factures_periode_de_l_operation` | « Date de la livraison ou de la prestation », « Premier jour de la prestation » | formulaire |",
  "| date_operation_fin, date_operation_debut | date | nul | `factures_periode_de_l_operation` : `date_operation_debut IS NULL OR (date_operation_fin IS NOT NULL AND date_operation_debut <= date_operation_fin)` | `date_operation_fin` : « Date de la livraison ou de la prestation », le plus souvent seule ; `date_operation_debut` : « Premier jour de la prestation », jamais sans elle (essayés) | formulaire |")

r("| client_nom … client_etabli_en_france (12 colonnes) | text, boolean | nul en brouillon | `factures_pays_forme`, `factures_identifiants_forme`, `factures_adresse_du_client` | client figé à l'émission | action seule |",
  "| client_nom (≤ 255), client_adresse (≤ 255), client_complement_adresse (≤ 255), client_code_postal (≤ 20), client_ville (≤ 100), client_pays (`^[A-Z]{2}$`), client_siren (`^[0-9]{9}$`), client_siret (`^[0-9]{14}$`), client_numero_tva (≤ 20), client_numero_tgca (≤ 30), client_identifiant_etranger (≤ 50) | text | nul en brouillon | `factures_textes_longueur`, `factures_pays_forme`, `factures_identifiants_forme`, `factures_adresse_du_client` (adresse, ville et, en France, code postal d'une facture émise, sauf ticket et vente sans fiche nominative) | client copié de sa fiche et figé à l'émission | action seule |\n| client_etabli_en_france | boolean | true | — | idem | action seule |")

r("| facturation_* , livraison_* (adresse, complément, code postal, ville, pays) | text | nul | longueurs, pays `^[A-Z]{2}$` | adresses de la vente | formulaire |",
  "| facturation_adresse, facturation_complement, livraison_adresse, livraison_complement (≤ 255) ; facturation_code_postal, livraison_code_postal (≤ 20) ; facturation_ville, livraison_ville (≤ 100) ; facturation_pays, livraison_pays (`^[A-Z]{2}$`) | text | nul | `factures_textes_longueur`, `factures_pays_forme` | adresses de la vente | formulaire |")

r("| votre_reference, numero_engagement, code_service | text | nul | longueurs | références de l'acheteur | formulaire |\n| emetteur_* (12), etablissement_nom/adresse/siret/coordonnees, mention_penalites/indemnite/escompte | text, bigint, boolean | nul en brouillon | `factures_emise_complete`, `factures_emetteur_exploitation_connue`, `factures_emetteur_capital_positif` | identité imprimée, figée à l'émission | action seule |\n| conditions_paiement, notes | text | nul | longueurs | textes du formulaire | formulaire |",
  "| votre_reference (≤ 100), numero_engagement (≤ 50), code_service (≤ 100) | text | nul | `factures_textes_longueur` | références de l'acheteur | formulaire |\n| emetteur_denomination (≤ 255), emetteur_forme_juridique (≤ 100), emetteur_siren (`^[0-9]{9}$`), emetteur_immatriculation (≤ 255), emetteur_adresse_siege (≤ 500), emetteur_numero_tva (≤ 20), emetteur_numero_tgca (≤ 30), emetteur_liquidation (≤ 500), emetteur_assurance (≤ 1000) | text | nul en brouillon | `factures_textes_longueur`, `factures_identifiants_forme`, `factures_emise_complete` | identité de la société imprimée, copiée de `societes` et figée à l'émission | action seule |\n| emetteur_capital ; emetteur_capital_variable | bigint ; boolean | nul ; false | `factures_emetteur_capital_positif` | capital en centimes, « à capital variable » | action seule |\n| emetteur_exploitation | text | 'propre' | `factures_emetteur_exploitation_connue` (propre, location_gerance, gerance_mandat) | mode d'exploitation imprimé | action seule |\n| etablissement_nom (≤ 150), etablissement_adresse (≤ 500), etablissement_siret (`^[0-9]{14}$`), etablissement_coordonnees (≤ 500), mention_penalites, mention_indemnite, mention_escompte (≤ 500 chacune) | text | nul en brouillon | `factures_textes_longueur`, `factures_identifiants_forme`, `factures_emise_complete` | établissement et mentions de paiement imprimés, figés | action seule |\n| conditions_paiement (≤ 500), notes (≤ 2000), devis_numero (≤ 40), immeuble_adresse, nature_travaux (≤ 500) | text | nul | `factures_textes_longueur` | textes du formulaire | formulaire |")

r("`factures_echeance_d_un_professionnel`, `factures_echeance_apres_emission` | instant UTC, jour au calendrier du territoire, échéance |",
  "`factures_echeance_d_un_professionnel` (toute facture émise à un professionnel, jamais un ticket : `documents-de-vente.md:105`), `factures_echeance_apres_emission` | instant UTC, jour au calendrier du territoire, échéance |")

r("| total_paye, total_credite, restant_du | bigint | 0 | `factures_restant_du_calcule` = net − payé − crédité (négatif = trop-perçu) | écrits par l'action `ReporterReglement` de cette partie, appelée dans la transaction du paiement, de la contre-passation ou de l'imputation d'un avoir | action seule |",
  "| total_paye, total_credite, restant_du | bigint | 0 | `factures_restant_du_calcule` = net − payé − crédité (négatif = trop-perçu) | écrits par l'action `ReporterReglement` de cette partie, appelée dans la transaction du paiement, de la contre-passation ou de l'imputation d'un avoir | action seule |\n| retenue_payee | bigint | 0 | `factures_retenue_payee_bornee` (0 ≤ payée ≤ `retenue_garantie`) | part encaissée de la retenue de garantie, hors `total_paye` : son paiement, un an après la réception, ne fait pas de trop-perçu (essayé sur l'exemple de `hebergement-chantiers-location.md` : 12 000,00 €, retenue 600,00 €, net 11 400,00 €) ; écrite par `ReporterReglement` | action seule |")

r("| créé, modifié | timestamptz | now() | — | — | action seule |",
  "| created_at, updated_at | timestamptz | now() | — | — | action seule |")

r("prend toutes les colonnes sauf `statut`, `total_paye`, `total_credite`, `restant_du`, `cloture_caisse_id`, `etat_transmission`, `updated_at` et les colonnes générées ;",
  "prend toutes les colonnes sauf `statut`, `total_paye`, `total_credite`, `restant_du`, `retenue_payee`, `cloture_caisse_id`, `etat_transmission`, `updated_at` et les colonnes générées ;")

r("refuse un auteur expert-comptable déclaré, un propriétaire sans « Je vends moi-même ici » dans cet établissement, un établissement sans territoire, un `jour_emission` autre que le jour de `date_emission` au fuseau du territoire, et une `date_emission` hors de [now() − 1 jour ; now() + 5 min] ;",
  "refuse un auteur expert-comptable déclaré, un propriétaire sans « Je vends moi-même ici » dans cet établissement (case de son affectation, `affectations`, partie etablissement/equipe-de-l-etablissement, colonne à nommer par elle ; l'essai la pose sur le squelette `etablissements.proprietaire_vend`), un établissement sans territoire, un `jour_emission` autre que le jour de `date_emission` au fuseau du territoire, une vente sans fiche nominative qui n'a pas que des lignes de soins exonérés, une vente de soins exonérés à un particulier qui porte sa fiche (`donnees-personnelles.md:46` ; valeur du motif `soins_therapeutiques` proposée, la liste des motifs étant aux paramètres fiscaux), et une `date_emission` hors de [now() − 1 jour ; now() + 5 min] ;")

r("  - `factures_statut_idx (etablissement_id, statut, …)`, `factures_nature_idx (etablissement_id, nature_document, …)`, `factures_vendeur_idx (etablissement_id, cree_par, …)` : filtres Statut, Nature (tuiles Factures/Tickets et leurs compteurs), Vendeur ;",
  "  - `factures_statut_idx (etablissement_id, statut, …)`, `factures_nature_idx (etablissement_id, nature_document, …)`, `factures_vendeur_idx (etablissement_id, cree_par, …)` : filtres Statut (hors « En retard »), Nature, Vendeur, et nombre des brouillons (tuile « À émettre ») ; les nombres des documents émis des tuiles se lisent dans `totaux_ventes_jour` ;")

r("  - `factures_a_encaisser_idx (etablissement_id, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL` : « À faire », tuile « En retard » à l'ouverture d'une liste filtrée ;",
  "  - `factures_a_encaisser_idx (etablissement_id, date_echeance, id) WHERE restant_du > 0 AND numero IS NOT NULL` : filtre Statut « En retard » (échéance avant le jour de l'établissement, jamais enregistré), « À faire », liste ouverte depuis la tuile « En retard » ;")

r("- RLS : lecture, ajout, modification ; suppression d'un seul brouillon (`numero IS NULL`). Droits : `SELECT, INSERT, UPDATE, DELETE`.",
  "- RLS : lecture, ajout, modification ; suppression d'un seul brouillon (`numero IS NULL`). Droits : `SELECT, INSERT, UPDATE, DELETE`. Lectures permises hors de l'établissement actif, colonnes nommées seulement : « Ventes » et « Recettes » de l'espace de la société (`isolation-espace-de-la-societe.md:39`, `:40`), « Ventes et achats » de l'expert-comptable déclaré (`:41`), nombre des factures rejetées, refusées ou non transmises (`:48`) ; pour un cabinet lié, « Ventes et achats » et « Tenue par mon cabinet » (`isolation-cabinets.md:23`, `:31`), et ses factures d'honoraires dans l'onglet « Mission » sur `factures_client_idx` (`:40`). Les nombres et restants dus des « Bonjour » et tableaux de bord se lisent dans `totaux_a_encaisser`, jamais ici (`isolation-espace-de-la-societe.md:42`, `isolation-cabinets.md:22`).")

r("`client_id`, `nature_operation`, `mode_restauration`,", "`client_id`, `sans_fiche_nominative`, `nature_operation`, `mode_restauration`,")
r("`facturation_adresse`, `facturation_complement_adresse`, `facturation_code_postal`, `facturation_ville`, `facturation_pays`, `livraison_adresse`, `livraison_complement_adresse`,",
  "`facturation_adresse`, `facturation_complement`, `facturation_code_postal`, `facturation_ville`, `facturation_pays`, `livraison_adresse`, `livraison_complement`,")

r("- `app:verifier-isolation` : requêtes communes, et :\n  - `SELECT f.id FROM factures f JOIN users u",
  "- `app:verifier-isolation` (essayées) : requêtes communes, et :\n  - `SELECT f.id FROM factures f JOIN users u")

r("- Tests (essayés en SQL, à écrire en Pest) : net à payer faux ;",
  "- Tests (essayés en SQL, à écrire en Pest) : date de la prestation seule acceptée, premier jour seul ou après elle refusé ; retenue de garantie payée sans trop-perçu, payée au-delà ou changée après émission refusée ; ticket à un professionnel émis sans échéance ; vente sans fiche nominative avec une fiche ou une ligne qui n'est pas un soin exonéré refusée, permise avec des soins seuls ; soins à un particulier avec sa fiche refusés ; net à payer faux ;")

r("- RLS : lecture, ajout, modification, suppression (celle d'un brouillon, le déclencheur refusant le reste). Droits : `SELECT, INSERT, UPDATE, DELETE`.",
  "- RLS : lecture, ajout, modification, suppression (celle d'un brouillon, le déclencheur refusant le reste). Droits : `SELECT, INSERT, UPDATE, DELETE`. Lectures permises hors de l'établissement actif : celles de `factures` qui montrent les pièces (`isolation-espace-de-la-societe.md:41`, `isolation-cabinets.md:23`, `:31`) ; la TVA sur la marge et l'e-reporting de l'espace de la société se lisent dans `totaux_ventes_taux_jour`, jamais ici (`isolation-espace-de-la-societe.md:44`, `:47`).")

r("| motif_exoneration, mention_exoneration | text | nul | `lignes_facture_exoneration_motivee` (TVA nulle) | motif déclaré et sa mention figée | formulaire (motif) |",
  "| motif_exoneration (≤ 40), mention_exoneration (≤ 255) | text | nul | `lignes_facture_exoneration_motivee` (TVA nulle) | motif déclaré et sa mention figée ; `soins_therapeutiques` pour les soins (proposé) | formulaire (motif) |")

r("- `app:verifier-isolation` : requêtes communes, et `SELECT l.id FROM lignes_facture l JOIN factures f",
  "- `app:verifier-isolation` (essayées) : requêtes communes, et `SELECT l.id FROM lignes_facture l JOIN factures f")

for a, b in R:
    n = t.count(a)
    if n != 1:
        print('ECHEC', n, a[:90]); sys.exit(1)
    t = t.replace(a, b)
open(dst, 'w', encoding='utf-8').write(t)
print(len(t))
