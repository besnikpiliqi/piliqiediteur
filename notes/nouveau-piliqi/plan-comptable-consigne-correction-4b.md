# Consigne : correction 4b du plan comptable (points (a) à (e) et Q2)

Tu reprends ton travail du quatrième contrôle. Ton dernier compte rendu est la partie 8 de
`/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/rapport-3.md` ; il est maintenant commité dans la copie
(`/tmp/claude-0/s/776445562285/scratchpad/modules-etapes/copie`, branche `travail-modules-etapes`, commit `05723d18`).
Le coordinateur a tranché tes points 8.11 et 8.12 et a écrit les règles qui en découlent. Tu les reportes dans la copie,
avec leurs tests.

## Règles à lire d'abord (dépôt principal, à jour)

- `/home/user/piliqiediteur/.claude/rules/charges-et-tva.md` : « Report du crédit » (la puce qui commence par « La part
  d'un remboursement refusée »), « CA3 notée » (ligne 26), la copie à l'accusé (ligne 26), « Société suspendue,
  résiliée, révoquée ou close » (texte de la reprise réécrit).
- `/home/user/piliqiediteur/.claude/rules/tva-exigible-et-regimes.md` : « Fin du régime simplifié », nouvelle puce sur
  les bornes de la dernière CA12 et de la dernière CA12E.
- `/home/user/piliqiediteur/.claude/rules/inscription-et-verification.md` : la date de création lue au répertoire Sirene.
- `/home/user/piliqiediteur/.claude/rules/isolation-et-lectures.md` : LP-67 (ligne 26 ajoutée ; toujours 67 entrées).
- `git -C /home/user/piliqiediteur show 7ea68524 82287542` montre exactement ce qui a changé.

## Ce que le coordinateur confirme (8.11)

- D2 : le refus dans les gestes `inventaire.saisir` et `inventaire.valider` pour le dossier du cabinet, et dans le
  déclencheur pour la société : confirmé.
- D1 : les onze comptes ajoutés et les quatre familles écartées avec leur raison : confirmé.
- Q5 : la base ne voit pas une télétransmission du cabinet sans accusé ; sa copie remplace la note à l'accusé :
  confirmé. Une transmission rejetée n'est pas une CA3 déposée : c'est maintenant écrit dans la règle.
- Q2 : ton choix du premier jour du premier exercice est remplacé, voir (c).

## Décisions à reporter (8.12)

### (a) Après la levée d'une suspension

La règle change (`charges-et-tva.md`, « Société suspendue… ») : « PILIQI reprend au mois en cours » disparaît. Après la
levée, chaque période qui n'a dans PILIQI ni CA3 déposée, ni note, ni copie se prépare de nouveau dans PILIQI comme
avant la suspension (par le cabinet lié ou par la société, selon le circuit habituel). Si la société l'a déjà déclarée
hors de PILIQI, elle la note, même avec un cabinet lié, pour une période finie avant la levée (ton critère de Q5 reste).
Une transmission rejetée ne compte pas comme une CA3 déposée. Tant qu'une période finie avant la levée n'est ni
déclarée dans PILIQI ni notée, la TVA des périodes qui la suivent est une estimation sans crédit reporté, et
l'exercice qui la couvre ne se clôture pas dans PILIQI.

À reporter partout où « reprend au mois en cours » ou l'ancienne idée apparaît : plan (module 17, gestes de
préparation, d'accord et de télétransmission ; module 24 ; clôture), `ca3_societe.md`, `suspensions_societe.md`,
`cahier/5` (L60, L64, L83), `rp6.md`. Tests, bornes des deux côtés :
- après la levée, le cabinet prépare et télétransmet une période finie avant la levée et sans CA3 : permis ;
- la même période déjà notée ou copiée : préparation refusée ;
- une période dont la transmission a été rejetée : préparation de nouveau permise, et note permise ;
- pendant la suspension, toute préparation, tout accord, toute télétransmission et toute note restent refusés ;
- la chaîne du crédit et l'estimation sans crédit reporté tant qu'une période finie avant la levée n'est pas déclarée.

### (b) Remboursement refusé, accordé en partie, ou imputé sur une dette

Règle écrite (`charges-et-tva.md`) : la part refusée pour irrecevabilité de la demande en la forme, seuil non atteint
compris, revient au crédit à reporter, sur la ligne 22 de la déclaration qui suit la décision de rejet ; une part
refusée au fond ne revient pas ; une part que le service des impôts impute sur une dette fiscale de la société est
accordée, sans être versée. Sources : notice 3310-CA3, ligne 22 (« Le montant du crédit dont le remboursement a été
refusé pour des motifs d'irrecevabilité de la demande en la forme pourra être reporté sur la déclaration suivant la
décision de rejet. ») ; CGI, ann. II, art. 242-0 E ; page impots.gouv.fr « Quelles sont les suites d'une demande de
remboursement de crédit de TVA ? » (rejet sous le seuil de 760 € : le crédit est conservé pour la période suivante).

À faire :
- `remboursements_credit_tva` : la décision (date, montant versé, montant imputé sur une dette fiscale, montant
  refusé en la forme, montant refusé au fond), avec un contrôle qui fait leur somme égale au montant demandé une fois
  la décision notée, chacun positif ou nul ; qui note la décision, et son autorisation ; isolation comme le reste de
  la table.
- La chaîne du report : la part refusée en la forme revient sur la ligne 22 de la première déclaration de la société
  déposée, notée ou copiée après la date de la décision ; la part refusée au fond ne revient jamais.
- Les écritures, dans `rp6.md` et le plan : liquidation (déjà faite, 44583 au débit, 44567 au crédit) ; versement
  reçu, 512 au débit ; refus en la forme, à la date de la décision, 44567 au débit, 44583 au crédit ; refus au fond,
  44583 au crédit et au débit le compte du PCG 2026 qui convient à une TVA dont la déduction est refusée, que tu
  cherches dans `/tmp/claude-0/s/776445562285/scratchpad/pcg2026.txt` et cites ; part imputée sur une dette, 44583
  au crédit et au débit le compte de la dette réglée. Si aucun compte du PCG 2026 ne convient sans doute possible pour
  le refus au fond, écris ta proposition et ses sources, et signale-la au coordinateur au lieu de trancher seul.
- Tests : chaque décision, ses montants des deux côtés de l'égalité, le retour sur la ligne 22 à la bonne
  déclaration (celle d'avant la décision refusée, celle d'après permise), le refus au fond qui ne revient pas, une
  autre société refusée.

### (c) Date de création de la société

Règle écrite : PILIQI garde la date de création de l'entreprise lue au répertoire Sirene (`dateCreationUniteLegale`),
relue à chaque revérification, sans rien changer d'enregistré. La dernière CA12 couvre 2026, du 01/01/2026, ou du jour
de la création de la société s'il tombe en 2026, au 31/12/2026, ou à la veille du régime qui la suit s'il prend effet
en 2026 (régime daté) ; la dernière CA12E couvre l'exercice ouvert en 2026.

À faire :
- une colonne de date sur `societes` (nulle quand le répertoire n'en donne pas), écrite seulement par l'inscription
  et la revérification ; le plan du module 1 (lecture au répertoire, factice des tests) et son cahier/2 ;
- `ca3_societe_declaration_de_son_regime` et `ca3_societe_derniere_ca12` suivent la nouvelle règle ; sans date de
  création, la CA12 commence le 01/01/2026 ;
- tes tests de 8.7 changent avec la règle : une société ancienne dont le premier exercice dans PILIQI s'ouvre le
  15/03/2026 dépose une CA12 du 01/01/2026, permise ; une société créée le 15/03/2026 (date du répertoire) : du
  15/03/2026 permise, du 14/03/2026 et du 16/03/2026 refusées ; un passage à un autre régime daté du 01/10/2026 : fin
  le 30/09/2026 permise, le 01/10/2026 refusée ; dis dans ton compte rendu quels tests ont changé et pourquoi.

### (d) `parametres_fiscaux_dossier.regime_tva`

Un contrôle en base qui limite ses valeurs à celles du régime de TVA d'une société, avec ses tests.

### (e) Listes « Déclencheurs nommés à écrire »

Mets chaque liste d'accord avec le recomptage de 8.5 (définition des 212), module par module, par un script que tu
gardes dans `outils-qc4/`, et dis ce qui a changé.

### Phrases des règles

Les phrases de 8.12 (lignes 26 de `charges-et-tva.md` et de LP-67) sont écrites dans le dépôt principal. Reprends,
dans la copie, chaque texte qui les cite.

## Façon de travailler

- Tu travailles seulement dans la copie et dans `modules-etapes/` ; ni commit ni push ; ne touche ni `CLAUDE.md` ni
  `.claude/` ; laisse `stash@{0}`.
- Protocole de rigueur : rien d'incomplet ; isolation de chaque table et de chaque lecture ; tests de tous les cas,
  permis et refusés, bornes des deux côtés, isolation, concurrence quand deux gestes peuvent se croiser.
- Contrôles à relancer à la fin : génération du schéma, `build.py` avec et sans `--publique` (seul C10 peut échouer
  dans la copie), `verifier.py`, tests Node, vérificateur avec la règle principale (`outils-qc4/verifier_regle_principale.py`),
  recomptage du § 6.1.
- Compte rendu : une partie 9 dans `rapport-3.md`, au même format que la partie 8 (ce qui est fait, fichier et ligne,
  écarts avec cette consigne, points à trancher, sorties des contrôles), en français clair et simple.
