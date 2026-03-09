from flask import Flask, request, jsonify

app = Flask(__name__)

# Lista para almacenar usuarios en memoria
usuarios = []

# Ruta GET /info
@app.route("/info", methods=["GET"])
def info():
    return jsonify({
        "sistema": "API de gestión de usuarios",
        "version": "1.0",
        "descripcion": "Servidor Flask para manipulación de datos JSON"
    })


# Ruta POST /crear_usuario
@app.route("/crear_usuario", methods=["POST"])
def crear_usuario():
    data = request.json

    # Validación de datos
    if not data or "nombre" not in data or "correo" not in data:
        return jsonify({
            "error": "Debes enviar nombre y correo"
        }), 400

    usuario = {
        "nombre": data["nombre"],
        "correo": data["correo"]
    }

    usuarios.append(usuario)

    return jsonify({
        "mensaje": "Usuario creado correctamente",
        "usuario": usuario
    }), 201


# Ruta GET /usuarios
@app.route("/usuarios", methods=["GET"])
def obtener_usuarios():
    return jsonify({
        "total": len(usuarios),
        "usuarios": usuarios
    })


if __name__ == "__main__":
    app.run(debug=True)