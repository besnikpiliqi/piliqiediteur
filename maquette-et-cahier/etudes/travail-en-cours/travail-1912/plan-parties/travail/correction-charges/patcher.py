"""Construit essai-charges-corrige.sql depuis essai-charges.sql (copie de l'auteur, laissée telle quelle).

Chaque remplacement vérifie que son ancre paraît le nombre de fois attendu ; sinon, arrêt.
"""
import re
import sys

T = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail'
src = open(f'{T}/essai-charges.sql', encoding='utf-8').read()


def rep(old, new, n=1):
    global src
    c = src.count(old)
    if c != n:
        sys.exit(f'ancre trouvée {c} fois (attendu {n}) : {old[:90]!r}')
    src = src.replace(old, new)


def rex(pat, new, n):
    global src
    src, c = re.subn(pat, new, src)
    if c != n:
        sys.exit(f'motif trouvé {c} fois (attendu {n}) : {pat!r}')


blocs = {}
for nom in ('squelettes', 'verrou', 'ik_tables', 'lectures', 'essais_ik', 'concurrence', 'donnees', 'e5', 'e9', 'verrou_essais'):
    blocs[nom] = open(f'{T}/correction-charges/bloc-{nom}.sql', encoding='utf-8').read().rstrip('\n') + '\n'

# 0. En-tête et extension des deux sessions
rep("""-- (types_de_charge_de_la_societe, charges, pieces_de_charge,
-- fichiers_en_controle_societe, lignes_de_charge), sur une grappe""",
    """-- (types_de_charge_de_la_societe, charges, pieces_de_charge,
-- fichiers_en_controle_societe, lignes_de_charge, vehicules_personnels,
-- kilometres_hors_piliqi, trajets) et de la fonction de verrou du lien
-- (squelette de societe/cabinet-comptable), sur une grappe""")
rep("CREATE EXTENSION IF NOT EXISTS btree_gin;\n",
    "CREATE EXTENSION IF NOT EXISTS btree_gin;\n-- deux sessions pour les essais de concurrence seulement (superutilisateur de l'essai)\nCREATE EXTENSION IF NOT EXISTS dblink;\n")

# 1. Squelettes : état du cabinet, propriétaire, tables du dossier et de la déclaration, sécurité des tables du lien
rep("""  type text NOT NULL CHECK (type IN ('entreprise', 'cabinet')),
  CONSTRAINT societes_id_type_unique UNIQUE (id, type)""",
    """  type text NOT NULL CHECK (type IN ('entreprise', 'cabinet')),
  statut text NOT NULL DEFAULT 'active',
  validee_le timestamptz(0) NULL,
  CONSTRAINT societes_id_type_unique UNIQUE (id, type)""")
rep("""  nom text NOT NULL,
  CONSTRAINT users_societe_id_unique UNIQUE (societe_id, id)""",
    """  nom text NOT NULL,
  proprietaire boolean NOT NULL DEFAULT false,
  CONSTRAINT users_societe_id_unique UNIQUE (societe_id, id)""")
rep("""GRANT SELECT ON societes, users, etablissements, liens_cabinet, etablissements_cabinet, autorisations_cabinet, fonctions_societe, fournisseurs, pieces_jointes_fournisseurs TO piliqi_app, piliqi_controle;
""", blocs['squelettes'] + blocs['verrou'])

# 2. Commentaire du garde sans verrou
rep("""-- Déclencheur commun aux cinq tables : un auteur du cabinet ou de
-- l'expert-comptable déclaré n'écrit que par un lien actif.""",
    """-- Déclencheur commun aux tables écrites par un comptable : un auteur du cabinet
-- ou de l'expert-comptable déclaré n'écrit que par un lien actif. Second garde,
-- sans verrou : le geste a d'abord verrouillé le lien (verrouiller_lien_du_cabinet).""")

# 3. Cohérence d'une charge d'un trajet
rep("""  c record; n_lignes bigint; s_ht bigint; s_tva bigint; s_ttc bigint; s_ded bigint; tva_av boolean; piece boolean;
BEGIN""", """  c record; n_lignes bigint; s_ht bigint; s_tva bigint; s_ttc bigint; s_ded bigint; tva_av boolean; piece boolean;
  t_valide timestamptz; t_montant bigint;
BEGIN""")
rep("""    RAISE EXCEPTION 'charges_coherente : une charge a ses lignes (sauf une pièce sans chiffres), une charge validée sa pièce, une extourne naît validée, et ses totaux sont ceux de ses lignes';
  END IF;
END $$;""", """    RAISE EXCEPTION 'charges_coherente : une charge a ses lignes (sauf une pièce sans chiffres), une charge validée sa pièce, une extourne naît validée, et ses totaux sont ceux de ses lignes';
  END IF;
  -- charge d'un trajet : son trajet, calculé une fois à sa validation, sans TVA, au montant du calcul
  IF c.origine = 'trajet' AND c.nature = 'charge' THEN
    SELECT t.valide_le, t.montant INTO t_valide, t_montant FROM public.trajets t WHERE t.societe_id = p_societe AND t.charge_id = p_charge;
    IF NOT FOUND OR (c.etat = 'validee') <> (t_valide IS NOT NULL)
       OR (c.etat = 'validee' AND (c.total_ttc, c.total_tva) IS DISTINCT FROM (t_montant, 0::bigint)) THEN
      RAISE EXCEPTION 'charges_coherente : une charge d''un trajet a son trajet, calculé à sa validation, et en prend le montant, sans TVA';
    END IF;
  END IF;
END $$;""")

# 4. pieces_de_charge : état du trajet, copie nettoyée de toute photo, PDF d'une photo de facture papier
rep("""  facture_papier boolean NOT NULL DEFAULT false,
  nom text NOT NULL,
  type_mime text NOT NULL,
  taille bigint NOT NULL,
  compte_dans_la_place boolean NOT NULL,
  empreinte char(64) NOT NULL,
  chemin_original text NOT NULL,
  chemin_affichage text NULL,
  empreinte_affichage char(64) NULL,""", """  facture_papier boolean NOT NULL DEFAULT false,
  etat_du_trajet boolean NOT NULL DEFAULT false,
  nom text NOT NULL,
  type_mime text NOT NULL,
  taille bigint NOT NULL,
  compte_dans_la_place boolean NOT NULL,
  empreinte char(64) NOT NULL,
  chemin_original text NOT NULL,
  chemin_affichage text NULL,
  empreinte_affichage char(64) NULL,
  chemin_pdf_papier text NULL,
  empreinte_pdf_papier char(64) NULL,
  horodatage_pdf_papier timestamptz(0) NULL,""")
rep("""  CONSTRAINT pieces_de_charge_empreintes_lisibles CHECK (empreinte ~ '^[0-9a-f]{64}$' AND (empreinte_affichage IS NULL OR empreinte_affichage ~ '^[0-9a-f]{64}$')),
  CONSTRAINT pieces_de_charge_copie_du_heic CHECK ((type_mime = 'image/heic') = (chemin_affichage IS NOT NULL AND empreinte_affichage IS NOT NULL)),""",
    """  CONSTRAINT pieces_de_charge_empreintes_lisibles CHECK (empreinte ~ '^[0-9a-f]{64}$' AND (empreinte_affichage IS NULL OR empreinte_affichage ~ '^[0-9a-f]{64}$')
    AND (empreinte_pdf_papier IS NULL OR empreinte_pdf_papier ~ '^[0-9a-f]{64}$')),
  -- toute photo a sa copie nettoyée (JPEG d'un HEIC compris), un PDF n'en a pas
  CONSTRAINT pieces_de_charge_copie_d_une_photo CHECK ((type_mime LIKE 'image/%') = (chemin_affichage IS NOT NULL)
    AND (chemin_affichage IS NULL) = (empreinte_affichage IS NULL)),
  -- une photo d'une facture papier est aussi rangée dans un PDF, avec son empreinte et son horodatage
  CONSTRAINT pieces_de_charge_pdf_d_une_photo_papier CHECK ((facture_papier AND type_mime LIKE 'image/%') = (chemin_pdf_papier IS NOT NULL)
    AND num_nonnulls(chemin_pdf_papier, empreinte_pdf_papier, horodatage_pdf_papier) IN (0, 3)),
  -- l'état d'un trajet est un PDF fait par PILIQI, qui ne compte jamais dans la place
  CONSTRAINT pieces_de_charge_etat_du_trajet CHECK (NOT etat_du_trajet OR (type_mime = 'application/pdf' AND NOT compte_dans_la_place AND NOT facture_papier)),""")
rep("""    AND (chemin_affichage IS NULL OR char_length(chemin_affichage) BETWEEN 1 AND 255) AND (menace IS NULL OR char_length(menace) BETWEEN 1 AND 255)""",
    """    AND (chemin_affichage IS NULL OR char_length(chemin_affichage) BETWEEN 1 AND 255) AND (menace IS NULL OR char_length(menace) BETWEEN 1 AND 255)
    AND (chemin_pdf_papier IS NULL OR char_length(chemin_pdf_papier) BETWEEN 1 AND 255)""")
rep("""  IF (NEW.id, NEW.uuid, NEW.societe_id, NEW.charge_id, NEW.ordre, NEW.envoi, NEW.facture_papier, NEW.nom, NEW.type_mime, NEW.taille,
      NEW.compte_dans_la_place, NEW.empreinte, NEW.chemin_original, NEW.chemin_affichage, NEW.empreinte_affichage, NEW.recu_le,""",
    """  IF (NEW.id, NEW.uuid, NEW.societe_id, NEW.charge_id, NEW.ordre, NEW.envoi, NEW.facture_papier, NEW.etat_du_trajet, NEW.nom, NEW.type_mime, NEW.taille,
      NEW.compte_dans_la_place, NEW.empreinte, NEW.chemin_original, NEW.chemin_affichage, NEW.empreinte_affichage,
      NEW.chemin_pdf_papier, NEW.empreinte_pdf_papier, NEW.horodatage_pdf_papier, NEW.recu_le,""")
rep("""     (OLD.id, OLD.uuid, OLD.societe_id, OLD.charge_id, OLD.ordre, OLD.envoi, OLD.facture_papier, OLD.nom, OLD.type_mime, OLD.taille,
      OLD.compte_dans_la_place, OLD.empreinte, OLD.chemin_original, OLD.chemin_affichage, OLD.empreinte_affichage, OLD.recu_le,""",
    """     (OLD.id, OLD.uuid, OLD.societe_id, OLD.charge_id, OLD.ordre, OLD.envoi, OLD.facture_papier, OLD.etat_du_trajet, OLD.nom, OLD.type_mime, OLD.taille,
      OLD.compte_dans_la_place, OLD.empreinte, OLD.chemin_original, OLD.chemin_affichage, OLD.empreinte_affichage,
      OLD.chemin_pdf_papier, OLD.empreinte_pdf_papier, OLD.horodatage_pdf_papier, OLD.recu_le,""")

# 4 bis. Tables des indemnités kilométriques, avant les envois (qui visent le véhicule)
rep("""-- =====================================================================
-- 5. fichiers_en_controle_societe (rang 139)""", blocs['ik_tables'] + """
-- =====================================================================
-- 5. fichiers_en_controle_societe (rang 139)""")

# 5. fichiers_en_controle_societe : carte grise d'un véhicule
rep("""  fournisseur_id bigint NULL,
  libelle text NULL,""", """  fournisseur_id bigint NULL,
  vehicule_id bigint NULL,
  libelle text NULL,""")
rep("""  piece_jointe_fournisseur_id bigint NULL,
  ajoute_par_id bigint NULL,""", """  piece_jointe_fournisseur_id bigint NULL,
  jointe_au_vehicule boolean NOT NULL DEFAULT false,
  ajoute_par_id bigint NULL,""")
rep("""role IN ('piece_de_charge', 'document_fournisseur')),""", """role IN ('piece_de_charge', 'document_fournisseur', 'carte_grise')),""")
rep("""    (role = 'piece_de_charge' AND charge_id IS NOT NULL AND fournisseur_id IS NULL AND piece_jointe_fournisseur_id IS NULL)
    OR (role = 'document_fournisseur' AND fournisseur_id IS NOT NULL AND charge_id IS NULL AND piece_de_charge_id IS NULL)),""",
    """    (role = 'piece_de_charge' AND charge_id IS NOT NULL AND fournisseur_id IS NULL AND vehicule_id IS NULL AND piece_jointe_fournisseur_id IS NULL AND NOT jointe_au_vehicule)
    OR (role = 'document_fournisseur' AND fournisseur_id IS NOT NULL AND charge_id IS NULL AND vehicule_id IS NULL AND piece_de_charge_id IS NULL AND NOT jointe_au_vehicule)
    OR (role = 'carte_grise' AND vehicule_id IS NOT NULL AND charge_id IS NULL AND fournisseur_id IS NULL AND piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL
        AND NOT compte_dans_la_place)),""")
rep("""CHECK (etat = 'accepte' OR (piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL)),""",
    """CHECK (etat = 'accepte' OR (piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL AND NOT jointe_au_vehicule)),""")
rep("""  CONSTRAINT fichiers_en_controle_societe_piece_jointe_fk FOREIGN KEY""",
    """  CONSTRAINT fichiers_en_controle_societe_vehicule_fk FOREIGN KEY (societe_id, vehicule_id) REFERENCES vehicules_personnels (societe_id, id) ON DELETE RESTRICT,
  CONSTRAINT fichiers_en_controle_societe_piece_jointe_fk FOREIGN KEY""")
rep("""  WHERE compte_dans_la_place AND etat <> 'refuse' AND piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL;
CREATE INDEX fichiers_en_controle_societe_charge_idx""", """  WHERE compte_dans_la_place AND etat <> 'refuse' AND piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL AND NOT jointe_au_vehicule;
CREATE INDEX fichiers_en_controle_societe_vehicule_idx ON fichiers_en_controle_societe (societe_id, vehicule_id) WHERE vehicule_id IS NOT NULL;
CREATE INDEX fichiers_en_controle_societe_charge_idx""")
rep("""    AND (CASE WHEN charge_id IS NULL
         THEN NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL""",
    """    AND (CASE WHEN charge_id IS NULL
         THEN vehicule_id IS NOT NULL OR NULLIF(current_setting('piliqi.etablissement_id', true), '') IS NULL""", 4)
rep("""  IF (NEW.id, NEW.uuid, NEW.societe_id, NEW.envoi, NEW.ordre, NEW.role, NEW.charge_id, NEW.fournisseur_id, NEW.libelle, NEW.facture_papier,""",
    """  IF (NEW.id, NEW.uuid, NEW.societe_id, NEW.envoi, NEW.ordre, NEW.role, NEW.charge_id, NEW.fournisseur_id, NEW.vehicule_id, NEW.libelle, NEW.facture_papier,""")
rep("""     (OLD.id, OLD.uuid, OLD.societe_id, OLD.envoi, OLD.ordre, OLD.role, OLD.charge_id, OLD.fournisseur_id, OLD.libelle, OLD.facture_papier,""",
    """     (OLD.id, OLD.uuid, OLD.societe_id, OLD.envoi, OLD.ordre, OLD.role, OLD.charge_id, OLD.fournisseur_id, OLD.vehicule_id, OLD.libelle, OLD.facture_papier,""")
rep("""     OR (OLD.piece_jointe_fournisseur_id IS NOT NULL AND NEW.piece_jointe_fournisseur_id IS DISTINCT FROM OLD.piece_jointe_fournisseur_id) THEN""",
    """     OR (OLD.piece_jointe_fournisseur_id IS NOT NULL AND NEW.piece_jointe_fournisseur_id IS DISTINCT FROM OLD.piece_jointe_fournisseur_id)
     OR (OLD.jointe_au_vehicule AND NOT NEW.jointe_au_vehicule) THEN""")
rep("""  IF NEW.etat <> 'en_controle' OR NEW.piece_de_charge_id IS NOT NULL OR NEW.piece_jointe_fournisseur_id IS NOT NULL
     OR NOT public.charges_garde_lien_actif(NEW.societe_id, NEW.ajoute_lien_id)
     OR etat_charge IS NOT DISTINCT FROM 'validee' THEN
    RAISE EXCEPTION 'fichiers_en_controle_societe_ajout : un fichier entre en contrôle, par un lien actif pour un comptable, jamais pour une charge validée';
  END IF;""", """  IF NEW.etat <> 'en_controle' OR NEW.piece_de_charge_id IS NOT NULL OR NEW.piece_jointe_fournisseur_id IS NOT NULL OR NEW.jointe_au_vehicule
     OR NOT public.charges_garde_lien_actif(NEW.societe_id, NEW.ajoute_lien_id)
     OR etat_charge IS NOT DISTINCT FROM 'validee' THEN
    RAISE EXCEPTION 'fichiers_en_controle_societe_ajout : un fichier entre en contrôle, par un lien actif pour un comptable, jamais pour une charge validée';
  END IF;
  -- la carte grise d'un véhicule se dépose une fois, par son compte, tant que le véhicule n'a ni carte grise ni remplaçant
  IF NEW.vehicule_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM public.vehicules_personnels v
       WHERE v.societe_id = NEW.societe_id AND v.id = NEW.vehicule_id AND v.user_id = NEW.ajoute_par_id
         AND v.carte_grise_chemin IS NULL AND v.remplace_le IS NULL) THEN
    RAISE EXCEPTION 'fichiers_en_controle_societe_ajout : la carte grise se dépose par le compte du véhicule, une fois, sur un véhicule actif';
  END IF;""")

# 7.1 et 7.2 : effacements (PDF papier, trajet d'une charge supprimée, envoi joint au véhicule)
rep("""    UNION ALL
    -- copie en JPEG d'un HEIC : faite par PILIQI, effacée avec lui, jamais comptée
    SELECT p.chemin_affichage, 0::bigint, false FROM public.pieces_de_charge p
     WHERE p.societe_id = la_charge.societe_id AND p.charge_id = la_charge.id AND p.chemin_affichage IS NOT NULL""",
    """    UNION ALL
    -- copie nettoyée d'une photo (JPEG d'un HEIC compris) : faite par PILIQI, effacée avec elle, jamais comptée
    SELECT p.chemin_affichage, 0::bigint, false FROM public.pieces_de_charge p
     WHERE p.societe_id = la_charge.societe_id AND p.charge_id = la_charge.id AND p.chemin_affichage IS NOT NULL
    UNION ALL
    -- PDF d'une photo de facture papier : fait par PILIQI, effacé avec elle, jamais compté
    SELECT p.chemin_pdf_papier, 0::bigint, false FROM public.pieces_de_charge p
     WHERE p.societe_id = la_charge.societe_id AND p.charge_id = la_charge.id AND p.chemin_pdf_papier IS NOT NULL""")
rep("""  DELETE FROM public.lignes_de_charge l WHERE l.societe_id = la_charge.societe_id AND l.charge_id = la_charge.id;
  DELETE FROM public.charges c WHERE c.societe_id = la_charge.societe_id AND c.id = la_charge.id;""",
    """  DELETE FROM public.lignes_de_charge l WHERE l.societe_id = la_charge.societe_id AND l.charge_id = la_charge.id;
  DELETE FROM public.trajets t WHERE t.societe_id = la_charge.societe_id AND t.charge_id = la_charge.id;
  DELETE FROM public.charges c WHERE c.societe_id = la_charge.societe_id AND c.id = la_charge.id;""")
rep("""      (f.etat = 'accepte' AND f.piece_de_charge_id IS NULL AND f.piece_jointe_fournisseur_id IS NULL);""",
    """      (f.etat = 'accepte' AND f.piece_de_charge_id IS NULL AND f.piece_jointe_fournisseur_id IS NULL AND NOT f.jointe_au_vehicule);""")

# 7.3 Lectures du cabinet : compte en paramètre, rôle vérifié ; nombre à valider sous verrou
i = src.index('-- 7.3 Lectures du cabinet lié dans le dossier de son client')
j = src.index('-- Lecture, par le rôle des migrations, des seules lignes qu\'un lien actif ouvre')
src = src[:i] + blocs['lectures'] + '\n' + src[j:]
rep("""CREATE OR REPLACE FUNCTION public.charges_du_lien_du_mois(p_lien uuid, p_mois date,""",
    """CREATE OR REPLACE FUNCTION public.charges_du_lien_du_mois(p_lien uuid, p_compte bigint, p_mois date,""")
rep("""CREATE OR REPLACE FUNCTION public.grille_des_charges_du_lien(p_lien uuid, p_annee integer,""",
    """CREATE OR REPLACE FUNCTION public.grille_des_charges_du_lien(p_lien uuid, p_compte bigint, p_annee integer,""")
rep("""CREATE OR REPLACE FUNCTION public.lignes_d_une_charge_du_lien(p_lien uuid, p_charge uuid)""",
    """CREATE OR REPLACE FUNCTION public.lignes_d_une_charge_du_lien(p_lien uuid, p_compte bigint, p_charge uuid)""")
rep("""CREATE OR REPLACE FUNCTION public.fichiers_d_une_charge_du_lien(p_lien uuid, p_charge uuid)""",
    """CREATE OR REPLACE FUNCTION public.fichiers_d_une_charge_du_lien(p_lien uuid, p_compte bigint, p_charge uuid)""")
rep("""FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien);""", """FROM public.lien_actif_du_cabinet_pour_les_charges(p_lien, p_compte);""", 4)
rex(r'public\.charges_du_lien_du_mois\(uuid, date,', 'public.charges_du_lien_du_mois(uuid, bigint, date,', 2)
rex(r'public\.grille_des_charges_du_lien\(uuid, integer,', 'public.grille_des_charges_du_lien(uuid, bigint, integer,', 2)
rex(r'public\.lignes_d_une_charge_du_lien\(uuid, uuid\)', 'public.lignes_d_une_charge_du_lien(uuid, bigint, uuid)', 2)
rex(r'public\.fichiers_d_une_charge_du_lien\(uuid, uuid\)', 'public.fichiers_d_une_charge_du_lien(uuid, bigint, uuid)', 2)
i = src.index('-- Nombre de charges à valider de chaque client lié')
j = src.index('RESET ROLE;\n-- =====================================================================\n-- 8. Essais')
src = src[:i] + open(f'{T}/correction-charges/bloc-a-valider.sql', encoding='utf-8').read().rstrip('\n') + '\n\n' + src[j:]

# 8. Données d'essai : cabinet D non vérifié, clients E et F, comptes du cabinet, dossiers, équipes, déclaration
rep("""INSERT INTO fournisseurs (societe_id, nom) VALUES (1, 'Fournisseur de A'), (2, 'Fournisseur de B');
""", """INSERT INTO fournisseurs (societe_id, nom) VALUES (1, 'Fournisseur de A'), (2, 'Fournisseur de B');
""" + blocs['donnees'])

# E3 : copie nettoyée de la photo et PDF de la photo d'une facture papier
rep("""INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, current_setting('essai.c3')::bigint, 1, uuidv7(), 'ticket.jpg', 'image/jpeg', 4096, true, repeat('b', 64), 'societe-1/bbb.jpg',
  now(), now(), 1, 'Propriétaire A', now(), now());""",
    """-- photo d'une facture papier : copie nettoyée et PDF de la photo, faits par PILIQI, avec leurs empreintes
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, facture_papier, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  chemin_affichage, empreinte_affichage, chemin_pdf_papier, empreinte_pdf_papier, horodatage_pdf_papier,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, current_setting('essai.c3')::bigint, 1, uuidv7(), true, 'ticket.jpg', 'image/jpeg', 4096, true, repeat('b', 64), 'societe-1/bbb.jpg',
  'societe-1/bbb-net.jpg', repeat('5', 64), 'societe-1/bbb.pdf', repeat('6', 64), now(),
  now(), now(), 1, 'Propriétaire A', now(), now());""")

# E5 : par le verrou du lien, depuis l'espace du cabinet
i = src.index('-- E5 charge née validée par le cabinet lié')
j = src.index('-- E6 correction de C1')
src = src[:i] + blocs['e5'] + blocs['verrou_essais'] + '\n' + src[j:]

# E9 : expert-comptable déclaré, par le verrou de sa déclaration
i = src.index("-- E9 l'expert-comptable déclaré")
j = src.index("-- E8 envoi d'un fichier pour C2")
src = src[:i] + blocs['e9'] + '\n' + src[j:]

# K : le compte en paramètre
rex(r'public\.charges_du_lien_du_mois\((l\d), ', r'public.charges_du_lien_du_mois(\1, 4, ', 11)
rex(r'public\.grille_des_charges_du_lien\(l1, ', 'public.grille_des_charges_du_lien(l1, 4, ', 4)
rex(r'public\.fichiers_d_une_charge_du_lien\(l1, ', 'public.fichiers_d_une_charge_du_lien(l1, 4, ', 2)
rex(r'public\.lignes_d_une_charge_du_lien\(l1, ', 'public.lignes_d_une_charge_du_lien(l1, 4, ', 1)
rep("""FROM public.charges_a_valider_des_liens_du_cabinet();""", """FROM public.charges_a_valider_des_liens_du_cabinet(4);""")
rep("""  RAISE NOTICE 'OK K1 à K15 : le cabinet ne lit que par son lien actif, l''extourne comptée en moins, l''extourne d''un avoir en plus, pages par curseur';
END $$;""", """  RAISE NOTICE 'OK K1 à K15 : le cabinet ne lit que par son lien actif, l''extourne comptée en moins, l''extourne d''un avoir en plus, pages par curseur';
  -- K16 à K18 : le rôle du compte dans l'équipe du dossier
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, 9, '2027-03-01', NULL, false, 'toutes', NULL);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K16 : un compte hors de l''équipe du dossier lit % charges', n; END IF;
  SELECT coalesce(sum(nombre), 0) INTO n FROM public.charges_a_valider_des_liens_du_cabinet(9);
  IF n <> 0 THEN RAISE EXCEPTION 'ÉCHEC K16b : un compte hors de l''équipe compte % charges à valider', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, 8, '2027-03-01', NULL, false, 'toutes', NULL);
  IF n <> 7 THEN RAISE EXCEPTION 'ÉCHEC K17 : le propriétaire du cabinet lit % charges (7 attendues)', n; END IF;
  SELECT count(*) INTO n FROM public.charges_du_lien_du_mois(l1, 7, '2027-03-01', NULL, false, 'toutes', NULL);
  IF n <> 7 THEN RAISE EXCEPTION 'ÉCHEC K18 : la consultation lit % charges (7 attendues)', n; END IF;
  RAISE NOTICE 'OK K16 à K18 : hors de l''équipe, rien ; le propriétaire du cabinet et la consultation lisent';
END $$;""")

# Indemnités kilométriques, avant le contrôle « sans contexte »
rep("""-- Sans contexte : aucune ligne
""", blocs['essais_ik'] + """
-- Sans contexte : aucune ligne
""")
rep("""       + (SELECT count(*) FROM fichiers_en_controle_societe) + (SELECT count(*) FROM types_de_charge_de_la_societe) INTO n;""",
    """       + (SELECT count(*) FROM fichiers_en_controle_societe) + (SELECT count(*) FROM types_de_charge_de_la_societe)
       + (SELECT count(*) FROM vehicules_personnels) + (SELECT count(*) FROM kilometres_hors_piliqi) + (SELECT count(*) FROM trajets) INTO n;""", 2)

# Concurrence, avant le contrôle de l'isolation
rep("""-- ---------------------------------------------------------------------
-- 9. Contrôle de l'isolation (app:verifier-isolation) : 0 ligne attendue""", blocs['concurrence'] + """
-- ---------------------------------------------------------------------
-- 9. Contrôle de l'isolation (app:verifier-isolation) : 0 ligne attendue""")

# 9. Contrôle de l'isolation : tables des indemnités et carte grise
rep("""UNION ALL SELECT 'fichiers_en_controle_societe.lien', f.id FROM fichiers_en_controle_societe f JOIN liens_cabinet l ON l.id = f.ajoute_lien_id WHERE l.societe_id <> f.societe_id;""",
    """UNION ALL SELECT 'fichiers_en_controle_societe.lien', f.id FROM fichiers_en_controle_societe f JOIN liens_cabinet l ON l.id = f.ajoute_lien_id WHERE l.societe_id <> f.societe_id
UNION ALL SELECT 'fichiers_en_controle_societe.vehicule', f.id FROM fichiers_en_controle_societe f JOIN vehicules_personnels v ON v.id = f.vehicule_id WHERE v.societe_id <> f.societe_id OR v.user_id IS DISTINCT FROM f.ajoute_par_id
UNION ALL SELECT 'vehicules_personnels.compte', v.id FROM vehicules_personnels v JOIN users u ON u.id = v.user_id WHERE u.societe_id <> v.societe_id
UNION ALL SELECT 'kilometres_hors_piliqi.compte', k.id FROM kilometres_hors_piliqi k JOIN users u ON u.id = k.user_id WHERE u.societe_id <> k.societe_id
UNION ALL SELECT 'trajets.vehicule', t.id FROM trajets t JOIN vehicules_personnels v ON v.id = t.vehicule_id WHERE v.societe_id <> t.societe_id OR v.user_id <> t.user_id
UNION ALL SELECT 'trajets.charge', t.id FROM trajets t JOIN charges c ON c.id = t.charge_id LEFT JOIN trajets o ON o.charge_id = c.charge_d_origine_id
 WHERE c.societe_id <> t.societe_id OR (c.charge_d_origine_id IS NULL AND c.deposee_par_id IS DISTINCT FROM t.user_id)
    OR (c.charge_d_origine_id IS NOT NULL AND o.user_id IS DISTINCT FROM t.user_id)
UNION ALL SELECT 'trajets.compte', t.id FROM trajets t JOIN users u ON u.id = t.user_id WHERE u.societe_id <> t.societe_id;""")

# 10. Catalogue : nouvelles tables, place des cartes grises, colonnes et index pour relire les fiches
rep("""       AND piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL) AS octets;""",
    """       AND piece_de_charge_id IS NULL AND piece_jointe_fournisseur_id IS NULL AND NOT jointe_au_vehicule) AS octets;""")
rex(r"'types_de_charge_de_la_societe'::regclass\)",
    "'types_de_charge_de_la_societe'::regclass, 'vehicules_personnels'::regclass, 'kilometres_hors_piliqi'::regclass, 'trajets'::regclass, 'liens_cabinet'::regclass)", 4)
rex(r"'fichiers_en_controle_societe', 'types_de_charge_de_la_societe'\) ORDER BY",
    "'fichiers_en_controle_societe', 'types_de_charge_de_la_societe', 'vehicules_personnels', 'kilometres_hors_piliqi', 'trajets', 'liens_cabinet') ORDER BY", 2)
src = src.rstrip('\n') + """

-- Colonnes et index des tables de la partie (relecture des fiches et des gestes)
SELECT 'colonnes' AS catalogue, c.table_name, string_agg(c.column_name, ',' ORDER BY c.ordinal_position)
  FROM information_schema.columns c
 WHERE c.table_schema = 'public' AND c.table_name IN ('types_de_charge_de_la_societe', 'charges', 'pieces_de_charge', 'fichiers_en_controle_societe',
       'lignes_de_charge', 'vehicules_personnels', 'kilometres_hors_piliqi', 'trajets')
 GROUP BY c.table_name ORDER BY c.table_name;
SELECT 'index' AS catalogue, tablename, indexname FROM pg_indexes
 WHERE schemaname = 'public' AND tablename IN ('vehicules_personnels', 'kilometres_hors_piliqi', 'trajets', 'pieces_de_charge', 'fichiers_en_controle_societe')
 ORDER BY tablename, indexname;
"""

open(f'{T}/correction-charges/essai-charges-corrige.sql', 'w', encoding='utf-8').write(src)
print('écrit', len(src.splitlines()), 'lignes')
