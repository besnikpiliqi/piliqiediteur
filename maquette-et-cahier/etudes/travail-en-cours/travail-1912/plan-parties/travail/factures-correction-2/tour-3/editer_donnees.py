import pathlib, sys
S = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement')

def rep(nom, old, new, n=1):
    p = S / nom
    t = p.read_text(encoding='utf-8')
    c = t.count(old)
    if c != n:
        sys.exit(f'{nom}: {c} occurrence(s) au lieu de {n} pour : {old[:90]!r}')
    p.write_text(t.replace(old, new), encoding='utf-8')

def ligne(nom, debut, new):
    p = S / nom
    lignes = p.read_text(encoding='utf-8').split('\n')
    idx = [i for i, l in enumerate(lignes) if l.startswith(debut)]
    if len(idx) != 1:
        sys.exit(f'{nom}: {len(idx)} ligne(s) commençant par {debut[:80]!r}')
    lignes[idx[0]] = new
    p.write_text('\n'.join(lignes), encoding='utf-8')

D = 'factures.donnees.md'
rep(D, "`jour_de_l_etablissement(etablissement_id)` (jour au calendrier du territoire, `fuseau_du_territoire`)",
       "`jour_de_l_etablissement(etablissement_id)` (jour au calendrier du territoire, par `fuseau_du_territoire(text)`, fonction de commun/tables-de-la-base)")
ligne(D, "- Noms des actions : ceux du code actuel quand il en a",
      "- Noms des actions : ceux du code actuel quand il en a. Actions internes de cette partie, qu'aucune autre partie n'appelle, donc hors de « Noms partagés » : `AjouterPreuveOperationAction` (et l'annulation d'une preuve), `NoterBordereauDetaxeAction`, `NoterLeVisaDuBordereauAction`, `RegulariserUneExonerationNonProuveeAction` (noms du code actuel) et `AnnulerEtRefaire` (proposé). Les noms qu'une autre partie appelle ici (`CreerFactureAction`, `EmettreFactureAction`, `PrendreUnNumero`, `CalculerVente`, `ReporterReglement`, `NoterTransmission`, `AjouterAuxTotauxDesVentes`, `LireLesTotauxDesVentes`…) et ceux que cette partie prend à une autre (`EnregistrerPaiementAction`, `ContrePasserPaiementAction`, `EmettreAvoirAction`, `EnvoyerDocumentAction`, `RelancerLaTransmissionAction`, `TvaDeLaPeriode`, `fuseau_du_territoire`…) sont dans `factures.md`, « Noms partagés » ; ceux qui manquent au registre sont demandés par `factures.noms.tsv`.")
ligne(D, "- Écarts avec cahier/2, sans changer aucune décision :",
      "- Écarts avec cahier/2, sans changer aucune décision, chacun avec sa règle, table par table : `factures.donnees-4.md`, « Écarts avec cahier/2 ».")
rep(D, "| type_client | text | non nul | `factures_type_client_connu` (particulier, professionnel) | lu sur la fiche client ou « Client comptoir » | action seule |",
       "| type_client | text | non nul | `factures_type_client_connu` (particulier, professionnel) | lu sur la fiche du client, celle du client comptoir comprise | action seule |")
rep(D, "| client_id | bigint | nul pour un ticket ou une vente sans fiche nominative | `factures_client_d_une_facture` (une facture émise a son client, sauf `sans_fiche_nominative`) | FK `(etablissement_id, client_id) → clients` | formulaire (relu) |",
       "| client_id | bigint | nul seulement pour une vente sans fiche nominative | `factures_client_requis` (`sans_fiche_nominative OR client_id IS NOT NULL`) ; `factures_client_d_une_facture` (un document émis porte `client_nom`, sauf `sans_fiche_nominative`) | FK `factures_client_fk (etablissement_id, client_id) → clients` ; un ticket anonyme vise la fiche du client comptoir de l'établissement (`catalogue.md`:61–64, `comptabilite.md`:62), et « Client comptoir » est copié dans `client_nom` à l'émission | formulaire (relu) ; bouton « Client comptoir » |")
rep(D, "`date_operation_debut IS NULL OR (date_operation_fin IS NOT NULL AND date_operation_debut <= date_operation_fin)` | `date_operation_fin` : « Date de la livraison ou de la prestation », le plus souvent seule ; `date_operation_debut` : « Premier jour de la prestation », jamais sans elle (essayés)",
       "`date_operation_debut IS NULL OR (date_operation_fin IS NOT NULL AND date_operation_debut < date_operation_fin)` (cahier/2) | `date_operation_fin` : « Date de la livraison ou de la prestation », le plus souvent seule ; `date_operation_debut` : « Premier jour de la prestation », jamais sans elle, ni le même jour, une période étant faite de plusieurs jours (`documents-de-vente.md`:40) (essayés)")
rep(D, "une vente de soins exonérés à un particulier qui porte sa fiche (`donnees-personnelles.md:46` ;",
       "une vente de soins exonérés à un particulier qui porte sa fiche, la fiche du client comptoir n'étant pas la sienne (`donnees-personnelles.md:46` ;")
rep(D, "l'émission appelle `CompterFacture` de societe/fonctions-et-options (`factures.donnees-2.md`).",
       "l'émission appelle `CompterFacture` de societe/fonctions-et-options (`factures.donnees-3.md`, « Compte des factures »).")
rep(D, "`factures_lecture_honoraires_mission` et `factures_recherche_par_nom` (`factures.donnees-2.md`).",
       "`factures_lecture_honoraires_mission` et `factures_recherche_par_nom` (`factures.donnees-3.md`, « Fonctions de lecture hors portée »).")
rep(D, "- Tests (essayés en SQL, à écrire en Pest) : date de la prestation seule acceptée, premier jour seul ou après elle refusé ;",
       "- Tests (essayés en SQL, à écrire en Pest) : date de la prestation seule acceptée, premier jour seul, le même jour qu'elle ou après elle refusé, la veille accepté ; ticket sans fiche refusé (`factures_client_requis`), ticket du client comptoir émis sans `client_nom` refusé, émis « Client comptoir » accepté ; soins exonérés au client comptoir acceptés ; client comptoir d'un autre établissement refusé (`factures_client_fk`) ;")

D2 = 'factures.donnees-2.md'
rep(D2, "écrite par l'action `NoterUnePreuve` de cette partie,",
        "écrite par l'action `AjouterPreuveOperationAction` de cette partie et par l'annulation d'une preuve,")
rep(D2, "(essayé sur 2 000 bordereaux : sans tri, visa et annulation écartés par leurs uniques)",
        "(essayé sur 2 000 bordereaux, dont 1 500 visés et 100 annulés : plan sur cet index et sur les uniques `visas_detaxe_un_par_bordereau` et `annulations_bordereau_detaxe_une_par_bordereau`, qui écartent visa et annulation, sans tri ni parcours de table ; aucun bordereau visé ou annulé rendu)")
rep(D2, "- Modèle : `TotalClientsJour`, `BelongsToEtablissement`, `$fillable = []` (écrit par `AjouterAuxTotauxDesVentes`).",
        "- Le client comptoir n'y entre jamais : `AjouterAuxTotauxDesVentes` saute sa fiche (`clients.est_comptoir`), ses ventes comptant dans les trois autres tables de totaux (section 9, point 23 ; `catalogue.md`:83 ne cumule que pour un client identifié).\n"
        "- Modèle : `TotalClientsJour`, `BelongsToEtablissement`, `$fillable = []` (écrit par `AjouterAuxTotauxDesVentes`).")
rep(D2, "- Tests : client de B refusé, suppression refusée, remise à zéro de la nuit (essayés) ; avoir qui retranche ;",
        "- Tests : client de B refusé, suppression refusée, remise à zéro de la nuit, aucune ligne du client comptoir après 100 000 tickets anonymes (essayés) ; avoir qui retranche ;")

D3 = 'factures.donnees-3.md'
rep(D3, "| `factures_honoraires_de_la_mission(p_dossier uuid)` | `:40` | établissement de facturation et fiche client du dossier, société du contexte (le cabinet) ; propriétaire, signataire, chef de mission | uuid, numero, jour_emission, total_ttc, restant_du, date_echeance (retard calculé à la lecture) | `factures_client_idx` |",
        "| `factures_honoraires_de_la_mission(p_dossier uuid, p_apres uuid DEFAULT NULL)` | `:40` | établissement de facturation et fiche client du dossier, société du contexte (le cabinet) ; propriétaire, signataire, chef de mission ; pages de 25, les plus récentes d'abord, après la facture d'uuid `p_apres` (jamais un `id`) ; un uuid qui n'est pas une facture du dossier rend la première page | uuid, numero, jour_emission, total_ttc, restant_du, date_echeance (retard calculé à la lecture) | `factures_client_idx`, lu dans son ordre, sans tri (curseur `(date_emission, id) <`, essayé sur 20 000 factures du client) |")
rep(D3, "honoraires : la seule facture émise au client du dossier (ni l'autre client, ni le brouillon d'acompte), pour le propriétaire et le chef de mission, rien pour l'assistant ni hors de l'équipe ;",
        "honoraires : la seule facture émise au client du dossier (ni l'autre client, ni le brouillon d'acompte), pour le propriétaire et le chef de mission, rien pour l'assistant ni hors de l'équipe ; sur 20 000 factures du client et 20 000 d'un autre : première page de 25, page suivante après l'uuid de la 25e, sans recouvrement, uuid d'une facture d'un autre dossier comme curseur : première page ;")
rep(D3, "- Les fonctions prises (« Paiement par lien » pour « Payer en ligne », « Devis en ligne » pour l'envoi du devis d'origine) se lisent dans l'établissement par la garde commune,",
        "- La fonction prise ici (« Paiement par lien » pour « Lien de paiement » et « Payer en ligne » ; « Devis en ligne » garde l'envoi du devis, geste de etablissement/devis qu'aucun bouton d'ici ne fait : `factures.ecrans.md`, « Fonctions et forfait ») se lit dans l'établissement par la garde commune,")
rep(D3, "| clients | etablissement/clients | nom, adresses, SIREN, SIRET, n° de TVA, n° TGCA, pays, type, conditions et échéance | établissement actif |",
        "| clients | etablissement/clients | nom, adresses, SIREN, SIRET, n° de TVA, n° TGCA, pays, type, conditions et échéance ; `est_comptoir` (fiche du client comptoir, une par établissement, `clients_comptoir_unique` : ticket anonyme, jamais dans `totaux_clients_jour`) | établissement actif |")
rep(D3, "| chantiers, séjours, hébergements, attestations d'assurance | etablissement/chantiers, etablissement/sejours-en-cours, etablissement/taxe-de-sejour, etablissement/attestations-d-assurance (tables proposées) |",
        "| chantiers, séjours, hébergements, attestations d'assurance | etablissement/chantiers, etablissement/sejours-en-cours, etablissement/taxe-de-sejour, societe/identite (attestations, qui les dépose ; etablissement/attestations-d-assurance les lit) (tables proposées) |")
rep(D3, "`client_nom` (« Client comptoir » si nul pour un ticket, « Vente sans fiche nominative » si `sans_fiche_nominative`)",
        "`client_nom` (« Client comptoir », copié de la fiche du client comptoir, pour un ticket anonyme ; « Vente sans fiche nominative » si `sans_fiche_nominative`)")
rep(D3, "| `client_id` (relu dans l'établissement actif) ; nul pour un ticket |",
        "| `client_id` (relu dans l'établissement actif) ; « Client comptoir » y met la fiche du client comptoir de l'établissement, que le sélecteur ne propose jamais (`catalogue.md`:63) ; nul seulement pour une vente sans fiche nominative (`factures_client_requis`) |")
rep(D3, "(onglets Tous, Actifs, Suspendus, Arrêtés, tri « Prochaine date »)",
        "(onglets Tous, Actifs, Suspendus, Arrêtés aux deux largeurs, section 9, point 22, option a ; tri « Prochaine date »)")
print('données : fait')
