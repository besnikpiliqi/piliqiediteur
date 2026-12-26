-- Technique : tables du cadre Laravel (tables-de-la-base.md:32), sans société ni sécurité au niveau des lignes
CREATE TABLE jobs (
  id bigint GENERATED ALWAYS AS IDENTITY,
  queue text NOT NULL,
  payload text NOT NULL,
  attempts smallint NOT NULL,
  reserved_at bigint NULL,
  available_at bigint NOT NULL,
  created_at bigint NOT NULL,
  CONSTRAINT jobs_pkey PRIMARY KEY (id),
  CONSTRAINT jobs_queue_longueur CHECK (char_length(queue) BETWEEN 1 AND 255),
  CONSTRAINT jobs_attempts_borne CHECK (attempts >= 0),
  CONSTRAINT jobs_instants_borne CHECK (reserved_at >= 0 AND available_at >= 0 AND created_at >= 0)
);
CREATE INDEX jobs_queue_id_idx ON jobs (queue, id);
CREATE TABLE failed_jobs (
  id bigint GENERATED ALWAYS AS IDENTITY,
  uuid uuid NOT NULL DEFAULT uuidv7(),
  connection text NOT NULL,
  queue text NOT NULL,
  payload text NOT NULL,
  exception text NOT NULL,
  failed_at timestamptz(0) NOT NULL,
  CONSTRAINT failed_jobs_pkey PRIMARY KEY (id),
  CONSTRAINT failed_jobs_uuid_unique UNIQUE (uuid),
  CONSTRAINT failed_jobs_connection_longueur CHECK (char_length(connection) BETWEEN 1 AND 255),
  CONSTRAINT failed_jobs_queue_longueur CHECK (char_length(queue) BETWEEN 1 AND 255)
);
CREATE INDEX failed_jobs_failed_at_idx ON failed_jobs (failed_at);
CREATE TABLE job_batches (
  id text NOT NULL,
  name text NOT NULL,
  total_jobs integer NOT NULL,
  pending_jobs integer NOT NULL,
  failed_jobs integer NOT NULL,
  failed_job_ids text NOT NULL,
  options text NOT NULL,
  cancelled_at bigint NULL,
  created_at bigint NOT NULL,
  finished_at bigint NULL,
  CONSTRAINT job_batches_pkey PRIMARY KEY (id),
  CONSTRAINT job_batches_id_longueur CHECK (char_length(id) BETWEEN 1 AND 255),
  CONSTRAINT job_batches_name_longueur CHECK (char_length(name) <= 255),
  CONSTRAINT job_batches_compteurs_borne CHECK (total_jobs >= 0 AND pending_jobs >= 0 AND failed_jobs >= 0),
  CONSTRAINT job_batches_instants_borne CHECK (cancelled_at >= 0 AND created_at >= 0 AND finished_at >= 0)
);
CREATE INDEX job_batches_finished_at_idx ON job_batches (finished_at);
CREATE INDEX job_batches_created_at_idx ON job_batches (created_at);
CREATE TABLE cache (
  key text NOT NULL,
  value text NOT NULL,
  expiration bigint NOT NULL,
  CONSTRAINT cache_pkey PRIMARY KEY (key),
  CONSTRAINT cache_key_longueur CHECK (char_length(key) BETWEEN 1 AND 255),
  CONSTRAINT cache_expiration_borne CHECK (expiration >= 0)
);
CREATE INDEX cache_expiration_idx ON cache (expiration);
CREATE TABLE cache_locks (
  key text NOT NULL,
  owner text NOT NULL,
  expiration bigint NOT NULL,
  CONSTRAINT cache_locks_pkey PRIMARY KEY (key),
  CONSTRAINT cache_locks_key_longueur CHECK (char_length(key) BETWEEN 1 AND 255),
  CONSTRAINT cache_locks_owner_longueur CHECK (char_length(owner) BETWEEN 1 AND 255),
  CONSTRAINT cache_locks_expiration_borne CHECK (expiration >= 0)
);
CREATE INDEX cache_locks_expiration_idx ON cache_locks (expiration);
CREATE TABLE sessions (
  id text NOT NULL,
  user_id bigint NULL,
  ip_address text NULL,
  user_agent text NULL,
  payload text NOT NULL,
  last_activity bigint NOT NULL,
  CONSTRAINT sessions_pkey PRIMARY KEY (id),
  CONSTRAINT sessions_id_longueur CHECK (char_length(id) BETWEEN 1 AND 255),
  CONSTRAINT sessions_ip_address_longueur CHECK (char_length(ip_address) BETWEEN 1 AND 45),
  CONSTRAINT sessions_user_agent_longueur CHECK (char_length(user_agent) <= 500),
  CONSTRAINT sessions_last_activity_borne CHECK (last_activity >= 0)
);
CREATE INDEX sessions_user_id_idx ON sessions (user_id);
CREATE INDEX sessions_last_activity_idx ON sessions (last_activity);
REVOKE ALL ON jobs, failed_jobs, job_batches, cache, cache_locks, sessions FROM PUBLIC;
GRANT SELECT, INSERT, UPDATE, DELETE ON jobs, failed_jobs, job_batches, cache, cache_locks, sessions TO piliqi_app;
