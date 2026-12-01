-- Base de datos academico1 (Práctica 3 - API con JWT)
CREATE DATABASE IF NOT EXISTS academico1 CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE academico1;

DROP TABLE IF EXISTS usuarios;
DROP TABLE IF EXISTS estudiantes;
DROP TABLE IF EXISTS carreras;

CREATE TABLE carreras (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE estudiantes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL,
  apellido VARCHAR(100) NOT NULL,
  correo VARCHAR(120) NOT NULL UNIQUE,
  carrera_id INT NOT NULL,
  CONSTRAINT fk_estudiantes_carrera FOREIGN KEY (carrera_id) REFERENCES carreras(id)
) ENGINE=InnoDB;

CREATE TABLE usuarios (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  rol ENUM('admin','editor') NOT NULL
) ENGINE=InnoDB;

INSERT INTO carreras (nombre) VALUES ('Informática'), ('Matemática'), ('Física');

INSERT INTO estudiantes (nombre, apellido, correo, carrera_id) VALUES
  ('Ana', 'Mamani', 'ana.mamani@example.com', 1),
  ('Luis', 'Quispe', 'luis.quispe@example.com', 2);

-- Usuarios de prueba: admin / admin123  y  editor / editor123 (contraseñas cifradas)
INSERT INTO usuarios (username, password_hash, rol) VALUES
  ('admin', 'scrypt:32768:8:1$zLxDzUO9RcAoQF2i$e10739af6a387485b50553787e2c1afa34b7289a8b2baed2a4acd79bf93543bace4a38a8528140ec82981559d89146e185659a44a7b66900cce20281d4927812', 'admin'),
  ('editor', 'scrypt:32768:8:1$sJEUwCOLYJm71Q7O$12a3897f4ba6be8036bf0964d4c8217a31a405a02ce72d41dbbab7594344215752e404335541da68453914590b4d5cf1aa1834f76841515cd9f0aeb3a31498af', 'editor');
