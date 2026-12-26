---
paths:
  - "app/Domain/Rgpd/**/ReponseDemande*"
  - "app/Domain/Rgpd/**/ExportPersonne*"
  - "app/Domain/Rgpd/**/Limitation*"
  - "app/Domain/Rgpd/**/RegistreDesTraitements*"
  - "app/Domain/Rgpd/**/AvisDeViolation*"
  - "app/Domain/Rgpd/**/ApresVotreDepart*"
  - "app/Filament/Societe/**/DonneesPersonnelles*"
  - "app/Filament/Societe/**/ApresVotreDepart*"
  - "tests/**/DonneesPersonnelles*"
  - "tests/**/ApresVotreDepart*"
  - "database/migrations/*_create_demandes_personnes_table.php"
  - "database/migrations/*_create_exports_personnes_table.php"
  - "database/migrations/*_create_violations_signalees_table.php"
---

# Données personnelles

Demandes des personnes et leur réponse, export d'une personne, limitation, registres, avis de violation, effacement au bout des dix ans et départ de la société.

## Boutons qui l’ouvrent

- « Données personnelles » (entrée de menu) : Propriétaire et administrateur de tous les établissements
- « Données personnelles (panneau de l’établissement) » (entrée de menu) : Responsable de l’établissement, pour noter une demande
- « Données personnelles (menu de l’espace du cabinet) » (entrée de menu) : Propriétaire du cabinet, pour les données du cabinet
- « Après votre départ » (entrée de menu) : Propriétaire d’une société résiliée, jusqu’à son effacement

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Enregistrer mon choix | C21b.4, E24.10, N21.8, N21.9 | Enregistre le choix « Effacer maintenant » ou « Garder jusqu’aux délais légaux », avec la double authentification et le nom de la société retapé. | `societes` | DPE49 |
| Noter la demande | N21.1, N21.2 | Note la demande de la personne, ses droits, sa date de réception et son canal. | `demandes_personnes` | DPE18, DPE21 |
| Limiter | N21.3, N21.4 | Met la fiche de la personne en « Utilisation limitée », avec son motif. | `clients` | DPE32, CAT34 |
| Préparer la réponse | N21.3, N21.4 | Fait le PDF de la réponse et note la demande « Faite », « Faite en partie » ou « Refusée », avec son motif. | `demandes_personnes` | DPE22, DPE24 |
| Anonymiser les fiches cochées | N21.3 | Confirmé, anonymise les fiches cochées ; une fiche refusée laisse la demande « Faite en partie » avec son motif. | `clients`, `demandes_personnes` | DPE30, DPE31, CAT33, CAT34 |
| Préparer le ZIP | N21.3 | Lance la préparation de l’export de la personne, pour les fiches et les établissements choisis. | `exports_personnes` | DPE28, DPE59 |
| Préparer de nouveau | N21.3 | Prépare de nouveau un export en échec ou effacé. | `exports_personnes` | DPE28, DPE59 |
| Envoyer au cabinet | N21.3 | Envoie au cabinet lié ou à l’expert-comptable déclaré le message qui le prévient. | `fils_messages`, `messages` | DPE24, ECH16 |
| Prolonger | N21.3 | La fenêtre confirmée prolonge l’échéance de deux mois au plus, avec son motif. | `demandes_personnes` | DPE21 |
| Effacer l’exercice 2016 | N21.6 | Confirmé, donne l’accord : la fonction des effacements vide les données et les fichiers de l’exercice dont le terme est passé, sans supprimer de ligne. | `factures`, `lignes_facture`, `avoirs`, `factures_achat`, `charges`, `pieces_de_charge`, `pieces_fournisseur`, `ecritures`, `lignes_ecriture`, `enregistrements_fiscaux`, `fils_messages`, `messages`, `lectures_fils`, `demandes_documents`, `questions_dossier`, `questions_pieces`, `pieces_deposees`, `documents_remis`, `variables_paie`, `place_documents`, `exercices` | DPE48, PLD21 |
| Marquer comme lu | N21.7 | Marque lue l’étape de l’avis, avec son lecteur et l’instant. | `violations_signalees` | DPE41 |
| Effacer maintenant | N21.8 | Par le propriétaire, avec la double authentification et le nom de la société retapé, enregistre l’instruction d’effacer, que la fonction des effacements applique. | `societes` | DPE49, DPE50 |

### Sans effet

- Télécharger l’export complet
- Télécharger le PDF
- Régler maintenant
- Télécharger l’attestation
- Noter une demande
- Télécharger le contrat (PDF)
- Télécharger le registre (PDF)
- Préparer l’export
- Anonymiser
- Prolonger de deux mois
- Prévenir mon cabinet
- Préparer la lettre de prolongation
- Télécharger le ZIP
- Effacer
- Prévenir mon expert-comptable

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| C21b.3 | `images-module-22/C21b.3-donnees-personnelles-du-cabinet-conservation` | Données personnelles ; Combien de temps PILIQI garde chaque donnée de votre cabinet ; Vigilance anti-blanchiment : fin de relation |
| C21b.4 | `images-module-22/C21b.4-pdf-attestation-de-depart-garder-jusqu-aux-delais-legaux` | Après votre départ ; Export complet |
| E24.10 | `images-module-1d/images-module-24-E24.10-apres-votre-depart-factures-de-piliqi` | Après votre départ ; Export complet ; Factures de PILIQI |
| EM11 | `images-module-2b/EM11-violation-de-donnees` | Information sur une violation de vos données |
| EM21.1 | `images-module-21/EM21.1-email-demande-qui-echoit` |  |
| EM21.2 | `images-module-21/EM21.2-email-violation-de-donnees` |  |
| EM21.3 | `images-module-21/EM21.3-email-demande-transmise-par-piliqi`, `images-module-21/EM21.3-email-nouveau-sous-traitant` |  |
| EM21.4 | `images-module-21/EM21.4-email-attestation-de-depart` |  |
| N21.1 | `images-module-21/N21.1-contrat-de-sous-traitance`, `images-module-21/N21.1-donnees-personnelles-aucune-demande`, `images-module-21/N21.1-donnees-personnelles-cabinet`, `images-module-1d/images-module-21-N21.1-donnees-personnelles-compte-sans-acces`, `images-module-21/N21.1-donnees-personnelles-demandes`, `images-module-21/N21.1-donnees-personnelles-demandes-ouvertes`, `images-module-21/N21.1-donnees-personnelles-demandes-refusees`, `images-module-21/N21.1-donnees-personnelles-responsable-de-l-etablissement`, `images-module-21/N21.1-donnees-personnelles-societe-en-lecture-seule`, `images-module-21/N21.1-fenetre-noter-demande-espace-cabinet`, `images-module-21/N21.1-fenetre-noter-demande-espace-cabinet-apres`, `images-module-21/N21.1-registre-des-traitements`, `images-module-21/N21.1-sous-traitants-de-piliqi`, `images-module-21/N21.1-sous-traitants-de-piliqi-nouveau-sous-traitant-annonce`, `images-module-1c/images-module-21-N21.1-donnees-personnelles-compte-sans-acces` | Données personnelles ; Contrat de sous-traitance ; Registre des traitements faits dans PILIQI |
| N21.2 | `images-module-21/N21.2-noter-une-demande-aucune-nature`, `images-module-21/N21.2-noter-une-demande-reception-a-venir`, `images-module-21/N21.2-noter-une-demande-reception-le-31-janvier-2028`, `images-module-21/N21.2-noter-une-demande-remplie`, `images-module-21/N21.2-noter-une-demande-transmise-par-piliqi`, `images-module-21/N21.2-noter-une-demande-vide` | Données personnelles |
| N21.3 | `images-module-21/N21.3-anonymiser-refus-facture-due`, `images-module-21/N21.3-demande-echeance-passee`, `images-module-21/N21.3-demande-faite`, `images-module-21/N21.3-demande-faite-en-partie`, `images-module-21/N21.3-demande-introuvable`, `images-module-26c/N21.3-demande-introuvable`, `images-module-21/N21.3-demande-ouverte`, `images-module-21/N21.3-demande-prolongee`, `images-module-21/N21.3-demande-refusee`, `images-module-21/N21.3-donnees-personnelles-atelier-morel-vu-j-morel`, `images-module-21/N21.3-donnees-personnelles-atelier-morel-vu-n-bernard`, `images-module-21/N21.3-export-en-preparation`, `images-module-21/N21.3-export-expire`, `images-module-21/N21.3-export-pret`, `images-module-1d/images-module-21-N21.3-fenetre-limiter`, `images-module-21/N21.3-preparer-l-export`, `images-module-21/N21.3-prevenir-mon-cabinet`, `images-module-21/N21.3-prolonger-de-deux-mois`, `images-module-21/N21.3-prolonger-refuse-apres-l-echeance` | Camille Roux ; La demande ; Rechercher la personne ; Ce que vous faites ; Historique ; Mathieu Lambert ; Nadia Benhamou ; Élodie Marchand |
| N21.4 | `images-module-21/N21.4-pdf-lettre-de-prolongation`, `images-module-21/N21.4-pdf-reponse-a-votre-demande-acces-avec-export`, `images-module-21/N21.4-pdf-reponse-a-votre-demande-faite-en-partie` | Julien Faure ; La demande ; Prolongation ; Rechercher la personne ; Ce que vous faites ; Historique ; Camille Roux ; Élodie Marchand |
| N21.5 | `images-module-21/N21.5-pdf-registre-des-traitements` | Données personnelles ; Registre des traitements faits dans PILIQI |
| N21.6 | `images-module-21/N21.6-conservation`, `images-module-21/N21.6-conservation-aucun-exercice`, `images-module-21/N21.6-effacer-un-exercice`, `images-module-21/N21.6-effacer-un-exercice-annee-fausse`, `images-module-21/N21.6-effacer-un-exercice-code-faux` | Données personnelles ; Combien de temps PILIQI garde chaque donnée ; Exercices clos depuis dix ans |
| N21.7 | `images-module-21/N21.7-avis-de-violation-lu`, `images-module-21/N21.7-avis-de-violation-non-lu`, `images-module-21/N21.7-violations-signalees-aucune`, `images-module-21/N21.7-violations-signalees-liste` | Données personnelles ; Avis du 02/12/2027 ; Étapes ; Mesures prises et contact ; Lecture ; Violations signalées |
| N21.8 | `images-module-21/N21.8-apres-votre-depart-donnees-activite-effacees-il`, `images-module-21/N21.8-apres-votre-depart-export-en-preparation`, `images-module-21/N21.8-apres-votre-depart-export-pret`, `images-module-21/N21.8-effacer-maintenant` | Après votre départ ; Ce qui reste ; Attestation de départ ; Export complet |
| N21.9 | `images-module-21/N21.9-pdf-attestation-de-depart` | Après votre départ ; Export complet |

## Boutons qui ouvrent

- « Demandes » (C21b.3) : N21.1 · Données personnelles : espace comptable
- « Registre des traitements » (C21b.3)
- « Conservation » (C21b.3)
- « Violations signalées » (C21b.3)
- « Sous-traitants de PILIQI » (C21b.3)
- « Contrat de sous-traitance » (C21b.3)
- « Ouvrir la demande » (EM21.1) : N21.3 · Fiche d’une demande : reçue
- « Lire l’avis » (EM21.2) : N21.7 · Violations signalées : un avis non lu
- « Voir les sous-traitants » (EM21.3) : N21.1 · Données personnelles : nouveau sous-traitant annoncé
- « Toutes » (N21.1)
- « Ouvertes » (N21.1)
- « Faites » (N21.1)
- « Refusées » (N21.1)
- « Aperçu » (N21.1) : N21.5 · PDF « Registre des traitements faits dans PILIQI »
- « Retour aux demandes » (N21.3) : N21.1 · Données personnelles : les demandes
- « Rechercher » (N21.3) : N21.3 · Anonymiser : refus pour facture due
- « Voir la réponse » (N21.3) : N21.4 · PDF « Réponse à votre demande » : accès avec l’export joint

## Mène à

- `site-public/politique-de-confidentialite` : « Politique de confidentialité »
- `site-public/sous-traitance` : « Lire la page publique », « Voir la liste publique »

## Tables

- `demandes_personnes` : la demande d'une personne sur ses données, son échéance et sa réponse.
- `exports_personnes` : l'export des données d'une personne, pour sa demande, ou des pièces de paie d'un salarié nommé, préparé en arrière-plan.
- `violations_signalees` : une étape de l'avis d'une violation de données donné à la société, écrite par la fonction de la base des procédures de l'éditeur.

## Lot

- L80, L05

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/isolation-cabinets`, `commun/a-faire`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/ce-que-voit-un-cabinet`

## Règles

### Données personnelles

- [DPE16] Demandes des personnes (décision de Claude, option recommandée) :
  - [DPE17] La société répond des données de son activité ; PILIQI l'aide, sans jamais répondre à sa place ni écrire à la personne.
  - [DPE18] Une demande (accès, rectification, effacement, limitation, opposition, portabilité) se note dans « Données personnelles » de l'espace de la société, par le propriétaire ou l'administrateur de tous les établissements, ou depuis la fiche d'un client, par « Noter une demande », par le propriétaire ou un responsable de l'établissement : personne, natures, date de réception, canal ; une personne qui n'est pas cliente se note depuis la page.
  - [DPE19] La demande est de la société et se désigne par son uuid ; un uuid inconnu ou d'ailleurs répond « Page introuvable. », la même page que partout (« Écrans », pages de refus) (décision de Claude).
  - [DPE20] « Données personnelles » de l'espace de la société s'ouvre au propriétaire et à l'administrateur de tous les établissements ; celle de l'espace d'un cabinet, à son propriétaire, pour les données du cabinet ; dans un établissement, le responsable ne voit que les demandes notées depuis une fiche de son établissement ; aucun autre compte, ni le cabinet lié, ni l'expert-comptable déclaré, ne voit une demande.
  - [DPE21] L'échéance est la réception plus un mois, au même quantième, ou au dernier jour du mois qui n'en a pas (reçue le 31/01/2027 : le 28/02/2027 ; reçue le 31/01/2028 : le 29/02/2028), au calendrier du territoire du siège de la société (voir « Société et établissements », « Territoire du siège ») ; une prolongation de deux mois au plus se note avant l'échéance, avec son motif, et la lettre qui l'annonce se prépare (RGPD, art. 12, § 3) (décision de Claude, option recommandée). La lettre de prolongation est un PDF daté que la société télécharge et envoie elle-même, comme la réponse : la société, la personne, la date de réception, les droits demandés, l'échéance d'origine, la nouvelle échéance et le motif, avec le renvoi à l'article 12, § 3, du RGPD (décision de Claude, option recommandée).
  - [DPE22] États : « Reçue », « Prolongée », « Faite », « Faite en partie », « Refusée » ; chaque donnée gardée porte son motif (obligation légale et son texte, facture due, défense d'un droit), et la réponse dit la réclamation à la CNIL et le recours au juge (art. 12, § 4).
  - [DPE23] L'« À faire » de l'espace de la société montre chaque demande ouverte ; à huit jours de l'échéance, un e-mail prévient le propriétaire.
  - [DPE24] « Préparer la réponse » demande l'issue (« Faite », « Faite en partie » ou « Refusée ») et, pour ce qui est gardé ou refusé, son motif, dans une fenêtre qui ne se code pas avant son image acceptée par l'éditeur (décision de Claude, option recommandée) ; la réponse est un PDF daté (fait, gardé, pourquoi, jusqu'à quand) que la société télécharge et envoie elle-même ; à la réponse, PILIQI lui propose de prévenir par un message son cabinet lié ou son expert-comptable déclaré d'une rectification, d'un effacement ou d'une limitation (art. 19).
  - [DPE25] PILIQI ne demande ni ne garde aucune copie d'une pièce d'identité : en cas de doute, la société pose ses questions à la personne (art. 12, § 6).
  - [DPE26] La demande et sa réponse s'effacent cinq ans après la réponse (C. civ., art. 2224), l'export d'une personne au septième jour (voir « Conservation et effacements »).
- [DPE27] Ce que fait chaque droit (décision de Claude) :
  - [DPE28] accès et portabilité : l'export d'une personne réunit, pour les établissements choisis, ses fiches (client, contact d'un fournisseur), avec l'origine d'une fiche importée (RGPD, art. 15, § 1, g), la liste de ses documents et leurs PDF (ventes, devis et leur page de réponse, contrats de location, séjours dont elle est le client), ses lignes du livre de police pour qui lit le livre, ses pièces de paie pour qui lit la paie, en CSV et en PDF dans un ZIP (art. 20, § 1) ;
  - [DPE29] rectification : la fiche se corrige ; un document émis ne change jamais : une erreur s'y corrige par un avoir et un nouveau document (voir « Documents de vente ») ;
  - [DPE30] effacement et opposition : la fiche s'anonymise (voir « Clients, produits, fournisseurs ») ; ce que la loi oblige à garder reste (documents, identité du livre de police, pièces de paie, échanges, chacun à son terme), et la réponse le dit (art. 17, § 3, b et e ; art. 21, § 1) ;
  - [DPE31] une anonymisation refusée pour une facture due, un devis envoyé sans réponse ou un brouillon laisse la demande « Faite en partie », avec ce motif, et l'« À faire » rappelle la fiche une fois la facture réglée, le devis répondu ou le brouillon clos (décision de Claude, option recommandée) ;
  - [DPE32] limitation : la fiche prend « Utilisation limitée », son motif choisi dans une liste fermée (exactitude contestée, traitement illicite dont la personne refuse l'effacement, données gardées pour un droit en justice de la personne, opposition en cours d'examen), jusqu'à sa levée notée (art. 18, § 1, a à d) (voir « Clients, produits, fournisseurs ») ;
  - [DPE33] les autres personnes (salarié, voyageur, locataire, signataire d'un devis, destinataire d'un ticket, membre d'une équipe nommé sur un document) reçoivent l'export de ce qui les nomme et la même réponse ; le compte d'un membre relève de l'éditeur (voir « Comptes et équipe ») ;
  - [DPE34] chaque geste porte son jeton, relit sa fiche dans sa portée avant d'écrire et s'inscrit au journal d'audit de la société, sans la donnée effacée.
- [DPE35] Société suspendue, résiliée ou révoquée (décision de Claude) : la lecture seule de « Société et établissements » s'applique ; les demandes s'y lisent, s'y notent et y reçoivent leur réponse, et l'export d'une personne s'y prépare, comme les téléchargements ; l'instruction de départ s'y donne ; aucun autre geste de cette page n'écrit dans les données de l'activité.
- [DPE40] Registres (décision de Claude) : l'éditeur tient le registre de ses traitements et celui des traitements qu'il fait pour les sociétés (RGPD, art. 30, § 1 et 2) ; « Données personnelles » donne à la société, en PDF daté, le registre prérempli des traitements qu'elle fait dans PILIQI, d'après les activités de ses établissements et les partages de son lien ou de sa déclaration (finalités, personnes, données, destinataires, durées des règles, sous-traitants, mesures de sécurité), sans aucune donnée d'une personne, à compléter par elle.
- [DPE41] Violation, du côté de la société (décision de Claude) : PILIQI prévient chaque société touchée dans les 24 heures de sa connaissance de la violation, par un e-mail à son propriétaire et dans son « À faire », avec ce qu'il sait de ce que demande l'article 33, § 3 (nature, catégories et nombre approximatif de personnes et d'enregistrements, conséquences probables, mesures prises, point de contact), complété par étapes, chaque étape datée (RGPD, art. 33, § 2 et 4 ; décision d'exécution (UE) 2021/915, clause 9.2) ; chaque avis reste dans « Données personnelles », « Violations signalées », marqué lu avec son lecteur et l'instant, comme sa documentation ; il ne nomme ni ne compte jamais une autre société touchée ; la société notifie elle-même la CNIL quand elle le doit (voir « Développement », « Violation de données »).
  - [DPE42] L'avis part aussi à chaque société qui a un compte Stripe connecté quand la violation touche une clé de la plateforme Stripe ou le secret de ses notifications ; il dit que l'éditeur les a changés et que la société n'a rien à faire (voir « Intégrations et paiement en ligne ») (décision de Claude, option recommandée).
- [DPE43] Données protégées (décision de Claude) :
  - [DPE44] le numéro de sécurité sociale des salariés n'est que dans les fichiers de paie déposés : PILIQI ne le lit, ne l'extrait, ne l'affiche ni ne le cherche jamais, et aucune colonne, aucun index ni aucun journal ne le porte ; la recherche d'une personne ne lit que le nom et l'adresse e-mail (décret n° 2019-341, art. 2 ; RGPD, art. 87) ;
  - [DPE45] PILIQI ne garde aucune copie d'une pièce d'identité, hors les pièces de la vérification de la société, effacées à la décision de l'éditeur (voir « Inscription et vérification de la société »), et celles d'une demande de récupération ou de transfert forcé, effacées à leur terme (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Pièces d'une demande de récupération ») ; le livre de police n'en garde que la nature, le numéro, la date et l'autorité (décision de Claude, option recommandée) ;
  - [DPE46] PILIQI ne garde aucune donnée de santé d'un client : les métiers de la santé ne s'y inscrivent pas (INS94), et les conditions générales demandent à chaque société de n'en écrire ni n'en déposer aucune (décision de l'éditeur ; conditions générales : décision de Claude) ;
  - [DPE47] aucun service de PILIQI ne s'adresse à un mineur ; les données d'un mineur ne sont que celles qu'exige le livre de police et le nombre des exonérés d'un séjour, sans identité.
- [DPE48] Au bout des dix ans (décision de Claude, option recommandée) : chaque nuit, une tâche filtrée par société met dans l'« À faire » du propriétaire chaque exercice clos depuis dix ans ; sur son accord, donné dans une fenêtre de confirmation et inscrit au journal d'audit, la fonction unique des effacements efface les documents, pièces, échanges et journaux de cet exercice dont le terme est passé, sans supprimer aucune ligne : elle en remplace les données et en efface les fichiers, ce dont le délai court encore (document établi après la clôture, pièce de paie, ligne du livre de police) gardant le sien ; rien ne s'efface sans cet accord, un exercice gardé se repropose chaque année, et la chaîne d'empreintes reste vérifiable, le contenu seulement pour ce qui reste (voir « Conservation et effacements »).
- [DPE49] Départ (décision de Claude) : la société résiliée lit « Résiliée · conservation légale » ; l'export complet livré (voir « Outillage », « Réversibilité »), son propriétaire choisit, par la double authentification et le nom de la société retapé, « Effacer maintenant », son instruction écrite, ou « Garder jusqu'aux délais légaux », le choix par défaut ; un cabinet parti par « Quitter PILIQI » lit de même « Résiliée · conservation légale », son export complet porte la vigilance de chaque dossier, avec ses dates, qu'il garde lui-même cinq ans (CMF, L. 561-12) et la confirmation de son « Effacer maintenant » lui rappelle cette garde (cabinet qui part : décision de Claude, option recommandée, QW30-8) ; chaque choix s'inscrit au journal de l'éditeur ; effacée, la société garde sa ligne et celles de ses établissements, jamais supprimées, vidées de tout sauf le SIREN, les SIRET, les codes d'établissement et les dates d'inscription, de résiliation et d'effacement, pour qu'aucun numéro ne soit redonné (voir « Isolation des sociétés et des établissements, lectures permises hors portée ») ; PILIQI ne garde que ses propres pièces et les preuves de la vérification à leur terme (voir « Conservation et effacements ») ; l'attestation de départ se télécharge depuis l'e-mail qui l'annonce, par un lien désigné par son uuid, valable 30 jours (RGPD, art. 28, § 3, g ; décision d'exécution (UE) 2021/915, clause 10, d).
  - [DPE50] « Effacer maintenant » attend la fin de la réception des factures qui suit la résiliation, puis coupe d'abord la connexion à la plateforme agréée ; il n'efface jamais les factures et avoirs de PILIQI, leurs paiements, leurs relances, l'abonnement, ses suspensions ni les références d'un moyen de paiement, que l'éditeur garde dix ans ; un reste dû ne retient ni l'export ni l'attestation (voir « Abonnements ») (décision de Claude ; réception : décision de Claude, option recommandée).
  - [DPE51] Un compte ne se supprime jamais : à l'effacement de sa société, il se vide comme elle (nom remplacé par « Compte effacé »), sa ligne restant pour les clés des autres sociétés ; chaque ligne qui cite un compte d'une autre société garde aussi le nom et la qualité de son auteur, écrits au moment du geste, qui sont ceux qu'elle montre ; les clés entre deux sociétés refusent toute suppression (`ON DELETE RESTRICT`) (décision de Claude, option recommandée).

### Données personnelles · [DPE54] Lectures permises hors portée

[DPE56] Ces lectures font partie des seules lectures permises hors de l'établissement ou de la société courants ; elles se lisent avec « Isolation des sociétés et des établissements, lectures permises hors portée » et « Isolation : lectures permises aux cabinets et entre cabinets et sociétés », chacune explicite, filtrée, limitée aux champs nommés et testée.
- [DPE58] Dans l'espace de la société, pour le propriétaire et l'administrateur de tous les établissements : les demandes de la société, chacune avec les établissements qu'elle vise ; la recherche d'une personne par son nom ou son adresse e-mail parmi les fiches clients de tous les établissements et les contacts des fournisseurs (nom, établissement, uuid, nombre de documents), et, pour qui les lit, parmi les lignes du livre de police et les pièces de paie des établissements où il les lit ; chaque recherche au journal d'audit, chaque ligne du livre au journal des consultations de son livre ; jamais dans une autre société, et jamais deux fiches de deux sociétés reliées (décision de Claude, option recommandée).
- [DPE59] L'export d'une personne, préparé par une tâche filtrée par la société et par les uuid des fiches choisies, établissement par établissement, désigné par son uuid, jamais par un `id` ni un chemin devinable, lu par qui l'a préparé tant que ses droits le permettent, relus au téléchargement, effacé au septième jour (décision de Claude).
- [DPE60] Pour le gestionnaire de paie et le signataire d'un dossier, et pour l'expert-comptable déclaré sous le partage « paie », l'export des pièces de paie d'un salarié nommé, lues dans la société cliente par le lien actif ou la déclaration en cours, filtrées par la société et ses établissements employeurs ouverts, au journal d'audit de la société (décision de Claude).
- [DPE61] La fonction unique des effacements : une tâche qui travaille une portée à la fois (établissement, société ou cabinet), par lots, chaque requête filtrée explicitement par elle, chaque passage au journal des tâches (décision de Claude).
- [DPE62] L'avis d'une violation, écrit dans l'« À faire » et envoyé au propriétaire de chaque société touchée, une société à la fois ; il ne nomme ni ne compte jamais une autre société (décision de Claude).
- [DPE64] Pour le registre prérempli de la société, les activités cochées de ses établissements et les partages de son lien ou de sa déclaration, sans aucune donnée d'une personne (décision de Claude).

### Données personnelles

- [DPE66] Clients d'un cabinet : PILIQI ne tient, pour un cabinet, de données que des sociétés qui sont ou ont été ses clients liés, et de leurs dossiers (décision de l'éditeur) ; avant l'acceptation, il n'en tient que le SIREN, l'adresse e-mail de l'invitation et les établissements et activités choisis au répertoire Sirene, effacés avec l'invitation (voir « Conservation et effacements ») ; l'e-mail de l'invitation, ou la page d'information à laquelle il renvoie, donne au nom du cabinet, responsable de ces données, toutes les informations de l'article 14, § 1 et 2, du RGPD qui s'appliquent : l'identité et les coordonnées du cabinet et de son délégué à la protection des données s'il en a un, la finalité et la base juridique, ses intérêts légitimes quand ils en sont la base, les catégories de données, leurs destinataires, dont PILIQI, son sous-traitant, la durée de leur conservation, les droits de la personne, dont celui d'introduire une réclamation auprès de la CNIL, et la source des données (le cabinet et le répertoire Sirene) ; il renvoie, pour ce que PILIQI traite pour le cabinet, à la politique de confidentialité de PILIQI ; hors son invitation, un cabinet n'ajoute dans PILIQI aucune donnée d'une société qui ne lui est pas liée (RGPD, art. 5, § 1, c et e, et 14, § 1 et 2, et § 3, b) (décision de Claude, option recommandée).

### Lois à relire avant leur lot · [LOI166] L80 · Données personnelles et conservation

- [LOI168] **S170** · RGPD (règlement (UE) 2016/679), art. 5, 12, 14, 15, 17 à 21, 28, 30, 33, 37 et 87, et décision d'exécution (UE) 2021/915, clauses 7.7 (option 2), 9.2 et 10, d (EUR-Lex). Règles : « Données personnelles », « Contrat de sous-traitance (décision de Claude » ; « Équipe et dossiers du cabinet », « PILIQI est le sous-traitant de chaque ».

### Outillage

- Outillage (OUT23) :
  - [OUT76] Réversibilité : à la demande de départ d'une société ou d'un cabinet, PILIQI livre l'export complet dans les 30 jours, avec les archives signées de la caisse de chaque établissement (clôtures, journal des événements, de quoi vérifier les signatures), puis une attestation de départ qui dit, pour chaque catégorie, ce qui est effacé, ce qui est gardé, pourquoi et jusqu'à quand ; le choix de la société entre l'effacement aussitôt et la garde jusqu'aux délais légaux, et ce qui reste d'une société effacée : voir « Données personnelles », « Départ » (renvoi : décision de Claude).
