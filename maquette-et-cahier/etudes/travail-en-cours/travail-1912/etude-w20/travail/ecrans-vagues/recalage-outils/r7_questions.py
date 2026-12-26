"""Recalage a38cd995 : questions.md (Q37, Q38, Q39, Q56, Q64, Q68, Q69 refaites ; Q73 ajoutée)."""
import re
import sys
F = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/questions.md'
s = open(F, encoding='utf-8').read()
D = "(décision de Claude, option recommandée) "
NOUVEAU = {
    37: ("Logistique Rivage : commission à 0 € par son forfait propre",
         D + "SAS Logistique Rivage, société de démonstration au forfait propre, a la commission du paiement en ligne à 0 €, prix que "
         "permet un forfait propre (commission-paiement-en-ligne.md l. 22). Sa page « Abonnement », sa fenêtre des fonctions, l'écran "
         "« Paiement en ligne » d'un de ses établissements et sa fiche dans l'espace de l'éditeur disent, mot pour mot, le texte de la "
         "règle pour ce prix : « Aucune commission pour PILIQI : seuls les frais de Stripe s'appliquent. » dans la bulle, « Aucune "
         "commission pour PILIQI. » sur la page « Paiement en ligne » (commission-paiement-en-ligne.md l. 28). Toutes les autres "
         "sociétés de démonstration ont le prix de la règle, 0,22 € TTC retenus par Stripe sur chaque paiement réussi par un lien."),
    38: ("Texte de la bulle de « Paiement par lien »",
         D + "Le relevé de W30 donnait pour la bulle « Paiement d'une facture par lien : 0,20 € HT par paiement, en plus des frais de "
         "Stripe ». Les lots prennent le texte de la règle, seul à faire foi : « Chaque paiement réussi par un lien : 0,22 € TTC pour "
         "PILIQI, en plus des frais de Stripe. » (commission-paiement-en-ligne.md l. 28). La porte de la vague B refuse le texte du "
         "relevé et tout ancien texte de la commission (0,20 € HT, 0,24 € retenus, trop retenu, remise d'une hausse du taux) sur toute "
         "page dessinée. La bulle se dessine sur chaque page « Abonnement » d'une entreprise qui nomme le forfait ; celle de la page "
         "publique des abonnements (SP8) se dessine en vague C, avec les cabinets (Q44)."),
    39: ("Données fixes des commissions de novembre 2027",
         D + "Les écrans de la commission prennent des données fixes, calculées par `vague-b-outils/calcul_vague_b.py` : 0,22 € TTC "
         "retenus par Stripe sur chaque paiement, la même somme dans tous les territoires ; pour chaque taux, le HT est le plus haut "
         "montant B tel que B + arrondi(B × taux) ne dépasse pas ce que Stripe a retenu, et la TVA le reste (commission-paiement-en-ligne.md "
         "l. 22 et l. 24). SAS Mobile Express : 42 paiements à 20 % (métropole), 9,24 € retenus, 7,70 € HT, TVA 1,54 € ; 10 à 8,5 % "
         "(Saint-Denis, La Réunion), 2,20 € retenus, 2,03 € HT, TVA 0,17 € ; 5 sans TVA (Cayenne · Centre, Guyane), 1,10 € ; total "
         "10,83 € HT, 1,71 € de TVA, 12,54 € TTC, égal à ce que Stripe a retenu, rien à rendre. SAS Maison Ferrand : 25 paiements en "
         "métropole, 5,50 € retenus, 4,58 € HT, TVA 0,92 €. Total du mois des deux sociétés : 82 paiements, 18,04 € retenus "
         "(15,41 € HT, 2,63 € de TVA, chaque facture gardant les siens). Prix unitaire HT d'une ligne : 0,183333 € à 20 %, 0,202765 € à "
         "8,5 %, 0,220000 € sans TVA ; montant HT d'une ligne par la différence de deux cumuls : 0,18 € ou 0,19 € à 20 %, 0,20 € ou "
         "0,21 € à 8,5 %, 0,22 € sans TVA."),
    56: ("Versements de Stripe : frais de Stripe et commission de PILIQI",
         D + "Chaque versement de Stripe de SAS Mobile Express montré dans la vague B garde son total des paiements, son net versé et sa "
         "ligne du relevé ; ce qu'il retenait sous « Frais » se partage entre les frais de Stripe et la commission de PILIQI, nombre de "
         "paiements × 0,22 € (commission-paiement-en-ligne.md l. 22 ; integrations-et-paiement-en-ligne.md l. 48) : VERS-7Q2F-1202 "
         "(Montreuil, 02/12/2027), 6 paiements, 1 420,06 €, frais de Stripe 27,28 €, commission 1,32 €, net 1 391,46 € ; VERS-9K4D-1130 "
         "(Vincennes), 2 paiements, 689,00 €, frais 14,96 €, commission 0,44 €, net 673,60 € ; VERS-4K9D-1206 (compte de la société, "
         "Paris 2 et Rennes 1), 3 paiements, 1 518,40 €, frais 22,87 €, commission 0,66 €, net 1 494,87 € ; VERS-7Q2F-1125, 4 paiements, "
         "frais 18,42 €, commission 0,88 €, net 842,17 € ; VERS-7Q2F-1118, 2 paiements, frais 11,36 €, commission 0,44 €, net 515,00 €. "
         "À l'affectation, la commission va en 4711, motif « Commission de PILIQI, facture attendue » (comptabilite-cloture-banque-et-"
         "tresorerie.md l. 37). L'onglet « Versements » de la page « Paiement en ligne » de l'établissement (N23.1-versements), que ne "
         "lisent que le propriétaire et le responsable (commission-paiement-en-ligne.md l. 28), montre la colonne « Frais de Stripe » et "
         "la colonne « Commission de PILIQI ». Les pages de la vague C qui montrent ces versements prennent les mêmes cas."),
    64: ("Statistiques de l'éditeur : place de toutes les sociétés et commissions du mois",
         D + "La page des statistiques (N25.18-statistiques-jour, le 03/12/2027) montre les deux données de "
         "administration-de-l-editeur.md l. 69 : « Place utilisée par toutes les sociétés : 146,3 Go », la place additionnée des 212 "
         "sociétés, au moins 10 (« moins de 10 sociétés » sinon), sans aucun nombre par société ; et « Commissions de novembre 2027, "
         "toutes les sociétés : 82 paiements, 18,04 € retenus par Stripe », lu dans `commissions_mois`, qui ne garde que le nombre et la "
         "somme retenue (commission-paiement-en-ligne.md l. 29), jamais par société (cas COM-NOV-TOUTES). La phrase « Aucun montant, "
         "aucune société : la page compte, … » devient « Aucune société nommée : la page compte, pour les seuls jours affichés, les "
         "tickets, factures et avoirs de tous les établissements, sans aucun montant de leurs ventes, et additionne la place utilisée par "
         "toutes les sociétés et les commissions de chaque mois ; un nombre inférieur à 10 s'affiche « moins de 10 ». Chaque lecture "
         "s'inscrit au journal de l'éditeur. »."),
    68: ("Remise d'une hausse du taux : sans objet",
         "Sans objet depuis les règles a38cd995 : la facture des commissions tire son HT et sa TVA de ce que Stripe a retenu, sans "
         "remise ni montant de l'arrondi (commission-paiement-en-ligne.md l. 24), et l. 38 ne demande plus d'écran de remise. L'écran "
         "W30-PDF-HAUSSE-TAUX et le cas ME-COM-HAUSSE sont retirés de la vague B ; un nouveau taux ne change que le taux de la ligne, au "
         "jour du paiement (l. 22)."),
    69: ("« À traiter » de l'éditeur : paiements illisibles et commissions possibles",
         D + "L'écran W30-A-TRAITER montre deux entrées « Paiement illisible, compte déconnecté » (administration-de-l-editeur.md "
         "l. 91), chacune avec le `fee_` de la commission de Stripe, la date du paiement, la somme retenue et « compte inconnu » : la "
         "première, du 28/11/2027, 0,22 €, dit « Commissions possibles de ce paiement, déjà nées chez PILIQI : », puis PS-7Q2F-0B14 et "
         "PS-7Q2F-0B15, de SAS Mobile Express (SIREN 005 569 900), et « Vérifiez-les à l'onglet « Commissions » avant tout "
         "remboursement. » ; la seconde, du 29/11/2027, 0,22 €, dit « Aucune commission possible de ce paiement chez PILIQI. ». Les "
         "références suivent la forme des références PILIQI des paiements de la maquette (PS-7Q2F-0A91). L'écran montre aussi "
         "l'entrée d'un remboursement fait chez Stripe par l'éditeur (Q73)."),
}
for q, (titre, corps) in NOUVEAU.items():
    rx = re.compile(r'^## Q%d\. .*?\n\n.*?(?=\n\n## Q|\Z)' % q, re.S | re.M)
    if len(rx.findall(s)) != 1:
        sys.exit('Q%d introuvable' % q)
    s = rx.sub(lambda m: '## Q%d. %s\n\n%s' % (q, titre, corps), s)
if '## Q73.' in s:
    sys.exit('Q73 existe déjà')
s = s.rstrip('\n') + '\n\n## Q73. Remboursement d\'une commission par l\'éditeur, son avoir, et la facture complémentaire\n\n' + D + (
    "Les règles a38cd995 demandent à l'écran l'entrée de « À traiter » d'un remboursement fait chez Stripe, l'avoir d'une commission "
    "remboursée par deux opérateurs et son PDF (commission-paiement-en-ligne.md l. 30 et l. 38 ; administration-de-l-editeur.md l. 30 "
    "et l. 91 ; abonnements.md l. 50). Données fixes : le 14/12/2027, l'éditeur rembourse à la main chez Stripe la commission du paiement "
    "PS-7Q2F-0A27 de Montreuil (métropole, 20 %), sur la facture des commissions de novembre 2027 de SAS Mobile Express, 0,22 € ; "
    "« À traiter » montre son entrée (société et SIREN, référence PILIQI, date et montant, jamais le `fr_`) ; le 15/12/2027, deux "
    "opérateurs en font l'avoir (W30-AVOIR-A-DEUX), qui cite la facture et porte une ligne au taux de sa facture : −0,18 € HT, TVA "
    "−0,04 €, −0,22 € TTC, déjà remboursé par Stripe, sans rien à payer ni crédit laissé (cas ME-AVOIR-COM ; W30-PDF-AVOIR-COMMISSION). "
    "La facture complémentaire des commissions de novembre 2027 porte une seule commission de Montreuil trouvée après la facture du "
    "mois : 0,18 € HT, TVA 0,04 €, 0,22 € TTC, « Retenu par Stripe : 0,22 € », déjà payée (cas ME-COM-COMPL ; W30-PDF-COMPLEMENTAIRE). "
    "Les écrans du trop retenu (W30-TROP-RETENU, W30-NOTE-A-DEUX) sont retirés : rien n'est jamais rendu (l. 22 à l. 24).\n")
open(F, 'w', encoding='utf-8').write(s)
print('ok')
