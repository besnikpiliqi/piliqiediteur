-- =====================================================================
-- 4 bis. Indemnités kilométriques : vehicules_personnels, kilometres_hors_piliqi,
--        trajets (données de la société, charges-et-tva.md:50-54)
-- =====================================================================
CREATE TABLE vehicules_personnels (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  user_id bigint NOT NULL,
  type text NOT NULL,
  puissance_fiscale smallint NULL,
  electrique boolean NOT NULL DEFAULT false,
  immatriculation text NOT NULL,
  immatriculation_cle text COLLATE "C" GENERATED ALWAYS AS (public.forme_compacte(immatriculation)) STORED,
  carte_grise_nom text NULL,
  carte_grise_type_mime text NULL,
  carte_grise_taille bigint NULL,
  carte_grise_empreinte char(64) NULL,
  carte_grise_chemin text NULL,
  carte_grise_chemin_affichage text NULL,
  carte_grise_empreinte_affichage char(64) NULL,
  carte_grise_recue_le timestamptz(0) NULL,
  remplace_le timestamptz(0) NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT vehicules_personnels_pkey PRIMARY KEY (id),
  CONSTRAINT vehicules_personnels_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT vehicules_personnels_societe_id_unique UNIQUE (societe_id, id),
  CONSTRAINT vehicules_personnels_compte_unique UNIQUE (societe_id, id, user_id),
  CONSTRAINT vehicules_personnels_type_connu CHECK (type IN ('automobile', 'deux_roues', 'cyclomoteur')),
  -- la puissance administrative choisit la ligne du barème ; un cyclomoteur n'en a pas
  CONSTRAINT vehicules_personnels_puissance CHECK ((type = 'cyclomoteur') = (puissance_fiscale IS NULL)
    AND (puissance_fiscale IS NULL OR puissance_fiscale BETWEEN 1 AND 99)),
  CONSTRAINT vehicules_personnels_immatriculation_lisible CHECK (char_length(immatriculation) BETWEEN 2 AND 20
    AND char_length(public.forme_compacte(immatriculation)) BETWEEN 2 AND 20),
  CONSTRAINT vehicules_personnels_carte_grise_complete CHECK (num_nonnulls(carte_grise_nom, carte_grise_type_mime, carte_grise_taille,
    carte_grise_empreinte, carte_grise_chemin, carte_grise_recue_le) IN (0, 6)),
  CONSTRAINT vehicules_personnels_carte_grise_type CHECK (carte_grise_type_mime IS NULL
    OR carte_grise_type_mime IN ('application/pdf', 'image/jpeg', 'image/png', 'image/heic')),
  CONSTRAINT vehicules_personnels_carte_grise_copie CHECK (coalesce(carte_grise_type_mime LIKE 'image/%', false) = (carte_grise_chemin_affichage IS NOT NULL)
    AND (carte_grise_chemin_affichage IS NULL) = (carte_grise_empreinte_affichage IS NULL)),
  CONSTRAINT vehicules_personnels_carte_grise_taille CHECK (carte_grise_taille IS NULL OR carte_grise_taille >= 0),
  CONSTRAINT vehicules_personnels_empreintes_lisibles CHECK ((carte_grise_empreinte IS NULL OR carte_grise_empreinte ~ '^[0-9a-f]{64}$')
    AND (carte_grise_empreinte_affichage IS NULL OR carte_grise_empreinte_affichage ~ '^[0-9a-f]{64}$')),
  CONSTRAINT vehicules_personnels_textes_bornes CHECK ((carte_grise_nom IS NULL OR char_length(carte_grise_nom) BETWEEN 1 AND 255)
    AND (carte_grise_chemin IS NULL OR char_length(carte_grise_chemin) BETWEEN 1 AND 255)
    AND (carte_grise_chemin_affichage IS NULL OR char_length(carte_grise_chemin_affichage) BETWEEN 1 AND 255)),
  CONSTRAINT vehicules_personnels_societe_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT vehicules_personnels_compte_fk FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
-- immatriculation unique parmi les véhicules actifs du compte (forme compacte : « AB-123-CD » = « ab 123 cd »)
CREATE UNIQUE INDEX vehicules_personnels_immatriculation_active_unique ON vehicules_personnels (societe_id, user_id, immatriculation_cle) WHERE remplace_le IS NULL;
-- « Mes véhicules » du compte, actifs d'abord
CREATE INDEX vehicules_personnels_compte_idx ON vehicules_personnels (societe_id, user_id, remplace_le, id);
-- la carte grise ne compte jamais dans la place (place-des-documents.md, l. 14) : aucun index de la place

ALTER TABLE vehicules_personnels ENABLE ROW LEVEL SECURITY;
ALTER TABLE vehicules_personnels FORCE ROW LEVEL SECURITY;
-- Donnée de la société (BelongsToSociete) : panneau et espace de la société ; le compte se filtre dans l'action
CREATE POLICY vehicules_personnels_lecture ON vehicules_personnels FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY vehicules_personnels_ajout ON vehicules_personnels FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY vehicules_personnels_modification ON vehicules_personnels FOR UPDATE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint)
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
REVOKE ALL ON vehicules_personnels FROM PUBLIC;
GRANT SELECT, INSERT, UPDATE ON vehicules_personnels TO piliqi_app;
GRANT SELECT ON vehicules_personnels TO piliqi_controle;

CREATE TABLE kilometres_hors_piliqi (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  user_id bigint NOT NULL,
  immatriculation text NOT NULL,
  immatriculation_cle text COLLATE "C" GENERATED ALWAYS AS (public.forme_compacte(immatriculation)) STORED,
  annee smallint NOT NULL,
  kilometres integer NOT NULL,
  saisis_le timestamptz(0) NOT NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT kilometres_hors_piliqi_pkey PRIMARY KEY (id),
  CONSTRAINT kilometres_hors_piliqi_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT kilometres_hors_piliqi_societe_id_unique UNIQUE (societe_id, id),
  -- une saisie par compte, immatriculation et année civile ; c'est aussi la ligne que verrouille le cumul
  CONSTRAINT kilometres_hors_piliqi_annee_unique UNIQUE (societe_id, user_id, immatriculation_cle, annee),
  CONSTRAINT kilometres_hors_piliqi_bornes CHECK (kilometres BETWEEN 0 AND 1000000 AND annee BETWEEN 2000 AND 2200
    AND char_length(immatriculation) BETWEEN 2 AND 20),
  CONSTRAINT kilometres_hors_piliqi_societe_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT kilometres_hors_piliqi_compte_fk FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
ALTER TABLE kilometres_hors_piliqi ENABLE ROW LEVEL SECURITY;
ALTER TABLE kilometres_hors_piliqi FORCE ROW LEVEL SECURITY;
CREATE POLICY kilometres_hors_piliqi_lecture ON kilometres_hors_piliqi FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY kilometres_hors_piliqi_ajout ON kilometres_hors_piliqi FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
-- FOR UPDATE : seulement pour verrouiller la ligne (FOR NO KEY UPDATE) ; le déclencheur refuse toute modification
CREATE POLICY kilometres_hors_piliqi_verrou ON kilometres_hors_piliqi FOR UPDATE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint)
  WITH CHECK (false);
REVOKE ALL ON kilometres_hors_piliqi FROM PUBLIC;
GRANT SELECT, INSERT, UPDATE ON kilometres_hors_piliqi TO piliqi_app;
GRANT SELECT ON kilometres_hors_piliqi TO piliqi_controle;

CREATE TABLE trajets (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  societe_id bigint NOT NULL,
  user_id bigint NOT NULL,
  vehicule_id bigint NOT NULL,
  charge_id bigint NOT NULL,
  date_trajet date NOT NULL,
  annee smallint GENERATED ALWAYS AS (EXTRACT(YEAR FROM date_trajet)::smallint) STORED,
  depart text NOT NULL,
  arrivee text NOT NULL,
  motif text NOT NULL,
  aller_retour boolean NOT NULL DEFAULT false,
  kilometres integer NOT NULL,
  immatriculation_cle text COLLATE "C" NOT NULL,
  valide_le timestamptz(0) NULL,
  bareme_annee smallint NULL,
  bareme jsonb NULL,
  electrique boolean NULL,
  kilometres_avant integer NULL,
  montant_avant bigint NULL,
  montant_apres bigint NULL,
  montant bigint NULL,
  extourne_le timestamptz(0) NULL,
  created_at timestamptz(0) NOT NULL,
  updated_at timestamptz(0) NOT NULL,
  CONSTRAINT trajets_pkey PRIMARY KEY (id),
  CONSTRAINT trajets_uuid_unique UNIQUE (societe_id, uuid),
  CONSTRAINT trajets_societe_id_unique UNIQUE (societe_id, id),
  -- un trajet par charge, déposée comme une note de frais
  CONSTRAINT trajets_charge_unique UNIQUE (societe_id, charge_id),
  CONSTRAINT trajets_kilometres_entiers CHECK (kilometres BETWEEN 1 AND 100000),
  CONSTRAINT trajets_textes_bornes CHECK (char_length(depart) BETWEEN 1 AND 160 AND char_length(arrivee) BETWEEN 1 AND 160
    AND char_length(motif) BETWEEN 1 AND 255),
  -- calcul posé une fois, à la validation : barème copié, cumul d'avant, B avant et après, montant
  CONSTRAINT trajets_calcul_complet CHECK (num_nonnulls(valide_le, bareme_annee, bareme, electrique, kilometres_avant,
    montant_avant, montant_apres, montant) IN (0, 8)),
  CONSTRAINT trajets_calcul_coherent CHECK (valide_le IS NULL OR (montant = montant_apres - montant_avant AND montant >= 0
    AND montant_avant >= 0 AND kilometres_avant >= 0 AND jsonb_typeof(bareme) = 'object' AND bareme_annee BETWEEN 2000 AND annee)),
  CONSTRAINT trajets_extourne_apres_validation CHECK (extourne_le IS NULL OR valide_le IS NOT NULL),
  CONSTRAINT trajets_societe_fk FOREIGN KEY (societe_id) REFERENCES societes (id) ON DELETE RESTRICT,
  CONSTRAINT trajets_compte_fk FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT,
  -- le véhicule du même compte
  CONSTRAINT trajets_vehicule_fk FOREIGN KEY (societe_id, vehicule_id, user_id) REFERENCES vehicules_personnels (societe_id, id, user_id) ON DELETE RESTRICT,
  CONSTRAINT trajets_charge_fk FOREIGN KEY (societe_id, charge_id) REFERENCES charges (societe_id, id) ON DELETE RESTRICT
);
-- cumul de l'année du compte pour une immatriculation, trajets validés non extournés
CREATE INDEX trajets_cumul_idx ON trajets (societe_id, user_id, immatriculation_cle, annee) INCLUDE (kilometres)
  WHERE valide_le IS NOT NULL AND extourne_le IS NULL;
-- « Mes trajets » du compte, les plus récents d'abord ; état annuel d'un compte et d'une immatriculation
CREATE INDEX trajets_compte_idx ON trajets (societe_id, user_id, date_trajet DESC, id DESC);
CREATE INDEX trajets_vehicule_idx ON trajets (societe_id, vehicule_id, user_id);

ALTER TABLE trajets ENABLE ROW LEVEL SECURITY;
ALTER TABLE trajets FORCE ROW LEVEL SECURITY;
-- Donnée de la société : le cumul de l'année se lit sur tous les trajets du compte ; l'ajout et la
-- modification suivent la portée de sa charge (lue sous la sécurité de `charges`)
CREATE POLICY trajets_lecture ON trajets FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY trajets_ajout ON trajets FOR INSERT TO piliqi_app
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = trajets.societe_id AND c.id = trajets.charge_id
      AND c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[])));
CREATE POLICY trajets_modification ON trajets FOR UPDATE TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    AND EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = trajets.societe_id AND c.id = trajets.charge_id
      AND c.etablissement_id = ANY (string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[])))
  WITH CHECK (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
-- suppression d'une charge non validée par sa fonction de la base (7.1)
CREATE POLICY trajets_suppression_fn_lecture ON trajets FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY trajets_suppression_fn ON trajets FOR DELETE TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint AND valide_le IS NULL);
REVOKE ALL ON trajets FROM PUBLIC;
GRANT SELECT, INSERT, UPDATE ON trajets TO piliqi_app;
GRANT SELECT ON trajets TO piliqi_controle;

-- Véhicule : jamais à l'expert-comptable déclaré dans la société qu'il suit ; figé dès qu'un trajet validé le
-- porte (seul son remplacement se note) ; carte grise posée une fois ; remplacé, il ne change plus
CREATE OR REPLACE FUNCTION public.garde_vehicules_personnels() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF EXISTS (SELECT 1 FROM public.comptes_expert_comptable x WHERE x.societe_id = NEW.societe_id AND x.user_id = NEW.user_id) THEN
    RAISE EXCEPTION 'vehicules_personnels : l''expert-comptable déclaré n''a pas de véhicule dans la société qu''il suit';
  END IF;
  IF TG_OP = 'INSERT' THEN
    IF NEW.remplace_le IS NOT NULL OR NEW.carte_grise_chemin IS NOT NULL THEN
      RAISE EXCEPTION 'vehicules_personnels : un véhicule naît actif, sa carte grise jointe après ses contrôles';
    END IF;
    RETURN NEW;
  END IF;
  IF (NEW.id, NEW.uuid, NEW.societe_id, NEW.user_id, NEW.created_at) IS DISTINCT FROM (OLD.id, OLD.uuid, OLD.societe_id, OLD.user_id, OLD.created_at)
     OR (OLD.remplace_le IS NOT NULL AND (NEW.type, NEW.puissance_fiscale, NEW.electrique, NEW.immatriculation, NEW.carte_grise_chemin, NEW.remplace_le)
           IS DISTINCT FROM (OLD.type, OLD.puissance_fiscale, OLD.electrique, OLD.immatriculation, OLD.carte_grise_chemin, OLD.remplace_le))
     OR (OLD.carte_grise_chemin IS NOT NULL AND (NEW.carte_grise_nom, NEW.carte_grise_type_mime, NEW.carte_grise_taille,
           NEW.carte_grise_empreinte, NEW.carte_grise_chemin, NEW.carte_grise_chemin_affichage, NEW.carte_grise_empreinte_affichage, NEW.carte_grise_recue_le)
           IS DISTINCT FROM (OLD.carte_grise_nom, OLD.carte_grise_type_mime, OLD.carte_grise_taille,
           OLD.carte_grise_empreinte, OLD.carte_grise_chemin, OLD.carte_grise_chemin_affichage, OLD.carte_grise_empreinte_affichage, OLD.carte_grise_recue_le)) THEN
    RAISE EXCEPTION 'vehicules_personnels : un véhicule garde son compte, sa carte grise une fois jointe, et ne change plus une fois remplacé';
  END IF;
  IF (NEW.type, NEW.puissance_fiscale, NEW.electrique, NEW.immatriculation) IS DISTINCT FROM (OLD.type, OLD.puissance_fiscale, OLD.electrique, OLD.immatriculation)
     AND EXISTS (SELECT 1 FROM public.trajets t WHERE t.societe_id = OLD.societe_id AND t.vehicule_id = OLD.id AND t.valide_le IS NOT NULL) THEN
    RAISE EXCEPTION 'vehicules_personnels : un véhicule qui porte un trajet validé ne change plus ; un nouveau le remplace';
  END IF;
  RETURN NEW;
END $$;
CREATE OR REPLACE FUNCTION public.garde_kilometres_hors_piliqi() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF TG_OP = 'UPDATE' THEN
    RAISE EXCEPTION 'kilometres_hors_piliqi : les kilomètres déjà indemnisés hors de PILIQI sont figés une fois saisis';
  END IF;
  IF NOT EXISTS (SELECT 1 FROM public.vehicules_personnels v WHERE v.societe_id = NEW.societe_id AND v.user_id = NEW.user_id
                   AND v.immatriculation_cle = public.forme_compacte(NEW.immatriculation)) THEN
    RAISE EXCEPTION 'kilometres_hors_piliqi : les kilomètres se saisissent pour un véhicule du compte';
  END IF;
  RETURN NEW;
END $$;
-- Trajet : véhicule actif du compte, kilomètres hors de PILIQI de l'année saisis avant, charge d'un trajet
-- non validée déposée par le compte ; calcul posé une fois, sous le verrou de la ligne des kilomètres de
-- l'année, au cumul des trajets validés non extournés ; validé, il ne change plus, sauf son extourne, une fois
CREATE OR REPLACE FUNCTION public.garde_trajets() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
DECLARE
  v record; hors integer; deja bigint;
BEGIN
  IF TG_OP = 'INSERT' OR NEW.vehicule_id IS DISTINCT FROM OLD.vehicule_id THEN
    SELECT ve.immatriculation_cle, ve.remplace_le INTO v FROM public.vehicules_personnels ve
     WHERE ve.societe_id = NEW.societe_id AND ve.id = NEW.vehicule_id AND ve.user_id = NEW.user_id;
    -- un véhicule actif du compte ; pour le trajet nouveau de « Corriger », aussi celui du trajet corrigé, même remplacé depuis
    IF NOT FOUND OR (v.remplace_le IS NOT NULL AND NOT EXISTS (
         SELECT 1 FROM public.charges c JOIN public.trajets o ON o.societe_id = c.societe_id AND o.charge_id = c.charge_d_origine_id
          WHERE c.societe_id = NEW.societe_id AND c.id = NEW.charge_id AND o.vehicule_id = NEW.vehicule_id)) THEN
      RAISE EXCEPTION 'trajets : un trajet se fait avec un véhicule actif du compte, ou celui du trajet qu''il corrige';
    END IF;
    NEW.immatriculation_cle := v.immatriculation_cle;
  END IF;
  IF TG_OP = 'INSERT' THEN
    IF num_nonnulls(NEW.valide_le, NEW.bareme_annee, NEW.bareme, NEW.electrique, NEW.kilometres_avant, NEW.montant_avant,
                    NEW.montant_apres, NEW.montant, NEW.extourne_le) > 0 THEN
      RAISE EXCEPTION 'trajets : le montant se calcule à la validation, jamais avant';
    END IF;
    -- sa charge, non validée : la note de frais déposée par le compte du trajet, ou la charge nouvelle de « Corriger »
    -- (écrite par qui corrige), dont le trajet corrigé, déjà extourné, est du même compte
    IF NOT EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = NEW.societe_id AND c.id = NEW.charge_id AND c.origine = 'trajet'
                     AND c.nature = 'charge' AND c.etat <> 'validee'
                     AND ((c.charge_d_origine_id IS NULL AND c.note_de_frais AND c.deposee_par_id = NEW.user_id)
                       OR EXISTS (SELECT 1 FROM public.trajets o WHERE o.societe_id = c.societe_id AND o.charge_id = c.charge_d_origine_id
                                    AND o.user_id = NEW.user_id AND o.extourne_le IS NOT NULL))) THEN
      RAISE EXCEPTION 'trajets : un trajet a sa charge d''indemnités kilométriques non validée : sa note de frais, ou la charge nouvelle du trajet qu''il corrige';
    END IF;
  ELSE
    IF (NEW.id, NEW.uuid, NEW.societe_id, NEW.user_id, NEW.charge_id, NEW.created_at) IS DISTINCT FROM (OLD.id, OLD.uuid, OLD.societe_id, OLD.user_id, OLD.charge_id, OLD.created_at)
       OR (OLD.valide_le IS NOT NULL AND (NEW.vehicule_id, NEW.date_trajet, NEW.depart, NEW.arrivee, NEW.motif, NEW.aller_retour, NEW.kilometres,
             NEW.immatriculation_cle, NEW.valide_le, NEW.bareme_annee, NEW.bareme, NEW.electrique, NEW.kilometres_avant, NEW.montant_avant,
             NEW.montant_apres, NEW.montant) IS DISTINCT FROM (OLD.vehicule_id, OLD.date_trajet, OLD.depart, OLD.arrivee, OLD.motif, OLD.aller_retour,
             OLD.kilometres, OLD.immatriculation_cle, OLD.valide_le, OLD.bareme_annee, OLD.bareme, OLD.electrique, OLD.kilometres_avant,
             OLD.montant_avant, OLD.montant_apres, OLD.montant))
       OR (OLD.extourne_le IS NOT NULL AND NEW.extourne_le IS DISTINCT FROM OLD.extourne_le) THEN
      RAISE EXCEPTION 'trajets : un trajet validé ne change plus ; « Corriger » l''extourne une fois et en crée un nouveau';
    END IF;
    IF OLD.extourne_le IS NULL AND NEW.extourne_le IS NOT NULL
       AND NOT EXISTS (SELECT 1 FROM public.charges c WHERE c.societe_id = NEW.societe_id AND c.charge_d_origine_id = NEW.charge_id AND c.nature = 'extourne') THEN
      RAISE EXCEPTION 'trajets : un trajet s''extourne avec sa charge';
    END IF;
    IF OLD.valide_le IS NULL AND NEW.valide_le IS NOT NULL THEN
      IF NOT EXISTS (SELECT 1 FROM public.vehicules_personnels ve WHERE ve.societe_id = NEW.societe_id AND ve.id = NEW.vehicule_id
                       AND ve.carte_grise_chemin IS NOT NULL AND ve.electrique = NEW.electrique) THEN
        RAISE EXCEPTION 'trajets : un trajet se valide avec la carte grise de son véhicule';
      END IF;
      -- verrou de la ligne des kilomètres de l'année (déjà pris par l'action, dans le même ordre pour tous), puis le cumul
      SELECT k.kilometres INTO hors FROM public.kilometres_hors_piliqi k
       WHERE k.societe_id = NEW.societe_id AND k.user_id = NEW.user_id AND k.immatriculation_cle = NEW.immatriculation_cle
         AND k.annee = EXTRACT(YEAR FROM NEW.date_trajet)::smallint
       FOR NO KEY UPDATE;
      IF NOT FOUND THEN
        RAISE EXCEPTION 'trajets : les kilomètres déjà indemnisés cette année hors de PILIQI se saisissent avant le premier trajet de l''année';
      END IF;
      SELECT coalesce(sum(t.kilometres), 0) INTO deja FROM public.trajets t
       WHERE t.societe_id = NEW.societe_id AND t.user_id = NEW.user_id AND t.immatriculation_cle = NEW.immatriculation_cle
         AND t.annee = EXTRACT(YEAR FROM NEW.date_trajet)::smallint AND t.valide_le IS NOT NULL AND t.extourne_le IS NULL AND t.id <> NEW.id;
      IF NEW.kilometres_avant <> hors + deja THEN
        RAISE EXCEPTION 'trajets : le cumul d''avant est celui de l''année du compte pour cette immatriculation, trajets extournés exclus';
      END IF;
    END IF;
  END IF;
  -- les kilomètres hors de PILIQI de l'année se saisissent avant le premier trajet de l'année
  IF NOT EXISTS (SELECT 1 FROM public.kilometres_hors_piliqi k WHERE k.societe_id = NEW.societe_id AND k.user_id = NEW.user_id
                   AND k.immatriculation_cle = NEW.immatriculation_cle AND k.annee = EXTRACT(YEAR FROM NEW.date_trajet)::smallint) THEN
    RAISE EXCEPTION 'trajets : les kilomètres déjà indemnisés cette année hors de PILIQI se saisissent avant le premier trajet de l''année';
  END IF;
  RETURN NEW;
END $$;
CREATE OR REPLACE FUNCTION public.garde_trajets_effaces() RETURNS trigger
  LANGUAGE plpgsql SET search_path = pg_catalog, public, pg_temp AS $$
BEGIN
  IF current_user <> 'piliqi_migrations' OR OLD.valide_le IS NOT NULL THEN
    RAISE EXCEPTION 'trajets_effaces : un trajet ne s''efface qu''avec sa charge non validée, par la fonction de la base';
  END IF;
  RETURN OLD;
END $$;
REVOKE EXECUTE ON FUNCTION public.garde_vehicules_personnels(), public.garde_kilometres_hors_piliqi(), public.garde_trajets(), public.garde_trajets_effaces() FROM PUBLIC;
CREATE TRIGGER vehicules_personnels_garde BEFORE INSERT OR UPDATE ON vehicules_personnels FOR EACH ROW EXECUTE FUNCTION public.garde_vehicules_personnels();
CREATE TRIGGER kilometres_hors_piliqi_garde BEFORE INSERT OR UPDATE ON kilometres_hors_piliqi FOR EACH ROW EXECUTE FUNCTION public.garde_kilometres_hors_piliqi();
CREATE TRIGGER trajets_garde BEFORE INSERT OR UPDATE ON trajets FOR EACH ROW EXECUTE FUNCTION public.garde_trajets();
CREATE TRIGGER trajets_effaces BEFORE DELETE ON trajets FOR EACH ROW EXECUTE FUNCTION public.garde_trajets_effaces();
-- à la validation de la transaction, la charge du trajet est relue (charges_verifier_coherence)
CREATE CONSTRAINT TRIGGER trajets_charge_coherente AFTER INSERT OR UPDATE ON trajets DEFERRABLE INITIALLY DEFERRED
  FOR EACH ROW EXECUTE FUNCTION public.garde_charges_coherente_par_la_charge();
