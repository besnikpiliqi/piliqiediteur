"""Écrit plan-lot2.json : les points du lot 2 de W30, chacun avec le début de sa ligne lu au dépôt.

Usage : python3 -I generer_plan.py [--depot CHEMIN] SORTIE.json
"""
import json
import re
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textes_cb  # noqa: E402  (textes exacts des points de cabinets.md)

DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30'
R = '.claude/rules/'

# Textes communs : chaque point qui les écrit les reprend tels quels.
T = {
    'etats': '« lié » et « au lien terminé »',
    'fenetre': '« Inviter un client »',
    'depart': '« Quitter PILIQI »',
    'refus': '« Seul un client lié à votre cabinet a une fiche et des factures ici. »',
    'relation_finie': '« La relation a pris fin le JJ/MM/AAAA »',
    'relation_continue': '« La relation continue hors de PILIQI »',
    'a_regler': '« [Client] : [montant] de provision ou de crédit reste à régler depuis la fin du lien. »',
    'message_neutre': '« Le lien avec [dénomination] (SIREN [SIREN]) a pris fin le JJ/MM/AAAA. »',
    'message_depart': '« Votre cabinet [dénomination] a quitté PILIQI : votre lien avec lui a pris fin le JJ/MM/AAAA. Vous gardez vos pièces, votre comptabilité tenue dans PILIQI, les livrables remis et les CA3 déposées pour vous. »',
}

MARQUES = ('Marques permises, chacune sur la seule partie qu\'elle couvre : « (décision de l\'éditeur) », '
           '« (décision de Claude) », « (décision de Claude, option recommandée) » ; jamais un code de l\'étude '
           '(K, C, E, N, PO, P, Q), ni une date de décision, ni une citation de l\'éditeur.')

P = []


def pt(ident, fichier, ligne, groupe, quoi, source, questions=(), marque=''):
    P.append({
        'id': ident, 'fichier': fichier, 'ligne': ligne, 'groupe': groupe, 'quoi': quoi,
        'source': source, 'questions': list(questions), 'lot': '2',
        'marque': marque or 'décision de Claude, option recommandée, sur la seule partie nouvelle ; les marques existantes de la ligne restent',
    })


# ---------------------------------------------------------------- G1 : cabinets.md (39 452 caractères, 548 de marge)
C = R + 'cabinets.md'
PLAFOND_CABINETS = 450  # écart total permis, marques comprises (le fichier reste sous 40 000 avec au moins 98 de marge)
EXACT = ('Texte exact : le champ « apres_exact » de ce point, qui remplace la ligne entière (« avant » relu au dépôt) ; '
         'son écart, marques comprises, est dans « ecart ». ')
pt('cb17', C, 17, 'G1',
   EXACT + 'Remplacer la phrase d\'historique « , où ce fichier s\'est partagé le 15/12/2026 pour rester sous 40 000 caractères » par le seul renvoi « ; seulement ses clients liés, invitation d\'un client, fin d\'un lien et départ d\'un cabinet : voir `cabinets-suite.md` » ; les mots « Le cabinet hors des établissements de son client : voir `cabinet-hors-des-etablissements.md` » restent tels quels.',
   'renvoi vers le fichier nouveau (règle des fichiers sous 40 000 caractères, « renvoi seulement s\'il y a la place »)',
   marque='renvoi seul, sans marque')
pt('cb24', C, 24, 'G1',
   EXACT + 'Après « y facture ses honoraires », ajouter « à ses seuls clients liés » ; le reste de la ligne, réécrit par W29, ne change pas, et les mots « Établissement et honoraires » (cités ailleurs) restent ; la marque de la ligne, « (décision de l\'éditeur, précisée par Claude, option recommandée) », couvre l\'ajout.',
   'décision de l\'éditeur (honoraires aux seuls clients liés) ; B2 ; C2',
   marque='« à ses seuls clients liés » : décision de l\'éditeur, à ajouter à la marque de la ligne')
pt('cb26', C, 26, 'G1',
   EXACT + 'Réécrire en plus court : la fiche ne naît que du dossier d\'un client lié (décision de l\'éditeur), avec l\'identité du client (dénomination, SIREN, adresse) lue dans son identité légale ; « Nouveau client » n\'y propose que « Depuis un dossier », sans saisie à la main ni import ; la fiche ne demande pas de lettre de mission signée dans PILIQI (QW30-10, option a) : « depuis la lettre de mission du dossier » devient « du dossier ». Retirer « ou se tape pour un client qui n\'est pas sur PILIQI » et « la saisie à la main restant possible ».',
   'décision de l\'éditeur (option A : aucune fiche hors des clients liés) ; QW30-10 (option a) ; A1 ; C3 ; N3', ['QW30-10'],
   marque='naissance du seul dossier lié : « (décision de l\'éditeur) » sur ces mots ; le reste : « (décision de Claude, option recommandée, QW30-10) » en fin de ligne')
pt('cb31', C, 31, 'G1',
   EXACT + 'Remplacer la première phrase « Un cabinet validé crée et travaille ses dossiers non liés avant sa vérification » par « Un cabinet validé n\'a, avant sa première vérification, ni dossier ni client lié » (« première » : une correction de son SIREN remet la vérification à faire, ses liens restant, l. 33) ; garder mot pour mot « Un cabinet validé », que cite la l. 35, et le reste de la ligne (tant qu\'il n\'est pas validé… ; Suspendu ou fermé…).',
   'décision de l\'éditeur (option A) ; A3 ; PO6 (« voulu par la décision »)',
   marque='aucune marque : conséquence de deux décisions de l\'éditeur (aucun dossier sans lien ; aucun lien avant la vérification, même ligne), voulue par la décision (relevé PO6) ; la ligne reste une décision de l\'éditeur')
pt('cb34', C, 34, 'G1',
   EXACT + 'Remplacer « sa suspension ou sa résiliation suspend seulement l\'accès. » par « sa suspension suspend seulement l\'accès ; son départ met fin à tous ses liens (voir `cabinets-suite.md`) (décision de Claude, option recommandée). » ; le nom du geste ({{depart}}), sa date d\'effet et les clients prévenus sont dans cabinets-suite.md, « Départ d\'un cabinet ». Le début de la ligne (révocation, radiation) ne change pas.',
   'K5 ; E4 (option a appliquée en attendant la réponse)', ['E4'],
   marque='« (décision de Claude, option recommandée) » écrit sur la ligne, après le renvoi')
pt('cb35', C, 35, 'G1',
   EXACT + 'Seul le renvoi final « (ci-dessus, « Un cabinet validé crée et travaille ») » devient « (ci-dessus, « Un cabinet validé ») », parce que la l. 31 change (point cb31) ; rien d\'autre ne change (la part du lot 1 reste).',
   'A4 ; lien avec cb31', marque='renvoi seul, marques existantes inchangées')
pt('cb39', C, 39, 'G1',
   EXACT + 'Remplacer « ses dossiers, liés ou non, » par « ses dossiers, liés ou au lien terminé, » ; le reste de la ligne ne change pas.',
   'décision de l\'éditeur (option A) ; A5 ; N4', marque='aucune marque nouvelle (correction d\'un mot)')
pt('cb43', C, 43, 'G1',
   EXACT + 'Remplacer « et met fin à un lien. » par « et met fin à un lien, que le signataire finit aussi par le refus de la mission (voir `cabinets-suite.md`) (décision de Claude, option recommandée). » ; les causes de la fin et leurs messages sont dans cabinets-suite.md, « Causes de la fin d\'un lien ». Le reste ne change pas.',
   'K2 (option a)', marque='« (décision de Claude, option recommandée) » écrit sur la ligne, après le renvoi')
pt('cb44', C, 44, 'G1',
   EXACT + 'Remplacer « Il invite depuis le dossier du client, uniquement par son SIREN et l\'adresse e-mail à laquelle part le lien » par « Il invite par {{fenetre}}, uniquement par son SIREN, l\'adresse e-mail à laquelle part le lien et l\'établissement de facturation de son futur dossier (décision de l\'éditeur, précisée par Claude, option recommandée) » : « uniquement » reste ; le choix des établissements et des activités reste à la l. 48 ; l\'établissement proposé d\'office et la même fenêtre pour un SIREN inscrit ou non sont dans cabinets-suite.md (3) ; garder « en redonnant son mot de passe », l\'e-mail qui nomme le cabinet, « Un cabinet a au plus une invitation ouverte par SIREN, sans aucune unicité dans tout le logiciel. ».',
   'décision de l\'éditeur (aucun dossier avant le lien) ; A6 ; N2 ; K3 ; K4 ; PO2 a',
   marque='« (décision de l\'éditeur, précisée par Claude, option recommandée) » après les champs de l\'invitation')
pt('cb51', C, 51, 'G1',
   EXACT + 'Remplacer « L\'e-mail et le téléphone que le cabinet a saisis dans son dossier ne remplissent que ce que ces registres ne donnent pas ; la personne les voit à l\'activation » par « L\'adresse de l\'invitation ne remplit que l\'adresse e-mail ; la personne la voit à l\'activation » ; garder « et le propriétaire les corrige ensuite dans sa société, où il complète ce qui manque encore » (au singulier : « la corrige »), suivi de « (décision de l\'éditeur, précisée par Claude, option recommandée) » ; aucun téléphone ne vient du cabinet.',
   'décision de l\'éditeur (aucun dossier avant le lien) ; A7 ; K3 ; PO7 a',
   marque='« (décision de l\'éditeur, précisée par Claude, option recommandée) » en fin de la phrase changée ; la marque du message du registre reste')
pt('cb71', C, 71, 'G1',
   EXACT + 'Après « une facture d\'honoraires impayée se relance comme toute facture, dans l\'établissement du cabinet », ajouter « , même après la fin du lien (décision de Claude, option recommandée) » ; le reste (art. 168, rétention hors de PILIQI) et sa marque « (décision de Claude) » ne changent pas.',
   'A10 ; option a de Claude sur la fin du lien (factures déjà émises corrigeables, payables et relançables), écrite « option recommandée »',
   marque='« (décision de Claude, option recommandée) » sur l\'ajout ; « (décision de Claude) » reste en fin de ligne')
pt('cb101', C, 101, 'G1',
   EXACT + 'Remplacer « Il garde : clients, » par « Il garde : clients liés, » ; la phrase de la loi (registre et clôtures dès un paiement d\'un particulier, espèces) reste, un entrepreneur individuel lié pouvant payer comme particulier.',
   'B3 (part du lot 2) ; C2 ; C18 a', marque='aucune marque nouvelle')

# ---------------------------------------------------------------- G1 : fichier nouveau cabinets-suite.md
S = R + 'cabinets-suite.md'
pt('NEW-cabinets-suite', S, 'nouveau:cabinets-suite.md', 'G1',
   'Créer `.claude/rules/cabinets-suite.md` (sous 40 000 caractères ; prévu : 14 000 à 18 000), clé `paths` identique à celle de `cabinets.md` (cinq chemins), titre « # Cabinets d\'expertise comptable, suite », phrase d\'en-tête : « Suite de « Cabinets d\'expertise comptable » (`cabinets.md`), mise à part pour rester sous 40 000 caractères : ses règles sont de celles-là, avec la même priorité ; une nouvelle décision de ce thème s\'écrit ici, à la place de celle qu\'elle change. » (sans date). Puis ces sections, une règle par puce :\n'
   '(1) « Seulement ses clients liés » : un cabinet ne travaille et ne facture dans PILIQI qu\'avec ses clients liés ; un client lié est une société dont le lien avec le cabinet, par « Votre comptable », n\'a pas pris fin, le lien né du rattachement d\'une déclaration compris ; un client hors de PILIQI n\'y a ni dossier, ni fiche client, ni facture, ni provision (décision de l\'éditeur) ; un client suspendu reste lié et se facture, seule la fin du lien l\'empêche (décision de Claude, option recommandée) ; le moteur de vente d\'un établissement du cabinet n\'encaisse que ses propres factures, jamais pour le compte d\'un client.\n'
   '(2) Garde « client lié » : toute nouvelle fiche client et toute nouvelle facture d\'un établissement d\'un cabinet, quel que soit son chemin (« Honoraires à facturer », facture tapée, facture ou reçu d\'acompte de la provision), exigent une fiche reliée à un dossier dont le lien n\'a pas pris fin ; la fiche naît seulement par « Depuis un dossier », sans saisie à la main ni import ; un dossier lié a sa fiche et ses factures tapées sans lettre de mission signée dans PILIQI, seuls « Honoraires à facturer » et la provision demandant la lettre signée (QW30-10) ; le serveur relit la garde dans la transaction de l\'écriture, la ligne du lien verrouillée en partage (voir `isolation-cabinets.md`, la lecture de la garde) et la base la garantit (voir « Tables de la base, suite ») ; elle ne lit que les dossiers et les liens du cabinet, jamais une société inscrite ; son refus est toujours {{refus}}, quel que soit le motif (pas de dossier, lien fini, SIREN inscrit ou non, SIREN d\'un cabinet), sans nommer la société ni son état ; restent permis, même le lien fini : sur une facture déjà émise, l\'avoir, le paiement noté, le lien de paiement et la relance ; sur une provision non imputée, la note de sa répartition et l\'avoir d\'acompte de la part rendue (voir « Production comptable du cabinet »).\n'
   '(3) Fenêtre {{fenetre}} : SIREN, adresse e-mail, établissement de facturation (proposé d\'office quand le cabinet n\'en a qu\'un), établissements et activités choisis dans la liste lue au seul répertoire Sirene ; mot de passe redemandé ; la même fenêtre que le SIREN soit inscrit ou non ; aucun téléphone ; son aide dit qu\'une invitation refusée, retirée ou expirée ne laisse aucun dossier et que la vigilance déjà faite reste alors au cabinet, qui la garde lui-même cinq ans ; la liste des invitations montre les invitations ouvertes et « En attente », sans dossier ; aucun dossier ne se crée à la main : un dossier naît seulement dans la transaction d\'un lien (voir « Équipe et dossiers du cabinet »).\n'
   '(4) Une invitation ouverte d\'un SIREN qui s\'inscrit lui-même avant de l\'accepter devient, à la validation de la société, une demande de rattachement, comme si le SIREN était inscrit à l\'envoi, sans les établissements choisis par le cabinet ; l\'établissement de facturation choisi reste à l\'invitation.\n'
   '(5) Page de l\'invitation : au-dessus du bouton, le texte qui informe le client : « [Cabinet] utilise PILIQI gratuitement, hors une commission de [prix] HT sur chacun de ses propres paiements en ligne, et ne reçoit rien de l\'éditeur pour vous inviter. Vous payez votre abonnement, dont « Votre comptable » ([prix] HT par mois). Vous pouvez refuser. Si vous retirez « Votre comptable » ou changez de cabinet, vous gardez votre compte et vos données. » ; chaque prix est lu au moment de l\'affichage, jamais écrit dans le code (voir « Commission du paiement en ligne », « Annonce »).\n'
   '(6) « Causes de la fin d\'un lien » : le geste du propriétaire du client ou du cabinet (voir `cabinets.md`) ; le refus de la mission noté dans le dossier par le propriétaire ou le signataire du cabinet, qui fait passer le dossier « au lien terminé » et fait partir de sa date les cinq ans de la vigilance ; le retrait de « Votre comptable » (voir « Abonnements · forfait et fonctions ») ; la résiliation de la société cliente, la résolution de son contrat pour impayé et la fin de son abonnement par l\'éditeur sans faute de sa part (voir « Abonnements »), chacune quand elle prend effet, dans la transaction de la tâche qui l\'applique, comme le retrait de la fonction ; la clôture d\'une société non validée ; la révocation de la société ; la révocation ou la radiation du cabinet ; le départ du cabinet ; le lien ou la déclaration d\'un autre cabinet ; la suspension d\'une société cliente (impayé, éditeur) garde le lien en lecture, un bandeau disant son état ; la déclaration d\'un expert-comptable hors de PILIQI n\'est pas un lien et continue en lecture dans une société résiliée.\n'
   '(7) Message au cabinet : « à l\'initiative du client » (voir `cabinets.md`, fin décidée du côté du client) pour le geste du propriétaire du client, le retrait de « Votre comptable », la résiliation que la société a demandée et le lien ou la déclaration d\'un autre cabinet ; {{message_neutre}} pour la révocation, la résolution du contrat pour impayé, la fin de l\'abonnement par l\'éditeur sans faute de la société et la clôture d\'une société non validée.\n'
   '(8) Effets de la fin d\'un lien (renvois seulement, sans répéter) : dossier « au lien terminé » (voir « Équipe et dossiers du cabinet ») ; honoraires, provision et crédit (voir « Production comptable du cabinet ») ; copie des échanges (voir « Échanges entre le comptable et la société ») ; fin de la relation et vigilance (voir « Équipe et dossiers du cabinet ») ; une réactivation ou une reprise de « Votre comptable » ne fait revivre aucun lien.\n'
   '(9) « Départ d\'un cabinet » : le geste {{depart}} remplace pour un cabinet « Résilier », avec les gardes de la résiliation (propriétaire seul, double authentification redemandée, nom du cabinet retapé) ; il prend effet à la fin du jour choisi, aujourd\'hui ou plus tard, et s\'annule jusque-là ; avant la confirmation et dans l\'e-mail qui la confirme, il liste sans bloquer les provisions non imputées, les crédits de clients, les factures encore dues, les invitations et demandes ouvertes, chacun lu sur son index (voir « Tables de la base, suite ») ; jusqu\'à la date d\'effet, les liens durent : le cabinet facture et impute ses provisions, ou les constate par un avoir d\'acompte, impute ou rembourse les crédits, par les gestes ordinaires ; au jour où il prend effet, sa société passe en lecture seule : ce qui reste se règle hors de PILIQI, sans note de répartition ni « À faire » (QW30-7) ; l\'export complet se demande à tout moment et porte la vigilance de chaque dossier, que le cabinet garde lui-même cinq ans (CMF, L. 561-12) (QW30-8) ; au jour où il prend effet, dans la transaction de la tâche qui l\'applique, chaque lien finit avec les effets d\'une fin décidée du côté du cabinet, chaque invitation et demande ouverte passe « Close », et le propriétaire de chaque client lit dans son « À faire » et par e-mail {{message_depart}} ; « Effacer maintenant » ne s\'ouvre qu\'une fois toutes les copies de fin de lien remises (voir « Données personnelles », « Départ ») ; après son effet, la société du cabinet est « Résiliée », en lecture seule, comme une société résiliée, et un cabinet réactivé ne retrouve aucun lien (décret n° 2012-432, art. 156 et 163, dernier alinéa ; RGPD, art. 28, § 3, g).\n'
   '(10) Tests de ces règles : chaque cause de fin d\'un lien et son message, la résolution pour impayé et la fin de l\'abonnement par l\'éditeur comprises ; la garde (fiche et facture permises pour un client lié, suspendu compris, refusées sans dossier, lien fini, SIREN inscrit, non inscrit ou de cabinet, même message) ; « Nouveau client » d\'un établissement du cabinet sans saisie à la main ni import ; une fiche et une facture tapée d\'un dossier lié sans lettre signée, « Honoraires à facturer » et la provision refusés sans elle ; la répartition d\'une provision non imputée (part rendue et part gardée dont la somme égale le reste, refus d\'une somme différente d\'un centime de part et d\'autre, d\'une part négative et d\'une seconde note ; avoir d\'acompte de la part rendue ; crédit imputé ou remboursé ; « À faire » fermé quand tout est noté et le crédit soldé, ouvert tant qu\'il reste un centime) ; limites du jour d\'effet d\'une résiliation et d\'un départ (dernier instant du jour et premier du lendemain, en instants UTC au calendrier du siège) ; départ ou révocation du cabinet avec une provision non imputée (aucune note ni « À faire » ; la liste du départ la montre avant) ; fin du lien et émission, ou fin du lien et note de la répartition, en même temps (groupe `concurrence`) ; isolation (fiche d\'un autre établissement du cabinet, dossier d\'un autre cabinet, client d\'un autre cabinet) ; chaque geste de la fenêtre {{fenetre}}, de la liste des invitations, de la répartition d\'une provision et de {{depart}} en navigateur (`tests/Browser`).\n'
   'Les marques suivent celles de la source de chaque puce ; ' + MARQUES,
   'décision de l\'éditeur (option A, honoraires aux seuls clients liés) ; C2 ; N5 ; N3 ; C4 ; C17 ; PO14 ; N2 ; K3 ; K4 ; C19 ; C23 ; C12 (§ 4.3 de l\'étude de déontologie, texte non écrit par le lot 1) ; K1 ; K2 ; K5 ; E4 ; C6 ; C7 ; C8 ; C9 ; N10 ; critique-du-releve § 2.6 et § 2.7 ; DROIT-a ; DROIT-d ; critique du plan (défauts A2, B2, B7, B9, B10 et remarques)',
   ['QW30-7', 'QW30-8', 'QW30-10', 'E1', 'E4'],
   marque='par puce : (1) première phrase décision de l\'éditeur, le reste décision de Claude, option recommandée ; (2) décision de Claude, option recommandée, et, pour la lettre de mission, décision de Claude, option recommandée, QW30-10 ; (9) décision de Claude, option recommandée, QW30-7 et QW30-8 ; les autres : décision de Claude, option recommandée')

# ---------------------------------------------------------------- G1 : cabinet-hors-des-etablissements.md
H = R + 'cabinet-hors-des-etablissements.md'
pt('hc33', H, 33, 'G1',
   'Remplacer « dans une société suspendue ou résiliée » par « dans une société suspendue et, pour la seule déclaration, résiliée ; la résiliation de la société met fin à son lien le jour où elle prend effet (voir `cabinets-suite.md`, « Causes de la fin d\'un lien ») ».',
   'K1 (option a)', marque='résiliation : décision de Claude, option recommandée ; la marque existante reste')
pt('hc40', H, 40, 'G1',
   'Remplacer « dossiers non liés et exercices « Tenue par mon cabinet » d\'un client lié » par « exercices « Tenue par mon cabinet » de ses clients liés, gardés en lecture seule quand le dossier est au lien terminé ».',
   'décision de l\'éditeur (option A) ; A32', marque='aucune marque nouvelle')

# ---------------------------------------------------------------- G1 : isolation-cabinets.md
I = R + 'isolation-cabinets.md'
pt('ic33', I, 33, 'G1',
   'Remplacer « (active, suspendue, résiliée, close) » par « (active ou suspendue) » ; tout le reste de la ligne, dont le texte du lot 1 sur la place, ne change pas.',
   'K1 ; D4 passé « à changer »', marque='aucune marque nouvelle')
pt('ic39', I, 39, 'G1',
   'Remplacer « pour créer la fiche client d\'un client lié depuis la lettre de mission de son dossier, ou la reprendre (décision de Claude, option recommandée) » par « pour créer la fiche client d\'un client lié depuis son dossier, ou la reprendre (décision de Claude, option recommandée, QW30-10) » (même règle que cabinets.md, point cb26). Ajouter, à la fin de la ligne avant son « ; » final : « et, pour la garde « client lié », le seul état du lien du dossier de la fiche, relu dans le cabinet sous verrou partagé dans la transaction de l\'écriture, jamais rien d\'une société inscrite (voir `cabinets-suite.md`) » ; la marque de la ligne s\'étend.',
   'B10 ; N3 ; critique-du-releve § 2.6 ; QW30-10 (option a)', ['QW30-10'])
pt('ic40', I, 40, 'G1',
   'Remplacer « dans l\'établissement de facturation du dossier » et « filtrée par cet établissement et par la fiche client du dossier » par « de toutes les fiches du dossier, dans chaque établissement de facturation qu\'il a eu » et « filtrée, pour chaque fiche, par son établissement et par la fiche, que la référence de la fiche vers le dossier désigne » ; garder l\'index (etablissement_id, client_id, date) et `totaux_a_encaisser` ; « ni la caisse de cet établissement » devient « ni la caisse de ces établissements ». La ligne finit par « (décision de Claude). » : remplacer ce « . » final par « ; de même, dans l\'espace du cabinet, pour son propriétaire, l\'« À faire » {{a_regler}} et la liste de {{depart}}, qui lisent dans chaque établissement du cabinet les provisions non imputées, les crédits et les factures encore dues de ses clients, sur les index de « Tables de la base, suite », sans ouvrir les autres documents ni la caisse (décision de Claude, option recommandée). ». Même règle que equipe-du-cabinet.md, l. 44 et 64 (points eq44 et eq64).',
   'K6 (option a) ; D5 passé « à changer » (contradiction avec equipe-du-cabinet.md, l. 64) ; critique du plan, défaut B10 (lectures hors de l\'établissement)',
   marque='« (décision de Claude, option recommandée) » sur l\'ajout ; la marque existante de la ligne reste')
pt('ic49', I, 49, 'G1',
   'Ajouter aux colonnes de la table des invitations : « adresse e-mail de l\'invitation, établissement de facturation choisi (clé composée (societe_id, etablissement_id) vers un établissement du cabinet), établissements et activités choisis au répertoire Sirene, sans téléphone ni dossier » ; la lecture de la société reste limitée aux colonnes nommées ; garder l\'index unique partiel (cabinet, SIREN).',
   'A33 ; K3 ; K4 ; PO2 a ; PO7 a')
pt('ic54', I, 54, 'G1',
   'Remplacer « jamais le foyer fiscal d\'un dirigeant, dossier du cabinet sans lien avec la société » par « jamais le foyer fiscal d\'un dirigeant, donnée du cabinet rattachée au dossier, que la société ne lit jamais ».',
   'A34 ; N6 ; C16 a', marque='la marque existante reste')
pt('ic77', I, 77, 'G1',
   'Remplacer « décidée du côté du client » par « décidée du côté du client ou née de sa résiliation, de sa clôture ou de sa révocation », et « marqué « lien terminé » » par « passé « au lien terminé » » (nom de l\'état, equipe-du-cabinet.md, l. 61).',
   'A36 ; K1 ; N4', marque='aucune marque nouvelle')
pt('ic78', I, 78, 'G1',
   'Ajouter à la liste copiée « pièces jointes du cabinet » : « et pièces jointes que les comptes de la société y ont mises » ; le reste ne change pas.',
   'QW30-6 (suite de QW30-2) ; point de la fusion du lot 1', ['QW30-6'],
   marque='pièces jointes de la société : décision de Claude, option recommandée, QW30-6')
pt('ic81', I, 81, 'G1',
   'Ajouter, après « au constat de sa radiation de l\'Ordre », « ou au jour où son départ ({{depart}}) prend effet » et, à la fin, « , et le propriétaire de chaque client pour le prévenir, depuis le contexte de sa société ».',
   'K5 ; E4', ['E4'])

# ---------------------------------------------------------------- G1 : isolation-et-lectures.md
L = R + 'isolation-et-lectures.md'
pt('il36', L, 36, 'G1',
   'Remplacer « ses dossiers, liés ou non, » par « ses dossiers, liés ou au lien terminé, ».', 'A37', marque='aucune marque nouvelle')
pt('il72', L, 72, 'G1',
   'Remplacer « et, de son dossier, le seul e-mail et le seul téléphone saisis par le cabinet, copiés à l\'activation dans la société qui naît » par « et la seule adresse e-mail de l\'invitation, copiée à l\'activation dans la société qui naît ».',
   'A38 ; K3 ; PO7 a', marque='aucune marque nouvelle')
pt('il83', L, 83, 'G1',
   'Remplacer « (jamais quand il crée un dossier, qui ne lit aucune société inscrite) » par « (seulement à l\'envoi par {{fenetre}}, dont la recherche ne lit que le répertoire Sirene) » ; le reste de l\'exception, ses limites et ses mots restent tels quels.',
   'A39 ; C17', marque='aucune marque nouvelle')

# ---------------------------------------------------------------- G1 : tables-de-la-base-suite.md (tables-de-la-base.md : 9 caractères de marge)
B = R + 'tables-de-la-base-suite.md'
pt('NEW-tables-de-la-base-suite', B, 'nouveau:tables-de-la-base-suite.md', 'G1',
   'Créer `.claude/rules/tables-de-la-base-suite.md` (sous 40 000 caractères ; prévu : 6 000 à 9 000), clé `paths` identique à celle de `tables-de-la-base.md` (« app/** », « config/database.php », « database/** », « tests/** »), titre « # Tables de la base, suite », phrase d\'en-tête : « Suite de « Tables de la base » (`tables-de-la-base.md`), mise à part pour rester sous 40 000 caractères : ses règles sont de celles-là, avec la même priorité. » (sans date). Puis :\n'
   '(1) La fiche client porte `societe_id`, `type_societe` et `dossier_id` : la clé (societe_id, type_societe) vers l\'unicité (id, type) de `societes`, comme une table d\'un seul type de société (voir « Tables de la base ») ; la clé composée (societe_id, dossier_id) vers l\'unicité (societe_id, id) des dossiers, référence vers une table de la même société depuis une table d\'un établissement ; la contrainte de contrôle nommée « (type_societe = \'cabinet\') = (dossier_id IS NOT NULL) » : la référence est exigée dans un établissement d\'un cabinet, nulle partout ailleurs ; l\'unicité (etablissement_id, dossier_id) : un dossier a au plus une fiche par établissement du cabinet ; la référence n\'est jamais montrée à l\'écran (uuid seulement).\n'
   '(2) Un déclencheur refuse, dans un établissement d\'un cabinet, toute fiche client sans dossier et toute nouvelle facture, facture d\'acompte ou reçu d\'acompte dont le dossier a un lien qui a pris fin, en relisant la ligne du lien sous verrou partagé ; la fin du lien la verrouille en écriture ; restent permis l\'avoir, avoir d\'acompte de la part rendue compris, le paiement, la relance, le remboursement noté et la note de la répartition d\'une provision non imputée.\n'
   '(3) Un déclencheur refuse toute écriture de production dans les tables d\'un dossier « au lien terminé », hors la note de la fin de la relation ou du refus de la mission, le figement automatique des mois et les effacements à leur terme.\n'
   '(4) Dossiers du cabinet : contrainte de contrôle nommée des états {{etats}} ; unicité (societe_id, siren), qui tient la concurrence de deux naissances du même SIREN ; colonnes `lien_id` et `client_societe_id`, jamais nulles, le dossier naissant dans la transaction de son lien, et la clé (societe_id, lien_id, client_societe_id) vers l\'unicité (cabinet_id, id, societe_id) de `liens_cabinet`, celle des lignes du cabinet tenues par un lien, sans les deux colonnes d\'auteur des lignes que le client écrit ; un dossier au lien terminé garde son dernier lien, un dossier relié prend le nouveau dans la même transaction ; le SIREN d\'un dossier lié suit celui de sa société : la correction d\'un SIREN par la procédure de l\'éditeur le recopie, dans sa transaction, dans chaque dossier dont le lien avec cette société n\'a pas pris fin, lus sur l\'index partiel (client_societe_id) des dossiers liés, et l\'unicité (societe_id, siren) refuse une collision, que la procédure dit à l\'éditeur ; un dossier au lien terminé garde son SIREN, sans rien apprendre de la société ; établissement de facturation exigé dès la naissance.\n'
   '(5) Invitations : colonnes de l\'adresse e-mail, de l\'établissement de facturation (clé composée (societe_id, etablissement_id) vers un établissement du cabinet) et des établissements et activités choisis au répertoire Sirene ; aucune colonne de téléphone ni de dossier.\n'
   '(6) Le foyer fiscal d\'un dirigeant se rattache à un dossier par (societe_id, dossier_id) vers (societe_id, id) (QW30-9).\n'
   '(7) Répartition d\'une provision non imputée à la fin du lien : une ligne de l\'établissement du cabinet (societe_id, etablissement_id), clé composée (etablissement_id, acompte_id) vers l\'acompte, unique par acompte ; part rendue et part gardée en centimes, chacune positive ou nulle par une contrainte nommée ; date et auteur ; un déclencheur refuse la ligne quand le lien du dossier n\'a pas pris fin ou que la société du cabinet est en lecture seule, ou quand la somme des deux parts n\'est pas le reste non imputé de l\'acompte, relu sous verrou dans la transaction de la note.\n'
   '(8) Lectures de la fin du lien et du départ, chacune sur son index : un index partiel des factures et reçus d\'acompte au reste non imputé non nul, sur (etablissement_id, client_id) ; sur le dossier, la colonne du montant à régler depuis la fin du lien (provisions dont la répartition reste à noter et crédits de ses fiches), en centimes, positive ou nulle, tenue dans la transaction de chaque geste qui la change (fin du lien, note de la répartition, avoir, imputation, remboursement noté), laissée à zéro quand la fin du lien vient du départ ou de la révocation du cabinet, et contrôlée chaque nuit comme une table de totaux, avec un index partiel (societe_id) de ses seules lignes non nulles, que l\'« À faire » {{a_regler}} lit ; les crédits de chaque fiche dans `totaux_avoirs_ouverts` ; pour {{depart}}, chaque établissement du cabinet lu l\'un après l\'autre : acomptes sur l\'index partiel ci-dessus, crédits dans `totaux_avoirs_ouverts`, factures encore dues sur l\'index partiel des factures non soldées (voir « Vitesse et tables de totaux »), invitations sur (societe_id, etat, expire_le).\n'
   '(9) `app:verifier-isolation` contrôle chacune de ces clés et contraintes ; la garde lit le dossier par l\'unicité (societe_id, id) et le lien par l\'unicité (cabinet_id, id, societe_id), qui lui sert d\'index ; chaque clé, contrainte, déclencheur et index a ses tests (permis, refusé, limites de part et d\'autre, concurrence `concurrence`), et chaque lecture de (8) le sien, qui vérifie qu\'elle passe par son index.\n'
   'Marques : décision de Claude, option recommandée ; ' + MARQUES,
   'K6 (option a, sans la clause « hors la seule facture » : E1 en version stricte) ; C5 ; N9 ; N1 ; K3 ; K4 ; N6 ; C16 ; C17 ; critique-du-releve § 2.6 ; critique du plan (défauts A2, B5, B6, B10 et remarque sur le SIREN corrigé)',
   ['E1', 'QW30-9'])

# ---------------------------------------------------------------- G1 : abonnements*
F = R + 'abonnements-formules.md'
pt('af28', F, 28, 'G1',
   'Remplacer « le cabinet gardant son dossier, sans lien » par « son dossier chez le cabinet passant « au lien terminé » » ; le reste de la ligne (invitation « En attente ») ne change pas.',
   'af28 laissé par le lot 1 ; A49 ; C33 du relevé général', marque='aucune marque nouvelle')
pt('af29', F, 29, 'G1',
   'Remplacer « La suspension et la résiliation ne retirent aucune fonction : le lien ou la déclaration qui dure continue en lecture » par « La suspension et la résiliation ne retirent aucune fonction : dans une société suspendue, le lien ou la déclaration qui dure continue en lecture ; la résiliation, quand elle prend effet, met fin au lien, la déclaration continuant en lecture (voir `cabinets-suite.md`) » ; le reste ne change pas.',
   'K1 (option a)')
pt('af46', F, 46, 'G1',
   'Après « Reprendre « Votre comptable » ou « Comptabilité » », ajouter « , ou réactiver une société résiliée, » ; « relie le dossier existant du cabinet » devient « relie le dossier au lien terminé de ce SIREN dans le cabinet, qui redevient « lié » avec son historique ».',
   'A50 ; PO10 a ; C9 a')
A = R + 'abonnements.md'
pt('ab78', A, 78, 'G1',
   'Ajouter, avant la marque finale : « ; pour un cabinet, le geste s\'appelle {{depart}} et met fin à tous ses liens (voir `cabinets-suite.md`, « Départ d\'un cabinet ») ».',
   'K5 ; E4', ['E4'], marque='« Quitter PILIQI » : décision de Claude, option recommandée')

# ---------------------------------------------------------------- G1 : inscription, CLAUDE.md, lois
pt('iv71', R + 'inscription-et-verification.md', 71, 'G1',
   'Après « y facture ses honoraires », ajouter « à ses seuls clients liés » ; le reste (W29) ne change pas.',
   'décision de l\'éditeur ; B4', marque='« à ses seuls clients liés » : décision de l\'éditeur')
pt('CL38', 'CLAUDE.md', 38, 'G1',
   'Garder la ligne du tableau telle quelle et ajouter, juste après, sur une ligne du tableau : « | Tables de la base, suite : référence de la fiche client d\'un cabinet vers son dossier, déclencheurs de la garde « client lié » et du dossier au lien terminé, états du dossier, colonnes des invitations, foyer fiscal rattaché | `tables-de-la-base-suite.md` | » (seule exception permise : une ligne de tableau qui devient deux).',
   'fichier nouveau (règle de CLAUDE.md : tableau et chemins mis à jour)', marque='aucune marque (tableau)')
pt('CL48', 'CLAUDE.md', 48, 'G1',
   'Garder la ligne du tableau (texte du lot 1) telle quelle et ajouter, juste après, sur une ligne du tableau : « | Cabinets d\'expertise comptable, suite : seulement ses clients liés et leur garde, invitation d\'un client, causes et effets de la fin d\'un lien, départ d\'un cabinet | `cabinets-suite.md` | ».',
   'fichier nouveau', marque='aucune marque (tableau)')
pt('CL98', 'CLAUDE.md', 98, 'G1',
   'Remplacer « où il facture ses honoraires, » par « où il facture ses honoraires à ses seuls clients liés, » ; « et qui suit ses clients sans jamais ouvrir leurs établissements » devient « et qui ne suit que ses clients liés, sans jamais ouvrir leurs établissements ».',
   'B1 ; décision de l\'éditeur', marque='aucune marque (sommaire)')
pt('CL109', 'CLAUDE.md', 109, 'G1',
   'Fondre le rappel C2 dans cette ligne, sans en ajouter une : après « (`comptes-et-equipe.md`, `cabinets.md`) », ajouter « ; un cabinet ne travaille et ne facture dans PILIQI qu\'avec ses clients liés par « Votre comptable » : un client hors de PILIQI n\'y a ni dossier, ni fiche, ni facture (`cabinets-suite.md`, `equipe-du-cabinet.md`) ».',
   'C2 (option a, rappel près de la ligne du propriétaire)', marque='aucune marque (rappel)')
LS = R + 'lois-a-relire-suite.md'
pt('ls-fin-0', LS, 'fin', 'G1',
   'Ligne de titre, en fin de fichier : « ### Cabinet : seulement ses clients liés, fin du lien et départ (lots L47, L48, L69, L70, L80 et L83) » ; chaque entrée nomme aussi ses lots (cahier/5 : L47 équipe, L48 dossiers, invitations et liens, L69 gestion interne, lettres, vigilance et honoraires, L70 fin de liaison, L80 données personnelles et conservation, L83 abonnements et départ).',
   'règle de lois-a-relire-suite.md (entrées nouvelles en fin de fichier) ; critique du plan, défaut B4', marque='aucune marque (titre)')
pt('ls-fin-9', LS, 'fin', 'G1',
   '« - **W30-9** · Code monétaire et financier, L. 561-5, L. 561-8 et L. 561-12, et décret n° 2012-432, art. 156 et 157 : identification avant la relation, refus ou fin de la relation faute d\'identification ou par conflit, cinq ans de conservation à compter de la cessation de la relation, la date du refus servant de départ pour un refus de la mission. Lots L47, L48, L69 et L70. Règles : `equipe-du-cabinet.md`, « se garde cinq ans après la fin » ; `cabinets-suite.md`, « Causes de la fin d\'un lien ». »',
   'DROIT-b ; DROIT-c ; critique-du-releve § 2.4 ; critique du plan, défaut B4', marque='aucune marque (entrée de lois)')
pt('ls-fin-10', LS, 'fin', 'G1',
   '« - **W30-10** · Code civil, art. 1302 à 1302-3 et 1352 à 1352-9 (restitution de ce qui a été reçu sans être dû, intérêts d\'une somme rendue), et décret n° 2012-432, art. 156, 158 et 168 : mission interrompue, honoraires libres, rétention des travaux faute de paiement, provision non imputée à la fin du lien dont seule la part non due se rend, et fondement de cette restitution (contrat ou paiement de l\'indu). Lots L69 et L70. Règle : `production-comptable-du-cabinet.md`, « Fin du lien et honoraires ». »',
   'DROIT-a ; critique du plan, défauts A2 et B4', marque='aucune marque (entrée de lois)')
pt('ls-fin-11', LS, 'fin', 'G1',
   '« - **W30-11** · Code de commerce, L. 123-22 (dix ans des documents comptables et des pièces justificatives : la durée du dossier au lien terminé), livre des procédures fiscales, L. 102 B (six ans dans la version lue, en vigueur au 24/12/2026 ; la version en vigueur au 01/01/2027, non lue, se relit : la durée du dossier se revoit si elle dépasse dix ans), et RGPD, art. 5, § 1, e, et 17, § 3, b et e : dix ans des écritures et pièces d\'un dossier au lien terminé, cinq ans de la vigilance, effacements à leur terme. Lots L70 et L80. Règles : `equipe-du-cabinet.md`, « Dossiers, équipes, rôles et leur historique » ; `conservation-et-effacements.md`. »',
   'DROIT-b ; critique du plan, défauts B4 et B12', marque='aucune marque (entrée de lois)')
pt('ls-fin-12', LS, 'fin', 'G1',
   '« - **W30-12** · RGPD, art. 5, § 1, c, 14, § 1, a et c, § 2, a et c, et § 3, b, 17, § 1, a, et 28, § 3, g, et décret n° 2012-432, art. 163, dernier alinéa : données des seuls clients liés, adresse de l\'invitation et information à la première communication (le cabinet, responsable, et ses coordonnées), départ d\'un cabinet (rendre ou effacer). Lots L48, L80 et L83. Règles : `donnees-personnelles.md`, « Départ » et « Clients d\'un cabinet » ; `cabinets-suite.md`, « Départ d\'un cabinet ». »',
   'DROIT-d ; DROIT-e ; critique du plan, défauts B4 et B13', marque='aucune marque (entrée de lois)')

# ---------------------------------------------------------------- G2 : equipe-du-cabinet.md (25 610 caractères)
E = R + 'equipe-du-cabinet.md'
pt('eq16', E, 16, 'G2',
   'Remplacer « crée les dossiers et compose l\'équipe de chacun » par « compose l\'équipe de chaque dossier, né d\'un lien ».',
   'A11 ; N1', marque='aucune marque nouvelle')
pt('eq30', E, 30, 'G2',
   'Ajouter, après « la lettre de mission ne se signe qu\'une fois l\'identification et le niveau de risque enregistrés » : « ; la vigilance du premier contact, faite avant l\'invitation, s\'enregistre dans le dossier né du lien avec sa date réelle, saisie, la date de l\'enregistrement restant notée à part ; une invitation refusée, retirée ou expirée ne laisse aucun dossier, et le cabinet garde lui-même cette vigilance » ; l\'ordre « vigilance, puis signature » reste.',
   'A13 ; C23 (option a)')
pt('eq44', E, 44, 'G2',
   'Remplacer « les factures d\'honoraires de ce client dans l\'établissement de facturation » par « les factures d\'honoraires de ce client dans chaque établissement du cabinet où le dossier a une fiche » et « ni la caisse de cet établissement » par « ni la caisse de ces établissements » ; le reste et la marque « (décision de Claude) » ne changent pas. Même règle que isolation-cabinets.md, l. 40 (point ic40), et equipe-du-cabinet.md, l. 64 (point eq64).',
   'critique du plan, défaut B8 ; K6 (option a)', marque='aucune marque nouvelle (la ligne garde « (décision de Claude) »)')
pt('eq59', E, 59, 'G2',
   'Réécrire en gardant les mots « Dossiers du cabinet : » en tête : un cabinet tient un dossier par SIREN de chacun de ses clients liés, {{etats}} ; le foyer fiscal d\'un dirigeant se rattache au dossier d\'un client lié (voir « Autres missions du cabinet ») ; aucun dossier ne se crée à la main. Garder : « Le SIREN d\'un dossier est unique dans le cabinet seulement, jamais dans tout le logiciel. » et le refus d\'un dossier au SIREN du cabinet lui-même. Retirer « liés ou non », « à part, … avec sa propre équipe » et « seul le propriétaire crée un dossier ».',
   'décision de l\'éditeur (option A) ; A14 ; N5 ; N6 ; C16',
   marque='« aucun dossier hors des clients liés » : décision de l\'éditeur ; la marque existante reste pour le reste')
pt('eq60', E, 60, 'G2',
   'Ligne « à retirer » remplacée sur place par la règle qui en reste : « Seul l\'envoi d\'une invitation par {{fenetre}} apprend au cabinet que le SIREN est inscrit, l\'invitation devenant alors une demande de rattachement ; pour le SIREN d\'une société inscrite comme cabinet, l\'invitation reçoit le refus « Ce SIREN ne peut pas être invité par votre cabinet. » ; une invitation refusée, retirée ou expirée ne fait naître aucun dossier. » (message de refus gardé mot pour mot).',
   'A15 ; N2 ; C23', marque='la marque de la ligne (s\'il y en a une) reste ; aucune marque nouvelle hors « décision de Claude, option recommandée » sur la dernière phrase')
pt('eq61', E, 61, 'G2',
   'Réécrire : « Un dossier est « lié » ou « au lien terminé ». Il naît, sans équipe, dans la transaction qui fait naître le lien : acceptation d\'une invitation avec « Votre comptable », ajout de « Votre comptable » par une société dont l\'invitation est « En attente », acceptation d\'une demande, rattachement d\'une déclaration ; un dossier au lien terminé du même SIREN est relié et redevient « lié », avec son historique et ses travaux, sans jamais lire les données de l\'ancienne société quand une nouvelle société du même SIREN s\'est inscrite ; l\'équipe se recompose, l\'identification se refait et une nouvelle lettre se signe dans « Mon cabinet » ; aucun dossier ne naît d\'une invitation envoyée, refusée, retirée ou expirée, ni d\'une validation sans « Votre comptable » ; une invitation refusée par un ancien client laisse son dossier tel quel ; l\'unicité (cabinet, SIREN) tient deux naissances en même temps (voir « Tables de la base, suite ») ; le propriétaire compose l\'équipe. »',
   'N1 ; A16 ; PO10 a ; C9 a')
pt('eq63', E, 63, 'G2',
   'Remplacer « choisi par le propriétaire à la création du dossier, proposé d\'office quand le cabinet n\'en a qu\'un, et que lui seul change » par « choisi par le propriétaire dans {{fenetre}} ou, pour une demande de la société, dans la fenêtre où il l\'accepte, proposé d\'office quand le cabinet n\'en a qu\'un ; pour le rattachement d\'une déclaration, le siège du cabinet s\'il est ouvert, sinon son premier établissement ouvert ; un dossier relié garde le sien s\'il est encore ouvert ; lui seul le change, jamais sur un dossier au lien terminé » ; le reste ne change pas.',
   'K4 (option a) ; A17 ; PO2 a ; C10 a')
pt('eq64', E, 64, 'G2',
   'Ajouter, après « reprend celle qui y existe » : « , chaque fiche portant la référence de son dossier (voir « Tables de la base, suite ») » ; « l\'onglet « Mission » lit les factures de chaque ligne de l\'historique, chacune filtrée par son établissement et sa fiche » devient « l\'onglet « Mission » lit les factures de toutes les fiches du dossier, chacune filtrée par son établissement et sa fiche » (même règle que isolation-cabinets.md, l. 40, point ic40).',
   'K6 (option a) ; D3')
pt('eq65', E, 65, 'G2',
   'Remplacer « La fiche client d\'un dossier se crée » par « La fiche client d\'un dossier lié se crée » et ajouter à la fin de la règle, avant la marque : « ; aucune fiche ni facture sans dossier lié (voir `cabinets-suite.md`, « Seulement ses clients liés ») ».',
   'B5 ; N3 ; C4')
pt('eq69', E, 69, 'G2',
   'Remplacer « un client qui n\'est pas sur PILIQI la signe hors de PILIQI, le signataire déposant le PDF signé et la date de cette signature, et la page dit « Signée hors de PILIQI le JJ/MM/AAAA » » par « un client qui arrive avec une lettre de mission papier la signe de nouveau dans « Mon cabinet » ; l\'ancienne lettre papier se dépose comme pièce du dossier, avec sa date, sans valoir signature, et aucun honoraire ne se propose avant la nouvelle signature (voir « Production comptable du cabinet ») » ; la marque de la ligne s\'étend : « lettre papier : décision de Claude, option recommandée, E3 » n\'est PAS à écrire (code d\'étude) : écrire « (lettre papier : décision de Claude, option recommandée) ».',
   'A19 ; E3 (option a appliquée en attendant la réponse) ; C11', ['E3'])
pt('eq72', E, 72, 'G2',
   'Réécrire en gardant « À la fin d\'un lien, le dossier et son équipe restent au cabinet » : le dossier passe « au lien terminé » : en lecture seule, gardé dix ans, son équipe le lisant selon ses rôles ; production, livrables, FEC, téléchargements et export restent lisibles ; le figement de ses mois se fait encore de lui-même ; l\'exercice inachevé se termine hors de PILIQI ; refusés : tout geste de production, échéance nouvelle, ligne d\'« Honoraires à facturer », facture, provision, dépôt, question, lettre de mission et changement d\'établissement de facturation ; permis : la note de la fin de la relation, l\'avoir, le paiement noté, le lien de paiement et la relance d\'une facture déjà émise, la note de la répartition d\'une provision non imputée, l\'avoir d\'acompte de sa part rendue et le remboursement noté d\'un crédit ; aucune entrée de l\'« À faire » n\'en naît, hors la fin de la relation à noter et la provision ou le crédit à régler (voir « Production comptable du cabinet ») ; garder « sans plus aucun accès aux pièces ni aux partages du client » et « le client garde les livrables qui lui ont été remis et les CA3 déposées pour lui (voir « Déclaration de TVA ») ».',
   'décision de l\'éditeur (dossier au lien terminé en lecture seule, aucune nouvelle facture) ; A20 ; N4 ; PO15 a ; C8 a ; C10 a ; E1 (version stricte) ; critique du plan, défaut A2',
   ['E1'], marque='lecture seule et aucune nouvelle facture : décision de l\'éditeur ; exceptions (factures émises, provision), figement : décision de Claude, option recommandée')
pt('eq76', E, 76, 'G2',
   'Garder mot pour mot « se garde cinq ans après la fin de la relation avec le client ou le refus de la mission » (cité par lois-a-relire.md). Remplacer « et que l\'« À faire » du propriétaire lui demande à la fin d\'un lien » par « et que l\'« À faire » du propriétaire lui demande à la fin d\'un lien en deux choix, {{relation_finie}} ou {{relation_continue}} ; dans le second, les cinq ans ne partent pas, les revues annuelles s\'arrêtent et la note reste possible plus tard sur le dossier au lien terminé ; le refus de la mission, noté par le propriétaire ou le signataire, met fin au lien et fait partir les cinq ans de sa date ».',
   'K2 (option a) ; A21 (« retirer le refus » écarté par K2) ; C7 a ; PO15 a ; DROIT-c')

# ---------------------------------------------------------------- G2 : production-comptable-du-cabinet.md
PR = R + 'production-comptable-du-cabinet.md'
pt('pr16', PR, 16, 'G2',
   'Remplacer « la comptabilité d\'un client non lié et, pour un client lié, celle d\'un exercice « Tenue par mon cabinet » » par « la comptabilité d\'un exercice « Tenue par mon cabinet » d\'un client lié ».',
   'décision de l\'éditeur (option A) ; A22', marque='aucune marque nouvelle')
pt('pr27', PR, 27, 'G2',
   'Ajouter, après « chaque classement proposé par PILIQI et validé par un rôle qui valide » : « ; ses lignes viennent du partage de la banque du client lié ou, sans lui, d\'un relevé importé dans le dossier, seul import de relevé d\'un dossier ».',
   'PO8 a ; A24')
pt('pr28', PR, 28, 'G2',
   'Remplacer « propose, depuis chaque lettre de mission signée, » par « propose, pour un dossier lié seulement, depuis chaque lettre de mission signée des deux côtés dans PILIQI, » ; ajouter avant la marque finale « ; à la fin du lien : voir ci-dessous, « Fin du lien et honoraires » ». Rien d\'autre ne change (texte de W29).',
   'B7 ; N3 ; E3 ; E1 (version stricte)', ['E1', 'E3'])
pt('pr30', PR, 30, 'G2',
   'Remplacer « une facture impayée se relance comme toute facture de l\'établissement, sans rien bloquer » par « une facture impayée se relance comme toute facture de l\'établissement, même après la fin du lien, sans rien bloquer ».',
   'B8', marque='aucune marque nouvelle')
pt('pr31', PR, 31, 'G2',
   'Ajouter, après « nées à la création de chaque exercice d\'après ses régimes », « , jamais pour un dossier au lien terminé ».',
   'A25 ; N4', marque='aucune marque nouvelle')
pt('pr33', PR, 33, 'G2',
   'Remplacer « Passée sans dépôt, elle entre » par « Passée sans dépôt, hors celle d\'un dossier au lien terminé, qui s\'arrête, elle entre ».',
   'A26 ; C8 a', marque='aucune marque nouvelle')
pt('pr-fin-1', PR, 'fin', 'G2',
   'Ligne nouvelle « Fin du lien et honoraires » : après la fin du lien, aucune facture, facture ou reçu d\'acompte, provision ni ligne d\'« Honoraires à facturer » ne naît pour le dossier (décision de l\'éditeur) ; ses lignes « À facturer », « À préciser » ou « Mises de côté » passent « Close » ; pour chaque provision non imputée, le cabinet note une seule fois, dans son établissement, depuis la facture ou le reçu d\'acompte, avec la date et l\'auteur, la part qu\'il rend et celle qu\'il garde, dont la somme est le reste non imputé ; la part rendue se constate par un avoir d\'acompte (voir « Prix et TVA des ventes », « Acomptes »), dont le crédit, comme tout crédit du client, s\'impute sur ses factures encore dues ou se rembourse, le remboursement noté (voir « Paiements et avoirs, demandes répétées ») ; la part gardée, pour des honoraires d\'avant la fin facturés hors de PILIQI, reste sur sa facture ou son reçu d\'acompte, que la facture tenue hors de PILIQI déduit ; un crédit ne se garde jamais : il s\'impute ou se rembourse ; tant qu\'une répartition reste à noter ou un crédit à solder, l\'« À faire » du propriétaire du cabinet dit {{a_regler}} ; quand le lien prend fin par le départ ou la révocation du cabinet, sa société passe au même instant en lecture seule : rien ne se note, aucune entrée de l\'« À faire » n\'en naît, et ce qui reste se règle hors de PILIQI (voir `cabinets-suite.md`, « Départ d\'un cabinet ») ; les factures déjà émises restent corrigeables par avoir, payables et relançables (décision de Claude, option recommandée pour le reste).',
   'K7 (corrigé) ; E1 (version stricte, présentée à l\'éditeur) ; C6 a ; B11 ; B12 ; critique-du-releve § 2.3 ; DROIT-a ; critique du plan, défaut A2 (seule la part non due se rend)', ['E1'],
   marque='aucune facture après la fin : décision de l\'éditeur ; le reste : décision de Claude, option recommandée')

# ---------------------------------------------------------------- G2 : missions-du-cabinet.md
MI = R + 'missions-du-cabinet.md'
pt('mi18', MI, 18, 'G2',
   'Remplacer la dernière phrase « pour un dossier non lié, la paie et la vie sociale sont des données du cabinet, avec les mêmes gestes, sans remise. » par « un dossier au lien terminé n\'en lit plus rien. ».',
   'décision de l\'éditeur (option A) ; A28', marque='aucune marque nouvelle')
pt('mi46', MI, 46, 'G2',
   'Garder « Foyer fiscal d\'un dirigeant » et la marque ; remplacer « que le cabinet tient à part de ses dossiers par SIREN, avec sa propre équipe » par « rattaché au dossier d\'un client lié du même dirigeant, que le propriétaire seul change pour un autre dossier lié, avec sa propre équipe, que le rattachement n\'élargit pas, et qui suit le lien de ce dossier, en lecture seule à sa fin » ; garder « est une donnée du cabinet » et la phrase des lectures (« rien de la société ne s\'y lit »).',
   'Q10 a (décisions de Claude) ; QW30-9 ; A29 ; N6 ; C16 a ; PO9 a ; critique du plan, défaut B11', ['QW30-9'],
   marque='rattachement au dossier d\'un client lié : décision de Claude, option recommandée, QW30-9 ; la marque existante reste')

# ---------------------------------------------------------------- G2 : échanges, conservation, données personnelles, place
pt('ex29', R + 'echanges-cabinet-client.md', 29, 'G2',
   'Remplacer « pièces que le cabinet lui avait jointes » par « pièces que le cabinet lui avait jointes et celles que ses comptes avaient jointes, copiées » ; la copie reste un document copié par PILIQI, qui ne compte pas dans la place (place-des-documents.md, point pd14).',
   'QW30-6 (suite de QW30-2) ; point de la fusion du lot 1', ['QW30-6'],
   marque='pièces de la société : décision de Claude, option recommandée, QW30-6')
pt('co52', R + 'conservation-et-effacements.md', 52, 'G2',
   'Après « après la livraison de l\'export complet d\'une société ou d\'un cabinet qui part », ajouter « (pour un cabinet, une fois tous ses liens finis et la copie de fin de lien remise à chaque client) ».',
   'K5 ; E4 ; B23 ; DROIT-d', ['E4'])
pt('dp49', R + 'donnees-personnelles.md', 49, 'G2',
   'Ajouter, après « la société résiliée lit « Résiliée · conservation légale » » : « , un cabinet parti par {{depart}} de même ; son export complet porte la vigilance de chaque dossier, que le cabinet garde lui-même cinq ans (CMF, L. 561-12), et la confirmation de « Effacer maintenant » le lui dit » ; le reste ne change pas.',
   'K5 ; E4 ; DROIT-d', ['QW30-8', 'E4'])
pt('dp-fin-1', R + 'donnees-personnelles.md', 'fin', 'G2',
   'Ligne nouvelle « Clients d\'un cabinet » : PILIQI ne tient, pour un cabinet, de données que de ses clients liés et de leurs dossiers (décision de l\'éditeur) ; avant l\'acceptation, seuls le SIREN, l\'adresse e-mail de l\'invitation et les établissements choisis au répertoire Sirene, effacés comme le dit « Conservation et effacements » ; l\'e-mail de l\'invitation nomme le cabinet, responsable de ces données, avec ses coordonnées, dit à quoi sert l\'adresse, combien de temps elle se garde et les droits de la personne, et renvoie, pour ce que PILIQI traite pour le cabinet, à la politique de confidentialité de PILIQI ; ce qu\'un cabinet tient d\'un client hors de PILIQI reste hors de PILIQI (RGPD, art. 5, § 1, c et e, et 14, § 1, a et c, § 2, a et c, et § 3, b) (décision de Claude, option recommandée).',
   'DROIT-e ; décision de l\'éditeur (option A) ; critique du plan, défaut B13')
pt('pd14', R + 'place-des-documents.md', 14, 'G2',
   'Ajouter, dans la liste « Ne comptent jamais », après « les fichiers prêts à télécharger (documents par période, exports, export complet du départ) », « ; la copie figée des échanges remise à la fin d\'un lien, pièces jointes copiées comprises, celles de la société restant comptées par leur ligne d\'envoi » ; le reste ne change pas.',
   'point de la fusion du lot 1 (copie de fin de lien non nommée) ; QW30-6', ['QW30-6'])
pt('pd24', R + 'place-des-documents.md', 24, 'G2',
   'Remplacer « une société suspendue ou résiliée, en lecture seule, ne dépose plus rien » par « une société suspendue ou résiliée, en lecture seule, ne dépose plus rien, ni par elle-même ni par son cabinet lié ou son expert-comptable déclaré ».',
   'point de la fusion du lot 1 (dépôt du cabinet chez un client suspendu) ; K1 (la suspension garde le lien en lecture)')

# ---------------------------------------------------------------- G2 : vente, catalogue, paiements
pt('ca75', R + 'catalogue.md', 75, 'G2',
   'Ajouter à la fin : « , hors un établissement d\'un cabinet d\'expertise comptable, où une fiche ne naît que du dossier d\'un client lié (voir « Cabinets d\'expertise comptable ») ».',
   'C3 (option a)')
pt('ca76', R + 'catalogue.md', 76, 'G2',
   'Ajouter avant « ; un produit suivi en stock ne s\'importe jamais » : « ; dans un établissement d\'un cabinet d\'expertise comptable, seuls les services s\'importent, jamais les clients ».',
   'B13 ; C3 (option a)')
pt('ca80', R + 'catalogue.md', 80, 'G2',
   'Remplacer « le client s\'y recrée ou s\'y importe » par « le client s\'y recrée ou s\'y importe, et, dans un établissement d\'un cabinet, se recrée depuis son dossier lié ».',
   'C3 ; D21 passé « à changer »')
pt('pa48', R + 'paiements-et-avoirs.md', 48, 'G2',
   'Remplacer « la provision sur honoraires se reçoit sur la version en vigueur, signée, de la lettre de mission du dossier » par « la provision sur honoraires se reçoit, pour un dossier lié seulement, sur la version en vigueur, signée, de sa lettre de mission » et ajouter avant la marque : « ; à la fin du lien, voir « Production comptable du cabinet », « Fin du lien et honoraires » ».',
   'B11 ; N3 ; E1 (version stricte)', ['E1'])
pt('dv109', R + 'documents-de-vente.md', 109, 'G2',
   'Remplacer « l\'acompte est la provision sur honoraires : il désigne la version signée de la lettre de mission du dossier » par « l\'acompte est la provision sur honoraires, reçue pour un dossier lié seulement : il désigne la version signée de la lettre de mission du dossier » ; ajouter avant la marque : « ; à la fin du lien, celle qui n\'est pas imputée se répartit entre une part rendue et une part gardée (voir « Production comptable du cabinet », « Fin du lien et honoraires ») ».',
   'B12 ; N3 ; E1 (version stricte) ; critique du plan, défaut A2', ['E1'])

# ---------------------------------------------------------------- G2 : demandes répétées, e-mails, facture électronique, TVA, méthodes
pt('dr23', R + 'demandes-repetees.md', 23, 'G2',
   'Retirer « la création d\'un dossier d\'un cabinet, » de la liste des gestes (la liste commence alors à « la composition de son équipe ») ; ajouter à la liste « sont protégés par leur unicité ou leur état » : « la naissance d\'un dossier (unicité (cabinet, SIREN), dans la transaction du lien) » ; ajouter aux gestes « {{depart}} et son annulation, la note de la répartition d\'une provision non imputée à la fin du lien, l\'avoir d\'acompte de la part rendue portant le jeton de son émission ».',
   'A43 ; N1 ; K5 ; critique du plan, défaut A2', marque='aucune marque nouvelle (la ligne garde « (décision de Claude) ») ; départ et répartition d\'une provision : décision de Claude, option recommandée')
pt('dr26', R + 'demandes-repetees.md', 26, 'G2',
   'Remplacer « et le dépôt d\'une lettre signée hors de PILIQI » par « et le dépôt d\'une ancienne lettre de mission papier comme pièce du dossier ».',
   'A44 ; E3', ['E3'], marque='aucune marque nouvelle')
pt('dr27', R + 'demandes-repetees.md', 27, 'G2',
   'Ajouter après « la création d\'un dossier de foyer fiscal » : « depuis le dossier d\'un client lié et le changement de son dossier de rattachement ».',
   'A45 ; C16 a', marque='aucune marque nouvelle')
pt('em86', R + 'emails-audit-fichiers.md', 86, 'G2',
   'Remplacer « la lettre de mission signée hors de PILIQI » par « l\'ancienne lettre de mission papier déposée comme pièce du dossier ».',
   'A46 ; E3', ['E3'], marque='aucune marque nouvelle')
pt('fe28', R + 'facture-electronique.md', 28, 'G2',
   'Ligne « à retirer » remplacée sur place par la règle qui en reste : « Le cabinet ne reçoit, pour ses clients, aucune facture d\'une autre plateforme agréée : il ne lit, dans un dossier, que les pièces que le lien lui ouvre (voir « Cabinets d\'expertise comptable »). »',
   'A40 ; décision de l\'éditeur (option A)', marque='aucune marque nouvelle hors « (décision de l\'éditeur) » si la ligne n\'en a pas')
pt('dt32', R + 'declaration-de-tva.md', 32, 'G2',
   'Remplacer « ; la CA3 d\'un dossier non lié se prépare dans la comptabilité du dossier et se valide comme toute CA3, puis se dépose hors de PILIQI par la voie du cabinet, jamais par le partenaire EDI de PILIQI faute d\'accord du client dans PILIQI, et le cabinet en note le dépôt et l\'accusé » par « ; aucune CA3 ne se prépare pour un dossier au lien terminé ».',
   'A41 ; N4', marque='la marque existante reste')
pt('me21', R + 'methodes-du-cabinet.md', 21, 'G2',
   'Remplacer « (client non lié, ou exercice « Tenue par mon cabinet ») » par « (exercice « Tenue par mon cabinet ») ».', 'A42', marque='aucune marque nouvelle')

# ---------------------------------------------------------------- G2 : tableau de bord, écrans, nouveau PILIQI
pt('td50', R + 'tableau-de-bord.md', 50, 'G2',
   'Ajouter, avant « ; dans l\'espace de la société » : « ; aucune de ces entrées ne naît d\'un dossier au lien terminé, dont le propriétaire du cabinet ne lit que la fin de la relation à noter (voir « Équipe et dossiers du cabinet ») et la provision ou le crédit à régler (voir « Production comptable du cabinet ») ».',
   'A52 ; N4 ; C6 ; C7 ; critique du plan, défaut A2')
pt('ek100', R + 'ecrans.md', 100, 'G2',
   'Remplacer « (nouveau dossier ou client, comptes des membres, » par « (invitations et demandes, avec {{fenetre}}, comptes des membres, » ; garder « abonnement » (page du propriétaire).',
   'A48 ; N2', marque='aucune marque nouvelle')
pt('np-fin-1', R + 'nouveau-piliqi.md', 'fin', 'G2',
   'Ligne nouvelle : « Écrans du cabinet seulement avec ses clients liés en attente d\'image : la fenêtre {{fenetre}} et la liste des invitations, la fenêtre d\'acceptation d\'une demande avec l\'établissement de facturation, le texte d\'information de la page de l\'invitation, le refus de la garde « client lié », le dossier au lien terminé (bandeau, gestes refusés), l\'« À faire » à deux choix de la fin de la relation et celui de la provision ou du crédit à régler, la fenêtre de la répartition d\'une provision non imputée, le dépôt d\'une ancienne lettre papier, le changement du dossier de rattachement d\'un foyer fiscal, {{depart}} avec sa liste de ce qui reste à régler et son e-mail aux clients : aucun ne se code avant son image acceptée par l\'éditeur. » (fichier non nommé dans la tâche : rangé dans G2).',
   'C21 ; N2 ; N10 ; protocole n° 8', marque='aucune marque (règle d\'organisation)')

LEGI_LOT2 = '/tmp/claude-0/s/776445562285/scratchpad/legi-lot2/sortie/articles.txt'
LEGI_DEONTO = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/dl/deonto2/articles.txt'
RGPD = '/tmp/claude-0/s/776445562285/scratchpad/legi-lot2/rgpd/rgpd-fr.txt'
TEXTES = {'CMF': 'LEGITEXT000006072026', 'C. com.': 'LEGITEXT000005634379', 'LPF': 'LEGITEXT000006069583',
          'C. civ.': 'LEGITEXT000006070721', 'décret n° 2012-432': 'JORFTEXT000025596222'}


def etat(code, art):
    """« lu (LEGIARTI…, en vigueur au 24/12/2026, base LEGI de la DILA) » ou « non lu ici : à relire ([entrée]) »."""
    cle = TEXTES[code]
    for chemin in (LEGI_LOT2, LEGI_DEONTO):
        if not os.path.isfile(chemin):
            continue
        with open(chemin, encoding='utf-8') as fh:
            texte = fh.read()
        m = re.search(re.escape(cle) + r' art\. ' + re.escape(art) + r' versions:([^\n]*)\n--- en vigueur au 24/12/2026 : (LEGIARTI\d+)', texte)
        if m:
            avenir = re.findall(r'(\d{4}-\d{2}-\d{2})>\d{4}-\d{2}-\d{2} VIGUEUR_DIFF (LEGIARTI\d+)', m.group(1))
            suite = ''.join(f' ; version à venir du {d[8:10]}/{d[5:7]}/{d[:4]} ({i}) non lue ici : à relire avant le lot' for d, i in avenir)
            maj = ('mises à jour suivantes jusqu\'au 23/12/2026 contrôlées sans rien sur ce décret' if code.startswith('décret')
                   else 'mises à jour suivantes non contrôlées pour cet article : à relire avant le lot')
            return (f'{code}, art. {art} : lu ({m.group(2)}, version en vigueur au 24/12/2026 selon l\'archive complète LEGI de la DILA '
                    f'du 08/11/2026, {maj}{suite})')
    return f'{code}, art. {art} : non lu ici (archive LEGI non lue jusqu\'à cet article) : à relire avant le lot, entrée de lois-a-relire-suite.md'


L102B_2027 = '/tmp/claude-0/s/776445562285/scratchpad/dl-lpf/l102b-2027.txt'


def l102b_2027():
    """La version de LPF, L. 102 B, en vigueur au 01/01/2027 : lue si le flux de l'archive LEGI l'a trouvée, sinon renvoyée à W30-11."""
    if os.path.isfile(L102B_2027):
        with open(L102B_2027, encoding='utf-8') as fh:
            t = fh.read()
        m = re.search(r'ID (LEGIARTI000054566874) NUM [^\n]* DEBUT (\d{4})-(\d{2})-(\d{2}) ', t)
        if m:
            return (f'la version en vigueur au {m.group(4)}/{m.group(3)}/{m.group(2)} ({m.group(1)}) est lue dans l\'archive complète LEGI '
                    f'de la DILA du 08/11/2026 : entrée W30-11 pour la relire avant le lot')
    return ('une nouvelle version (LEGIARTI000054566874) entre en vigueur le 01/01/2027, non lue ici : Légifrance refuse la page à '
            'l\'outil de lecture et l\'archive LEGI n\'a pas été lue jusqu\'à elle ; entrée W30-11')


def rgpd_lu():
    return 'RGPD (règlement (UE) 2016/679), texte français de l\'Office des publications de l\'Union : lu' if os.path.isfile(RGPD) else 'RGPD : non lu ici'


def points_de_droit():
    return [
        {'id': 'DROIT-a', 'texte': '(a) Fin du lien et honoraires. Le professionnel mène la mission à son terme, mais peut l\'interrompre pour des motifs justes et raisonnables en s\'efforçant de ne pas nuire au client (décret n° 2012-432, art. 156) : la fin du lien du côté du cabinet est un geste du cabinet, dont PILIQI ne juge pas le motif, et qui laisse au client tout ce qu\'il garde. Les honoraires se fixent librement (art. 158) : PILIQI ne fixe aucun montant. La provision est une avance sur honoraires : la part qu\'aucun travail n\'a justifiée n\'est pas due et se rend (« ce qui a été reçu sans être dû est sujet à restitution », C. civ., art. 1302 ; le fondement exact, contrat ou paiement de l\'indu, et les intérêts d\'une somme rendue, art. 1302-3 et 1352-6, restent à relire, entrée W30-10, et la règle ne cite aucun de ces articles) ; la part qui paie un travail fait avant la fin reste due, et le cabinet la garde. La décision de l\'éditeur (aucune facture hors des clients liés) interdit toute facture après la fin du lien : le travail non facturé se facture hors de PILIQI (E1, version stricte), et la provision ne peut plus s\'imputer sur une facture de PILIQI. D\'où la répartition que note le cabinet : la part rendue se constate par l\'avoir d\'acompte des règles des ventes (« Prix et TVA des ventes », « Acomptes »), dont le crédit s\'impute sur les factures encore dues ou se rembourse, le remboursement noté, PILIQI ne faisant aucune opération de banque ; la part gardée reste sur la facture ou le reçu d\'acompte, que déduit la facture tenue hors de PILIQI, comme toute facture finale déduit ses acomptes. Rendre toute la provision ferait rendre une somme due, ou noter un remboursement qui n\'a pas eu lieu. Une facture déjà émise reste due et se relance (cabinets.md, l. 71) ; la rétention des travaux faute de paiement, dont le professionnel informe le président du conseil régional de l\'ordre (art. 168), se règle hors de PILIQI. La lettre de mission est un contrat écrit (art. 151) : une lettre papier reste valable hors de PILIQI ; la nouvelle signature dans « Mon cabinet » est un choix du logiciel, pour que les honoraires partent d\'une lettre que PILIQI connaît (E3).',
         'source': ' ; '.join([etat('décret n° 2012-432', '151'), etat('décret n° 2012-432', '156'), etat('décret n° 2012-432', '158'),
                               etat('décret n° 2012-432', '168'), etat('C. civ.', '1302'), etat('C. civ.', '1302-3'), etat('C. civ.', '1352-6')])},
        {'id': 'DROIT-b', 'texte': '(b) Conservation après la fin du lien. Les documents comptables et pièces justificatives se gardent dix ans (C. com., L. 123-22) et les livres et pièces que l\'administration peut contrôler six ans (LPF, L. 102 B, I, dans sa version en vigueur au 24/12/2026 ; {{l102b_2027}}) : la durée de dix ans du dossier au lien terminé vient du Code de commerce, L. 123-22 ; elle dépasse les six ans de L. 102 B dans la version lue, et se revoit seulement si la version du 01/01/2027, non lue, dépassait dix ans ; la société garde sa comptabilité tenue dans PILIQI, ses pièces, les livrables remis et les CA3 déposées pour elle ; le cabinet garde ses factures d\'honoraires dans son établissement et le dossier au lien terminé en lecture seule dix ans (equipe-du-cabinet.md, point eq72). Les documents de la vigilance se gardent cinq ans à compter de la cessation de la relation (CMF, L. 561-12) ; pour un refus de la mission, que ce texte ne nomme pas, PILIQI fait partir les cinq ans de la date du refus (règle de `equipe-du-cabinet.md`, gardée) : ces cinq ans partent de la fin de la relation que le cabinet note, pas de la fin du lien (« La relation continue hors de PILIQI »). Les données ne se gardent pas plus longtemps que leurs finalités (RGPD, art. 5, § 1, e), et l\'effacement ne joue pas tant qu\'une obligation légale ou la défense de droits les demande (art. 17, § 3, b et e) : chaque durée s\'efface à son terme par la liste fermée de « Conservation et effacements », que le lot 2 ne change pas, hors le départ d\'un cabinet (point co52).',
         'source': ' ; '.join([etat('C. com.', 'L123-22'), etat('LPF', 'L102 B'), etat('CMF', 'L561-12'), rgpd_lu() + ' (art. 5, § 1, e ; 17, § 3, b et e)'])},
        {'id': 'DROIT-c', 'texte': '(c) Refus de la mission. Avant d\'entrer en relation, le professionnel identifie le client et son bénéficiaire effectif et vérifie ces éléments (CMF, L. 561-5, I) ; s\'il ne le peut pas, ou ne peut satisfaire aux autres obligations que vise L. 561-8, il n\'établit ni ne poursuit aucune relation d\'affaires (L. 561-8, I) ; il doit aussi dénoncer le contrat dès qu\'un événement le met en conflit d\'intérêts ou atteint son indépendance (décret n° 2012-432, art. 157), et peut interrompre la mission pour des motifs justes et raisonnables (art. 156). Le refus noté dans le dossier, par le propriétaire ou le signataire, met donc fin au lien, fait passer le dossier « au lien terminé » et fait partir de sa date les cinq ans de la vigilance (règle de PILIQI : L. 561-12 ne nomme que la cessation de la relation) ; la société ne voit que le message neutre de fin, jamais le motif, qui reste au cabinet. Retirer un refus noté n\'existe pas : une nouvelle relation passe par une nouvelle invitation et une nouvelle identification.',
         'source': ' ; '.join([etat('CMF', 'L561-5'), etat('CMF', 'L561-8'), etat('CMF', 'L561-12'), etat('décret n° 2012-432', '156'), etat('décret n° 2012-432', '157')])},
        {'id': 'DROIT-d', 'texte': '(d) Départ d\'un cabinet. Pour les données de ses dossiers, PILIQI agit pour le cabinet : au terme du service, il les rend ou les efface au choix du cabinet et détruit les copies, sauf obligation de les garder (RGPD, art. 28, § 3, g) : d\'où l\'export complet, puis « Effacer maintenant » ou l\'effacement au terme, et la vigilance remise dans l\'export, que le cabinet garde lui-même cinq ans (QW30-8). Les données de chaque client restent à la société cliente, qui en est responsable : la fin du lien ne lui retire rien et la copie de fin de lien lui est remise avant tout effacement. Le prédécesseur favorise, avec l\'accord du client, la transmission du dossier (décret n° 2012-432, art. 163, dernier alinéa) : la société garde ses données pour un autre cabinet, et l\'export permet au cabinet de transmettre ses travaux hors de PILIQI. Le cabinet interrompt ses missions en s\'efforçant de ne pas nuire aux clients (art. 156) : il choisit la date d\'effet, les prévient lui-même, et PILIQI prévient chaque client le jour où le départ prend effet.',
         'source': ' ; '.join([rgpd_lu() + ' (art. 28, § 3, g)', etat('décret n° 2012-432', '156'), etat('décret n° 2012-432', '163')])},
        {'id': 'DROIT-e', 'texte': '(e) Données personnelles des clients d\'un cabinet quand le dossier non lié disparaît. Les données se limitent à ce qui est nécessaire (RGPD, art. 5, § 1, c) : PILIQI ne tient plus, pour un cabinet, de dossier ni de fiche d\'un client hors de PILIQI, et l\'invitation ne porte que le SIREN, l\'adresse e-mail et les établissements et activités lus au répertoire Sirene, sans téléphone. La personne dont l\'adresse sert à l\'invitation reçoit l\'information au plus tard à la première communication (art. 14, § 3, b) ; pour cette adresse, le cabinet est responsable du traitement et PILIQI agit pour lui (point d) : l\'e-mail de l\'invitation nomme le cabinet, responsable, avec ses coordonnées (art. 14, § 1, a), dit à quoi sert l\'adresse (§ 1, c), combien de temps elle se garde et les droits de la personne (§ 2, a et c), et renvoie, pour ce que PILIQI traite pour le cabinet, à la politique de confidentialité de PILIQI. Les données de l\'invitation s\'effacent quand elles ne servent plus (art. 17, § 1, a), aux échéances de « Conservation et effacements » (48 heures, 7 jours après un refus). Aucun code ni aucune donnée n\'existent encore (pas de semis) : la fin du dossier non lié ne demande ni reprise ni effacement de données existantes.',
         'source': rgpd_lu() + ' (art. 5, § 1, c ; 14, § 1, a et c, § 2, a et c, § 3, b ; 17, § 1, a)'},
    ]


BUDGETS = {R + 'abonnements.md': (1798, 800), R + 'abonnements-formules.md': (2827, 1200),
           R + 'facture-electronique.md': (3874, 1000), R + 'ecrans.md': (4364, 1000)}
NON_NOMMES = {R + f for f in ('catalogue.md', 'paiements-et-avoirs.md', 'demandes-repetees.md', 'emails-audit-fichiers.md',
                               'facture-electronique.md', 'declaration-de-tva.md', 'tableau-de-bord.md', 'ecrans.md',
                               'nouveau-piliqi.md')}


if __name__ == '__main__':
    args = sys.argv[1:]
    if args[:1] == ['--depot']:
        DEPOT = args[1]
        args = args[2:]
    for p in P:
        n = p['ligne']
        if isinstance(n, int):
            with open(os.path.join(DEPOT, p['fichier']), encoding='utf-8') as fh:
                lignes = fh.read().split('\n')
            p['debut_de_la_ligne'] = lignes[n - 1][:90]
        p['quoi'] = re.sub(r'\{\{(\w+)\}\}', lambda m: T[m.group(1)], p['quoi'])
        assert '{{' not in p['quoi'] and '" + ' not in p['quoi'], p['id']
    with open(os.path.join(DEPOT, C), encoding='utf-8') as fh:
        texte_cabinets = fh.read()
    exacts = textes_cb.appliquer(texte_cabinets.split('\n'))
    points_cb = [p for p in P if p['fichier'] == C]
    assert sorted(p['ligne'] for p in points_cb) == sorted(exacts), 'chaque point de cabinets.md a son texte exact'
    total = 0
    for p in points_cb:
        avant, apres = exacts[p['ligne']]
        assert p['debut_de_la_ligne'] == avant[:90], p['id']
        p['apres_exact'] = apres
        p['ecart'] = len(apres) - len(avant)
        total += p['ecart']
    assert total <= PLAFOND_CABINETS, total
    budget = (f'Budget de cabinets.md : {len(texte_cabinets)} caractères, marge {40000 - len(texte_cabinets)} ; les douze points '
              f'({", ".join(p["id"] + " " + format(p["ecart"], "+d") for p in points_cb)}) l\'allongent de {total} caractères en tout, '
              f'calculé sur leurs textes exacts : {len(texte_cabinets) + total} caractères après le lot, sous le plafond de {PLAFOND_CABINETS} '
              f'd\'allongement que ce plan s\'est fixé ; tout autre détail va dans cabinets-suite.md, que ces lignes nomment seulement.')
    for p in P:
        if p['fichier'] == C:
            p['quoi'] += ' ' + budget
        elif p['fichier'] in BUDGETS:
            marge, plafond = BUDGETS[p['fichier']]
            autres = [q['id'] for q in P if q['fichier'] == p['fichier']]
            p['quoi'] += (f' Marge de {p["fichier"].split("/")[-1]} : {marge} caractères ; ensemble, ses points ({", ".join(autres)}) '
                          f'ne l\'allongent pas de plus de {plafond} caractères.')
        if p['groupe'] == 'G2' and p['fichier'] in NON_NOMMES:
            p['fichier_non_nomme'] = True
    for p in P:
        if p['id'] == 'NEW-cabinets-suite':
            p['points_de_droit'] = points_de_droit()
            for d in p['points_de_droit']:
                d['texte'] = d['texte'].replace('{{l102b_2027}}', l102b_2027())
                assert '{{' not in d['texte'], d['id']
    with open(args[0], 'w', encoding='utf-8') as fh:
        json.dump(P, fh, ensure_ascii=False, indent=1)
    print(len(P), 'points')
