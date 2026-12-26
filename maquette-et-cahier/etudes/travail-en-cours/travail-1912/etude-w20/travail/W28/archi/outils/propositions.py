"""Lot W28 : construit propositions-regles.json et .md, sur la base HEAD e1a783f2 + les quatre corrections W27 qui restent (archi/base),
vérifie chaque remplacement et applique le tout à une copie (archi/regles-apres-w28)."""
import json, os, shutil

R = '/home/user/piliqiediteur/.claude/rules/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/'
T = W + 'W28/'
BASE = T + 'archi/base/'
COPIE = T + 'archi/regles-apres-w28/'

w27 = json.load(open(W + 'W27/propositions-regles.json', encoding='utf-8'))
W27L = {(x['fichier'], x['ligne']): x for x in w27 if not x.get('fin')}

def lignes(d, f):
    with open(d + f, encoding='utf-8') as h:
        txt = h.read()
    assert txt.endswith('\n'), f
    return txt[:-1].split('\n')

CAB = "(voir « Cabinets d'expertise comptable », « Ce que voit un cabinet »)"
CHANGE = []  # (fichier, ligne, [(ancien, nouveau)] ou ('FIN', texte ajouté), raison)

def ch(f, n, subs, raison):
    CHANGE.append((f, n, subs, raison))

ch('cabinets.md', 24, [
    ("avec les activités qu'il y coche (aucune en général), et y facture", "sans aucune activité, et y facture"),
    ("facture électronique par sa plateforme agréée).",
     "facture électronique par sa plateforme agréée), sans caisse ni rien de ce que lui retire « Ce que voit un cabinet », ci-dessous (décision de l'éditeur, précisée par Claude, option recommandée)."),
], "Un cabinet n'a aucune activité (QW28-2, option a), pas de caisse (QW28-6, option a) et ne voit que ce qui lui sert (demande de l'éditeur).")
ch('cabinets.md', 25, [
    ("Y vendent son propriétaire, là où il coche « Je vends moi-même ici », et les membres du cabinet à qui il y coche les autorisations de vente ; aucun compte d'un cabinet ne vend jamais chez un client.",
     "Y facturent son propriétaire, là où il coche « Je facture moi-même ici », et les membres du cabinet à qui il y coche l'autorisation « Facturer », sans caisse personnelle (voir « Comptes et équipe ») ; aucun compte d'un cabinet ne vend jamais chez un client (noms : décision de Claude, option recommandée)."),
], "Un cabinet facture, il ne vend pas au comptoir : la case et l'autorisation disent ce qu'elles font (QW28-4, option a) ; sans caisse, pas de caisse personnelle (QW28-6).")

AJOUT = [('cabinets.md',
  "- Ce que voit un cabinet (décision de l'éditeur, précisée par Claude, option recommandée) : dans l'espace du cabinet, l'espace de sa société et le panneau de ses établissements, aucun menu, aucune palette, aucun tableau de bord, aucun « À faire », aucune cloche, aucun réglage, aucune étape de l'inscription ou de la création d'un établissement et aucun choix de formule ou d'option ne montre une fonction qui ne sert pas à un cabinet, celles des lignes qui suivent ; sa route rend « Page introuvable. », comme celle d'une activité non cochée, son geste est refusé sans rien écrire, et la base refuse ses données dans une société de ce type.",
  "Demande de l'éditeur : « si le cabinet n'a pas besoin, tu ne lui proposes pas les écrans qui ne lui vont pas ». La route refusée suit celle d'une activité non cochée (ecrans.md l. 73) et celle de la caisse dans un cabinet (caisse-et-clotures.md l. 16, proposition de ce lot), jamais le message d'une fonction hors formule, qui pousserait à changer de formule."),
 ('cabinets.md',
  "  - Un établissement d'un cabinet n'a ni activité, ni caisse, caisse personnelle, ticket de vente, « Ma caisse », « Les caisses » ou « Réglages de la caisse », ni « Moyens de paiement », ses moyens étant fixes (espèces, carte, chèque, virement, prélèvement et, dans la Complète, paiement en ligne ; jamais titres-restaurant ni chèques-vacances), ni produit, article fabriqué, stock, achat de marchandises ou fiche de fournisseur, ni devis, facture répétée, remise de fidélité, variante ou bon de livraison, ni vendeur ou tableau « Vendeurs », ni poste reconnu ; son catalogue n'a que ses services, et ses autorisations ne sont que celles des fonctions qu'il garde, jamais précochées.",
  "Liste fermée de ce qu'un cabinet ne voit pas (QW28-1 à QW28-4, options a). Les titres-restaurant ne paient qu'un repas ou des aliments, les chèques-vacances que des prestataires conventionnés : ils ne servent pas à des honoraires. « Honoraires à facturer » propose déjà le forfait de chaque période : une facture répétée le facturerait deux fois."),
 ('cabinets.md',
  "  - Il garde : clients, factures d'honoraires et provisions sur honoraires, avoirs, paiements (espèces notées depuis la facture, sous leurs plafonds, dans « Hors des caisses »), relances, débours, services, « Factures d'achat » réduite aux factures reçues, notes de frais et indemnités kilométriques selon son abonnement, caisse sécurisée (« Registre sécurisé ») et « Clôtures » faites d'elles-mêmes, e-reporting, facture électronique, paiement en ligne dans la Complète, « Équipe de l'établissement », « Réglages des factures » (les paramètres « Factures et devis » de tout établissement, sans ce qui touche aux devis), « Télécharger les documents » (factures, avoirs, paiements, clôtures, factures reçues) et « Données personnelles » ; la loi lui garde le registre et les clôtures dès qu'il note le paiement d'un particulier (CGI, art. 286, I, 3° bis) et les espèces, qu'il ne peut refuser (code pénal, R. 642-3).",
  "Ce que la loi garde (étude de droit W27 et W28 : un logiciel qui note le paiement d'un particulier tient la caisse sécurisée, même sans caisse au comptoir) et ce dont un cabinet se sert ; noms des entrées : QW28-6."),
 ('cabinets.md',
  "  - L'espace de sa société n'a ni « Les caisses », ni « Fournisseurs », ni « Achats et dépenses » ; le choix de son abonnement ne lui montre jamais les devis, le stock et la fidélité, ni le lien avec un cabinet ou un expert-comptable déclaré pour lui-même ; le tableau de bord et les graphiques de ses établissements ne comptent que ses factures, ses avoirs et ses paiements (voir « Tableau de bord »).",
  "Un cabinet n'a ni caisse, ni facture d'achat, ni fiche de fournisseur (catalogue.md l. 98) ; il n'est jamais le client d'un cabinet (l. 41). La phrase sur l'abonnement vaut avec les formules comme avec la carte : les écrans de l'abonnement d'un cabinet attendent leur lot."),
]

ch('caisse-et-clotures.md', 19, [
    ("sont des modes de paiement de tout établissement, sans règle de TVA propre",
     "sont des modes de paiement de tout établissement, hors celui d'un cabinet d'expertise comptable " + CAB + ", sans règle de TVA propre"),
], "Ces titres ne paient pas des honoraires ; un cabinet ne les voit jamais (« Ce que voit un cabinet »).")
ch('caisse-et-clotures.md', 16, [
    ("- Caisse et clôtures : une seule caisse par établissement.",
     "- Caisse et clôtures : une seule caisse par établissement, hors d'un établissement d'un cabinet d'expertise comptable, qui n'a pas de caisse, seulement la caisse sécurisée et ses clôtures " + CAB + " (décision de l'éditeur, précisée par Claude, option recommandée)."),
], "Demande de l'éditeur : un cabinet n'a pas de caisse et ne voit pas les écrans qui ne lui vont pas ; la loi lui garde la caisse sécurisée dès qu'il note le paiement d'un particulier (CGI, art. 286, I, 3° bis ; BOI-TVA-DECLA-30-10-30, § 30 et 40) (QW28-6).")
ch('caisse-et-clotures.md', 17, [
    ("a la caisse sécurisée, ses clôtures et son ticket Z, même quand la loi ne l'exige pas",
     "a la caisse sécurisée, ses clôtures et son ticket Z (dans un établissement d'un cabinet, sa clôture du jour, faite d'elle-même à minuit et montrée dans « Clôtures »), même quand la loi ne l'exige pas"),
], "Un cabinet n'a pas de caisse (l. 16) mais garde le registre et les clôtures que la loi demande : son ticket Z est sa clôture du jour, sans ticket de vente (QW28-6).")
ch('caisse-et-clotures.md', 18, [
    ("« Je vends moi-même ici » dans un établissement y a une caisse personnelle", "« Je vends moi-même ici » dans un établissement, hors d'un établissement d'un cabinet, y a une caisse personnelle"),
], "Sans caisse, pas de caisse personnelle (l. 16).")
ch('caisse-et-clotures.md', 24, [
    ("n'acceptez pas. » (décision de Claude).",
     "n'acceptez pas. » (décision de Claude) ; un établissement d'un cabinet d'expertise comptable n'a pas ces réglages, ses moyens étant fixes " + CAB + " (décision de Claude, option recommandée)."),
], "Ces réglages disent au comptoir ce qui est accepté ; un cabinet n'a pas de comptoir, et ses moyens sont fixes.")
ch('caisse-et-clotures.md', 38, [
    ("et son minuit ferme toute caisse personnelle qui ne l'a pas été.",
     "et son minuit ferme toute caisse personnelle qui ne l'a pas été ; un établissement d'un cabinet n'a pas ce bouton, sa journée se clôturant d'elle-même à son minuit (décision de Claude, option recommandée)."),
], "Sans caisse, rien n'attend la fin de la journée : la clôture se fait seule à minuit, comme celle d'une journée oubliée.")
ch('caisse-et-clotures.md', 84, [
    ("« Les caisses » pour les autres, qui y voient aussi les caisses encore ouvertes.",
     "« Les caisses » pour les autres, qui y voient aussi les caisses encore ouvertes ; un établissement d'un cabinet n'a ni l'un ni l'autre, son menu nommant sa caisse sécurisée « Registre sécurisé » et ses clôtures « Clôtures » " + CAB + " (décision de Claude, option recommandée)."),
], "Noms du menu d'un établissement sans caisse (QW28-6).")
ch('caisse-et-clotures.md', 115, [
    ("PILIQI dit partout « caisse sécurisée », jamais « certifiée »",
     "PILIQI dit partout « caisse sécurisée » (au menu d'un établissement d'un cabinet, « Registre sécurisé »), jamais « certifiée »"),
], "Le nom du menu d'un cabinet ne contredit pas la règle du mot « certifiée ».")
ch('caisse-et-clotures.md', 119, [
    ("seuls les autres modes notés depuis une fiche ou un rapprochement vont dans « Hors des caisses » (décision de Claude, option recommandée).",
     "seuls les autres modes notés depuis une fiche ou un rapprochement vont dans « Hors des caisses » (décision de Claude, option recommandée). Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de caisse, un paiement ou un remboursement en espèces se note depuis la fiche de son document, au nom de qui le note, sous ses plafonds, et va dans « Hors des caisses » de la clôture du jour " + CAB + " (décision de Claude, option recommandée)."),
], "Sans cette exception, un cabinet ne pourrait jamais noter des espèces, qu'il ne peut refuser (code pénal, R. 642-3).")

ch('paiements-et-avoirs.md', 17, [
    ("Ils se proposent partout, et un établissement", "Ils se proposent partout, hors dans un établissement d'un cabinet d'expertise comptable, qui ne les a jamais, et un établissement"),
], "Même raison que caisse-et-clotures.md l. 19.")
ch('paiements-et-avoirs.md', 48, ('FIN',
    " Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de devis, la provision sur honoraires se reçoit sur la version en vigueur, signée, de la lettre de mission du dossier ; une version remplacée la refuse : « Cette lettre de mission est remplacée : la provision se reçoit sur sa version en vigueur. » (voir « Documents de vente », « Acomptes ») (décision de Claude, option recommandée)."),
    "Sans devis, la lettre de mission tient lieu d'accord écrit sur les honoraires (ordonnance n° 45-2138, art. 24 ; décret n° 2012-432, art. 151) ; la provision la désigne (QW28-1, option a).")

ch('documents-de-vente.md', 109, ('FIN',
    " Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de devis, l'acompte est la provision sur honoraires : il désigne la version signée de la lettre de mission du dossier, donnée de la société du cabinet visée par sa clé composée (societe_id, …), se propose dans « Honoraires à facturer » et donne la même facture ou le même reçu d'acompte, que déduit la facture de la période (décision de Claude, option recommandée)."),
    "QW28-1, option a : la provision garde tout le moteur des acomptes (facture d'acompte, reçu d'acompte, déduction) ; seule change la pièce qu'elle désigne, ce qui change sa clé en base.")

ch('production-comptable-du-cabinet.md', 28, [
    ("le forfait de chaque période, le temps passé d'une mission au temps et les honoraires complémentaires saisis ;",
     "le forfait de chaque période, la provision que prévoit la lettre, le temps passé d'une mission au temps, le travail en plus convenu par écrit avec le client et l'honoraire complémentaire lié à un résultat fixé d'avance que la lettre prévoit, ces deux derniers saisis par « Ajouter des honoraires » par le propriétaire, le signataire ou le chef de mission du dossier, avec la date et la pièce de l'accord écrit, et inscrits au journal du dossier ; l'honoraire lié à un résultat ne se propose ni ne se saisit jamais sur une mission de tenue, centralisation, ouverture, arrêté, surveillance, redressement ou consolidation des comptabilités, de révision ou d'attestation des comptes, ni sur une mission qui participe à la détermination de l'assiette fiscale ou sociale du client (ordonnance n° 45-2138, art. 2 et 24) ;"),
    ("qu'émet un compte autorisé à y vendre", "qu'émet un compte autorisé à y facturer"),
    ("« Mettre de côté » demande un motif.",
     "« Mettre de côté » demande un motif, et la ligne passe dans l'onglet « Mises de côté », d'où « Remettre à facturer » la rend ; une ligne au temps passé reste « À préciser » jusqu'à ce que « Préciser et émettre » confirme ses heures, lues dans les saisies de temps de la période, au taux de la lettre de mission ; l'onglet « Rentabilité » montre la rentabilité de chaque dossier, à qui peut la lire (voir « Équipe et dossiers du cabinet ») (onglets et noms : décision de Claude, option recommandée)."),
], "Loi (ordonnance n° 45-2138, art. 24, lu sur Légifrance) : les « honoraires complémentaires » sont ceux liés à un résultat fixé d'avance, interdits sur les missions de l'art. 2, deux premiers alinéas, et sur celles qui participent à l'assiette fiscale ou sociale ; un travail en plus, convenu par écrit avant d'être fait, reste permis. « Facturer » : QW28-4. Les onglets et « Préciser et émettre » donnent un écran à ce que la ligne demandait déjà (ligne mise de côté qui reste lisible, temps passé à confirmer) et à la rentabilité de « Équipe et dossiers du cabinet ».")

ch('equipe-du-cabinet.md', 59, ('FIN',
    " Aucun dossier ne se crée au SIREN du cabinet lui-même, dont la comptabilité se tient dans l'espace de sa société (voir « Comptabilité de la société ») (décision de Claude, option recommandée)."),
    "QW28-5, option a : la comptabilité du cabinet est celle d'une société ; un dossier à son propre SIREN la doublerait.")
ch('equipe-du-cabinet.md', 67, [
    ("les honoraires (forfait, temps passé, honoraires complémentaires, périodicité)",
     "les honoraires (forfait, temps passé, provision, travail en plus, honoraire complémentaire lié à un résultat seulement où l'ordonnance n° 45-2138, art. 24, le permet, périodicité)"),
    ("la case de l'article 163 et, pour la paie", "la case de l'article 163, pour un client particulier le médiateur de la consommation du cabinet (code de la consommation, L. 616-1) et, pour la paie"),
], "Art. 24 (voir production-comptable-du-cabinet.md l. 28) ; sans devis, la lettre de mission est le contrat qui donne au client particulier (foyer fiscal) son médiateur, comme le pied d'un devis (devis.md l. 36).")

ch('comptes-et-equipe.md', 33, [
    ("et la décoche quand sa caisse y est fermée", "et la décoche quand sa caisse personnelle, s'il en a une, y est fermée"),
    ("et comptent au tableau de bord « Vendeurs ».",
     "et comptent au tableau de bord « Vendeurs », hors d'un établissement d'un cabinet. Dans un établissement d'un cabinet d'expertise comptable, elle se dit « Je facture moi-même ici » et lui donne l'autorisation « Facturer » (créer et émettre une facture, enregistrer un encaissement), sans ticket, bon d'avoir, vente sans stock ni caisse personnelle " + CAB + " (décision de Claude, option recommandée)."),
], "QW28-4, option a : même case, mêmes effets, nom de ce que fait un cabinet, qui n'a ni caisse personnelle ni tableau « Vendeurs » (critique, constat 12).")
ch('comptes-et-equipe.md', 35, [
    ("clôture la journée et ferme la caisse d'un vendeur ;", "clôture la journée et ferme la caisse d'un vendeur, hors d'un établissement d'un cabinet, qui n'a ni caisse ni bouton de clôture (voir « Caisse et clôtures ») ;"),
], "Un établissement d'un cabinet n'a pas de caisse et sa journée se clôture d'elle-même à minuit (caisse-et-clotures.md l. 16 et l. 38, propositions de ce lot) (critique, constat 11).")
ch('comptes-et-equipe.md', 39, [
    ("clôture la journée et ferme la caisse d'un vendeur.", "clôture la journée et ferme la caisse d'un vendeur, hors d'un établissement d'un cabinet, qui n'a ni caisse ni bouton de clôture (voir « Caisse et clôtures »)."),
], "Même raison que l. 35 (critique, constat 11).")
ch('tableau-de-bord.md', 15, [
    ("- Le relevé de caisse de chaque compte qui vend (« Fermer ma caisse ») sépare", "- Le relevé de caisse de chaque compte qui vend (« Fermer ma caisse »), hors d'un établissement d'un cabinet, qui n'a pas de caisse personnelle (voir « Caisse et clôtures »), sépare"),
], "Sans caisse personnelle, pas de relevé ni de « Fermer ma caisse » (caisse-et-clotures.md l. 18, proposition de ce lot) (critique, constat 10).")
ch('comptes-et-equipe.md', 103, [
    ("chaque « Je vends moi-même ici » se décoche, le nouveau propriétaire la cochant lui-même là où il vend.",
     "chaque « Je vends moi-même ici » (« Je facture moi-même ici » dans un cabinet) se décoche, le nouveau propriétaire la cochant lui-même là où il vend ou facture."),
], "Même case sous son nom de cabinet (QW28-4) ; la transmission de la propriété d'un cabinet la décoche aussi (critique, constat 13).")
ch('cabinets.md', 26, ('FIN',
    " Dans un établissement du cabinet, « Nouveau client » propose d'abord « Depuis un dossier », la saisie à la main restant possible (décision de Claude, option recommandée)."),
    "La fiche naît du dossier, depuis sa lettre de mission : l'écran le dit en premier ; un client qui n'est pas sur PILIQI se tape encore (étude des besoins W28 ; critique, constat 8).")
ch('comptes-et-equipe.md', 60, [
    ("présente dans tout établissement :", "présente dans tout établissement, hors celui d'un cabinet d'expertise comptable :"),
], "Un cabinet ne fabrique ni ne prépare de bien (« Ce que voit un cabinet »).")

ch('connexion-et-securite.md', 74, [
    ("Un membre du cabinet n'ouvre jamais son compte avec son identifiant, même sur un poste reconnu d'un établissement du cabinet : il choisit",
     "Un membre du cabinet n'ouvre jamais son compte avec son identifiant : il choisit"),
], "Un établissement d'un cabinet n'a plus de poste reconnu (l. 76).")
ch('connexion-et-securite.md', 76, ('FIN',
    " Un établissement d'un cabinet d'expertise comptable n'a pas de postes reconnus, aucun de ses comptes n'ayant son identifiant pour mot de passe (décision de Claude, option recommandée)."),
    "QW28-3, option a : un poste reconnu ne sert qu'au compte dont le mot de passe est l'identifiant (l. 74) ; dans un cabinet, il n'y en a aucun.")

ch('activites-et-limites.md', 18, ('FIN',
    " Un établissement d'un cabinet d'expertise comptable n'en a aucune : ni l'inscription ni la création d'un établissement ne les montrent, et la base refuse toute activité dans une société de ce type (décision de Claude, option recommandée)."),
    "QW28-2, option a : aucune des six cases n'a de lien avec la profession ; une activité commerciale n'y est qu'accessoire et encadrée (ordonnance n° 45-2138, art. 22).")
ch('activites-et-limites.md', 34, [
    ("Ce qu'a tout établissement, sans case (décision de Claude, option recommandée) :",
     "Ce qu'a tout établissement, sans case, hors ce que n'a jamais un cabinet " + CAB + " (décision de Claude, option recommandée) :"),
], "Renvoi à la liste fermée (postes reconnus, caisse, fidélité…).")

ch('ecrans.md', 73, [
    ("de même la route d'un écran d'une activité que l'établissement n'a pas cochée (décision de Claude).",
     "de même la route d'un écran d'une activité que l'établissement n'a pas cochée ou d'une fonction qu'un cabinet n'a pas (décision de Claude ; cabinet : voir « Cabinets d'expertise comptable », « Ce que voit un cabinet »)."),
], "Même refus que pour une activité non cochée : la route ne dit rien de plus.")
ch('ecrans.md', 101, [
    ("caisse sécurisée, clôtures, « Les caisses » et e-reporting compris (voir « Caisse et clôtures »)",
     "caisse sécurisée, clôtures, « Les caisses » et e-reporting compris, hors ce que n'a pas un cabinet (voir « Caisse et clôtures » ; « Cabinets d'expertise comptable », « Ce que voit un cabinet »)"),
], "Renvoi à la liste fermée : un cabinet n'a pas « Les caisses ».")
ch('ecrans.md', 102, [
    ("sans « Cabinet comptable » ni « Mon cabinet »,", "sans « Cabinet comptable », « Mon cabinet », « Les caisses », « Fournisseurs » ni « Achats et dépenses »,"),
], "Un cabinet n'a ni caisse, ni fiche de fournisseur, ni facture d'achat (« Ce que voit un cabinet »).")

ch('inscription-et-verification.md', 71, [
    ("avec les activités qu'il choisit,", "sans aucune activité,"),
    ("; qui y vend suit « Cabinets d'expertise comptable » et « Comptes et équipe ».",
     "; sa page du lien d'inscription ne montre ni activité ni caisse, son étape de vente s'y appelant « Votre facturation », et qui y facture suit « Cabinets d'expertise comptable » et « Comptes et équipe » (décision de l'éditeur, précisée par Claude, option recommandée)."),
], "QW28-2, QW28-4 et QW28-6, options a.")

ch('isolation-espace-de-la-societe.md', 72, [
    ("ne se montre qu'à qui voit l'une de ces deux parts (décision de Claude, option recommandée).",
     "ne se montre qu'à qui voit l'une de ces deux parts, jamais dans un cabinet d'expertise comptable, qui n'a pas de facture d'achat et lit ses charges dans « Charges » (décision de Claude, option recommandée)."),
], "Sans facture d'achat, l'écran ne serait qu'une copie de « Charges ».")

ch('tableau-de-bord.md', 27, [
    ("ses encaissements et « Ma caisse » ;",
     "ses encaissements et « Ma caisse » ; dans un établissement d'un cabinet d'expertise comptable, « Honoraires » à sa place : facturé du jour net des avoirs, TTC puis HT, avec le nombre de factures, encaissé du jour par mode et factures en retard de paiement, sans ticket, panier moyen ni caisse (décision de l'éditeur, précisée par Claude, option recommandée) ;"),
], "Le tableau de bord d'un établissement du cabinet ne dit que ses honoraires.")

ch('comptabilite.md', 15, [
    ("- Dans la Complète, le propriétaire choisit, depuis l'espace de sa société, la tenue de chaque exercice (décision de Claude, option recommandée) :",
     "- Dans la Complète, le propriétaire choisit, depuis l'espace de sa société, la tenue de chaque exercice ; dans un cabinet d'expertise comptable, qui n'a ni cabinet lié ni expert-comptable déclaré, il la tient seul, sans « Tenue par mon cabinet », la troisième tenue s'y appelant « Tenue hors de PILIQI » (décision de Claude, option recommandée) :"),
], "QW28-5, option a : un cabinet n'est jamais le client d'un cabinet (cabinets.md l. 41) ni ne déclare d'expert-comptable (l. 74) ; seul son propriétaire entre dans l'espace de sa société (ecrans.md l. 102).")

ch('catalogue.md', 57, [
    ("; leur effet est dans « Territoires et ventes hors de France » (décision de Claude).",
     "; leur effet est dans « Territoires et ventes hors de France » (décision de Claude) ; dans un établissement d'un cabinet d'expertise comptable, « Prestation immatérielle » est cochée d'office (décision de Claude, option recommandée)."),
], "La ligne range déjà l'expertise comptable parmi les prestations immatérielles ; la case cochée d'office évite une erreur de lieu de taxation pour un client d'un autre pays.")

# Construction
sortie, raisons = [], []
for f, n, subs, raison in CHANGE:
    B = lignes(BASE, f)
    H = lignes(R, f)
    base = B[n - 1]
    if isinstance(subs, tuple):
        nouveau = base + subs[1]
    else:
        nouveau = base
        for a, b in subs:
            assert nouveau.count(a) == 1, (f, n, a[:60])
            nouveau = nouveau.replace(a, b, 1)
    assert nouveau != base
    k = (f, n)
    e = {'fichier': f, 'ligne': n, 'actuel': H[n - 1]}
    if k in W27L:
        assert W27L[k]['actuel'] == H[n - 1], ('W27 périmée', f, n)
        assert W27L[k]['nouveau'] == base, ('base', f, n)
        e['w27'] = base
        e['remplace_w27'] = True
        assert 'Remplace la proposition W27' in raison, k
    else:
        assert base == H[n - 1], ('base differente de HEAD', f, n)
        assert 'Remplace la proposition W27' not in raison, k
    e['nouveau'] = nouveau
    sortie.append(e)
    raisons.append(raison)
for f, t, raison in AJOUT:
    sortie.append({'fichier': f, 'fin': True, 'nouveau': t})
    raisons.append(raison)

ordre = sorted(range(len(sortie)), key=lambda i: (sortie[i]['fichier'], 1 if sortie[i].get('fin') else 0, sortie[i].get('ligne', 0), i))
sortie = [sortie[i] for i in ordre]
raisons = [raisons[i] for i in ordre]

if os.path.isdir(COPIE):
    shutil.rmtree(COPIE)
os.makedirs(COPIE)
fichiers = sorted({x['fichier'] for x in sortie})
bilan, numeros = {}, []
for f in fichiers:
    H = lignes(R, f)
    B = lignes(BASE, f)
    N = list(B)
    for x in sortie:
        if x['fichier'] != f:
            continue
        if x.get('fin'):
            N.append(x['nouveau'])
        else:
            N[x['ligne'] - 1] = x['nouveau']
    txt = '\n'.join(N) + '\n'
    open(COPIE + f, 'w', encoding='utf-8').write(txt)
    assert len(txt) < 40000, (f, len(txt))
    bilan[f] = (len(H), len(B), len(N), len('\n'.join(H) + '\n'), len('\n'.join(B) + '\n'), len(txt))
cf = {}
for x in sortie:
    f = x['fichier']
    if x.get('fin'):
        cf[f] = cf.get(f, 0) + 1
        numeros.append(bilan[f][1] + cf[f])
    else:
        numeros.append(x['ligne'])
json.dump(sortie, open(T + 'propositions-regles.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'numeros': numeros, 'bilan': bilan}, open(T + 'archi/numeros-apres.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

md = ['# Lot W28 · Propositions de règles : l\'espace du cabinet comme il faut\n']
md.append("Base : règles au commit e1a783f2 (la caisse reste comprise dans le forfait, l'option « Caisse » est retirée par l'éditeur) ; W27 n'y ajoute plus que quatre corrections, sans ligne commune avec W28. Un cabinet n'a pas de caisse : ce lot l'écrit lui-même (`caisse-et-clotures.md` l. 16 à 19, 24, 38, 84, 115, 119 ; `comptes-et-equipe.md` l. 35 et 39 ; `tableau-de-bord.md` l. 15 ; `cabinets.md`).\n")
md.append("Règles sous `/home/user/piliqiediteur/.claude/rules/`, lues seulement. Ces propositions s'appliquent après celles du lot W27 (`travail/W27/propositions-regles.json`) : chaque changement donne la ligne, son texte actuel entier (règles d'aujourd'hui), le texte que lui donne la proposition W27 quand W27 change aussi cette ligne, et le texte nouveau entier, qui part du texte W27 et le remplace. Aucune ligne n'est gagnée ni perdue, sauf les lignes nouvelles en fin de fichier. Le même contenu, pour un script, est dans `propositions-regles.json` ({fichier, ligne, actuel, nouveau} pour une ligne changée, avec `w27` et `remplace_w27` quand W27 change aussi la ligne ; {fichier, fin: true, nouveau} pour une ligne ajoutée, dans l'ordre où elles s'ajoutent). Les tailles sont comptées en caractères, comme `wc -m` en UTF-8, sur une copie où W27 puis W28 sont appliqués (`archi/regles-apres-w28/`).\n")
md.append("Règle générale (fin de `cabinets.md`, « Ce que voit un cabinet ») : un cabinet ne voit nulle part une fonction qui ne lui sert pas ; sa route rend « Page introuvable. », son geste est refusé, la base refuse ses données. Ailleurs, un renvoi court.\n")
md.append('## Bilan par fichier\n')
md.append('| Fichier | Lignes aujourd\'hui | Lignes après W27 | Lignes après W28 | Caractères aujourd\'hui | Caractères après W27 | Caractères après W28 |')
md.append('|---|---|---|---|---|---|---|')
for f in fichiers:
    md.append('| `%s` | %d | %d | %d | %d | %d | %d |' % ((f,) + bilan[f]))
md.append('')
for f in fichiers:
    md.append('## `%s`\n' % f)
    for x, r, num in zip(sortie, raisons, numeros):
        if x['fichier'] != f:
            continue
        if x.get('fin'):
            md.append('### Ligne nouvelle %d (fin du fichier)\n' % num)
            md.append('Nouveau :\n')
            md.append('```text\n' + x['nouveau'] + '\n```\n')
        else:
            md.append('### Ligne %d%s\n' % (num, ' (remplace la proposition W27 de cette ligne)' if x.get('remplace_w27') else ''))
            md.append('Actuel :\n')
            md.append('```text\n' + x['actuel'] + '\n```\n')
            if x.get('w27'):
                md.append('Texte de la proposition W27, que ce changement reprend et remplace :\n')
                md.append('```text\n' + x['w27'] + '\n```\n')
            md.append('Nouveau :\n')
            md.append('```text\n' + x['nouveau'] + '\n```\n')
        md.append('Raison : ' + r + '\n')
open(T + 'propositions-regles.md', 'w', encoding='utf-8').write('\n'.join(md))
print(len(sortie), 'entrées')
for f in fichiers:
    print(f, bilan[f])
