<!-- PENDIENTE: pegar aquí, al inicio, el texto que pide el docente (nombre, paralelo, etc.) -->

# Práctica 3 · Autenticación y autorización con JWT en Flask

Universidad Mayor de San Andrés · Carrera de Informática · Programación Web III · Paralelo B

API REST en Flask + MySQL para gestionar **estudiantes** (relacionados con **carreras**), protegida con **JWT** y roles (`admin`, `editor`).

## Permisos

| Quién     | Qué puede hacer                          |
|-----------|-------------------------------------------|
| Sin token | Consultar (GET)                           |
| editor    | Consultar, crear (POST) y editar (PUT)    |
| admin     | Todo, incluido eliminar (DELETE)          |

## Estructura

```
practica_api_auth/
├── app.py            # configuración de Flask y JWT, y rutas de la API
├── db.py             # conexión y acceso a datos (todo el SQL)
├── auth.py           # decorador de roles
├── crear_usuario.py  # registra usuarios con contraseña cifrada
├── academico1.sql    # base de datos exportada
├── requirements.txt
├── .env.example      # plantilla de variables de entorno
└── capturas/         # capturas de Thunder Client
```

## Pasos de ejecución

1. Iniciar **Apache y MySQL** en XAMPP.
2. En phpMyAdmin, importar `academico1.sql` (crea la base `academico1`, las tablas `carreras`, `estudiantes`, `usuarios` y los usuarios de prueba).
3. Crear y activar el entorno virtual:
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   # source venv/bin/activate   # Linux / macOS
   ```
4. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```
5. Copiar `.env.example` a `.env` y completar los valores (`JWT_SECRET`, datos de conexión).
6. (Opcional) Registrar usuarios con contraseña cifrada:
   ```bash
   python crear_usuario.py                       # crea admin y editor de prueba
   python crear_usuario.py <usuario> <clave> <rol>
   ```
7. Ejecutar la API:
   ```bash
   python app.py
   ```
   Queda disponible en `http://127.0.0.1:5000`.

## Usuarios de prueba

| Usuario | Contraseña | Rol    |
|---------|------------|--------|
| admin   | admin123   | admin  |
| editor  | editor123  | editor |

## Endpoints

| Ruta                       | Método | Función             | Acceso        |
|----------------------------|--------|---------------------|---------------|
| `/api/login`               | POST   | login               | Público       |
| `/api/estudiantes`         | GET    | listar_estudiantes  | Público       |
| `/api/estudiantes`         | POST   | crear_estudiante    | editor, admin |
| `/api/estudiantes/<id>`    | PUT    | editar_estudiante   | editor, admin |
| `/api/estudiantes/<id>`    | DELETE | eliminar_estudiante | admin         |

### Login

`POST /api/login`
```json
{ "username": "admin", "password": "admin123" }
```
Respuesta `200`: `{ "access_token": "..." }` (expira a los 30 minutos). Credenciales incorrectas: `401`.

Para las rutas protegidas se envía el header:
```
Authorization: Bearer <access_token>
```

### Crear / editar estudiante

```json
{ "nombre": "Ana", "apellido": "Mamani", "correo": "ana@example.com", "carrera_id": 1 }
```

### Códigos de respuesta

| Código | Cuándo ocurre                                              |
|--------|-------------------------------------------------------------|
| 200 / 201 | Operación correcta / recurso creado                      |
| 400    | Campos obligatorios faltantes, correo inválido o carrera inexistente |
| 401    | Sin token, token inválido/vencido o credenciales incorrectas |
| 403    | Token válido pero el rol no tiene permiso                   |
| 404    | El estudiante no existe                                     |
| 409    | El correo ya está registrado                                |

## Capturas

Las pruebas hechas en Thunder Client están en la carpeta `capturas/`.
