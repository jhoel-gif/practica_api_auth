"""Decorador de roles basado en el claim 'rol' del JWT."""
from functools import wraps

from flask import jsonify
from flask_jwt_extended import get_jwt, verify_jwt_in_request


def roles_requeridos(*roles_permitidos):
    """Exige un token válido y que el rol del token esté en roles_permitidos.

    - Sin token / token inválido o vencido -> 401 (lo maneja JWTManager en app.py)
    - Token válido pero rol sin permiso   -> 403
    """

    def decorador(fn):
        @wraps(fn)
        def envoltura(*args, **kwargs):
            verify_jwt_in_request()
            rol = get_jwt().get("rol")
            if rol not in roles_permitidos:
                return jsonify({"error": "No tienes permiso para realizar esta acción"}), 403
            return fn(*args, **kwargs)

        return envoltura

    return decorador
