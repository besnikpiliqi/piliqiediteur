---
paths:
  - "database/**"
  - "app/Filament/**"
  - "app/Domain/**/*{Total,Totaux,Graphique,ChiffresCles,Compteur,Liste,Recherche,Lecture,Requete}*"
  - "tests/**/*{Vitesse,Total,Totaux}*"
---

# Vitesse et tables de totaux : règles, suite

Suite de `commun/vitesse-et-tables-de-totaux`.

## Règles

### Vitesse et tables de totaux · Vitesse (suite)

- Chaque geste de PILIQI est très rapide (VIT14) :
  - [VIT97] `place_documents` (table de la société, `BelongsToSociete`, une ligne par société, sans établissement ; voir « Place des documents déposés ») (décision de Claude, option recommandée) : la place utilisée en octets (`bigint`, jamais négative, par une contrainte de contrôle) et l'état de ses deux alertes ; unicité (societe_id), que `app:verifier-isolation` contrôle ; la ligne naît dans la fonction qui crée la société et n'est jamais supprimée, une ligne absente étant une erreur, jamais un zéro ; à l'effacement de la société, elle passe à zéro avec ses alertes, et la vérification de chaque nuit saute une société effacée ; sa politique de lecture du rôle de PILIQI exige un contexte sans établissement actif dont les établissements lisibles sont tous ceux de la société (page « Abonnement », vérification de chaque nuit), toute autre lecture passant par ses fonctions ; trois fonctions de la base, `SECURITY DEFINER`, la tiennent, « Stockage » pris ou non : l'une ajoute un envoi, rend oui ou non et note elle-même, sous le même verrou, le seuil qu'il franchit (80 % ou premier refus), et rend toujours oui pour un cabinet d'expertise comptable, sans limite ni seuil, et pour un envoi du cabinet lié ou de l'expert-comptable déclaré chez la société, qu'elle ajoute même au-delà de la place comprise en notant chaque seuil qu'il franchit, 80 % ou place comprise atteinte, jamais un refus (envoi du cabinet lié jamais refusé : décision de l'éditeur ; voir « Place des documents déposés ») ; l'autre retire un fichier effacé sans jamais bloquer l'effacement, une place qui passerait sous zéro s'arrêtant à zéro, l'écart écrit aux journaux du système et repris la nuit ; la troisième réévalue les seuils, appelée par la tâche qui applique la fin de « Stockage » et par la vérification de chaque nuit ; l'alerte d'un seuil noté part après la transaction, dans le contexte de la société ; un envoi du cabinet lié se fait dans le contexte de la société cliente que pose son geste par `set_config(…, true)` (voir « Tables de la base »), après la relecture sous verrou du lien actif et du cabinet actif : la fonction verrouille la ligne de cette société, jamais celle du cabinet, et ne lui rend que l'acceptation de l'envoi, jamais la place, un pourcentage ni un seuil ; chacune verrouille en dernier, après la ligne de tête du journal d'audit que le geste écrit, s'il en écrit, la ligne de la société du contexte (`FOR UPDATE`) et lève une erreur si elle ne touche aucune ligne, avec les politiques du rôle des migrations qu'elle demande (voir « Tables de la base ») ; chaque nuit, une société à la fois, sous le même verrou, la vérification, dans un contexte dont les établissements lisibles sont tous ceux de la société, ouverts, fermés ou cédés, compare la place à la somme, lue après le verrou en une seule requête, donc sur un seul instantané, des tailles des fichiers qui comptent (fichiers joints à leur pièce, retirés ou remplacés compris, et fichiers d'un envoi en contrôle ou accepté pas encore joint, jamais la ligne d'envoi d'un fichier déjà joint), sur un index partiel de chaque table de fichiers, corrige l'écart et l'écrit aux journaux du système ; pendant 30 jours, la page « Abonnement » dit « La place utilisée a été recomptée cette nuit depuis vos fichiers : un écart de [taille] a été corrigé. Vos fichiers n'ont pas changé. » ; une correction au-dessus de la place comprise n'efface rien.

### Achats et stock

- Achats et stock (ACS21) :
  - [ACS66] La vérification d'intégrité de chaque nuit rapproche le stock, le coût moyen et le fournisseur de chaque produit de son grand livre et des achats. Un écart entre le stock d'un produit et son grand livre, ou un achat validé sans trace au journal d'audit, qu'elle trouve, prévient l'éditeur et le propriétaire de la société, sans rien bloquer.

### Développement · [DEV34] Vitesse

- [DEV36] Vitesse, tables de totaux et index : voir « Vitesse et tables de totaux » ; création, clés, unicités, contraintes, index, sécurité au niveau des lignes et droits de chaque table : « Tables de la base » ; secrets, textes affichés, fichiers et témoins de session : « Sécurité du code ».
