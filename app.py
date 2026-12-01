"""Configuración de Flask y JWT, y rutas de la API."""
import os
import re
from datetime import timedelta

from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_jwt_extended import JWTManager, create_access_token
from werkzeug.security import check_password_hash

import db
from auth import roles_requeridos

load_dotenv()

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(minutes=30)
jwt = JWTManager(app)

CORREO_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
CAMPOS = ("nombre", "apellido", "correo", "carrera_id")


# ------------------- Respuestas de error de JWT (JSON) -------------------
@jwt.unauthorized_loader
def sin_token(motivo):
    return jsonify({"error": "Token requerido", "detalle": motivo}), 401


@jwt.invalid_token_loader
def token_invalido(motivo):
    return jsonify({"error": "Token inválido", "detalle": motivo}), 401


@jwt.expired_token_loader
def token_expirado(jwt_header, jwt_data):
    return jsonify({"error": "El token ha expirado"}), 401


# ------------------------------ Utilidades ------------------------------
def validar_estudiante(datos):
    """Devuelve (datos_limpios, respuesta_error). Si hay error, datos_limpios es None."""
    if not isinstance(datos, dict):
        return None, (jsonify({"error": "Se esperaba un cuerpo JSON"}), 400)

    faltantes = [c for c in CAMPOS if datos.get(c) in (None, "")]
    if faltantes:
        return None, (jsonify({"error": "Campos obligatorios faltantes", "campos": faltantes}), 400)

    nombre = str(datos["nombre"]).strip()
    apellido = str(datos["apellido"]).strip()
    correo = str(datos["correo"]).strip().lower()
    if not nombre or not apellido:
        return None, (jsonify({"error": "nombre y apellido no pueden estar vacíos"}), 400)
    if not CORREO_RE.match(correo):
        return None, (jsonify({"error": "Correo electrónico no válido"}), 400)

    try:
        carrera_id = int(datos["carrera_id"])
    except (TypeError, ValueError):
        return None, (jsonify({"error": "carrera_id debe ser un número entero"}), 400)
    if not db.existe_carrera(carrera_id):
        return None, (jsonify({"error": "La carrera indicada no existe"}), 400)

    return {"nombre": nombre, "apellido": apellido, "correo": correo, "carrera_id": carrera_id}, None


# --------------------------------- Login ---------------------------------
@app.route("/api/login", methods=["POST"])
def login():
    datos = request.get_json(silent=True) or {}
    username = str(datos.get("username", "")).strip()
    password = str(datos.get("password", ""))
    if not username or not password:
        return jsonify({"error": "username y password son obligatorios"}), 400

    usuario = db.obtener_usuario(username)
    if usuario is None or not check_password_hash(usuario["password_hash"], password):
        return jsonify({"error": "Credenciales incorrectas"}), 401

    token = create_access_token(identity=usuario["username"], additional_claims={"rol": usuario["rol"]})
    return jsonify({"access_token": token}), 200


# ------------------------------ CRUD estudiantes ------------------------------
@app.route("/api/estudiantes", methods=["GET"])
def listar_estudiantes():
    return jsonify(db.listar_estudiantes()), 200


@app.route("/api/estudiantes", methods=["POST"])
@roles_requeridos("editor", "admin")
def crear_estudiante():
    datos, error = validar_estudiante(request.get_json(silent=True))
    if error:
        return error
    if db.buscar_estudiante_por_correo(datos["correo"]):
        return jsonify({"error": "El correo ya está registrado"}), 409

    nuevo_id = db.insertar_estudiante(**datos)
    return jsonify(db.obtener_estudiante(nuevo_id)), 201


@app.route("/api/estudiantes/<int:id>", methods=["PUT"])
@roles_requeridos("editor", "admin")
def editar_estudiante(id):
    if db.obtener_estudiante(id) is None:
        return jsonify({"error": "Estudiante no encontrado"}), 404

    datos, error = validar_estudiante(request.get_json(silent=True))
    if error:
        return error
    repetido = db.buscar_estudiante_por_correo(datos["correo"])
    if repetido and repetido["id"] != id:
        return jsonify({"error": "El correo ya está registrado"}), 409

    db.actualizar_estudiante(id, **datos)
    return jsonify(db.obtener_estudiante(id)), 200


@app.route("/api/estudiantes/<int:id>", methods=["DELETE"])
@roles_requeridos("admin")
def eliminar_estudiante(id):
    if db.obtener_estudiante(id) is None:
        return jsonify({"error": "Estudiante no encontrado"}), 404
    db.borrar_estudiante(id)
    return jsonify({"mensaje": "Estudiante eliminado"}), 200


if __name__ == "__main__":
    app.run(debug=True)
