"""Registra usuarios con la contraseña cifrada.

Uso:
    python crear_usuario.py                      -> crea los usuarios de prueba (admin y editor)
    python crear_usuario.py <user> <pass> <rol>  -> crea un usuario concreto (rol: admin | editor)
"""
import sys

import mysql.connector
from werkzeug.security import generate_password_hash

import db

USUARIOS_DE_PRUEBA = [
    ("admin", "admin123", "admin"),
    ("editor", "editor123", "editor"),
]


def registrar(username, password, rol):
    if rol not in ("admin", "editor"):
        print(f"Rol no válido: {rol} (usa admin o editor)")
        return
    if db.obtener_usuario(username):
        print(f"El usuario '{username}' ya existe, se omite.")
        return
    try:
        db.crear_usuario(username, generate_password_hash(password), rol)
        print(f"Usuario '{username}' creado con rol '{rol}'.")
    except mysql.connector.Error as e:
        print(f"Error al crear '{username}': {e}")


if __name__ == "__main__":
    if len(sys.argv) == 4:
        registrar(sys.argv[1], sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 1:
        for u in USUARIOS_DE_PRUEBA:
            registrar(*u)
    else:
        print(__doc__)
