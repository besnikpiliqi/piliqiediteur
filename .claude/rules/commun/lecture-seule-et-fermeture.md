---
paths:
  - "app/Domain/Tenancy/**/LectureSeule*"
  - "app/Domain/Tenancy/**/FermetureEtablissement*"
  - "app/Domain/Tenancy/**/ReouvertureEtablissement*"
  - "app/Domain/Tenancy/**/CessionEtablissement*"
  - "app/Http/Middleware/*LectureSeule*"
  - "tests/**/LectureSeule*"
  - "tests/**/*{Fermeture,FermerEtRouvrir}*"
---

# Lecture seule, fermeture et réouverture

Société ou établissement suspendu, fermé, résilié ou révoqué : lecture seule partout (consultation et téléchargements), ce qui continue (clôtures, statuts, e-reporting, preuves d’exonération), fermeture et réouverture d’un établissement par la société, carte d’un établissement fermé, cession par le propriétaire, aucune suppression d’une société ni d’un établissement, SIRET réservé. Nommé par societe/etablissements, societe/identite et societe/abonnement ; chaque partie qui écrit, dans le panneau de l’établissement, dans l’espace de la société et pour un cabinet sur un client, a à le nommer.

## Règles

### Société et établissements

- [SOC18] Société ou établissement suspendu, fermé, résilié ou révoqué : lecture seule (consultation et téléchargements), plus aucune vente ni aucun e-mail aux clients, hors l'accusé de réception d'une rétractation. Une société résiliée ou révoquée montre à ses comptes la même lecture seule qu'une société suspendue, avec un bandeau qui dit pourquoi et que ses documents se conservent dix ans.
  - [SOC19] Clôtures, statuts, e-reporting des établissements et preuves d'exonération (preuves d'export ou de livraison, n° du bordereau de détaxe et date de son visa, notés par qui a l'autorisation de les noter) et la rétractation d'un particulier par la page du lien de son devis, avec son accusé de réception et l'« À faire » de ce qui lui est dû, la page n'acceptant aucune autre réponse, continuent jusqu'au bout : ces obligations survivent à la suspension, à la fermeture et à la résiliation ; la déclaration de TVA (CA3) et les charges d'une société suspendue ou résiliée s'arrêtent, et elle déclare sa TVA elle-même hors de PILIQI (voir « Charges et TVA »). La déclaration du guichet unique (OSS) s'arrête de même (voir « Guichet unique OSS ») (décision de Claude, option recommandée).
  - [SOC20] Une société suspendue, résiliée ou révoquée met tous ses établissements en lecture seule ; son espace d'administration reste consultable et son équipe gérable (décision de Claude, option recommandée).
  - [SOC21] Dans une société suspendue, résiliée ou révoquée, fermer un établissement reste permis (son statut survit, comme ses clôtures) ; en créer, en rouvrir ou en modifier un (paramètres, activités) est refusé.
  - [SOC22] La société ferme elle-même un établissement et le rouvre elle-même (propriétaire ou administrateur autorisé, mot de passe redemandé), après le contrôle de son établissement au répertoire Sirene, relu à chaque réouverture après les contrôles de PILIQI (autorisation, mot de passe) : un établissement fermé ou inconnu au répertoire ne se rouvre pas ; elle le fait même avant la validation de la société ; l'établissement rouvert n'a alors aucune période d'activité tant qu'elle n'est pas validée. Une réouverture ne lève jamais une suspension décidée par l'éditeur.
    - [SOC23] La fermeture et la réouverture refusent tout champ qu'elles ne déclarent pas, comme la création, avant toute lecture et toute écriture. Un répertoire Sirene muet à la création ou à la réouverture fait refuser le geste sans rien écrire : « Le répertoire Sirene ne répond pas pour le moment. Rien n'a été modifié ; réessayez dans quelques minutes. »
    - [SOC24] Seul l'éditeur lève sa suspension (voir « Administration de l'éditeur ») (décision de Claude).
  - [SOC25] La carte d'un établissement fermé dit « Fermé le JJ/MM/AAAA », le jour de la fin de sa dernière période d'activité au calendrier de son territoire, jamais l'heure ; « Fermé » seul quand il n'a ni période d'activité ni territoire.
  - [SOC26] Seul le propriétaire cède un établissement (nom de l'établissement retapé, comparé au nom tel qu'il est écrit, majuscules et accents compris, seuls les espaces de tête et de fin étant ôtés ; mot de passe redemandé), une fois la société validée (avant, il se ferme pour cessation), qu'il soit ouvert ou déjà fermé, temporairement ou pour cessation, sans le rouvrir ni le recontrôler au répertoire Sirene. La société ne rouvre jamais un établissement cédé ; seuls deux opérateurs de l'éditeur annulent une cession faite par erreur (ADM99).
    - [SOC27] « Céder » ne se montre qu'au propriétaire d'une société validée, pour un établissement pas encore cédé ; avant la validation, la demande est refusée : « Votre société n'est pas encore validée : un établissement ne se cède qu'une fois la société validée. D'ici là, fermez-le pour cessation. » Un établissement cédé, ouvert ou fermé, ne montre plus ni « Fermer » ni « Rouvrir ».
  - [SOC28] Une société et un établissement ne se suppriment jamais. Un SIRET réservé par un établissement d'une société validée ne sert jamais à un autre établissement, sauf libération par la procédure de l'éditeur d'un SIRET saisi par erreur ou usurpé, ou d'un établissement dont le territoire a été mal lu au répertoire, et sauf à un établissement de la société qui inscrit de nouveau le même SIREN après l'effacement ou la révocation de la première (voir « Inscription et vérification de la société », « Vérification de la société ») ; le refus d'un SIRET réservé par un établissement de la société dit qu'il reste réservé à l'historique de cet établissement, jamais qu'une autre société l'a réservé.
