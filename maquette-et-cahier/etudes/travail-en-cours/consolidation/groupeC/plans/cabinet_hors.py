import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/groupeC')
from moteur import Plan, M

p = Plan('cabinet-hors-des-etablissements.md')

# l. 18 : S236
p.sub(18, [
    ("le stock de chaque établissement ouvert (quantités et valeur à toute date)",
     "le stock de chaque établissement que le lien ou la déclaration ouvre (quantités et valeur à toute date)"),
    ("(décision du 09/12/2026).", "(décision du 09/12/2026) " + M('S236') + "."),
], ['S236'], "« chaque établissement ouvert » (devient « que le lien ou la déclaration ouvre »)")

# Après l'export d'un journal : case et rôles (S216)
p.ajouter(27, "    - L'export d'un journal ne demande que la case des pièces qu'il liste, jamais « Documents », qui ne vaut que pour les ZIP et CSV des téléchargements par période ; dans le dossier d'un cabinet lié, il se fait par le propriétaire, le signataire, le chef de mission et le collaborateur comptable, jamais par l'assistant ni par la consultation " + M('S216') + ".", ['S216'])

# l. 38 : foyer fiscal jamais lu depuis la société (S185, cible corrigée)
p.sub(38, [
    ("les données de paie et le foyer fiscal ne s'y lisent que par les comptes que désigne « Comptes et équipe ».",
     "les données de paie ne s'y lisent que par les comptes que désigne « Comptes et équipe », et le foyer fiscal d'un dirigeant, dossier du cabinet, ne s'y lit jamais (voir « Autres missions du cabinet »)."),
    ("et lui reste à la fin du lien.", "et lui reste à la fin du lien " + M('S185') + "."),
], ['S185'], "la lecture du foyer fiscal par les comptes que désigne « Comptes et équipe »")

p.construire()
