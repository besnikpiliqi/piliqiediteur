# Relecture du groupe C : compte rendu

Fichiers : cabinets.md, cabinet-hors-des-etablissements.md, equipe-du-cabinet.md, isolation-cabinets.md, isolation-et-lectures.md, isolation-espace-de-la-societe.md, missions-du-cabinet.md, production-comptable-du-cabinet.md, echanges-cabinet-client.md.

## Vérificateur

- Après mes corrections (renvois de la correction 7 compris) : 0 erreur pour les 9 fichiers, et 0 erreur sur les 48 journaux relancés ensemble (l'erreur de front matter d'`api-et-webhooks.md`, groupe B, vue plus tôt, n'y est plus).
- 13 alertes « Sxxx ne vise pas ce fichier » : toutes jugées justes (choix 1, 3, 4, 8 et 9 du rédacteur, ci-dessous).
- Alerte « S185 vise missions-du-cabinet.md : appliqué nulle part » : juste. La cible de la synthèse était fausse. Les textes de G4-4 visent isolation-cabinets, cabinet-hors et comptes-et-equipe, et missions-du-cabinet.md, « Foyer fiscal d'un dirigeant », dit déjà que rien de la société ne s'y lit.
- Tailles (`wc -m`) :

| Fichier | Caractères |
|---|---|
| cabinets.md | 33 824 |
| isolation-cabinets.md | 27 379 |
| isolation-et-lectures.md | 26 786 |
| isolation-espace-de-la-societe.md | 24 030 |
| equipe-du-cabinet.md | 23 089 |
| missions-du-cabinet.md | 17 966 |
| cabinet-hors-des-etablissements.md | 12 732 |
| production-comptable-du-cabinet.md | 12 024 |
| echanges-cabinet-client.md | 9 729 |

- Chaque ligne changée par un élément porte sa mention (les renvois convertis de la correction 7, `"citation"`, n'en portent pas, comme le veut la consigne) ; aucun numéro de ligne n'est cité ; toutes les ancres se retrouvent.
- Deux mentions anciennes manquent à leur ligne, mais aucune n'est perdue :
  - equipe-du-cabinet.md, ancienne l. 35 : la ligne est supprimée, et sa mention « décision de Claude du 13/12/2026 » passe dans la ligne du chef de mission ;
  - isolation-et-lectures.md, ancienne l. 74 (API) : la mention part avec la règle, que S250 retire.

## Fautes corrigées

Les sauvegardes d'avant correction sont dans `/tmp/claude-0/s/776445562285/scratchpad/consolidation/relecture/C/sauve/`, et les scripts dans `/tmp/claude-0/s/776445562285/scratchpad/consolidation/relecture/C/corriger.py` et `/tmp/claude-0/s/776445562285/scratchpad/consolidation/relecture/C/citations.py`.

1. **cabinets.md, « Un lien est actif » (S205)**
   - Avant : « Un lien est actif de son acceptation à sa fin ».
     Après : « de sa naissance (acceptation d'une invitation ou d'une demande, rattachement d'une déclaration, prise de la Complète par une société dont l'invitation est « En attente ») à sa fin ».
     Pourquoi : le lien né d'un rattachement automatique (« sans demande ni réponse ») n'a pas d'acceptation. L'invitation « En attente » est, elle, acceptée sans qu'aucun lien n'existe. La définition contredisait ces deux lignes.
   - Avant : « un signataire valable pour ceux que les règles réservent au signataire ».
     Après : « un signataire valable du dossier pour ceux que les règles en font dépendre (voir « Équipe et dossiers du cabinet », « Signataire » et « Sans signataire valable ») ».
     Pourquoi : la validation, la CA3 et la clôture exigent un signataire valable sans être réservées au signataire (« Sans signataire valable, un dossier n'accepte que… »). G4-64 dit « ceux qui le disent ».
   - La phrase du rédacteur « d'un cabinet qui n'est pas actif ou pas vérifié, envers ses clients, son propriétaire ne fait plus que… » reste. Je l'avais d'abord remplacée par un simple renvoi, puis je l'ai remise : elle redit « Un cabinet validé crée et travaille », mais la borne « envers ses clients » s'y perdait. Ce n'était donc pas une faute sûre.
2. **equipe-du-cabinet.md, « Un dossier, une invitation, une demande… se désignent par leur uuid »** (ligne inchangée, devenue réécrite, S205)
   - Avant : « dans le cabinet actif ». Après : « dans le cabinet de la session ».
   - Pourquoi : S205 fait désormais de « cabinet actif » un état (ni suspendu, ni résilié, ni révoqué). Lue avec la définition, cette ligne refusait au propriétaire d'un cabinet suspendu de retirer ses invitations, ce que les règles lui laissent. Le journal est mis à jour.
3. **cabinets.md, « Sur la page de son invitation » et « Une demande de rattachement reçue par une société hors de la Complète » (S095)**
   - Avant : « L'« À faire » de l'espace de la société dit… » et « s'affiche aussi dans l'« À faire » de son espace ».
     Après : « L'« À faire » du propriétaire, dans l'espace de la société, dit… » et « dans l'« À faire » de son propriétaire, dans l'espace de la société ».
   - Pourquoi : c'est un resserrement. Du cabinet qui demande le lien, seul le propriétaire de la société lit quelque chose (isolation-cabinets.md, « Pour le propriétaire d'une société »). Lui seul accepte et change la formule, et G3-2 dit « l'espace du propriétaire ». Sans cela, un administrateur aurait lu le nom d'un cabinet hors des lectures permises.
4. **cabinets.md, « Le propriétaire d'une société inscrite, dans la Complète » (S211, ajouté au journal)**
   - Avant : « dans les 7 jours ». Après : « dans les 7 × 24 heures qui suivent la demande, comptées comme ci-dessus ».
   - Pourquoi : G4-35 nomme cette ligne (ancienne l. 51) parmi celles de S211, que le rédacteur avait appliqué ailleurs mais pas ici.
5. **missions-du-cabinet.md, « Impôt sur les sociétés » (S222)**
   - Avant : « sur le chiffre d'affaires de son groupe (Conseil d'État, 13/03/2025, n° 481538) ».
     Après : « sur le chiffre d'affaires de son groupe, fiscalement intégré ou non (Conseil d'État, 13/03/2025, n° 481538 ; impots.gouv.fr, actualité du 14/04/2026) ».
   - Pourquoi : la source relue (impots.gouv.fr, « Taux réduit d'impôt sur les sociétés (IS) : le critère du chiffre d'affaires revu pour les entreprises appartenant à des groupes », publiée le 14/04/2026, CE n° 481 538, Sté TDA) dit « que ce groupe soit fiscalement intégré ou non ». Cela règle le doute du rédacteur sur l'art. 223 A.
6. **production-comptable-du-cabinet.md, « Règles légales » (S218, loi fausse)**
   - Ajout à la source : « ; le cas sans clôture dans l'année : CGI, art. 1668, non relu sur Légifrance ».
   - Pourquoi : la page citée (relue, modifiée le 23/04/2025) donne bien :
     - BIC et BNC au 2e jour ouvré qui suit le 1er mai ;
     - solde au 15/05 pour une clôture au 31/12, sinon le 15 du 4e mois.
   - Elle ne dit rien du cas « aucun exercice clos ». La note lui attribuait ce cas à tort, et Légifrance refuse la lecture (403).
7. **Renvois vers la partie de comptabilite.md partagée** (signalés par le relecteur du groupe E, `"S"` du journal complété de `"citation"`)
   - missions-du-cabinet.md, « Impôt sur les sociétés » : « Comptabilité de la société », « Trésorerie, impôts et taxes » devient `comptabilite-cloture-banque-et-tresorerie.md`, « Trésorerie, impôts et taxes ».
   - production-comptable-du-cabinet.md, « Cette comptabilité suit le même code » : « Comptabilité de la société », « Écritures », « Banque », « FEC de la société » devient « Comptabilité de la société », « Écritures » et « FEC de la société », et `comptabilite-cloture-banque-et-tresorerie.md`, « Banque ».
   - production-comptable-du-cabinet.md, « Règles légales », « Ordre : les comptes arrêtés » et la ligne du dépôt noté : « Comptabilité de la société », « Comptes annuels » devient `comptabilite-cloture-banque-et-tresorerie.md`, « Comptes annuels ».
   - Les trois ancres existent dans `nouveau/comptabilite-cloture-banque-et-tresorerie.md` ; « Écritures » et « FEC de la société » restent dans comptabilite.md.
   - Laissés tels quels : les renvois sans section (« voir « Comptabilité de la société » »), dont cabinets.md, « Il ouvre aussi « Impôts et taxes » » (page « Contrôles »), et isolation-espace-de-la-societe.md, lignes des espèces des caisses et des échéances de paiement. Ils visent le thème, et comptabilite.md renvoie lui-même à sa suite pour ces sections.

## Fautes signalées dans d'autres groupes

- **charges-et-tva.md, l. 17, « Le propriétaire ne valide que quand aucun comptable ne valide »** (S064) : avec la définition de S205, un cabinet suspendu ou résilié n'est plus « actif ». Il ne valide plus, mais il bloque encore le propriétaire, car son lien reste « actif avec un cabinet vérifié » (G4-11). Proposition, d'après G4-11 :
  - écrire « ni lien actif avec un cabinet vérifié et actif » ;
  - et « Un cabinet lié qui n'est pas actif, ou sans signataire valable, ne compte pas comme comptable qui valide ».
- **developpement.md** (groupe B) :
  - l. 69, « fils non lus » : `lectures_fils` vise le fil « par (cabinet_id, fil_id) » pour toute ligne. Avec la règle de S198 (« `societe_id` est la société qui possède la ligne »), une ligne d'un membre du cabinet vise son fil par (societe_id, fil_id), une ligne de la société cliente par (cabinet_id, fil_id), une ligne d'une déclaration par (societe_id, fil_id). À écrire ainsi.
  - l. 59, `totaux_pieces_jour`, « lue depuis le cabinet par le lien actif, pour les seules natures que ses cases ouvrent et les établissements ouverts » : écrire « et les établissements que le lien ouvre » (S236).
  - l. 62, « les nombres d'une file de travail » : « filtrés par le cabinet ou par le lien et les établissements ouverts » devient « … et les établissements que le lien ouvre » (S236).
  - l. 76, « le nombre de documents d'une période à télécharger » : « aux établissements ouverts » est à relire ; s'il s'agit du téléchargement du comptable, écrire « que le lien ou la déclaration ouvre » (S236).
- **comptes-et-equipe.md, l. 30**, « Une société invitée par un cabinet » (mineur) : « valable 7 jours » ; écrire « valable 7 × 24 heures », comme cabinets.md (S211).
- **emails-audit-fichiers.md, l. 74**, « Droits relus au clic », **et l. 80**, « L'export d'un journal de « Ventes et achats » » : « établissements ouverts » devient « établissements que le lien ou la déclaration ouvre » (S236).

## Questions à l'éditeur

**Q1. Dépôt de la société qui répond à une demande du cabinet : sa clé et qui le lit (suite du choix 3).**
- Le dépôt est une ligne de la société sur le lien ; la demande est une ligne du dossier, au cabinet. Aucune règle ne donne la clé d'une ligne du client vers une ligne du cabinet : S198 ne couvre que le lien et l'auteur.
- Aucune ligne d'isolation-cabinets ne nomme non plus la lecture d'un dépôt par le cabinet. Si cette lecture passe par le partage « justificatifs déposés », réservé aux rôles comptables (S233), le gestionnaire de paie et le juriste ne lisent pas le dépôt qui répond à leur propre demande.
- **Option a (recommandée)** :
  - le dépôt vise sa demande par (cabinet_id, lien_id, demande_id), vers une unicité (societe_id, lien_id, id) des demandes du cabinet ;
  - il se lit, par le lien actif, par les membres de l'équipe qui lisent sa demande (pour une demande « Paie », le gestionnaire de paie et le signataire seuls), sans le partage « justificatifs déposés », qui ne vaut que pour les justificatifs déposés hors d'une demande.
  - Ce que cela change : une ligne s'ajoute à la fin de isolation-et-lectures.md, « Une ligne qui cite deux sociétés », et une lecture à isolation-cabinets.md.
- **Option b** : appliquer S192 à la lettre, les dépôts devenant des tables du dossier. Il faut alors réécrire :
  - echanges-cabinet-client.md, « chacun garde ses lignes » ;
  - isolation-cabinets.md, « les questions sur les pièces et les dépôts n'y sont pas copiés » ;
  - isolation-et-lectures.md, « pièces déposées » et « les dépôts de la société […] restent » ;
  - developpement.md, « dépôts nouveaux ».

**Q2. Ce que la société lit d'une invitation ou d'une demande qui lui est adressée (S202 contre S095).**
- S202 borne cette lecture aux colonnes de « Pour le propriétaire d'une société » : identité, vérification et n° d'inscription du cabinet.
- Or la page de rattachement montre « le cabinet et ses choix », et l'invitation « En attente » devient le lien « avec les établissements et les autorisations de l'invitation ». Ni l'une ni l'autre lecture n'entre dans ces colonnes.
- **Option a (recommandée)** : ajouter à « Pour le propriétaire d'une société » :
  - de la demande de rattachement ou de l'invitation « En attente » qui lui est adressée, les cases et partages que le cabinet propose ;
  - pour l'invitation « En attente », les établissements qu'elle ouvre ;
  - le tout lu par la requête filtrée par `client_societe_id`.
- **Option b** : la page de rattachement ne montre que les autorisations par défaut, sans les choix du cabinet, et l'invitation « En attente » devient le lien avec ces autorisations par défaut.
- Je n'ai rien élargi moi-même.

**Q3 (petite). « Cabinet actif » ne dit rien d'un cabinet « fermé »**, alors que cabinets.md, « Un cabinet validé crée et travaille », dit « Suspendu ou fermé ».
- **Option a (recommandée)** : ajouter « ni fermé » à la définition, pour qu'aucune lecture ne reste ouverte à un cabinet fermé.
- **Option b** : « fermé » ne vise que ses établissements, et la définition reste telle quelle.

Lié : isolation-cabinets.md, « même quand son cabinet n'est plus vérifié, la liste de ses liens actifs », ne couvre pas un cabinet suspendu, dont le propriétaire peut pourtant mettre fin à ses liens. C'est un trou d'avant la réécriture. Option a : « même quand son cabinet n'est plus vérifié ou n'est plus actif ».

## Choix du rédacteur

1. **S185, appliqué hors de missions-du-cabinet.md : tient.** Les textes de G4-4 visent ces lignes-là.
2. **S129, texte de G4-14 : tient.** La synthèse, § 9, retient G4-14, et les deux mentions sont gardées.
3. **S192, dépôts gardés du côté de la société : tient sur le fond.** Trois lignes et developpement.md le disent, et l'option a de S192 les aurait contredites. Il laisse pourtant la clé et la lecture du dépôt sans règle (Q1).
4. **S198, étendu aux cinq lignes d'isolation-cabinets.md qui le portent (partages « paie » et « juridique », comptabilité du dossier, écriture du propriétaire dans le dossier, accord du propriétaire, signature de la lettre de mission) : tient.** Chaque clé reste composée vers une unicité :
   - (societe_id, lien_id, cabinet_id) vers (societe_id, id, cabinet_id) ;
   - (societe_id, lien_id, client_societe_id) vers (cabinet_id, id, societe_id) ;
   - le dossier par (societe_id, dossier_id) dans une table du cabinet ;
   - les auteurs par (cabinet_id, user_id) ou (client_societe_id, user_id).
5. **S205, définitions : tient en partie.** La phrase « envers ses clients » tient, et je la garde. J'ai corrigé « de son acceptation », « réservent au signataire », et la ligne d'equipe qui disait « cabinet actif » au sens de la session (corrections 1 et 2).
6. **S187, propriétaire du cabinet aux mêmes conditions : tient.** C'est un resserrement nécessaire, sans lequel le propriétaire lirait le juridique d'un client qui ne le partage pas.
7. **S048, « des établissements de la société situés dans un territoire de la TVA » : tient.**
8. **S236, appliqué partout dans le groupe : tient.** Les restes hors du groupe sont signalés plus haut.
9. **S190, S199 et S196 hors de leur `ou` : tiennent.** Ils sont cohérents et resserrent ou précisent sans élargir.
10. **S206, « jamais ce qu'il ne lit pas à son seul titre » : tient.** C'est un resserrement juste. À noter : dans un dossier sans signataire ni gestionnaire de paie, une entrée « Paie » n'atteint personne.
11. **S218 : tient.** La page est relue et les dates sont justes ; seule la note de source était trop large (correction 6).
- **Risque S222 : levé** par la source relue (correction 5).
- **Risque S094 : tient.** C'est le texte exact de l'élément, avec « question posée à l'éditeur », sur une lecture interne jamais montrée.

## Ce que je n'ai pas pu vérifier

- CGI, art. 1668 (« sans clôture dans l'année ») et art. 219, I, b, dans leur texte : Légifrance refuse la lecture (403), et je n'ai pas trouvé la page BOFiP.
- Les lignes des autres groupes que je cite, lues seulement dans leur état actuel de `/tmp/claude-0/s/776445562285/scratchpad/consolidation/nouveau/` (19/12/2026) ; leurs numéros de ligne sont ceux de ces fichiers.
