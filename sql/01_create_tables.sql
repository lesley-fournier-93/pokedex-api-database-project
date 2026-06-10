DROP TABLE IF EXISTS data_quality_results;
DROP TABLE IF EXISTS import_logs;
DROP TABLE IF EXISTS clean_pokemon;
DROP TABLE IF EXISTS raw_pokemon;

CREATE TABLE raw_pokemon (
    pokemon_id INTEGER PRIMARY KEY,
    name TEXT,
    height INTEGER,
    weight INTEGER,
    base_experience INTEGER,
    primary_type TEXT,
    secondary_type TEXT,
    hp INTEGER,
    attack INTEGER,
    defense INTEGER,
    special_attack INTEGER,
    special_defense INTEGER,
    speed INTEGER,
    sprite_url TEXT,
    artwork_url TEXT,
    abilities TEXT,
    hidden_ability TEXT,
    genus TEXT,
    description TEXT,
    loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE clean_pokemon (
    pokemon_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    height NUMERIC,
    weight NUMERIC,
    base_experience INTEGER,
    primary_type TEXT NOT NULL,
    secondary_type TEXT,
    hp INTEGER,
    attack INTEGER,
    defense INTEGER,
    special_attack INTEGER,
    special_defense INTEGER,
    speed INTEGER,
    total_stats INTEGER,
    sprite_url TEXT,
    artwork_url TEXT,
    abilities TEXT,
    hidden_ability TEXT,
    genus TEXT,
    description TEXT,
    cleaned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE import_logs (
    import_id SERIAL PRIMARY KEY,
    source_name TEXT NOT NULL,
    start_id INTEGER DEFAULT 387,
    import_limit INTEGER DEFAULT 12,
    records_imported INTEGER DEFAULT 0,
    records_failed INTEGER DEFAULT 0,
    imported_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE data_quality_results (
    check_id SERIAL PRIMARY KEY,
    check_name TEXT NOT NULL,
    status TEXT NOT NULL,
    failed_rows INTEGER NOT NULL,
    checked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
