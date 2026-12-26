import pathlib
f = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/charges-correction-2/essai-charges-2.sql')
s = f.read_text()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (old[:80], c, n)
    s = s.replace(old, new)

# En-tête
rep("-- étiquette de X2, essais R30 et R31, contrôle de la nuit des envois en attente)\n",
    "-- étiquette de X2, essais R30 et R31, contrôle de la nuit des envois en attente ; tour 4 :\n"
    "-- societes.type_activite du cahier/2, déclencheurs charges_d_une_societe_a_etablissements et\n"
    "-- types_de_charge_d_une_societe_a_etablissements, contrainte fichiers_en_controle_societe_fournisseur_sans_comptable,\n"
    "-- essais KC1 à KC8 et FC1 à FC3)\n")

# Squelette de societes : nom de la colonne du cahier/2 (societe/identite)
rep("  type text NOT NULL CHECK (type IN ('entreprise', 'cabinet')),\n",
    "  type_activite text NOT NULL CHECK (type_activite IN ('entreprise', 'cabinet')),\n")
rep("CONSTRAINT societes_id_type_unique UNIQUE (id, type)", "CONSTRAINT societes_id_type_unique UNIQUE (id, type_activite)")
rep("s.type = 'cabinet'", "s.type_activite = 'cabinet'", 3)
rep("INSERT INTO societes (type) VALUES", "INSERT INTO societes (type_activite) VALUES", 2)
rep("INSERT INTO societes (id, type, validee_le)", "INSERT INTO societes (id, type_activite, validee_le)")

# Garde des types : société d'un cabinet
rep("ALTER TABLE types_de_charge_de_la_societe ENABLE ROW LEVEL SECURITY;\n",
"""-- Société d'un cabinet d'expertise comptable : aucun type de la société (cabinets.md:99, :101 ; question 9 de charges.md,
-- option a) ; société introuvable : refus, comme le code existant
CREATE OR REPLACE FUNCTION public.garde_types_de_charge_d_une_societe_a_etablissements() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF COALESCE((SELECT s.type_activite FROM public.societes s WHERE s.id = NEW.societe_id), 'cabinet') = 'cabinet' THEN
    RAISE EXCEPTION 'types_de_charge_d_une_societe_a_etablissements : la société d''un cabinet n''a pas de types de charge à elle';
  END IF;
  RETURN NEW;
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_types_de_charge_d_une_societe_a_etablissements() FROM PUBLIC;
CREATE TRIGGER types_de_charge_d_une_societe_a_etablissements BEFORE INSERT OR UPDATE OF societe_id ON types_de_charge_de_la_societe
  FOR EACH ROW EXECUTE FUNCTION public.garde_types_de_charge_d_une_societe_a_etablissements();

ALTER TABLE types_de_charge_de_la_societe ENABLE ROW LEVEL SECURITY;
""")

# Garde des charges : société d'un cabinet
rep("CREATE TRIGGER charges_validee_figee BEFORE UPDATE ON charges FOR EACH ROW EXECUTE FUNCTION public.garde_charges_validee_figee();\n",
"""-- Société d'un cabinet d'expertise comptable (cabinets.md:99 à :102, abonnements-formules.md:31) : ses notes de frais
-- et ses indemnités kilométriques, et ce qui les corrige (extourne, charge nouvelle, avoir, extourne d'un avoir : la charge
-- d'origine, de la même société, est déjà passée par cette garde) ; jamais une charge ordinaire, une fiche de fournisseur,
-- « Importer en charge », une facture de PILIQI, un dépôt du comptable ni un type de la société. Nom du cahier/2, qui
-- refusait toute charge d'un cabinet ; société introuvable : refus, comme le code existant
CREATE OR REPLACE FUNCTION public.garde_charges_d_une_societe_a_etablissements() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF COALESCE((SELECT s.type_activite FROM public.societes s WHERE s.id = NEW.societe_id), 'cabinet') = 'cabinet'
     AND (NEW.fournisseur_id IS NOT NULL
          OR NEW.type_de_la_societe_id IS NOT NULL
          OR NEW.origine NOT IN ('client', 'trajet')
          OR (NEW.charge_d_origine_id IS NULL AND NOT (NEW.note_de_frais OR NEW.origine = 'trajet'))) THEN
    RAISE EXCEPTION 'charges_d_une_societe_a_etablissements : la société d''un cabinet n''a que ses notes de frais et ses indemnités kilométriques, sans fiche de fournisseur, import ni type à elle';
  END IF;
  RETURN NEW;
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_charges_d_une_societe_a_etablissements() FROM PUBLIC;
CREATE TRIGGER charges_d_une_societe_a_etablissements BEFORE INSERT OR UPDATE ON charges
  FOR EACH ROW EXECUTE FUNCTION public.garde_charges_d_une_societe_a_etablissements();
CREATE TRIGGER charges_validee_figee BEFORE UPDATE ON charges FOR EACH ROW EXECUTE FUNCTION public.garde_charges_validee_figee();
""")

# Documents d'une fiche de fournisseur : jamais un comptable (catalogue.md:102)
rep("  CONSTRAINT fichiers_en_controle_societe_cabinet_lien CHECK (ajoute_par_cabinet_id IS NULL OR (ajoute_cabinet_id IS NOT NULL AND ajoute_lien_id IS NOT NULL)),\n",
    "  CONSTRAINT fichiers_en_controle_societe_cabinet_lien CHECK (ajoute_par_cabinet_id IS NULL OR (ajoute_cabinet_id IS NOT NULL AND ajoute_lien_id IS NOT NULL)),\n"
    "  -- document d'une fiche de fournisseur : jamais par un compte du cabinet lié ni par l'expert-comptable déclaré (catalogue.md:102)\n"
    "  CONSTRAINT fichiers_en_controle_societe_fournisseur_sans_comptable CHECK (role <> 'document_fournisseur' OR (ajoute_par_cabinet_id IS NULL AND ajoute_lien_id IS NULL)),\n")

# Essais, avant le contrôle de l'isolation
bloc = r"""-- ---------------------------------------------------------------------
-- Société d'un cabinet d'expertise comptable (C, société 3) : notes de frais et indemnités kilométriques
-- seules, avec leurs corrections ; le reste refusé par la base (KC1 à KC8). Documents d'une fiche de
-- fournisseur jamais envoyés par un comptable (FC1 à FC3). Chaque refus exige le nom de sa garde.
-- ---------------------------------------------------------------------
INSERT INTO etablissements (societe_id) VALUES (3) RETURNING id AS e_cab \gset
-- fiche glissée par le superutilisateur de l'essai (societe/fournisseurs la refuse à un cabinet) : la garde des charges la refuse aussi
INSERT INTO fournisseurs (societe_id, nom) VALUES (3, 'Fournisseur glissé chez C') RETURNING id AS f_cab \gset
SELECT set_config('essai.e_cab', :'e_cab', false), set_config('essai.f_cab', :'f_cab', false) \gset
SET ROLE piliqi_app;
-- Panneau de l'établissement du cabinet
SELECT set_config('piliqi.societe_id', '3', false), set_config('piliqi.etablissement_id', :'e_cab', false),
       set_config('piliqi.etablissements_lisibles', :'e_cab', false), set_config('piliqi.etablissements_ecriture', :'e_cab', false) \gset

-- KC1 note de frais du propriétaire du cabinet, validée, corrigée (extourne et charge nouvelle), puis la charge nouvelle corrigée à son tour
BEGIN;
INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, type, fournisseur, date_piece, mois_tva,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (3, :e_cab, 'a_valider', 'client', true, 'fournitures', 'Papeterie du centre', '2027-06-03', '2027-06-01',
  1000, 200, 1200, 200, 8, 'Propriétaire C', now(), now()) RETURNING id AS nf_cab \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (3, :nf_cab, 1, 'toute_la_tva', 2000, 1000, 200, 1200, 100, 200, now(), now());
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (3, :nf_cab, 1, uuidv7(), 'ticket.pdf', 'application/pdf', 1000, true, repeat('d', 64), 'societe-3/ddd.pdf', now(), now(), 8, 'Propriétaire C', now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 8, validee_par_nom = 'Propriétaire C', validee_le = now(),
  mois_tva_fixe = true, updated_at = now() WHERE id = :nf_cab;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, fournisseur, date_piece, mois_tva,
  mois_tva_fixe, total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (3, :e_cab, 'extourne', :nf_cab, 'Montant mal lu', 'a_valider', 'client', 'fournitures', 'Papeterie du centre', '2027-06-03', '2027-06-01',
  true, 1000, 200, 1200, 200, 8, 'Propriétaire C', now(), now()) RETURNING id AS x1_cab \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (3, :x1_cab, 1, 'toute_la_tva', 2000, 1000, 200, 1200, 100, 200, now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 8, validee_par_nom = 'Propriétaire C', validee_le = now(), updated_at = now() WHERE id = :x1_cab;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, fournisseur, date_piece, mois_tva,
  mois_tva_fixe, total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (3, :e_cab, 'charge', :nf_cab, 'Montant mal lu', 'a_valider', 'client', 'fournitures', 'Papeterie du centre', '2027-06-03', '2027-06-01',
  true, 1100, 220, 1320, 220, 8, 'Propriétaire C', now(), now()) RETURNING id AS r1_cab \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (3, :r1_cab, 1, 'toute_la_tva', 2000, 1100, 220, 1320, 100, 220, now(), now());
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (3, :r1_cab, 1, uuidv7(), 'ticket-lisible.pdf', 'application/pdf', 1100, false, repeat('e', 64), 'societe-3/eee.pdf', now(), now(), 8, 'Propriétaire C', now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 8, validee_par_nom = 'Propriétaire C', validee_le = now(), updated_at = now() WHERE id = :r1_cab;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, fournisseur, date_piece, mois_tva,
  mois_tva_fixe, total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (3, :e_cab, 'extourne', :r1_cab, 'Taux mal lu', 'a_valider', 'client', 'fournitures', 'Papeterie du centre', '2027-06-03', '2027-06-01',
  true, 1100, 220, 1320, 220, 8, 'Propriétaire C', now(), now()) RETURNING id AS x2_cab \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (3, :x2_cab, 1, 'toute_la_tva', 2000, 1100, 220, 1320, 100, 220, now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'proprietaire', validee_par_id = 8, validee_par_nom = 'Propriétaire C', validee_le = now(), updated_at = now() WHERE id = :x2_cab;
INSERT INTO charges (societe_id, etablissement_id, nature, charge_d_origine_id, motif_correction, etat, origine, type, fournisseur, date_piece, mois_tva,
  mois_tva_fixe, total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
  VALUES (3, :e_cab, 'charge', :r1_cab, 'Taux mal lu', 'a_valider', 'client', 'fournitures', 'Papeterie du centre', '2027-06-03', '2027-06-01',
  true, 1100, 110, 1210, 110, 8, 'Propriétaire C', now(), now()) RETURNING id AS r2_cab \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (3, :r2_cab, 1, 'toute_la_tva', 1000, 1100, 110, 1210, 100, 110, now(), now());
COMMIT;
SELECT set_config('essai.r2_cab', :'r2_cab', false) \gset
DO $$ DECLARE n bigint; BEGIN
  SELECT count(*) INTO n FROM charges WHERE societe_id = 3;
  IF n <> 5 THEN RAISE EXCEPTION 'ÉCHEC KC1 : % charges dans la société du cabinet (5 attendues)', n; END IF;
  RAISE NOTICE 'OK KC1 : note de frais du cabinet validée, corrigée, et sa charge nouvelle corrigée à son tour (5 lignes)';
END $$;

-- KC2 charge d'un trajet d'un membre du cabinet : permise (la transaction s'annule avant le contrôle différé, faute de trajet)
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, type, date_piece, mois_tva,
      total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (3, current_setting('essai.e_cab')::bigint, 'a_valider', 'trajet', true, 'indemnites_kilometriques', '2027-06-04', '2027-06-01',
      0, 0, 0, 0, 4, 'Collaborateur C', now(), now());
    RAISE EXCEPTION 'retour KC2';
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus <> 'retour KC2' THEN RAISE EXCEPTION 'ÉCHEC KC2 : charge d''un trajet refusée dans la société d''un cabinet (%)', refus; END IF;
  RAISE NOTICE 'OK KC2 : charge d''un trajet permise dans la société d''un cabinet';
END $$;

-- KC3 à KC6 refusés par charges_d_une_societe_a_etablissements, rien écrit
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (3, current_setting('essai.e_cab')::bigint, 'piece_sans_chiffres', 'client', 'loyer', 'Bailleur', '2027-06-05', '2027-06-01', 8, 'Propriétaire C', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('charges_d_une_societe_a_etablissements' in refus) = 0 THEN RAISE EXCEPTION 'ÉCHEC KC3 : charge ordinaire acceptée chez un cabinet (%)', refus; END IF;
  RAISE NOTICE 'OK KC3 : charge ordinaire refusée : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, date_piece, mois_tva, ttc_annonce, deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (3, current_setting('essai.e_cab')::bigint, 'piece_sans_chiffres', 'plateforme', true, '2027-06-05', '2027-06-01', 1500, 8, 'Propriétaire C', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('charges_d_une_societe_a_etablissements' in refus) = 0 THEN RAISE EXCEPTION 'ÉCHEC KC4 : « Importer en charge » accepté chez un cabinet (%)', refus; END IF;
  RAISE NOTICE 'OK KC4 : import en charge refusé, même marqué note de frais : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, note_de_frais, fournisseur, fournisseur_id, date_piece, mois_tva, ttc_annonce,
      deposee_par_id, deposee_par_nom, created_at, updated_at)
      VALUES (3, current_setting('essai.e_cab')::bigint, 'piece_sans_chiffres', 'client', true, 'Fournisseur glissé chez C', current_setting('essai.f_cab')::bigint,
      '2027-06-05', '2027-06-01', 1500, 8, 'Propriétaire C', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('charges_d_une_societe_a_etablissements' in refus) = 0 THEN RAISE EXCEPTION 'ÉCHEC KC5 : fiche de fournisseur acceptée chez un cabinet (%)', refus; END IF;
  RAISE NOTICE 'OK KC5 : note de frais avec une fiche de fournisseur refusée : %', refus;
  refus := NULL;
  BEGIN
    UPDATE charges SET fournisseur_id = current_setting('essai.f_cab')::bigint, updated_at = now() WHERE id = current_setting('essai.r2_cab')::bigint;
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('charges_d_une_societe_a_etablissements' in refus) = 0 THEN RAISE EXCEPTION 'ÉCHEC KC6 : fiche de fournisseur posée après coup chez un cabinet (%)', refus; END IF;
  RAISE NOTICE 'OK KC6 : fiche de fournisseur ajoutée à une charge admise refusée : %', refus;
END $$;

-- KC7 type de la société refusé (espace de la société du cabinet) ; KC8 rien écrit par les refus
SELECT set_config('piliqi.etablissement_id', '', false) \gset
DO $$ DECLARE refus text; n bigint; BEGIN
  BEGIN
    INSERT INTO types_de_charge_de_la_societe (societe_id, nom, type_piliqi, cree_par_id, cree_par_nom, created_at, updated_at)
      VALUES (3, 'Fournitures du cabinet', 'fournitures', 8, 'Propriétaire C', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('types_de_charge_d_une_societe_a_etablissements' in refus) = 0 THEN RAISE EXCEPTION 'ÉCHEC KC7 : type de la société accepté chez un cabinet (%)', refus; END IF;
  RAISE NOTICE 'OK KC7 : type de la société refusé chez un cabinet : %', refus;
  SELECT (SELECT count(*) FROM charges WHERE societe_id = 3) + (SELECT count(*) FROM types_de_charge_de_la_societe WHERE societe_id = 3)
       + (SELECT count(*) FROM charges WHERE societe_id = 3 AND fournisseur_id IS NOT NULL) INTO n;
  IF n <> 5 THEN RAISE EXCEPTION 'ÉCHEC KC8 : les refus ont écrit (% lignes au lieu de 5)', n; END IF;
  RAISE NOTICE 'OK KC8 : rien écrit par les refus (5 charges admises, aucun type, aucune fiche)';
END $$;

-- FC1 à FC3 : document d'une fiche de fournisseur de A (espace de la société A)
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '1,2', false) \gset
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, fournisseur_id, libelle, nom, taille, compte_dans_la_place, chemin_zone,
      ajoute_par_id, ajoute_lien_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'document_fournisseur', 1, 'RIB', 'rib.pdf', 300, true, 'zone/rib-ec.pdf', 5, 2, 'Expert déclaré de A', now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('fichiers_en_controle_societe_fournisseur_sans_comptable' in refus) = 0 THEN
    RAISE EXCEPTION 'ÉCHEC FC1 : document de fournisseur envoyé par l''expert-comptable déclaré (%)', refus; END IF;
  RAISE NOTICE 'OK FC1 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, fournisseur_id, libelle, nom, taille, compte_dans_la_place, chemin_zone,
      ajoute_par_cabinet_id, ajoute_cabinet_id, ajoute_lien_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'document_fournisseur', 1, 'RIB', 'rib.pdf', 300, true, 'zone/rib-cab.pdf', 4, 3, 1, 'Collaborateur C', now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR position('fichiers_en_controle_societe_fournisseur_sans_comptable' in refus) = 0 THEN
    RAISE EXCEPTION 'ÉCHEC FC2 : document de fournisseur envoyé par le cabinet lié (%)', refus; END IF;
  RAISE NOTICE 'OK FC2 : %', refus;
  refus := NULL;
  BEGIN
    INSERT INTO fichiers_en_controle_societe (societe_id, envoi, ordre, role, fournisseur_id, libelle, nom, taille, compte_dans_la_place, chemin_zone,
      ajoute_par_id, ajoute_par_nom, envoye_le)
      VALUES (1, uuidv7(), 1, 'document_fournisseur', 1, 'RIB', 'rib.pdf', 300, true, 'zone/rib-p.pdf', 1, 'Propriétaire A', now());
    RAISE EXCEPTION 'retour FC3';
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus <> 'retour FC3' THEN RAISE EXCEPTION 'ÉCHEC FC3 : document de fournisseur du propriétaire refusé (%)', refus; END IF;
  RAISE NOTICE 'OK FC3 : document de fournisseur envoyé par le propriétaire, permis';
END $$;
RESET ROLE;

-- ---------------------------------------------------------------------
-- 9. Contrôle de l'isolation (app:verifier-isolation) : 0 ligne attendue
"""
rep("""-- ---------------------------------------------------------------------
-- 9. Contrôle de l'isolation (app:verifier-isolation) : 0 ligne attendue
""", bloc)
f.write_text(s)
print('ok', len(s))
