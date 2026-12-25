---
paths:
  - "app/Mail/**"
  - "app/Notifications/**"
  - "app/Integrations/Courriel/**"
  - "**/*Export*"
  - "**/*Export*/**"
  - "app/Domain/Tenancy/**/JournalAudit*"
  - "app/Domain/Tenancy/**/TeteJournalAudit*"
  - "app/Domain/Tenancy/**/TraceAudit*"
  - "**/*{Mail,Email,Notification,Relance,Audit,Telechargement}*"
  - "**/*{Mail,Email,Notification,Relance,Audit,Telechargement}*/**"
  - "database/migrations/*_create_journal_audit_table.php"
  - "database/migrations/*_create_tetes_journal_audit_table.php"
  - "database/migrations/*_create_traces_audit_table.php"
  - "tests/Feature/Courriels/**"
---

# E-mails, journal d’audit, exports, téléchargements

Fichier commun des e-mails, du journal d’audit, des exports et des téléchargements ; les fichiers reçus et la place des documents sont dans commun/fichiers-recus-et-place. Il tient les tables de tous du journal d’audit (ORG54), nées en L05 : journal_audit, tetes_journal_audit et traces_audit ; chaque partie y inscrit ses gestes par les actions de ce fichier ; la page « Journal d’audit » qui les montre est societe/journal-d-audit. Sans bouton.

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |

## Tâches

- `journal_audit` : chaque geste de chaque partie qui s’inscrit au journal d’audit, dans sa transaction (`EAF38`, `EAF39`) ; l’entrée « Connexion » par une tâche en file (`EAF43`).
- `tetes_journal_audit` : la ligne de tête de la chaîne, verrouillée puis changée avec chaque entrée (`TAB165`).
- `traces_audit` : écrite avec l’entrée, puis effacée après un an par la tâche des effacements (`EAF52`).

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |

## Tables

- `journal_audit` : une entrée du journal d'audit d'une société ou d'un cabinet, chaînée par établissement ou par société et par catégorie.
- `tetes_journal_audit` : la dernière entrée de chaque chaîne du journal d'audit, ligne que verrouille le geste qui en ajoute une.
- `traces_audit` : l'adresse IP et le navigateur d'une entrée du journal d'audit, rangés à part de son contenu signé.

## Lot

- L05

## Fichiers communs

- `commun/isolation`, `commun/developpement-et-securite`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/organisation`, `commun/demandes-repetees`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`

## Règles

### E-mails, journal d'audit, téléchargements, fichiers reçus

- [EAF14] E-mails : au plus 60 e-mails par heure et par compte et 200 par heure et par établissement, une relance par jour et par facture (décision de Claude, option recommandée).
  - [EAF15] Comptent dans les plafonds les e-mails qu'un compte fait partir vers un client ou un tiers : documents, relances, rappels, copies cachées ; les e-mails de PILIQI aux comptes ne comptent jamais (décision de Claude, option recommandée).
  - [EAF16] Au plafond, l'envoi est refusé sans rien envoyer : « Plafond de 60 e-mails par heure atteint : le prochain part à partir de HH:MM. », « Plafond de 200 e-mails par heure pour l'établissement atteint : le prochain part à partir de HH:MM. » ou, depuis l'espace de la société, « Plafond de 200 e-mails par heure pour la société atteint : le prochain part à partir de HH:MM. » ; une relance automatique, ou le reçu que PILIQI envoie de lui-même au nom de l'établissement après un paiement en ligne (voir « Intégrations et paiement en ligne »), qui l'atteindrait part l'heure suivante (décision de Claude, option recommandée) (reçu du paiement en ligne : décision de Claude).
  - [EAF17] Un e-mail fait depuis l'espace de la société compte dans le plafond du compte et dans un plafond de 200 par heure pour la société (décision de Claude, option recommandée).
  - [EAF22] Un envoi d'e-mail raté repart aussitôt, puis 30 secondes et 2 minutes plus tard ; sa cause se dit en clair et l'expéditeur est prévenu.
  - [EAF23] Le PDF d'une facture d'un établissement de Saint-Martin envoyé par e-mail porte « Copie » : l'original est la facture papier (voir « Documents de vente »).
  - [EAF24] Un ticket ne part par e-mail qu'à la demande du client, à l'adresse qu'il donne ; pour le client comptoir, cette adresse ne sert qu'à cet envoi : elle se garde avec l'envoi, comme preuve, jamais sur une fiche ni pour aucune autre communication (code de l'environnement, L. 541-15-10 ; voir « Caisse et clôtures », « Remise du ticket ») (décision de Claude).
  - [EAF25] Envoi d'une facture ou d'un avoir au client : son accord est tacite (CGI, art. 289, VI ; BOI-TVA-DECLA-30-20-30-10, § 190) ; le premier e-mail d'une facture à un client dit « Vous recevez vos factures par e-mail. Si vous préférez les recevoir sur papier, dites-le à [établissement]. » ; la case « Préfère recevoir ses factures sur papier » de sa fiche (voir « Clients, produits, fournisseurs ») retire cet accord : cochée, « Envoyer par e-mail » d'une facture ou d'un avoir est refusé (« Ce client a demandé ses factures sur papier. Imprimez-la et remettez-la-lui. ») et la relance part sans PDF ; un devis et un reçu partent toujours (décision de Claude).
  - [EAF26] Chaque envoi d'un document garde le destinataire, l'objet, le message, l'instant, le membre (l'établissement pour le reçu que PILIQI envoie de lui-même après un paiement en ligne), le PDF joint, gardé dix ans comme le document, et son empreinte SHA-256, l'identifiant du message chez le fournisseur d'e-mails et l'état de remise : « Envoyé », « Remis au serveur du destinataire », « Refusé : adresse inconnue » ou « En échec » avec sa cause (CGI, art. 289, V et VII) (décision de Claude).
  - [EAF27] Aucun pixel, aucun lien de pistage, aucune mesure d'ouverture : l'état d'un envoi ne vient que des avis du fournisseur d'e-mails (décision de Claude).
  - [EAF29] « M'envoyer une copie », case de chaque fenêtre « Envoyer par e-mail », met en copie cachée l'adresse e-mail du compte du membre qui envoie, jamais le cabinet ni une autre adresse ; la copie compte dans les plafonds.
  - [EAF30] Aucun envoi groupé : chaque document s'envoie de sa fiche.
  - [EAF31] Un envoi par e-mail ne remplace jamais la transmission par la plateforme agréée quand elle est due (voir « Facture électronique (SUPER PDP) ») (décision de Claude).
  - [EAF32] Les e-mails du cabinet suivent les mêmes plafonds : au plus 60 e-mails par heure et par compte du cabinet, 200 par heure et par cabinet, une relance par jour et par question.
    - [EAF33] L'e-mail d'un échange entre le comptable et la société ne porte ni son texte ni ses pièces ; sa relance part à la main, une par jour et par échange au plus, jamais d'elle-même ; pour l'un et l'autre comptable, c'est un avis de PILIQI aux comptes de la société (voir « Échanges entre le comptable et la société ») (décision de Claude, option recommandée).
  - [EAF34] L'adresse de collecte d'un dossier et la réception des e-mails viennent dans un lot à part, leur service soumis à l'éditeur (« Outillage »).
  - [EAF35] Les e-mails se vérifient aussi sur une vraie boîte de test (Mailtrap), qui prouve qu'ils partent vraiment, sans aucun identifiant dans le dépôt, les notes ni la conversation.
  - [EAF36] Ces envois réels se font de temps en temps, pas à chaque fois, pour ne pas perdre de temps.
- [EAF38] Journal d'audit : les opérations importantes (factures, paiements, autorisations, liens avec un cabinet, procédures, réglages de la société et paramètres des établissements, leurs activités comprises) s'inscrivent au journal d'audit de la société.
  - [EAF39] Il est en ajout seul, chaîné par établissement et par société et protégé contre toute modification, consultable par le propriétaire seul.
    - [EAF40] La page « Journal d'audit » charge les entrées de la période choisie, « Ce mois-ci » au départ, un mois, une année ou deux dates : filtrer, chercher, trier, compter et déplier une entrée n'appellent pas le serveur, et une autre période ouvre une nouvelle page, sans rien enregistrer (voir « Écrans ») ; « Exporter » sort en CSV ou en XLSX les seules entrées de la période et des filtres affichés, dans un fichier préparé en file, désigné par son uuid, que seul le propriétaire télécharge, son droit relu au téléchargement, effacé au septième jour (voir « Exports ») (décision de Claude).
  - [EAF41] Le journal d'audit inscrit aussi les écritures comptables, le livre de police, les consultations des données des salariés et des foyers fiscaux, et la valeur avant et après d'un paramètre.
    - [EAF42] Les consultations du livre de police ont leur propre journal, gardé un an ; la présentation du livre s'inscrit aux deux (voir « Livre de police et objets d'occasion ») (décision de Claude).
  - [EAF43] Chaque connexion d'un compte, réussie ou non, s'inscrit aussi au journal d'audit de sa société, entrée « Connexion » (instant, compte, appareil, réussie ou non, comme le journal des connexions que montre « Vos appareils et connexions », voir « Connexion et sécurité des comptes »), dans une catégorie à part, son adresse IP et son navigateur rangés à part ; un identifiant inconnu ne s'inscrit dans aucune société, et la page de connexion n'écrit que dans la société du compte (décision de Claude).
  - [EAF44] Le journal d'audit du cabinet entier se consulte par le propriétaire du cabinet. Chaque événement de liaison (invitation, acceptation, changement de partage, fin) s'inscrit au journal du cabinet et, dès qu'elle existe, à celui de la société, l'acceptation d'une invitation y reprenant son envoi (décision de Claude, option recommandée).
  - [EAF45] Les échanges de chaque interface extérieure (date, contenu envoyé, réponse) vont dans un journal à part, et une interface se rejoue sans doublon en cas d'échec.
    - [EAF46] Une notification de Stripe s'y garde réduite (type, références, montant, état, dates), jamais son corps, qui peut nommer le payeur ou montrer une partie de sa carte ; l'échange du code de connexion de Stripe ne s'y garde que réduit (date, compte visé, identifiant Stripe obtenu, résultat), jamais sa réponse ni ses jetons ; une notification d'un compte inconnu ne s'y garde pas (voir « Intégrations et paiement en ligne ») ; une notification `application_fee.*` du compte de la plateforme s'y garde de même, réduite, dans le journal de la société de la commission qu'elle vise, trouvée par la fonction de « Commission du paiement en ligne », « Naissance », et, sans commission trouvée, ne s'y garde pas, le rapprochement de la nuit reprenant ce paiement (décision de Claude, option recommandée).
    - [EAF47] Une notification du prestataire d'encaissement de l'éditeur s'y garde de même, réduite, dans le journal de la société qu'elle concerne, et le dépôt d'une facture de PILIQI sur la plateforme de l'éditeur aussi (voir « Abonnements ») (décision de Claude).
  - [EAF48] S'inscrivent aussi au journal d'audit de la société la connexion à la plateforme agréée, l'accord formel reçu et sa reprise, la déconnexion, la taille de l'entreprise et la date où elle anticipe l'émission, chaque attribution, refus et contestation d'une facture reçue, chaque retransmission et chaque rectification d'une période d'e-reporting ; les fichiers, rapports de validation, statuts et accusés de la plateforme se gardent dix ans, comme leur document, même après la déconnexion (décision de Claude).
  - [EAF49] S'inscrivent aussi au journal d'audit de la société chaque geste de l'abonnement (moyen de paiement ajouté, changé ou retiré, facture due réglée, fonctions, options, nombre de factures ou paiement changés, avec l'avant et l'après, retrait à venir annulé, résiliation, résiliation à venir annulée, réactivation), la suspension pour impayé et sa levée, et, pour la commission de chaque paiement en ligne, son acceptation à la connexion du compte Stripe, chaque facture des commissions émise et chaque avoir d'une commission remboursée chez Stripe (voir « Abonnements » et « Commission du paiement en ligne ») (décision de Claude, option recommandée).
  - [EAF50] S'inscrivent aussi au journal d'audit de la société chaque acte de l'éditeur sur elle, auteur « L'éditeur », avec sa nature, sa date, la catégorie de son motif et ce qui change, sans le nom de l'opérateur, la justification entière ni la pièce, et chaque ouverture de l'éditeur, son début, sa fin et le nombre de pages lues, leur liste se lisant dans « Assistance de PILIQI » (voir « Administration de l'éditeur ») (décision de Claude).
  - [EAF51] Chaque catégorie se conserve selon l'obligation légale qui la concerne, sans donnée personnelle inutile.
  - [EAF52] L'adresse IP et le navigateur, du journal d'audit comme du journal des événements de la caisse, sont rangés à part, jamais dans un contenu signé, et effacés après 1 an (décision de Claude) ; les lignes de connexion (journal des connexions de chaque compte, entrées « Connexion » du journal d'audit) se vident aussi après 1 an, gardant leur rang et leurs empreintes, les autres entrées du journal d'audit gardant leur durée (décision de Claude, option recommandée).
  - [EAF53] L'adresse IP des actions sensibles du cabinet (validation, clôture, télétransmission, export du FEC, changement de droits, liaison) se note de même à part, sans autre donnée, et s'efface au bout d'un an.
- [EAF77] Exports : les éditions et les listes s'exportent en CSV et en XLSX, avec le même outil que l'état des charges.
  - [EAF78] Tout CSV et tout tableur fait précéder d'une apostrophe un texte qui commence comme une formule (la cellule `=SOMME(A1:A9)` s'écrit `'=SOMME(A1:A9)`).
  - [EAF79] Chaque export s'inscrit au journal d'audit de la société dont il sort les données, au nom du compte qui l'a fait (pour un cabinet, au journal d'audit du client, au nom du compte du cabinet).
    - [EAF80] L'export d'un journal de « Ventes et achats » se construit à la demande, par une requête filtrée par le lien ou la déclaration, la case et les établissements que le lien ou la déclaration ouvre, lue par lots, et ne se garde jamais : son entrée au journal d'audit dit le lien ou la déclaration, l'auteur, le journal, les établissements, le mois ou l'exercice, le format et le nombre de lignes, jamais le contenu ; le filtre « Exports de mon expert-comptable » la retrouve (décision de Claude, option recommandée).

### Comptes et équipe

- Comptes et équipe (CEQ16) :
  - [CEQ94] Un e-mail demandé par une personne ne part que si, au moment de l'envoi, elle a encore accès à l'établissement et le droit d'envoyer ; sinon il ne part pas et le propriétaire en est prévenu.
