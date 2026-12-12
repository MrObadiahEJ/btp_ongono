-- Schéma de la base Cameroun BTP Ongono (SQLite)
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    name          TEXT NOT NULL,
    email         TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role          TEXT NOT NULL DEFAULT 'gestionnaire'
                  CHECK (role IN ('admin', 'gestionnaire')),
    active        INTEGER NOT NULL DEFAULT 1,
    created_at    TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    last_login    TEXT
);

CREATE TABLE IF NOT EXISTS services (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    slug              TEXT NOT NULL UNIQUE,
    title             TEXT NOT NULL,
    category          TEXT NOT NULL,
    short_description TEXT NOT NULL DEFAULT '',
    long_description  TEXT NOT NULL DEFAULT '',
    features          TEXT NOT NULL DEFAULT '',
    image             TEXT NOT NULL DEFAULT '',
    published         INTEGER NOT NULL DEFAULT 1,
    sort_order        INTEGER NOT NULL DEFAULT 0,
    created_at        TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    updated_at        TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE TABLE IF NOT EXISTS projects (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    slug        TEXT NOT NULL UNIQUE,
    title       TEXT NOT NULL,
    category    TEXT NOT NULL,
    location    TEXT NOT NULL DEFAULT '',
    period      TEXT NOT NULL DEFAULT '',
    status      TEXT NOT NULL DEFAULT 'termine'
                CHECK (status IN ('termine', 'en_cours')),
    description TEXT NOT NULL DEFAULT '',
    image       TEXT NOT NULL DEFAULT '',
    is_demo     INTEGER NOT NULL DEFAULT 0,
    published   INTEGER NOT NULL DEFAULT 1,
    created_at  TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    updated_at  TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE TABLE IF NOT EXISTS quote_requests (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    reference        TEXT NOT NULL UNIQUE,
    full_name        TEXT NOT NULL,
    phone            TEXT NOT NULL,
    email            TEXT NOT NULL DEFAULT '',
    city             TEXT NOT NULL DEFAULT '',
    project_location TEXT NOT NULL DEFAULT '',
    service          TEXT NOT NULL DEFAULT '',
    description      TEXT NOT NULL DEFAULT '',
    budget           TEXT NOT NULL DEFAULT '',
    desired_start    TEXT NOT NULL DEFAULT '',
    extra            TEXT NOT NULL DEFAULT '',
    status           TEXT NOT NULL DEFAULT 'nouveau'
                     CHECK (status IN ('nouveau', 'en_cours', 'traite', 'clos')),
    internal_note    TEXT NOT NULL DEFAULT '',
    created_at       TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    updated_at       TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE TABLE IF NOT EXISTS visit_requests (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    reference      TEXT NOT NULL UNIQUE,
    full_name      TEXT NOT NULL,
    phone          TEXT NOT NULL,
    email          TEXT NOT NULL DEFAULT '',
    site_address   TEXT NOT NULL DEFAULT '',
    preferred_date TEXT NOT NULL DEFAULT '',
    time_slot      TEXT NOT NULL DEFAULT '',
    purpose        TEXT NOT NULL DEFAULT '',
    status         TEXT NOT NULL DEFAULT 'en_attente'
                   CHECK (status IN ('en_attente', 'confirmee', 'refusee', 'a_reprogrammer')),
    internal_note  TEXT NOT NULL DEFAULT '',
    created_at     TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    updated_at     TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE TABLE IF NOT EXISTS settings (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS activity_log (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id    INTEGER REFERENCES users(id) ON DELETE SET NULL,
    action     TEXT NOT NULL,
    entity     TEXT NOT NULL DEFAULT '',
    entity_id  TEXT NOT NULL DEFAULT '',
    detail     TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE INDEX IF NOT EXISTS idx_services_published ON services(published, sort_order);
CREATE INDEX IF NOT EXISTS idx_projects_published ON projects(published, id DESC);
CREATE INDEX IF NOT EXISTS idx_quotes_status ON quote_requests(status, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_visits_status ON visit_requests(status, created_at DESC);
