# Partie 8 · Livre de police

La déclaration préalable appartient à la société ; le livre, ses rachats et leurs objets appartiennent à un seul établissement. Le cabinet n'écrit rien au livre et ne le lit pas : chaque rachat est une pièce du journal des achats, lue sous la case « Factures d'achat », avec le bon de rachat signé ; le cabinet ne voit ni la page du livre, ni le registre des objets, ni le numéro ou la copie de la pièce d'identité du vendeur (S130). Les prix sont en centimes entiers (S151). Le registre des objets est une vue des produits d'occasion, pas un second stock (S49).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`declarations_prealables`](declarations_prealables.md) | Société | nouvelle | Le récépissé de la déclaration de l'activité à la préfecture ; l'ancienne reste quand une nouvelle la remplace. |
| [`pieces_declaration_prealable`](pieces_declaration_prealable.md) | Société | nouvelle | Le fichier du récépissé ; remplacé sans être effacé. |
| [`livres_police`](livres_police.md) | Établissement | nouvelle | Le livre de police d'un établissement, ouvert par le propriétaire après la déclaration préalable. |
| [`rachats`](rachats.md) | Établissement | nouvelle | Une ligne du livre : le rachat d'un ou plusieurs objets à un vendeur, numéroté sans trou par établissement. |
| [`objets_rachetes`](objets_rachetes.md) | Établissement | nouvelle | Un objet d'un rachat : un rachat en lot en compte jusqu'à vingt. |
| [`mentions_rachat`](mentions_rachat.md) | Établissement | nouvelle | Une mention datée sous une ligne du livre : un complément, ou une correction qui justifie un mouvement de stock. |
| [`pieces_rachat`](pieces_rachat.md) | Établissement | nouvelle | Une pièce d'un rachat : photo de l'objet, bon signé ou copie de la pièce d'identité. |
| [`presentations_livre`](presentations_livre.md) | Établissement | nouvelle | Une présentation du livre aux autorités : le PDF daté produit, aussi au journal d'audit. |
| `controles_livre_cabinet` | Lien et établissement (société cliente) | supprimée | Table du cahier du 6 décembre 2026, jamais créée. Le bouton « Marquer contrôlé » devient l'état « Traitée » de suivis_pieces_cabinet, et le cabinet ne lit plus le livre (S130, décision du 7 décembre 2026). |

## `controles_livre_cabinet`

- Ancien nom : aucun (nouvelle table)
- Niveau : Lien et établissement (société cliente) · portée `SOCIETE`
- État : supprimée : Table du cahier du 6 décembre 2026, jamais créée. Le bouton « Marquer contrôlé » devient l'état « Traitée » de suivis_pieces_cabinet, et le cabinet ne lit plus le livre (S130, décision du 7 décembre 2026).

Colonnes : aucune ; la table disparaît avec sa migration de création, sans reprise.

## Du livre au stock : facture d'achat, lot et produit

Un objet d'occasion entre en stock une seule fois, et toujours par une facture d'achat. Pour un particulier, l'inscription crée cette facture, validée : son numéro est celui de la séquence de l'établissement et le n° de police est son n° d'origine ; chaque ligne est un objet (référence = n° de l'objet, description = l'objet, prix payé sans TVA déductible). Pour un professionnel, sa facture d'achat est saisie d'abord, avec une ligne « Lot d'occasion » : une description et ses montants HT, TVA et TTC de la facture, saisis et jamais recalculés (S149), sans nombre d'objets. Le livre la référence ensuite, en une ou plusieurs fois, par rachats.ligne\_achat\_id ; la facture du livre vise son rachat par factures\_achat.rachat\_id, unique ; rachats n'a pas de colonne facture\_achat\_id (S48).

Cinq règles s'ajoutent aux règles d'isolation :

1. RG-OCC-01 · Une seule entrée en stock par objet. Ni la ligne lot\_occasion ni la ligne objet\_occasion ne font entrer de stock : l'entrée vient de l'objet inscrit, une fois (unicité de mouvements\_stock.objet\_rachete\_id).
2. RG-OCC-02 · Le lot se contrôle au montant, pas au nombre. « Reste à inscrire » = total de la ligne moins la somme des prix des rachats qui la visent, en centimes entiers (S151) ; une inscription au-delà est refusée (rachats\_lot\_dans\_son\_total).
3. RG-OCC-03 · Tout reste dans l'établissement. La facture, sa ligne de lot, le rachat, l'objet et le produit portent le même etablissement\_id, et chaque clé est composée : un livre ne peut pas viser la facture d'un autre établissement, même de la même société. Le fournisseur d'un rachat, fiche de la société, se vise par (societe\_id, fournisseur\_id) (S123).
4. RG-OCC-04 · Rien ne se modifie. La facture créée par le livre suit le rachat (RG-BD-07) ; une erreur se corrige par une mention datée au livre, qui corrige le coût et justifie le mouvement de stock (S47), et, pour la facture d'un professionnel, par un avoir fournisseur (S150).
5. RG-OCC-05 · Un objet vendu ne se revend pas. Sa vente passe stock\_quantite à 0 et le retire des produits à vendre, sans l'archiver ; un avoir de vente le remet à 1 ; entre deux ventes simultanées du même objet, une seule passe (S85).
