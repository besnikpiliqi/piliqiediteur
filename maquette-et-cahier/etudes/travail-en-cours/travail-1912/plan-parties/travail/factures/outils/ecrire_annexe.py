import json
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'
T=P+'travail/factures/'
parts=json.load(open(P+'donnees/parties.json',encoding='utf-8'))['parties']['etablissement/factures']
c=json.load(open(T+'compte.json'))
fm='---\npaths:\n'+''.join(f'  - "{p}"\n' for p in parts['paths'])+'---\n\n'
tete=f'''# Factures · etablissement · écrans et boutons

Annexe de `factures.md` (section 3). Elle décrit les 47 écrans de la partie, leurs 159 pages (chemins sous `maquette-et-cahier/`, de la forme `<dossier>/<code>-<état>.html`, images `-clair-1280`, `-clair-390`, `-sombre-1280`, `-sombre-390` en `.webp`), qui les voit, leurs états et chacun de leurs boutons.

Compte des boutons : {c['tot']}, soit les 571 du relevé de la maquette (`donnees/parties/etablissement/factures.ecrans.json`) et {c['ajouts']} trouvés en relisant chaque page (marqués d'un astérisque : boutons des fenêtres d'envoi, « Réimprimer », « Créer le modèle », « Rembourser », « Noter une preuve »…). Parmi eux, {c['autres']} viennent de pages d'autres parties montrées dans un écran d'ici (E12.6, N23.3, N7.3) : chacun est nommé dans son écran et décrit dans sa partie. Les {c['tot']-c['autres']} autres renvoient chacun à une famille ci-dessous, qui dit ce qu'il fait, le droit qu'il demande, ce qu'il écrit (table et partie dont l'action écrit), son jeton de demande répétée (`demandes-repetees.md`:14–18 et :33) et sa ligne au journal d'audit de la société (`emails-audit-fichiers.md`:38 et :48 ; `demandes-repetees.md`:15, :31, :33) ; pour les tables de la partie, les colonnes écrites (`cahier/2-base-de-donnees/`). « ×n » : le même bouton relevé n fois dans l'écran, dans des états différents. « (fenêtre) » : dans une fenêtre.

Droits (référentiel `cahier/2-base-de-donnees/referentiel_autorisations_etablissement.md`, `comptes-et-equipe.md`:32–38 et :53–55) : « voir » `facture.view` (un vendeur ne voit que ses factures sans `facture.view_toutes`, `tableau-de-bord.md`:14) ; « vente » `facture.create` et `facture.emettre`, autorisations de vente, du propriétaire seulement là où « Je vends moi-même ici » est cochée, d'un administrateur ou d'un observateur seulement si elles lui sont cochées ; « envoyer » `facture.envoyer` ; « justifier » `facture.justifier`. Un geste qui ne change que l'affichage n'appelle jamais le serveur ; tout geste qui écrit relit sa cible par son uuid dans l'établissement actif, la refuse comme absente hors de lui, et rend toute erreur métier en alerte claire.

## Familles de boutons

'''
fam=open(T+'familles-table.md',encoding='utf-8').read()
sec=open(T+'ecrans-sections.md',encoding='utf-8').read()
txt=fm+tete+fam+'\n## Écrans\n\n'+sec
open(P+'sortie/etablissement/factures.ecrans.md','w',encoding='utf-8').write(txt)
print(len(txt))
