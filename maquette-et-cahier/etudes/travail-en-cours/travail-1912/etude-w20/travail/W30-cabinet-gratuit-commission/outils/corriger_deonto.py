import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()

def r(avant, apres):
    global s
    assert s.count(avant) == 1, (s.count(avant), avant[:80])
    s = s.replace(avant, apres)

r("aucune ne contient d'article de l'ordonnance de 1945 (seulement sa fiche), rien du décret de 2012, ni les articles de codes cités en D10, D16 à D19.",
  "aucune ne contient d'article de l'ordonnance de 1945 (seulement sa fiche), rien du décret de 2012, ni les articles de codes cités en D14, D16, D17 et D18. Les deux articles de D15 propres à ce point (L. 121-2 et L. 121-3) n'ont pas été cherchés dans ces mises à jour : leur version est celle de l'archive du 08/11.")
r("Les articles cités ci-dessous n'ont pas changé par les décrets de 2025 : dans la plage 141 à 163 relue, seul l'art. 161 (confraternité, conciliation) a une version nouvelle, du 12/06/2025.",
  "Articles relus dans LEGI : 141, 144 à 147, 150 à 152, 155 à 158 et 161 à 163. Parmi eux, les décrets de 2025 n'ont changé que l'art. 161 (confraternité, conciliation), version du 12/06/2025.")
r("La question porte sur une commission, pas sur une gratuité. https://www.bretagne.experts-comptables.fr/faq/",
  "Et : « L'opération ne pourra être réalisée que sous la forme d'une activité commerciale et non d'un acte d'intermédiaire. » Le cas est celui d'un éditeur qui propose au cabinet un partenariat rémunéré (vente du logiciel ou apport d'affaires), pas celui d'une gratuité. https://www.bretagne.experts-comptables.fr/faq/")
r("apport d'affaires sans travail effectif interdit ; rémunération admise pour une prestation réelle, le client informé du montant avant.",
  "apport d'affaires sans travail effectif interdit ; rémunération admise pour une prestation réelle, sous trois conditions : le client informé du montant avant ; pas de rémunération récurrente pour un travail fait une seule fois (à noter : l'accès gratuit est permanent) ; inscription à l'ORIAS pour l'intermédiation en assurance ou en banque.")
r("| D4, D5, D7 | Aucune récompense ; le cabinet reste libre d'utiliser d'autres logiciels et le client de refuser ; le cabinet informe son client (§ 4) ; question à l'Ordre. |",
  "| D4, D5, D7 | Aucune récompense ; le cabinet reste libre d'utiliser d'autres logiciels et le client de refuser ; à la fin d'un lien, le dossier reste lisible sans frais, ce qui réduit l'intérêt à retenir un client ; le cabinet informe son client (§ 4) ; question à l'Ordre. |")
r("Si c'est un acte d'intermédiaire : accessoire, risque apprécié avant, objet social, assurance, et aucune rémunération autre que celle du client. En sens contraire :",
  "Le conseil régional de Bretagne, pour un partenariat rémunéré avec un éditeur, écarte l'acte d'intermédiaire (D12). Si c'en est un malgré cela : accessoire, risque apprécié avant, objet social, assurance, et « toute autre rémunération » que celle du client exclue (§ 17), ce qui repose la question de l'accès gratuit (D1). En sens contraire :")
r("| D2, D11 | Poser la question à l'Ordre ;", "| D2, D11, D12 | Poser la question à l'Ordre ;")
r("Le cabinet n'invite que ses clients, avec leur accord, et reste libre d'utiliser d'autres logiciels.\n",
  "Le cabinet n'invite que ses clients, avec leur accord, et reste libre d'utiliser d'autres logiciels.\n> À la fin d'un lien, le dossier reste lisible sans frais, et les factures d'honoraires déjà émises restent corrigeables, payables et relançables ; aucune nouvelle ne s'émet.\n")
r("> « [Cabinet] utilise ce logiciel gratuitement et ne reçoit rien de l'éditeur quand vous vous abonnez.",
  "> « [Cabinet] utilise ce logiciel gratuitement et ne reçoit aucune commission de l'éditeur. Votre abonnement lui permet de suivre votre dossier dans ce logiciel sans frais pour lui.")
r("« Ne reçoit rien » doit rester vrai : aucune offre au cabinet liée à un client.",
  "La deuxième phrase dit au client l'intérêt du cabinet (R1). « Aucune commission » doit rester vrai : aucune offre au cabinet liée à un client.")

debut = s.index("> « Un éditeur de logiciel de gestion")
fin = s.index("## 6. Lignes communes avec W29")
s = s[:debut] + """> « Un éditeur de logiciel de gestion donne à tout cabinet inscrit à l'Ordre l'accès gratuit à son logiciel, sans condition de nombre de clients, sans limite de membres ni de place, sans autre contrepartie et sans rien lui verser. Le cabinet ne peut s'en servir, pour ses travaux comme pour la facturation de ses honoraires, qu'avec ses clients abonnés à ce logiciel, qui paient leur abonnement, dont la fonction qui les relie au cabinet. Le cabinet peut inviter un client à s'abonner : l'invitation part à son nom, et cette fonction payante y est cochée d'avance.
> 1. Cet accès gratuit est-il compatible avec l'article 24 de l'ordonnance de 1945 et les articles 145 et 146 du décret n° 2012-432 ?
> 2. Cette invitation est-elle un acte d'intermédiaire au sens de la norme agréée le 12 mars 2021 (§ 6) ? Un tel acte est-il admis avec un éditeur de logiciel, et à quelles conditions (§ 13 et 17) ?
> 3. Quelle information le cabinet doit-il donner à son client ?
> 4. Où lire la doctrine annoncée au 81e Congrès sur la rémunération par un tiers ? »

""" + s[fin:]

r("| `production-comptable-du-cabinet.md`, l. 28 et 29 | Honoraires à facturer, facture d'honoraires | Clients liés seulement |\n",
  """| `production-comptable-du-cabinet.md`, l. 28 et 29 | Honoraires à facturer, facture d'honoraires | Clients liés seulement |
| `production-comptable-du-cabinet.md`, deux ajouts en fin de fichier | Débours ; honoraires en montants hors taxe | Même facturation des honoraires ; le texte ne change pas la gratuité |
| `equipe-du-cabinet.md`, l. 67 | Lettre de mission (honoraires hors taxe) | Voisine : W30 y touche la signature d'un client hors de PILIQI (l. 69) |
| `missions-du-cabinet.md`, l. 47 | Foyer fiscal : W29 y écrit déjà que sa lettre et ses honoraires se tiennent hors de PILIQI (décision du 23/12) | À accorder avec Q10 (foyer gardé, rattaché au dossier d'un client lié) |
| `CLAUDE.md`, l. 107 | Rappel sur la vente du propriétaire | Seulement si W30 ajoute un rappel au sommaire |

`equipe-du-cabinet.md`, l. 63 (établissement de facturation) : la critique la dit commune, `proposition.json` ne la contient pas. Les l. 15 et 58 de ce fichier sont dans W29 sans lien avec la gratuité. Lignes communes liées à la commission : `recherche.md`, § 7.
""")
r("7. BOFiP et référentiel de l'Ordre lus sur des copies du 22/12/2026.\n",
  "7. BOFiP et référentiel de l'Ordre lus sur des copies du 22/12/2026.\n8. Association de gestion et de comptabilité (non membre de l'Ordre, D10) : réponse peut-être différente ; non posé dans la question pour la garder courte.\n9. Art. 142, 143, 148, 149, 153, 154, 159 et 160 du code : lus seulement dans le recueil de l'Ordre de mars 2024, pas dans LEGI.\n")
open(p, 'w', encoding='utf-8').write(s)
