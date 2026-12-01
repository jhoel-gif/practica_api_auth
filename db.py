"""Conexión y acceso a datos. Aquí vive todo el SQL del proyecto."""
import os

import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "academico1"),
    )


def _consultar(sql, params=(), uno=False):
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(sql, params)
        return cur.fetchone() if uno else cur.fetchall()
    finally:
        conn.close()


def _ejecutar(sql, params=()):
    """Ejecuta INSERT/UPDATE/DELETE. Devuelve (lastrowid, filas_afectadas)."""
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(sql, params)
        conn.commit()
        return cur.lastrowid, cur.rowcount
    finally:
        conn.close()


# ---------------------------- Carreras ----------------------------
def existe_carrera(carrera_id):
    return _consultar("SELECT id FROM carreras WHERE id = %s", (carrera_id,), uno=True) is not None


# --------------------------- Estudiantes --------------------------
_SELECT_ESTUDIANTES = """
    SELECT e.id, e.nombre, e.apellido, e.correo, e.carrera_id,
           c.nombre AS carrera
    FROM estudiantes e
    JOIN carreras c ON c.id = e.carrera_id
"""


def listar_estudiantes():
    return _consultar(_SELECT_ESTUDIANTES + " ORDER BY e.id")


def obtener_estudiante(estudiante_id):
    return _consultar(_SELECT_ESTUDIANTES + " WHERE e.id = %s", (estudiante_id,), uno=True)


def buscar_estudiante_por_correo(correo):
    return _consultar("SELECT id FROM estudiantes WHERE correo = %s", (correo,), uno=True)


def insertar_estudiante(nombre, apellido, correo, carrera_id):
    nuevo_id, _ = _ejecutar(
        "INSERT INTO estudiantes (nombre, apellido, correo, carrera_id) VALUES (%s, %s, %s, %s)",
        (nombre, apellido, correo, carrera_id),
    )
    return nuevo_id


def actualizar_estudiante(estudiante_id, nombre, apellido, correo, carrera_id):
    _ejecutar(
        "UPDATE estudiantes SET nombre = %s, apellido = %s, correo = %s, carrera_id = %s WHERE id = %s",
        (nombre, apellido, correo, carrera_id, estudiante_id),
    )


def borrar_estudiante(estudiante_id):
    _ejecutar("DELETE FROM estudiantes WHERE id = %s", (estudiante_id,))


# ----------------------------- Usuarios ---------------------------
def obtener_usuario(username):
    return _consultar(
        "SELECT id, username, password_hash, rol FROM usuarios WHERE username = %s",
        (username,),
        uno=True,
    )


def crear_usuario(username, password_hash, rol):
    nuevo_id, _ = _ejecutar(
        "INSERT INTO usuarios (username, password_hash, rol) VALUES (%s, %s, %s)",
        (username, password_hash, rol),
    )
    return nuevo_id
