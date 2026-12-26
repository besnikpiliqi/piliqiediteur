# Aligne attestations et préparations sur la proposition d'etablissement/factures et ajoute la colonne de la rétractation ; vérifie chaque extrait.
import json, sys
B = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'
R = '/home/user/piliqiediteur/.claude/rules/'
F = B + 'sortie/etablissement/tableau-de-bord.tables-proposees.json'
d = json.load(open(F))
par = {x['table'] + ('.' + x['colonnes'][0].split()[0] if x.get('colonne_seule') else ''): x for x in d}
a = par['attestations_assurance']
a['partie_proprietaire'] = 'societe/identite'
a['colonnes'] = ["id bigint identité", "uuid uuid NOT NULL DEFAULT uuidv7()", "societe_id bigint NOT NULL, clé vers societes ON DELETE RESTRICT", "assureur, numero_contrat NOT NULL",
                 "valide_du date NOT NULL", "valide_au date NOT NULL, CHECK (valide_au >= valide_du)", "activites_couvertes, couverture_geographique NOT NULL",
                 "fichier du PDF dans le stockage objet (nom, type, taille, empreinte, chemin)", "unique (societe_id, id)"]
a['raison'] = ("Entrée « L'attestation d'assurance de l'établissement finit le JJ/MM. » (tableau-de-bord.md:40) ; ni cahier/2 ni le découpage n'ont la table. "
               "La société la dépose dans les onglets de son « Identité » (societe/identite, parties.json, description d'etablissement/attestations-d-assurance) : "
               "même propriétaire et mêmes noms de colonnes que la proposition d'etablissement/factures (factures.tables-proposees.json), que l'« À faire » lit seulement "
               "(valide_au). Essai T2 sous les noms debut_validite et fin_validite : attestation lue par sa clé (societe_id, id) ; refus d'une fin avant le début.")
e = par['attestations_assurance_etablissements']
e['partie_proprietaire'] = 'societe/identite'
e['colonnes'] = ["id bigint identité", "societe_id bigint NOT NULL", "attestation_assurance_id bigint NOT NULL, clé composée (societe_id, attestation_assurance_id) vers attestations_assurance (societe_id, id)",
                 "etablissement_id bigint NOT NULL, clé composée (societe_id, etablissement_id) vers etablissements (societe_id, id)",
                 "unique (societe_id, attestation_assurance_id, etablissement_id)", "index (etablissement_id, attestation_assurance_id), lu par l'« À faire »"]
e['raison'] = ("L'entrée ne parle que de l'attestation qui couvre l'établissement, « sans rien dire des autres établissements » (tableau-de-bord.md:40) ; mêmes colonnes que la proposition "
               "d'etablissement/factures. Essai T2 (unicité (etablissement_id, attestation_assurance_id), de même tête que l'index proposé) : 8 désignations de l'établissement, "
               "puis chaque attestation par sa clé, 27 tampons, 48 016 désignations dans la base ; refus d'une attestation d'une autre société par la clé composée.")
p = par['preparations_modele_repete']
p['colonnes'] = ["colonnes, clés et unicités de la proposition d'etablissement/factures (factures.tables-proposees.json), qui la tient",
                 "modele_repete_id, clé composée (etablissement_id, modele_repete_id) vers modeles_repetes", "date_prevue date NOT NULL ; periode_debut, periode_fin date NOT NULL",
                 "issue NOT NULL CHECK IN ('preparee', 'a_revoir')", "raison : CHECK ((issue = 'a_revoir') = (raison IS NOT NULL))", "revue_le timestamptz (modèle modifié après l'échec)",
                 "unique partiel (etablissement_id, modele_repete_id, date_prevue) WHERE issue = 'preparee' ; unique partiel (etablissement_id, modele_repete_id, date_prevue) WHERE issue = 'a_revoir' AND revue_le IS NULL",
                 "index partiel preparations_modele_repete_a_revoir_idx (etablissement_id, date_prevue) WHERE issue = 'a_revoir' AND revue_le IS NULL"]
p['raison'] = ("Entrée « Modèle répété à revoir » ; etablissement/factures propose déjà modeles_repetes, lignes_modele_repete et preparations_modele_repete (son point ouvert 1) "
               "avec ces colonnes et cet index : ici, ce que lit l'« À faire », mêmes noms. Essai T4 (unicité complète, plus stricte que les deux unicités partielles de la proposition) : "
               "50 lignes lues sur l'index partiel, 51 tampons, sur 72 000 préparations ; refus d'un modèle à revoir sans raison.")
if 'devis.retractation_recue_le' not in par:
    d.append({"table": "devis", "partie_proprietaire": "etablissement/devis", "niveau": "Établissement", "colonne_seule": True,
              "regle": "devis.md:56",
              "extrait": "(« Noter une rétractation » : date de réception, pièce)",
              "colonnes": ["retractation_recue_le date (date de réception, écrite par « Noter une rétractation » ou par « Confirmer la rétractation » du lien)",
                           "retractation_piece : fichier de la pièce dans le stockage objet, vide pour la rétractation faite par le lien"],
              "raison": ("Entrée « Émettez l'avoir de la rétractation », puis le remboursement à faire dans les quatorze jours (devis.md:56) : cahier/2 devis n'a que statut et accepte_le, "
                         "sans la date de réception qui fait courir le délai. Index à demander avec les entrées des devis (L25) : non essayé.")})
ok = True
for x in d:
    f, l = x['regle'].rsplit(':', 1)
    if x['extrait'] not in open(R + f).read().split('\n')[int(l) - 1]:
        print('EXTRAIT ABSENT', x['table'], x['regle']); ok = False
print(len(d), 'entrées ;', 'toutes vérifiées' if ok else 'ERREURS')
if ok and '--ecrire' in sys.argv:
    json.dump(d, open(F, 'w'), ensure_ascii=False, indent=1); print('écrit')
