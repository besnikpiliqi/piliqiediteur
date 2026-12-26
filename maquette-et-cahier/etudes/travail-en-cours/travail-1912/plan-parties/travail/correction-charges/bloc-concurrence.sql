-- ---------------------------------------------------------------------
-- Concurrence (deux sessions, la seconde par dblink) : le verrou du lien et la fin du lien, dans les
-- deux ordres ; le verrou de la ligne des kilomètres de l'année entre deux validations
-- ---------------------------------------------------------------------
SELECT dblink_connect('c2', format('host=%s port=%s dbname=essai_charges user=postgres', current_setting('unix_socket_directories'), current_setting('port')));
SELECT dblink_exec('c2', 'SET lock_timeout = ''300ms''');
-- P1 : un geste du cabinet tient le verrou du lien 6 ; la fin du lien attend la fin du geste
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '3', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '', false), set_config('piliqi.etablissements_ecriture', '', false) \gset
BEGIN;
SELECT etablissements FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l6')::uuid, 4, 'charges', NULL, 'saisir');
RESET ROLE;
DO $$ DECLARE refus text; BEGIN
  BEGIN
    PERFORM dblink_exec('c2', 'UPDATE liens_cabinet SET etat = ''termine'' WHERE id = 6');
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC P1 : la fin du lien passe pendant un geste qui tient son verrou'; END IF;
  RAISE NOTICE 'OK P1 : la fin du lien attend le geste qui tient le verrou : %', refus;
END $$;
COMMIT;
-- P2 : la fin du lien 6 est en cours ; le geste attend le verrou, puis voit la fin validée et refuse
BEGIN;
UPDATE liens_cabinet SET etat = 'termine' WHERE id = 6;
SELECT dblink_exec('c2', 'SET lock_timeout = 0');
SELECT dblink_exec('c2', 'SET ROLE piliqi_app');
SELECT * FROM dblink('c2', 'SELECT set_config(''piliqi.societe_id'', ''3'', false)') AS t(x text);
SELECT dblink_send_query('c2', format('SELECT etablissements FROM public.verrouiller_lien_du_cabinet(%L::uuid, 4, %L, NULL, %L)',
  current_setting('essai.l6'), 'charges', 'saisir'));
SELECT pg_sleep(0.5);
DO $$ BEGIN
  IF dblink_is_busy('c2') <> 1 THEN RAISE EXCEPTION 'ÉCHEC P2 : le geste n''attend pas la fin du lien en cours'; END IF;
END $$;
COMMIT;
DO $$ DECLARE refus text; r text; BEGIN
  BEGIN
    SELECT x INTO r FROM dblink_get_result('c2') AS t(x text);
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL OR refus NOT LIKE '%lien fini%' THEN
    RAISE EXCEPTION 'ÉCHEC P2 : après son attente, le geste n''a pas vu la fin du lien (%, %)', refus, r;
  END IF;
  RAISE NOTICE 'OK P2 : le geste attend la fin du lien en cours, la voit et refuse : %', refus;
END $$;
SELECT count(*) AS reste FROM dblink_get_result('c2') AS t(x text);
-- P3 : deux validations du même compte et de la même immatriculation : la seconde attend la ligne des kilomètres de l'année
SELECT dblink_exec('c2', 'RESET ROLE');
SELECT dblink_exec('c2', 'SET lock_timeout = ''300ms''');
SELECT dblink_exec('c2', 'SET ROLE piliqi_app');
SELECT * FROM dblink('c2', 'SELECT set_config(''piliqi.societe_id'', ''1'', false)') AS t(x text);
SET ROLE piliqi_app;
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '2', false),
       set_config('piliqi.etablissements_lisibles', '2', false), set_config('piliqi.etablissements_ecriture', '2', false) \gset
BEGIN;
SELECT kilometres FROM kilometres_hors_piliqi WHERE societe_id = 1 AND user_id = 2 AND immatriculation_cle = 'AB123CD' AND annee = 2027 FOR NO KEY UPDATE;
RESET ROLE;
DO $$ DECLARE refus text; BEGIN
  BEGIN
    PERFORM * FROM dblink('c2', 'SELECT 1 FROM kilometres_hors_piliqi WHERE societe_id = 1 AND user_id = 2 AND immatriculation_cle = ''AB123CD'' AND annee = 2027 FOR NO KEY UPDATE') AS t(x integer);
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC P3 : deux validations du même cumul en même temps'; END IF;
  RAISE NOTICE 'OK P3 : la seconde validation attend la ligne des kilomètres de l''année : %', refus;
END $$;
COMMIT;
SELECT dblink_disconnect('c2');
