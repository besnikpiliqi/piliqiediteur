import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/groupeC')
from moteur import Plan, M

p = Plan('cabinets.md')

# l. 15 : S194 (Complète), S236 (établissements que le lien ouvre)
p.sub(15, [
    ("- L'expert-comptable de la société, cabinet lié ou expert-comptable déclaré (décision de l'éditeur du 12/12/2026)",
     "- Dans la Complète du client (voir `abonnements-formules.md`), l'expert-comptable de la société, cabinet lié ou expert-comptable déclaré (décision de l'éditeur du 12/12/2026)"),
    ("Les huit cases, les établissements ouverts et les partages que règle le propriétaire valent pour l'un comme pour l'autre",
     "Les huit cases, les établissements que le propriétaire ouvre au lien ou à la déclaration et les partages qu'il règle valent pour l'un comme pour l'autre"),
    ("(voir « Connexion et sécurité des comptes »).",
     "(voir « Connexion et sécurité des comptes ») " + M('S194', 'S236') + "."),
], ['S194', 'S236'], "« les établissements ouverts » (devient « que le propriétaire ouvre au lien ou à la déclaration »)")

# l. 16 : S195 (DSN)
p.sub(16, [
    ("et la télétransmission de la CA3 et de la DSN au titre du mandat d'un signataire vérifié ; l'expert-comptable déclaré note les CA3 qu'il dépose hors de PILIQI (voir « Déclaration de TVA ») (décision de Claude du 13/12/2026) ;",
     "et la télétransmission de la CA3 au titre du mandat d'un signataire vérifié ; l'expert-comptable déclaré note les CA3 qu'il dépose hors de PILIQI (voir « Déclaration de TVA ») (décision de Claude du 13/12/2026) ; une DSN ne part pas de PILIQI tant que l'éditeur n'en a pas choisi le canal, et celle qui est déposée hors de PILIQI se note (voir « Autres missions du cabinet », « DSN ») ;"),
    ("(échanges : décision de Claude, option recommandée, 13/12/2026).",
     "(échanges : décision de Claude, option recommandée, 13/12/2026) " + M('S195') + "."),
], ['S195'], "la télétransmission de la DSN")

# Définitions : lien actif, cabinet actif (S205, G4-64), sous la suspension et la révocation du cabinet
p.ajouter(34, "    - Un lien est actif de son acceptation à sa fin ; un cabinet est actif quand il n'est ni suspendu, ni résilié, ni révoqué ; une lecture ou un geste du cabinet chez son client exige un lien actif et un cabinet actif, et un signataire valable pour ceux que les règles réservent au signataire (voir « Équipe et dossiers du cabinet », « Signataire ») ; d'un cabinet qui n'est pas actif ou pas vérifié, envers ses clients, son propriétaire ne fait plus que mettre fin à ses liens et retirer ses invitations et demandes de lien encore ouvertes (ci-dessus, « Un cabinet validé crée et travaille ») " + M('S205') + ".", ['S205'])

# Un seul lien ou une seule déclaration (S201)
p.ajouter(40, "    - Une société a au plus un lien actif ou une déclaration en cours, ce que garantit un index unique partiel sur la table des liens ; chaque geste qui crée, rattache ou termine un lien ou une déclaration, la tâche de chaque heure comprise, verrouille d'abord la ligne de la société et relit l'état ; il y a au plus une demande ouverte entre une société et un cabinet, par un index unique partiel ; chaque paire de gestes a son test du groupe `concurrence` " + M('S201') + ".", ['S201'])

# l. 43 : S095, S197 (En attente), S211 (UTC)
p.full(43, "  - Une invitation ou une demande sans réponse expire 7 × 24 heures après son envoi, compté en instants UTC, hors l'invitation « En attente » d'une société validée (plus bas), et le cabinet peut la retirer tant qu'aucun lien n'en est né " + M('S095', 'S197', 'S211') + ".",
       ['S095', 'S197', 'S211'], "« après 7 jours » (devient 7 × 24 heures en instants UTC) ; « tant qu'elle n'est pas acceptée » (devient « tant qu'aucun lien n'en est né »)")

# l. 44 : état « En attente » (S095, S197)
p.sub(44, [
    ("(décision de Claude du 13/12/2026).",
     "(décision de Claude du 13/12/2026) ; une invitation acceptée par une société qui n'a pas pris la Complète se montre « En attente », sans la raison, état que la base contraint avec les autres états de l'invitation " + M('S095', 'S197') + "."),
], ['S095', 'S197'])

# l. 46 : la formule (S095)
p.sub(46, [
    ("ne choisit que son mot de passe ;", "ne choisit que son mot de passe et sa formule ;"),
    ("après le délai prévu plus bas.", "après le délai prévu plus bas " + M('S095') + "."),
], ['S095'])

# Après (a) : parcours de l'invitation et formule (S095)
p.ajouter(49, "    - Sur la page de son invitation, la personne choisit aussi sa formule, la Complète proposée d'office, puis voit l'écran « Votre abonnement commence » ; accepter valide la société et commence l'abonnement. Avec la Complète, le lien naît dans la même transaction. Avec une autre formule, la société est validée sans lien : l'invitation passe « En attente », sans expiration, le cabinet la voyant « En attente », sans la raison ; elle devient le lien, avec les établissements et les autorisations de l'invitation, dans la transaction où la société prend la Complète, et prend fin si le cabinet la retire ou si le propriétaire la refuse depuis son espace ; elle s'efface 48 heures après sa fin. L'« À faire » de l'espace de la société dit « [Cabinet] attend votre lien : le lien avec un cabinet est dans la Complète. », avec « Changer votre formule et vos options » " + M('S095') + ".", ['S095'])

# Après (b) : demande de rattachement hors de la Complète (S095, S184, S197)
p.ajouter(50, "    - Une demande de rattachement reçue par une société hors de la Complète s'affiche aussi dans l'« À faire » de son espace ; sa page propose « Passer à la Complète et accepter », un seul geste, avec les gardes d'un changement de formule (voir `abonnements-formules.md`) ; la demande expire comme toute demande (ci-dessus) ; une société résiliée n'accepte aucune demande " + M('S095', 'S184', 'S197') + ".", ['S095', 'S184', 'S197'])

# l. 51 : désigner dans la Complète (S184, S197)
p.full(51, "  - Le propriétaire d'une société inscrite, dans la Complète et non résiliée, peut aussi désigner lui-même un cabinet vérifié, cherché par SIREN ou par nom ; le lien naît quand le propriétaire du cabinet accepte, dans les 7 jours ; hors de la Complète, la page dit « Le lien avec un cabinet est dans la Complète. », avec « Passer à la Complète » " + M('S184', 'S197') + ".",
       ['S184', 'S197'])

# l. 55 : S236
p.sub(55, [
    ("règle (cases, établissements ouverts, partages)", "règle (cases, établissements qu'il ouvre au lien ou à la déclaration, partages)"),
    ("(voir « Comptes et équipe »).", "(voir « Comptes et équipe ») " + M('S236') + "."),
], ['S236'], "« établissements ouverts » (devient « qu'il ouvre au lien ou à la déclaration »)")

# Après le choix des établissements : la banque et la sélection (S190)
p.ajouter(58, "    - Le partage « banque en lecture seule » ne s'offre qu'avec « Tous les établissements, présents et futurs » ; passer à une sélection le retire dans le même geste, après la confirmation « Votre comptable ne verra plus votre banque. », ce que la base garantit ; avec une sélection, un justificatif déposé ou une facture électronique reçue ne s'ouvre que s'il vise un établissement de la sélection " + M('S190') + ".", ['S190'])

# l. 59 : deux cases (S193)
p.full(59, "  - Pour un cabinet comme pour l'expert-comptable déclaré, « Factures : voir toutes celles de l'établissement » et « Clôtures de caisse : voir toutes celles de l'établissement » sont deux cases, chacune pour toutes les pièces de sa nature de l'établissement, jamais celles d'un seul vendeur ou d'une seule caisse " + M('S193') + ".",
       ['S193'], "« une seule case »")

# l. 69 : déclarer dans la Complète (S184, S197)
p.full(69, "  - Seul le propriétaire de la société déclare, en redonnant son mot de passe, dans une société validée, dans la Complète, qui n'est ni un cabinet, ni résiliée, ni close, ni révoquée ; une société suspendue dans la Complète le peut encore ; la base refuse une déclaration dans une société qui attend son code " + M('S184', 'S197') + ".",
       ['S184', 'S197'], "une société résiliée ne déclare plus")

# l. 90 : révocation de la société cliente (S215)
p.full(90, "  - La déclaration prend fin aussi, ses comptes retirés, quand le propriétaire la retire et à la révocation de la société. La révocation d'une société cliente met fin de même à son lien, avec les effets d'une fin décidée du côté du client ; le message au cabinet dit seulement « Le lien avec [dénomination] (SIREN [SIREN]) a pris fin le JJ/MM/AAAA. » " + M('S215') + ".",
       ['S215'])

# l. 91 : délais en instants UTC (S211)
p.full(91, "  - Au plus 50 invitations et demandes de lien par cabinet sur les 24 heures glissantes qui précèdent ; après le refus d'une invitation, ou après le refus, le retrait ou l'expiration d'une demande de lien, une partie ne renouvelle son invitation ou sa demande à la même autre partie que 7 × 24 heures après ; ces délais se comptent en instants UTC " + M('S211') + ".",
       ['S211'], "« par jour » et « après 7 jours » (deviennent 24 heures glissantes et 7 × 24 heures)")

# l. 92 : abonnement d'un cabinet (S129, texte de G4-14)
p.full(92, "  - L'abonnement d'un cabinet suit sa formule, comme celui de toute société : ses établissements comptent comme ceux de toute société et ses membres comme ses comptes, l'espace du cabinet étant dans chaque formule, sans prix par dossier (voir `abonnements-formules.md`) ; chaque client, invité ou venu par la déclaration de son expert-comptable, paie le sien ; le lien et la déclaration ne valent que dans la Complète du client, et un client qui la quitte voit le lien finir le jour où la baisse prend effet (décision de Claude, option recommandée, 13/12/2026 ; décision de Claude, option recommandée, 19/12/2026, QM156, QM164, QM165) " + M('S129') + ".",
       ['S129'], "« (voir « Abonnements ») », remplacé par le renvoi à `abonnements-formules.md`")

p.construire()
