# Étude : les formules d'abonnement de PILIQI

Décision de l'éditeur du 14/12/2026 (`/home/user/piliqiediteur/.claude/rules/abonnements.md`, ligne « Plusieurs formules ») : plusieurs formules, de la formule de base à la formule complète, qui a toutes les fonctions de PILIQI.
- La base est bon marché, avec des limites. Exemple de l'éditeur : 15 € par mois et 50 factures.
- Claude construit les formules d'après celles des logiciels comparables, adaptées à PILIQI et à ses règles.
- Les prix et les limites restent soumis à l'accord écrit de l'éditeur (Q24.1). Sans réponse, l'option a vaut pour les images de la maquette, et le code de l'abonnement attend l'accord.

Tu écris seulement dans `/tmp/claude-0/s/776445562285/scratchpad/comparaison/formules/`. Tu ne touches à aucune page de la maquette, ni aux règles, ni au cahier. Tu ne fais aucun commit et tu ne lances aucun agent. Lance Python avec `python3 -I`.

## Vie privée

- Tu ne lis que des pages publiques (pages des prix, centres d'aide) et tu fais des recherches générales.
- Tu n'envoies à aucun site rien sur PILIQI, son éditeur ou ce projet.
- Tu ne crées aucun compte, ne remplis aucun formulaire et ne demandes aucun devis.

## Lire d'abord

- `/home/user/piliqiediteur/.claude/rules/abonnements.md`, en entier. Note surtout :
  - la ligne « Formule » : un prix mensuel HT par établissement compté, des limites et des fonctionnalités datées, et une nouvelle formule datée pour tout changement ;
  - le cabinet sans établissement ouvert ;
  - « Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais… » ;
  - le changement de prix ;
  - la résiliation ;
  - la page publique des abonnements.
- `/home/user/piliqiediteur/CLAUDE.md` en entier, et les règles qu'une limite toucherait : `caisse-et-clotures.md`, `facture-electronique.md`, `documents-de-vente.md`, `paiements-et-avoirs.md`, `comptes-et-equipe.md`, `cabinets.md`, `societe-et-etablissements.md`, `donnees-personnelles.md`.
- Ce que fait PILIQI : `/tmp/claude-0/s/776445562285/scratchpad/site-public/tout/inventaire.md`. Il compte 185 fonctions, chacune avec sa règle et son écran.
- Les études des sites : `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier/9-site-public/etude-des-sites-gestion.md` et `etude-des-sites-caisse-et-metiers.md`. Elles notent déjà des prix ; relis-les avant de chercher.
- Les idées du site sur les abonnements, dans `idees-des-pages.md` du même dossier : cherche « Abonnements ».
- La page actuelle des abonnements : `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/site-public/SP8-abonnements.html`.
- Les écrans de l'abonnement dans la maquette : environ 190 pages montrent « 49 € », le prix d'images actuel (Q24.1, option a du 13/12). Relève-les par script, sous `.../en-cours/`, hors `depart-*`.

## Ce que tu regardes

Les formules d'au moins vingt logiciels vendus en France, dans quatre familles :
- **caisse** : par exemple SumUp, Zettle, Lightspeed, Zelty, L'Addition, Tiller, Hiboutik, Tactill, Square, Cashpad ;
- **facturation et gestion** : par exemple Axonaut, Sellsy, Henrri, Abby, Evoliz, Odoo, EBP, Sage ;
- **comptabilité et banques** : par exemple Pennylane, Tiime, Indy, Dougs, Qonto, Shine ;
- **offres pour les cabinets**.

Pour chacun, note :
- le nombre de formules et leurs noms ;
- les prix HT, par mois et par an ;
- l'unité payée : société, établissement, caisse, utilisateur ou document ;
- les limites : factures, utilisateurs, établissements, caisses, produits, stockage ;
- les fonctions de chaque formule ;
- l'engagement ;
- la remise annuelle ;
- l'essai gratuit ;
- les options payantes ;
- ce qui arrive à la limite : blocage, surcoût, passage forcé à la formule au-dessus ;
- la formule mise en avant.

Chaque prix porte sa source (adresse et date de lecture). Ce qu'un site dit de lui-même se note tel quel.

## Ce que tu proposes

1. **De trois à cinq formules pour PILIQI**, de la base à la formule complète. Pour chacune :
   - un nom simple, en français ;
   - un prix mensuel HT par établissement compté, la règle l'exige. Si une autre unité serait meilleure, propose-la en option b, avec la règle à changer ;
   - ses limites ;
   - ses fonctions, rangées par les fonctions de l'inventaire (numéros de l'inventaire) ;
   - à qui elle est destinée.
   La base part de l'exemple de l'éditeur : 15 € par mois et 50 factures. Dis ce que « 50 factures » compte : les factures seules, ou les factures et les avoirs, les tickets non compris, par mois et par établissement.

2. **Ce qu'aucune formule ne retire.** Toute fonction que la loi oblige d'avoir ou que la règle protège est dans chaque formule. Au moins :
   - la caisse sécurisée et ses clôtures ;
   - la réception des factures électroniques et l'e-reporting ;
   - l'émission des factures électroniques à sa date d'obligation ;
   - les mentions obligatoires ;
   - la conservation de dix ans ;
   - les droits des personnes ;
   - l'export complet et le départ ;
   - la liste de la ligne « Ni un impayé… ».
   Cite la loi lue sur Légifrance, le BOFiP ou impots.gouv.fr, et la ligne de règle.

3. **Ce qui arrive à la limite, sans jamais pousser la société hors de la loi.** Une facture due à un client professionnel ne se refuse pas (CGI, art. 289 ; lis-le). Une vente à la caisse ne se bloque pas. Propose ce qui se passe quand la limite est atteinte : surcoût par document, passage à la formule au-dessus pour le mois, ou autre. Chaque fois, la société est prévenue avant et rien ne se recalcule après coup. Cela devient une question, avec son option a.

4. **Le cabinet d'expertise comptable** : sa formule ou ses formules, et le prix de la ligne « Espace du cabinet ».

5. **Le passage d'une formule à l'autre**, en montée et en descente, dans le mois, en respectant :
   - « une nouvelle formule datée » ;
   - « l'abonnement suit la formule en vigueur chaque jour » ;
   - la facture faite une seule fois, ligne par ligne ;
   - aucune hausse dans les douze mois.

6. **Les écrans à redessiner** :
   - la page publique « Abonnements » (SP8), avec le tableau des formules ;
   - « Votre abonnement commence » ;
   - la page de l'abonnement de la société ;
   - le choix ou le changement de formule ;
   - le message à l'approche de la limite ;
   - les factures de PILIQI ;
   - toute page qui montre « 49 € ».
   Liste les pages, par écran, en disant ce qui change.

## Ce que tu rends

- **`etude-formules.md`** :
  - les logiciels lus, avec le tableau de leurs formules ;
  - ce qui revient chez tous ;
  - ce qui plaît et ce qui fâche les clients ;
  - les formules proposées pour PILIQI ;
  - ce qu'aucune formule ne retire ;
  - ce qui se passe à la limite ;
  - le cabinet ;
  - le passage d'une formule à l'autre ;
  - les écrans.
- **`questions.txt`**, numérotées QA1, QA2… dans la forme de `/tmp/claude-0/s/776445562285/scratchpad/etude-t/questions.txt` : `### QAn · titre`, des paragraphes courts, puis `- **a (décision de Claude, option recommandée)** : …` et `- **b** : …`. QA1 donne les formules, leurs prix et leurs limites. Les autres questions portent sur la limite, l'unité payée, le cabinet, la remise annuelle et ce qui reste ouvert.
- **`regles-proposees.md`** : les lignes à ajouter à `abonnements.md` si les options a sont retenues. Le texte est prêt à coller, court, dans le style du fichier, et chaque ligne se termine par « (décision de Claude, option recommandée, 14/12/2026) ».
- **`idees-site.md` et `idees-site.json`** : les idées de la page « Abonnements », numérotées à partir de 400, avec les clés de `idees-des-pages.json`.
- **`pages-a-redessiner.json`** : la liste des pages et ce qui change.

Rends à la fin un compte rendu court, en français simple :
- les logiciels lus ;
- les formules proposées, avec leur prix et leurs limites ;
- ce qui se passe à la limite ;
- le cabinet ;
- les questions ;
- le nombre de pages à redessiner ;
- ce qui reste douteux.
