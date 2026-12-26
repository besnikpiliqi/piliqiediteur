"""Écrit sortie/etablissement/factures.tables-proposees.json et vérifie chaque entrée comme
outils/fusionner_propositions.py le fera : extrait mot pour mot dans sa ligne de règle, table nouvelle absente de
donnees/tables-par-partie.tsv, table d'une colonne seule présente, partie propriétaire connue de donnees/parties.json.
etats_preuve_facture et reprises_totaux ne s'y mettent pas : etablissement/tableau-de-bord les propose déjà."""
import json

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
R = '/home/user/piliqiediteur/.claude/rules'
PORTEE_E = ("societe_id bigint NOT NULL ; etablissement_id bigint NOT NULL, clé composée (societe_id, etablissement_id) → etablissements (societe_id, id) ; "
            "unique (etablissement_id, id)")
FICHIER = ("nom text NOT NULL (≤ 255) ; type_mime text NOT NULL CHECK IN ('application/pdf', 'image/jpeg', 'image/png') ; taille bigint NOT NULL CHECK > 0 ; "
           "empreinte text NOT NULL (SHA-256) ; chemin text NOT NULL (stockage objet, clé tirée au hasard) ; analysee_le timestamptz NOT NULL (contrôle du fichier reçu) ; "
           "ajoutee_par bigint NOT NULL, clé (societe_id, ajoutee_par) → users ; ajoutee_par_nom text NOT NULL ; created_at timestamptz NOT NULL")

E = []


def t(table, prop, niveau, regle, extrait, colonnes, raison, seule=False):
    e = {'table': table, 'partie_proprietaire': prop, 'niveau': niveau, 'regle': regle, 'extrait': extrait, 'colonnes': colonnes, 'raison': raison}
    if seule:
        e['colonne_seule'] = True
    E.append(e)


t('modeles_repetes', 'etablissement/factures', 'Établissement', 'documents-de-vente.md:117',
  "Le modèle est une donnée de l'établissement (`BelongsToEtablissement`), désignée par son uuid",
  "id bigint identité ; uuid uuid NOT NULL DEFAULT uuidv7(), unique (etablissement_id, uuid) ; " + PORTEE_E + " ; "
  "client_id bigint NOT NULL, clé (etablissement_id, client_id) → clients, jamais le client comptoir (déclencheur) ; "
  "rythme text NOT NULL CHECK IN ('mois', 'trimestre', 'semestre', 'annee') ; jour smallint CHECK BETWEEN 1 AND 28 ; dernier_du_mois boolean NOT NULL DEFAULT false, "
  "CHECK (jour IS NULL) = dernier_du_mois ; premiere_date date NOT NULL ; fin text NOT NULL CHECK IN ('aucune', 'date', 'nombre') ; fin_le date ; nombre_factures integer CHECK > 0, "
  "CHECK accordé à fin ; periode text NOT NULL CHECK IN ('a_echoir', 'echue') ; etat text NOT NULL DEFAULT 'actif' CHECK IN ('actif', 'suspendu', 'arrete') ; "
  "prochaine_date date ; cree_par bigint NOT NULL, clé (societe_id, cree_par) → users ; cree_par_nom text NOT NULL ; created_at, updated_at timestamptz NOT NULL ; "
  "index modeles_repetes_liste_idx (etablissement_id, etat, prochaine_date, id) (N26.5, onglets et tri) ; index partiel modeles_repetes_a_preparer_idx "
  "(etablissement_id, prochaine_date) WHERE etat = 'actif' (tâche de chaque heure) ; RLS de l'établissement",
  "Factures répétées (L98, section 9, point 1) : aucune table du découpage ni de cahier/2 ne garde le modèle, son client, son rythme, son jour, sa fin ni sa période ; "
  "Modèle ModeleRepete, BelongsToEtablissement, $fillable : client_id, rythme, jour, dernier_du_mois, premiere_date, fin, fin_le, nombre_factures, periode ; "
  "écrit par « Créer le modèle » (M1), lu par N26.5, N6.13, N6.14 et la tâche de préparation.")

t('lignes_modele_repete', 'etablissement/factures', 'Établissement', 'documents-de-vente.md:117',
  "ses lignes, chaque produit, article fabriqué ou service visé par sa clé composée (etablissement_id, …)",
  "id bigint identité ; uuid uuid NOT NULL DEFAULT uuidv7(), unique (etablissement_id, uuid) ; " + PORTEE_E + " ; "
  "modele_repete_id bigint NOT NULL, clé (etablissement_id, modele_repete_id) → modeles_repetes ; ordre integer NOT NULL CHECK > 0, unique (etablissement_id, modele_repete_id, ordre) ; "
  "produit_id bigint, clé (etablissement_id, produit_id) → produits ; service_id bigint, clé (etablissement_id, service_id) → services ; CHECK une seule fiche ; "
  "quantite integer NOT NULL CHECK ≥ 1 ; prix_unitaire_ttc bigint CHECK ≥ 0 (prix fixé, avec vente.remises_et_prix) ; remise_pourcentage smallint CHECK BETWEEN 0 AND 100 ; "
  "created_at, updated_at timestamptz NOT NULL ; index (etablissement_id, produit_id) et (etablissement_id, service_id) partiels (garde d'une fiche vendue) ; RLS de l'établissement",
  "Lignes d'un modèle répété (section 9, point 1) : saisie seule, sans montant calculé, copiée dans le brouillon préparé puis calculée à son émission (documents-de-vente.md:121) ; "
  "Modèle LigneModeleRepete, BelongsToEtablissement, $fillable : produit_id, service_id, quantite, prix_unitaire_ttc, remise_pourcentage.")

t('preparations_modele_repete', 'etablissement/factures', 'Établissement', 'documents-de-vente.md:119',
  "chaque préparation se garde, en ajout seul, unique par (etablissement_id, modele_repete_id, date prévue)",
  "id bigint identité ; " + PORTEE_E + " ; modele_repete_id bigint NOT NULL, clé (etablissement_id, modele_repete_id) → modeles_repetes ; "
  "date_prevue date NOT NULL ; periode_debut date NOT NULL ; periode_fin date NOT NULL, CHECK periode_fin ≥ periode_debut ; "
  "issue text NOT NULL CHECK IN ('preparee', 'a_revoir') ; raison text, CHECK ((issue = 'a_revoir') = (raison IS NOT NULL)) ; revue_le timestamptz (modèle modifié après l'échec), "
  "nul pour une préparation ; unique partiel (etablissement_id, modele_repete_id, date_prevue) WHERE issue = 'preparee' ; unique partiel (etablissement_id, modele_repete_id, date_prevue) "
  "WHERE issue = 'a_revoir' AND revue_le IS NULL ; created_at timestamptz NOT NULL ; déclencheur : une préparation en ajout seul, seule revue_le d'une ligne à revoir s'écrit ensuite ; "
  "index (etablissement_id, modele_repete_id, periode_debut) (« Factures préparées » de N6.14) ; index partiel preparations_modele_repete_a_revoir_idx (etablissement_id, date_prevue) "
  "WHERE issue = 'a_revoir' AND revue_le IS NULL (« À faire ») ; "
  "le brouillon préparé la vise par factures.preparation_modele_repete_id (colonne demandée ci-dessous) ; RLS de l'établissement",
  "Une préparation par date prévue, gardée même quand son brouillon est supprimé, pour qu'il ne se prépare plus (section 9, point 1) ; écrite par la tâche de chaque heure "
  "dans le contexte de chaque établissement, filtrée par lui ; Modèle PreparationModeleRepete, BelongsToEtablissement, $fillable = []. Reprend les colonnes de la même table "
  "proposée par etablissement/tableau-de-bord pour « Modèle répété à revoir » (tableau-de-bord.md:22 : issue, raison, revue_le, index partiel), l'unique de la règle ne valant que "
  "pour les préparations faites, pour qu'une date manquée se prépare après la correction du modèle.")

t('factures', 'etablissement/factures', 'Établissement', 'documents-de-vente.md:119', "un brouillon supprimé ne se prépare plus",
  "preparation_modele_repete_id bigint NULL, clé (etablissement_id, preparation_modele_repete_id) → preparations_modele_repete (etablissement_id, id), RESTRICT ; "
  "index partiel (etablissement_id, preparation_modele_repete_id) WHERE preparation_modele_repete_id IS NOT NULL",
  "Le brouillon préparé vise sa préparation (et non l'inverse), pour que la suppression d'un brouillon laisse la préparation en ajout seul ; "
  "« Préparation » de N6.15 et « Factures préparées » de N6.14 s'en lisent (factures.donnees.md, fiche factures).", seule=True)

t('pieces_preuve_operation', 'etablissement/factures', 'Établissement', 'territoires-et-ventes-hors-de-france.md:96',
  "Une preuve, comme un bordereau de détaxe, peut porter une pièce, facultative, PDF ou image, contrôlée comme tout fichier reçu",
  "id bigint identité ; uuid uuid NOT NULL DEFAULT uuidv7(), unique (etablissement_id, uuid) ; " + PORTEE_E + " ; "
  "preuve_operation_id bigint NOT NULL, clé (etablissement_id, preuve_operation_id) → preuves_operation, unique (etablissement_id, preuve_operation_id) ; " + FICHIER +
  " ; déclencheur garde_ajout_seul ; RLS de l'établissement",
  "Pièce facultative d'une preuve d'opération (section 9, point 3), gardée dix ans, ouverte par qui voit la facture et comptée dans la place des documents par compte_dans_la_place ; "
  "modèle PiecePreuveOperation, BelongsToEtablissement, $fillable = [] ; même forme que pieces_fiche_stock.")

t('pieces_bordereau_detaxe', 'etablissement/factures', 'Établissement', 'territoires-et-ventes-hors-de-france.md:96',
  "comme un bordereau de détaxe, peut porter une pièce, facultative",
  "id bigint identité ; uuid uuid NOT NULL DEFAULT uuidv7(), unique (etablissement_id, uuid) ; " + PORTEE_E + " ; "
  "bordereau_detaxe_id bigint NOT NULL, clé (etablissement_id, bordereau_detaxe_id) → bordereaux_detaxe, unique (etablissement_id, bordereau_detaxe_id) ; " + FICHIER +
  " ; déclencheur garde_ajout_seul ; RLS de l'établissement",
  "Pièce facultative d'un bordereau de détaxe (section 9, point 3), même forme que pieces_preuve_operation ; modèle PieceBordereauDetaxe, BelongsToEtablissement, $fillable = [].")

t('regularisations_detaxe', 'etablissement/factures', 'Établissement', 'territoires-et-ventes-hors-de-france.md:106',
  "une régularisation qui désigne le ticket et le bordereau porte sa base HT en ligne B5 et sa TVA en ligne 21",
  "id bigint identité ; " + PORTEE_E + " ; bordereau_detaxe_id bigint NOT NULL et facture_id bigint NOT NULL, clé (etablissement_id, bordereau_detaxe_id, facture_id) → "
  "tickets_bordereau_detaxe (etablissement_id, bordereau_detaxe_id, facture_id) ; visa_detaxe_id bigint NOT NULL, clé (etablissement_id, visa_detaxe_id) → visas_detaxe ; "
  "taux_tva smallint NOT NULL ; base_ht bigint NOT NULL CHECK ≥ 0 ; tva bigint NOT NULL CHECK ≥ 0 ; jour date NOT NULL (jour du visa noté, période de la déclaration) ; "
  "unique (etablissement_id, bordereau_detaxe_id, facture_id, taux_tva) ; created_at timestamptz NOT NULL ; déclencheur garde_ajout_seul ; "
  "index (etablissement_id, jour) (lecture de TvaDeLaPeriode) ; RLS de l'établissement",
  "Régularisation de la TVA au visa (section 9, point 4), par ticket et par taux, écrite dans la transaction du visa, jamais recalculée ; lue par TvaDeLaPeriode "
  "pour la période où le visa est noté ; modèle RegularisationDetaxe, BelongsToEtablissement, $fillable = [].")

t('remboursements_detaxe', 'etablissement/paiements', 'Établissement', 'paiements-et-avoirs.md:66',
  "c'est une opération de caisse à part, signée et chaînée, liée au ticket et au bordereau",
  "id bigint identité ; uuid uuid NOT NULL DEFAULT uuidv7(), unique (etablissement_id, uuid) ; " + PORTEE_E + " ; "
  "bordereau_detaxe_id bigint NOT NULL et facture_id bigint NOT NULL, clé (etablissement_id, bordereau_detaxe_id, facture_id) → tickets_bordereau_detaxe ; "
  "unique (etablissement_id, bordereau_detaxe_id, facture_id) ; mode text NOT NULL (modes de remboursement de paiements-et-avoirs.md) ; montant bigint NOT NULL CHECK > 0 ; "
  "jour date NOT NULL (clôture du jour, étape 3) ; rembourse_par bigint NOT NULL, clé (societe_id, rembourse_par) → users ; rembourse_par_nom text NOT NULL ; "
  "created_at timestamptz NOT NULL ; déclencheur garde_ajout_seul ; inscrit dans la chaîne signée de la caisse par InscrireEvenement ; index (etablissement_id, jour) ; RLS de l'établissement",
  "Remboursement au voyageur de la TVA d'un bordereau visé (section 9, point 5), par RembourserLaDetaxe, avec son jeton et sa ligne au journal d'audit ; "
  "le visa doit exister (déclencheur) ; compté à part dans la clôture du jour.")

t('chantiers', 'etablissement/chantiers', 'Établissement', 'hebergement-chantiers-location.md:66',
  "Un chantier réunit un client, une adresse et un devis accepté ; ses factures s'y rattachent.",
  "id bigint identité ; uuid uuid NOT NULL DEFAULT uuidv7(), unique (etablissement_id, uuid) ; " + PORTEE_E + " ; "
  "client_id bigint NOT NULL, clé (etablissement_id, client_id) → clients ; devis_id bigint NOT NULL, clé (etablissement_id, devis_id) → devis, unique (etablissement_id, devis_id), "
  "devis accepté (déclencheur) ; adresse, code_postal, ville text NOT NULL ; created_at, updated_at timestamptz NOT NULL ; RLS de l'établissement",
  "Les factures de situation et de solde se rattachent à leur chantier (section 9, point 6, L32) ; factures.chantier_id le vise ; aucune table du découpage ne le garde.")

t('factures', 'etablissement/factures', 'Établissement', 'hebergement-chantiers-location.md:66', "ses factures s'y rattachent",
  "chantier_id bigint NULL, clé (etablissement_id, chantier_id) → chantiers (etablissement_id, id), RESTRICT ; index partiel (etablissement_id, chantier_id, id) WHERE chantier_id IS NOT NULL",
  "Facture de situation ou de solde d'un chantier (section 9, point 6) ; colonne proposée dans la fiche factures (factures.donnees.md).", seule=True)

t('factures', 'etablissement/factures', 'Établissement', 'hebergement-chantiers-location.md:67', "porte son numéro de situation",
  "numero_situation smallint NULL CHECK > 0 ; CHECK (numero_situation IS NULL OR chantier_id IS NOT NULL) ; unique (etablissement_id, chantier_id, numero_situation) "
  "parmi les factures émises (index unique partiel WHERE numero IS NOT NULL)",
  "Numéro de la situation d'un chantier (section 9, point 6) ; colonne proposée dans la fiche factures (factures.donnees.md).", seule=True)

t('lignes_facture', 'etablissement/factures', 'Établissement', 'hebergement-chantiers-location.md:67', "l'avancement de chacune de ses lignes",
  "avancement_cumule integer NULL CHECK BETWEEN 0 AND 10000 (pourcentage cumulé en centièmes), rempli seulement sur une facture de situation (déclencheur)",
  "Avancement cumulé de chaque ligne d'une facture de situation (section 9, point 6) ; colonne proposée dans la fiche lignes_facture (factures.donnees-2.md).", seule=True)

t('hebergements', 'etablissement/taxe-de-sejour', 'Établissement', 'hebergement-chantiers-location.md:38',
  "Un établissement « Hébergement » a au moins un hébergement, avec son adresse, sa nature",
  "id bigint identité ; uuid uuid NOT NULL DEFAULT uuidv7(), unique (etablissement_id, uuid) ; " + PORTEE_E + " ; nom text NOT NULL ; adresse, code_postal, ville text NOT NULL ; "
  "nature text NOT NULL (liste fermée des dix natures de l'article R. 2333-44 du CGCT, CHECK) ; categorie text NOT NULL (étoiles, 'non_classe', 'en_attente', CHECK) ; "
  "remplace_hebergement_id bigint NULL, clé (etablissement_id, remplace_hebergement_id) → hebergements ; actif boolean NOT NULL DEFAULT true ; "
  "déclencheur : nature et catégorie figées dès qu'un séjour le porte ; created_at, updated_at timestamptz NOT NULL ; RLS de l'établissement",
  "Hébergement d'un séjour et tarif de la taxe de séjour (section 9, point 7, L31) ; la facture d'un séjour (etablissement/sejours-en-cours) et la ligne de taxe de séjour le lisent.")

t('sejours', 'etablissement/sejours-en-cours', 'Établissement', 'hebergement-chantiers-location.md:54',
  "Un séjour s'ouvre à l'arrivée du client, sur un hébergement, avec ses dates prévues et ses personnes",
  "id bigint identité ; uuid uuid NOT NULL DEFAULT uuidv7(), unique (etablissement_id, uuid) ; " + PORTEE_E + " ; "
  "hebergement_id bigint NOT NULL, clé (etablissement_id, hebergement_id) → hebergements ; client_id bigint NULL, clé (etablissement_id, client_id) → clients ; "
  "arrivee_le date NOT NULL ; depart_prevu_le date NOT NULL, CHECK ≥ arrivee_le ; personnes smallint NOT NULL CHECK > 0 ; etat text NOT NULL CHECK IN ('en_cours', 'facture', 'depart_sans_paiement') ; "
  "facture_id bigint NULL, clé (etablissement_id, facture_id) → factures, rempli à la facturation ; created_at, updated_at timestamptz NOT NULL ; "
  "index partiel (etablissement_id, arrivee_le, id) WHERE etat = 'en_cours' ; RLS de l'établissement",
  "Séjour en cours, sans valeur fiscale, facturé par « Facturer le séjour » qui appelle CreerFactureAction et EmettreFactureAction de cette partie (section 9, point 7, L31).")

t('attestations_assurance', 'societe/identite', 'Société', 'hebergement-chantiers-location.md:92',
  "La société dépose ses attestations d'assurance (assureur, numéro du contrat, période de validité, activités couvertes, couverture géographique, PDF)",
  "id bigint identité ; uuid uuid NOT NULL DEFAULT uuidv7(), unique (societe_id, uuid) ; societe_id bigint NOT NULL → societes ; unique (societe_id, id) ; "
  "assureur text NOT NULL ; numero_contrat text NOT NULL ; valide_du date NOT NULL ; valide_au date NOT NULL, CHECK ≥ valide_du ; activites_couvertes text NOT NULL ; "
  "couverture_geographique text NOT NULL ; " + FICHIER.replace('(societe_id, ajoutee_par)', '(societe_id, ajoutee_par)') + " ; RLS de la société",
  "Attestation d'assurance décennale déposée par la société (section 9, point 8), mention des factures de travaux d'un établissement « Chantiers » ; propriétaire societe/identite, "
  "dont le bouton « Identité · Attestations d'assurance (espace de la société) » la dépose (parties.json) ; "
  "etablissement/attestations-d-assurance la lit pour le seul établissement qu'elle couvre (isolation-et-lectures.md:39).")

t('attestations_assurance_etablissements', 'societe/identite', 'Société', 'hebergement-chantiers-location.md:92',
  "chaque établissement « Chantiers » désigne celles qui le couvrent",
  "id bigint identité ; societe_id bigint NOT NULL ; attestation_assurance_id bigint NOT NULL, clé (societe_id, attestation_assurance_id) → attestations_assurance (societe_id, id) ; "
  "etablissement_id bigint NOT NULL, clé (societe_id, etablissement_id) → etablissements (societe_id, id) ; unique (societe_id, attestation_assurance_id, etablissement_id) ; "
  "index (etablissement_id, attestation_assurance_id) (panneau de l'établissement) ; created_at timestamptz NOT NULL ; RLS de la société, lecture d'un établissement limitée à ses lignes",
  "Établissements couverts par chaque attestation (section 9, point 8) : le panneau d'un établissement ne montre que l'attestation qui le couvre.")

# --------------------------------------------------------------------------- vérifications
parties = json.load(open(f'{P}/donnees/parties.json', encoding='utf-8'))['parties']
ids = set()
for p in (parties if isinstance(parties, list) else parties.values()):
    if isinstance(p, dict):
        ids.add(p.get('id') or p.get('partie') or f"{p.get('espace')}/{p.get('nom')}")
if isinstance(parties, dict):
    ids |= set(parties.keys())
connues = {l.split('\t')[0] for l in open(f'{P}/donnees/tables-par-partie.tsv', encoding='utf-8') if l.strip() and not l.startswith('#')}
problemes = []
for e in E:
    f, n = e['regle'].rsplit(':', 1)
    ligne = open(f'{R}/{f}', encoding='utf-8').read().split('\n')[int(n) - 1]
    if e['extrait'] not in ligne:
        problemes.append(f"extrait absent : {e['table']} {e['regle']}")
    if e.get('colonne_seule'):
        if e['table'] not in connues:
            problemes.append(f"colonne seule d'une table inconnue : {e['table']}")
    elif e['table'] in connues:
        problemes.append(f"table déjà connue : {e['table']}")
    if e['partie_proprietaire'] not in ids:
        problemes.append(f"partie inconnue : {e['partie_proprietaire']}")
nouvelles = [e['table'] for e in E if not e.get('colonne_seule')]
assert len(nouvelles) == len(set(nouvelles)), 'table proposée deux fois'
autres = []
import glob
for g in glob.glob(f'{P}/sortie/*/*.tables-proposees.json'):
    if g.endswith('/factures.tables-proposees.json'):
        continue
    for x in json.load(open(g, encoding='utf-8')):
        if not x.get('colonne_seule') and x['table'] in nouvelles:
            autres.append(f"{x['table']} aussi proposée par {g}")
print('parties connues :', len(ids))
print('problèmes :', problemes or 'aucun')
print('doubles avec d\'autres parties :', autres or 'aucun')
if not problemes:
    open(f'{P}/sortie/etablissement/factures.tables-proposees.json', 'w', encoding='utf-8').write(json.dumps(E, ensure_ascii=False, indent=1) + '\n')
    print(len(nouvelles), 'tables proposées,', len(E) - len(nouvelles), 'colonnes seules')
