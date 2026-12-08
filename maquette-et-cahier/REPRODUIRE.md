# Reproduire la maquette à l'identique dans PILIQI

Ce guide explique comment construire, dans le vrai PILIQI, des écrans **identiques** à ceux de la maquette. Pour savoir *quoi* construire (tables, règles), il faut lire [ETAT.md](ETAT.md) et le cahier. Ce guide dit *comment* obtenir le même écran.

## Le principe

- **La cible, ce sont les images.** Chaque écran de la version 31 a une image dans `modeles/ecrans/` :
  - 229 écrans sur ordinateur, à 1440 px ;
  - les 74 écrans de l'établissement aussi sur téléphone, à 390 px.

  On les voit à la suite dans les galeries ([établissement](modeles/GALERIE-etablissement.md), [société](modeles/GALERIE-societe.md), [cabinet](modeles/GALERIE-cabinet.md)). [ECRANS.md](ECRANS.md) donne, pour chaque écran, sa route dans la maquette et les personnes qui y ont accès.
- **Ce qui doit être identique** :
  - les textes, mot pour mot ;
  - l'ordre des blocs, des champs et des colonnes ;
  - les boutons et leur place ;
  - les pastilles et leurs couleurs ;
  - les fenêtres, les confirmations, les messages (notifications, erreurs, états vides) ;
  - qui voit quoi ;
  - la mise en page sur téléphone.
- **On reproduit le rendu et le comportement, pas le code.** La maquette est du HTML et du JavaScript sans serveur. Dans PILIQI, chaque écran suit les conventions du dépôt : Filament 3, Livewire, une action pour chaque écriture, une policy, des tests.
- **La maquette a déjà l'apparence de Filament** : police Inter, gris de Tailwind, texte de 14 px. La couleur principale est celle du panneau de PILIQI :

  | Panneau | Couleur | Teinte dans la maquette (clair) |
  | --- | --- | --- |
  | cabinet | bleu ciel | `#0284C7` |
  | société | émeraude | `#059669` |
  | établissement | indigo | `#4F46E5` |

  Les composants natifs de Filament donnent donc l'essentiel. Le reste passe par des vues Blade et des feuilles CSS enregistrées par `FilamentAsset`, comme `resources/css/tableaux.css` et `charges.css` aujourd'hui.
- **La teinte exacte suit `App\Filament\CouleursLisibles`.** Cette classe fonce certaines teintes pour garder un contraste AA, selon la décision de l'éditeur du 15/11/2026. Si la maquette montre une teinte plus claire, c'est celle de `CouleursLisibles` qui reste.

## Où va chaque écran

| Dans la maquette | Panneau de PILIQI | Adresse |
| --- | --- | --- |
| route `{"v":"m", …}` : espace établissement | `app` | `/app/{uuid de l'établissement}` |
| routes `acc`, `ventes`, `achats`, `banque`, `fin`, `mc`, `mir`, `soc` : espace société | `societe` | `/societe/{uuid de la société}` |
| routes `home`, `queue`, `ech`, `msgs`, `team`, `params`, `audit`, `jur`, `dos` : espace cabinet | `cabinet` | `/cabinet/{uuid du cabinet}` |
| « Qui regarde » : une personne et son rôle | un compte, ses autorisations (`PermissionRegistry`) et les policies | — |
| « Accès refusé » dans la maquette | la policy refuse, et l'entrée n'est pas dans le menu | — |

## Les pièces de la maquette et leur équivalent

Les fonctions ci-dessous sont dans `maquette/demo/`. L'équivalent dans Filament est une proposition, à confirmer pour chaque écran.

| Dans la maquette | Ce que c'est | Proposition dans Filament |
| --- | --- | --- |
| `fiPage`, `pageHead` | titre, sous-titre, boutons en haut à droite | page : `getHeading()`, `getSubheading()`, `getHeaderActions()` |
| `fiTable`, `lxPage`, `lxTableau`, `lxBarre`, `lxFiltre`, `lxRech`, `lxTrier`, `lxPages` | liste avec recherche, filtres, tri, choix des colonnes, sélection, pagination | `Table` : `searchable()`, `filters()`, `sortable()`, `toggleable()`, `bulkActions()`, pagination |
| `lxTuiles`, boutons de filtre (« Tous », « Particuliers »…) | onglets au-dessus d'une liste | `getTabs()` de la page de liste |
| liste en cartes sur téléphone | une carte par ligne en écran étroit | colonnes `Split` / `Stack`, ou `contentGrid()` |
| `fiSec` | bloc titré d'une fiche ou d'un formulaire | `Section` (formulaire ou infolist) |
| `fiBtn`, `fiLink` | bouton ou lien d'action, avec couleur, icône, taille | `Action` : `color()`, `icon()`, `size()` |
| `fiModal`, `fiConfirm` | fenêtre, confirmation | `Action` avec `form()`, `requiresConfirmation()`, `modalWidth()` |
| `fiNotify`, `toast` | message bref après une action | `Notification::make()` |
| `bulleInfo` | le « i » qui s'ouvre d'un appui, à la place d'un long texte sous un champ (demande du propriétaire) | `hintIcon()` sur le champ ; sur téléphone, un survol ne suffit pas, il faut une `hintAction` ou un petit composant Blade qui s'ouvre au toucher |
| `chip`, `lxTag`, `fiBadge` | pastille d'état | colonne ou entrée en `badge()` avec `color()` |
| `navItem`, `fiNav` | menu de gauche, par groupes | `NavigationItem` et `navigationGroup`, **sans nombre** dans le menu |
| graphiques du tableau de bord | courbes et barres | widgets (`ChartWidget`), visibles seulement pour le propriétaire, ou pour un administrateur ou un responsable autorisé |
| caisse, devis, facture (douchette, lignes en Repeater, « Ajouter un produit » / « Ajouter un service ») | formulaires de vente | les formulaires qui existent déjà dans PILIQI : la maquette les a recopiés |

## La méthode, écran par écran

1. **Regarder le modèle.** Ouvrir l'image dans la galerie, puis l'écran en direct : ouvrir `maquette/piliqi-demo.html` et choisir la personne dans « Qui regarde », ou bien, depuis `maquette/` :

   ```bash
   node outils/capture.js piliqi-demo.html hperrin '{"v":"m","g":"MTR","t":"factures"}' modele.png 1440 clair pleine
   ```

   La personne et la route sont dans [ECRANS.md](ECRANS.md).
2. **Trouver son code.** Chercher le titre de l'écran dans `maquette/demo/*.js` (par exemple `grep -n "Factures d’achat" maquette/demo/*.js`). Chaque écran est une fonction `pg…`. Quand la même fonction est définie deux fois, c'est la plus tardive dans l'ordre de `build.py` qui compte.
3. **Tout relever** :
   - les textes exacts : les copier-coller, ne pas les retaper ;
   - l'ordre des blocs, les colonnes, les filtres ;
   - les actions et ce qu'elles écrivent ;
   - les états vides, les messages et les bulles « i » ;
   - qui y a accès (colonne « Accès » d'[ECRANS.md](ECRANS.md)) ;
   - ce que chaque rôle y voit autrement. La page de chaque compte ([COMPTES.md](COMPTES.md)) le montre : ses boutons, ses seuls documents, ses écrans refusés. Le même écran doit donner, dans PILIQI, la même vue pour le même rôle.
4. **Vérifier les tables.** Les tables doivent être dans l'onglet « Base de données » ([cahier/2-base-de-donnees/](cahier/2-base-de-donnees/0-index.md), un fichier par table). Si elles n'y sont pas, il faut les y écrire et les faire valider avant de coder.
5. **Construire** dans l'ordre « De A à Z » de [cahier/3-realisation.md](cahier/3-realisation.md).
6. **Comparer côte à côte.** Capturer l'écran construit dans PILIQI à 1440 px et à 390 px, en clair et en sombre, avec un test Pest en navigateur ou Playwright. Le mettre à côté de l'image modèle et corriger jusqu'à ce qu'il soit identique.
7. **Garder la preuve.** Un test Pest vérifie les textes clés, l'accès refusé aux autres rôles et chaque action.

## Les écarts permis, et ceux qui ne le sont pas

- Les données peuvent différer : celles de la maquette sont fictives.
- Quand Filament impose un détail mineur (la forme de la pagination, par exemple), on peut garder Filament. Si l'écart se voit, il faut demander au propriétaire.
- On ne retire jamais une fonction qui existe déjà dans PILIQI pour coller à la maquette : on la signale.
- Les règles de PILIQI (voir [README.md](README.md)) passent avant la maquette.

## Les jetons de style relevés dans la maquette

Ce sont les valeurs effectives, après toutes les feuilles CSS, relevées par `maquette/outils/jetons.js` dans chacun des trois espaces, en clair et en sombre. Les variables `--ac…` portent la couleur du panneau. Pour les écarts de teinte, voir plus haut `CouleursLisibles`.

| Jeton | cabinet · clair | société · clair | établissement · clair | cabinet · sombre | société · sombre | établissement · sombre |
| --- | --- | --- | --- | --- | --- | --- |
| `police du texte` | Inter, system-ui, -apple-system, "Segoe UI", Roboto, sans… | Inter, system-ui, -apple-system, "Segoe UI", Roboto, sans… | Inter, system-ui, -apple-system, "Segoe UI", Roboto, sans… | Inter, system-ui, -apple-system, "Segoe UI", Roboto, sans… | Inter, system-ui, -apple-system, "Segoe UI", Roboto, sans… | Inter, system-ui, -apple-system, "Segoe UI", Roboto, sans… |
| `taille du texte` | 14px | 14px | 14px | 14px | 14px | 14px |
| `fond de page` | rgb(249, 250, 251) | rgb(249, 250, 251) | rgb(249, 250, 251) | rgb(3, 7, 18) | rgb(3, 7, 18) | rgb(3, 7, 18) |
| `titre h1` | Inter 700 26px | Inter 700 26px | Inter 700 28px | Inter 700 26px | Inter 700 26px | Inter 700 28px |
| `--bg` | #F9FAFB | #F9FAFB | #F9FAFB | #030712 | #030712 | #030712 |
| `--sf` | #FFFFFF | #FFFFFF | #FFFFFF | #111827 | #111827 | #111827 |
| `--sf2` | #F9FAFB | #F9FAFB | #F9FAFB | #0B1120 | #0B1120 | #0B1120 |
| `--sf3` | #F3F4F6 | #F3F4F6 | #F3F4F6 | rgba(255,255,255,.05) | rgba(255,255,255,.05) | rgba(255,255,255,.05) |
| `--tx` | #030712 | #030712 | #030712 | #FFFFFF | #FFFFFF | #FFFFFF |
| `--tx2` | #4B5563 | #4B5563 | #4B5563 | #9CA3AF | #9CA3AF | #9CA3AF |
| `--tx3` | #6B7280 | #6B7280 | #6B7280 | #9CA3AF | #9CA3AF | #9CA3AF |
| `--ln` | #E5E7EB | #E5E7EB | #E5E7EB | rgba(255,255,255,.10) | rgba(255,255,255,.10) | rgba(255,255,255,.10) |
| `--ln2` | #D1D5DB | #D1D5DB | #D1D5DB | rgba(255,255,255,.20) | rgba(255,255,255,.20) | rgba(255,255,255,.20) |
| `--ac` | #0284C7 | #059669 | #4F46E5 | #38BDF8 | #34D399 | #818CF8 |
| `--ac-h` | #0369A1 | #047857 | #4338CA | #38BDF8 | #6EE7B7 | #818CF8 |
| `--ac-s` | #F0F9FF | #ECFDF5 | #EEF2FF | rgba(255,255,255,.05) | #0B2E24 | rgba(255,255,255,.05) |
| `--ac-t` | #0369A1 | #047857 | #4338CA | #38BDF8 | #6EE7B7 | #818CF8 |
| `--on-ac` | #FFFFFF | #FFFFFF | #FFFFFF | #FFFFFF | #022C22 | #FFFFFF |
| `--bar` | #18181B | #18181B | #18181B | #000000 | #000000 | #000000 |
| `--bar-ink` | #F4F4F5 | #F4F4F5 | #F4F4F5 | #F4F4F5 | #F4F4F5 | #F4F4F5 |
| `--bar-ink-2` | #A1A1AA | #A1A1AA | #A1A1AA | #A1A1AA | #A1A1AA | #A1A1AA |
| `--live` | #34D399 | #34D399 | #34D399 | #34D399 | #34D399 | #34D399 |
| `--ok` | #15803D | #15803D | #15803D | #4ADE80 | #4ADE80 | #4ADE80 |
| `--ok-s` | #F0FDF4 | #F0FDF4 | #F0FDF4 | rgba(34,197,94,.10) | rgba(34,197,94,.10) | rgba(34,197,94,.10) |
| `--warn` | #B45309 | #B45309 | #B45309 | #FBBF24 | #FBBF24 | #FBBF24 |
| `--warn-s` | #FFFBEB | #FFFBEB | #FFFBEB | rgba(245,158,11,.10) | rgba(245,158,11,.10) | rgba(245,158,11,.10) |
| `--bad` | #B91C1C | #B91C1C | #B91C1C | #F87171 | #F87171 | #F87171 |
| `--bad-s` | #FEF2F2 | #FEF2F2 | #FEF2F2 | rgba(239,68,68,.10) | rgba(239,68,68,.10) | rgba(239,68,68,.10) |
| `--info` | #1D4ED8 | #1D4ED8 | #1D4ED8 | #60A5FA | #60A5FA | #60A5FA |
| `--info-s` | #EFF6FF | #EFF6FF | #EFF6FF | rgba(59,130,246,.10) | rgba(59,130,246,.10) | rgba(59,130,246,.10) |
| `--chart` | #0EA5E9 | #059669 | #0EA5E9 | #38BDF8 | #34D399 | #38BDF8 |
| `--mark` | #FDE68A | #FDE68A | #FDE68A | #FDE68A | #FDE68A | #FDE68A |
| `--avc-bg` | #E0F2FE | #E0F2FE | #E0F2FE | #0C2A3D | #0C2A3D | #0C2A3D |
| `--avc-tx` | #075985 | #075985 | #075985 | #7DD3FC | #7DD3FC | #7DD3FC |
| `--avs-bg` | #D1FAE5 | #D1FAE5 | #D1FAE5 | #0B2E24 | #0B2E24 | #0B2E24 |
| `--avs-tx` | #065F46 | #065F46 | #065F46 | #6EE7B7 | #6EE7B7 | #6EE7B7 |
| `--sh` | 0 1px 2px 0 rgba(0,0,0,.05) | 0 1px 2px 0 rgba(0,0,0,.05) | 0 1px 2px 0 rgba(0,0,0,.05) | 0 1px 2px rgba(0,0,0,.4) | 0 1px 2px rgba(0,0,0,.4) | 0 1px 2px rgba(0,0,0,.4) |
| `--f-d` | "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif | "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif | "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif | "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif | "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif | "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif |
| `--f-b` | "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif | "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif | "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif | "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif | "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif | "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif |
| `--f-m` | ui-monospace,SFMono-Regular,Menlo,Consolas,monospace | ui-monospace,SFMono-Regular,Menlo,Consolas,monospace | ui-monospace,SFMono-Regular,Menlo,Consolas,monospace | ui-monospace,SFMono-Regular,Menlo,Consolas,monospace | ui-monospace,SFMono-Regular,Menlo,Consolas,monospace | ui-monospace,SFMono-Regular,Menlo,Consolas,monospace |
| `--top` | 92px | 92px | 92px | 92px | 92px | 92px |
| `--ring` | rgba(3,7,18,.05) | rgba(3,7,18,.05) | rgba(3,7,18,.05) | rgba(255,255,255,.10) | rgba(255,255,255,.10) | rgba(255,255,255,.10) |
| `--g50` | #F9FAFB | #F9FAFB | #F9FAFB | #F9FAFB | #F9FAFB | #F9FAFB |
| `--g100` | #F3F4F6 | #F3F4F6 | #F3F4F6 | #F3F4F6 | #F3F4F6 | #F3F4F6 |
| `--g200` | #E5E7EB | #E5E7EB | #E5E7EB | #E5E7EB | #E5E7EB | #E5E7EB |
| `--g300` | #D1D5DB | #D1D5DB | #D1D5DB | #D1D5DB | #D1D5DB | #D1D5DB |
| `--g400` | #9CA3AF | #9CA3AF | #9CA3AF | #9CA3AF | #9CA3AF | #9CA3AF |
| `--g500` | #6B7280 | #6B7280 | #6B7280 | #6B7280 | #6B7280 | #6B7280 |
| `--g600` | #4B5563 | #4B5563 | #4B5563 | #4B5563 | #4B5563 | #4B5563 |
| `--g700` | #374151 | #374151 | #374151 | #374151 | #374151 | #374151 |
| `--g800` | #1F2937 | #1F2937 | #1F2937 | #1F2937 | #1F2937 | #1F2937 |
| `--g900` | #111827 | #111827 | #111827 | #111827 | #111827 | #111827 |
| `--g950` | #030712 | #030712 | #030712 | #030712 | #030712 | #030712 |
| `--p50` | #F0F9FF | #ECFDF5 | #EEF2FF | #F0F9FF | #ECFDF5 | #EEF2FF |
| `--p100` | #E0F2FE | #D1FAE5 | #E0E7FF | #E0F2FE | #D1FAE5 | #E0E7FF |
| `--p400` | #38BDF8 | #34D399 | #818CF8 | #38BDF8 | #34D399 | #818CF8 |
| `--p500` | #0EA5E9 | #10B981 | #6366F1 | #0EA5E9 | #10B981 | #6366F1 |
| `--p600` | #0284C7 | #059669 | #4F46E5 | #0284C7 | #059669 | #4F46E5 |
| `--p700` | #0369A1 | #047857 | #4338CA | #0369A1 | #047857 | #4338CA |
| `--ok50` | #F0FDF4 | #F0FDF4 | #F0FDF4 | #F0FDF4 | #F0FDF4 | #F0FDF4 |
| `--ok100` | #DCFCE7 | #DCFCE7 | #DCFCE7 | #DCFCE7 | #DCFCE7 | #DCFCE7 |
| `--ok400` | #4ADE80 | #4ADE80 | #4ADE80 | #4ADE80 | #4ADE80 | #4ADE80 |
| `--ok500` | #22C55E | #22C55E | #22C55E | #22C55E | #22C55E | #22C55E |
| `--ok600` | #16A34A | #16A34A | #16A34A | #16A34A | #16A34A | #16A34A |
| `--ok700` | #15803D | #15803D | #15803D | #15803D | #15803D | #15803D |
| `--wa50` | #FFFBEB | #FFFBEB | #FFFBEB | #FFFBEB | #FFFBEB | #FFFBEB |
| `--wa100` | #FEF3C7 | #FEF3C7 | #FEF3C7 | #FEF3C7 | #FEF3C7 | #FEF3C7 |
| `--wa400` | #FBBF24 | #FBBF24 | #FBBF24 | #FBBF24 | #FBBF24 | #FBBF24 |
| `--wa500` | #F59E0B | #F59E0B | #F59E0B | #F59E0B | #F59E0B | #F59E0B |
| `--wa600` | #D97706 | #D97706 | #D97706 | #D97706 | #D97706 | #D97706 |
| `--wa700` | #B45309 | #B45309 | #B45309 | #B45309 | #B45309 | #B45309 |
| `--wa800` | #92400E | #92400E | #92400E | #92400E | #92400E | #92400E |
| `--da50` | #FEF2F2 | #FEF2F2 | #FEF2F2 | #FEF2F2 | #FEF2F2 | #FEF2F2 |
| `--da100` | #FEE2E2 | #FEE2E2 | #FEE2E2 | #FEE2E2 | #FEE2E2 | #FEE2E2 |
| `--da400` | #F87171 | #F87171 | #F87171 | #F87171 | #F87171 | #F87171 |
| `--da500` | #EF4444 | #EF4444 | #EF4444 | #EF4444 | #EF4444 | #EF4444 |
| `--da600` | #DC2626 | #DC2626 | #DC2626 | #DC2626 | #DC2626 | #DC2626 |
| `--da700` | #B91C1C | #B91C1C | #B91C1C | #B91C1C | #B91C1C | #B91C1C |
| `--in50` | #EFF6FF | #EFF6FF | #EFF6FF | #EFF6FF | #EFF6FF | #EFF6FF |
| `--in100` | #DBEAFE | #DBEAFE | #DBEAFE | #DBEAFE | #DBEAFE | #DBEAFE |
| `--in400` | #60A5FA | #60A5FA | #60A5FA | #60A5FA | #60A5FA | #60A5FA |
| `--in500` | #3B82F6 | #3B82F6 | #3B82F6 | #3B82F6 | #3B82F6 | #3B82F6 |
| `--in600` | #2563EB | #2563EB | #2563EB | #2563EB | #2563EB | #2563EB |
| `--in700` | #1D4ED8 | #1D4ED8 | #1D4ED8 | #1D4ED8 | #1D4ED8 | #1D4ED8 |
| `--ring2` | rgba(3,7,18,.10) | rgba(3,7,18,.10) | rgba(3,7,18,.10) | rgba(255,255,255,.20) | rgba(255,255,255,.20) | rgba(255,255,255,.20) |
| `--qp` | #7A2E9E | #7A2E9E | #7A2E9E | #E2AEF5 | #E2AEF5 | #E2AEF5 |
| `--qp-s` | #F4E9FB | #F4E9FB | #F4E9FB | #341A41 | #341A41 | #341A41 |
