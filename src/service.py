import random
import api

# Estado en memoria
team = []
last_encountered = None


def encounter_pokemon():
    global last_encountered
    max_id = api.get_max_pokemon_id()
    random_id = random.randint(1, max_id)
    last_encountered = api.fetch_pokemon(random_id)
    return last_encountered


def capture_pokemon():
    global last_encountered
    if last_encountered is None:
        return None, "no_encounter"
    if len(team) >= 6:
        return None, "team_full"
    if any(p["id"] == last_encountered["id"] for p in team):
        return None, "already_in_team"

    captured = last_encountered
    team.append(captured)
    last_encountered = None
    return captured, "ok"


def get_team():
    return team


def find_in_team(identifier):
    if not team:
        return None, "empty_team"
    for pokemon in team:
        if str(pokemon["id"]) == str(identifier) or pokemon["name"] == str(identifier).lower():
            return pokemon, "ok"
    return None, "not_found"


def release_pokemon(identifier):
    if not team:
        return None, "empty_team"
    for i, pokemon in enumerate(team):
        if str(pokemon["id"]) == str(identifier) or pokemon["name"] == str(identifier).lower():
            released = team.pop(i)
            return released, "ok"
    return None, "not_found"