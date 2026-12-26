# Écrire les réponses de l'éditeur du 19/12/2026 dans les règles

Source : `reponses-editeur.md` (même dossier). Fichiers à changer : `consolidation/nouveau/*.md` et leurs journaux (`consolidation/journal/<f>.json`), au format de la consolidation (voir `consolidation/consignes-consolidation.md` et `relecture/consignes-passe-finale.md`). `consolidation/verifier.py` doit rester à 0 erreur.

Mentions :
- ce que l'éditeur a dit : « (décision de l'éditeur du 19/12/2026, Sxxx) ». Elle remplace « décision de Claude, option recommandée, 19/12/2026, Sxxx, question posée à l'éditeur » sur les mêmes lignes ;
- ce que Claude en tire : « (décision de Claude, option recommandée, 19/12/2026, Sxxx, question posée à l'éditeur) ».

## 1. S094 : société effacée réinscrite (confirmée)
Partout où S094 porte « décision de Claude, option recommandée, 19/12/2026, S094, question posée à l'éditeur » : écrire « décision de l'éditeur du 19/12/2026, S094 ». Le texte de la règle ne change pas.
Fichiers : abonnements.md (Réactivation), inscription-et-verification.md (2 lignes), isolation-et-lectures.md, societe-et-etablissements.md.

## 3. S100 : résiliation avant la fin de l'année payée (confirmée)
Faire de même dans abonnements.md (« La société résilie à tout moment ») et abonnements-formules.md (« Paiement chaque mois ou à l'année »). Le texte de la règle ne change pas.

## 4. S103 : aucun jour de suspension ne compte
Décision de l'éditeur : « Non, une fois suspendu alors tout s'arrête. »
- abonnements.md, les lignes « pour un établissement en plus, un jour compte » et « pour la formule, les comptes et les factures en plus » : retirer « hors une suspension par l'éditeur pour faute ». Aucun jour de suspension ne compte, quel que soit le motif : impayé, faute ou autre motif.
- abonnements.md, « suspension par l'éditeur, de la société ou d'un seul établissement », et administration-de-l-editeur.md, « Seul l'éditeur la lève » :
  - chaque mois, aucun jour de suspension par l'éditeur ne compte, quel que soit le motif, pour la société ou pour le seul établissement suspendu ;
  - les autres établissements restent comptés ;
  - à l'année, le remboursement par un avoir, à la levée, des jours entiers payés et non servis vaut seulement pour une suspension sans faute (décision de l'éditeur du 17/12/2026, gardée) ;
  - une suspension pour faute, comme une suspension pour impayé, ne se rembourse pas à l'année. Le motif « faute » sert désormais seulement à cela.
- abonnements-formules.md, « À l'année, rien n'est remboursé quand… » : ajouter « ou est suspendue pour faute » à côté de « suspendue pour impayé ».
- Mention : « (décision de l'éditeur du 19/12/2026, S103) » pour « aucun jour ne compte ». Pour « à l'année, pas de remboursement d'une suspension pour faute » : « (décision de Claude, option recommandée, 19/12/2026, S103, question posée à l'éditeur) ».
- Point 19 d'`a-faire-apres-relectures.md` (A-Q1, « une suspension sans faute retire l'établissement dès le jour même ») : il vaut maintenant pour toute suspension, quel que soit le motif.

## 5. S138 : comptes du forfait
Décision de l'éditeur : « Le propriétaire ne compte pas car c'est son compte, le reste tout compte, un établissement fermé ou cédé ne compte pas, donc ce qui compte c'est ce qui est actif. »
abonnements-formules.md, « Comptes du forfait » et la ligne qui suit :
- le compte du propriétaire ne compte jamais. Les comptes compris (1, 2 ou 3) sont en plus de lui. Le dire aussi à la ligne des quatre formules : « 1 compte compris, en plus de celui du propriétaire » ;
- un compte compte un jour où il est actif, à un moment de ce jour. Ne comptent pas : un compte suspendu, un compte retiré, ni un compte de membre dont tous les établissements sont, ce jour-là, fermés (temporairement ou pour cessation) ou cédés ;
- les administrateurs comptent ;
- une personne qui a deux comptes compte deux fois ;
- le reste ne change pas : ni poste reconnu, ni cabinet lié, ni expert-comptable déclaré, ni opérateur ; le nombre ne descend jamais sous les comptes compris ; l'alerte « Un compte de plus » ;
- retirer « ceux d'un établissement fermé temporairement comptent » ;
- mention : « (décision de l'éditeur du 19/12/2026, S138) ». Pour les comptes dont tous les établissements sont fermés, et pour le compte suspendu : « (décision de Claude, option recommandée, 19/12/2026, S138, question posée à l'éditeur) ».
Chercher dans tous les fichiers « propriétaire et chaque compte », « comptes du forfait », « comptes compris » et les accorder : tableau-de-bord.md, comptes-et-equipe.md, administration-de-l-editeur.md, ecrans.md.

## 2. S097 : factures en plus, et factures à l'année
Décision de l'éditeur, qui confirme l'option a :
- 20 factures comprises ;
- des factures en plus, ajoutées au forfait, à 0,20 € HT chacune ;
- chaque facture faite dans le mois au-delà de celles du forfait, à 0,30 € HT.
abonnements-formules.md, « Options » : la mention de S097 devient « décision de l'éditeur du 19/12/2026, S097 ». Le texte ne change pas.
Piste de l'éditeur (« ou peut-être ») : à l'année, les factures se comptent sur l'année. Option a de Claude, à appliquer :
- à l'année, le nombre de factures comprises et choisies se compte sur l'année payée : douze fois le nombre du mois (240 sans l'option, 1 200 pour 100 par mois). Chaque facture comptée s'en déduit, quel que soit le mois de l'année payée ;
- au-delà du nombre de l'année, chaque facture coûte 0,30 € HT, sans remise. Elle est comptée à la fin du mois où elle est faite et facturée le 1er du mois suivant ;
- monter le nombre en cours d'année, ou passer de chaque mois à l'année, ajoute au nombre de l'année : (nouveau nombre du mois − ancien) × 12 × jours qui restent de l'année ÷ jours de l'année, arrondi à la facture entière du dessus. Il se paie pour les jours qui restent, avec ses 15 % de moins ;
- baisser le nombre prend effet à la fin de l'année payée (règle actuelle) ;
- les alertes (« nombre de factures proche », « au-delà du nombre », l'« À faire ») lisent, à l'année, le nombre de l'année et ce qui en reste ;
- une résiliation plus tôt arrête le compte ce jour-là, sans remboursement.
Mention : « (décision de Claude, option recommandée, 19/12/2026, S097, piste de l'éditeur du 19/12/2026, question posée à l'éditeur) ».
Lignes à changer :
- abonnements-formules.md : « Paiement chaque mois ou à l'année », où la fin « les factures au-delà restent à 0,30 € HT, comptées et payées chaque mois, sans remise » devient la règle ci-dessus ;
- les lignes des factures comptées et des alertes ;
- abonnements.md : facture de l'année et facture du 1er du mois ;
- les tables de totaux de developpement.md, s'il en nomme une pour ce compte.

## 6. S067 : micro-entrepreneur
Voir `micro-note.md` (recherche de la loi). Écrire ses règles proposées.

## 8. S257 : Stripe Connect
Voir `stripe-connect-note.md` (recherche de la documentation de Stripe). Écrire ses règles proposées. Elles remplacent la Q1 de la relecture B (unicités de `comptes_paiement_en_ligne`).

## 7 et 9. S256 et S264
- S256 (Filament) : sans réponse. La règle reste telle quelle, question ouverte.
- S264 (page d'état) : « Je ne sais pas encore ». Rien ne change ; la question reste posée.

## Relecture B : questions ouvertes
- B-Q2 (`lignes_a_lettrer`, table de la société) : appliquer l'option a si developpement.md ne l'a pas déjà fait.
- B-Q3 : c'est S256, ci-dessus.

## Suite de la passe finale (points laissés)
- **Point 19, à revoir avec S103** : « tout s'arrête ». Aucun jour de suspension ne compte, ni pour la société ni pour un établissement, quel que soit le motif. Dans « Établissements du forfait » et « Jour compté », un établissement suspendu, avec ou sans faute, n'est ce jour-là ni compris ni en plus ; la phrase « suspendu pour faute, il garde sa place » tombe. Seul le remboursement à l'année distingue encore la faute : il ne vaut que sans faute.
- **developpement.md, « dépôts nouveaux »** : texte de la passe finale (son compte rendu, « Pour le groupe B ») :
  « … pour les seuls dépôts ni utilisés ni retirés, chaque compte du cabinet ne comptant que ceux qu'il lit : ceux qui répondent à une demande qu'il lit (une demande « Paie » pour le gestionnaire de paie et le signataire seuls), et, sous le partage « justificatifs déposés », ceux faits hors d'une demande (voir `isolation-cabinets.md`, « selon les partages que le client accorde ») ; un dépôt vise sa demande par (cabinet_id, lien_id, demande_id) ».
  Vérifier aussi que la table des demandes, côté cabinet, porte `lien_id` et l'unicité (societe_id, lien_id, id).
- **B-Q2, `lignes_a_lettrer`** : option a. C'est une table de la société, ou du cabinet pour un dossier (`BelongsToSociete`). Le dossier est visé par (societe_id, dossier_id), et `app:verifier-isolation` la contrôle. La nommer ainsi dans developpement.md, là où la règle des tables de totaux la laisse sans exception. Mention : « (décision de Claude, option recommandée, 19/12/2026, question posée à l'éditeur, B-Q2) ».
- **Risque 3 de la passe finale, DOM en franchise en base** : option a. La franchise prime. Un établissement en franchise en base ne facture aucune TVA et porte la mention de l'article 293 B ; les motifs d'office des DOM ne s'appliquent pas à ses ventes. Mention avec S016, question posée.
- **Risque 5, déclaration notée en « Tenue hors de PILIQI »** : option a. Aucune écriture ne naît, puisque personne ne tient la comptabilité dans PILIQI. L'écart s'affiche seulement sur la déclaration notée. Mention avec S054 et S065, question posée.
- **Risque 6, « fermé » pour un cabinet** : remplacer « fermé » par les états que les règles définissent vraiment (par exemple résiliée, révoquée, effacée), ou définir le mot là où il sert. Mention avec S205, question posée.
