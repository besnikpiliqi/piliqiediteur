---
paths:
  - "app/Domain/Cabinets/**"
  - "app/Domain/Tenancy/**"
  - "app/Filament/Cabinet/**"
  - "tests/Feature/Cabinets/**"
  - "tests/Feature/Tenancy/**"
  - "**/*{Cabinet,ExpertComptable,Dossier,Lien,Rattachement,Invitation,Scope,Isolation,Portee}*"
  - "**/*{Cabinet,ExpertComptable,Dossier,Lien,Rattachement,Invitation,Scope,Isolation,Portee}*/**"
---
# Isolation : lectures permises aux cabinets et entre cabinets et sociétés

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Ce fichier est la partie « cabinets et liens » des lectures permises hors portée de « Isolation des sociétés et des établissements, lectures permises hors portée », mise à part le 13/12/2026 pour la taille ; ses lectures sont de ces seules lectures permises, et les deux se lisent ensemble.

## Décisions de l'éditeur

- Lectures permises hors de l'établissement ou de la société courants (suite de « Isolation des sociétés et des établissements, lectures permises hors portée »), pour les cabinets et les liens :
  - Espace d'un cabinet d'expertise comptable vérifié et actif, pour son propriétaire et, pour chaque client lié, les membres de l'équipe de son dossier, selon leurs rôles :
    - la liste de ses clients liés (dénomination, SIREN, ville du siège, date du lien) et de leurs établissements (nom, code, ville, statut) ;
    - l'identité légale, le type d'activité et les réglages fiscaux communs de chacun, et les autorisations qu'il accorde au cabinet, dont les dates et la tenue de chaque exercice qu'il lui confie ;
    - pour préparer la CA3 d'un client lié, pour les membres de l'équipe du dossier qui la préparent, l'état de suspension ou de résiliation de la société, le seul fait qu'elle a noté une CA3 pour une période, et chaque remboursement demandé par une CA3 de la société, télétransmise par le cabinet ou notée, avec la décision notée sur lui (période et montant de la demande, date de la décision, instant de sa note, parts et période de son report), lus dans la société par le lien actif ;
    - au tableau de bord du cabinet, pour le propriétaire et les membres dont le rôle lit les pièces, de chacun des établissements que le client lui ouvre avec « Factures : voir toutes celles de l'établissement », le nombre, le restant dû et le retard des factures à encaisser, sans aucun nom de client ni numéro de document ;
    - dans « Ventes et achats » du dossier d'un client lié, pour le propriétaire et les membres de l'équipe dont le rôle lit les pièces (signataire, chef de mission, collaborateur comptable, assistant, consultation), les pièces des établissements que le lien ouvre, sous chaque case accordée : factures et tickets, paiements, avoirs, clôtures de caisse, factures d'achat (rachats du livre de police compris, avec leur bon signé) et avoirs fournisseur, avec le PDF émis ou le fichier reçu du fournisseur, et, sans case, le stock de chacun de ces établissements (quantités et valeur à toute date) et les chiffres du client par mois et par année (ventes, achats, charges, TVA, stock) (décision du 09/12/2026) ; filtrées dans la requête comme dans la politique par le lien actif, la case et les établissements ouverts (tous, ou la sélection du lien), limitées aux champs de la pièce, un nom de client ou de fournisseur seulement tel qu'il est écrit sur elle ; jamais une fiche, un devis, le registre ni le journal des événements de la caisse, le livre de police, le registre des objets ni la pièce d'identité d'un vendeur ;
    - selon les partages que le client accorde au lien : sa banque en lecture seule, ses justificatifs déposés et ses factures électroniques reçues, pour les rôles comptables du dossier ; ses données de paie, pour le gestionnaire de paie et le signataire ; son juridique, pour le juriste et le signataire ; le propriétaire les lit, hors les données personnelles des salariés ;
    - dans le dossier d'un client lié, sa comptabilité tenue dans PILIQI, que les rôles du dossier lisent et tiennent aux conditions de « Comptabilité de la société », filtrée par le lien actif, chaque écriture d'un compte du cabinet visant le lien par (societe_id, lien_id) et son auteur par (cabinet_id, user_id) (décision de l'éditeur du 12/12/2026) ;
    - dans un établissement du cabinet, pour créer la fiche client d'un client lié depuis la lettre de mission de son dossier, ou la reprendre (décision de Claude, option recommandée, 13/12/2026), son identité légale (dénomination, SIREN, n° de TVA, adresse du siège), copiée dans la fiche au moment du geste, pour le propriétaire et le membre de l'équipe de ce dossier qui le fait.
  - Pour le propriétaire d'un cabinet :
    - les demandes de lien que des sociétés lui adressent (dénomination, SIREN, ville du siège) ;
    - le seul SIREN de chaque demande qu'il a envoyée ;
    - même quand son cabinet n'est plus vérifié, la liste de ses liens actifs (dénomination, SIREN, date du lien), pour y mettre fin.
  - Pour le propriétaire d'une société :
    - la recherche des cabinets vérifiés (dénomination, SIREN, code postal et ville du siège, vingt au plus) ;
    - du cabinet qui demande le lien, son identité, son état de vérification et son n° d'inscription à l'Ordre ;
    - quand il déclare son expert-comptable ou ajoute une personne à sa déclaration, la même recherche par le SIREN déclaré, qui refuse de déclarer un cabinet vérifié et invite à le désigner, sans jamais révéler qu'un cabinet de ce SIREN est inscrit sans être vérifié.
  - « Mon cabinet » d'une société liée, tant que le lien est actif, pour son propriétaire et, en lecture, l'administrateur de tous les établissements (voir « Comptes et équipe »), lu par le lien et limité aux colonnes nommées :
    - du cabinet lié, son identité, son état de vérification et son n° d'inscription à l'Ordre ; de l'équipe du dossier de la société, le nom et le rôle de chaque membre, avec la qualité vérifiée, le n° d'inscription et le conseil régional du signataire ; jamais une qualité déclarée et non vérifiée, un autre dossier ni le reste de l'équipe du cabinet ;
    - la production que le cabinet tient sur ce seul dossier (vue miroir) : exercices, écritures (brouillards marqués « en cours »), banque et lettrage, déclarations en préparation et leur accord, révision, clôture, temps passé, livrables en cours, questions et demandes de documents ; jamais la vigilance anti-blanchiment, la rentabilité, les notes internes ni l'organisation du cabinet ;
    - les données de paie et le foyer fiscal du dirigeant, pour les seuls comptes que désigne « Comptes et équipe » ;
    - les fils de messages du dossier, selon les droits sur « Mon cabinet ».
  - Liens entre cabinets et sociétés :
    - quand un cabinet devient vérifié et actif, et chaque heure pour rattraper un rattachement manqué, les déclarations encore en attente de son SIREN dans les autres sociétés (l'identifiant de chacune et de sa société) et les demandes en cours entre chacune de ces sociétés et ce cabinet, pour rattacher chaque déclaration depuis le contexte de sa société et créer ou relier, sans équipe, le dossier de ce SIREN dans le cabinet, sans que le cabinet apprenne rien d'une société avant que son lien soit actif ni qu'une société apprenne qu'une autre a déclaré le même SIREN ;
    - pour inscrire l'événement 130 au journal des événements de chaque établissement d'un client dont les pièces s'ouvrent ou se retirent à un lien ou à une déclaration, y compris quand le geste vient du cabinet (acceptation d'une demande, fin du lien, révocation) : le lien et les identifiants des établissements qu'il ouvre, écrit depuis le contexte de la société cliente ;
    - pour adresser la demande de rattachement d'un cabinet qui invite un SIREN déjà inscrit, la société qui le tient et son type d'activité, jamais montrés, hors le refus d'inviter le SIREN d'une société inscrite comme cabinet, qui n'apprend au cabinet qui invite que ce fait ;
    - pour les rendre caduques, les invitations ouvertes d'autres cabinets pour un SIREN désormais inscrit (identifiant et cabinet seulement) ;
    - au rattachement d'une déclaration à son cabinet, d'elle-même ou par le propriétaire de la société qui désigne ce cabinet ou accepte sa demande, le travail que l'expert-comptable déclaré a fait dans l'espace de la société (comptabilité générale de chaque exercice, charges, déclarations de TVA), lu depuis le contexte de la société et copié dans le dossier de ce client, sans aucune autre lecture de la société ;
    - à l'accusé de la DGFiP d'une CA3 que le cabinet lié a télétransmise pour un client, la transmission, sa déclaration et ses cases (période, ligne 26, ligne 27, TVA nette due, acomptes imputés, date de dépôt, accusé), lues dans le cabinet, filtrées par lui et par la transmission, et copiées dans la société cliente du lien, depuis son contexte, par une tâche de PILIQI, jamais par un geste du cabinet ;
    - à l'enregistrement d'un réglage fiscal commun d'un client lié, ce réglage et le nom de son auteur, écrits par une tâche de PILIQI dans le fil et l'« À faire » de son dossier, depuis le contexte du cabinet, par le lien actif (décision de Claude, option recommandée, 13/12/2026) ;
    - à la fin d'un lien décidée du côté du client, le dossier du cabinet qu'il relie (identifiant seulement), marqué « lien terminé » depuis le contexte du cabinet ;
    - à la révocation d'un cabinet par l'éditeur ou au constat de sa radiation de l'Ordre, ses liens actifs et, à sa révocation, ses demandes de lien en cours (identifiant, client, état, origine), pour y mettre fin.
