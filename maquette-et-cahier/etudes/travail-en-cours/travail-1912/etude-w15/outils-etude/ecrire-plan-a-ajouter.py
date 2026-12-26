"""Écrit etude-w15/plan-a-ajouter.md depuis la liste des ajouts ci-dessous."""
ICI = '/tmp/claude-0/s/776445562285/scratchpad/etude-w15/'
E = "(étude W15 du 20/12/2026)"
def D(f, n):
    return f"(`{f}`, QW15-{n}, décision de Claude, option recommandée, 20/12/2026)"
def Q(liste, fichiers, pluriel=False):
    if pluriel:
        return (f"{liste}, posées à l'éditeur par l'étude W15 du 20/12/2026 (`etudes/etude-w15/consignes-w15.md`, « Résumé ») : "
                f"leur option a est écrite dans {fichiers} (décision de Claude, option recommandée, 20/12/2026) et le lot la code ; "
                "une réponse de l'éditeur, quand elle vient, change la règle.")
    return (f"{liste}, posée à l'éditeur par l'étude W15 du 20/12/2026 (`etudes/etude-w15/consignes-w15.md`, « Résumé ») : "
            f"son option a est écrite dans {fichiers} (décision de Claude, option recommandée, 20/12/2026) et le lot la code ; "
            "une réponse de l'éditeur, quand elle vient, change la règle.")
QO = "- **Questions ouvertes (relevé des lots)** : "
FQ = "le lot code la règle écrite, sans la trancher ; une réponse de l'éditeur, quand elle vient, change la règle."
A = []  # (zone, titre, ancre, ajout)
def aj(z, t, a, b):
    A.append((z, t, a, b))

# L11
aj('L11', "« Écrans », dernière sous-puce",
   "  - 003, 029 et 042 « La société » (`{\"v\":\"m\",\"t\":\"societe\"}`), vus par `hperrin`, `tgirard`, `mjoseph`.",
   "  - 003, 029 et 042 « La société » (`{\"v\":\"m\",\"t\":\"societe\"}`), vus par `hperrin`, `tgirard`, `mjoseph` ;\n"
   f"  - les fenêtres « Indiquer comme établissement principal » et « Changer de SIRET » de 105 (`images-module-1b/` N1.1-etablissements-indiquer-comme-principal, N1.2-etablissements-changer-de-siret) {E}.")
aj('L11', "« Tests », avant la puce « navigateur » et cette puce",
   "  - navigateur : chaque geste de 105, 022, 060, 003, 029, 042.",
   "  - établissement principal : un seul à la fois par société, garanti par la base ; changé par le propriétaire ou l'administrateur autorisé, après la confirmation, chaque changement au journal d'audit de la société avec l'ancien et le nouveau ; l'écran dit « établissement principal », jamais « siège » ; l'indication ne change ni le siège lu au répertoire Sirene, ni le territoire du siège, ni l'établissement compris du forfait ; un établissement cédé n'est jamais proposé ; tout autre compte refusé sans rien écrire "
   + D('societe-et-etablissements.md', 1) + " ;\n"
   "  - changement de SIRET : le nouveau SIRET se choisit parmi ceux que le répertoire Sirene donne pour la société, jamais un SIRET d'un autre territoire ; le même établissement garde son historique ; l'ancien SIRET reste réservé ; l'adresse de réception des factures électroniques passe au nouveau SIRET le même jour ; refusé pour un établissement cédé et à tout compte que la règle n'autorise pas, sans rien écrire (`societe-et-etablissements.md`, « Un changement de SIRET » ; `inscription-et-verification.md` ; `facture-electronique.md`) ;\n"
   "  - navigateur : chaque geste de 105, 022, 060, 003, 029, 042, et des fenêtres N1.1 et N1.2.")
aj('L11', "nouvelle puce « Questions ouvertes », avant « Fait »",
   "- **Fait** : CI verte.",
   QO + Q("QW15-1 (confirmation de l'établissement principal)", "`societe-et-etablissements.md`") + "\n- **Fait** : CI verte.")

# L12
aj('L12', "« Écrans », dernière sous-puce",
   "  - l'acceptation de la transmission de la propriété.",
   "  - l'acceptation de la transmission de la propriété ;\n"
   f"  - la fenêtre « Redonner l'accès » de 023 et 061 (`images-module-1b/` N1.3-equipe-redonner-l-acces) ; le refus de « Annuler la nomination » ou « Garder » envoyés depuis une carte périmée de l'« À faire » de la société (`images-module-1d/` images-module-09-E9.8-a-faire-nomination-deja-decidee) {E}.")
aj('L12', "« Tests », avant la puce « navigateur » et cette puce",
   "  - navigateur : chaque geste de 101, 023, 061.",
   "  - « Redonner l'accès » : la personne présente tape elle-même son nouveau mot de passe, qui suit la règle des mots de passe choisis ; absente, son mot de passe redevient son identifiant, pour une seule connexion depuis un poste reconnu de son établissement, et la liste de l'équipe le dit ; le geste au propriétaire pour tout compte, au responsable pour un vendeur ou un observateur de son établissement, à l'administrateur autorisé dans sa portée ; tout autre compte refusé sans rien écrire (`connexion-et-securite.md` ; `comptes-et-equipe.md`) ;\n"
   "  - nomination déjà décidée ou refaite depuis : « Annuler la nomination » ou « Garder », envoyés depuis une carte qui a lu une autre nomination, sont refusés sans rien écrire, avec une alerte claire en français, et la carte quitte l'« À faire » (`comptes-et-equipe.md` ; `ecrans.md`) ;\n"
   "  - navigateur : chaque geste de 101, 023, 061, de la fenêtre N1.3 et du refus d'une nomination déjà décidée.")

# L20
aj('L20', "« Écrans », fin de la puce",
   "vus par `hperrin` et `mjoseph` : l'état de la chaîne, le journal des événements, la vérification.",
   f"vus par `hperrin` et `mjoseph` : l'état de la chaîne, le journal des événements, la vérification ; la fiche d'une ligne du registre, ouverte par « Afficher », et l'export du journal en XLSX à côté du CSV (`images-module-1d/` images-module-06-E6.8-registre-fiche-d-une-ligne, images-module-06-E6.8-registre-export-xlsx) {E}.")
aj('L20', "« Tests », avant la puce « navigateur » et cette puce",
   "  - navigateur : chaque geste de 013 et 052 (déplier une inscription : zéro requête ; lancer la vérification : appel au serveur qui retient son résultat au journal des événements).",
   "  - fiche d'une ligne : lue par son uuid dans l'établissement actif, sans rien écrire ; suite, numéro, horodatage, opérateur, document désigné par son numéro, empreinte entière, empreinte de la ligne précédente et signature entière ; le numéro mène à la fiche du document pour qui la lit seulement ; une ligne d'un autre établissement jamais lue "
   + D('caisse-et-clotures.md', 3) + " ;\n"
   "  - export du journal en CSV et en XLSX, avec les filtres de la liste, inscrit au journal d'audit de la société au nom du compte qui l'a fait (`emails-audit-fichiers.md`) ;\n"
   "  - navigateur : chaque geste de 013 et 052 (déplier une inscription : zéro requête ; lancer la vérification : appel au serveur qui retient son résultat au journal des événements) ; « Afficher » une ligne et les deux exports du journal.")
aj('L20', "nouvelle puce « Questions ouvertes », avant « Fait »",
   "- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.",
   QO + Q("QW15-3 (fiche d'une ligne du registre)", "`caisse-et-clotures.md`") + "\n- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.")

# L26
aj('L26', "« Écrans », fin de la puce",
   "l'attestation de l'établissement et son volet 2.",
   f"l'attestation de l'établissement et son volet 2 ; le résultat de « Vérifier la signature » sur la fiche d'une clôture du mois, intacte ou rupture trouvée (`images-module-06/` N6.5-fiche-d-un-mois-signature-intacte, N6.5-fiche-d-un-mois-rupture-trouvee) {E}.")
aj('L26', "« Tests », avant la puce « navigateur » et cette puce",
   "  - navigateur : chaque geste ajouté à 011 et 050.",
   "  - « Vérifier la signature » d'une clôture du mois ou de l'exercice, pour qui lit sa fiche : PILIQI recalcule l'empreinte, vérifie la signature et le chaînage à la clôture précédente ; intacte, rien ne s'écrit et l'écran dit « Signature vérifiée le JJ/MM/AAAA à HH:MM : intacte. » ; une rupture écrit sa seule alerte, qui prévient aussi l'éditeur ; la clôture ne se modifie ni ne se supprime ; une clôture d'un autre établissement jamais lue "
   + D('caisse-et-clotures.md', 2) + " ;\n"
   "  - navigateur : chaque geste ajouté à 011 et 050, dont « Vérifier la signature », intacte et rupture trouvée.")
aj('L26', "« Questions ouvertes », fin de la puce",
   "S067 (sections en 4.4) : " + FQ,
   "S067 (sections en 4.4) : " + FQ + " " + Q("QW15-2 (« Vérifier la signature »)", "`caisse-et-clotures.md`"))

# L27
aj('L27', "« Écrans », fin de la puce",
   "; « Envoyer par e-mail » et « Relancer » sur les fiches.",
   f"; « Envoyer par e-mail » et « Relancer » sur les fiches ; « Voir le message envoyé » d'un envoi de la fiche, ici un reçu de paiement (`images-module-1d/` images-module-23-E23.1-message-envoye-recu-de-paiement) {E}.")
aj('L27', "« Tests », avant la puce « navigateur » et cette puce",
   "  - navigateur : chaque geste de 027, 065 et des boutons d'envoi.",
   "  - « Voir le message envoyé » montre ce que garde l'envoi : destinataire, objet, message, instant, membre, PDF joint et son empreinte SHA-256, identifiant du message chez le fournisseur d'e-mails et état de remise ; un reçu de paiement part toujours, même au client qui préfère ses factures sur papier, numéroté sur la série RP ; un envoi d'un autre établissement jamais lu (`emails-audit-fichiers.md` ; `caisse-et-clotures.md`) ;\n"
   "  - navigateur : chaque geste de 027, 065 et des boutons d'envoi, dont « Voir le message envoyé ».")

# L34
aj('L34', "« Écrans », dernière sous-puce",
   "  - la fenêtre « Ajouter une charge » ; le téléchargement de l'état des charges (PDF et Excel, modèle E3).",
   "  - la fenêtre « Ajouter une charge » ; le téléchargement de l'état des charges (PDF et Excel, modèle E3) ;\n"
   f"  - les fenêtres « Ajouter un type de charge » et « Supprimer un type de charge » (`images-module-1d/` images-module-09-E9.7-ajouter-un-type-de-charge, images-module-09-E9.7-supprimer-un-type-de-charge) {E}.")
aj('L34', "« Tests », avant la puce « navigateur » et le début de cette puce",
   "  - navigateur : chaque geste de 080, 002, 041 et de la fenêtre ;",
   "  - types de charge de la société : créés par le propriétaire et l'administrateur coché seuls, jamais par le comptable ; nom unique dans la société ; chacun précise un type de PILIQI dont il reprend, sans les changer, le compte, la nature proposée, biens ou services et la marque « achat » ; un type qu'aucune charge ne porte se supprime, un type qui sert s'archive ; chaque geste avec son jeton et au journal d'audit de la société ; un type d'une autre société jamais lu ni choisi "
   + D('charges-et-tva.md', 4) + " ;\n"
   "  - navigateur : chaque geste de 080, 002, 041 et des fenêtres, dont l'ajout et la suppression d'un type de charge ;")
aj('L34', "« Questions ouvertes », fin de la puce",
   "S047, S064, S093, S205 (sections en 4.4) : " + FQ,
   "S047, S064, S093, S205 (sections en 4.4) : " + FQ + " " + Q("QW15-4 (types de charge de la société)", "`charges-et-tva.md`"))

# L35
aj('L35', "« Écrans », fin de la puce",
   "le message de la TVA au tableau de bord de la société.",
   f"le message de la TVA au tableau de bord de la société ; la fenêtre « Retirer » d'un compte de paiement des impôts et la liste qui le garde, marqué « Retiré le JJ/MM/AAAA » (`images-module-17/` N17.8-retirer-un-compte-de-paiement-fenetre, N17.8-compte-de-paiement-retire) {E}.")
aj('L35', "« Tests », avant la puce « navigateur » et cette puce",
   "  - navigateur : chaque geste de 081 ; « Voir les chiffres » et choisir un mois déjà chargé (zéro requête).",
   "  - retrait d'un compte de paiement des impôts : au propriétaire seul, avec le code de la double authentification, redemandé même sur un appareil de confiance ; le compte ne s'efface pas, reste marqué « Retiré le JJ/MM/AAAA », sans geste, et ne se modifie jamais : un changement crée un nouveau compte ; un accord qui l'avait choisi tombe, et la CA3 ne se télétransmet pas avant un nouvel accord ; le cabinet lié et l'expert-comptable déclaré lisent seulement « Comptes de paiement des impôts modifiés » et les quatre derniers chiffres ; jeton et journal d'audit de la société (`isolation-cabinets.md` ; `comptes-et-equipe.md` ; `connexion-et-securite.md` ; `declaration-de-tva.md`) ;\n"
   "  - navigateur : chaque geste de 081 ; « Voir les chiffres » et choisir un mois déjà chargé (zéro requête) ; la fenêtre « Retirer » d'un compte de paiement des impôts.")

# L48
aj('L48', "« Écrans », dernière sous-puce",
   "et la prise de la Complète qui fait naître le lien : L83.",
   "et la prise de la Complète qui fait naître le lien : L83 ;\n"
   f"  - « Portefeuille », les seuls dossiers où le membre tient un rôle, avec ce rôle (`images-module-13/` N13.6-portefeuille-proprietaire) ; la fiche d'un dossier après « Valider cette équipe » (`images-module-1d/` images-module-13-R13.3-dossier-equipe-validee) {E}.")
aj('L48', "« Tests », puce « navigateur »",
   "N24.14-refuser-l-invitation-fenetre et N24.14-dossiers-invitation-en-attente.",
   "N24.14-refuser-l-invitation-fenetre et N24.14-dossiers-invitation-en-attente ; chaque geste de N13.6-portefeuille-proprietaire et de la fiche d'un dossier dont l'équipe est validée.")
aj('L48', "« Tests », avant la puce « navigateur »",
   "  - navigateur : chaque geste de 110, 209, 213, 103, 099",
   "  - « Portefeuille » : les seuls dossiers où le membre tient lui-même un rôle, chacun avec son rôle et ce que lit la liste « Dossiers », sans autre chiffre ; « Dossiers » reste la liste de tous les dossiers qu'il ouvre, tous pour le propriétaire du cabinet ; un dossier où il n'a pas de rôle n'est jamais dans son portefeuille "
   + D('ecrans.md', 6) + " ;\n"
   "  - « Valider cette équipe » : l'équipe proposée ne vaut qu'une fois validée ; validée, elle devient l'équipe du dossier, et le bandeau d'un dossier sans signataire s'en va ; jeton et journal d'audit du cabinet (`equipe-du-cabinet.md` ; `demandes-repetees.md`) ;\n"
   "  - navigateur : chaque geste de 110, 209, 213, 103, 099")
aj('L48', "« Questions ouvertes », fin de la puce",
   "et le lot la code ; une réponse de l'éditeur, quand elle vient, change la règle.\n- **Fait**",
   "et le lot la code ; une réponse de l'éditeur, quand elle vient, change la règle. " + Q("QW15-6 (« Portefeuille »)", "`ecrans.md`") + "\n- **Fait**")

# L50
aj('L50', "« Écrans », fin de la puce",
   "; le lien de 7 jours où la personne choisit son mot de passe.",
   f"; le lien de 7 jours où la personne choisit son mot de passe ; la page « Justificatifs » de l'expert-comptable déclaré (`images-module-16/` N16.1-justificatifs-expert-comptable-declare) ; la fenêtre « Inviter votre expert-comptable » à créer l'espace de son cabinet et son e-mail (`images-module-1d/` images-module-13-E13.2-inviter-votre-expert-comptable ; `images-module-13/` EM13.1-email-invitation-a-creer-l-espace-du-cabinet) {E}.")
aj('L50', "« Tests », avant la puce « navigateur » et cette puce",
   "  - navigateur : chaque geste des écrans du lot.",
   "  - « Justificatifs » : en lecture, par mois, les dépôts de la société que l'expert-comptable déclaré lit, ceux d'une demande et, sous le partage des justificatifs déposés, ceux faits hors d'une demande, avec leur état (nouveau, utilisé, retiré) ; chaque fichier se télécharge en pièce jointe ; aucun geste sur un dépôt depuis cette page ; sans le partage, aucun dépôt fait hors d'une demande "
   + D('cabinet-hors-des-etablissements.md', 5) + " ;\n"
   "  - « Inviter votre expert-comptable » : par le propriétaire seul, à une adresse saisie ; l'e-mail nomme la société et mène à la page publique d'inscription d'un cabinet, sans aucun lien qui ouvre la société ; une invitation par adresse et par 7 × 24 heures, comptée dans les plafonds d'e-mails, avec son jeton et son entrée au journal d'audit ; le cabinet qui s'inscrit ne se lie pas de lui-même : la société le désigne "
   + D('cabinets.md', 9) + " ;\n"
   "  - navigateur : chaque geste des écrans du lot, dont la page « Justificatifs » et la fenêtre « Inviter votre expert-comptable ».")
aj('L50', "nouvelle puce « Questions ouvertes », avant « Fait »",
   "- **Fait** : CI verte ; relecture par le relecteur de l'isolation.",
   QO + Q("QW15-5 (page « Justificatifs ») et QW15-9 (invitation à créer l'espace du cabinet)", "`cabinet-hors-des-etablissements.md` et `cabinets.md`", True)
   + " L'état « retiré » d'un dépôt sur la page « Justificatifs » (`cabinet-hors-des-etablissements.md`) et la règle qui fait quitter au dépôt retiré les listes et les nombres du comptable (`echanges-cabinet-client.md`) sont soumis à l'éditeur (étude W15, « Trouvé en passant ») : le lot code la règle la plus récente, celle de la page.\n"
   "- **Fait** : CI verte ; relecture par le relecteur de l'isolation.")

# L52
aj('L52', "« Écrans », dernière sous-puce",
   "où se fond 216 (R15.2).",
   "où se fond 216 (R15.2) ;\n"
   f"  - l'onglet « Échanges » d'un dossier après la clôture d'une question répondue et celle d'un fil (`images-module-15/` R15.1-echanges-question-close-et-fil-clos) {E}.")
aj('L52', "« Tests », dernière sous-puce",
   "  - conservation : aucun échange ne s'efface avant dix ans ; un membre retiré ne lit plus rien ; un nouveau cabinet ne lit aucun échange du précédent.",
   "  - conservation : aucun échange ne s'efface avant dix ans ; un membre retiré ne lit plus rien ; un nouveau cabinet ne lit aucun échange du précédent ;\n"
   "  - questions et fils : une question du dossier se lit « Posée », « Répondue » ou « Close », et tout membre de l'équipe du dossier, sauf la consultation, la clôt ; un fil se clôt du côté du comptable seul, jamais par la société ; clos, il se lit sans plus recevoir de message, marqué « Fil clos le JJ/MM/AAAA par [nom] », et un nouveau fil reprend le sujet ; chaque clôture porte son jeton "
   + D('echanges-cabinet-client.md', 13) + " ; navigateur : chaque geste de R15.1-echanges-question-close-et-fil-clos.")
aj('L52', "« Questions ouvertes », fin de la puce",
   "S064, S192, S198, S205 (sections en 4.4) : " + FQ,
   "S064, S192, S198, S205 (sections en 4.4) : " + FQ + " " + Q("QW15-13 (clôture d'un fil)", "`echanges-cabinet-client.md`"))

# L56
aj('L56', "« Écrans », fin de la puce",
   "- **Écrans** : « Pièces » 113, 125, 144, 158, 172, 186 (`{\"v\":\"dos\",\"t\":\"pieces\"}`).",
   "- **Écrans** : « Pièces » 113, 125, 144, 158, 172, 186 (`{\"v\":\"dos\",\"t\":\"pieces\"}`) ; les fenêtres « Joindre à une écriture » et « Classer sans écriture » d'une pièce : la pièce jointe à une écriture enregistrée au brouillard sans pièce lui donne sa référence et sa date, et l'écriture peut alors se valider ; une pièce se classe avec un motif écrit, obligatoire ; chaque geste avec son jeton et au journal d'audit de la société (`images-module-16/` N16.1-joindre-a-une-ecriture, N16.1-classer-sans-ecriture ; `comptabilite.md` ; `demandes-repetees.md`) "
   + E + " ; tests en navigateur : chaque geste de ces deux fenêtres.")

# L57
aj('L57', "« Écrans », fin de la puce",
   "où la société dépose une pièce sur la ligne demandée.",
   "où la société dépose une pièce sur la ligne demandée ; la fenêtre « Joindre à une opération bancaire » d'une pièce : PILIQI propose les opérations sans pièce des comptes de banque que la personne voit, celles du montant de la pièce d'abord, puis celles de son mois, et le choix joint la pièce à l'opération et à l'écriture de son affectation, sans rien créer d'autre, avec son jeton et au journal d'audit de la société (`images-module-16/` N16.1-joindre-a-une-operation-bancaire ; "
   + D('comptabilite-cloture-banque-et-tresorerie.md', 15)[1:-1] + ") " + E + " ; tests : une opération d'un compte que la personne ne voit pas jamais proposée ; navigateur : chaque geste de la fenêtre.")
aj('L57', "nouvelle puce « Questions ouvertes », à la fin du lot",
   "et reprend le même code d'import (écart 6 de 4.3).",
   "et reprend le même code d'import (écart 6 de 4.3).\n" + QO + Q("QW15-15 (joindre une pièce à une opération bancaire)", "`comptabilite-cloture-banque-et-tresorerie.md`"))

# L60
aj('L60', "« Écrans », fin de la puce",
   "217 « Échéancier » (`{\"v\":\"ech\"}`), vu par `claire`, `paul`, `ines`, `sarah`, `marc`.",
   "217 « Échéancier » (`{\"v\":\"ech\"}`), vu par `claire`, `paul`, `ines`, `sarah`, `marc` ; l'onglet « TVA » après « Relancer le client » : tant que l'accord manque, le chef de mission relance le propriétaire à la main, une fois par jour au plus et par CA3, jamais d'elle-même ; la relance renvoie le même avis par la cloche et par un e-mail sans contenu, porte son jeton et s'inscrit au journal d'audit du cabinet et à celui de la société (`images-module-17/` R17.1-tva-relance-envoyee ; "
   + D('declaration-de-tva.md', 10)[1:-1] + ") " + E + " ; tests : une seconde relance le même jour refusée sans rien envoyer ; navigateur : « Relancer le client ».")
aj('L60', "nouvelle puce « Questions ouvertes », à la fin du lot",
   "anciennes maquettes n° 1 (coefficient de déduction, remboursement du crédit, arrondi de la CA3) et n° 8 (CA3 expliquée) ».",
   "anciennes maquettes n° 1 (coefficient de déduction, remboursement du crédit, arrondi de la CA3) et n° 8 (CA3 expliquée) ».\n" + QO + Q("QW15-10 (relance du client pour son accord)", "`declaration-de-tva.md`"))

# L63
aj('L63', "« Écrans », fin de la puce",
   "fondu dans l'« À faire » de l'accueil du cabinet (R15.2 de l'étude de la partie 15).",
   "fondu dans l'« À faire » de l'accueil du cabinet (R15.2 de l'étude de la partie 15). La feuille maîtresse d'un cycle de révision ne se dessine ni ne se code tant que l'éditeur n'a pas défini les cycles "
   + D('equipe-du-cabinet.md', 11) + " " + E + ".")
aj('L63', "nouvelle puce « Questions ouvertes », à la fin du lot",
   "ils ne se codent pas (décision de Claude, option recommandée, 19/12/2026) (relevé des marques du 19/12/2026, `etudes/releve-des-marques-attend-l-ecran.md`).",
   "ils ne se codent pas (décision de Claude, option recommandée, 19/12/2026) (relevé des marques du 19/12/2026, `etudes/releve-des-marques-attend-l-ecran.md`).\n" + QO + Q("QW15-11 (feuille maîtresse d'un cycle de révision)", "`equipe-du-cabinet.md`"))

# L69
aj('L69', "« Écrans », fin de la puce",
   "; le portefeuille de production complète 209.",
   "; le portefeuille de production complète 209 ; « Mon temps » avec une saisie corrigée, une retirée et une reprise dans une facture d'honoraires émise : chacun corrige ou retire ses seules saisies, en ajout seul, la correction gardant l'ancienne valeur et le retrait marquant la saisie « Retirée le JJ/MM/AAAA » sans l'effacer, le total ne la comptant plus ; un temps repris dans une facture d'honoraires émise ne se corrige ni ne se retire ; chaque geste avec son jeton et au journal d'audit du cabinet (`images-module-17/` N17.4-mon-temps-corrigee-retiree-facturee ; "
   + D('equipe-du-cabinet.md', 12)[1:-1] + ") " + E + " ; tests : la saisie d'un autre membre jamais corrigée ni retirée ; navigateur : chaque geste de N17.4-mon-temps-corrigee-retiree-facturee.")
aj('L69', "nouvelle puce « Questions ouvertes », à la fin du lot",
   "« Attend le choix de l'éditeur : signature électronique eIDAS des lettres de mission (S116) ».",
   "« Attend le choix de l'éditeur : signature électronique eIDAS des lettres de mission (S116) ».\n" + QO + Q("QW15-12 (correction et retrait d'une saisie de temps)", "`equipe-du-cabinet.md`"))

# L78
aj('L78', "« Écrans », fin de la puce",
   "l'import et la fenêtre de cession complétée attendent leur image.",
   f"l'import et la fenêtre de cession complétée attendent leur image. L'aperçu du PDF de l'état du stock à une date est dessiné (`images-module-1d/` images-module-05-E5.12-pdf-etat-du-stock) {E}.")
aj('L78', "« Tests », dernière sous-puce",
   "et chaque geste de chaque écran en navigateur.",
   "et chaque geste de chaque écran en navigateur ;\n"
   "  - état du stock à une date : chaque produit suivi en stock de l'établissement, sa référence, son nom, sa quantité, son coût moyen, sa valeur HT et la date de sa dernière vente, puis le total de l'établissement ; en PDF et en Excel ; PILIQI propose la fin du dernier exercice ; une date à venir refusée ; un produit d'un autre établissement jamais compté (`achats-et-stock.md`).")

# L79
aj('L79', "« Écrans », fin de la puce",
   "et l'e-mail au propriétaire attendent leur image (N20.1 à N20.6).",
   f"et l'e-mail au propriétaire attendent leur image (N20.1 à N20.6). La carte « Comptes bancaires à vérifier » après « Vérifié après appel », que l'administrateur voit avec son seul groupe « À confirmer », est dessinée (`images-module-20/` N20.4-carte-apres-verifie-administrateur) {E}.")
aj('L79', "« Tests », avant la puce « navigateur »",
   "  - navigateur : chaque geste de N20.1 à N20.6 et des écrans cités ;",
   "  - « Vérifié après appel » : la facture quitte la carte, le geste porte son jeton et s'inscrit au journal d'audit de la société ; un administrateur, qui ne confirme pas le compte, garde le seul groupe « À confirmer » (`tableau-de-bord.md` ; `facture-electronique.md` ; `demandes-repetees.md`) ;\n"
   "  - navigateur : chaque geste de N20.1 à N20.6 et des écrans cités ;")

# L80
aj('L80', "« Écrans », fin de la puce",
   "« Rémunérations » d'un administrateur d'une sélection et l'export de paie du cabinet (R21.1, R21.2) ; chacun attend son image.",
   f"« Rémunérations » d'un administrateur d'une sélection et l'export de paie du cabinet (R21.1, R21.2) ; chacun attend son image. La lettre de prolongation du délai de réponse, en PDF, est dessinée (`images-module-21/` N21.4-pdf-lettre-de-prolongation) {E}.")
aj('L80', "« Tests », avant « navigateur » dans la puce",
   "deux instructions de départ ; navigateur : chaque geste de chaque écran, en clair et en sombre.",
   "deux instructions de départ ; lettre de prolongation : un PDF daté, que la société télécharge et envoie elle-même, qui dit la société, la personne, la date de réception, les droits demandés, l'échéance d'origine, la nouvelle échéance et le motif, avec le renvoi à l'article 12, § 3, du RGPD "
   + D('donnees-personnelles.md', 14) + " ; navigateur : chaque geste de chaque écran, en clair et en sombre.")
aj('L80', "« Questions ouvertes », fin de la puce",
   "S251, S257 (sections en 4.4) : " + FQ,
   "S251, S257 (sections en 4.4) : " + FQ + " " + Q("QW15-14 (lettre de prolongation)", "`donnees-personnelles.md`"))

# L103
aj('L103', "« Écrans », fin de la puce",
   "; E23.7 et R23.2 (versement du prestataire, avec L82).",
   f"; E23.7 et R23.2 (versement du prestataire, avec L82) ; la fenêtre « Affecter un remboursement » de la liste « Remboursements à rapprocher » (`images-module-11/` N11.7-affecter-un-remboursement) {E}.")
aj('L103', "« Tests », avant « navigateur » dans la puce",
   "deux affectations de la même opération en même temps ; navigateur : chaque geste de N10.5, N11.7, N10.7 et N5.10.",
   "deux affectations de la même opération en même temps ; remboursement à rapprocher : une opération de débit se propose contre un remboursement du même montant daté du jour de l'opération ou avant ; son affectation écrit au débit le compte que le remboursement a crédité, `4684` pour un chèque ou un virement, contre le compte de la banque, se lettre avec lui et le sort de la liste, avec son jeton et au journal d'audit de la société "
   + D('comptabilite-cloture-banque-et-tresorerie.md', 7) + " ; la liste dessinée dit 4674 où `comptabilite.md` dit `4684` : le code suit la règle ; navigateur : chaque geste de N10.5, N11.7, N10.7 et N5.10, dont « Affecter » un remboursement.")
aj('L103', "nouvelle puce « Questions ouvertes », avant « Fait »",
   "- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.",
   QO + Q("QW15-7 (affecter un remboursement)", "`comptabilite-cloture-banque-et-tresorerie.md`") + "\n- **Fait** : CI verte ; relecture par le relecteur TVA et caisse.")

# L104
aj('L104', "« Écrans », fin de la puce",
   "; C11.1 (FEC de l'expert-comptable déclaré).",
   f"; C11.1 (FEC de l'expert-comptable déclaré) ; dans N11.9, « Marquer sans objet » avec son motif écrit et la validation des dotations aux amortissements (`images-module-11/` N11.9-sans-objet-avec-motif, N11.9-valider-les-dotations) {E}.")
aj('L104', "« Tests », avant « navigateur » dans la puce",
   "clôture et saisie en même temps ; navigateur : chaque geste de N11.8 à N11.12 et N11.14.",
   "clôture et saisie en même temps ; « Sans objet », avec un motif écrit, seulement sur un travail d'inventaire que PILIQI ne calcule pas (charges et produits constatés d'avance, factures non parvenues ou à établir, dépréciations, provisions), par qui valide les travaux d'inventaire, et repris jusqu'à l'arrêté des comptes ; l'écriture du stock et les dotations proposées refusées « Sans objet » "
   + D('comptabilite-cloture-banque-et-tresorerie.md', 8) + " ; dotations : amortissement linéaire au prorata des jours, sur une année de 360 jours, écriture `6811` contre `28…` au journal `IN`, chaque montant au crédit qui se corrige ; aucune charge constatée d'avance calculée par PILIQI (`comptabilite-cloture-banque-et-tresorerie.md`) ; navigateur : chaque geste de N11.8 à N11.12 et N11.14.")
aj('L104', "« Questions ouvertes », fin de la puce",
   "S067, S068 (sections en 4.4) : " + FQ,
   "S067, S068 (sections en 4.4) : " + FQ + " " + Q("QW15-8 (« Sans objet » d'un travail d'inventaire)", "`comptabilite-cloture-banque-et-tresorerie.md`"))

# L108
aj('L108', "nouvelle puce « Questions ouvertes », avant « Fait »",
   "- **Fait** : CI verte.",
   QO + "T40 de l'étude W15 du 20/12/2026 (`etudes/etude-w15/consignes-w15.md`, « Résumé ») : la page d'aide des titres-restaurant, ouverte par « En savoir plus », n'a ni idées écrites ni image ; a) Claude écrit d'abord ses idées en points numérotés, puis la dessine, dans l'aspect de SP15, une fois acceptées (recommandé) ; b) la dessiner tout de suite d'après les seules règles des titres-restaurant. Le lot ne la crée qu'après le oui de l'éditeur (`ecrans.md` ; `nouveau-piliqi.md`).\n- **Fait** : CI verte.")

# global
aj('tout', "« Écrans nécessaires que la maquette ne montre pas », après la phrase du lot W14",
   "pour L48 et L83 (étude W14 du 20/12/2026, `etudes/etude-w14/classement.json` et `etudes/etude-w14/consignes-w14.md`).",
   "pour L48 et L83 (étude W14 du 20/12/2026, `etudes/etude-w14/classement.json` et `etudes/etude-w14/consignes-w14.md`). Le lot W15 de l'étude a dessiné 30 écrans qui manquaient à L11, L12, L20, L26, L27, L34, L35, L48, L50, L52, L56, L57, L60, L69, L78, L79, L80, L103 et L104 ; la feuille maîtresse d'un cycle de révision (L63) ne se dessine pas tant que l'éditeur n'a pas défini les cycles, et la page d'aide des titres-restaurant (L108) attend ses idées acceptées (étude W15 du 20/12/2026, `etudes/etude-w15/classement.json` et `etudes/etude-w15/consignes-w15.md`).")

out = []
out.append("# Ajouts au plan de construction (étude W15)\n")
out.append("Phrases à mettre, telles quelles, dans `cahier/5-plan-de-construction.md` (branche `claude/sauvegarde-maquette-cahier`, commit c34554af de la maquette), par l'appelant, une fois les lots W15a à W15g dessinés et acceptés. L'étude ne touche pas au plan. Chaque ajout dit son lot (sa zone, du titre `#### Lnn ·` au titre suivant), sa puce et l'endroit exact : le texte « Remplacer » se trouve une seule fois dans la zone, et « par » le remplace.\n")
out.append("Les questions QW15-1 à QW15-15 ont leur option a écrite dans les règles ; elles sont citées « (`<fichier>.md`, QW15-n, décision de Claude, option recommandée, 20/12/2026) ». Les écrans se citent par leur dossier et leur nom, avec « (étude W15 du 20/12/2026) ». `etude-w15/verif/appliquer-plan.py <plan> etude-w15/plan-a-ajouter.md` applique ces ajouts dans cet ordre, et refuse tout ancrage absent ou en double.\n")
out.append(f"{len(A)} ajouts.\n")
out.append("---\n")
for i, (z, t, a, b) in enumerate(A, 1):
    zone = "tout le plan" if z == 'tout' else f"`#### {z} ·`"
    out.append(f"## {i}. {z if z != 'tout' else 'Plan entier'} · {t}\n")
    out.append(f"Zone : {zone}\n")
    out.append("Remplacer :\n")
    out.append("```\n" + a + "\n```\n")
    out.append("par :\n")
    out.append("```\n" + b + "\n```\n")
open(ICI + 'plan-a-ajouter.md', 'w', encoding='utf-8').write('\n'.join(out))
print(len(A), 'ajouts')
