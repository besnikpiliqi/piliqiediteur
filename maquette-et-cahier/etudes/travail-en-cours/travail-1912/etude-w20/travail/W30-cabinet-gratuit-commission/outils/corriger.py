p = "outils/generer.py"
s = open(p, encoding="utf-8").read()

def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)

# Point 2 : la retenue ne solde la facture que si elle est TTC.
r("la facture mensuelle de PILIQI, importée en charge chez la société, est déjà réglée et ne doit être ni débitée par `EncaissementEditeur` ni relancée.",
  "si la retenue couvre le montant TTC, la facture mensuelle de PILIQI, importée en charge chez la société, est déjà réglée et ne doit être ni débitée par `EncaissementEditeur` ni relancée ; si la retenue est HT ou si la commission se prélève à part (point ouvert 3), il reste une somme à encaisser, donc un moyen de paiement et un impayé possible, même pour un cabinet gratuit.")
r("\"C : aucun impayé de commission si la retenue est choisie ; G : suspension sans objet pour un cabinet gratuit sans facture.\"",
  "\"C : aucun impayé de commission si la retenue est TTC, sinon la TVA ou la commission reste à encaisser ; G : suspension sans objet pour un cabinet gratuit sans rien à payer.\"")
r("\"C : jamais de débit pour une commission déjà retenue.\"",
  "\"C : jamais de débit pour ce qui est déjà retenu ; avec une retenue HT, débit de la TVA seule.\"")
r("\"Avec la retenue par Stripe, aucun impayé de commission n'existe. Ce qui reste payant",
  "\"Avec une retenue TTC par Stripe, aucun impayé de commission n'existe ; avec une retenue HT ou un prélèvement à part, un impayé reste possible. Ce qui reste payant")
r("la facture de PILIQI est-elle la seule pièce qu'il reçoit (sans moyen de paiement ni impayé avec la retenue).",
  "la facture de PILIQI est-elle la seule pièce qu'il reçoit (sans moyen de paiement ni impayé seulement si la retenue est TTC).")
r("marquée réglée par la retenue.", "marquée réglée à hauteur de ce qui a été retenu.")

# Point 3 : confidentialité avec un seuil de 1.
r("Le cabinet ne doit voir que « condition remplie » ou « non remplie », calculé par une tâche, sans nom ni montant.",
  "Un simple « condition remplie » ou « non remplie » ne protège pas avec un seuil de 1 : le cabinet qui n'a qu'un client invité sait de qui il s'agit. La définition d'« abonné » (point ouvert 7) décide : si c'est « lien actif avec « Votre comptable » », le cabinet voit déjà le lien finir (`abonnements-formules.md:28`), la fuite est faible ; si c'est « facture payée » ou « sans impayé », la perte de la condition révélerait un impayé, que `abonnements.md:38` cache. Dans les deux cas, ni nom ni montant à l'écran.")

# Point 4 : lignes ajoutées.
r('    (1332, "Prestataire de paiement en ligne",',
  '    (1025, "Honoraires", "EF-M17-05 : honoraires du cabinet, factures ordinaires de son établissement de facturation", "C : payés par lien, ils portent la commission (point ouvert 8).", "L82"),\n    (1332, "Prestataire de paiement en ligne",')
r('    (10514, "impayé",',
  '    (10480, "ne touche jamais", "« L\'éditeur ne touche jamais l\'argent d\'une société pour un tiers »", "C : à revoir avec R380 : l\'éditeur retient sa propre commission, pour lui-même.", "L82"),\n    (10514, "impayé",')
r('    (11869, "Contrat",',
  '    (11867, "R403", "Table des points : R403, paiement de l\'abonnement (prélèvement SEPA ou carte)", "C : la retenue sur les paiements est un troisième mode de règlement.", "L83"),\n    (11868, "R404", "Table des points : R404, retard, impayé, suspension", "C : selon le point ouvert 3, pas d\'impayé de commission ; G : cabinet gratuit.", "L83"),\n    (11869, "Contrat",')
r('    (2891, "tâche du 1er",',
  '    (2888, "Complète", "L83 : la prise de la Complète transforme l\'invitation « En attente » en lien", "Carte : « Votre comptable » ; G : ce geste remplit la condition de gratuité, dans la même transaction.", "L83"),\n    (2891, "tâche du 1er",')
r('    (2905, "changement de formule",',
  '    (2895, "suit sa formule", "L83, règles appliquées : « L\'abonnement d\'un cabinet suit sa formule »", "G : renvoi périmé, à remplacer par la gratuité sous condition.", "L83"),\n    (2905, "changement de formule",')
r('    (4940, "garde",', '    (4940, "garde",')
r('    (5050, "Stripe",',
  '    (4949, "L82", "Écart relevé : L82 dépend de L90, L97, L103 et des lots de vente", "F : la dépendance de L82 à la garde de L90 tombe ; C : L83 lit les commissions que L82 écrit, donc dépend de L82.", "L82, L83"),\n    (5050, "Stripe",')
r('    (17, "avec ou sans clients", "Résumé 1',
  '    (128, "frais de plateforme", "Sources : « aucun paiement ne porte de frais de plateforme » : faux avec la commission."),\n    (137, "neuf fonctions", "« neuf fonctions » : huit."),\n    (195, "commission est interdite", "Base de QCAB2 (mois offerts au cabinet) : reste exact en droit ; la gratuité sous condition d\'un client est à soumettre à un professionnel."),\n    (17, "avec ou sans clients", "Résumé 1')

# Point 5 : plafond.
r('(le prix n\'est pas discuté).",\n]',
  '(le prix n\'est pas discuté).",\n    "Plafond de la carte : sans « Paiement par lien », forfait et fonctions font 82 € ; le plafond reste à 79 € HT tant que l\'éditeur ne dit rien d\'autre.",\n]')

# Precedent de cle et ecran d'accueil.
r("comme `lignes_facture_editeur`), `(etablissement_id, paiement_en_ligne_id)`,",
  "comme `lignes_facture_editeur`, précédent pour cette seule clé), `(etablissement_id, paiement_en_ligne_id)` (référence d'une table de niveau Société vers une table d'établissement : aucun précédent relevé, forme à valider avec `tables-de-la-base.md`),")
r(" ; une ligne d'accueil « Vos 0,20 € par paiement ».", ".")

# Point 1 : croisement W29, plan compris.
debut = s.index('o.append("## 4. Lignes que W29 touche aussi")')
fin = s.index('po = [')
bloc = '''o.append("## 4. Lignes que W29 touche aussi")
o.append("")
o.append("Croisement avec `W29-proprietaire-vend/releve-cahier-et-plan.md` (parties 2 et 5) et `releve-regles.md`.")
o.append("")
o.append("### 4.1 Mêmes lignes")
o.append("")
o.append("| Ligne | W30 | W29 |")
o.append("|---|---|---|")
o.append("| `.claude/rules/integrations-et-paiement-en-ligne.md:34` (qui crée le lien ; « Sans « Paiement par lien », le mode ne se montre pas ») | F : la phrase tombe ; C : le coût s'annonce | A13 : la réserve du propriétaire s'efface |")
o.append("| `plan-parties/donnees/regles-par-partie.tsv` et `lignes-regles.tsv`, l. 2438 (copie de la règle ci-dessus) | données dérivées : se régénèrent | même ligne |")
o.append("| `4-a-faire-verifier-par-un-professionnel.md:10257` (R385) | C : annonce du coût | propriétaire qui vend |")
o.append("| `2-base-de-donnees/liens_paiement.md:67` (garde de l'auteur du lien) | C : annonce du coût | propriétaire qui vend |")
o.append("")
o.append("### 4.2 Mêmes fichiers, autres lignes")
o.append("")
o.append("| Fichier | Lignes W30 | Lignes W29 |")
o.append("|---|---|---|")
o.append("| `plan-parties/sortie/etablissement/factures.md` | 56 | 31, 60, 101, 102, 103, 105, 109, 116, 140 |")
o.append("| `plan-parties/sortie/etablissement/tableau-de-bord.donnees.md` | 48 | 20, 81 |")
o.append("| `plan-parties/sortie/etablissement/tableau-de-bord.donnees-2.md` | 27 | aucune |")
o.append("| `.claude/rules/cabinets.md` | 101 | 25 |")
o.append("| `.claude/rules/production-comptable-du-cabinet.md` | 28 à 30 (point ouvert 8) | 28 (C27, « Émettre ») : la l. 28 est commune si le point 8 la touche |")
o.append("| `.claude/rules/administration-de-l-editeur.md` | écran des commissions | 51 |")
o.append("| `5-plan-de-construction.md` | voir 1 | 27 lignes, aucune de celles relevées ici |")
o.append("")
o.append("W29 ne relève aucune mention dans `decoupage/autres.json`, `societe.json` et `cabinet.json` ; ses lignes de `decoupage/etablissement.json` ne sont pas citées par ce relevé. Ordre proposé : W29 d'abord sur les lignes du 4.1, puis W30.")
o.append("")
'''
s = s[:debut] + bloc + s[fin:]

# Controle automatique du croisement avec le plan du cahier.
r('("5-plan-de-construction.md", 722)}',
  '("5-plan-de-construction.md", 722)}\nW29 |= {("5-plan-de-construction.md", n) for n in (345, 461, 476, 615, 820, 823, 1145, 1179, 1180, 1201, 1206, 1213, 1251, 1330, 1563, 1568, 1715, 3088, 3123, 3472, 5342, 5353, 5415, 5420, 5433)}')
open(p, "w", encoding="utf-8").write(s)
