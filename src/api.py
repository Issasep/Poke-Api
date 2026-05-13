import requests

POKEAPI_BASE = "https://pokeapi.co/api/v2/"


def get_max_pokemon_id():
    response = requests.get(f"{POKEAPI_BASE}pokemon?limit=1")
    response.raise_for_status()
    return response.json()["count"]


def fetch_pokemon(pokemon_id):
    response = requests.get(f"{POKEAPI_BASE}pokemon/{pokemon_id}")
    response.raise_for_status()
    data = response.json()
    return {
        "id": data["id"],
        "name": data["name"],
        "types": [t["type"]["name"] for t in data["types"]],
        "stats": {s["stat"]["name"]: s["base_stat"] for s in data["stats"]},
        "height": data["height"],
        "weight": data["weight"],
    }


