import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/groupeC')
from moteur import Plan, M

p = Plan('isolation-et-lectures.md')

# Numéro de document tapé (S008), après « Page introuvable. »
p.ajouter(26, "  - Un numéro de document tapé ou lu à la douchette (bon d'avoir, ticket à transformer en facture, document à rembourser) se cherche seulement dans l'établissement actif, par une requête filtrée par lui ; un numéro d'un autre établissement ou d'une autre société, ou qui n'existe pas, rend le même message par le même chemin du code, sans autre lecture : « Aucun document ne porte ce numéro. » ; un test le vérifie pour chaque champ " + M('S008') + ".", ['S008'])

# l. 33 : document d'origine, une colonne par nature (S199)
p.sub(33, [
    ("une écriture vise son établissement par (societe_id, etablissement_id) et son document d'origine par (etablissement_id, document_id) (décision de Claude du 12/12/2026) ;",
     "une écriture vise son établissement par (societe_id, etablissement_id) et son document d'origine par (etablissement_id, x_id), une colonne par nature de document (voir plus bas, « Une ligne qui peut viser des pièces de plusieurs natures ») (décision de Claude du 12/12/2026) " + M('S199') + " ;"),
], ['S199'], "la colonne unique `document_id`")

# l. 43 : tables d'un lien, exception des tables du dossier (S192), clés (S198), établissements que le lien ouvre (S236)
p.full(43, "- Les tables d'un lien entre un cabinet et son client sont de la société cliente (`BelongsToSociete` sur son `societe_id`) : une ligne vise le lien par (societe_id, lien_id) et, quand le cabinet l'écrit, par (societe_id, lien_id, cabinet_id), son auteur étant alors visé par (cabinet_id, user_id) (ci-dessous, « Une ligne qui cite deux sociétés ») ; elle vise une pièce d'un établissement par (societe_id, etablissement_id), puis (etablissement_id, x_id), et toute lecture est filtrée en plus par les établissements que le lien ouvre. Font exception les tables du dossier (fils, messages, demandes et questions du dossier, lettres de mission, livrables avant leur copie) : elles sont du cabinet (`BelongsToSociete` sur le cabinet), et le client n'y lit et n'y écrit que par le lien actif, filtré explicitement, aux conditions de « Mon cabinet » ; les dépôts de la société, même à l'endroit d'une demande, restent des tables de la société cliente ; les échanges d'une déclaration sont des tables de la société. Aucune table du cabinet ne tient de clé vers une table d'un établissement d'un client : elle vise une ligne du client par le lien " + M('S192', 'S198', 'S236') + ".",
       ['S192', 'S198', 'S236'], "la clé séparée (cabinet_id, lien_id), remplacée par la clé à trois colonnes (societe_id, lien_id, cabinet_id)")

# Clés d'une ligne qui cite deux sociétés (S198) et pièces de plusieurs natures (S199), après la déclaration
p.ajouter(44, "  - Une ligne qui cite deux sociétés les tient par le lien. Dans toute table, `societe_id` est la société qui possède la ligne ; une ligne du cabinet désigne son client par `client_societe_id`, une ligne du client désigne le cabinet par `cabinet_id`. La table des liens (déclarations comprises) porte les unicités (societe_id, id, cabinet_id) et (cabinet_id, id, societe_id). Une ligne de la société cliente que le cabinet écrit vise le lien par (societe_id, lien_id, cabinet_id) et son auteur par (cabinet_id, user_id). Une ligne du cabinet que le client écrit porte `client_societe_id`, vise le lien par (societe_id, lien_id, client_societe_id) vers (cabinet_id, id, societe_id) et son auteur par (client_societe_id, user_id). La base exige exactement un auteur, et `app:verifier-isolation` contrôle chaque table qui porte deux sociétés " + M('S198') + ".", ['S198'])
p.ajouter(44, "  - Une ligne qui peut viser des pièces de plusieurs natures porte une colonne par nature (facture_id, avoir_id, paiement_id, cloture_id, facture_achat_id, avoir_fournisseur_id, fiche_stock_id…), chacune avec sa clé composée (etablissement_id, x_id) vers l'unicité (etablissement_id, id) de sa table, et une contrainte qui exige exactement une colonne remplie ; une charge, pièce de la société, se vise par (societe_id, charge_id) ; jamais une paire (type, id) sans clé " + M('S199') + ".", ['S199'])

# l. 45 : la fiche du responsable du dispositif (S235)
p.sub(45, [
    ("et le responsable du dispositif anti-blanchiment (la fiche et la vigilance de tous les dossiers).",
     "et le responsable du dispositif anti-blanchiment (de tous les dossiers, la fiche (dénomination, SIREN, état du lien, signataire) et la vigilance)."),
    ("(échanges « Paie » : décision de Claude du 13/12/2026).", "(échanges « Paie » : décision de Claude du 13/12/2026) " + M('S235') + "."),
], ['S235'])

# Relire et verrouiller le lien avant un geste du comptable (S203)
p.ajouter(47, "  - Tout geste d'un compte du cabinet ou de l'expert-comptable déclaré qui lit ou écrit chez le client relit, dans sa transaction, la ligne du lien, verrouillée en partage, et vérifie qu'il est actif, que la case ou le partage est encore accordé, que le lien ouvre encore l'établissement visé et que le rôle du compte l'autorise encore ; la fin du lien, le retrait d'une case, d'un partage ou d'un établissement et le changement d'un rôle verrouillent la ligne du lien en écriture ; chaque paire a son test du groupe `concurrence` " + M('S203') + ".", ['S203'])

# l. 74 : API refusée (S250)
p.supprimer(74, ['S250'], "le renvoi aux lectures de l'API et des webhooks (API refusée par l'éditeur le 15/12/2026)")

# l. 82 : société effacée (S094, question posée à l'éditeur)
p.sub(82, [
    ("révoquée ou dont l'éditeur a corrigé le SIREN (pour ne jamais redonner un numéro déjà émis sous ce SIREN).",
     "révoquée, effacée ou dont l'éditeur a corrigé le SIREN (pour ne jamais redonner un numéro déjà émis sous ce SIREN) " + M('S094', editeur=True) + "."),
], ['S094'])

# l. 95 : plus de jeton de l'API (S250)
p.sub(95, [
    ("poste reconnu, lien de paiement en ligne, jeton de l'API)", "poste reconnu, lien de paiement en ligne)"),
    ("tout refus rend la même réponse (décision de Claude du 13/12/2026).", "tout refus rend la même réponse (décision de Claude du 13/12/2026) " + M('S250') + "."),
], ['S250'], "« jeton de l'API »")

p.construire()
