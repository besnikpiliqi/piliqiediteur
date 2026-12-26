import sys

def apply(path, reps):
    t = open(path, encoding='utf-8').read()
    for a, b in reps:
        n = t.count(a)
        assert n == 1, (path, n, a[:90])
        t = t.replace(a, b)
    open(path, 'w', encoding='utf-8').write(t)
    print('ok', path, len(reps))

d = sys.argv[1]
ECRANS = "les écrans de la caisse (vente au comptoir)"
LOI = "comme la loi le demande (caisse-et-clotures.md l. 17)"

apply(d + '/questions.md', [
 ("Jamais : la caisse de l'établissement, « Votre comptable », « Devis en ligne », « Stockage » (sa place grandit par tranches, QCAB9).",
  "Jamais : " + ECRANS + ", « Votre comptable », « Devis en ligne », « Stockage » (sa place grandit par tranches, QCAB9) ; son registre, ses clôtures automatiques et l'attestation restent, comme la loi le demande."),
 ("ses autres établissements, comptes, factures en plus et caisses restent payés.",
  "ses autres établissements, ses autres comptes et ses factures en plus restent payés."),
])

apply(d + '/proposition.md', [
 ("3. Jamais pour un cabinet : la caisse de l'établissement, « Votre comptable », « Devis en ligne », « Stockage » sans limite.",
  "3. Jamais pour un cabinet : " + ECRANS + ", « Votre comptable », « Devis en ligne », « Stockage » sans limite. Ses clôtures automatiques, son registre et l'attestation restent, comme la loi le demande."),
 ("1 Go de place compris, option « Caisse de l'établissement » à 20 € HT par établissement, comptes 5 €,",
  "1 Go de place compris, comptes 5 €,"),
 ("15 % de moins à l'année. Le stock des produits",
  "15 % de moins à l'année. La caisse (caisse sécurisée, ticket Z, clôtures, attestation) est comprise dans le forfait de toute société. Le stock des produits"),
 ("- **Jamais proposé à un cabinet** : la caisse de l'établissement (règle déjà écrite, abonnements-formules.md l. 54) ;",
  "- **Jamais proposé à un cabinet** : les écrans de la caisse (vente au comptoir : caisses personnelles, tickets, fond de caisse, comptage ; lot W28 ; restent son registre signé, ses clôtures automatiques du jour, du mois et de l'exercice, ses archives et l'attestation, comme la loi le demande : caisse-et-clotures.md l. 17) ;"),
 ("les factures en plus et au-delà, la caisse de l'établissement.",
  "les factures en plus et au-delà."),
 ("la caisse de l'établissement (un cabinet n'encaisse pas au comptoir : un paiement en espèces se note sur la facture),",
  "les écrans de la caisse (vente au comptoir : un cabinet n'encaisse pas au comptoir, un paiement en espèces se note sur la facture ; ses clôtures automatiques, son registre et l'attestation restent, comme la loi le demande),"),
 ("pas de caisse ; 20 factures comprises ;",
  "aucun écran de vente au comptoir ; 20 factures comprises ;"),
 ("(lot W27, lot W28, passage à la carte, puis cette proposition)",
  "(lot W28, passage à la carte, puis cette proposition)"),
])

# § 4 : repris mot pour mot de questions.md
p = d + '/proposition.md'
t = open(p, encoding='utf-8').read()
q = open(d + '/questions.md', encoding='utf-8').read()
assert t.count('**QCAB1 ·') == 1 and q.count('**QCAB1 ·') == 1
open(p, 'w', encoding='utf-8').write(t[:t.index('**QCAB1 ·')] + q[q.index('**QCAB1 ·'):])

apply(d + '/proposition-regles-tables-tests.md', [
 ("1. **Lot W27** (caisse) : déjà en partie dans les règles (commit fd76b5d0, option « Caisse de l'établissement », abonnements-formules.md l. 54 à 57).\n2. **Lot W28**",
  "1. **Lot W28**"),
 ("\n3. **Passage à la carte**", "\n2. **Passage à la carte**"),
 ("\n4. **Cette proposition**, en dernier.", "\n3. **Cette proposition**, en dernier."),
 ("Avant de l'appliquer, les propositions de la carte sont à rebaser sur les règles d'aujourd'hui : elles disent « caisse au comptoir » et « Des caisses », les règles disent maintenant « Caisse de l'établissement ».",
  "Avant de l'appliquer, les propositions de la carte sont à rebaser sur « pas d'option caisse, caisse au forfait » : leurs règles le sont déjà (commit e1a783f2), leur relevé du plan et des tables (`carte/releve-plan-et-tables.md`) pas encore."),
 # regle 1
 ("il n'a jamais la caisse de l'établissement, « Votre comptable », « Devis en ligne » ni « Stockage » ;",
  "il n'a jamais " + ECRANS + ", « Votre comptable », « Devis en ligne » ni « Stockage » ; chacun de ses établissements garde son registre signé, ses clôtures automatiques du jour, du mois et de l'exercice, ses archives et l'attestation, " + LOI + " ;"),
 # regle 10
 ("les autres établissements, comptes, factures en plus et au-delà et la caisse de l'établissement restent payés ;",
  "les autres établissements, les autres comptes, les factures en plus et au-delà restent payés ;"),
 # regle 34
 ("« le choix de son abonnement ne lui montre jamais la caisse au comptoir, les devis, le stock et la fidélité ») : devient « …ne lui montre jamais la caisse de l'établissement, « Devis en ligne », « Votre comptable » ni « Stockage » » ;",
  "« le choix de son abonnement ne lui montre jamais les devis, le stock et la fidélité, ni le lien avec un cabinet ou un expert-comptable déclaré pour lui-même ») : devient « …ne lui montre jamais " + ECRANS + ", « Devis en ligne », « Votre comptable » ni « Stockage », ni le lien avec un cabinet ou un expert-comptable déclaré pour lui-même » ;"),
 # regle 39
 ("au-delà du siège compris dans l'Offre cabinet, jamais de caisse ».",
  "au-delà du siège compris dans l'Offre cabinet »."),
 # tables
 ("`plafond_ht_centimes` nul, `prix_caisse_ht_centimes` nul, les autres prix",
  "`plafond_ht_centimes` nul, les autres prix"),
 ("`tarifs_abonnement_plafond_selon_offre` et `tarifs_abonnement_caisse_selon_offre` (nuls pour l'Offre cabinet, positifs pour la carte) ;",
  "`tarifs_abonnement_plafond_selon_offre` (nul pour l'Offre cabinet, positif pour la carte) ;"),
 ("4. **`periodes_caisse`** (carte T-09) : inchangée ; son déclencheur `periodes_caisse_jamais_en_cabinet` refuse déjà toute caisse d'un établissement d'un cabinet.",
  "4. **Vente au comptoir d'un cabinet** : aucune table de périodes. La règle : aucun écran ni aucune route de vente au comptoir pour un établissement d'un cabinet (base, route, action, menu caché). Elle ne touche ni son registre signé, ni ses clôtures automatiques du jour, du mois et de l'exercice, ni ses archives, ni l'attestation (caisse-et-clotures.md l. 17)."),
 # tests
 ("la caisse de l'établissement, « Votre comptable », « Devis en ligne » et « Stockage » refusés à un cabinet (base, route, action, tâche, menu caché) ;",
  "« Votre comptable », « Devis en ligne » et « Stockage » refusés à un cabinet (base, route, action, tâche, menu caché) ; aucun écran ni aucune route de vente au comptoir pour un établissement d'un cabinet (base, route, action, menu caché) ; dans ce même établissement, le registre signé, les clôtures automatiques du jour, du mois et de l'exercice, les archives et l'attestation sont là, et un paiement en espèces se note sur la facture ;"),
])

apply(d + '/ecrans-a-dessiner.md', [
 ("« Votre comptable », « Stockage », option « Caisse de l'établissement »), une fois",
  "« Votre comptable », « Stockage »), une fois"),
 ("Aucun écran d'un cabinet ne montre la caisse de l'établissement, « Votre comptable », « Devis en ligne » ni « Stockage », sauf la ligne grise qui dit qu'ils ne lui sont jamais proposés.",
  "Un cabinet n'a jamais " + ECRANS + ", « Votre comptable », « Devis en ligne » ni « Stockage » : seule la ligne grise dit qu'ils ne lui sont jamais proposés. Ses clôtures automatiques, son registre et l'attestation restent, " + LOI + "."),
 ("(caisse de l'établissement, « Votre comptable », « Devis en ligne », « Stockage ») ; vos clients",
  "(les écrans de la caisse pour la vente au comptoir, « Votre comptable », « Devis en ligne », « Stockage » ; le registre, les clôtures automatiques et l'attestation restent, comme la loi le demande) ; vos clients"),
 ("« Jamais proposé à un cabinet : la caisse de l'établissement, « Votre comptable », « Devis en ligne », « Stockage » »",
  "« Jamais proposé à un cabinet : " + ECRANS + ", « Votre comptable », « Devis en ligne », « Stockage » »"),
 ("- La caisse de l'établissement n'est jamais montrée à un cabinet (abonnements-formules.md l. 54) ;",
  "- Les écrans de la caisse (vente au comptoir) ne sont jamais montrés à un cabinet (lot W28) ; son registre signé, ses clôtures automatiques du jour, du mois et de l'exercice, ses archives et l'attestation restent, " + LOI + " ;"),
])

apply(d + '/critique-traitee.md', [
 ("1 Go compris, option « Caisse de l'établissement ».",
  "1 Go compris, caisse comprise dans le forfait."),
 ("- `periodes_caisse` refuse déjà un cabinet (`periodes_caisse_jamais_en_cabinet`).",
  "- Aucune table de périodes de caisse : la règle est « aucun écran ni aucune route de vente au comptoir pour un établissement d'un cabinet »."),
 ("- **Fonctions refusées** : caisse de l'établissement, « Votre comptable », « Devis en ligne », « Stockage ». Ce test remplace celui de « Stock et fidélité ».",
  "- **Refusés à un cabinet** : " + ECRANS + ", « Votre comptable », « Devis en ligne », « Stockage ». Ce test remplace celui de « Stock et fidélité ». Le registre, les clôtures automatiques, les archives et l'attestation restent, et sont testés."),
 ("- L'ordre est : lot W27, lot W28, passage à la carte, puis cette proposition.",
  "- L'ordre est : lot W28, passage à la carte, puis cette proposition."),
 ("- Les propositions de la carte disent encore « caisse au comptoir » : elles sont à rebaser sur les règles d'aujourd'hui (« Caisse de l'établissement », commit fd76b5d0) avant d'être appliquées.",
  "- Les propositions de la carte sont à rebaser sur « pas d'option caisse, caisse au forfait » avant d'être appliquées : leurs règles le sont déjà (commit e1a783f2), leur relevé du plan et des tables pas encore."),
 ("- « Caisse de l'établissement » remplace partout « caisse au comptoir » et « Caisses ».",
  "- La caisse n'est pas une option : elle est au forfait. Un cabinet n'a pas " + ECRANS + " ; son registre, ses clôtures automatiques et l'attestation restent."),
])
