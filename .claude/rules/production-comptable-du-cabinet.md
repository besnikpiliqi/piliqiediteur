---
paths:
  - "app/Domain/Cabinets/**"
  - "app/Filament/Cabinet/**"
  - "tests/Feature/Cabinets/**"
  - "**/*{Dossier,Ecriture,Lettrage,Releve,Rapprochement,Fec,Proposition,RecettesDepenses}*"
  - "**/*{Dossier,Ecriture,Lettrage,Releve,Rapprochement,Fec,Proposition,RecettesDepenses}*/**"
---
# Production comptable du cabinet

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée. Ce fichier est la partie « production comptable » de « Cabinets d'expertise comptable », mise à part le 13/12/2026 pour la taille ; ses règles sont de celles-là, et les deux se lisent ensemble.

## Décisions de l'éditeur

- Comptabilité d'un dossier du cabinet (suite de « Le cabinet hors des établissements de son client », voir « Cabinets d'expertise comptable ») (décision de Claude du 13/12/2026) :
  - Le cabinet tient dans le dossier la comptabilité d'un client non lié et, pour un client lié, celle d'un exercice « Tenue par mon cabinet » ; en « Tenue dans PILIQI », il tient la comptabilité de la société, sans copie de travail dans le dossier (voir « Comptabilité de la société ») ; la copie du rattachement d'un expert-comptable déclaré n'en est qu'une archive en lecture seule (voir « Cabinets d'expertise comptable ») ; en « Tenue hors de PILIQI par mon expert-comptable », il n'en tient aucune (voir « Comptabilité de la société »).
  - Cette comptabilité suit le même code et les mêmes règles que celle de la société (voir « Comptabilité de la société », « Écritures », « Banque », « FEC de la société ») : brouillard et validation, pièce de chaque écriture saisie, numérotation, compte d'attente soldé avant la clôture, rapprochement et lettrage, contrôles du FEC ; ses gestes suivent les rôles du dossier et s'inscrivent au journal d'audit du cabinet.
  - Son plan de comptes est le plan standard du cabinet, que son propriétaire règle (voir « Équipe et dossiers du cabinet ») ; seule la comptabilité de la société a un plan qui ne se personnalise pas.
  - Chacun de ses mois se fige pour toujours, comme ceux de la société, d'un geste du chef de mission ou de lui-même au plus tard le dernier jour du mois qui le suit (PCG, art. 1031-4) ; un verrou de travail, que le cabinet pose et lève avant ce jour, n'est jamais une clôture.
  - Le nom d'un compte auxiliaire du dossier (`CompAuxLib`) est celui qu'écrit sa dernière pièce, jamais lu dans la fiche d'un client ou d'un fournisseur de la société cliente (voir « Isolation : lectures permises aux cabinets et entre cabinets et sociétés »).
  - Elle se garde dix ans à compter de la clôture de l'exercice qu'elle concerne (écritures, pièces, relevés importés, états de rapprochement arrêtés, lettrages, FEC produits et leur description), comme celle de la société (voir « Caisse et clôtures »).
- « Tenue par mon cabinet » (décision de Claude, option recommandée, 13/12/2026) :
  - Chaque document de PILIQI que le lien ouvre donne, dans « Pièces » du dossier, une proposition d'écriture bâtie depuis le document lui-même par les règles de génération de la comptabilité de la société, jamais depuis ses écritures ; un rôle qui valide la valide, seule ou par lot d'un journal et d'un mois (« Valider les [n] propositions prêtes ») ; le cabinet répond ainsi de chaque écriture du FEC qu'il remet.
  - Le FEC de l'exercice passe, avant sa remise, les contrôles du FEC de la société ; sa copie dans la société garde le fichier, son empreinte, sa description, l'exercice, le nom de son auteur et la date, et la société le lit « FEC de l'exercice [AAAA] remis par [cabinet] le JJ/MM/AAAA » (décision de Claude du 13/12/2026).
- FEC d'un dossier : il suit le tableau de l'article A. 47 A-1 du LPF qui convient au client : les dix-huit champs pour une comptabilité commerciale, bénéfices non commerciaux ou agricoles compris ; pour une comptabilité de trésorerie, vingt et un champs aux bénéfices agricoles et vingt-deux aux bénéfices non commerciaux, la date et le mode du règlement toujours remplis, la nature de l'opération et l'identification du client à blanc quand la comptabilité ne les tient pas ; il se bâtit sur les écritures validées du dossier, jamais sur « Recettes et dépenses » (LPF, A. 47 A-1, VII et VIII) (décision de Claude du 13/12/2026).
- « Recettes et dépenses » d'un dossier au régime de la déclaration contrôlée est un outil du cabinet pour préparer la déclaration de résultats : il classe les lignes de banque, chaque classement proposé par PILIQI et validé par un rôle qui valide ; il n'est jamais le livre-journal de l'article 99 du CGI, que le client tient, et la page le dit : « Ce relevé ne remplace pas votre livre-journal des recettes et des dépenses : il ne dit ni l'identité de chaque client ni la forme de chaque versement. » ; PILIQI n'y reçoit jamais l'identité d'un patient ni d'un client du professionnel ; le document des immobilisations et des amortissements se garde dans le dossier, avec ses pièces (CGI, art. 99) (décision de Claude du 13/12/2026).
