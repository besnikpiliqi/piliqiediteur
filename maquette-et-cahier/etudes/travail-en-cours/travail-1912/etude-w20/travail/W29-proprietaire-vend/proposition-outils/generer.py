# Génère proposition.json (W29) depuis le texte réel des fichiers : chaque « avant » est la ligne lue,
# chaque « apres » la ligne entière, bâtie par des remplacements qui doivent tomber une seule fois,
# ou donnée entière. Contrôle ensuite le résultat sur une copie en mémoire.
import json
import sys
from pathlib import Path

DEPOT = Path("/home/user/piliqiediteur")
SORTIE = Path("/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W29-proprietaire-vend/proposition.json")

R = ".claude/rules/"

# (fichier, ligne, remplacements [(ancien, nouveau)] ou None, ligne entière ou None, raison)
CHANGEMENTS = [
    # --- CLAUDE.md
    ("CLAUDE.md", 107, None,
     "- Le propriétaire vend, facture et encaisse d'office dans chaque établissement de sa société, sans rien cocher (dans un cabinet, il y facture, sans caisse personnelle, son registre sécurisé et ses clôtures restant), et coche les autorisations des autres comptes (`comptes-et-equipe.md`, `cabinets.md`).",
     "Rappel qui vaut partout : la case disparaît ; le propriétaire vend d'office et coche les autorisations des autres (décision de l'éditeur) ; dans un cabinet, seule la caisse personnelle manque, le registre sécurisé et ses clôtures restant (caisse-et-clotures.md, l. 16 et 17)."),

    # --- comptes-et-equipe.md
    (R + "comptes-et-equipe.md", 32,
     [("il y a tous les droits sans qu'aucune autorisation ne lui soit demandée, et ne vend que dans les établissements où il a coché « Je vends moi-même ici ».",
       "il y a tous les droits sans qu'aucune autorisation ne lui soit demandée, vente comprise, et coche celles des autres comptes ; dans les règles, « un compte autorisé à vendre » (« à encaisser », « à y facturer ») le comprend toujours.")],
     None,
     "Définition du propriétaire : la vente rejoint « tous les droits » ; il coche les autorisations des autres (décision de l'éditeur). Les règles disent tantôt « le propriétaire ou un compte autorisé à vendre », tantôt « un compte autorisé à vendre » seul : la phrase finale dit une fois pour toutes que le second le comprend, cabinet compris (relecture 1, N8)."),
    (R + "comptes-et-equipe.md", 33, None,
     "    - Vente : dans chaque établissement de sa société, hors d'un établissement d'un cabinet, il a d'office, sans case ni geste, les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d'avoir, vendre sans stock) et une caisse personnelle, comme celle de tout vendeur ; ses ventes et ses encaissements sont à son nom et comptent au tableau de bord « Vendeurs ».",
     "La case, son geste, son mot de passe redemandé, ses trois écrans et son décochage disparaissent ; ce qu'elle donnait (autorisations de vente, caisse personnelle, ventes à son nom, « Vendeurs ») devient d'office dans chaque établissement d'une entreprise (décision de l'éditeur). La trace au journal des événements que portait le geste de la case est reprise au passage de la propriété (l. 103), seul moment où le propriétaire qui vend change."),
    (R + "comptes-et-equipe.md", 34, None,
     "    - Dans un établissement d'un cabinet d'expertise comptable, il a d'office l'autorisation « Facturer » (créer et émettre une facture, enregistrer un encaissement), sans ticket, bon d'avoir, vente sans stock ni caisse personnelle (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (« Facturer » : décision de Claude).",
     "L'ancienne ligne (le propriétaire qui ne vend pas) n'a plus lieu d'être ; sa place reçoit la règle du cabinet, avec la définition de « Facturer », qui n'était écrite que dans la ligne de la case et doit survivre (décision de l'éditeur ; le nom et le contenu de « Facturer » restent la décision de Claude déjà marquée à l'ancienne l. 33, sans « option recommandée » : sa question, QW28-4, est close par la décision de l'éditeur du 22/12, qui ne rejette que le nom « Je facture moi-même ici » (vérification finale 1, D1))."),
    (R + "comptes-et-equipe.md", 35,
     [("par un compte autorisé à vendre dans cet établissement, lui-même s'il y vend ;",
       "par lui-même ou par un compte autorisé à vendre dans cet établissement ;")],
     None,
     "« s'il y vend » supposait un propriétaire qui peut ne pas vendre."),
    (R + "comptes-et-equipe.md", 54,
     [("y compris celles de vente, qu'il n'exerce lui-même que là où il a coché « Je vends moi-même ici », hors",
       "y compris celles de vente, qu'il a lui-même d'office, hors")],
     None,
     "Seule la réserve de la case s'efface ; il coche toujours toutes les autorisations des autres (décision de l'éditeur)."),
    (R + "comptes-et-equipe.md", 92,
     [(": le propriétaire seulement dans un établissement où « Je vends moi-même ici » était cochée au moment de la vente, jamais",
       ": le propriétaire dans chaque établissement de sa société tant qu'il en est le propriétaire, jamais"),
      ("la base refuse toute autre vente et tout autre encaissement en leur nom.",
       "la base refuse toute autre vente et tout autre encaissement en leur nom, comme au nom d'un ancien propriétaire à qui la vente n'est pas cochée.")],
     None,
     "La garde de la base ne lit plus une case : le propriétaire vend tant qu'il l'est ; l'ancien propriétaire, devenu administrateur, n'a la vente que cochée (comptes-et-equipe.md, l. 38)."),
    (R + "comptes-et-equipe.md", 93,
     [("comme le propriétaire qui vend lui-même dans plusieurs,",
       "comme le propriétaire, qui vend dans chaque établissement,")],
     None,
     "Phrase de l'éditeur gardée mot pour mot (sans marque) ; seule change la clause du propriétaire, qui ne « vend lui-même » plus « dans plusieurs » mais dans chaque établissement. L'assouplissement que proposait la première version (« une caisse à la fois » limitée à la caisse personnelle, paiements « Hors des caisses » notés partout, membre du cabinet ôté) devient la question QW29-6, son option a gardant la règle (relectures 1, B3, et 2, B1 ; organisation-du-travail.md : une recommandation ne remplace jamais une décision de l'éditeur déjà écrite)."),
    (R + "comptes-et-equipe.md", 103, None,
     "    - Dans une entreprise, elle attend que toutes les caisses personnelles du propriétaire soient fermées (une caisse vide se fermant d'elle-même : voir « Caisse et clôtures »). Dans toute société, cabinet compris, quand elle passe, le nouveau propriétaire vend d'office dans chaque établissement (dans un cabinet, y facture), sans rien cocher, et garde la caisse qu'il avait déjà ouverte ; elle s'inscrit au journal des événements de chaque établissement, avec le nom de l'ancien et du nouveau propriétaire, sans nommer aucun autre établissement. Elle verrouille d'abord la ligne de la société, avant toute autre écriture ; chaque vente (ticket ou facture), encaissement ou ouverture de caisse du compte du propriétaire relit d'abord, avant toute autre écriture, sous un verrou partagé de cette ligne posé par une fonction de la base faite pour cela (voir « Tables de la base », « Verrous »), qu'il en est encore le propriétaire, et les gestes des autres comptes ne prennent pas ce verrou ; ainsi aucun geste de l'ancien propriétaire ne passe après elle, chaque paire avec son test du groupe `concurrence` (caisse gardée : décision de Claude, option recommandée ; verrou et journal : décision de Claude).",
     "Plus de décochage ni de case à recocher. L'attente des caisses (phrase de l'éditeur, gardée) ne vaut que pour une entreprise ; ce qui vaut pour tous, cabinet compris (equipe-du-cabinet.md, l. 58), est dit à part (relecture 1, N1). Verrou : seuls les gestes du compte du propriétaire en exercice le prennent, par une fonction de la base, puisque verrouiller une ligne demande le droit de la modifier (tables-de-la-base.md, l. 165 à 167), et d'abord, comme cabinets.md, l. 42 (relecture 1, B2 ; relecture 2, N1). Journal des événements : la trace que portait la case revient au seul moment où le propriétaire qui vend change (relecture 2, N2). Une caisse vide ne retient ni la demande ni le passage de la propriété (caisse-et-clotures.md, l. 40) : renvoi court après « soient fermées » (vérification finale 1, D2). Caisse gardée du nouveau propriétaire : QW29-8."),
    (R + "comptes-et-equipe.md", 107,
     [("toutes les autorisations d'établissement sauf celles de vente)",
       "toutes les autorisations d'établissement sauf « Facturer »)")],
     None,
     "Dans un cabinet, l'autorisation de vente s'appelle « Facturer » ; l'ancien propriétaire la perd et le nouveau la lui coche s'il le veut."),

    # --- caisse-et-clotures.md
    (R + "caisse-et-clotures.md", 18, None,
     "  - Le propriétaire a, dans chaque établissement de sa société, hors d'un établissement d'un cabinet, une caisse personnelle à son nom, ouverte dans un seul établissement à la fois, comme un administrateur autorisé à vendre ; ses ventes et ses encaissements sont à son nom (voir « Comptes et équipe »). Pour lui comme pour tout compte autorisé à vendre dans plusieurs établissements, ouvrir sa caisse ou encaisser dans un établissement quand sa caisse est ouverte dans un autre (une caisse vide se fermant d'elle-même : voir ci-dessous, « Fermer ma caisse ») est refusé : « Fermez d'abord votre caisse de [établissement] : vous n'encaissez que dans un établissement à la fois. », le nom étant celui de l'établissement de sa propre caisse, que le compte voit (voir « Isolation des sociétés et des établissements, lectures permises hors portée ») (message : décision de Claude, option recommandée).",
     "La caisse personnelle du propriétaire ne naît plus de la case ; aucune clôture ni aucun ticket Z n'est propre à une caisse personnelle (l. 16, 17, 38, 48 inchangées). Le refus d'une seconde caisse n'avait aucun message (relecture 2, N3) : celui du code existant est repris, « magasin » devenant « établissement » ; il ne nomme que l'établissement de la caisse ouverte du compte lui-même, lecture permise (isolation-et-lectures.md, l. 67). Une caisse vide ne retient pas ce refus (l. 40) : renvoi court (vérification finale 1, D2), écrit « voir ci-dessous, « Fermer ma caisse » », la l. 40 étant dans ce fichier même, dont « Caisse et clôtures » est le titre ; le dépôt renvoie ainsi dans un même fichier (place-des-documents.md, l. 20 : « ci-dessus ») (vérification des corrections finales, tour 1, N2). Question QW29-7."),
    (R + "caisse-et-clotures.md", 40,
     [("aucun mouvement d'espèces à fermer. » (décision de Claude, option recommandée).",
       "aucun mouvement d'espèces à fermer. » ; une caisse ouverte ainsi vide ne retient ni l'ouverture de la caisse de son compte ou un encaissement dans un autre établissement, ni la demande de transmission de la propriété, ni le passage de la propriété : elle se ferme alors d'elle-même, dans la même transaction, avec la mention « fermée automatiquement » sur son relevé, par une fonction de la base faite pour cela, qui verrouille la ligne de la caisse avant de la lire (voir « Tables de la base », « Verrous ») et ne ferme qu'une caisse sans aucun mouvement, de ce compte ou, au passage de la propriété, de l'ancien propriétaire ; chaque geste qui écrit dans une caisse personnelle (vente, encaissement, mouvement d'espèces) relit, sous un verrou partagé de sa ligne, qu'elle est encore ouverte (décision de Claude, option recommandée ; verrous : décision de Claude).")],
     None,
     "Une caisse ouverte sans rien dedans ne se ferme pas par le bouton, grisé : elle bloquait jusqu'à son minuit l'encaissement ailleurs et la transmission, cas courant quand le propriétaire vend partout (relecture 2, N3). Le bouton grisé ne change pas ; la caisse vide se ferme d'elle-même au changement d'établissement, à la demande de transmission ou au passage de la propriété : la demande, qui exige les caisses personnelles du propriétaire fermées (comptes-et-equipe.md, l. 106, décision de l'éditeur gardée mot pour mot), n'est plus retenue par une caisse vide (vérification finale 1, D2). Concurrence (protocole, point 3) : la fonction verrouille la ligne de la caisse avant de lire qu'elle est vide, et chaque geste qui écrit dans la caisse relit sous un verrou partagé de cette ligne qu'elle est ouverte ; une vente ou un encaissement concurrent passe donc avant la fermeture, qui voit alors un mouvement et ne ferme rien, ou après elle, et il est refusé : rien ne s'écrit dans une caisse fermée (tables-de-la-base.md, l. 166 pour le geste, dans sa propre portée, et l. 167 pour la fonction, la caisse d'un autre établissement étant d'une autre portée). Le verrou porte « décision de Claude », sans question, comme à comptes-et-equipe.md, l. 103 (vérification des corrections finales, tour 1, N3). Question QW29-7."),


    # --- isolation-et-lectures.md
    (R + "isolation-et-lectures.md", 67,
     [("dans les autres établissements de sa société (une caisse à la fois).",
       "dans les autres établissements de sa société (une caisse à la fois) ; au passage de la propriété (transmission ou transfert forcé), les caisses encore ouvertes du propriétaire, dont qui accepte la propriété ne lit que l'existence, sans nom d'établissement ; une caisse ouverte vide de ce compte ou de l'ancien propriétaire se ferme dans un autre établissement par la seule fonction de la base faite pour cela (voir « Caisse et clôtures ») (passage de la propriété et caisse vide : décision de Claude, option recommandée).")],
     None,
     "Isolation (protocole, point 2) : la caisse vide qui se ferme d'elle-même (caisse-et-clotures.md, l. 40) est une écriture dans un autre établissement, et l'attente du passage de la propriété lit les caisses du propriétaire dans tous les établissements ; la liste des lectures permises hors portée est fermée : les deux cas y sont écrits, filtrés sur le compte et la caisse, sans nom d'établissement pour qui accepte ; le renvoi nomme le thème par son titre, « Caisse et clôtures » (vérification finale 1, D6). Questions QW29-7 et QW29-8."),
    # --- achats-et-stock.md
    (R + "achats-et-stock.md", 68,
     [("les responsables de l'établissement le sont toujours ; le propriétaire l'est dans un établissement où il a coché « Je vends moi-même ici », jamais ailleurs ;",
       "les responsables de l'établissement et le propriétaire le sont toujours ;")],
     None,
     "« Vendre sans stock » : le propriétaire l'a d'office partout, comme les responsables."),

    # --- prix-et-tva.md
    (R + "prix-et-tva.md", 69,
     [("l'ont toujours (le propriétaire, sur une ligne de ticket ou de facture, seulement dans un établissement où il a coché « Je vends moi-même ici »).",
       "l'ont toujours.")],
     None,
     "Remises et prix d'un service : la réserve de la case s'efface."),

    # --- paiements-et-avoirs.md
    (R + "paiements-et-avoirs.md", 31,
     [("dans l'établissement, le propriétaire seulement dans un établissement où il a coché « Je vends moi-même ici », ses paiements étant alors à son nom, comme ceux de tout vendeur ; ailleurs, il n'encaisse pas (voir",
       "dans l'établissement et le propriétaire dans chaque établissement de sa société, leurs paiements étant à leur nom, comme ceux de tout vendeur (voir")],
     None,
     "Qui encaisse : le propriétaire encaisse dans chaque établissement ; « leurs paiements étant à leur nom » vise les deux sujets (relecture 1, N8) ; l'exception du paiement en ligne, sans vendeur, reste."),

    # --- integrations-et-paiement-en-ligne.md (seule la clause du propriétaire)
    (R + "integrations-et-paiement-en-ligne.md", 34,
     [(", le propriétaire seulement là où il a coché « Je vends moi-même ici » ;",
       ", le propriétaire dans chaque établissement ;")],
     None,
     "Seule la clause du propriétaire change (le reste de la ligne relève du lot W30) : il crée et retire le lien de paiement dans chaque établissement."),

    # --- societe-et-etablissements.md
    (R + "societe-et-etablissements.md", 21,
     [("(paramètres, activités, « Je vends moi-même ici »)", "(paramètres, activités)")],
     None,
     "La case n'est plus une modification d'un établissement."),
    (R + "societe-et-etablissements.md", 103,
     [("émise par un compte autorisé à vendre dans l'établissement (le propriétaire seulement s'il y a coché « Je vends moi-même ici »), porte",
       "émise par le propriétaire ou par un compte autorisé à vendre dans l'établissement, porte")],
     None,
     "Facture rectificative après correction du SIREN : le propriétaire l'émet dans tout établissement."),

    # --- tableau-de-bord.md
    (R + "tableau-de-bord.md", 13,
     [("et par le propriétaire seulement dans les établissements où il a coché « Je vends moi-même ici », ses ventes",
       "et par le propriétaire dans chaque établissement de sa société, hors d'un établissement d'un cabinet, ses ventes")],
     None,
     "« Vendeurs » : le propriétaire vend dans chaque établissement ; ses ventes comptent comme celles de tout vendeur (il n'y paraît que là où il a vendu) ; un établissement d'un cabinet n'a ni vendeur ni tableau « Vendeurs » (cabinets.md, l. 100 ; relecture 1, N2)."),
    (R + "tableau-de-bord.md", 33,
     [("et, dans un établissement où il a coché « Je vends moi-même ici », les siens à faire",
       "et, dans chaque établissement, les siens à faire")],
     None,
     "« À faire » : ses propres ventes et encaissements (à son nom) partout ; ceux de l'équipe restent « À surveiller », comme pour un responsable (suite directe de la décision de l'éditeur, sans marque)."),

    # --- demonstration.md
    (R + "demonstration.md", 26,
     [("le propriétaire ne vendant que dans les établissements où il a coché « Je vends moi-même ici »,",
       "le propriétaire vendant dans chaque établissement de sa société, ou y facturant dans un cabinet,")],
     None,
     "La démonstration suit la règle nouvelle ; ses données fixes suivront (maquette)."),

    # --- emails-audit-fichiers.md
    (R + "emails-audit-fichiers.md", 38,
     [(", leurs activités et la case « Je vends moi-même ici » du propriétaire compris)", ", leurs activités comprises)")],
     None,
     "Le geste de la case, qui s'inscrivait au journal d'audit, disparaît ; les entrées déjà écrites restent (ajout seul)."),

    # --- inscription-et-verification.md
    (R + "inscription-et-verification.md", 71,
     [("sa page du lien d'inscription ne montre ni activité ni caisse, son étape de vente s'y appelant « Votre facturation », et qui y facture suit",
       "sa page du lien d'inscription ne montre ni activité, ni caisse, ni étape de vente, son propriétaire facturant d'office dans chaque établissement du cabinet, et qui facture dans ces établissements suit")],
     None,
     "L'étape « Votre facturation » ne portait que la case « Je facture moi-même ici » : elle disparaît, comme l'étape « Votre vente » d'une entreprise (relevé de la maquette : L2 se retire, 6 étapes deviennent 5). Plus de « y » qui renverrait à la page du lien d'inscription (relecture 1, N8)."),

    # --- administration-de-l-editeur.md
    (R + "administration-de-l-editeur.md", 51,
     [("l'ancien propriétaire devient administrateur comme à une transmission.",
       "l'ancien propriétaire devient administrateur comme à une transmission, dont le transfert reprend aussi l'attente de la caisse personnelle du propriétaire, s'il en a une ouverte qui n'est pas vide (une caisse vide se ferme d'elle-même : voir « Caisse et clôtures »), jusqu'à sa fermeture par qui ferme la caisse d'un vendeur, par la clôture du jour ou à son minuit (au compte désigné : « La caisse personnelle du propriétaire est encore ouverte : vous accepterez la propriété quand elle sera fermée, au plus tard à la fin de la journée. »), le verrou de la ligne de la société et l'inscription au journal des événements de chaque établissement (voir « Comptes et équipe », « Transmission de la propriété ») (caisse : décision de Claude, option recommandée).")],
     None,
     "Le transfert forcé reprend l'attente de la transmission au lieu de fermer d'office : la caisse d'un propriétaire absent se ferme par un responsable ou une personne autorisée à clôturer (caisse-et-clotures.md, l. 39), par la clôture du jour ou à son minuit (l. 38) ; seule une caisse avec un mouvement est attendue ; une caisse vide se ferme d'elle-même, comme à la transmission (caisse-et-clotures.md, l. 40), par la fonction de la base qui ne ferme qu'une caisse sans mouvement, écriture hors de l'établissement courant écrite dans isolation-et-lectures.md, l. 67 ; le message ne nomme aucun établissement. Même verrou et même journal qu'à la transmission (relecture 1, N3 ; relecture 2, N1 et N2). Le renvoi nomme le thème par son titre, « Caisse et clôtures » (vérification finale 1, D6). Question QW29-8."),

    # --- cabinets.md
    (R + "cabinets.md", 24,
     [("sans aucune activité, et y facture ses honoraires avec le même moteur",
       "sans aucune activité, et y facture ses honoraires comme le font les experts-comptables, avec le même moteur")],
     None,
     "La décision de l'éditeur (« un cabinet doit facturer selon comme font tout expert comptable ») s'écrit comme la sienne, dans la ligne « Établissement et honoraires », déjà « décision de l'éditeur, précisée par Claude » ; le détail est dans production-comptable-du-cabinet.md (relecture 1, N6). Ajout court : cabinets.md est près de 40 000 caractères et le lot W30 le change ensuite."),
    (R + "cabinets.md", 25,
     [("Y facturent son propriétaire, là où il coche « Je facture moi-même ici », et les membres",
       "Y facturent son propriétaire, d'office, et les membres"),
      ("(noms : décision de Claude, option recommandée)", "(« Facturer » : décision de Claude)")],
     None,
     "Le propriétaire du cabinet facture d'office dans chaque établissement du cabinet ; la marque de Claude ne vise plus que le nom « Facturer » (le nom « Je facture moi-même ici » disparaît), sans « option recommandée » : sa question, QW28-4, est close par la décision de l'éditeur du 22/12, qui ne rejette que le nom « Je facture moi-même ici » (vérification finale 1, D1)."),

    # --- equipe-du-cabinet.md
    (R + "equipe-du-cabinet.md", 15,
     [("comme dans un vrai cabinet d'expertise comptable, et, dans les établissements du cabinet, avec les autorisations d'établissement que le propriétaire lui y coche, jamais précochées.",
       "comme dans un vrai cabinet d'expertise comptable ; dans les établissements du cabinet, le propriétaire a d'office tous les droits, « Facturer » compris, et chaque membre les autorisations d'établissement que le propriétaire lui y coche, jamais précochées.")],
     None,
     "« Chacun » comprenait le propriétaire, qui ne se coche rien : il a d'office « Facturer » ; les membres gardent les autorisations cochées par lui."),
    (R + "equipe-du-cabinet.md", 58,
     [("toutes les autorisations d'établissement sauf celles de vente.", "toutes les autorisations d'établissement sauf « Facturer ».")],
     None,
     "Vocabulaire du cabinet : l'ancien propriétaire perd « Facturer » ; le nouveau la lui coche s'il le veut."),
    (R + "equipe-du-cabinet.md", 65,
     [("la facture d'honoraires s'émet par un compte autorisé à vendre dans cet établissement, comme toute facture (décision de Claude, option recommandée).",
       "la facture d'honoraires s'émet par le propriétaire du cabinet ou par un membre à qui il coche « Facturer » dans cet établissement, comme toute facture (fiche client : décision de Claude, option recommandée ; « Facturer » : décision de Claude).")],
     None,
     "Qui émet la facture d'honoraires : le propriétaire d'office (décision de l'éditeur, hors de la marque), les membres avec « Facturer » ; la marque est bornée à ce que Claude a tranché (relecture 1, N6) : la fiche client garde la marque d'origine de la ligne, avec « option recommandée », et « Facturer » la perd, sa question, QW28-4, étant close par la décision de l'éditeur du 22/12, qui ne rejette que le nom « Je facture moi-même ici » (vérification finale 1, D1)."),
    (R + "equipe-du-cabinet.md", 67,
     [("les honoraires (forfait, temps passé, provision, travail en plus, honoraire complémentaire lié à un résultat seulement où l'ordonnance n° 45-2138, art. 24, le permet, périodicité) et le budget de temps,",
       "les honoraires, en montants hors taxe (forfait, avec le montant de chacune de ses périodes, mois, trimestre ou année, et sa facture au début ou à la fin de chacune, temps passé et son taux horaire, provision, travail en plus, honoraire complémentaire lié à un résultat seulement où l'ordonnance n° 45-2138, art. 24, le permet, périodicité) et le budget de temps,")],
     None,
     "Facturer comme les experts-comptables : la lettre fixe en hors taxe le montant de chaque période du forfait (mensualités) et le moment de sa facture, et le taux horaire du temps passé, que « Honoraires à facturer » passe au TTC (production-comptable-du-cabinet.md, ligne ajoutée à la fin). Aucun mandat de débours : l'ordonnance n° 45-2138, art. 22, n'est lue que dans le recueil de l'Ordre, donc relue avant le lot (lois-a-relire.md, W29-1) (relecture 2, B2). Aucune rétractation n'est écrite : aucun client particulier n'a de lettre de mission dans PILIQI (décision de l'éditeur du 23/12 ; vérification finale 2, point 1), et W30 relit sur Légifrance le code de la consommation, L. 221-3, avant d'écrire quoi que ce soit sur la rétractation d'une lettre de mission ; le contenu de R. 111-2, connu par extrait seulement, n'est pas écrit (lois-a-relire.md, l. 14) et reste dans W29-1. Le texte nouveau (montants hors taxe) entre sous les marques déjà dans la ligne."),

    # --- production-comptable-du-cabinet.md
    (R + "production-comptable-du-cabinet.md", 28,
     [("le forfait de chaque période,",
       "le forfait de chaque période (au montant et à la date, début ou fin de la période, que fixe la lettre, PILIQI ne le partageant jamais ; chaque mensualité est une facture ordinaire qui imprime sa période « du … au … » (CGI, ann. II, art. 242 nonies A) ; facturée au début de sa période, elle suit la période à échoir d'une facture répétée (voir « Documents de vente », « Factures répétées »), sa TVA, sous l'option pour les débits, étant exigible au mois de sa facture (voir « TVA exigible et régimes de TVA »)),")],
     None,
     "Mensualités : chaque période du forfait se propose au montant et à la date de la lettre, sans partage par PILIQI ; la facture du début de période renvoie seulement aux factures répétées (documents-de-vente.md, l. 116 et 117), sans leurs sources, qui appuient la période échue (vérification finale 1, D5) ; la période imprimée et l'exigibilité sous l'option pour les débits (tva-exigible-et-regimes.md, l. 19) (relecture 2, N10). Le texte nouveau entre sous la marque déjà en tête de la ligne. Le montant de la lettre étant hors taxe et toute vente se calculant depuis le TTC, son passage au TTC est réglé par la ligne ajoutée à la fin (« Montants hors taxe des honoraires ») et soumis à l'éditeur (QW29-9) : la première version disait à tort qu'aucune règle d'arrondi n'était nécessaire (relecture 1, B4)."),
    (R + "production-comptable-du-cabinet.md", 29,
     [("dès que son inscription est vérifiée, comme sur ses lettres de mission et ses livrables ;",
       "dès que son inscription est vérifiée, comme sur ses lettres de mission et ses livrables ; chaque ligne proposée par « Honoraires à facturer » dit la mission, la nature (forfait, provision, temps passé, travail en plus, honoraire complémentaire lié à un résultat) et la période facturées (CGI, ann. II, art. 242 nonies A), et la facture cite la date de la version de la lettre de mission qu'elle suit ;")],
     None,
     "Désignation précise de chaque prestation (CGI, ann. II, art. 242 nonies A, lu par service-public.gouv.fr, F31808), toutes les natures de la l. 28 comprises (relecture 1, N7). La mention de l'Ordre ne change pas : ce que la première version tirait de l'ordonnance, art. 20 (radiation), et du décret, art. 153 (association de gestion et de comptabilité), lus seulement dans les recueils de l'Ordre, est retiré et relu avant le lot (lois-a-relire.md, W29-1) (relecture 1, B1 ; relecture 2, N4 et N5)."),
    (R + "production-comptable-du-cabinet.md", "fin", None,
     "- Débours et frais d'une facture d'honoraires : dans un établissement d'un cabinet, la ligne « Débours » (voir « Prix et TVA des ventes », « Débours ») ne vaut que pour une somme payée au nom et pour le compte du client, sous son mandat, sur une pièce du tiers au nom du client, dont le cabinet lui rend compte au centime près et qui passe au compte de passage des débours (voir « Comptabilité de la société », « Comptes de PILIQI ») ; PILIQI ne refuse pas la ligne, qu'il ne peut contrôler, que le client ait ou non une lettre de mission, et son aide le dit : « Un débours est une somme payée au nom et pour le compte de votre client, sous son mandat, sur une pièce à son nom. Sinon, c'est un frais : ajoutez-le en ligne de service, avec la TVA. » ; une somme que le cabinet paie en son propre nom et refacture (déplacements, logiciels, affranchissement, facture d'un tiers adressée au cabinet) est un frais, ligne de service à la TVA de ses honoraires, jamais un débours (BOI-TVA-BASE-10-10-30, § 200 à 230) ; ce que l'ordonnance n° 45-2138, art. 22, permet au cabinet de payer pour son client se relit avant le lot (voir « Lois à relire avant leur lot », W29-1) (décision de Claude ; aide sans refus : décision de Claude, option recommandée).",
     "Débours d'un cabinet : conditions du BOFiP lu (version du 11/05/2022, § 200 à 230 : mandat préalable, tacite admis s'il est vraisemblable, au nom du mandant, reddition de comptes, comptes de passage), sans mandat exigé dans la lettre, que PILIQI ne peut pas contrôler ; aide seule, sans refus, avec ou sans lettre de mission (relecture 1, N4 ; relecture 2, N8) ; l'art. 22 de l'ordonnance, lu dans le recueil de l'Ordre seulement, et la question de l'avance sur les fonds du cabinet vont dans W29-1 (relecture 2, B2). Règle tout à fait nouvelle, ajoutée à la fin. Question QW29-10."),
    (R + "production-comptable-du-cabinet.md", "fin", None,
     "- Montants hors taxe des honoraires : les montants de la lettre de mission et ceux qu'ajoute « Ajouter des honoraires » sont hors taxe ; chaque ligne que propose « Honoraires à facturer » est d'une seule unité, à son montant hors taxe (le forfait de la période, la provision, le travail en plus, l'honoraire complémentaire ou, au temps passé, les heures × le taux horaire de la lettre, arrondis une fois au centime le plus proche, un demi-centime exact au centime supérieur, sa désignation disant les heures et le taux) ; son PU TTC vaut ce montant × (1 + le taux de TVA de la ligne), arrondi une fois de même, puis elle se calcule comme toute vente, depuis son TTC, comme une ligne du guichet unique (voir « Prix et TVA des ventes » ; « Guichet unique OSS ») ; une ligne seule retombe pile sur son montant hors taxe, et le HT d'un document de plusieurs lignes au même taux peut s'écarter de la somme de leurs montants hors taxe d'un centime par paire de lignes au plus (deux forfaits de 20,83 € HT à 20 % : 25,00 € TTC chacun, 41,67 € HT au document au lieu de 41,66 €), ce que dit l'aide de « Honoraires à facturer » (décision de Claude, option recommandée).",
     "Les cabinets fixent leurs honoraires hors taxe, alors que toute vente se calcule depuis le TTC (prix-et-tva.md, l. 75, 94 et 99) : passage du HT au TTC comme au guichet unique (guichet-unique-oss.md, l. 39). Vérifié par script sur tous les montants de 0,01 € à 10 000,00 € aux taux de 20 ; 13 ; 10 ; 8,5 ; 5,5 ; 2,1 ; 1,75 ; 1,05 et 0,9 % : une ligne d'une unité redonne toujours son HT ; plusieurs lignes au même taux s'en écartent au plus d'un centime par paire (n lignes : au plus n ÷ 2 centimes, arrondi en dessous). Le temps passé se passe au TTC sur le HT de la ligne entière, jamais sur un PU horaire arrondi, qui s'écarterait jusqu'à 13 centimes pour 37,5 heures. Point de calcul et d'arrondi : soumis à l'éditeur, QW29-9 (relecture 1, B4)."),

    # --- missions-du-cabinet.md
    (R + "missions-du-cabinet.md", 47,
     [("s'y déposent comme pièces. PILIQI n'y calcule",
       "s'y déposent comme pièces. Sa lettre de mission et ses honoraires se tiennent hors de PILIQI, sans fiche client ni facture dans un établissement du cabinet. PILIQI n'y calcule")],
     None,
     "Décision de l'éditeur du 23/12 : le cabinet ne facture dans PILIQI ses honoraires qu'à ses clients liés, et un client hors de PILIQI n'y a ni fiche client ni facture ; le dirigeant, personne physique, n'est pas une société liée : la lettre et les honoraires du foyer se tiennent hors de PILIQI, ce que dit la seule phrase ajoutée ; QW29-5 est tranchée par cette décision et sort des questions (vérification finale 2, B1). Le reste de la ligne reste mot pour mot, télétransmission comprise (« ce que demanderait une lettre de mission propre (décret n° 2012-432, art. 151-2) ») ; aucun autre article n'est cité. Pas de marque : application d'une décision de l'éditeur, la l. 46 gardant la sienne. Le sort du dossier du foyer lui-même reste la question Q10 de W30."),

    # --- lois-a-relire.md
    (R + "lois-a-relire.md", "fin", None,
     "- **W29-1** (source non officielle) · Ordonnance n° 45-2138, art. 18, 20 et 22, et décret n° 2012-432, art. 151, 151-2, 153, 154 et 158 à 163, dans leur version d'aujourd'hui sur Légifrance (lus seulement dans les recueils de l'Ordre de 2024), avec les décrets n° 2025-483 et n° 2025-506 (ce dernier non lu, à confirmer), qui les ont peut-être changés ; code de la consommation, L. 111-2 et R. 111-2 (connus par extrait) : titre et mention du tableau d'un cabinet radié ou suspendu, et facture de son travail d'avant ; mention qu'une association de gestion et de comptabilité peut porter (art. 153 : une faculté) ; mandat de recevoir, conserver ou délivrer des fonds et ses exceptions (art. 22), et le point à trancher, lecture d'un relecteur : une avance du cabinet sur ses propres fonds (greffe, annonces légales) se refacture-t-elle en débours ? ; lettre du tiers de confiance (art. 151-2) ; à un client particulier, avant le contrat, numéro de TVA, assureur ou garant, ses coordonnées et la couverture géographique de l'assurance ; honoraires contestés et confrère qui reprend un client. Règles : `production-comptable-du-cabinet.md`, « La facture d'honoraires est une facture ordinaire » (mention de l'Ordre) et « Débours et frais d'une facture d'honoraires » (sommes que le cabinet paie pour son client) ; `equipe-du-cabinet.md`, « Lettre de mission » (informations à donner à un client particulier avant le contrat) ; `missions-du-cabinet.md`, « Foyer fiscal d'un dirigeant » (télétransmission).",
     "Ce que la recherche et les relectures n'ont lu que dans le recueil de l'Ordre ou par extrait (pas au Journal officiel) se relit avant le lot, et aucune règle n'en est tirée d'ici là (lois-a-relire.md, l. 14) : radiation et suspension (art. 20), association de gestion et de comptabilité (art. 153), maniement de fonds (art. 22), lettre du tiers de confiance (art. 151-2), informations dues à un particulier (R. 111-2). L'élément vise les points en attente, pas toute la règle de la l. 29 (relecture 1, B1 ; relecture 2, B2 et N11)."),

    # --- feuille-de-route.md
    (".claude/feuille-de-route.md", 15,
     [("propriétaire qui supervise sans vendre,", "propriétaire qui vend d'office dans chaque établissement et coche les autorisations des autres,")],
     None,
     "L'étape 1 décrivait un propriétaire qui supervise sans vendre."),
    (".claude/feuille-de-route.md", 16,
     [("(par société 1 propriétaire, qui ne vend pas, au moins", "(par société 1 propriétaire, qui vend dans plusieurs établissements, une caisse ouverte à la fois, au moins")],
     None,
     "La campagne de tests prévoyait un propriétaire qui ne vend pas, qui n'existe plus ; elle exerce le propriétaire qui vend partout, une caisse à la fois."),
]

def lignes_de(fichier):
    texte = (DEPOT / fichier).read_text(encoding="utf-8")
    return texte, texte.split("\n")


def main():
    erreurs = []
    sortie = []
    copies = {}
    for fichier, ligne, remplacements, entiere, raison in CHANGEMENTS:
        if fichier not in copies:
            texte, lignes = lignes_de(fichier)
            copies[fichier] = {"origine": texte, "lignes": list(lignes), "fins": [], "nb": len(lignes)}
        c = copies[fichier]
        if ligne == "fin":
            avant = ""
            apres = entiere
            c["fins"].append(apres)
        else:
            avant = c["lignes"][ligne - 1]
            if remplacements is not None:
                apres = avant
                for ancien, nouveau in remplacements:
                    n = apres.count(ancien)
                    if n != 1:
                        erreurs.append(f"{fichier}:{ligne} : « {ancien[:60]}… » trouvé {n} fois")
                        continue
                    apres = apres.replace(ancien, nouveau)
            else:
                apres = entiere
            # indentation et puce gardées
            retrait_avant = avant[: len(avant) - len(avant.lstrip(" "))]
            retrait_apres = apres[: len(apres) - len(apres.lstrip(" "))]
            if retrait_avant != retrait_apres:
                erreurs.append(f"{fichier}:{ligne} : indentation changée")
            if avant.lstrip().startswith("- ") != apres.lstrip().startswith("- "):
                erreurs.append(f"{fichier}:{ligne} : puce changée")
            if apres == avant:
                erreurs.append(f"{fichier}:{ligne} : rien ne change")
            c["lignes"][ligne - 1] = apres
        if "\n" in apres:
            erreurs.append(f"{fichier}:{ligne} : retour à la ligne dans « apres »")
        if "désormais" in apres.lower():
            erreurs.append(f"{fichier}:{ligne} : « désormais »")
        if apres.count("décision de Claude") > 1 and ligne != 103:
            pass
        sortie.append({"fichier": fichier, "ligne": ligne, "avant": avant, "apres": apres, "raison": raison})

    # contrôles sur la copie en mémoire
    for fichier, c in copies.items():
        lignes = c["lignes"]
        if c["fins"]:
            # le fichier finit par un saut de ligne : la dernière entrée vide reste en dernier
            if lignes and lignes[-1] == "":
                lignes = lignes[:-1] + c["fins"] + [""]
            else:
                lignes = lignes + c["fins"]
        nouveau = "\n".join(lignes)
        if len(lignes) != c["nb"] + len(c["fins"]):
            erreurs.append(f"{fichier} : nombre de lignes changé")
        if fichier.startswith(".claude/rules/") and len(nouveau) >= 40000:
            erreurs.append(f"{fichier} : {len(nouveau)} caractères (40 000 ou plus)")
        c["nouveau"] = nouveau
        print(f"{fichier}: {len(c['origine'])} -> {len(nouveau)} caractères")

    # aucune « moi-même ici » ne reste
    restes = []
    for f in sorted((DEPOT / ".claude/rules").glob("*.md")) + [DEPOT / "CLAUDE.md", DEPOT / ".claude/feuille-de-route.md"]:
        rel = str(f.relative_to(DEPOT))
        texte = copies[rel]["nouveau"] if rel in copies else f.read_text(encoding="utf-8")
        for i, l in enumerate(texte.split("\n"), 1):
            if "moi-même ici" in l:
                restes.append(f"{rel}:{i}")
    if restes:
        erreurs.append("« moi-même ici » reste : " + ", ".join(restes))
    motifs = ["s'il y vend", "là où il vend", "vend lui-même", "sans vendre", "ne vend pas", "ne vend que", "Votre vente", "Votre facturation", "étape de vente", "qui ne vend", "s'il y facture", "lui-même s'il"]
    for f in sorted((DEPOT / ".claude/rules").glob("*.md")) + [DEPOT / "CLAUDE.md", DEPOT / ".claude/feuille-de-route.md"]:
        rel = str(f.relative_to(DEPOT))
        texte = copies[rel]["nouveau"] if rel in copies else f.read_text(encoding="utf-8")
        for i, l in enumerate(texte.split("\n"), 1):
            for m in motifs:
                k = l.find(m)
                if k >= 0:
                    print(f"RESTE {rel}:{i} « {m} » : …{l[max(0, k - 140):k + 100]}…")

    # integrations l. 34 : seule la clause du propriétaire
    for e in sortie:
        if e["fichier"].endswith("integrations-et-paiement-en-ligne.md"):
            a, b = e["avant"], e["apres"]
            if a.replace(", le propriétaire seulement là où il a coché « Je vends moi-même ici » ;", ", le propriétaire dans chaque établissement ;") != b:
                erreurs.append("integrations l. 34 : autre chose que la clause du propriétaire change")

    SORTIE.write_text(json.dumps(sortie, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(sortie)} entrées écrites ({sum(1 for e in sortie if e['ligne'] != 'fin')} lignes remplacées, {sum(1 for e in sortie if e['ligne'] == 'fin')} ajoutées à la fin)")
    if erreurs:
        print("ERREURS :")
        for e in erreurs:
            print(" -", e)
        sys.exit(1)
    print("Contrôles : aucune erreur")


main()
