TRUNCATE TABLE clean_pokemon;

INSERT INTO clean_pokemon (
    pokemon_id,
    name,
    height,
    weight,
    base_experience,
    primary_type,
    secondary_type,
    hp,
    attack,
    defense,
    special_attack,
    special_defense,
    speed,
    total_stats,
    sprite_url,
    artwork_url,
    abilities,
    hidden_ability,
    genus,
    description
)
SELECT
    pokemon_id,
    INITCAP(TRIM(name)) AS name,
    height::NUMERIC / 10 AS height,
    weight::NUMERIC / 10 AS weight,
    base_experience,
    LOWER(TRIM(primary_type)) AS primary_type,
    NULLIF(LOWER(TRIM(secondary_type)), '') AS secondary_type,
    hp,
    attack,
    defense,
    special_attack,
    special_defense,
    speed,
    COALESCE(hp, 0)
        + COALESCE(attack, 0)
        + COALESCE(defense, 0)
        + COALESCE(special_attack, 0)
        + COALESCE(special_defense, 0)
        + COALESCE(speed, 0) AS total_stats,
    sprite_url,
    artwork_url,
    abilities,
    hidden_ability,
    genus,
    description
FROM raw_pokemon
WHERE pokemon_id IS NOT NULL
  AND name IS NOT NULL
  AND primary_type IS NOT NULL;
