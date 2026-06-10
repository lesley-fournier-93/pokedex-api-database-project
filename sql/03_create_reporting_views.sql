CREATE OR REPLACE VIEW view_type_distribution AS
SELECT primary_type, COUNT(*) AS pokemon_count
FROM clean_pokemon
GROUP BY primary_type
ORDER BY pokemon_count DESC;

CREATE OR REPLACE VIEW view_top_attack AS
SELECT pokemon_id, name, primary_type, attack, artwork_url
FROM clean_pokemon
ORDER BY attack DESC
LIMIT 10;

CREATE OR REPLACE VIEW view_top_speed AS
SELECT pokemon_id, name, primary_type, speed, artwork_url
FROM clean_pokemon
ORDER BY speed DESC
LIMIT 10;

CREATE OR REPLACE VIEW view_average_stats_by_type AS
SELECT
    primary_type,
    ROUND(AVG(hp), 2) AS avg_hp,
    ROUND(AVG(attack), 2) AS avg_attack,
    ROUND(AVG(defense), 2) AS avg_defense,
    ROUND(AVG(special_attack), 2) AS avg_special_attack,
    ROUND(AVG(special_defense), 2) AS avg_special_defense,
    ROUND(AVG(speed), 2) AS avg_speed
FROM clean_pokemon
GROUP BY primary_type
ORDER BY primary_type;
