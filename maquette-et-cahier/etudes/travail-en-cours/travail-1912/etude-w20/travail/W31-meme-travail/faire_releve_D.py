# -*- coding: utf-8 -*-
import json, os, re
S = '/tmp/claude-0/s/776445562285/scratchpad'
ETAT = S + '/verif7/etat-complet'
PLAN = S + '/plan-parties'
CAH = S + '/maquette/maquette-et-cahier/cahier/2-base-de-donnees'
OUT = S + '/etude-w20/travail/W31-meme-travail'

D, T, G, J, E = ('comptabilité en double', 'outil interne du cabinet',
                 'à garder du cabinet après la fin du lien', 'juste', 'écart')
SORTES = {D, T, G, J, E}
rows = []
vus = set()

def chemin(f):
    if f == 'CLAUDE.md':
        return ETAT + '/CLAUDE.md'
    if f.startswith('decoupage/') or f.startswith('donnees/'):
        return PLAN + '/' + f
    if f.startswith('cahier/2/'):
        return CAH + '/' + f[len('cahier/2/'):]
    return ETAT + '/.claude/rules/' + f

cache = {}
def ligne(f, n):
    if f not in cache:
        cache[f] = open(chemin(f), encoding='utf-8').read().split('\n')
    return cache[f][n - 1]

def R(f, n, ancre, sorte, change, raison, long=290):
    l = ligne(f, n)
    i = l.find(ancre)
    assert i >= 0, (f, n, ancre)
    ex = l[i:i + long]
    if i + long < len(l):
        ex = ex[:ex.rfind(' ')]
    rows.append([f, str(n), ex.strip(), sorte, change, raison])
    vus.add((f, n))

def TAB(t, partie, niveau, sorte, change, raison):
    rows.append([t, partie, niveau, sorte, change, raison])

AUT = ("auteurs : deux colonnes (compte de la société, compte du cabinet) avec lien_id et cabinet_id, comme le dit tables-de-la-base.md l. 50, "
       "et le libellé figé « nom du cabinet » ou « expert-comptable déclaré par la société »")
CLE_C = "la table du cabinet garde (societe_id du cabinet, dossier_id) ; elle désigne l'exercice par sa date de clôture, sans clé vers la société (isolation-cabinets.md l. 30)"
UNE = "Une seule comptabilité, celle de la société, quel que soit qui la tient."

# ---------------- TABLES ----------------
SOC = 'Cabinet -> Société (société cliente)'
TAB('ecritures', 'cabinet/ecritures', SOC, D,
    "Passe au niveau Société (nom gardé, proposé) : societe_id = société cliente, plus de dossier_id ; partie societe/ecritures. Reporter : uuid, numero, date_survenance, piece_ref/date, pièce interne, contre_passe et extourne, origine (ajouter « générée »), statut, « Modifié par ». Ajouter le document d'origine (une colonne par nature) et l'établissement du journal ; " + AUT + " (au plus un auteur : PILIQI écrit seul les générées). Numérotation par (societe_id, journal, exercice).",
    "La société n'a aucune table d'écritures dans le plan : la seule écrite est celle du dossier ; elle devient l'unique table.")
TAB('lignes_ecriture', 'cabinet/ecritures', SOC, D,
    "Passe au niveau Société, clé (societe_id, ecriture_id) ; compte visé par (societe_id, compte_id). Reporter : devise et cours, code_tva, analytique, échéance, ordre (colonnes à confirmer contre les règles de la société).",
    UNE)
TAB('periodes_comptables', 'cabinet/ecritures', SOC, D,
    "Passe au niveau Société (mois figés de la société) : un seul figement par mois et par exercice, pour la société, le déclaré ou le cabinet ; cloturee_par à deux colonnes d'auteur, vide quand le mois se fige seul ; verrou_travail : voir production-comptable l. 20.",
    "Deux figements sur les mêmes écritures ne peuvent pas exister.")
TAB('journaux_dossier', 'cabinet/comptes', SOC, D,
    "Retirée comme table du dossier : devient la table des journaux de la société (proposée), avec les codes de comptabilite.md l. 60 (VT, AC, CA-…, CH, BQ01, TV, OD, IN, AN) et l'établissement du journal ; les codes HA, BQ1, PA, EXT, SIT du cahier disparaissent sauf décision.",
    "Un seul jeu de journaux ; le FEC n'a qu'une liste de codes.")
TAB('comptes_dossier', 'cabinet/comptes', SOC, D,
    "Fusionnée avec le plan de la société : subdivisions et désignations de la société (comptabilite-cloture l. 55 à 61), uniques par (societe_id, numero). Reporter collectif, lettrable, code_tva, ferme_le (archivé) et le refus des comptes supprimés depuis 2025.",
    "Un seul plan de comptes par société ; le plan standard du cabinet devient une méthode (production l. 18-19).")
TAB('tiers_dossier', 'cabinet/comptes', SOC, D,
    "Passe au niveau Société (comptes auxiliaires, proposée) : (societe_id, compte_auxiliaire) ; nom de la dernière pièce, jamais lu dans la fiche ; reporter siren, n° de TVA, IBAN chiffré, comptes et TVA par défaut.",
    "Un seul compte auxiliaire par client et par fournisseur.")
TAB('lettrages', 'cabinet/comptes', SOC, D,
    "Passe au niveau Société (nom gardé) : ajout seul, délettrage en ligne nouvelle, lettrage de « PILIQI » ; lettre_par à deux colonnes d'auteur, vides pour PILIQI.",
    "Le lettrage porte sur les lignes de la société ; le FEC lit un seul EcritureLet.")
TAB('lignes_lettrage', 'cabinet/comptes', SOC, D,
    "Passe au niveau Société : clés (societe_id, lettrage_id) et (societe_id, ligne_ecriture_id) ; mêmes déclencheurs.",
    UNE)
TAB('lignes_a_lettrer', 'societe/lettrage', 'Société (ou Cabinet pour un dossier)', D,
    "Niveau Société seul : retirer « ou Cabinet pour un dossier » et le dossier_id.",
    "Plus de lignes d'un dossier à lettrer.")
TAB('comptes_bancaires_dossier', 'cabinet/banque', 'Cabinet', D,
    "Fusionnée dans comptes_bancaires_societe : y ajouter journal_id et compte_general (512). Retirer mode_releve, le pont et l'IBAN propre au dossier.",
    "Un compte de banque de la société n'est décrit qu'une fois.")
TAB('comptes_bancaires_societe', 'societe/banque', 'Société', J,
    "Gardée ; reçoit journal_id et compte_general du dossier ; le cabinet l'ouvre par le lien sous le partage de la banque.",
    "Table unique des comptes de banque.")
TAB('releves_bancaires', 'cabinet/banque', SOC, D,
    "Passe au niveau Société (relevés importés de la société, que cahier/2 ne décrit pas, partie 11) : clé (societe_id, compte_bancaire_id), empreinte unique par compte, auteur à deux colonnes. Seul cas à part : « Recettes et dépenses » (production l. 27), à soumettre.",
    "comptabilite-cloture l. 35 donne déjà les relevés à la société.")
TAB('operations_bancaires_dossier', 'cabinet/banque', 'Cabinet', D,
    "Fusionnée dans operations_bancaires : y porter statut, motif_attente, ecriture_id (clé (societe_id, ecriture_id)) et relevé. La table du cahier est en ajout seul : figer par déclencheur les colonnes du relevé et laisser ces trois colonnes modifiables ; garder l'index partiel des opérations à affecter.",
    "Une opération s'affecte une seule fois, par qui tient la comptabilité.")
TAB('operations_bancaires', 'societe/banque', 'Société', J,
    "Gardée ; reçoit les colonnes d'affectation venues du dossier (voir operations_bancaires_dossier).",
    "Table unique des opérations de banque.")
TAB('rapprochements_bancaires', 'cabinet/banque', SOC, D,
    "Passe au niveau Société : état arrêté par compte et par relevé, en ajout seul, écart expliqué ; etabli_par à deux colonnes d'auteur.",
    "Les « états de rapprochement arrêtés » sont déjà une donnée de la société (isolation-et-lectures l. 34).")
TAB('exercices_dossier', 'cabinet/fiche', SOC, D,
    "Passe au niveau Société (table des exercices, proposée ; partie societe/tenue-de-l-exercice) et porte la tenue (« dans PILIQI », « par mon cabinet », « hors de PILIQI ») : un état, jamais un lieu. Reporter clos_le, clos_par à deux colonnes d'auteur, jamais rouvert.",
    "Pas nommée dans la tâche, mais c'est le même exercice écrit deux fois ; aucune table d'exercices de la société au plan.")
TAB('clotures_exercice_dossier', 'cabinet/controles', SOC, D,
    "Passe au niveau Société (clôtures d'exercice, proposée) : étapes, contrôles bloquants, résultat, affectation, empreinte de l'archive ; à-nouveaux au journal AN de la société ; close_par à deux colonnes d'auteur.",
    "Un exercice ne se clôture qu'une fois, avec un seul jeu d'à-nouveaux.")
TAB('fec_generes', 'cabinet/ecritures', SOC, D,
    "Passe au niveau Société : un FEC par exercice clos (comptabilite.md l. 72-76), auteur à deux colonnes, motif gardé. Le fichier que le cabinet a produit ou remis se garde aussi dans son dossier de travail, comme livrable (pas une seconde table de FEC).",
    "Un seul FEC par exercice, celui de la société.")
TAB('imports_ecritures', 'cabinet/ecritures', SOC, D,
    "Passe au niveau Société, ouvert à qui tient la comptabilité ; auteur à deux colonnes. Les règles ne décrivent que l'import du bilan d'ouverture : import général à confirmer.",
    "Un import écrit dans la seule comptabilité.")
TAB('travaux_inventaire', 'cabinet/ecritures', SOC, D,
    "Passe au niveau Société : (societe_id, exercice_id), écritures visées par (societe_id, ecriture_id) ; états « Sans objet » avec motif de comptabilite-cloture l. 30.",
    "Une seule proposition de stock et de dotations par exercice.")
TAB('immobilisations', 'societe/immobilisations', SOC, D,
    "Niveau Société (comptabilite-cloture l. 33 : « donnée de la société ») ; retirer dossier_id. Reporter fournisseur, acquise_le, quantité, localisation, véhicule de tourisme, sortie et prix de cession. Les colonnes « dégressif » et composant du cahier sont à retirer ou à aligner sur comptabilite-cloture l. 33 (linéaire seul), qui prime.",
    "Le plan la range déjà en societe/immobilisations mais au niveau Cabinet.")
TAB('annuites_amortissement', 'societe/immobilisations', SOC, D,
    "Niveau Société : (societe_id, immobilisation_id, exercice_id) ; ecriture_id vers les écritures de la société ; plan fiscal à aligner sur comptabilite-cloture l. 33 (linéaire seul).",
    "Suit la fiche d'immobilisation.")
TAB('pieces_dossier', 'cabinet/pieces', 'Cabinet -> Société (société cliente)', D,
    "Retirée comme file du dossier : la page « Pièces » est celle de la société (comptabilite.md l. 23). pieces_deposees, charges et factures reçues restent la source ; le statut (à traiter, comptabilisée, doublon, classée) et le motif de classement vont dans une table de suite des pièces de la société (proposée). Un fichier que le cabinet dépose entre chez la société et compte dans sa place, sans refus. Les pièces jointes du dossier de travail deviennent des fichiers des tables du cabinet.",
    "Aucune pièce comptable n'est rangée deux fois ; « dossier non lié » (S90) n'existe plus (equipe l. 59).")
TAB('propositions_ecriture', 'cabinet/pieces', 'Cabinet', D,
    "Retirée : un document de PILIQI a déjà son écriture générée ; pour les autres pièces, la proposition d'une règle se calcule à la lecture (methodes l. 29) et la validation crée l'écriture de la société.",
    "Une proposition gardée à côté de l'écriture générée compterait la vente deux fois. Point à confirmer par l'éditeur.")
TAB('soldes_comptes_dossier_jour', 'cabinet/ecritures', 'Cabinet', D,
    "Retirée : soldes_comptes_jour suffit ; plus de déplacement de lignes au changement d'établissement de facturation ; un seul contrôle de nuit.",
    "Totaux doubles des mêmes écritures.")
TAB('soldes_comptes_jour', 'societe/ecritures', 'Établissement', J,
    "Gardée ; écrite à chaque validation, que l'auteur soit la société, le déclaré ou le cabinet (action à nommer dans isolation-cabinets.md : table d'un établissement écrite depuis le contexte du client).",
    "Table unique des soldes.")
TAB('pcg_comptes', 'societe/grand-livre-et-balance', 'Site (globale)', J,
    "Gardée telle quelle.", "Référentiel commun, sans donnée d'une société.")
TAB('controles_revision', 'cabinet/controles', 'Cabinet -> Société (société cliente)', D,
    "Fusionnée dans une table des contrôles de la comptabilité de la société (proposée) : code, résultat, détail, date de calcul. La feuille maîtresse du cabinet les lit par le lien et les copie à chaque visa. Seul le résultat calculé fusionne : l'explication d'un contrôle reste une note interne du cabinet (methodes l. 55), à ranger dans une table du cabinet (revisions_cycle, colonne à ajouter : la fiche n'en a pas), jamais chez la société.",
    "comptabilite-cloture l. 47 : mêmes contrôles, même code, mêmes soldes ; deux résultats gardés seraient un double.")
TAB('revisions_cycle', 'cabinet/controles', 'Cabinet', G,
    "Gardée au cabinet : " + CLE_C + " ; unicité (dossier_id, date de clôture, cycle_id).",
    "Feuille maîtresse : dossier de travail du cabinet, gardé après la fin du lien.")
TAB('visas_revision', 'cabinet/controles', 'Cabinet', G,
    "Gardée ; chaque visa fige la feuille avec les soldes copiés (methodes l. 51), sans clé vers les écritures.",
    "Preuve du travail du cabinet, lisible sans la comptabilité du client.")
TAB('feuilles_travail', 'cabinet/controles', 'Cabinet', G,
    "Gardée au cabinet ; piece_dossier_id devient le fichier joint propre à la feuille (dossier de travail), ou un renvoi par uuid vers une pièce de la société.",
    "Dossier de travail du cabinet.")
TAB('points_en_suspens', 'cabinet/controles', 'Cabinet', G,
    "Gardée ; exercice_id et reporte_vers_exercice_id deviennent des dates de clôture ; " + CLE_C + ".",
    "Dossier de travail du cabinet.")
TAB('cycles_revision', 'cabinet/methodes-du-cabinet', 'Cabinet', T,
    "Gardée ; vise les comptes par leurs racines.", "Méthode du cabinet (différence admise 2).")
TAB('modeles_ecriture', 'cabinet/methodes-du-cabinet', 'Cabinet', T,
    "Gardée ; s'applique à tout exercice que le cabinet tient chez son client, dans les écritures de la société ; comptes désignés par leur numéro, cherché dans le plan de la société. Retirer periodicite et prochaine_date (methodes l. 25 : aucune écriture ne naît seule) et dossier_id (methodes l. 16).",
    "Méthode du cabinet, pas une comptabilité.")
TAB('regles_affectation', 'cabinet/methodes-du-cabinet', 'Cabinet', T,
    "Gardée (dossier_id pour les règles du dossier) ; propose un compte sur les opérations de operations_bancaires de la société, à la lecture.",
    "Méthode du cabinet.")
TAB('correspondances_liasse_cabinet', 'cabinet/conseil-et-is', 'Cabinet', T,
    "Gardée pour préparer la liasse ; la liasse préparée ou arrêtée se range une seule fois chez la société. Dire si la liasse que la société prépare elle-même suit l'adaptation du cabinet (à soumettre).",
    "Adaptation propre au cabinet ; aucune méthode listée ne la nomme dans les règles.")
TAB('declarations_fiscales', 'cabinet/echeancier', 'Cabinet', T,
    "Seul lien avec la comptabilité : exercice_id (vers exercices_dossier) devient la date de clôture. Le rangement de la CA3 et des déclarations est traité par les relevés B et C.",
    "Plus d'exercice propre au dossier.")
TAB('plaquettes', 'cabinet/conseil-et-is', 'Cabinet', G,
    "Gardée ; exercice_id devient la date de clôture ; la plaquette remise garde son PDF et ses montants figés.",
    "Livrable remis : le cabinet le garde après la fin du lien.")
TAB('chronologies_controle', 'cabinet/conseil-et-is', 'Cabinet', T,
    "piece_dossier_id (vers pieces_dossier) devient un fichier propre à la ligne.", "Suit la retraite de pieces_dossier.")
TAB('parametres_fiscaux_dossier', 'cabinet/fiche', 'Cabinet', E,
    "Double probable des réglages fiscaux de la société (tout dossier est d'un client lié) : retirer et lire par le lien ; à trancher au tri des tables.",
    "Hors écritures, mais même donnée rangée deux fois (isolation-cabinets.md l. 20).")
TAB('(comptes annuels, liasses préparées, bilans d\'ouverture et leurs fichiers, pièces internes, désignations de comptes, documentation)', 'societe/cloture-de-l-exercice, societe/tenue-de-l-exercice, societe/grand-livre-et-balance', 'Société', E,
    "Tables de la société à ajouter au plan (ou à dire colonnes d'une table) : isolation-et-lectures l. 34 les donne à la société, le plan n'en a aucune, côté dossier non plus.",
    "Sans elles, la clôture faite par le cabinet n'a pas de place unique.")

TAB('documents_remis', 'cabinet/echanges', 'Lien (société cliente)', G,
    "Gardée comme copie des livrables que le cabinet produit (attestation, plaquette, lettre...) et comme trace « remis » de ce que la société a déjà ; les comptes annuels, la liasse et le FEC n'y sont pas une seconde pièce de la société. Le cabinet en garde le fichier au dossier.",
    "Livrables remis : lus après la fin du lien par la société et par le cabinet.")
TAB('attestations', 'cabinet/conseil-et-is', 'Cabinet', G,
    "Gardée ; si elle vise l'exercice du dossier, le désigner par sa date de clôture ; elle cite l'empreinte du PDF des comptes arrêtés de la société.",
    "Acte d'un signataire vérifié (différence admise 1), gardé au dossier.")
TAB('echeances_dossier', 'cabinet/echeancier', 'Cabinet', T,
    "Selon la consigne, échéancier interne du cabinet ; la fiche n'a pas d'exercice_id, aucune clé vers la comptabilité à changer. Conflit avec le relevé B (une seule table d'échéances dans la société) : à trancher.",
    "Ne tient aucune écriture.")
TAB('correspondances_liasse', 'cabinet/conseil-et-is', 'Site (globale)', J,
    "Gardée telle quelle.", "Référentiel commun.")

# ---------------- PRODUCTION DU CABINET ----------------
P = 'production-comptable-du-cabinet.md'
R(P,15,'Comptabilité d’un dossier' if 'Comptabilité d’un dossier' in ligne(P,15) else "Comptabilité d'un dossier",D,"Renommer : « Comptabilité d'un client lié (la sienne) ».","Le titre annonce une seconde comptabilité.")
R(P,16,'Le cabinet tient dans le dossier',D,"Réécrire : le cabinet tient, depuis le dossier, la comptabilité de la société, quel que soit le mode de tenue ; le mode dit seulement qui saisit et clôture. Retirer « copie de travail » et l'archive du rattachement.",UNE+" Remplace le sort du relevé B.")
R(P,17,'Cette comptabilité suit le même code',D,"Retirer : il n'y a qu'une comptabilité et une seule suite de règles ; gardés seuls : gestes selon les rôles du dossier, journal d'audit du cabinet en plus de celui de la société.","« Le même code et les mêmes règles » pour deux comptabilités devient sans objet.")
R(P,18,'Son plan de comptes est le plan standard',D,"Le plan d'un client est toujours celui de la société (liste PILIQI et ses subdivisions) ; retirer « son plan de comptes est le plan standard du cabinet ».","Deux plans pour la même société. Remplace le sort du relevé B.")
R(P,19,'Le plan standard d’un cabinet' if 'Le plan standard d’un cabinet' in ligne(P,19) else "Le plan standard d'un cabinet",T,"Le plan standard devient une méthode : il propose des subdivisions à ouvrir dans le plan du client (geste de qui tient la comptabilité) ; un compte d'un modèle ou d'une règle absent du plan du client s'ouvre ainsi avant de servir ; « la liste en vigueur » est le plan de la société.","Méthode du cabinet, jamais un second plan.")
R(P,20,'Chacun de ses mois se fige',D,"Un seul figement, celui de la société (comptabilite.md l. 33) ; le verrou de travail : le garder comme état du mois de la société, ouvert à qui tient la comptabilité, ou le retirer (à soumettre).","Deux verrous sur les mêmes écritures.")
R(P,21,'Le nom d’un compte auxiliaire' if 'Le nom d’un compte auxiliaire' in ligne(P,21) else "Le nom d'un compte auxiliaire",J,"Écrire « d'un compte auxiliaire » sans « du dossier ».","Même règle que la société (comptabilite-cloture, isolation-cabinets l. 32).")
R(P,22,'Elle se garde dix ans',D,"Retirer la conservation propre au dossier (écritures, pièces, relevés, rapprochements, lettrages, FEC) : elle est celle de la société (conservation l. 18). Restent au cabinet, dix ans : feuilles, visas avec soldes copiés, modèles, règles, seuil, livrables remis.","Aucune source écrite dans les règles n'oblige le professionnel à garder une copie des écritures : à vérifier sur la source officielle avant d'en ajouter une.")
R(P,23,'« Tenue par mon cabinet », avec',J,"Rien : condition du mode de tenue.","État de l'exercice.")
R(P,24,'Chaque document de PILIQI que le lien ouvre',D,"Retirer les propositions bâties depuis les documents : l'écriture générée de la société est le livre-journal, en « Tenue par mon cabinet » comme en « Tenue dans PILIQI » ; le cabinet corrige par extourne. « Le cabinet répond de chaque écriture » : à confirmer par l'éditeur.","Sinon chaque vente a deux écritures. Remplace le sort du relevé B.",300)
R(P,25,'Le FEC de l’exercice passe' if 'Le FEC de l’exercice passe' in ligne(P,25) else "Le FEC de l'exercice passe",D,"Retirer la copie : le cabinet produit le FEC de la société ; il y reste avec auteur, empreinte et description ; la société lit « produit par [cabinet] le JJ/MM/AAAA ». Le cabinet en garde le fichier comme livrable.","Un seul FEC par exercice. Remplace le sort du relevé B.")
R(P,26,'FEC d’un dossier' if 'FEC d’un dossier' in ligne(P,26) else "FEC d'un dossier",D,"Réécrire « FEC de la société selon sa comptabilité » : reporter dans comptabilite.md l. 72 les tableaux de trésorerie (21 et 22 champs) de l'article A. 47 A-1, valables quel que soit qui tient ; il se bâtit sur les écritures validées de la société.","Un seul FEC ; la règle légale des tableaux ne doit pas se perdre.")
R(P,27,'« Recettes et dépenses » d’un dossier' if '« Recettes et dépenses » d’un dossier' in ligne(P,27) else "« Recettes et dépenses » d'un dossier",T,"Outil gardé ; il lit les opérations de banque de la société. Le relevé « importé dans le dossier » sans partage de la banque est une seconde banque : le ranger chez la société (libellés des crédits masqués à l'import) ou garder une table de cet outil (à soumettre). Le document des immobilisations est celui de la société, avec la copie remise au dossier.","Outil de préparation d'une déclaration ; seul cas d'un relevé hors de la société.")
R(P,36,'Ordre : les comptes arrêtés',J,"Rien : les comptes arrêtés sont ceux de la société.","Même arrêté quel que soit le mode.")
R(P,37,'« Remettre au client », par le chef de mission',G,"La remise ne copie dans la société que ce que le cabinet produit (attestation, plaquette) ; comptes annuels, FEC et liasse y sont déjà, la remise les marque « remis » et le cabinet en garde le fichier au dossier.","Le cabinet garde ce qu'il a remis ; pas de double chez la société.")
R(P,38,'En « Tenue par mon cabinet », les comptes annuels',D,"Retirer « deviennent ceux de la société » et la distinction : les comptes annuels, la liasse et le FEC sont toujours ceux de la société ; l'attestation cite l'empreinte du PDF des comptes arrêtés dans les deux modes.","Un seul jeu de comptes annuels. Remplace le sort du relevé B.")

# ---------------- COMPTABILITE ----------------
C = 'comptabilite.md'
R(C,8,'la production comptable d’un cabinet' if 'la production comptable d’un cabinet' in ligne(C,8) else "la production comptable d'un cabinet",E,"Écrire : « les outils du cabinet sur la comptabilité de ses clients ».","La comptabilité n'est plus produite à part.")
R(C,12,'PILIQI tient toute la comptabilité générale',J,"Ajouter : une seule comptabilité par société, dans les mêmes tables quel que soit qui la tient ; chaque ligne porte son auteur.","Règle de base à écrire ici.")
R(C,13,'Tenue sans la fonction',J,"Rien.","Mode « hors de PILIQI » : les écritures générées restent dans la même table.")
R(C,14,'Avec « Comptabilité », le FEC de la société',D,"Retirer « où il produit aussi les écritures et le FEC de son dossier ».","Un seul FEC, celui de la société.")
R(C,15,'Tenue de chaque exercice',J,"Ajouter : le mode de tenue est un état de l'exercice, qui dit qui saisit et clôture, jamais où sont les écritures ; en changer ne déplace ni ne recopie rien.","État, pas un lieu.")
R(C,16,'« Tenue dans PILIQI », par défaut',J,"Rien.","Premier état.")
R(C,17,'« Tenue par mon cabinet », seulement',D,"Garder les conditions et « la société ne saisit ni ne clôture ». Retirer « le dossier du cabinet bâtit ses écritures », « son FEC est celui que le cabinet lui remet, copié » et le cas clos non remis (QW30-12) : à la fin du lien ou au retrait d'un accès, l'exercice repasse « Tenue dans PILIQI » avec toutes ses écritures ; un expert-comptable déclaré continue dedans.","Rien à reprendre ni à remettre : tout est déjà chez la société. Remplace le sort du relevé B.",300)
R(C,18,'« Tenue hors de PILIQI par mon expert-comptable »',J,"Rien.","État sans saisie ; mêmes tables.")
R(C,19,'Tiennent la comptabilité d’un exercice' if 'Tiennent la comptabilité d’un exercice' in ligne(C,19) else "Tiennent la comptabilité d'un exercice",E,"Écrire pour les deux modes tenus dans PILIQI : en « Tenue dans PILIQI », propriétaire et expert-comptable ; en « Tenue par mon cabinet », le cabinet lié seul, la société lit.","Le mode « par mon cabinet » n'a sinon aucune règle de qui tient.")
R(C,20,'L’expert-comptable de la société' if 'L’expert-comptable de la société' in ligne(C,20) else "L'expert-comptable de la société",J,"Rien.","Mêmes accès exigés dans les deux cas.")
R(C,21,'Dans le cabinet lié, depuis le dossier',J,"Rien : rôles du dossier sur la comptabilité de la société.","Différence admise 2.")
R(C,23,'La page « Pièces » de la comptabilité',J,"Rien ; vaut aussi en « Tenue par mon cabinet » ; ses états et motifs se rangent chez la société (voir pieces_dossier).","Déjà la même page pour les deux.")
R(C,27,'Une écriture saisie (opérations diverses',J,"Ajouter que chaque écriture porte son auteur avec « nom du cabinet » ou « expert-comptable déclaré par la société » (le « brouillard d'un autre » reste).","Auteur visible sur chaque ligne.")
R(C,30,'sa validation exige sa pièce',J,"Rien ; la pièce interne se numérote par société et par exercice, sans « par dossier » (fiche ecritures).","Une seule suite « PI-AAAA-NNNN ».")
R(C,32,'Numérotation continue par journal',J,"Rien.","Une seule numérotation, celle de la société.")
R(C,33,'Chaque mois de l’exercice se fige' if 'Chaque mois de l’exercice se fige' in ligne(C,33) else "Chaque mois de l'exercice se fige",J,"Rien ; seule règle de figement.","Remplace production l. 20.")
R(C,38,'Les écritures générées s’enregistrent' if 'Les écritures générées s’enregistrent' in ligne(C,38) else "Les écritures générées s'enregistrent",D,"Réécrire : « écritures de gestion, jamais son livre-journal » seulement en « Tenue hors de PILIQI » et au régime micro ; en « Tenue par mon cabinet », elles sont le livre-journal.","Sinon les générées et celles du cabinet font deux comptabilités. Remplace le sort du relevé B.",300)
R(C,39,'celui d’un dossier du cabinet le plan standard' if 'celui d’un dossier du cabinet le plan standard' in ligne(C,39) else "celui d'un dossier du cabinet le plan standard",D,"Retirer « celui d'un dossier du cabinet le plan standard de son cabinet ».","Un seul plan. Remplace le sort du relevé B.")
R(C,52,'dans un exercice « Tenue hors de PILIQI », où personne',J,"Rien : en « Tenue par mon cabinet », l'écriture au brouillard entre à l'« À faire » du cabinet.","Même écriture de liquidation, une fois.")
R(C,72,'Un FEC par exercice clos tenu dans PILIQI',E,"Dire « tenu dans PILIQI ou par le cabinet » (tout exercice non « hors de PILIQI »).","Le FEC d'un exercice confié au cabinet est celui de la société.")
R(C,76,'Sa description (champs, journaux',D,"Retirer « en « Tenue par mon cabinet », le FEC remis par le cabinet se garde de même ».","Aucun FEC remis à part. Remplace le sort du relevé B.") if "Sa description (champs" in ligne(C,76) else None

# ---------------- CLOTURE, BANQUE ----------------
K = 'comptabilite-cloture-banque-et-tresorerie.md'
R(K,15,'« Arrêter les comptes », par qui tient',J,"Rien.","Un seul arrêté.")
R(K,20,'En « Tenue par mon cabinet », les comptes annuels',D,"Retirer : les comptes que le cabinet arrête sont ceux de la société, sans remise qui les « devienne ».","Un seul jeu de comptes.")
R(K,24,'le premier exercice « Tenue dans PILIQI »',E,"Dire « le premier exercice tenu dans PILIQI, par la société ou par le cabinet » ; un seul bilan d'ouverture ; retirer l'étape propre au dossier (cabinet/bilan-d-ouverture).","La règle de cabinets.md l. 93 « part des à-nouveaux » devient la règle générale.")
R(K,29,'Clôture et à-nouveaux',J,"Rien.","Un seul jeu d'à-nouveaux.")
R(K,30,'Travaux d’inventaire' if 'Travaux d’inventaire' in ligne(K,30) else "Travaux d'inventaire",J,"Rien.","Une seule table (travaux_inventaire).")
R(K,33,'Immobilisations et inventaire',E,"Remplacer « dans un exercice « Tenue dans PILIQI » seulement » par « dans tout exercice tenu dans PILIQI, « par mon cabinet » compris ».","Sinon aucune fiche ne naît quand le cabinet tient, et il en referait une à côté.")
R(K,35,'La banque de la société entre dans PILIQI',E,"Dire que le cabinet lié (et le déclaré) peut importer un relevé de la société quand elle n'en importe pas, ou laisser cet import à la société (à soumettre) ; jamais un relevé rangé dans le dossier.","La banque du dossier (releves_bancaires) disparaît ; aujourd'hui seuls propriétaire et administrateur importent.")
R(K,39,'Le partage « banque en lecture seule »',J,"Préciser qu'affecter la banque est un geste de qui tient la comptabilité, sur les mêmes opérations.","Une seule banque.")
R(K,47,'la comptabilité de la société a une page « Contrôles »',D,"Les contrôles se calculent et se gardent une fois, sur la société ; la révision du cabinet les lit.","Aujourd'hui deux résultats gardés (controles_revision et la page de la société).")
R(K,55,'Plan de comptes de la société',E,"Retirer « en « Tenue dans PILIQI » » : le plan de la société vaut pour tout mode.","Un seul plan.")
R(K,59,'comme dans le plan standard d’un cabinet' if 'comme dans le plan standard d’un cabinet' in ligne(K,59) else "comme dans le plan standard d'un cabinet",E,"Retirer la comparaison avec le plan standard comme plan d'un dossier.","Le plan standard n'est plus qu'une méthode.")

# ---------------- MICRO / REEL, CHARGES, TVA ----------------
M='regime-micro-et-reel.md'
R(M,26,'avec « Comptabilité », la tenue du premier exercice',J,"Rien.","Choix d'un état.")
R(M,28,'avec « Comptabilité », la comptabilité générale de la société',J,"Rien.","Même comptabilité.")
R(M,31,'Régime réel, déclaration contrôlée (BNC), dans un exercice',E,"Remplacer « dans un exercice « Tenue dans PILIQI » » par « dans tout exercice tenu dans PILIQI, « par mon cabinet » compris ».","Mêmes éditions quel que soit qui tient.")
R('charges-et-tva.md',38,'sa validation crée, dans un exercice',E,"Même correction que comptabilite-cloture l. 33.","Sinon pas de fiche quand le cabinet tient.")
R('tva-exigible-et-regimes.md',30,'le lettrage du cabinet',E,"Dire « le lettrage de qui tient la comptabilité ».","Un seul lettrage.")
R('tva-exigible-et-regimes.md',87,'dans la comptabilité de la société ou du cabinet',E,"Dire « dans la comptabilité de la société ».","Il n'y en a qu'une.")
R('declaration-de-tva.md',28,'sa comptabilité en tire l’écriture de liquidation' if 'sa comptabilité en tire l’écriture de liquidation' in ligne('declaration-de-tva.md',28) else "sa comptabilité en tire l'écriture de liquidation",J,"Rien pour la comptabilité (la copie de la CA3 est traitée par les relevés B et C).","Une écriture, dans la société.")
R('declaration-de-tva.md',74,'la CA3 que prépare le cabinet lié reprend aussi les écritures',E,"Préciser « les écritures de la société qu'il a saisies et lettrées ».","Mêmes écritures.")
R('prorata-et-credit-de-tva.md',44,'Quand la comptabilité du cabinet lié',E,"Dire « quand la comptabilité de la société a la déclaration d'avant l'arrivée » ; l'écart se montre à qui la tient.","Il n'y en a qu'une.")
R('guichet-unique-oss.md',29,'une écriture saisie de qui tient la comptabilité',J,"Rien.","Une seule comptabilité.")
R('guichet-unique-oss.md',82,'de qui tient la comptabilité',J,"Rien.","Une seule comptabilité.")

# ---------------- METHODES ----------------
H='methodes-du-cabinet.md'
R(H,16,'Les méthodes du cabinet (modèles',T,"Rien.","Tables du cabinet, sans donnée d'un client.")
R(H,19,'Une méthode changée',T,"Rien.","Ne touche aucune écriture de la société.")
R(H,21,'Les modèles d’écritures et les règles' if 'Les modèles d’écritures et les règles' in ligne(H,21) else "Les modèles d'écritures et les règles",E,"Réécrire : modèles et règles valent dans tout exercice que le cabinet tient chez son client (les deux modes), jamais pour la société ni le déclaré ; la révision vise la comptabilité de la société.","Sinon ces méthodes ne servent plus nulle part quand le dossier n'a plus de comptabilité.",300)
R(H,23,'Un modèle porte un nom',T,"« compte du plan standard » : numéro cherché dans le plan de la société à l'application.","Un seul plan.")
R(H,24,'Dans « Écritures » d’un dossier' if 'Dans « Écritures » d’un dossier' in ligne(H,24) else "Dans « Écritures » d'un dossier",T,"Le brouillard créé est celui de la société, avec son auteur et le nom du cabinet.","Même table.")
R(H,27,'Une règle porte un nom',T,"Même précision sur le compte.","Un seul plan.")
R(H,29,'Une règle ne crée rien',T,"« Banque » d'un dossier = les opérations de la société.","Une seule banque.")
R(H,30,'« Valider », seule ou dans',T,"La validation crée l'écriture validée dans les écritures de la société.","Même table.")
R(H,31,'Règles du dossier',T,"Rien.","Tables du cabinet visant leur dossier.")
R(H,37,'La révision d’un exercice suit' if 'La révision d’un exercice suit' in ligne(H,37) else "La révision d'un exercice suit",T,"L'exercice est celui de la société, désigné par sa date de clôture.","Plus d'exercice du dossier.")
R(H,39,'Facultatif, il se fixe',T,"Rien : « comptes de l'exercice » de la société.","Même source.")
R(H,42,'Chaque cycle d’un exercice révisé' if 'Chaque cycle d’un exercice révisé' in ligne(H,42) else "Chaque cycle d'un exercice révisé",T,"Rien : page du dossier, lignes lues dans la société.","Outil interne.")
R(H,43,'ses soldes se lisent à l’ouverture' if 'ses soldes se lisent à l’ouverture' in ligne(H,43) else "ses soldes se lisent à l'ouverture",D,"Écrire : toujours dans les soldes de la société par le lien actif (soldes_comptes_jour) ; retirer « dans les soldes du dossier ».","Un seul jeu de soldes.")
R(H,51,'il fige la feuille dans une version',G,"Rien : garde les soldes copiés.","Dossier de travail lisible après la fin du lien.")
R(H,52,'Une feuille visée dont un solde lu',J,"Rien.","Solde de la société comparé à la version visée.")
R(H,54,'Quand la lettre de mission signée du dossier',T,"La clôture est celle de la société ; rien d'autre.","Révision propre au cabinet.")
R(H,55,'Dans la vue miroir de « Mon cabinet »',T,"Rien.","Vue miroir de la révision seulement.")

# ---------------- MISSIONS, EQUIPE ----------------
N='missions-du-cabinet.md'
R(N,22,'L’écriture de paie se saisit' if 'L’écriture de paie se saisit' in ligne(N,22) else "L'écriture de paie se saisit",J,"Rien : écriture de la société.","Même table.")
R(N,42,'L’écriture d’affectation et de distribution' if 'L’écriture d’affectation et de distribution' in ligne(N,42) else "L'écriture d'affectation et de distribution",J,"Rien.","Saisie dans la seule comptabilité.")
R(N,43,'Dans le dossier, le collaborateur comptable',J,"Rien ; la comptabilité de l'exercice est celle de la société.","Même source.")
Q='equipe-du-cabinet.md'
R(Q,33,'Sans signataire valable, un dossier',J,"Rien : vaut pour les gestes du cabinet sur la comptabilité de la société (le propriétaire de la société n'est pas bloqué).","Différence admise 2.")
R(Q,38,'collaborateur comptable : traite les pièces',J,"Rien.","Mêmes écritures.")
R(Q,39,'assistant : collecte et trie',J,"Rien.","Mêmes écritures.")
R(Q,52,'Le propriétaire règle seul les méthodes',T,"« plans standards » : méthode qui propose des subdivisions, pas le plan d'un dossier.","Un seul plan.")
R(Q,59,'aucun dossier ne se crée à la main',J,"Rien ; le plan et le cahier doivent perdre « client non lié ».","Tout dossier est d'un client lié : sa comptabilité a toujours une place, chez la société.")
R(Q,72,'À la fin d’un lien, le dossier' if 'À la fin d’un lien, le dossier' in ligne(Q,72) else "À la fin d'un lien, le dossier",G,"Le dossier garde : feuilles, visas avec soldes copiés, livrables remis (dont le FEC et les comptes annuels qu'il a produits). Retirer « production » au sens écritures, « ses mois se figent encore » et « l'exercice inachevé se termine hors de PILIQI » (il continue dans la société, comptabilite.md l. 17). Le cabinet ne lit plus les écritures : à soumettre.","La comptabilité reste chez la société, qui la garde dix ans.",300)
R(Q,74,'Dossiers, équipes, rôles et leur historique',G,"Rien.","Conservation du dossier de travail.")
R(Q,77,'la révision, les livrables remis',G,"Rien ; « les déclarations » restent selon les relevés B et C ; aucune écriture dans cette liste.","Liste à garder au cabinet.")

# ---------------- ISOLATION ----------------
I='isolation-cabinets.md'
R(I,30,'dans le dossier d’un client lié, sa comptabilité' if 'dans le dossier d’un client lié, sa comptabilité' in ligne(I,30) else "dans le dossier d'un client lié, sa comptabilité",E,"Vaut pour tout mode tenu dans PILIQI ; chaque ligne porte lien_id, cabinet_id et son auteur ; nommer l'écriture de soldes_comptes_jour (table d'un établissement) depuis le contexte du client ; « écriture d'un compte du cabinet » vaut aussi pour lettrages, banque, immobilisations, clôture, FEC.","C'est la seule porte du cabinet sur la comptabilité.")
R(I,30,'dans la révision d’un exercice' if 'dans la révision d’un exercice' in ligne(I,30) else "dans la révision d'un exercice",G,"Retirer « « Tenue dans PILIQI » » : vaut pour tout exercice révisé ; garder « jamais par une clé vers la société ».","Forme de clé à étendre à tous les outils du cabinet.")
R(I,31,'en « Tenue par mon cabinet », pour les rôles',D,"Retirer « jamais les écritures de la société » et les propositions : dans ce mode aussi le cabinet lit et tient la comptabilité de la société (conditions de comptabilite.md l. 20).","Une seule comptabilité. Remplace le sort du relevé C.")
R(I,32,'le nom d’un compte auxiliaire' if 'le nom d’un compte auxiliaire' in ligne(I,32) else "le nom d'un compte auxiliaire",J,"Retirer « comme dans un dossier ».","Une seule comptabilité.")
R(I,36,'les entrées de l’« À faire » de la comptabilité' if 'les entrées de l’« À faire » de la comptabilité' in ligne(I,36) else "les entrées de l'« À faire » de la comptabilité",J,"Rien.","Lues par le lien.")
R(I,52,'la production que le cabinet tient sur ce seul dossier',D,"Retirer de la vue miroir : exercices, écritures, banque, lettrage et clôture « du dossier » ; la société les lit dans sa comptabilité (brouillards marqués « en cours » avec l'auteur). Restent déclarations, révision, temps, livrables, questions.","La société n'a pas besoin d'un miroir de ses propres écritures. Remplace le sort du relevé C.")
R(I,68,'à la remise du FEC d’un exercice' if 'à la remise du FEC d’un exercice' in ligne(I,68) else "à la remise du FEC d'un exercice",D,"Retirer la ligne : le FEC naît dans la société.","Aucune copie. Remplace le sort du relevé C.")
R(I,69,'à la remise d’un livrable' if 'à la remise d’un livrable' in ligne(I,69) else "à la remise d'un livrable",E,"Retirer de la copie les comptes annuels, la liasse et le FEC d'une comptabilité tenue dans PILIQI ; restent attestation, plaquette, accusés et lettre de mission.","Ces pièces sont déjà chez la société.")
L='isolation-et-lectures.md'
R(L,34,'sa comptabilité : exercices et leur tenue',E,"Ajouter comptes et désignations, comptes auxiliaires, relevés, contrôles, suite des pièces ; retirer « FEC remis par le cabinet ».","Liste des tables uniques de la société.")
R(L,36,'et toute sa production (exercices, écritures',D,"Retirer « exercices, écritures » de la production du cabinet.","Ils sont à la société.")
R(L,49,'Les tables de la comptabilité d’un dossier' if 'Les tables de la comptabilité d’un dossier' in ligne(L,49) else "Les tables de la comptabilité d'un dossier",D,"Retirer toute la liste comptable (exercices, journaux, comptes, tiers, pièces, propositions, écritures, lettrages, relevés, opérations, rapprochements, soldes) et « clôture » ; garder la clé (societe_id, dossier_id, x_id) pour révision, échéances, livrables, lettres, temps, honoraires.","Plus de table comptable au dossier. Remplace le sort du relevé C.",300)
R('isolation-espace-de-la-societe.md',54,'la comptabilité de la société, dans son espace',J,"Ajouter « dans tout mode de tenue ».","Lecture déjà unique.")

# ---------------- CABINETS ----------------
B='cabinet-hors-des-etablissements.md'
R(B,39,'La production du cabinet (dossiers',D,"Retirer « exercices, écritures, rapprochements » de la production du cabinet.","Ils sont à la société.")
R(B,39,'Un livrable remis au client',G,"Le cabinet garde au dossier chaque livrable qu'il a remis.","Ce que le cabinet garde après la fin du lien.")
R(B,40,'En « Tenue dans PILIQI », les écritures',D,"Réécrire : quel que soit le mode, les écritures du cabinet sont celles de la société ; la production du cabinet n'a aucune comptabilité ; retirer « exercices « Tenue par mon cabinet » gardés au dossier terminé ».","Cœur de la seconde comptabilité.")
R(B,42,'Comptabilité des dossiers du cabinet',D,"Remplacer par « Outils du cabinet sur la comptabilité de ses clients ».","Renvoi à une seconde comptabilité.")
R(B,44,'La comptabilité de la société en « Tenue dans PILIQI »',E,"Écrire « la comptabilité de la société », sans le mode ; qui saisit suit le mode.","Une seule.")
R(B,44,'en « Tenue par mon cabinet », le cabinet lié produit',D,"Retirer « dans son dossier ».","Il les produit dans la société.")
CA='cabinets.md'
R(CA,15,'la comptabilité de la société et le FEC quand le client a « Comptabilité »',J,"Rien.","Mêmes droits, seule la place change.")
R(CA,16,'la « Tenue par mon cabinet », quand le client',J,"Préciser : la tenue est un état de l'exercice ; la « production » ne comprend aucune comptabilité.","Différence admise 1.")
R(CA,69,'la société garde ses pièces, sa comptabilité tenue',E,"Écrire « sa comptabilité » (tous modes).","Tout y est, même confié au cabinet.")
R(CA,82,'Quand il tient la comptabilité de la société, il ouvre',J,"Rien.","Même page « Pièces ».")
R(CA,92,'À ce rattachement, le dossier du client',D,"Retirer la copie : le cabinet ouvre par le lien la comptabilité de la société.","Aucune copie (déjà relevé par A).")
R(CA,93,'La copie d’un exercice' if 'La copie d’un exercice' in ligne(CA,93) else "La copie d'un exercice",D,"Retirer l'archive ; « part des à-nouveaux du dernier exercice clos » est la règle générale : rien ne se déplace au changement de mode.","Aucune copie (déjà relevé par A).")

# ---------------- TABLES DE LA BASE, VITESSE, CONSERVATION ----------------
R('tables-de-la-base.md',47,'Une table d’un dossier du cabinet' if 'Une table d’un dossier du cabinet' in ligne('tables-de-la-base.md',47) else "Une table d'un dossier du cabinet",J,"Rien : vaut pour les outils du cabinet restants.","Aucune table comptable n'en relève plus.")
R('tables-de-la-base.md',50,'une ligne de la société cliente vise son lien',J,"Rien : c'est la forme à donner à chaque table comptable de la société que le cabinet écrit (auteur à deux colonnes).","Clés composées du pont.")
R('tables-de-la-base.md',127,'un compte du cabinet ou de l’expert-comptable' if 'un compte du cabinet ou de l’expert-comptable' in ligne('tables-de-la-base.md',127) else "un compte du cabinet ou de l'expert-comptable",J,"Rien ; les écritures de comptabilité s'ajoutent aux actions nommées dans isolation-cabinets.md.","Écriture chez le client depuis son contexte.")
TS='tables-de-la-base-suite.md'
R(TS,16,'un déclencheur nommé refuse toute écriture dans les tables de production',E,"Retirer « écritures » et « le figement de ses mois » ; le même refus (lien fini) se pose sur les écritures d'un compte du cabinet dans les tables comptables de la société.","Les tables comptables ne sont plus celles du dossier.")
V='vitesse-et-tables-de-totaux.md'
R(V,18,'`lignes_a_lettrer`, table de la société, ou du cabinet',D,"Retirer « ou du cabinet pour un dossier ».","Société seule.")
R(V,19,'pour un total de la comptabilité (balance, grand livre)',J,"Rien.","Un seul contrôle de nuit.")
R(V,42,'les soldes d’une feuille maîtresse' if 'les soldes d’une feuille maîtresse' in ligne(V,42) else "les soldes d'une feuille maîtresse",D,"Retirer soldes_comptes_dossier_jour : lire soldes_comptes_jour par le lien ; contrôles de la comptabilité : une seule table (société).","Totaux doubles.")
R(V,68,'Comptabilité de la société et comptabilité d’un dossier' if 'Comptabilité de la société et comptabilité d’un dossier' in ligne(V,68) else "Comptabilité de la société et comptabilité d'un dossier",D,"Titre : « Comptabilité de la société ».","Une seule.")
R(V,70,'`soldes_comptes_dossier_jour`',D,"Retirer la ligne entière.","Totaux doubles.")
R(V,71,'brouillards, pièces qui attendent un geste',D,"Retirer « comme d'un dossier » ; index menés par la société.","Une seule.")
R(V,72,'`lignes_a_lettrer` (table de la société, ou du cabinet',D,"Table de la société seule, sans dossier.","Une seule.")
R(V,73,'listes : écritures par pages de 40',D,"Retirer l'index (societe_id, dossier_id, journal, date) ; « Journal des dossiers » reste.","Un seul index d'écritures.")
R('conservation-et-effacements.md',18,'La comptabilité de la société (écritures',E,"Retirer « et FEC remis par le cabinet » : le FEC est un FEC de la société.","Une seule conservation, dix ans, chez la société.")

# ---------------- AUTRES ----------------
F='abonnements-formules.md'
R(F,23,'« Comptabilité » ajoute la comptabilité générale',J,"Rien.","La tenue est un choix d'état.")
R(F,32,'« Mon cabinet » n’a les écritures' if '« Mon cabinet » n’a les écritures' in ligne(F,32) else "« Mon cabinet » n'a les écritures",E,"« Mon cabinet » n'a plus d'écritures à part : seulement la révision.","La société les lit dans sa comptabilité.")
R(F,44,'l’exercice en cours devient' if 'l’exercice en cours devient' in ligne(F,44) else "l'exercice en cours devient",J,"Rien.","Changement d'état, rien ne bouge.")
R(F,46,'un exercice passé « Tenue hors de PILIQI »',J,"Rien.","État de l'exercice.")
R('demandes-repetees.md',20,'dans la comptabilité d’un dossier du cabinet' if 'dans la comptabilité d’un dossier du cabinet' in ligne('demandes-repetees.md',20) else "dans la comptabilité d'un dossier du cabinet",D,"Réécrire : un geste du cabinet porte son jeton et s'inscrit au journal d'audit de la société et à celui du cabinet.","Les mêmes gestes, une seule fois.")
R('demandes-repetees.md',27,'Portent de même leur jeton et s’inscrivent au journal' if 'Portent de même leur jeton et s’inscrivent au journal' in ligne('demandes-repetees.md',27) else "Portent de même leur jeton et s'inscrivent au journal",T,"Rien.","Méthodes du cabinet.")
R('emails-audit-fichiers.md',91,'Un relevé bancaire importé, de la société ou d’un dossier' if 'Un relevé bancaire importé, de la société ou d’un dossier' in ligne('emails-audit-fichiers.md',91) else "Un relevé bancaire importé, de la société ou d'un dossier",E,"Retirer « ou d'un dossier du cabinet » (sauf décision pour « Recettes et dépenses »).","Une seule banque.")
R('emails-audit-fichiers.md',60,'Ni le FEC ni les écritures de la société',J,"Rien.","Produits dans la comptabilité.")
R('tableau-de-bord.md',47,'le lendemain de la fin d’un exercice' if 'le lendemain de la fin d’un exercice' in ligne('tableau-de-bord.md',47) else "le lendemain de la fin d'un exercice",E,"Dire « d'un exercice tenu dans PILIQI, par la société ou par le cabinet ».","L'« À faire » va à qui tient.")
R('tableau-de-bord.md',48,'Avec un expert-comptable déclaré actif ou un cabinet lié',E,"Une seule condition : « un expert-comptable, lié ou déclaré, qui tient la comptabilité » (comme le relevé B).","Même condition pour les deux.")
R('connexion-et-securite.md',33,'pour clôturer un exercice de la société ou produire son FEC',J,"Rien.","Un exercice, un FEC.")
R('ecrans.md',105,'le groupe « Mon cabinet », en fin de menu',E,"« Comptabilité » de « Mon cabinet » et « Le dossier vu par le cabinet » montrent la comptabilité de la société, pas une autre.","Pas de second écran d'écritures.")
R('nouveau-piliqi.md',21,'celle de chaque société (étape 5) comme la production',E,"Écrire « la comptabilité de chaque société, tenue par elle ou par son comptable ».","Une seule étude.")
R('lois-a-relire.md',121,'production-comptable-du-cabinet.md',E,"Renvoi à mettre à jour quand la règle « FEC d'un dossier » passe dans comptabilite.md.","Renvoi.")
R('lois-a-relire.md',150,'production-comptable-du-cabinet.md',E,"Retirer le renvoi « Chacun de ses mois se fige ».","Renvoi.")
R('CLAUDE.md',56,'Production comptable du cabinet : comptabilité d’un dossier' if 'Production comptable du cabinet : comptabilité d’un dossier' in ligne('CLAUDE.md',56) else "Production comptable du cabinet : comptabilité d'un dossier",E,"Nouveau résumé : tenue par le cabinet de la comptabilité de ses clients, honoraires, échéances, livrables, sans « comptabilité d'un dossier », « FEC d'un dossier » ni « propositions ».","Sommaire.")

# ---------------- PLAN ET CAHIER ----------------
def Rs(f, texte, sorte, change, raison):
    for n, l in enumerate(open(chemin(f), encoding='utf-8').read().split('\n'), 1):
        if texte in l:
            R(f, n, texte, sorte, change, raison, 280)
            return
    raise AssertionError((f, texte))

Rs('decoupage/cabinet.json', 'Elle ne sert qu’aux dossiers dont le cabinet tient', D, "Retirer la partie cabinet/bilan-d-ouverture : le bilan d'ouverture est celui de societe/tenue-de-l-exercice.", "Aucun client non lié, une seule comptabilité.")
Rs('decoupage/cabinet.json', 'factures reçues d’autres plateformes pour un dossier non lié' if 'factures reçues d’autres plateformes pour un dossier non lié' in open(PLAN+'/decoupage/cabinet.json',encoding='utf-8').read() else "factures reçues d'autres plateformes pour un dossier non lié", E, "Retirer les propositions de la « Tenue par mon cabinet » et le « dossier non lié ».", "Périmé (equipe l. 59) ; page « Pièces » unique.")
Rs('decoupage/cabinet.json', 'livrables d’un client non lié' if 'livrables d’un client non lié' in open(PLAN+'/decoupage/cabinet.json',encoding='utf-8').read() else "client non lié.", E, "Retirer « client non lié ».", "Tout dossier est d'un client lié.")
Rs('decoupage/cabinet.json', 'Écritures du dossier : brouillards', D, "La partie cabinet/ecritures n'est plus qu'une entrée vers societe/ecritures, sans tables (ecritures, lignes, périodes, imports, inventaire, FEC, soldes du dossier). Même sort pour cabinet/comptes et cabinet/banque.", "Plus de table comptable au dossier.")
Rs('decoupage/societe.json', 'les tables des écritures propres à la société', D, "Écrire : la partie societe/ecritures tient les écritures uniques (ecritures et lignes_ecriture passées au niveau Société).", "Elles ne sont plus « du dossier ».")
Rs('decoupage/societe.json', 'lettrages et lignes_lettrage sont des tables d’un dossier' if 'lettrages et lignes_lettrage sont des tables d’un dossier' in open(PLAN+'/decoupage/societe.json',encoding='utf-8').read() else "lettrages et lignes_lettrage sont des tables d'un dossier", D, "lettrages et lignes_lettrage passent à societe/lettrage.", "Société.")
Rs('cahier/2/partie-13-production-comptable-du-cabinet.md', 'ces tables tiennent la comptabilité des dossiers', D, "Retirer le paragraphe : ni client non lié ni comptabilité de dossier ; les tables comptables passent à la société.", "Source de la seconde comptabilité dans le plan.")
Rs('cahier/2/partie-11-banque-de-la-societe.md', 'que ce cahier ne décrit pas encore', E, "Décrire ces tables à partir de celles du dossier passées au niveau Société.", "Manque au cahier (R242).")

# compléments hors motifs du premier repérage
R(K,25,'importé d’un FEC de l’exercice précédent' if 'importé d’un FEC de l’exercice précédent' in ligne(K,25) else "importé d'un FEC de l'exercice précédent",J,"Rien.","Forme du bilan d'ouverture, la même pour les deux.")
R(I,20,'les autorisations qu’il accorde au cabinet' if 'les autorisations qu’il accorde au cabinet' in ligne(I,20) else "les autorisations qu'il accorde au cabinet",J,"Rien.","Le cabinet lit le mode de tenue, état de l'exercice.")
R(I,33,'dossier et sa comptabilité',J,"Rien sur le fond ; « sa comptabilité » désigne celle du client.","Lecture par le lien.")
R(N,15,'aux rôles qui tiennent la comptabilité du dossier',J,"Écrire « la comptabilité du client ».","Aucune comptabilité propre au dossier.")
R(M,12,'qu’il montre par période dans sa comptabilité' if 'qu’il montre par période dans sa comptabilité' in ligne(M,12) else "qu'il montre par période dans sa comptabilité",J,"Rien.","Comptabilité de la société.")
R(M,29,'chaque exercice est « Tenue hors de PILIQI »',J,"Rien.","État de l'exercice.")
R(P,31,'chaque dossier a ses échéances fiscales et juridiques',T,"Selon la consigne, l'échéancier reste un outil du cabinet ; il ne tient aucune écriture. Le relevé B propose au contraire une seule table d'échéances dans la société pour le cabinet lié et le déclaré : à trancher avant d'écrire.","Signalé pour ne pas écrire deux réponses contraires.")

# compléments demandés à la relecture
R(I,66,'au rattachement d’une déclaration à son cabinet' if 'au rattachement d’une déclaration à son cabinet' in ligne(I,66) else "au rattachement d'une déclaration à son cabinet",D,"Retirer la copie de la comptabilité : le cabinet la lit et la tient chez la société par le lien. « Charges » et « déclarations de TVA » : voir le relevé C.","Aucune comptabilité ne se recopie.")
R(I,37,'le nombre d’opérations non affectées' if 'le nombre d’opérations non affectées' in ligne(I,37) else "le nombre d'opérations non affectées",J,"Rien : opérations de banque de la société.","Lecture par le lien.")
R(P,39,'le cabinet qui les dépose hors de PILIQI note',E,"La note du dépôt porte sur les comptes et la liasse de la société : une seule note, chez la société, que le cabinet lié fait comme le déclaré (comptabilite-cloture l. 18 ; voir le relevé B).","Un seul jeu de comptes, un seul dépôt.")
R(Q,36,'clôture les périodes',J,"Rien : les périodes sont les mois de la société.","Mêmes mois.")
R(Q,36,'remet les livrables au client',E,"La remise ne copie que ce que le cabinet produit ; comptes annuels, liasse et FEC sont déjà chez la société (voir production l. 37).","Pas de seconde pièce.")
R(Q,73,'le cabinet répond de ce qu’il en tire' if 'le cabinet répond de ce qu’il en tire' in ligne(Q,73) else "le cabinet répond de ce qu'il en tire",E,"Retirer « écritures » de ce que le cabinet garde dans ses dossiers : elles sont chez la société, qui en répond comme des données qu'elle tient.","Les écritures ne sont plus au dossier.")
R('facture-electronique.md',63,'le lettrage du cabinet ne sert',E,"Dire « la CA3 du comptable » et « le lettrage de qui tient la comptabilité » (comme le relevé B).","Un seul lettrage.")
R(K,61,'Les subdivisions et les désignations sont des tables de la société',J,"Rien : c'est la cible de comptes_dossier.","Plan unique de la société.")
R('cabinets-suite.md',66,'fin du lien et écriture de production du dossier',E,"Test à réécrire : « fin du lien et écriture du cabinet dans la comptabilité de la société ».","Il n'y a plus d'écriture propre au dossier.")
R(C,60,'journaux : par établissement',J,"Rien : seuls codes de journaux.","Voir journaux_dossier.")
R(C,79,'Comptes annuels, liasse fiscale, bilan d’ouverture' if 'Comptes annuels, liasse fiscale, bilan d’ouverture' in ligne(C,79) else "Comptes annuels, liasse fiscale, bilan d'ouverture",J,"Rien.","Renvoi.")
R(V,69,'`soldes_comptes_jour`',J,"Rien sur le texte : reste la seule table des soldes.","Voir soldes_comptes_dossier_jour.")

# une rangée « juste » ne demande aucun changement
passer = {(C,'12'),(C,'15'),(C,'27'),(P,'21'),(I,'32'),(N,'15'),(CA,'16'),(K,'39'),('isolation-espace-de-la-societe.md','54')}
passer_t = {'comptes_bancaires_societe','operations_bancaires','soldes_comptes_jour'}
faits = set()
for r in rows:
    if r[3] == J and ((r[0], r[1]) in passer or r[0] in passer_t):
        r[3] = E
        faits.add((r[0], r[1]) if (r[0], r[1]) in passer else r[0])
assert faits == passer | passer_t, (passer | passer_t) - faits
for r in rows:
    if r[3] == J:
        assert r[4].startswith(('Rien', 'Gardée telle quelle')), r[:2] + [r[4]]
        assert not re.search(r'Ajouter|Écrire|Retirer|Préciser|reçoit|Dire |Remplacer', r[4]), r[:2] + [r[4]]

# ---------------- ECRITURE ----------------
def net(c):
    return re.sub(r'[\t\r\n]+', ' ', c).strip()
rows = [[net(c) for c in r] for r in rows]
for r in rows:
    assert len(r) == 6 and r[3] in SORTES, r
    assert len(r[2]) <= 300, (r[0], r[1], len(r[2]))
    assert all(r), r
with open(OUT + '/releve-D.tsv', 'w', encoding='utf-8') as o:
    o.write('fichier ou table\tligne ou partie\textrait ou niveau\tsorte\tce qui doit changer\traison\n')
    for r in rows:
        o.write('\t'.join(r) + '\n')

# tables de la tâche et de l'inventaire
tables = [r[0] for r in rows if not r[1].isdigit()]
demandees = "ecritures lignes_ecriture periodes_comptables journaux_dossier comptes_dossier tiers_dossier lettrages lignes_lettrage comptes_bancaires_dossier operations_bancaires_dossier releves_bancaires rapprochements_bancaires clotures_exercice_dossier soldes_comptes_dossier_jour fec_generes imports_ecritures travaux_inventaire pieces_dossier propositions_ecriture".split()
assert not [t for t in demandees if t not in tables]
inv = {l.split('\t')[0] for l in open(PLAN + '/donnees/tables-par-partie.tsv', encoding='utf-8')}
assert not [t for t in tables if not t.startswith('(') and t not in inv], [t for t in tables if t not in inv]
print('rangées', len(rows))
from collections import Counter
print(Counter(r[3] for r in rows))
print(sum(1 for r in rows if not r[1].isdigit()), 'rangées de tables')

# lignes du grep non reprises
reste = []
for l in open(OUT + '/grep-D.txt', encoding='utf-8'):
    if l.startswith('== '):
        f, n = l[3:].split(':')[0], int(l.split(':')[1].split()[0])
        if (f, n) not in vus:
            reste.append((f, n))
print('non reprises', reste)
MOTIFS = {
 ('cabinets.md', 60): "liste des droits jamais accordés (fiches, vente, caisse) : pas de comptabilité ni de tenue",
 ('organisation-du-travail.md', 47): "sauvegarde des copies de travail Git : sans rapport avec la comptabilité",
}
RELUES = {
 ('isolation-cabinets.md', 29): "paie et juridique, lignes de la société : pas de comptabilité ni de tenue",
 ('production-comptable-du-cabinet.md', 32): "états et montants des échéances : pas d'écriture ; échéances traitées par le relevé B et la ligne 31",
 ('production-comptable-du-cabinet.md', 33): "rappel et remise des échéances : pas d'écriture ; relevé B",
 ('equipe-du-cabinet.md', 47): "lecture par rôle : pas de comptabilité à part",
 ('equipe-du-cabinet.md', 75): "conservation des échanges : relevés des échanges",
 ('equipe-du-cabinet.md', 76): "vigilance anti-blanchiment : outil du cabinet sans écriture",
}
assert not (set(RELUES) & vus), set(RELUES) & vus
assert set(reste) == set(MOTIFS), reste
with open(OUT + '/releve-D-exclus.txt', 'w', encoding='utf-8') as o:
    o.write('Lignes relevées par grep_D.py et non reprises dans releve-D.tsv\n')
    for (f, n) in reste:
        o.write('%s:%d\t%s\n' % (f, n, MOTIFS[(f, n)]))
    o.write('Lignes relues hors motifs et non reprises\n')
    for (f, n), m in RELUES.items():
        o.write('%s:%d\t%s\n' % (f, n, m))
