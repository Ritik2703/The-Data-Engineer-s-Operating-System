-- Warehouse DDL for the Netflix-style pipeline (Snowflake/Redshift-compatible)

CREATE TABLE IF NOT EXISTS dim_user (
    user_id       VARCHAR(20) PRIMARY KEY,
    signup_date   DATE,
    plan_tier     VARCHAR(20),
    country       VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS dim_content (
    content_id            VARCHAR(20) PRIMARY KEY,
    title                 VARCHAR(200),
    genre                 VARCHAR(50),
    release_year          INT,
    content_length_seconds INT
);

CREATE TABLE IF NOT EXISTS fct_viewing_daily (
    event_date          DATE,
    user_id              VARCHAR(20),
    content_id           VARCHAR(20),
    genre                VARCHAR(50),
    watch_seconds         BIGINT,
    avg_completion_rate   DECIMAL(5,4),
    session_count         INT,
    PRIMARY KEY (event_date, user_id, content_id)
)
DISTKEY(user_id)      -- Redshift: colocate a user's rows on one node for fast per-user aggregation
SORTKEY(event_date);  -- enables range-restricted scans (partition-pruning equivalent)

CREATE TABLE IF NOT EXISTS content_popularity (
    event_date           DATE,
    content_id            VARCHAR(20),
    total_watch_seconds    BIGINT,
    total_views            BIGINT
);

CREATE TABLE IF NOT EXISTS genre_affinity (
    user_id               VARCHAR(20),
    genre                  VARCHAR(50),
    genre_watch_seconds     BIGINT,
    rank                    INT
);

-- ---
-- (c) Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703
-- Radha Vallabh Shree Harivansh - "Arise, awake, and stop not till the goal is reached." - Swami Vivekananda
