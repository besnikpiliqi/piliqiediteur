"""Écrit propositions.md (lisible) depuis propositions.json. Usage : python3 -I outil_lisible.py"""
import json
import os

ICI = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(ICI, "propositions.json"), encoding="utf-8") as f:
    propositions = json.load(f)

ENTETE = """# Place des documents et fonction « Stockage » : propositions de règles

Texte exact à écrire dans `.claude/rules/` (et une ligne du tableau de `CLAUDE.md`). Les lignes « ancien » ont été lues dans les fichiers tels qu'ils sont au commit fd76b5d0 (caisse de l'établissement comprise). Chaque changement en place remplace une seule ligne, sans saut de ligne ajouté ; les autres lignes s'ajoutent à la fin de leur fichier. Appliquées sur des copies (`copies-verifiees/`), toutes les tailles restent sous 40 000 caractères (`python3 -I`) et chaque fichier garde ses numéros de ligne.

## Ce que décident ces règles, en bref

- Place : le forfait comprend 1 Go (décision de l'éditeur) = 1 073 741 824 octets, valeur datée de la table des prix (`place_comprise_octets`), jamais écrite dans le code ; « Stockage » ôte la limite ; une seule place pour toute la société.
- Ce qui compte : une liste fermée, celle de la case « Stockage » (pièces et documents joints des achats et avoirs fournisseurs, pièces des charges et notes de frais, fichier joint à une écriture, documents d'une fiche de fournisseur, dépôts et pièces jointes des échanges gardés par la société). Tout le reste ne compte jamais et ne se refuse donc jamais faute de place : documents faits par PILIQI et leurs copies, factures électroniques reçues (même importées en charge), fichiers prêts à télécharger, imports, relevés, pièces de la vérification, et tout fichier que demande la loi ou un geste jamais bloqué (livre de police, casse, assurance, chantiers, carte grise, logo, paie, juridique, accusés).
- Mesure : la taille de l'original (gardé octet pour octet), mesurée par le serveur, notée sur la ligne du fichier avec « compte ou non », d'après le geste qui l'a reçu, sans jamais changer. Les copies faites par PILIQI (photo nettoyée, JPEG d'un HEIC, PDF des photos) ne comptent pas.
- Contrôle : à l'envoi, dans la transaction qui l'enregistre, sous le verrou de la ligne de la société dans `place_documents` (pris en dernier) : place utilisée + tout l'envoi comparé à la place comprise ; refus de tout l'envoi s'il dépasse (sans « Stockage »), sinon ajout. Égal à la place comprise : accepté. Aucun verrou pendant l'antivirus ni l'écriture dans le stockage objet.
- Baisse : seulement quand un fichier compté s'efface (refusé par ses contrôles, brouillon ou charge non validée supprimés, exercice effacé au bout de dix ans, départ). Un fichier retiré ou remplacé reste compté.
- Vérification de chaque nuit : une société à la fois, sous le même verrou, somme des tailles des fichiers qui comptent (gardés ou encore en contrôle), écart corrigé, écrit aux journaux du système, message de 30 jours sur la page « Abonnement ».
- Alertes : 80 % et premier envoi refusé, une fois par seuil, réarmées sous 80 % ou à la prise de « Stockage » ; « À faire », cloche, bandeau, e-mail ; propriétaire (bouton « Prendre « Stockage » ») et administrateur de tous les établissements (sans bouton) seulement.
- Écrans : la page « Abonnement » seule (barre et chiffres) ; dans un établissement, aucun chiffre pour personne, même le propriétaire, seulement le refus d'un envoi (avec « Prendre « Stockage » » pour le propriétaire) ; les chiffres d'un refus seulement dans l'espace de la société ; l'éditeur ne voit qu'une somme de toutes les sociétés dans ses statistiques.
- « Stockage » : le propriétaire seul la prend (le jour même) ou la retire (fin du mois, au calendrier du siège ; à l'année, fin de l'année payée) ; au-dessus de 1 Go, le retrait n'efface rien, les dépôts qui comptent se refusent, en pratique pour toujours ; la confirmation le dit avant, et une alerte propre part à sa fin.
- Cabinet : même compte, aucun refus ni alerte tant que son abonnement à part ne fixe pas sa place ; ce qu'il dépose chez un client compte chez le client.

## Où le texte de la tâche ne collait pas aux règles (corrigé dans les propositions)

- « Taille après réenregistrement » : l'original se garde octet pour octet (emails-audit-fichiers.md, « Le fichier reçu se garde tel quel ») ; c'est sa taille qui compte, les copies faites par PILIQI ne comptant pas.
- « Ce qui arrive à un achat sans sa pièce » : un achat se valide déjà sans sa pièce, « pièce du fournisseur manquante » (achats-et-stock.md, « Une facture d'achat ou un avoir fournisseur saisi à la main ») ; seule la charge attend sa pièce (charges-et-tva.md, « La pièce (PDF, JPEG, PNG) ») ; la TVA d'un achat « Facture à recevoir » attend sa facture.
- « La place ne repasse jamais sous 1 Go » : presque, mais pas jamais ; un brouillon ou une charge non validée supprimés, un exercice effacé au bout de dix ans et le départ rendent de la place ; le message du retrait dit « ne redescendra presque jamais », et aucun écran ne propose d'effacer pour faire de la place.
- « Retrait au mois suivant » : à l'année, à la fin de l'année payée, comme toute baisse.
- « Dépôts d'un client ou d'un fournisseur » : aucun client ni fournisseur ne dépose de fichier dans PILIQI ; les seuls déposants extérieurs à la société sont son cabinet lié et son expert-comptable déclaré (règle « Refus faute de place ») et le demandeur d'une récupération (pièces de l'éditeur, hors place).
- Verrou « de la ligne de la société » : la ligne de la société dans `place_documents`, jamais la ligne de `societes`, qu'un verrou `FOR UPDATE` empêcherait d'être référencée par toute insertion (ventes comprises).
- Compte au moment où le fichier rejoint sa pièce : impossible de refuser un envoi de dix fichiers en entier (chaque fichier rejoint sa pièce après son antivirus) ; le compte se fait donc à l'envoi, et le fichier refusé ou sans réponse rend sa place.

## Chaque sorte de fichier, une par une

| Repère | Fichier | Place | Raison |
|---|---|---|---|
| E1 | Pièce d'un achat saisi à la main | compte | case « Stockage » ; l'achat se valide sans elle |
| E2 | Pièce d'un avoir fournisseur | compte | case « Stockage » |
| E3 | « Joindre la facture » d'un achat « Facture à recevoir » | compte | case ; sa TVA attend la facture, une facture reçue par la plateforme sert de pièce sans compter |
| E4 | Page oubliée ou copie lisible ajoutée | compte | partie de la pièce |
| E5 | Documents joints d'un achat (bon de commande, de livraison, PV, échange) | compte | « avec leurs pièces » |
| E6 | Pièce d'une charge, note de frais | compte | case « Stockage » ; la charge attend sa pièce |
| E7 | Récépissé d'une déclaration de déménagement | hors place | livre de police, obligation |
| E8 | Bon de rachat signé | hors place | livre de police, obligation |
| E9 | Photos d'un objet racheté | hors place | livre de police, obligation |
| E10 | Contrat de dépôt signé | hors place | livre de police |
| E11 | Document de restitution signé | hors place | livre de police |
| E12 | Pièces d'une fiche de casse ou de don | hors place | exigées pour la destruction ou le don |
| E13 | Attestation d'un don | hors place | exigée pour le don |
| E14 | Inventaire d'ouverture importé (CSV) | hors place | fichier d'import |
| E15 | Import CSV de clients, services, articles | hors place | fichier d'import, effacé à 30 jours |
| E16 | « Document signé » d'un devis | hors place | preuve de l'accord, devis jamais bloqué |
| E17 | Pièce d'une rétractation | hors place | obligation du code de la consommation |
| E18 | Copie de la mention de certification | hors place | chantiers, obligation |
| E19 | Attestation annuelle d'opérateur d'un client | hors place | chantiers, autoliquidation |
| E20 | Procès-verbal de réception | hors place | chantiers |
| E21 | Lettre d'opposition à la retenue de garantie | hors place | chantiers |
| E22 | Preuve d'une vente hors de France | hors place | preuve de l'exonération de TVA |
| E23 | Logo de l'établissement | hors place | 1 Mo au plus, sert aux documents |
| E24 | Avoir d'un fournisseur sur une charge validée | compte | pièce d'une charge |
| S1 | Récépissé de la déclaration préalable | hors place | bloquerait tout rachat |
| S2 | Documents d'une fiche de fournisseur | compte | « documents de vos fournisseurs » |
| S3 | Import CSV de fournisseurs | hors place | fichier d'import |
| S4 | Attestation d'assurance décennale | hors place | bloquerait devis et factures de travaux |
| S5 | Carte grise | hors place | bloquerait un trajet |
| S6 | Relevé bancaire importé | hors place | fichier texte d'import |
| S7 | Bilan d'ouverture importé | hors place | fichier d'import |
| S8 | Fichier joint à une écriture | compte | justificatif comme une pièce d'achat ; évite qu'une pièce passe hors place par une écriture |
| S9 | Pièces jointes d'une justification de la révision | compte chez le cabinet | fichier que son équipe dépose dans un dossier ; sans refus tant que son abonnement est à décider |
| S10 | Accusé d'un dépôt noté (liasse, greffe) | hors place | accusé |
| S11 | Compte rendu du partenaire EDI | hors place | fichier d'un système |
| S12 | Accusé DGFiP d'une CA3 notée | hors place | accusé |
| S13 | Attestation de dépôt OSS | hors place | accusé |
| S14 | Pièce d'un réglage fiscal daté | hors place | réglage fiscal |
| S15 | Facture électronique reçue et fichiers de la plateforme | hors place | jamais bloquée |
| S16 | Pièces de la vérification de la société | hors place | avant l'abonnement, effacées à 30 jours |
| S17 | Décision des associés signée | hors place | obligation |
| S18 | Pièce de la 2777 | hors place | déclaration |
| S19 | Pièces de paie | hors place | paie et DSN, obligation |
| S20 | Dépôts du client dans les échanges | compte | « documents déposés pour votre comptable » |
| S21 | Pièces jointes d'une réponse à une question sur une pièce | compte | idem |
| S22 | Récépissé d'une formalité | hors place | accusé |
| S23 | Décision de justice jointe | hors place | obligation |
| C1 | Pièces jointes du cabinet dans ses échanges | compte chez le cabinet | sans refus tant que son abonnement est à décider |
| C2 | Échanges de l'expert-comptable déclaré | compte chez la société | tables de sa déclaration, données de la société |
| C3 | Vigilance anti-blanchiment | hors place | obligation |
| C4 | Lettre de mission signée | hors place | obligation |
| C5 | Attestation d'inscription à l'Ordre | hors place | vérification |
| C6 | Preuve de la qualité d'un membre | hors place | vérification |
| C7 | Pièce d'un paiement sous mandat | hors place | mission, obligation |
| C8 | Documents d'un dirigeant et du foyer fiscal | hors place | mission |
| C9 | Pièce d'une déclaration complémentaire | hors place | déclaration |
| C10 | Pièces d'écritures d'un dossier | compte chez le cabinet | fichiers que son équipe dépose dans ses dossiers ; sans refus |
| C11 | Accusé d'un dépôt noté par le cabinet | hors place | accusé |
| C12 | Factures d'autres plateformes pour un dossier non lié | hors place | factures électroniques |
| C13 | E-mails reçus | hors place | lot à part, non décidé |
| C14 | Estimations, notes et projets du cabinet | hors place | faits par PILIQI ou travaux du cabinet |
| D1–D3 | Pièces de l'éditeur (récupération, acte à deux, réquisition) | hors place | aucune société |
| P1–P29 | Documents faits par PILIQI, fichiers prêts, exports, sauvegardes, copies dérivées | hors place | faits par PILIQI |

## Points à reprendre ailleurs

- « Fichier joint à une écriture » compte dans ces règles (pour qu'une pièce d'achat ne passe pas hors place par une écriture), mais n'est pas dans les lignes de la case « Stockage » de la page v9 montrée à l'éditeur : la page doit l'ajouter (« Documents déposés pour votre comptable ou joints à vos écritures »), ou la règle le retirer.
- Une entrée vise `CLAUDE.md` (ligne 85 du tableau), hors de `.claude/rules`.
- Base : commit fd76b5d0 ; toute entrée dont l'« ancien » ne correspond plus se refait à la main sur le texte de HEAD.

## Tables et code à prévoir (pour le plan)

- `place_documents` (société) : une ligne par société, née dans la fonction qui crée la société ; place utilisée en octets (`bigint`, contrainte ≥ 0), état des deux alertes.
- Sur chaque table de fichiers reçus : taille en octets (`bigint`) et « compte dans la place » (booléen), écrits à la réception, jamais changés ; un index partiel des fichiers qui comptent, pour la vérification de chaque nuit. Quatre tables n'ont aujourd'hui qu'un chemin de fichier, sans taille (`ca3_societe.accuse_chemin`, `dsn_societe.compte_rendu_chemin`, `distributions.decision_justice_chemin`, `lignes_distribution.piece_2777_chemin`) : toutes hors place, la colonne de taille y sert seulement au journal.
- Deux fonctions de la base, `SECURITY DEFINER` : ajouter un envoi (rend oui ou non et note le seuil franchi, l'alerte partant après la transaction) et retirer un fichier effacé (jamais bloquant : sous zéro, la place s'arrête à zéro et l'écart va aux journaux du système) ; politiques du rôle des migrations `FOR SELECT` et `FOR UPDATE` (et `WITH CHECK` limité à la société du contexte) sur `place_documents`.
- Aucune ligne d'envoi pour un envoi refusé faute de place : seuls le journal d'audit et le seuil de la place pleine (noté par la fonction de la base) s'écrivent.
- `tarifs_abonnement.place_comprise_octets` (table datée des prix) et la ligne `stockage` des fonctions de la carte, lues par la garde commune dans la transaction de l'envoi.
- Quand la carte réécrira la ligne 68 de `CLAUDE.md` (« Abonnements, suite »), y ajouter « place comprise et « Stockage » ».

## Propositions, fichier par fichier
"""

lignes = [ENTETE]
fichiers = []
for p in propositions:
    if p["fichier"] not in fichiers:
        fichiers.append(p["fichier"])
for fichier in fichiers:
    lignes.append(f"\n### {fichier}\n")
    for p in propositions:
        if p["fichier"] != fichier:
            continue
        if p["ligne"] == "fin":
            lignes.append(f"\n**Ajout à la fin** : {p['raison']}\n\n> {p['nouveau']}\n")
        else:
            lignes.append(f"\n**Ligne {p['ligne']}, changée en place** : {p['raison']}\n\nAncien :\n\n> {p['ancien']}\n\nNouveau :\n\n> {p['nouveau']}\n")

with open(os.path.join(ICI, "propositions.md"), "w", encoding="utf-8") as f:
    f.write("".join(lignes))
print(len("".join(lignes)), "caractères")
