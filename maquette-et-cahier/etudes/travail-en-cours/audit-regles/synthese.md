# Synthèse des cinq relectures des règles (19/12/2026)

Fichier de données : `synthese.json` (même dossier). Chaque élément y a un numéro `S001` à `S289`, les points des rapports qu'il regroupe, sa classe, ses fichiers et ses lignes vérifiées, l'option a prête à écrire, l'option b, ce qui disparaît et où l'écrire.

Règles lues au dernier commit `23c780f5` (aucune règle n'a changé depuis les rapports). Rien n'a été écrit dans le dépôt.

## 1. Les nombres

- Points des rapports : **338** (G1 : 32, G2 : 58, G3 : 110, G4 : 68, G5 : 70). Tous sont repris dans au moins un élément.
- Éléments après regroupement : **289**. 53 éléments regroupent plusieurs points. 6 points sont partagés entre plusieurs éléments parce qu'ils parlent de plusieurs problèmes : G1-16 (2 éléments), G1-17 (2 éléments), G1-26 (13 éléments), G2-50 (7 éléments), G4-58 (3 éléments), G5-16 (2 éléments).

| Classe | Éléments |
|---|---|
| option-a : à écrire dans les règles, sans question | 209 |
| editeur : question à l'éditeur | 9 |
| loi-a-relire : loi à relire sur une source officielle | 69 |
| loi-fausse : loi fausse, confirmée sur la source officielle | 2 |

| Sorte | Éléments |
|---|---|
| contradiction | 42 |
| ligne remplacée | 42 |
| trou | 80 |
| loi | 91 |
| texte qu'un code ne peut pas suivre | 34 |

| Gravité | Éléments |
|---|---|
| argent | 47 |
| loi | 107 |
| isolation | 29 |
| sécurité | 29 |
| autre | 77 |

Où écrire : 349 lignes à remplacer, 65 lignes à supprimer, 69 ajouts. Pour 59 des lignes à remplacer, `texte_consolide` donne déjà la ligne entière telle qu'elle doit devenir ; pour les autres, `ligne_actuelle` donne la ligne d'aujourd'hui et `option_a` la modification proposée par le rapport : la passe d'écriture fait la ligne entière (sans renvoi « remplace l. N »). Quand une ligne touchée porte une mention « décision de l'éditeur du … », `garder_mention` la rappelle : elle suit le texte réécrit ou déplacé.
**Ce qui n'est pas prêt à coller** : dans la passe (options a et lois fausses), 58 lignes à remplacer ont leur ligne entière calculée ; **156 ne l'ont pas** (90 éléments). Pour celles-ci, le rapport ne donne qu'une partie de la ligne (« le début de l. N », « la fin de l. N », des mots à changer) ou un texte pour plusieurs lignes : la passe d'écriture doit faire elle-même la ligne entière, à partir de `ligne_actuelle` et de `option_a`. Éléments : S003, S004, S007, S039, S041, S042, S047, S052, S053, S057, S066, S070, S078, S081, S090, S091, S095, S096, S098, S099, S104, S105, S108, S115, S119, S120, S123, S125, S126, S128, S129, S130, S133, S140, S141, S160, S161, S163, S164, S173, S174, S176, S177, S178, S180, S181, S182, S183, S185, S187, S189, S191, S192, S194, S195, S196, S197, S222, S226, S231, S234, S235, S236, S238, S239, S242, S243, S244, S245, S246, S247, S248, S250, S251, S252, S253, S254, S255, S259, S261, S262, S263, S266, S269, S270, S271, S272, S273, S274, S275.

## 2. Abonnements : à trancher avant le lot AB4 (dessin)

74 éléments touchent les abonnements (6 questions à l'éditeur, 5 lois à relire, 63 options a). Le dessin d'AB4 ne devrait commencer qu'une fois les questions tranchées et ces lignes réécrites.

### 2.1 Écrits dans `abonnements.md` ou `abonnements-formules.md` (55)

| Élément | Classe | Points | Problème |
|---|---|---|---|
| S014 | loi-a-relire | G1-15, G1-14, G1-16, G2-35, G3-75, G5-46 | Passage de la TVA dans le CIBS au 01/01/2027 : l'entrée en vigueur et la tolérance des anciennes références du CGI jusqu'au 30/06/2028 sont justes (BOFiP), mais aucun nu… |
| S046 | option-a | G2-5, G3-6 | Étendue : « CA3 préparée et déposée par la société » (abonnements-formules.md l. 24) contredit la déclaration de TVA, où seule une CA3 préparée par le cabinet ou notée e… |
| S066 | option-a | G3-12, G2-27, G4-2 | Comptabilité après une baisse de formule : lecture seule ou écritures qui continuent ; FEC d'un exercice tenu dans PILIQI ; exercice tenu par le cabinet. |
| S094 | editeur | G3-1, G3-40 | Société effacée ou révoquée : elle garde son SIREN et ses SIRET, mais le message de la réactivation dit « inscrivez-la de nouveau », ce qu'aucun index unique ne permet. |
| S095 | option-a | G4-1, G3-2, G3-29 | Société invitée par son cabinet hors de la Complète : la règle la fait garder l'invitation « En attente », ce qui est impossible (l'invitation expire en 7 jours, la pers… |
| S096 | option-a | G3-3, G3-14, G3-27 | Société sans établissement ouvert : jamais facturée (abonnements.md l. 20, décision de l'éditeur) mais sa formule compte chaque jour où elle n'est ni suspendue ni résili… |
| S097 | editeur | G3-4 | Factures en plus : « de 30 à 490 » (abonnements-formules.md l. 27, décision de l'éditeur) ne dit pas si 490 est le nombre choisi ou le nombre en plus ; l. 64 dit « au pl… |
| S098 | option-a | G3-5 | « Prendre plus de factures » montré à l'administrateur, qui n'a aucun bouton |
| S100 | editeur | G3-8, G3-39 | Départ et « Effacer maintenant » avant la fin d'une année payée : abonnements-formules.md l. 61 (décision de l'éditeur du 17/12/2026) laisse faire le départ « quand le p… |
| S103 | editeur | G3-11 | Suspension par l'éditeur : jamais facturée au mois, remboursée à l'année seulement « sans faute » (décision de l'éditeur du 17/12/2026) ; il faut dire qui juge la faute… |
| S104 | option-a | G3-13 | abonnements l. 15 (2ᵉ phrase), remplacée par formules l. 46 ; et l. 19, touchée sans le dire |
| S105 | option-a | G3-15 | abonnements l. 24, remplacée par formules l. 48 |
| S106 | option-a | G3-16 | abonnements l. 25 et l. 26, remplacées par formules l. 21 (avec l. 22 à 25) |
| S107 | option-a | G3-17 | abonnements l. 27, remplacée par formules l. 31 |
| S108 | option-a | G3-18 | abonnements l. 28, remplacée par formules l. 27 |
| S109 | option-a | G3-19 | abonnements l. 29, remplacée par formules l. 32 |
| S110 | option-a | G3-20 | abonnements l. 30, remplacée par formules l. 33 |
| S111 | option-a | G3-21 | abonnements l. 31, remplacée par formules l. 34 |
| S112 | option-a | G3-22 | abonnements l. 32, remplacée par formules l. 35 |
| S113 | option-a | G3-23 | abonnements l. 33, remplacée par formules l. 36 |
| S114 | option-a | G3-24 | abonnements l. 36, remplacée par formules l. 37 |
| S115 | option-a | G3-25, G3-106 | Ce qu'est une hausse : abonnements-formules.md l. 38 ne le dit plus (moins de comptes ou de factures compris), alors que abonnements.md l. 91 interdit toute hausse dans… |
| S116 | option-a | G3-26 | abonnements l. 38, remplacée par formules l. 39 |
| S117 | option-a | G3-28, G4-15 | abonnements.md l. 41 et l. 42 (cabinet) remplacées par abonnements-formules.md l. 50 et l. 51. |
| S118 | option-a | G3-30 | abonnements l. 44, remplacée par formules l. 52 |
| S119 | option-a | G3-31 | abonnements l. 45, changée sans le dire |
| S120 | option-a | G3-32 | abonnements l. 53, remplacée par formules l. 53, et complétée par l. 54 pour l'année |
| S121 | option-a | G3-33 | abonnements l. 54, remplacée par formules l. 55 |
| S122 | option-a | G3-34 | abonnements l. 55, remplacée par formules l. 56 |
| S123 | option-a | G3-35 | abonnements l. 58 (échéance), complétée par formules l. 57 |
| S124 | option-a | G3-36 | abonnements l. 60 (TVA), remplacée par formules l. 58 |
| S125 | option-a | G3-37 | abonnements l. 63, précisée sans le dire par formules l. 59 |
| S126 | option-a | G3-38 | abonnements l. 83, changée sans le dire |
| S127 | option-a | G3-41 | abonnements l. 101, remplacée par formules l. 65 |
| S128 | option-a | G3-42 | abonnements l. 104, changée sans le dire par formules l. 64 |
| S129 | option-a | G3-43, G4-14 | cabinets.md l. 92 (abonnement d'un cabinet) remplacée par abonnements-formules.md l. 66 et l. 50 : les deux rapports proposent un texte différent. |
| S130 | option-a | G3-44 | `activites-et-limites.md` l. 27, précisée par formules l. 67, et en fait aussi par formules l. 23 et l. 25 |
| S131 | option-a | G3-45 | Changer de formule, d'options ou de paiement : quelles gardes ? |
| S132 | option-a | G3-46 | La formule contrôlée par le serveur, et les autorisations hors formule |
| S136 | option-a | G3-50 | Établissement compris : chaque jour, et s'il est suspendu par l'éditeur |
| S137 | option-a | G3-51 | Factures émises ou reçues un jour non compté |
| S138 | editeur | G3-52, G3-94 | Comptes du forfait (abonnements-formules.md l. 30, décision de l'éditeur du 16/12/2026) : « chaque membre » exclut-il les administrateurs (comptes-et-equipe.md l. 73) ?… |
| S139 | option-a | G3-53 | Paiement à l'année : places payées, début et heure |
| S140 | option-a | G4-30, G3-54, G3-96, G4-65 | Fin du lien avec le cabinet à une baisse sous la Complète : « le jour de la baisse » (abonnements-formules.md l. 35) ou « le jour où la baisse prend effet », et avec que… |
| S141 | option-a | G3-55 | Franchise en base et réglages de la TVA dans la Simple et l'Essentielle |
| S156 | loi-a-relire | G3-72 | Taxe de 8,5 % dans les DOM, due par l'éditeur (abonnements l. 60, formules l. 58) |
| S158 | loi-a-relire | G3-76, G3-81 | Facture de l'année payée d'avance : « facture d'un acompte, sans autre facture à la fin de l'année » (abonnements-formules.md l. 54, décision de l'éditeur du 17/12/2026)… |
| S159 | loi-a-relire | G3-77 | Mentions des factures de PILIQI (abonnements l. 57) |
| S160 | option-a | G3-78 | Reconduction de l'année annoncée « trente jours avant » (formules l. 40) |
| S173 | option-a | G3-93 | Les lignes « Elle remplace abonnements.md l. N » visent un numéro de ligne, qui bouge dès qu'une ligne s'ajoute plus haut. |
| S174 | option-a | G3-95 | « Formule active » (formules l. 26) |
| S182 | option-a | G3-108 | « Reste dû » de la levée d'une suspension pour impayé (abonnements l. 79) |
| S184 | option-a | G4-3 | Société résiliée ou hors de la Complète : déclarer, désigner, accepter |
| S207 | option-a | G4-31 | Retour à la Complète après une baisse |
| S253 | option-a | G5-17, G5-43 | Feuille de route : étapes 12 et 13 (questions closes, renvois faux) et renvois de questions vers outillage.md. |

### 2.2 Ailleurs, mais qui dépendent de la formule ou des factures de PILIQI (19)

| Élément | Classe | Points | Problème |
|---|---|---|---|
| S047 | option-a | G2-6 | Qui valide les charges dans la Complète sans comptable |
| S051 | option-a | G2-10 | `comptabilite.md` l. 110 remplace l. 12 (et limite l. 14 à l. 17) |
| S052 | option-a | G2-11 | `charges-et-tva.md` l. 132 limite l. 12 |
| S053 | option-a | G2-12 | `facture-electronique.md` l. 44, l. 46 et l. 125 remplacent la fin de l. 43 |
| S065 | option-a | G2-26, G2-58 | Hors de la Complète : qui télécharge l'export comptable, à qui vont les « À faire » de la comptabilité, et ce que veut dire « qui tient la comptabilité » hors de la « Te… |
| S067 | editeur | G2-28 | Micro-entrepreneur : ce que PILIQI lui offre (livre des recettes, registre des achats, pas de comptabilité générale) attend une décision de l'éditeur. |
| S101 | option-a | G3-9 | Fiche de l'éditeur : « jamais le nombre de factures d'un mois », et pourtant la facture de PILIQI l'imprime |
| S133 | option-a | G3-47 | Formule propre à une société (formules l. 64) : isolation et deux opérateurs |
| S134 | option-a | G3-48 | Gestes de l'éditeur dont le nombre d'opérateurs n'est pas dit |
| S135 | option-a | G3-49 | Territoire et calendrier du siège : d'où se lisent-ils ? |
| S149 | option-a | G3-63 | Activités : « dès qu'un document de l'établissement en dépend » |
| S157 | option-a | G3-73, G5-53 | Délai de paiement entre professionnels (60 jours, ou 45 jours fin de mois), pénalités et indemnité de 40 € des factures de PILIQI : justes (service-public.gouv.fr, fiche… |
| S169 | loi-a-relire | G3-88 | Contrats et paiements |
| S179 | option-a | G3-101 | Comparaison du nom de la société retapé |
| S194 | option-a | G4-16 | cabinets.md l. 15, limitée sans le dire par la Complète |
| S197 | option-a | G4-19 | Lignes de cabinets.md changées sans le dire par les décisions sur la Complète |
| S236 | option-a | G4-63 | « Établissements ouverts » |
| S250 | option-a | G5-12, G3-102, G5-35, G5-16 | API publique refusée par l'éditeur le 15/12/2026 : des lignes « si l'API est acceptée », la feuille de route (étape 10) et le chargement de api-et-webhooks.md la font en… |
| S251 | option-a | G5-13, G5-16 | Paiement en ligne accepté avec Stripe le 15/12/2026 : la feuille de route (étape 11) et des lignes plus anciennes le disent encore en attente d'accord. |

À savoir pour AB4 : 35 éléments sont des lignes d'`abonnements.md` (ou d'un autre fichier) remplacées par `abonnements-formules.md` sans être réécrites. La passe d'écriture réécrit chaque ligne remplacée à sa place quand le rapport donne un texte consolidé, sinon elle supprime l'ancienne ligne et garde la nouvelle sans « Elle remplace … » ; elle retire aussi `abonnements-formules.md` l. 17 (« la ligne remplacée reste écrite ») et les renvois par numéro de ligne (S173, G3-93).

## 3. Questions à l'éditeur

Chacune touche une décision datée de l'éditeur, une chose qui lui est réservée (versions des paquets, contenu des formules, prestataire) ou son argent. L'option a est celle que je recommande.

### Q1. Une société effacée ou révoquée peut-elle se réinscrire avec le même SIREN ? (S094 ; G3-1, G3-40)

- Aujourd'hui : Une société effacée garde son SIREN en base, mais le message de la réactivation lui dit « inscrivez-la de nouveau », ce que l'unicité du SIREN empêche. L'unicité du SIREN dans tout le logiciel est une règle du protocole.
- **Option a (recommandée)** : Oui. Le SIREN reste unique dans tout le logiciel parmi les sociétés vivantes : il n'est unique que parmi les sociétés ni effacées ni révoquées (index unique partiel), ce qui garde le point 2 du protocole. Une nouvelle inscription crée une autre société, qui peut reprendre les SIRET, mais jamais un code d'établissement déjà porté, pour qu'aucun numéro de document ne soit redonné.
- Option b : Non. Une société effacée ne revient jamais : le message devient « Une société effacée ne se réactive pas. » et le SIREN reste pris pour toujours.
- Ce que cela change pour le code : Option a : index unique partiel sur le SIREN, contrôle des codes d'établissement déjà portés, lignes `inscription-et-verification.md`, `societe-et-etablissements.md` l. 28, `isolation-et-lectures.md` l. 82 et `abonnements.md` l. 90 réécrites. Option b : index unique simple, nouveau message.

### Q2. Factures en plus : que veut dire « de 30 à 490 » ? (S097 ; G3-4)

- Aujourd'hui : Votre décision du 16-17/12 dit « factures en plus, par 10, de 30 à 490 ». `abonnements-formules.md` l. 64 dit « au plus 490 factures en plus », soit 510 avec les 20 comprises, au-delà du seuil du devis (500).
- **Option a (recommandée)** : 490 est le nombre total choisi : on choisit de 20 (comprises) à 490 factures par mois, par dizaines ; chaque facture au-dessus des 20 coûte 0,20 € HT par mois ; au-dessus de 490 : devis ; l. 64 dit « au plus 490 factures choisies par mois ».
- Option b : 490 est le nombre en plus : on choisit de 50 à 510 factures, devis à partir de 520.
- Ce que cela change pour le code : Le champ du nombre de factures, ses bornes, son prix et le seuil du bouton « Demander un devis ».

### Q3. Société payée à l'année : peut-elle résilier et partir (effacer ses données) avant la fin de l'année payée ? (S100 ; G3-8, G3-39)

- Aujourd'hui : `abonnements-formules.md` l. 61 (votre décision du 17/12) dit « d'ici là, l'export et le départ se font quand le propriétaire veut », sans dire ce que devient l'année payée.
- **Option a (recommandée)** : La résiliation prend effet à la fin de l'année payée, ou plus tôt au jour que choisit le propriétaire, sans remboursement des jours qui restent ; l'export complet se demande à tout moment ; le départ (« Effacer maintenant » ou « Garder jusqu'aux délais légaux ») ne s'ouvre qu'une fois la résiliation prise effet, comme pour une société payée chaque mois.
- Option b : À l'année, la résiliation ne prend effet qu'à la fin de l'année payée, et le départ attend cette date.
- Ce que cela change pour le code : La date d'effet de la résiliation à l'année, l'ouverture du départ et ses tests.

### Q4. Suspension d'une société par l'éditeur : quand est-elle facturée, quand est-elle remboursée ? (S103 ; G3-11)

- Aujourd'hui : Votre décision du 17/12 dit « jamais facturée chaque mois » et « remboursée à l'année seulement sans faute », sans dire ce qu'est une faute.
- **Option a (recommandée)** : Le motif « Fraude ou usage contraire aux conditions » est une faute, les autres non. Chaque mois, un jour suspendu pour faute compte, un jour suspendu pour un autre motif ne compte pas. À l'année, à la levée, un avoir rembourse les jours entiers payés et non servis d'une suspension sans faute.
- Option b : Aucun jour de suspension par l'éditeur ne se facture ni ne reste payé, quel que soit le motif ; à l'année, l'éditeur rembourse toujours.
- Ce que cela change pour le code : Le compte des jours facturés, l'avoir de remboursement, `abonnements.md` l. 40, `administration-de-l-editeur.md` l. 55 et `abonnements-formules.md` l. 60.

### Q5. Comptes du forfait : qui compte ? (S138 ; G3-52, G3-94)

- Aujourd'hui : Votre décision du 16/12 dit « le propriétaire et chaque membre non retiré ». Dans les règles, « membre » ne comprend pas les administrateurs (`comptes-et-equipe.md` l. 73). Votre ligne dit aussi « une fois pour toute la société », mais une personne qui travaille dans deux établissements a deux comptes. Rien ne dit non plus si comptent les comptes d'un établissement fermé.
- **Option a (recommandée)** : Comptent le propriétaire et chaque compte non retiré (administrateur, responsable, vendeur, observateur ; membre du cabinet pour un cabinet). Chaque compte compte une fois, même s'il ouvre plusieurs établissements, mais **une personne qui a deux comptes compte deux fois**, alors que votre l. 30 dit « une fois pour toute la société » (PILIQI ne peut pas savoir que deux comptes sont la même personne, `comptes-et-equipe.md` l. 74). Les comptes d'un établissement cédé ou fermé pour cessation ne comptent plus dès le lendemain ; ceux d'un établissement fermé un temps comptent ; créer un compte ne se bloque jamais et prévient le propriétaire.
- Option b : Tous les comptes non retirés comptent ; la fermeture d'un établissement propose de retirer ses comptes.
- Ce que cela change pour le code : Le compteur des comptes, la facture du mois et l'alerte au propriétaire.

### Q6. Micro-entrepreneur : PILIQI lui tient-il une comptabilité ? (S067 ; G2-28)

- Aujourd'hui : `comptabilite.md` l. 89 : ce que PILIQI lui tient en plus de ses livres obligatoires (clôture, comptes annuels, FEC), dont la loi le dispense, « attend la décision de l'éditeur ».
- **Option a (recommandée)** : Non : il a son livre des recettes et son registre des achats, ni clôture, ni comptes annuels, ni FEC, dans aucune formule.
- Option b : Dans la Complète, il peut choisir « Tenue dans PILIQI » comme toute société.
- Ce que cela change pour le code : Avec l'option b, la comptabilité générale, la clôture et le FEC valent aussi pour lui.

### Q7. Versions des paquets : passer à Filament 5 et Livewire 4 dès le premier lot ? (S256 ; G5-20, G5-70)

- Aujourd'hui : Filament 3 n'a plus de correctifs ordinaires depuis le 01/08/2026 et plus de correctifs de sécurité après le 01/01/2027 (site de Filament, lu par le rapport). Le verrou contient des versions avec des failles publiées (Filament 3.3.55, Laravel 13.42.0). `outillage.md` interdit toute mise à jour pendant le développement, sauf à votre demande.
- **Option a (recommandée)** : Au premier lot du code (L01), avant tout écran nouveau, les paquets passent à leur dernière version, version majeure comprise (Filament 5, Livewire 4, Pest 5 avec PHPUnit 13), après l'analyse de ce qui change ; ensuite plus de mise à jour, sauf un correctif de faille publiée.
- Option b : Rester en Filament 3 et Livewire 3, au moins aux versions correctives (Filament 3.3.62, Laravel 13.48.0), et porter tout le code vers Filament 5 à l'étape 15.
- Ce que cela change pour le code : Option a : tous les écrans s'écrivent une seule fois, sur un cadre encore suivi. Option b : des centaines d'écrans à réécrire juste avant la mise en ligne.

### Q8. Stripe : comment PILIQI se branche-t-il au compte Stripe de la société ? (S257 ; G5-21)

- Aujourd'hui : Le compte Stripe est celui de la société (votre décision du 15/12/2026, `integrations-et-paiement-en-ligne.md` l. 17). La l. 30 laisse deux chemins ouverts : « par le parcours d'autorisation du prestataire ou une clé aux droits restreints ».
- **Option a (recommandée)** : Par une clé restreinte que le propriétaire crée dans le compte Stripe de sa société, avec les seuls droits nécessaires ; PILIQI n'est pas une plateforme Stripe Connect ; chaque compte branché a sa propre adresse de notification et son secret.
- Option b : Stripe Connect (comptes Standard) : vous ouvrez un compte de plateforme Stripe, avec son contrat et ses frais ; une seule adresse de notification.
- Ce que cela change pour le code : Option a : aucun contrat de plateforme pour vous ; le propriétaire colle une clé. Option b : un contrat Stripe à votre nom, et les lignes 30, 32, 46, 66 et 72 d'`integrations-et-paiement-en-ligne.md` à réécrire.

### Q9. Page de l'état du service : sur un petit serveur à part ? (S264 ; G5-31)

- Aujourd'hui : `outillage.md` l. 79 et 80 veulent une page de l'état du service hors du logiciel, sans dire où ni comment.
- **Option a (recommandée)** : Une page statique sur une petite instance Scaleway séparée (autre zone de Paris), qui vérifie PILIQI chaque minute ; les incidents s'écrivent depuis votre espace par un opérateur. C'est une dépense de plus pour vous.
- Option b : Une page servie par PILIQI lui-même (contraire à `outillage.md` l. 80 : elle tombe avec lui).
- Ce que cela change pour le code : Le serveur, son contrôle et l'écran des incidents (lot L87).

Trois informations, sans question :

- S108 (G3-18) : votre décision du 16-17/12 sur les options remplace le plafond « sans que ce mois coûte jamais plus que … une seule formule plus haute » (décision de Claude du 14/12). Ce plafond disparaît donc.
- S158 (G3-76, G3-81) : la facture de l'année payée d'avance est « la facture d'un acompte, sans autre facture à la fin de l'année » (votre décision du 17/12). Aucune source officielle lue ne dispense de la facture de la prestation après une facture d'acompte. C'est d'abord une loi à relire ; si elle exige la facture de fin d'année, la question vous reviendra.
- S245 (G5-7) : la feuille de route met les tests de mutation de la caisse à l'étape 3 (votre décision du 09/11/2026). Votre décision du 11/11/2026 (« méthode rapide ») les a mis à l'étape 15 pour tout le code (historique git, commit 71a217ab) ; `organisation-du-travail.md` l. 18 la reprend, sans date. C'est donc un rangement : l'étape 3 se réécrit. Si vous voulez garder la mutation de la caisse à l'étape 3, dites-le.

## 4. Loi fausse : relue moi-même sur la source officielle

### S016 (G1-17) — confirmée fausse

- Problème : Pain et riz vendus en Guadeloupe, en Martinique et à La Réunion : la règle dit « 0 % », la loi dit « exonérés » (prix-et-tva.md l. 44 et l. 54).
- Source : Source relue le 19/12/2026 : https://bofip.impots.gouv.fr/doctrine/BOI-TVA-GEO-20-20 (version en vigueur du 02/09/2026), § 65 : « Le pain et le riz sont exonérés de TVA en Guadeloupe, en Martinique et à La Réunion ».
- Où : `prix-et-tva.md` l. 44 (remplacer) ; `prix-et-tva.md` l. 54 (remplacer)
- Texte à écrire :

    prix-et-tva.md l. 44 devient :
          - Guadeloupe, Martinique et La Réunion : 8,5 %, 2,1 %, 1,75 % et 1,05 %.

    prix-et-tva.md l. 54 devient :
            - Guadeloupe, Martinique et La Réunion : 2,1 % pour tout plat, toute boisson sans alcool et tout produit alimentaire, sur place comme à emporter, hors ceux de la ligne suivante, le pain et le riz à emporter exonérés, avec leur motif imprimé (BOFiP, BOI-TVA-GEO-20-20, § 65 ; article du CIBS relu avant le code), 8,5 % pour l'alcool (L. 213-151, L. 213-165) ;

### S218 (G4-42, G4-43) — confirmée fausse

- Problème : Dates des déclarations de résultats BIC et BNC (« deuxième jour ouvré qui suit le 1er avril », fausse) et du solde de l'impôt sur les sociétés (règle générale sans le cas du 31 décembre) dans production-comptable-du-cabinet.md l. 33.
- Source : Source relue le 19/12/2026 : https://www.impots.gouv.fr/professionnel/resultat-imposable-limpot-sur-le-revenu-ir-ou-limpot-sur-les-societes (page modifiée le 23/04/2025) : BIC « au plus tard le 2e jour ouvré qui suit le 1er mai N+1 », BNC « au 2ème jour ouvré qui suit le 1er mai N+1 » ; solde de l'IS « le 15/05/N+1 en cas d'exercice clos le 31/12/N » et « le 15 du 4ème mois suivant la date de clôture de l'exercice si l'exercice est clos en cours d'année ».
- Où : `production-comptable-du-cabinet.md` l. 33 (remplacer)
- Texte à écrire :

    production-comptable-du-cabinet.md l. 33 devient :
      - Règles légales : liasse et déclaration de résultat de l'impôt sur les sociétés dans les trois mois de la clôture, le deuxième jour ouvré qui suit le 1er mai pour une clôture au 31 décembre (CGI, art. 223) ; déclarations de résultats des bénéfices industriels et commerciaux et des bénéfices non commerciaux, le deuxième jour ouvré qui suit le 1er mai, la date retenue étant celle du calendrier publié (art. 175) ; acomptes de l'impôt sur les sociétés les 15 mars, 15 juin, 15 septembre et 15 décembre, relevé de solde le 15 du quatrième mois qui suit la clôture, le 15 mai pour une clôture au 31 décembre ou sans clôture dans l'année (art. 1668) ; approbation et dépôt des comptes (voir « Comptabilité de la société », « Comptes annuels ») ; le délai de plus que l'administration accorde aux téléprocédures et le report d'une date qui tombe un samedi, un dimanche ou un jour férié se lisent au calendrier publié (mai 2027 : liasse au 04/05/2027, 19/05/2027 en téléprocédure ; relevé de solde au 18/05/2027).

Vérifiées et **non confirmées fausses** (donc classées « loi à relire ») :

- S017 (G1-17), le « 0 % » de la métropole et de la Corse : le taux zéro existe en métropole comme exonération qui ouvre droit à déduction (BOI-TVA-LIQ-10, version du 14/05/2025, § 1, https://bofip.impots.gouv.fr/doctrine/BOI-TVA-LIQ-10, lu le 19/12/2026) ; la règle n'est pas fausse, mais un 0 % doit toujours porter son fondement ; la Corse n'est pas lue.
- S154 (G3-70) : l'ajustement des plafonds de la franchise au prorata des jours d'activité est confirmé (BOI-TVA-DECLA-40-10-10, version du 01/07/2026, § 290, https://bofip.impots.gouv.fr/doctrine/BOI-TVA-DECLA-40-10-10, lu le 19/12/2026) ; la seconde affirmation du rapport ne l'est pas (§ 295).
- S018 (G1-18), manque confirmé : l'exonération des produits de première nécessité en Guadeloupe, Martinique et à La Réunion du 01/03/2025 au 31/12/2027 (BOI-TVA-GEO-20-20, version du 02/09/2026, § 67, lu le 19/12/2026) n'est dans aucune règle ; elle est en option a.

## 5. Lois à relire, par lot

Rien de ces lignes ne s'écrit avant la relecture sur Légifrance, le BOFiP ou un site de l'État. `source_loi` dit ce que le rapport a pu lire : `non-lue` (Légifrance refusé), `privee` (source privée seulement), `officielle` (lue en partie, un point reste à lire).

| Premier lot | Élément | Points | Source | Texte à relire |
|---|---|---|---|---|
| L02 | S288 | G5-68 | non-lue | Directive 2000/84/CE, art. 2, 3 et 6 ; décret n° 2017-292 ; heure de Saint-Pierre-et-Miquelon. Avant L02. |
| L05 | S171 | G3-90 | non-lue | CNIL, délibération n° 2021-122, § 8 ; décret n° 2019-341 (NIR) ; ordonnance n° 45-2138, art. 21. Avant L05, L80 et L47. |
| L10 | S010 | G1-10 | non-lue | CIBS (ancien CGI art. 297) sur les livraisons expédiées de Corse vers le continent et la vente « départ » avec attestation ; à relire avant L16 (calcul des ventes) et L10 (paramètres fiscaux). |
| L10 | S017 | G1-17 | officielle | BOI-TVA-CHAMP-20-60-10 (opérations au taux zéro) et les articles du CIBS sur les taux (L. 213-x) ; pour la Corse, BOI-TVA-GEO-10-10 (taux de la Corse) : un taux nul y existe-t-il ? Avant L16 (calcul des ventes) et L10. |
| L10 | S033 | G1-26 | non-lue | Code général des impôts de Saint-Martin, art. 251 à 254, 253, II, 4°, 257, 264, formulaire 46460 ; territoires-et-ventes-hors-de-france.md l. 21 à 33 et l. 88. Avant L10 et L16 ; source : site de la collectivité de Saint-Martin. |
| L10 | S072 | G2-33, G2-48, G3-67, G3-68 | officielle | Loi n° 2025-127 du 14/02/2025, art. 38, et CGI, art. 287 (version au 01/01/2027) : date d'effet du passage d'office au mensuel quand le seuil est dépassé. Avant L35 et L10. |
| L10 | S153 | G3-69 | officielle | Plafonds de la franchise des avocats, auteurs et artistes-interprètes (50 000 / 55 000 € et 35 000 / 38 500 €) : BOI-TVA-DECLA-40-20 et BOI-TVA-DECLA-40-30 ; les plafonds généraux sont justes (BOI-TVA-DECLA-40-10-10, version du 01/07/2026). Avant L10. |
| L10 | S154 | G3-70 | officielle | BOI-TVA-DECLA-40-10-10, § 290 et § 295 : l'ajustement au prorata des jours d'activité (sur 365 jours) est confirmé ; la deuxième affirmation du rapport n'est pas confirmée (§ 295 parle de la seconde année sans ajustement des plafonds). Relire avant L10. |
| L10 | S168 | G3-87 | non-lue | CGI, art. 293 F (option pour payer la TVA en franchise, durée) ; societe-et-etablissements.md l. 90. Avant L10. |
| L10 | S172 | G3-92 | non-lue | CGI, art. 256 C et ann. II (assujetti unique : entrée au 1er janvier) ; societe-et-etablissements.md l. 56. Avant L10. |
| L13 | S279 | G5-55 | non-lue | C. consom., L. 112-1 et arrêté du 16/11/1999 (prix à l'unité de mesure) ; catalogue.md l. 53 et l. 82. Avant L13 à L16. |
| L14 | S287 | G5-67 | non-lue | CGI, ann. II, art. 242 nonies A ; règlement (UE) n° 260/2012, art. 5 (compte bancaire d'un fournisseur). Avant L14 et L79. |
| L16 | S019 | G1-19 | non-lue | Taux de la Corse pour les ventes à emporter et les deux points à préciser du rapport (BOI-TVA-GEO-10-10 ; CIBS, articles des taux de la Corse). Avant L16 et L30 (restauration). |
| L16 | S028 | G1-26, G5-57 | non-lue | CPI, L. 311-4, R. 311-9 et R. 311-10 ; décision n° 23 de la commission de la copie privée du 12/01/2023 ; documents-de-vente.md l. 132 et catalogue.md. Avant L16. |
| L16 | S036 | G1-26 | non-lue | CGI art. 262, I, 2°, d ; CIBS, L. 213-12, 2° et L. 213-15 ; territoires-et-ventes-hors-de-france.md l. 101 à 113. Avant L16 et L21. |
| L16 | S278 | G5-54 | non-lue | C. consom., L. 112-1-1 (prix de référence d'une réduction) ; catalogue.md. Avant L16. |
| L16 | S280 | G5-56 | non-lue | Loi n° 81-766, art. 1 (prix du livre, réduction de 5 % au plus) ; catalogue.md l. 83. Avant L16. |
| L17 | S015 | G1-16, G1-26 | non-lue | CIBS, L. 213-77 et son arrêté (taux de change) ; règles de l'acquisition intracommunautaire et de l'autoliquidation à l'importation (achats-et-stock.md l. 102 à 106). Lot L17 (factures d'achat) et L35 (TVA de la société). |
| L17 | S037 | G1-26 | non-lue | CGI, ann. II, art. 207, VI ; CGI art. 273 septies D ; BOI-TVA-DED-60-30, § 20 à 70 ; achats-et-stock.md l. 79. Avant L17 et L78 (stock avancé). |
| L19 | S022 | G1-22 | privee | C. com., L. 442-5 (revente à perte, seuil et exceptions) : lu seulement sur une source secondaire. Avant L19 (inventaire d'ouverture et prix de vente). |
| L20 | S073 | G2-34, G2-36, G2-52 | privee | CIBS, L. 216-40 (ex-CGI art. 286, I, 3° bis) ; loi n° 2026-534 ; BOI-TVA-DECLA-30-10-30 (attestation ou certificat). Avant L20 (registre signé) et L26 (attestation). |
| L21 | S014 | G1-15, G1-14, G1-16, G2-35, G3-75, G5-46 | non-lue | CIBS, partie législative et réglementaire, pour chaque article cité dans les mentions des documents de vente (documents-de-vente.md, prix-et-tva.md, territoires-et-ventes-hors-de-france.md), des factures de PILIQI (abonnements.md l. 53 à 60, abonnements-formu… |
| L21 | S026 | G1-26, G5-52 | non-lue | C. consom., L. 211-2, L. 217-3, D. 211-6 et D. 211-7 ; documents-de-vente.md l. 136, catalogue.md (ticket). Avant L21 (factures) et L24 (caisse). |
| L21 | S027 | G1-26 | non-lue | Arrêté n° 83-50/A du 03/10/1983, version en vigueur ; documents-de-vente.md l. 134 et l. 135. Avant L21 et L24. |
| L21 | S030 | G1-26 | non-lue | Code de la commande publique, D. 2192-2, R. 2192-10 et R. 2192-11 ; documents-de-vente.md l. 46 à 49. Avant L21 et L39. |
| L22 | S023 | G1-23, G2-38 | officielle | CMF, D. 112-3 et L. 561-2 ; règlement (UE) 2024/1624, art. 80 (plafond de 10 000 € dès le 10/07/2027) et seuil d'identification de 3 000 € ; avant L22 (paiements), L24 (caisse) et L42 (livre de police). |
| L22 | S025 | G1-25 | officielle | C. consom., L. 214-1 à L. 214-4 (acomptes et arrhes) pour un paiement reçu hors devis ; avant L22 (paiements) et L25 (devis). |
| L22 | S074 | G2-37, G2-50 | privee | Code du travail, R. 3262-8 et R. 3262-10 et la loi récente sur les titres-restaurant (date d'effet). Avant L24 (caisse) et L22 (paiements). |
| L24 | S075 | G2-39 | non-lue | Texte qui fixe « plus de cinquante pièces » (paiement en pièces de monnaie : règlement (UE) n° 1210/2010 ou CMF) ; avant L24. |
| L25 | S029 | G1-26, G5-60 | non-lue | C. consom., L. 221-1, L. 221-3, L. 221-9, L. 221-10, L. 221-14, L. 221-18, L. 221-19, L. 221-21, L. 221-25, L. 221-28, D. 221-5 ; arrêté du 24/01/2017 (dépannage) ; devis.md. Avant L25 (devis). |
| L25 | S032 | G1-26 | non-lue | Code civil, art. 1359, et décret n° 80-533 (seuil de 1 500 €) ; devis.md l. 54. Avant L25. |
| L28 | S286 | G5-66 | non-lue | BOI-CF-COM-10-10-30, § 260 (fichier servi avec relecture des droits) ; developpement.md l. 131. Avant L28. |
| L29 | S086 | G2-50, G5-59 | non-lue | CGI, art. 1727 et 1728 ; tableau-de-bord.md l. 46. Avant L29 et L35. |
| L29 | S281 | G5-58 | non-lue | C. com., L. 123-12 (inventaire au moins une fois tous les douze mois) ; tableau-de-bord.md l. 21. Avant L29. |
| L31 | S024 | G1-24, G5-48, G5-49 | privee | CGCT, L. 2333-26 à L. 2333-47 (dont L. 2333-38) et R. 2333-43 ; avant L31 (hébergement et taxe de séjour). |
| L31 | S034 | G1-26 | non-lue | Codes des contributions de Saint-Barthélemy et de Saint-Pierre-et-Miquelon ; territoires-et-ventes-hors-de-france.md l. 38. Avant L31. |
| L32 | S020 | G1-20 | officielle | BOI-TVA-LIQ-30-20-90, § 170 (travaux dans un logement : attestation et cas cités). Avant L32 (chantiers). |
| L32 | S031 | G1-26 | non-lue | Code des assurances, L. 243-2 et A. 243-3 ; hebergement-chantiers-location.md l. 91 à 94. Avant L32 (chantiers). |
| L34 | S077 | G2-41 | officielle | CGI, ann. IV, art. 28-00 A (plafond de 73 € TTC des cadeaux) ; la correction « toutes natures confondues » s'appuie sur BOI-TVA-DED-30-30-50, § 90 et 100. Avant L34 (charges). |
| L34 | S085 | G2-50 | non-lue | CGI, ann. II, art. 207, 208, 242-0 E, 242-0 G ; CIBS, L. 223-12 à L. 223-16 et L. 226-7 ; BOI-TVA-DED-30-30-20. Avant L34 et L35. |
| L34 | S289 | G5-69 | non-lue | CGI, ann. IV, art. 6 B ; BOI-BAREME-000001 (barème kilométrique, +20 % pour un véhicule 100 % électrique). Avant L34. |
| L35 | S061 | G2-21 | non-lue | CGI, art. 287 et ann. II, art. 242-0 et suivants : dépôt au trimestriel d'une société à l'exercice décalé, mois entre la clôture et le trimestre suivant. Avant L35 (TVA de la société). |
| L35 | S092 | G2-56, G2-50 | non-lue | Notice de la CA3 (formulaire 3310-CA3, notice n° 50449#29, millésime 2027) ; CGI art. 287, 1 ; declaration-de-tva.md l. 74. Avant L35 et L60. |
| L37 | S083 | G2-47, G2-55, G4-50 | officielle | LPF, A. 47 A-1 ; BOI-CF-IOR-60-40-20 (dont § 410). Avant L37 et L65. |
| L38 | S080 | G2-44, G3-74 | officielle | CGI, art. 1737 et 1788 D (amendes) ; décret n° 2022-1299 (taille de l'entreprise) ; avant L38 à L41. |
| L42 | S087 | G2-50, G3-91 | non-lue | Code pénal, R. 321-1 à R. 321-12, R. 633-1, R. 633-2, R. 635-4 ; societe-et-etablissements.md l. 104 et livre-de-police-et-occasion.md. Avant L42. |
| L42 | S162 | G3-80 | non-lue | Code monétaire et financier et CGI ann. IV art. 56 J et suivants (registre des métaux précieux) ; activites-et-limites.md l. 46. Avant L42. |
| L43 | S088 | G2-50 | non-lue | BOI-TVA-SECT-90-20-20 ; livre-de-police-et-occasion.md. Avant L43 et L44. |
| L45 | S035 | G1-26 | non-lue | CIBS, L. 232-16 (et ancien CGI art. 258 A) ; territoires-et-ventes-hors-de-france.md l. 70 à 74. Avant L45 (guichet unique OSS). |
| L46 | S230 | G4-56 | non-lue | Renvois R. 221-3 (C. com.) et L. 561-46 (CMF), non relus. Avant L46 et L47. |
| L46 | S232 | G4-58 | non-lue | Décret n° 2012-432, art. 147, 148, 151, 151-2, 151-3, 154 4°, 163 et 168 ; arrêté qui agrée la norme NP 2300 (à citer dans la règle) ; C. trav., L. 3243-2 ; CGI, art. 99. Avant L46, L47, L71 et L76. |
| L47 | S228 | G4-54 | non-lue | CMF, L. 561-12 ; règlement (UE) 2024/1624, art. 77 (conservation des pièces de la vigilance). Avant L47 (équipe du cabinet). |
| L54 | S082 | G2-46, G4-58 | non-lue | Règlement ANC n° 2014-03 (PCG) à jour, articles cités dans comptabilite.md et production-comptable-du-cabinet.md l. 19. Avant le lot de la comptabilité de la société et L54. |
| L68 | S229 | G4-55 | non-lue | C. com., L. 223-26, L. 223-27, L. 223-31, L. 225-100, L. 227-1, L. 227-9 (approbation des comptes). Avant L68. |
| L71 | S220 | G4-45 | non-lue | CSS, R. 133-14 et R. 243-6 : la DSN « néant » d'un mois sans salarié (point non relu). Avant L71 (social et paie). |
| L72 | S223 | G4-48 | non-lue | CGI, art. 117 quater, 242 ter et 1671 C (déclaration 2777 et IFU) : délai juste, le reste non relu. Avant L72 (juridique) et L74. |
| L72 | S224 | G4-49 | non-lue | CSS, L. 136-3 et L. 131-6 (dividendes d'un dirigeant travailleur indépendant au-delà de 10 %). Avant L72 et L74. |
| L80 | S170 | G3-89, G4-58 | non-lue | Règlement (UE) 2016/679, art. 28 ; décision d'exécution (UE) 2021/915 (clauses types) ; donnees-personnelles.md et equipe-du-cabinet.md l. 61. Avant L80. |
| L82 | S268 | G5-36, G5-61 | non-lue | C. com., L. 441-9, I et L. 441-10 ; integrations-et-paiement-en-ligne.md. Avant L82. |
| L82 | S282 | G5-62 | non-lue | CMF, L. 314-1, III, 7°, et L. 521-2 ; directive (UE) 2015/2366, art. 3, j. Avant L82. |
| L82 | S283 | G5-63 | non-lue | CMF, L. 112-12 ; directive (UE) 2015/2366, art. 62, § 4 (frais sur un moyen de paiement). Avant L82. |
| L82 | S284 | G5-64 | non-lue | CMF, L. 133-24 (contestation sous treize mois) et règles de conservation des données de carte. Avant L82. |
| L83 | S156 | G3-72 | non-lue | CGI, art. 294 (Guyane et Mayotte hors du champ de la TVA) et taux de 8,5 % dû par l'éditeur sur ses factures aux sociétés des DOM ; abonnements.md l. 60 et abonnements-formules.md l. 58. Avant L83. |
| L83 | S158 | G3-76, G3-81 | non-lue | CGI, art. 289, I, 1, c (facture des acomptes) et BOI-TVA-DECLA-30-20-10 ; CIBS à venir. Avant L83 (abonnements). Si la loi exige la facture de la prestation, la ligne de l'éditeur change : question à lui soumettre. |
| L83 | S159 | G3-77 | non-lue | CGI, art. 242 nonies A, ann. II (mentions des factures), et C. com., L. 441-9 ; abonnements.md l. 57. Avant L83. |
| L83 | S169 | G3-88 | non-lue | C. civ., art. 1119, 1127-1 à 1127-3, 1165, 1171, 1211, 1219, 1220, 1224 à 1226, 1229 ; C. com., L. 441-1, L. 441-9, L. 442-1, L. 123-22 ; CMF, L. 133-24, L. 133-25-1 ; LPF, L. 102 B. Avant L83, avec l'accord sur le prestataire d'encaissement. |
| L84 | S167 | G3-86 | non-lue | Directive (UE) 2022/2555 (NIS 2) et sa loi de transposition ; administration-de-l-editeur.md l. 72. Avant L84 et L87. |
| L88 | S276 | G5-50 | non-lue | Loi n° 2004-575, art. 1-1 et 19 (mentions légales du site) ; ecrans.md l. 41. Avant L88. |
| comptabilité de la société (lot à créer) | S089 | G2-50 | non-lue | C. com., D. 123-200 ; comptabilite.md. Avant le lot de la comptabilité de la société. |

## 6. Taille des fichiers après la passe (`LC_ALL=C.UTF-8 wc -m`)

Estimation : taille d'aujourd'hui, plus les textes ajoutés et consolidés, moins les lignes supprimées. « Passe » compte les options a et les lois fausses ; « tout » ajoute les lois à relire et les questions, si leur option a est retenue.

| Fichier | Aujourd'hui | Après la passe | Avec tout | Éléments |
|---|---|---|---|---|
| `comptabilite.md` | 36491 | 40416 **> 40 000** | 40645 | 17 |
| `prix-et-tva.md` | 38423 | 40183 **> 40 000** | 40487 | 18 |
| `caisse-et-clotures.md` | 37294 | 38697 (proche) | 38851 | 14 |
| `developpement.md` | 38393 | 37192 (proche) | 37339 | 7 |
| `achats-et-stock.md` | 37823 | 37185 (proche) | 37573 | 5 |
| `charges-et-tva.md` | 34799 | 35337 | 35591 | 7 |
| `facture-electronique.md` | 34713 | 34496 | 34696 | 2 |

- **Au-dessus de 40 000** : `comptabilite.md` et `prix-et-tva.md`. Chacun se partage en deux pendant la passe (règle de `CLAUDE.md`), le tableau et les `paths` mis à jour : pour `comptabilite.md`, par exemple, « Écritures générées » et la clôture dans un fichier de suite ; pour `prix-et-tva.md`, la restauration et les remises.
- Proches (plus de 37 000) : `caisse-et-clotures.md`, `developpement.md`, `achats-et-stock.md` ; à remesurer après la passe.
- `api-et-webhooks.md` (17 086 aujourd'hui) tombe à une seule ligne avec S250 (API refusée).

## 7. Thèmes qu'aucun lot du plan ne code

Le plan des lots (cahier, 08/12/2026) n'est plus tenu (G5-11, G5-24). Thèmes des règles qu'aucun lot ne couvre (G5-24, G5-25, G5-26, et ma recherche des noms de fichiers et des mots dans le plan) :

| Thème | Fichier de règles |
|---|---|
| Tables de totaux et vérification de chaque nuit | `developpement.md` (« Vitesse ») |
| Comptabilité générale de la société (journaux, écritures générées, clôture, comptes annuels, FEC) | `comptabilite.md` |
| Quatre formules, options, factures comptées, paiement à l'année (L83 à réécrire) | `abonnements-formules.md` |
| Compte Stripe de la société, QP1 à QP3 (L82 à réécrire) | `integrations-et-paiement-en-ligne.md` |
| Factures répétées (QL1), bon de livraison (QL7) | `documents-de-vente.md`, `demandes-repetees.md` |
| Déclinaisons par modèle (QL2), remise de fidélité (QL8) | `catalogue.md` |
| Rapprochement des achats et de la banque (QL3) | `comptabilite.md` |
| Commandes aux fournisseurs (QL4) | `achats-et-stock.md` |
| Barème kilométrique et notes de frais (QL6) | `charges-et-tva.md`, `outillage.md` |
| Pages d'aide (QL9) et « Écrire à l'éditeur » (QL10) | `ecrans.md` |
| Compteurs des listes (décision de Claude du 19/12/2026) | `ecrans.md` l. 106 |
| Page de l'état du service, hébergement Scaleway, test de restauration trimestriel | `outillage.md` |
| Passage sous faketime aux changements d'heure et d'année | `outillage.md` |
| Rapports exportables (aucune règle, G5-27) | `tableau-de-bord.md` |
| Réservation non honorée | `hebergement-chantiers-location.md` |
| Éco-contribution et copie privée | `prix-et-tva.md`, `documents-de-vente.md` |
| Garantie légale de conformité sur le ticket | `documents-de-vente.md`, `catalogue.md` |
| Devis signé hors de l'établissement et rétractation | `devis.md` |
| Registre des métaux précieux et fiche individuelle de police | `activites-et-limites.md` |
| Procédures à l'écran de l'éditeur | `administration-de-l-editeur.md` |
| Retrait du lot L81 (API refusée) | plan, partie 4 |

Hors `organisation-du-travail.md`, sept fichiers de règles ne sont nommés nulle part dans le plan : `abonnements-formules.md`, `activites-et-limites.md`, `cabinet-hors-des-etablissements.md`, `demandes-repetees.md`, `devis.md`, `livre-de-police-et-occasion.md`, `prix-et-tva-des-achats.md` (certains de leurs thèmes sont dans un lot sous un autre nom : devis L25, livre de police L42 à L44, achats L17 et L18). Le plan des lots n'est pas réécrit ici ; S249 (G5-11) propose un relevé des lots avant le code.

## 8. Numéros de ligne cités

Chaque renvoi « fichier l. N » des rapports a été comparé au fichier d'aujourd'hui (774 couples fichier et ligne différents) : une citation entre guillemets est cherchée dans la ligne ; sans citation, les mots du rapport autour du renvoi sont cherchés dans la ligne et ses voisines ; environ 150 cas douteux ont été relus à la main (`sed -n 'Np'`). La plupart des doutes venaient de mon outil, qui rattachait un numéro au mauvais fichier ; ils sont corrigés dans `fichiers`.

Erreurs réelles :

- **G3-57** : `connexion-et-securite.md` l. 27 citée pour « la même réponse, au même délai » ; cette phrase est à la **l. 26** (la l. 27 dit « Une seule réponse, qui ne révèle rien »). Corrigé dans S143.
- **Dans les règles** (trouvé par G1-30) : `achats-et-stock.md` l. 119 renvoie à `paiements-et-avoirs.md` l. 104, qui n'existe pas (89 lignes) ; la bonne ligne est `demandes-repetees.md` l. 28. Corrigé par S003.

Tous les autres numéros cités sont justes (`verif_lignes` : `ok`).

## 9. Choix faits en regroupant

Quand deux rapports proposaient une option a différente pour le même problème :

- S129 — G4-14 contre G3-43 (abonnement d'un cabinet) : G4-14, parce que `abonnements-formules.md` l. 27 et l. 50 comptent les établissements d'un cabinet comme ceux de toute société ; G3-43 les retirait sans décision. G3-43 devient l'option b.
- S142 — G4-29 contre G3-56 (double authentification de l'expert-comptable déclaré) : G4-29, qui garde votre décision du 10/12/2026 (obligatoire pour le propriétaire, les administrateurs et les comptes d'un cabinet) et écrit seulement le parcours ; G3-56 la rendait obligatoire pour lui, ce qui vous reviendrait. G3-56 devient l'option b.
- S140 — G4-30 contre G3-54 (fin du lien à une baisse) : G4-30, qui dit l'heure (00:00 du jour où la baisse prend effet, au calendrier du siège), la transaction et tous les effets. G3-54 devient l'option b.
- S095 — G4-1 et G3-2 (invitation sans la Complète) : les deux décrivent le même parcours ; le texte de G4-1 est pris (plus précis sur la transaction et la fin de l'invitation), complété de l'« À faire » et de la demande de rattachement hors de la Complète, que seul G3-2 écrit. L'option b (la Complète seule à l'invitation) vient de G3-2.
- S173 — G3-93 contre G4-19 (« Elle remplace … ») : G3-93 : les lignes remplacées se réécrivent à leur place et les renvois par numéro disparaissent ; G4-19 voulait ajouter d'autres « Elle remplace cabinets.md l. N ».
- S016 et S017 — G1-17 coupé en deux : le pain et le riz des DOM (faux, confirmé) d'un côté ; le « 0 % » de la métropole et de la Corse (à relire) de l'autre. Pour la métropole, j'ai inversé les options de G1-17 : son option b (garder le 0 %, toujours avec son fondement, la base refusant un 0 % sans fondement) devient l'option a, parce que le taux zéro existe en métropole (BOI-TVA-LIQ-10, § 1, lu le 19/12/2026) ; son option a (retirer 0 % des listes) devient l'option b. Les deux attendent la relecture.
- S014 — CIBS (G1-14, G1-15, G1-16, G2-35, G3-75, G5-46) : un seul élément : l'entrée en vigueur est juste, les numéros d'articles imprimés sont à relire avant L21 et L83, dans un tableau daté « Mentions et articles ».

Rangement et non question : une ligne ancienne qui contredit une décision plus récente de l'éditeur s'enlève sans lui demander (API refusée et Stripe accepté le 15/12/2026 : S250, S251, S252 ; listes lues par pages de la base, décision « Vitesse » du 09/12/2026 : S240 ; graphiques lus une fois : S241).

