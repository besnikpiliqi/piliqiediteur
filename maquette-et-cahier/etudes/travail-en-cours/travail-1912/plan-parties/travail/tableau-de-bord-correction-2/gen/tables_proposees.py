import json
R = '/home/user/piliqiediteur/.claude/rules/'
S = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/tableau-de-bord.tables-proposees.json'
fiches = [
 {"table": "reprises_totaux", "partie_proprietaire": "etablissement/tableau-de-bord", "niveau": "Établissement",
  "regle": "vitesse-et-tables-de-totaux.md:19",
  "extrait": "pendant 30 jours, la page qui les montre dit, à qui la voit, « Les totaux de cette page ont été refaits cette nuit depuis vos documents et vos écritures : un écart de [montant] a été corrigé.",
  "colonnes": ["id bigint identité", "societe_id bigint NOT NULL", "etablissement_id bigint NOT NULL, clé composée (societe_id, etablissement_id) vers etablissements (societe_id, id)",
               "table_totaux varchar(63) NOT NULL, CHECK '^totaux_[a-z_]+$', table inscrite à RegistreDesTotaux", "jour date NOT NULL (jour du total refait)",
               "issue varchar(10) NOT NULL CHECK IN ('refaite', 'echec')", "ecart bigint, centimes, non nul et différent de 0 si refaite, nul si echec (CHECK)", "created_at timestamptz NOT NULL", "index reprises_totaux_lecture_idx (etablissement_id, table_totaux, created_at DESC)", "déclencheur ajout seul (BEFORE UPDATE OR DELETE)"],
  "raison": "Trace de chaque reprise de la nuit d'un total d'établissement : le message de 30 jours (écart et date) et « Contrôle échoué » tant que la dernière issue est un échec ; aucune table du découpage ni de cahier/2 ne la garde. Ajout seul (déclencheur), écrite par app:verifier-totaux (L91), lue par EtatDesTotaux sur (etablissement_id, table_totaux, created_at DESC). Squelette, contraintes et lecture essayés (essai B22 et refus de la partie 5)."},
 {"table": "reprises_totaux_societe", "partie_proprietaire": "etablissement/tableau-de-bord", "niveau": "Société",
  "regle": "vitesse-et-tables-de-totaux.md:18",
  "extrait": "`place_documents`, la place des documents déposés, table de la société (`BelongsToSociete`",
  "colonnes": ["id bigint identité", "societe_id bigint NOT NULL, clé vers societes", "table_totaux varchar(63) NOT NULL (totaux_temps_jour, lignes_a_lettrer, place_documents, compte des factures « À attribuer »)",
               "jour date NOT NULL", "issue varchar(10) NOT NULL CHECK IN ('refaite', 'echec')", "ecart bigint, mêmes contraintes que reprises_totaux", "created_at timestamptz NOT NULL"],
  "raison": "Même trace pour les tables de totaux de la société ou du cabinet que vitesse-et-tables-de-totaux.md:18 met hors de l'établissement : une table d'établissement ne peut pas les porter (niveau). Ajout seul, écrite par app:verifier-totaux, lue par EtatDesTotaux sur (societe_id, table_totaux, created_at DESC) ; non essayée (même forme que reprises_totaux)."},
 {"table": "fins_exercice", "partie_proprietaire": "etablissement/clotures-de-caisse", "niveau": "Société",
  "regle": "caisse-et-clotures.md:95",
  "extrait": "PILIQI garde aussi la date de fin de l'exercice en cours, datée, en ajout seul, le dernier jour du mois de fin d'exercice",
  "colonnes": ["id bigint identité", "societe_id bigint NOT NULL", "fin_exercice date NOT NULL, CHECK dernier jour d'un mois", "origine varchar(20) NOT NULL CHECK IN ('saisie', 'proposee_confirmee', 'changement_legal')", "created_at timestamptz NOT NULL"],
  "raison": "Bornes des périodes « Exercice en cours » et « Exercice précédent » des graphiques (tableau-de-bord.md:75–76) ; societes.mois_fin_exercice ne suffit pas (exercice raccourci ou allongé) et aucune table de cahier/2 ni du découpage ne garde la date. Ajout seul ; lue par (societe_id, created_at DESC), les deux dernières lignes (essai B21 : passe). Propriétaire : la partie qui tient la règle des clôtures de l'exercice."},
 {"table": "etats_preuve_facture", "partie_proprietaire": "etablissement/factures", "niveau": "Établissement",
  "regle": "territoires-et-ventes-hors-de-france.md:97",
  "extrait": "Chaque facture exonérée garde son état de preuve dans une ligne à part, jamais sur la facture",
  "colonnes": ["id bigint identité", "societe_id bigint NOT NULL", "etablissement_id bigint NOT NULL", "facture_id bigint NOT NULL, clé composée (etablissement_id, facture_id) vers factures (etablissement_id, id), unique", "etat varchar(20) NOT NULL CHECK IN ('a_fournir', 'incomplete', 'prouvee', 'regularisee')", "echeance date NOT NULL"],
  "raison": "Source de l'entrée « Preuves et visas à suivre » et de N7.5 (« l'« À faire » lit cet état, jamais les preuves ») ; proposée par etablissement/factures (son point 3) et absente du découpage. Index partiel (etablissement_id, etat, echeance) WHERE etat IN ('a_fournir', 'incomplete') : essai F09, passe."},
 {"table": "questions_pieces", "partie_proprietaire": "cabinet/ventes-et-achats", "niveau": "Société", "colonne_seule": True,
  "regle": "vitesse-et-tables-de-totaux.md:45",
  "extrait": "l'établissement copié du suivi de la pièce",
  "colonnes": ["etablissement_id bigint NOT NULL, copié du suivi de la pièce à la création, clé composée (societe_id, etablissement_id) vers etablissements"],
  "raison": "La règle demande l'index (societe_id, lien_id, etablissement_id, statut) et la colonne, que cahier/2 ne donne pas ; sans elle l'« À faire » de l'établissement et N15.5 ne peuvent filtrer par l'établissement. Avec elle, l'index de la règle sert aussi le panneau (saut de PostgreSQL 18 sur lien_id : essais F08b et N15.5, passent)."},
 {"table": "clients", "partie_proprietaire": "etablissement/clients", "niveau": "Établissement", "colonne_seule": True,
  "regle": "tableau-de-bord.md:57",
  "extrait": "la fiche dont l'anonymisation a été refusée, une fois la facture réglée, le devis répondu ou le brouillon clos",
  "colonnes": ["anonymisation_refusee_le timestamptz, écrite par le refus de W2 (catalogue.md:34), remise à nul par l'anonymisation", "index partiel (etablissement_id, anonymisation_refusee_le) WHERE anonymisation_refusee_le IS NOT NULL AND anonymise_le IS NULL"],
  "raison": "Rien dans clients (cahier/2) ne garde qu'une anonymisation a été refusée : l'entrée « anonymisation devenue possible » ne peut se lire sans relire toutes les fiches. Essai F15 : passe par l'index partiel, puis factures_client_idx et devis_a_suivre_idx."},
 {"table": "remboursements_signales", "partie_proprietaire": "etablissement/paiement-en-ligne", "niveau": "Établissement", "colonne_seule": True,
  "regle": "tableau-de-bord.md:58",
  "extrait": "remboursement à noter ou en échec",
  "colonnes": ["echec_le timestamptz, date de l'échec signalé par le prestataire"],
  "raison": "cahier/2 n'a aucune colonne pour un remboursement en échec ; l'entrée le compte parmi ceux à noter, sur remboursements_signales_a_noter_idx (essai F12 : passe)."},
 {"table": "devis", "partie_proprietaire": "etablissement/devis", "niveau": "Établissement", "colonne_seule": True,
  "regle": "tables-de-la-base.md:60",
  "extrait": "Chaque ligne qu'un écran, une adresse, un geste, un fichier ou un message désigne a une colonne `uuid`",
  "colonnes": ["uuid uuid NOT NULL DEFAULT uuidv7(), unique (etablissement_id, uuid)", "index partiel devis_a_suivre_idx (etablissement_id, statut, date_validite) WHERE statut IN ('brouillon', 'envoye', 'accepte')"],
  "raison": "Les entrées des devis (N12b, N13) désignent un devis ; cahier/2 ne lui donne pas d'uuid. L'index partiel est demandé avec (essai F04 : passe)."},
]
for f in fiches:
    n, l = f['regle'].split(':')
    ligne = open(R + n, encoding='utf-8').read().split('\n')[int(l) - 1]
    assert f['extrait'] in ligne, (f['table'], f['regle'])
json.dump(fiches, open(S, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(fiches), 'fiches, extraits exacts')
