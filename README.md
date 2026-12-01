# Práctica 3

| Campo    | Dato           |
| -------- | -------------- |
| Apellido | Viscarra Chuca |
| Nombre   | Julio Jhoel    |
| Paralelo | B              |
| CI       | 12897227       |
| Fecha    | 01/12/2026     |

## Pasos de ejecución

1. Iniciar MySQL en XAMPP.
2. En phpMyAdmin, importar `academico1.sql`.
3. Crear y activar el entorno virtual:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
4. Instalar dependencias:
   ```
   python -m pip install -r requirements.txt
   ```
5. Copiar `.env.example` a `.env` y completar los valores (`JWT_SECRET` y datos de conexión).
6. Ejecutar la API:
   ```
   python app.py
   ```

## Usuarios de prueba

| Usuario | Contraseña | Rol    |
| ------- | ---------- | ------ |
| admin   | admin123   | admin  |
| editor  | editor123  | editor |
