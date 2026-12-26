# W30 · lot 2 · réponses au tour 2 de la relecture

Les huit défauts de la relecture du tour 2 sont numérotés ici T2-1 à T2-8, dans l'ordre de sa liste ; ce sont V1 à V8 de `verification-tour1.md`. Tous sont non bloquants. Chacun est corrigé dans `proposition.json`, `questions-lot2.md` et `proposition.md`. La copie d'avant est dans `avant-correction-tour2/`.

Aucun défaut n'est jugé faux. Trois corrections prennent l'une des voies offertes, ou une forme voisine de celle qui était proposée (T2-2, T2-4 et T2-5). La première partie en donne la preuve, la seconde dit ce qui est fait pour chaque défaut.

## Contrôle et tailles

- `python3 -I outils/controle.py proposition.json` répond « AUCUNE ERREUR » (sortie dans `travail/sortie-controle-tour2.txt`).
- La proposition garde ses 87 entrées. Chaque correction tient dans une entrée qui existait déjà, et `couverture-lot2.tsv` ne change donc pas.
- Tailles après le lot, mesurées par `len()` :

  | Fichier | Avant le tour 2 | Après le tour 2 |
  |---|---|---|
  | `cabinets.md` | 39 969 | 39 989 |
  | `cabinets-suite.md` | 18 503 | 20 425 |
  | `tables-de-la-base-suite.md` | 11 536 | 14 111 |
  | `isolation-cabinets.md` | 32 652 | 33 235 |
  | `equipe-du-cabinet.md` | 30 771 | 30 806 |
  | `production-comptable-du-cabinet.md` | 20 975 | 21 057 |
  | `catalogue.md` | 32 413 | 32 458 |
  | `nouveau-piliqi.md` | 18 627 | 18 844 |
  | `CLAUDE.md` | 24 229 | 24 251 |

- `vitesse-et-tables-de-totaux.md` (39 907) ne change pas. Sa l. 19 renvoie à « Tables de la base, suite », où le contrôle de nuit est maintenant exact.
- **Pour refaire les corrections**, depuis la copie d'avant :
  1. `travail/corriger_tour2.py` ;
  2. `travail/corriger_questions_tour2.py` ;
  3. `travail/corriger_textes_tour2.py` ;
  4. `travail/ecrire_proposition_md.py travail/sortie-controle-tour2.txt`, qui lit aussi `travail/textes_tour2.py`.

  Relancer un script d'un tour précédent perdrait ces corrections.

## Preuves des corrections qui prennent l'une des voies offertes

### T2-2 · Contexte du verrou du dossier : la politique de la société du cabinet, pas une fonction nouvelle

La correction offrait deux voies : la politique de la société du cabinet, que porte le contexte d'un établissement, ou une fonction de verrou du dossier, nommée. C'est la première qui est écrite.

- **Le niveau du dossier.** Le dossier est une table de niveau Cabinet, c'est-à-dire une table de société (`tables-de-la-base.md` l. 34 et 39).
- **Le contexte d'un établissement.** Il porte la société active (l. 125). Les politiques d'une table de société sont celles de « la société […] où écrire » (l. 120-121).
- **La portée du verrou.** Une ligne « de sa propre portée » se verrouille par la politique du compte (l. 166). La fonction de la l. 167 est réservée à une ligne d'une autre portée, comme le lien.
- **La fin décidée du côté du client.** Elle écrit déjà le dossier « depuis le contexte du cabinet » (`isolation-cabinets.md` l. 77). Aucune ligne nouvelle de lecture permise n'est donc nécessaire.

Le seul piège était le niveau. Le dossier porte un établissement de facturation, et pourrait donc passer pour une table de niveau « Société et établissement », lisible dans les seuls établissements lisibles. Un geste sur une fiche d'un ancien établissement de facturation ne verrouillerait alors aucune ligne. La règle le ferme de trois façons :

- elle dit que le dossier est « de niveau Cabinet » ;
- elle dit que son établissement de facturation ne limite ni sa lecture ni son verrou ;
- elle le teste.

L'ordre s'écrit une fois, dans « Verrous d'un dossier » : société cliente, société du cabinet, lien, dossier, et plusieurs dossiers par `id` croissant. La garde, « Lectures de la fin du lien » et « Verrous du départ » y renvoient. L'ordre des dossiers est ajouté parce que la fermeture, la réouverture, la levée et la réactivation verrouillent chacune plusieurs dossiers. Sans ordre fixé, deux de ces gestes s'interbloqueraient.

### T2-4 · La part rendue après la reliaison : gardée dans le montant à régler du dossier

La correction demandait que la part rendue notée reste dans l'« À faire » jusqu'à son avoir d'acompte, « lue sur l'index partiel des acomptes de la l. 23 ». Elle y reste, et c'est bien cet index qui la lit, mais à la reliaison, pour la remettre dans le montant à régler du dossier. L'« À faire » la lit ensuite, comme avant, sur l'index (societe_id) des seuls dossiers au montant non nul.

Lire l'« À faire » directement sur l'index des acomptes aurait trois défauts :

- **Il lirait trop.** L'index (etablissement_id, client_id) WHERE reste non imputé > part gardée porte toutes les provisions non imputées de tous les clients liés. Une liste de tout le cabinet le parcourrait en entier dans chaque établissement, puis filtrerait sur la note. Elle lirait plus qu'elle ne montre, contre `vitesse-et-tables-de-totaux.md` (« aucun écran ne lit plus que ce qu'il montre »).
- **Il compterait deux fois.** La part rendue d'un dossier au lien terminé est déjà dans son montant, et l'« À faire » la montrerait une seconde fois.
- **Il faudrait un index de plus**, filtré sur la note.

Le montant d'un dossier lié se limite donc à ses parts rendues notées qui attendent leur avoir d'acompte. Il est nul sans elles. Trois lectures s'accordent avec cette forme :

- la contrainte nommée, qui ne demande que « positive ou nulle » ;
- le contrôle de nuit, qui compare chaque dossier à ces documents ;
- `isolation-cabinets.md` l. 40, dont l'« À faire » lit « le seul montant que le dossier en garde ».

### T2-5 · QW30-12 : la question est récrite, la règle de la fin du lien ne change pas

La correction offrait deux voies : récrire la question, ou ajouter à la confirmation de la fin du lien que le cabinet transmet le reste hors de PILIQI. C'est la question qui est récrite. L'autre voie y devient l'option c, posée à l'éditeur et non écrite, parce qu'elle touche le droit d'un tiers, le cabinet.

Ajouter cette phrase ferait promettre par PILIQI, à chaque fin d'un lien, une remise que le cabinet peut légalement retenir. Le décret n° 2012-432, art. 168, prévoit en effet la « rétention des travaux effectués faute de paiement des honoraires », après information du président du conseil régional de l'ordre (texte relu dans le recueil de l'Ordre, `dl/oec-recueil.txt`). `cabinets.md` l. 71 renvoie déjà cette rétention hors de PILIQI.

La question décrit maintenant exactement les règles :

- la confirmation de la fin du lien (`cabinets.md` l. 69) dit seulement ce que chacun garde ;
- seul le message du départ (`cabinets-suite.md`, « Départ d'un cabinet ») parle de ce que le cabinet transmet hors de PILIQI.

Aucune règle n'est ajoutée. QW30-12 a maintenant trois options : a, écrite en attendant ; b, la remise dans PILIQI après la fin du lien ; c, la phrase ajoutée à la confirmation de la fin du lien, avec la raison de l'art. 168.

## Les huit corrections, une par une

- **T2-1 · Contrôle de nuit du montant à régler : fait** (`tables-de-la-base-suite.md`, « Lectures de la fin du lien »).
  - **Un seul prédicat.** Ne comptent que les établissements du cabinet qui ne sont pas fermés, temporairement, pour cessation ou pour cession. Un établissement cédé est « fermé pour cession » (`societe-et-etablissements.md` l. 107). La suspension seule d'un établissement n'en retire rien. Un établissement suspendu par l'éditeur se ferme encore sans se rouvrir (`administration-de-l-editeur.md` l. 57-58) : il ne peut donc pas être soustrait deux fois.
  - **La réouverture** remet, relu dans les documents de ce seul établissement, ce que la fermeture avait retiré. Celui qui rouvre peut ne pas lire les autres établissements du cabinet.
  - **La levée de la suspension et la réactivation** recalculent le montant depuis les documents, dans leur transaction et depuis le contexte du cabinet.
  - **Le départ et la révocation** mettent à zéro tous les dossiers, ceux dont le lien a fini plus tôt compris, un dossier par transaction, dans la tâche qui les applique (aussi dans « Verrous du départ »). La radiation n'y entre pas, puisque la société du cabinet n'est pas en lecture seule.
  - **Société du cabinet en lecture seule.** Tant qu'elle l'est, ni le contrôle de nuit ni l'« À faire » ne lisent la colonne.
  - **Chaque geste** verrouille d'abord les dossiers qu'il touche, puis relit l'état de l'établissement et du dossier. La fermeture et la réouverture verrouillent chaque dossier qui a une fiche dans l'établissement.
  - **Rien n'est jamais noté réglé** dans un établissement fermé. Le reste en sort tant qu'il est fermé et y revient à sa réouverture. C'est écrit dans `cabinets-suite.md` (« Restent permis ») et dans « Fin du lien et honoraires ».
  - **Au départ**, le reste se règle hors de PILIQI tant que la société est en lecture seule, et la réactivation recalcule le montant (`cabinets-suite.md` l. 50 et 53).
  - **Tests** : suspension puis levée ; départ ou révocation avec un dossier au lien déjà terminé ; fermeture puis réouverture ; fermeture pendant une suspension par l'éditeur ; réactivation. Chacun sans écart, avec la paire de concurrence fermeture et avoir.
- **T2-2 · Ordre et contexte des verrous : fait** (voir la preuve plus haut).
  - Une puce nouvelle, « Verrous d'un dossier », dans `tables-de-la-base-suite.md`.
  - Des renvois depuis la garde et depuis « Lectures de la fin du lien ».
  - Dans « Verrous du départ », la fin d'un lien verrouille la société cliente, puis le lien, puis le dossier.
  - `isolation-cabinets.md` l. 39 : le compte sans rôle dans le dossier n'en lit que l'état et le montant, sous son verrou, sans les voir.
  - `isolation-cabinets.md` l. 77 : la fin décidée du côté du client verrouille le dossier après le lien et tient son montant depuis le contexte du cabinet.
  - La ligne du tableau de `CLAUDE.md` nomme les verrous d'un dossier.
  - **Tests** : la paire fin du lien et facture qui impute une provision, sans interblocage ; le verrou par un compte sans rôle, depuis un ancien établissement de facturation compris ; le verrou sans la politique, qui ne rend aucune ligne et refuse.
- **T2-3 · Client lié après la confirmation du départ : fait, option recommandée et réversible.**
  - La naissance d'un lien relit la date d'un départ confirmé, sous le verrou partagé de la société du cabinet.
  - Tout client lié après la confirmation lit l'avis de la confirmation à la naissance du lien, quel que soit le chemin, y compris le rattachement d'une déclaration ou la demande de la société acceptée par le cabinet, où il ne voit aucune page.
  - La page de l'invitation, la page de rattachement et la fenêtre où une société ajoute « Votre comptable » disent « [Cabinet] quitte PILIQI le JJ/MM/AAAA : un lien avec lui prendrait fin ce jour-là. ».
  - La « fenêtre d'acceptation » de la correction est, dans les règles, celle où le cabinet accepte la demande d'une société (`equipe-du-cabinet.md` l. 63, liste de `nouveau-piliqi.md`). Elle dit aussi la date : « Votre cabinet quitte PILIQI le JJ/MM/AAAA : ce lien prendrait fin ce jour-là. ». Le cabinet y lit sa propre date, sans ligne de lecture nouvelle.
  - La confirmation ne ferme aucune invitation ni demande. Elles se ferment encore par leurs règles ordinaires (expiration, retrait, caducité) et, au jour d'effet, par le départ.
  - La lecture de cette date et de ce client est permise dans `isolation-cabinets.md` l. 81.
  - Les écrans sont ajoutés à la liste de `nouveau-piliqi.md`.
  - **Tests** : chaque chemin ; la paire confirmation et acceptation, où le client n'est prévenu qu'une fois ; les gestes en navigateur.
- **T2-4 · Part rendue après la reliaison : fait** (voir la preuve plus haut).
  - Sont mises en accord : `equipe-du-cabinet.md` l. 61, `tables-de-la-base-suite.md`, « Fin du lien et honoraires » (« même après une reliaison ») et le test de la reliaison.
- **T2-5 · QW30-12 : fait, par la question récrite, l'autre voie posée en option c** (voir la preuve plus haut).
- **T2-6 · Recopie du SIREN corrigé : fait.** `catalogue.md` l. 75 dit « …que par « Reprendre l'identité du dossier » ou la recopie du SIREN corrigé de la société ».
- **T2-7 · Moment de la caducité : fait.**
  - L'invitation devient caduque à la création de la société qui prend le SIREN, dans sa transaction et avant sa validation, comme le disent `inscription-et-verification.md` l. 40 et `isolation-cabinets.md` l. 65 (« désormais inscrit »).
  - Le test est changé.
  - QW30-11 est mise en accord : son fait et ses options a et b ne parlent plus de la validation.
  - QW30-7, option a, dit aussi que le reste se règle hors de PILIQI « tant que sa société est en lecture seule », comme `cabinets-suite.md` l. 50 depuis T2-1.
- **T2-8 · Marque de « hors ses factures » : fait.**
  - La ligne dit « (voir plus bas, décision de Claude) ». La marque « option recommandée » ne tiendrait pas, car `cabinets.md` passerait alors 40 000 caractères. Le renvoi mène à la l. 35, qui porte la marque complète.
  - `cabinets.md` passe à 39 989 caractères et ne prend plus rien.
  - Le chiffre de la raison de `cabinets-suite.md` est corrigé.

## Remarque hors des défauts, sans changement

Le message du jour d'effet du départ (`cabinets-suite.md`, « Départ d'un cabinet », texte du tour 1) dit : « votre cabinet vous transmet hors de PILIQI ce qu'il ne vous a pas encore remis ». C'est la même promesse que celle que T2-5 n'ajoute pas à la fin d'un lien. Elle est moins exposée, parce que le départ quitte PILIQI sans finir la mission. Elle n'est pas changée ici, faute de défaut qui la vise. Une relecture qui la jugerait trop forte au regard de l'art. 168 pourrait la récrire en « ce qu'il ne vous a pas encore remis se règle avec lui hors de PILIQI ».
