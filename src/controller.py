from flask import Flask
from flask import jsonify
import service

app = Flask(__name__)

@app.route("/pokemon/encounter", methods=["GET"])
def encounter():
    try:
        pokemon = service.encounter_pokemon()
        return jsonify({"status": "success", "data": pokemon}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 502

@app.route("/pokemon/capture", methods=["POST"])
def capture():
    captured, status = service.capture_pokemon()

    if status == "no_encounter":
        return jsonify({"status": "error", "message": "No hay ningún Pokémon disponible para capturar. Usa /encounter primero."}), 400
    if status == "team_full":
        return jsonify({"status": "error", "message": "Tu equipo está completo. Libera un Pokémon antes de capturar otro."}), 400
    if status == "already_in_team":
        return jsonify({"status": "error", "message": "Este Pokémon ya forma parte de tu equipo."}), 400

    return jsonify({
        "status": "success",
        "data": {
            "captured": captured,
            "team": service.get_team()
        }
    }), 201

@app.route("/pokemon/team", methods=["GET"])
def get_team():
    return jsonify({"status": "success", "data": service.get_team()}), 200

@app.route("/pokemon/team/<identifier>", methods=["GET"])
def get_team_member(identifier):
    pokemon, status = service.find_in_team(identifier)

    if status == "empty_team":
        return jsonify({"status": "error", "message": "Tu equipo está vacío."}), 400
    if status == "not_found":
        return jsonify({"status": "error", "message": f"El Pokémon '{identifier}' no se encuentra en tu equipo."}), 404

    return jsonify({"status": "success", "data": pokemon}), 200

@app.route("/pokemon/team/<identifier>", methods=["DELETE"])
def release_pokemon(identifier):
    released, status = service.release_pokemon(identifier)

    if status == "empty_team":
        return jsonify({"status": "error", "message": "Tu equipo está vacío, no hay Pokémon para liberar."}), 400
    if status == "not_found":
        return jsonify({"status": "error", "message": f"El Pokémon '{identifier}' no se encuentra en tu equipo."}), 404

    return jsonify({
        "status": "success",
        "data": {
            "released": released,
            "team": service.get_team()
        }
    }), 200

if __name__ == "__main__":
    app.run(debug=True)
