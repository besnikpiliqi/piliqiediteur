-- T21 tables techniques de Laravel : sans contexte ni sécurité des lignes, lecture, ajout, modification et suppression
-- telles que Laravel les écrit (file, tâches en échec, lots, cache, verrous, sessions), jamais TRUNCATE
SELECT essai.poser('', '', '', '', '');
INSERT INTO jobs (queue, payload, attempts, reserved_at, available_at, created_at)
  VALUES ('default', '{"uuid":"0b8f4a2e-6c1d-4e5f-9a7b-1c2d3e4f5a6b"}', 0, NULL, 1798761600, 1798761600) RETURNING id AS job_id \gset
SELECT essai.verifie(essai.compte($$SELECT 1 FROM jobs WHERE queue = 'default' AND reserved_at IS NULL AND available_at <= 1798761600 ORDER BY id LIMIT 1$$) = 1,
  'T21 jobs : ajout et lecture du travailleur de la file, sans contexte');
SELECT essai.verifie(essai.touchees(format('UPDATE jobs SET reserved_at = 1798761660, attempts = attempts + 1 WHERE id = %s', :job_id)) = 1,
  'T21 jobs : réservation de la tâche (modification)');
SELECT essai.refus($$INSERT INTO jobs (id, queue, payload, attempts, available_at, created_at) VALUES (99, 'default', '{}', 0, 0, 0)$$, '428C9',
  'T21 jobs : identité GENERATED ALWAYS, aucun id écrit par PILIQI');
SELECT essai.refus($$INSERT INTO jobs (queue, payload, attempts, available_at, created_at) VALUES ('', '{}', 0, 0, 0)$$, '23514',
  'T21 jobs : file vide refusée (jobs_queue_longueur)');
SELECT essai.verifie(essai.touchees(format('DELETE FROM jobs WHERE id = %s', :job_id)) = 1, 'T21 jobs : tâche faite supprimée');
INSERT INTO failed_jobs (uuid, connection, queue, payload, exception, failed_at)
  VALUES ('0b8f4a2e-6c1d-4e5f-9a7b-1c2d3e4f5a6b', 'database', 'default', '{"uuid":"0b8f4a2e-6c1d-4e5f-9a7b-1c2d3e4f5a6b"}',
          'RuntimeException' || chr(10) || '#0 /app/Jobs/Essai.php(12)', '2027-01-01 00:00:00');
SELECT essai.verifie(essai.compte($$SELECT 1 FROM failed_jobs WHERE uuid = '0b8f4a2e-6c1d-4e5f-9a7b-1c2d3e4f5a6b' AND failed_at = '2027-01-01 00:00:00+00'$$) = 1,
  'T21 failed_jobs : ajout de Laravel, uuid donné en texte, instant lu en UTC');
SELECT essai.refus($$INSERT INTO failed_jobs (uuid, connection, queue, payload, exception, failed_at)
  VALUES ('0b8f4a2e-6c1d-4e5f-9a7b-1c2d3e4f5a6b', 'database', 'default', '{}', 'RuntimeException', now())$$, '23505',
  'T21 failed_jobs : même uuid refusé (failed_jobs_uuid_unique)');
SELECT essai.refus($$INSERT INTO failed_jobs (uuid, connection, queue, payload, exception)
  VALUES ('1c9f5b3f-7d2e-4f60-8b8c-2d3e4f5a6b7c', 'database', 'default', '{}', 'RuntimeException')$$, '23502',
  'T21 failed_jobs : sans failed_at refusé, aucune heure par défaut en base');
SELECT essai.refus($$INSERT INTO failed_jobs (uuid, connection, queue, payload, exception, failed_at)
  VALUES ('pas-un-uuid', 'database', 'default', '{}', 'RuntimeException', now())$$, '22P02', 'T21 failed_jobs : uuid mal formé refusé');
SELECT essai.verifie(essai.touchees($$DELETE FROM failed_jobs WHERE failed_at < '2027-01-31 00:00:01+00'$$) = 1,
  'T21 failed_jobs : effacement 30 jours après l''échec (tâche planifiée)');
INSERT INTO job_batches (id, name, total_jobs, pending_jobs, failed_jobs, failed_job_ids, options, created_at)
  VALUES ('9a1b2c3d-0000-4000-8000-000000000001', '', 2, 2, 0, '[]', 'YTowOnt9', 1798761600);
SELECT essai.verifie(essai.touchees($$UPDATE job_batches SET pending_jobs = pending_jobs - 1 WHERE id = '9a1b2c3d-0000-4000-8000-000000000001'$$) = 1,
  'T21 job_batches : lot sans nom accepté, compteur décrémenté');
SELECT essai.refus($$UPDATE job_batches SET pending_jobs = -1 WHERE id = '9a1b2c3d-0000-4000-8000-000000000001'$$, '23514',
  'T21 job_batches : compteur négatif refusé (job_batches_compteurs_borne)');
SELECT essai.verifie(essai.touchees($$DELETE FROM job_batches WHERE finished_at IS NULL AND created_at <= 1798761600$$) = 1,
  'T21 job_batches : lot effacé par la tâche planifiée');
INSERT INTO cache (key, value, expiration) VALUES ('piliqi-cache-essai', 'czoyOiJvayI7', 2147483648)
  ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value, expiration = EXCLUDED.expiration;
INSERT INTO cache (key, value, expiration) VALUES ('piliqi-cache-essai', 'czozOiJvdWkiOw==', 2147483700)
  ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value, expiration = EXCLUDED.expiration;
SELECT essai.verifie(essai.compte($$SELECT 1 FROM cache WHERE key = 'piliqi-cache-essai' AND expiration = 2147483700$$) = 1,
  'T21 cache : écriture de Laravel (ON CONFLICT … DO UPDATE), échéance au-delà de 2038');
INSERT INTO cache_locks (key, owner, expiration) VALUES ('piliqi-cache-verrou', 'Aq3xZ9pLm2Qw7Rt1', 1798761610);
SELECT essai.refus($$INSERT INTO cache_locks (key, owner, expiration) VALUES ('piliqi-cache-verrou', 'Bz8yX1oKn3Pv6Su2', 1798761620)$$, '23505',
  'T21 cache_locks : verrou déjà pris refusé (cache_locks_pkey)');
SELECT essai.verifie(essai.touchees($$DELETE FROM cache_locks WHERE key = 'piliqi-cache-verrou' AND owner = 'Aq3xZ9pLm2Qw7Rt1'$$) = 1,
  'T21 cache_locks : verrou rendu par son détenteur');
SELECT essai.verifie(essai.touchees($$DELETE FROM cache WHERE expiration <= 2147483700$$) = 1, 'T21 cache : lignes échues effacées');
INSERT INTO sessions (id, user_id, ip_address, user_agent, payload, last_activity)
  VALUES (repeat('a', 40), NULL, '203.0.113.7', '', 'YTowOnt9', 1798761600);
SELECT essai.verifie(essai.touchees($$UPDATE sessions SET user_id = 2, last_activity = 1798761700 WHERE id = repeat('a', 40)$$) = 1,
  'T21 sessions : session sans compte puis connectée, navigateur sans en-tête User-Agent accepté');
SELECT essai.refus($$INSERT INTO sessions (id, user_id, ip_address, user_agent, payload, last_activity)
  VALUES (repeat('b', 40), NULL, '203.0.113.7', repeat('x', 501), 'YTowOnt9', 1798761600)$$, '23514',
  'T21 sessions : navigateur au-delà de 500 caractères refusé (sessions_user_agent_longueur)');
SELECT essai.verifie(essai.touchees($$DELETE FROM sessions WHERE last_activity <= 1798761700$$) = 1, 'T21 sessions : sessions échues effacées par Laravel');
SELECT essai.refus($$TRUNCATE failed_jobs$$, '42501', 'T21 failed_jobs : TRUNCATE refusé');
SELECT essai.refus($$TRUNCATE cache$$, '42501', 'T21 cache : TRUNCATE refusé (cache:clear passe par DELETE)');
SELECT essai.verifie(essai.compte('SELECT 1 FROM jobs') + essai.compte('SELECT 1 FROM failed_jobs') + essai.compte('SELECT 1 FROM job_batches')
  + essai.compte('SELECT 1 FROM cache') + essai.compte('SELECT 1 FROM cache_locks') + essai.compte('SELECT 1 FROM sessions') = 0,
  'T21 tables techniques vidées par leurs suppressions');
