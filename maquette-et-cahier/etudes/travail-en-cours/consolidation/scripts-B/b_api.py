import sys
sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/consolidation/scripts-B")
from lib import construire, lire, mention, add_mention, sub

NOM = "api-et-webhooks.md"
A = lire(NOM)
FIN = len(A) - (1 if A[-1] == "" else 0)

ops = {}
DISP_API = "règle de l'API refusée le 15/12/2026 (jetons, ressources, forme, limites, journaux, webhooks et leurs envois, lectures hors portée)"

# chemins : retirer ce qui attrape les fichiers des notifications de Stripe et toute ressource de Laravel
ops[7] = ("drop", ["S250"], None, "`app/Http/Resources/**`, qui chargeait ce fichier pour toute ressource de Laravel")
ops[11] = ("repl", ['  - "**/*{JetonApi,AdresseWebhook,EnvoiWebhook,AppelApi}*"'], ["S250"],
           "le motif `Webhook`, qui attrapait les fichiers des notifications de Stripe")
ops[12] = ("repl", ['  - "**/*{JetonApi,AdresseWebhook,EnvoiWebhook,AppelApi}*/**"'], ["S250"],
           "le motif `Webhook`, qui attrapait les fichiers des notifications de Stripe")

seule = add_mention(
    "- L'API publique, ses webhooks et OAuth 2.0 ne se font pas (décision de l'éditeur du 15/12/2026) : aucune route `/api`, "
    "aucun jeton, aucune adresse de webhook, aucun écran ni aucune entrée de menu « API et webhooks », aucune ligne de journal "
    "ni de conservation propre à l'API, et rien dans la démonstration. Une écriture de PILIQI vient toujours d'un écran, de SUPER PDP, "
    "d'une notification de Stripe, du livre de police ou d'une tâche de PILIQI. Si l'éditeur revient sur sa décision, ce fichier "
    "se réécrit depuis l'étude de la partie 22.",
    mention(["S250"]),
)

# la ligne unique remplace l'en-tête (l. 16) et reprend la décision du 15/12/2026 (l. 21)
ops[16] = ("repl", [(seule, [16, 21], [20])], ["S250"],
           "« tout ce fichier ne vaut que si l'éditeur accepte l'API (Q22.1, ouverte) », « ses écrans se dessinent dans la maquette » et la liste de ce que d'autres thèmes tiennent")
for n in range(17, FIN + 1):
    if A[n - 1] == "":
        ops[n] = ("drop", ["S250"], None, "ligne vide")
    elif A[n - 1].startswith("#"):
        ops[n] = ("drop", ["S250"], None, "titre de section : " + A[n - 1])
    else:
        ops[n] = ("drop", ["S250"], None, DISP_API)
ops[20] = ("drop", ["S250"], None, "l'accord écrit attendu de l'éditeur, qui a refusé l'API le 15/12/2026")
ops[21] = ("drop", ["S250"], None, "« ce fichier se garde seulement pour le cas où l'éditeur reviendrait sur sa décision » : il se réécrit alors depuis l'étude de la partie 22")

construire(NOM, ops)
