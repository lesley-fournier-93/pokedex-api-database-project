import requests

POKEAPI_BASE_URL = "https://pokeapi.co/api/v2"


def fetch_json(url: str) -> dict:
    response = requests.get(url, timeout=25)
    response.raise_for_status()
    return response.json()


def fetch_pokemon_from_api(pokemon_id: int) -> dict:
    return fetch_json(f"{POKEAPI_BASE_URL}/pokemon/{pokemon_id}")


def fetch_species_from_api(pokemon_id: int) -> dict:
    return fetch_json(f"{POKEAPI_BASE_URL}/pokemon-species/{pokemon_id}")


def get_english_flavor_text(species_payload: dict) -> str | None:
    for entry in species_payload.get("flavor_text_entries", []):
        if entry.get("language", {}).get("name") == "en":
            text = entry.get("flavor_text", "")
            return " ".join(text.replace("\n", " ").replace("\f", " ").split())
    return None


def get_english_genus(species_payload: dict) -> str | None:
    for item in species_payload.get("genera", []):
        if item.get("language", {}).get("name") == "en":
            return item.get("genus")
    return None


def parse_pokemon_payload(payload: dict, species_payload: dict | None = None) -> dict:
    stats = {item["stat"]["name"]: item["base_stat"] for item in payload.get("stats", [])}
    types = [item["type"]["name"] for item in payload.get("types", [])]

    abilities = []
    hidden_ability = None

    for item in payload.get("abilities", []):
        ability_name = item.get("ability", {}).get("name")
        if not ability_name:
            continue

        formatted = ability_name.replace("-", " ").title()

        if item.get("is_hidden"):
            hidden_ability = formatted
        else:
            abilities.append(formatted)

    official_artwork = (
        payload.get("sprites", {})
        .get("other", {})
        .get("official-artwork", {})
        .get("front_default")
    )

    return {
        "pokemon_id": payload.get("id"),
        "name": payload.get("name"),
        "height": payload.get("height"),
        "weight": payload.get("weight"),
        "base_experience": payload.get("base_experience"),
        "primary_type": types[0] if len(types) > 0 else None,
        "secondary_type": types[1] if len(types) > 1 else None,
        "hp": stats.get("hp"),
        "attack": stats.get("attack"),
        "defense": stats.get("defense"),
        "special_attack": stats.get("special-attack"),
        "special_defense": stats.get("special-defense"),
        "speed": stats.get("speed"),
        "sprite_url": payload.get("sprites", {}).get("front_default"),
        "artwork_url": official_artwork or payload.get("sprites", {}).get("front_default"),
        "abilities": ", ".join(abilities),
        "hidden_ability": hidden_ability,
        "genus": get_english_genus(species_payload or {}) if species_payload else None,
        "description": get_english_flavor_text(species_payload or {}) if species_payload else None,
    }
