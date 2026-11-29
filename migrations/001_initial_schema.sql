BEGIN;

CREATE TABLE IF NOT EXISTS user (
    id INTEGER PRIMARY KEY,
    email VARCHAR(180) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'user' CHECK (role IN ('user', 'admin')),
    created_at DATETIME NOT NULL
);

CREATE INDEX IF NOT EXISTS ix_user_email ON user(email);

CREATE TABLE IF NOT EXISTS medicine (
    id INTEGER PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    form_strength VARCHAR(120) NOT NULL,
    manufacturer VARCHAR(120) NOT NULL,
    common_use TEXT NOT NULL,
    dosage_note TEXT NOT NULL,
    side_effects TEXT NOT NULL,
    example_price VARCHAR(20) NOT NULL
);

CREATE INDEX IF NOT EXISTS ix_medicine_name ON medicine(name);
CREATE INDEX IF NOT EXISTS ix_medicine_manufacturer ON medicine(manufacturer);

CREATE TABLE IF NOT EXISTS search_history (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    query VARCHAR(200) NOT NULL,
    result_count INTEGER NOT NULL DEFAULT 0,
    searched_at DATETIME NOT NULL,
    CONSTRAINT fk_search_history_user FOREIGN KEY (user_id) REFERENCES user(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS ix_search_history_user_id ON search_history(user_id);
CREATE INDEX IF NOT EXISTS ix_search_history_searched_at ON search_history(searched_at);

COMMIT;
