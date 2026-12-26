"""Tour 1 : met à jour questions-lot2.md depuis sa copie d'avant (avant-correction-tour1/questions-lot2.md)."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(ICI)
t = open(os.path.join(D, 'avant-correction-tour1', 'questions-lot2.md'), encoding='utf-8').read()


def rep(a, b):
    global t
    if t.count(a) != 1:
        sys.exit(f'« {a[:70]} » trouvé {t.count(a)} fois')
    t = t.replace(a, b)


rep("Cinq questions nouvelles restent ouvertes pour le lot 2 (QW30-6 à QW30-10).",
    "Huit questions nouvelles restent ouvertes pour le lot 2 (QW30-6 à QW30-13).")

# QW30-7 : clients prévenus dès la confirmation, encaissements après le départ
rep("et l'e-mail qui confirme le départ les redit. Jusqu'à la date d'effet,",
    "et l'e-mail qui confirme le départ les redit, avec ce fait : le paiement d'une facture encore due après la date "
    "d'effet ne se note plus dans PILIQI, et son encaissement se déclare hors de PILIQI. Dès la confirmation, chaque "
    "client est prévenu de la date d'effet ; il l'est de nouveau si le départ s'annule, puis au jour d'effet. Jusqu'à la "
    "date d'effet,")

# QW30-8 : vigilance par relation
rep("PILIQI n'efface la vigilance qu'à la demande du cabinet, après la remise de l'export, ou à son terme.",
    "PILIQI n'efface la vigilance qu'à la demande du cabinet, après la remise de l'export, ou à son terme, relation "
    "par relation : un client parti puis revenu a une relation par lien, et seule s'efface la vigilance d'une relation "
    "finie depuis cinq ans.")

# QW30-10 : textes et option qui exige l'identification
rep("alors que la fiche client de l'établissement du cabinet se créait depuis la lettre de mission.",
    "alors que la fiche client de l'établissement du cabinet se créait depuis la lettre de mission. Deux textes "
    "touchent ce point, à relire sur leur source officielle avant le lot qui le code (W30-9) : le décret n° 2012-432, "
    "art. 151, demande un contrat écrit (la lettre de mission) ; le Code monétaire et financier, L. 561-5, demande "
    "l'identification du client avant d'entrer en relation d'affaires.")
rep("La lettre de mission est un contrat qui peut exister hors de PILIQI, et rien ne justifie d'empêcher la facture d'un client lié.\n- **b)** Ni fiche ni facture avant la lettre signée dans PILIQI : le cabinet facture hors de PILIQI le travail d'avant cette signature.",
    "La lettre de mission est un contrat qui peut exister hors de PILIQI, et rien ne justifie d'empêcher la facture "
    "d'un client lié. Cette option laisse facturer un client lié dont l'identification n'est pas encore notée dans "
    "PILIQI : le cabinet en répond, l'identification pouvant être faite hors de PILIQI puis déposée dans le dossier.\n"
    "- **b)** La fiche et la facture tapée restent permises sans lettre signée dans PILIQI, mais seulement une fois "
    "l'identification du client et son niveau de risque enregistrés dans le dossier. PILIQI s'assure alors qu'aucune "
    "facture ne part avant l'identification ; un débours urgent attend cet enregistrement.\n"
    "- **c)** Ni fiche ni facture avant la lettre signée dans PILIQI : le cabinet facture hors de PILIQI le travail "
    "d'avant cette signature.")

nouvelles = """### QW30-11 · L'invitation d'un SIREN qui s'inscrit lui-même avant de l'accepter

**Le fait.** Un cabinet invite le SIREN d'une entreprise qui n'est pas inscrite. Avant d'accepter l'invitation, l'entreprise s'inscrit elle-même par la page publique, puis sa société est validée. Vos règles disent que seul l'envoi d'une invitation par « Inviter un client » apprend au cabinet que le SIREN est inscrit, et les règles d'aujourd'hui rendent caduques, à ce moment, les invitations ouvertes des cabinets pour ce SIREN. La critique de la partie cabinet proposait d'en faire une demande de rattachement.

**Options.**

- **a) (recommandée, écrite en attendant)** L'invitation devient caduque à la validation de la société, et le cabinet la voit « Close », sans la raison. S'il invite de nouveau ce SIREN par « Inviter un client », il apprend alors l'inscription et l'invitation devient une demande de rattachement, adressée au propriétaire de la société. Cela suit votre décision : le cabinet n'apprend l'inscription qu'à l'envoi.
- **b)** L'invitation devient d'elle-même une demande de rattachement, à la validation de la société, sans les établissements choisis par le cabinet. Le cabinet n'a rien à renvoyer, mais il apprend l'inscription sans avoir rien envoyé, ce qui change votre décision. Il faudrait aussi une écriture nouvelle hors de la société (l'identifiant de l'invitation et la société qui la reçoit, écrits depuis le contexte de la société), montrer au cabinet sa ligne inchangée jusqu'à la réponse, et les tests de la conversion, de l'isolation et de la concurrence avec le retrait de l'invitation.

### QW30-12 · Le FEC et les comptes d'un exercice clos que le cabinet n'a pas encore remis à la fin du lien

**Le fait.** En « Tenue par mon cabinet », le cabinet remet à la société le FEC et les comptes annuels de chaque exercice. Si le lien prend fin après la clôture d'un exercice et avant cette remise, le dossier passe « au lien terminé », en lecture seule : il ne remet plus rien dans PILIQI. Le décret n° 2012-432, art. 156, demande au cabinet qui interrompt sa mission de s'efforcer de ne pas porter préjudice au client.

**Options.**

- **a) (recommandée, écrite en attendant)** Le cabinet remet ce FEC et ces comptes au client hors de PILIQI. Le dossier reste en lecture seule, et le cabinet ne travaille dans PILIQI qu'avec ses clients liés. Le message de fin du lien et celui du départ ne promettent que ce qui a été remis, et disent que le cabinet transmet le reste hors de PILIQI.
- **b)** Permettre « Remettre au client » après la fin du lien, pour les livrables d'un exercice clos avant cette fin. Le client garde tout dans PILIQI, mais le cabinet écrirait chez une société qui n'est plus son client, ce qui change votre décision et demande une écriture nouvelle hors de son cabinet, avec ses tests d'isolation.

### QW30-13 · Les noms de ceux qui paient, dans « Recettes et dépenses » d'un dossier au régime de la déclaration contrôlée

**Le fait.** « Recettes et dépenses » classe les lignes de banque d'un professionnel libéral, par le partage de sa banque ou par un relevé importé dans le dossier. Les règles disent que PILIQI n'y reçoit jamais l'identité d'un patient ni d'un client du professionnel. Le lot ajoute le relevé importé, quand le client ne partage pas sa banque. Or le libellé d'un virement reçu, importé ou partagé, porte souvent le nom de celui qui paie.

**Options.**

- **a) (recommandée, écrite en attendant)** Les libellés des crédits se masquent : dès l'import pour un relevé importé, à l'affichage pour le partage de la banque. Seuls restent leur date, leur montant et leur mode. Le secret dû aux patients est gardé ; le classement des recettes se fait sur la date, le montant et le mode.
- **b)** Garder les libellés et retirer la phrase. Le classement est plus facile, mais PILIQI montre au cabinet le nom de ceux qui paient, souvent des patients.

"""
rep("### E1 · Les honoraires après la fin du lien", nouvelles + "### E1 · Les honoraires après la fin du lien")

# E4 : clients prévenus dès la confirmation, encaissements
rep("au jour où le départ prend effet, tous ses liens finissent, chaque client prévenu dans son « À faire » et par e-mail.",
    "chaque client prévenu dès la confirmation, avec la date d'effet, et de nouveau si le départ s'annule ; au jour où "
    "le départ prend effet, tous ses liens finissent, chaque client prévenu dans son « À faire » et par e-mail ; "
    "l'encaissement d'une facture encore due après cette date se déclare hors de PILIQI.")

open(os.path.join(D, 'questions-lot2.md'), 'w', encoding='utf-8').write(t)
print('questions-lot2.md écrit')
