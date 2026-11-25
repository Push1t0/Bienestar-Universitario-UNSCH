
# Sistema de Gestión de Citas - Bienestar Universitario UNSCH

## Descripción

Sistema de gestión de citas para Bienestar Universitario
de la Universidad Nacional de San Cristóbal de Huamanga,
desarrollado mediante Python y Programación Orientada a
Objetos (POO).

El proyecto permite administrar estudiantes, profesionales,
servicios, horarios y citas mediante una interfaz interactiva
de consola.

Es un prototipo académico que utiliza datos ficticios.

## Información académica

- Universidad: Universidad Nacional de San Cristóbal de Huamanga
- Escuela profesional: Ingeniería de Sistemas
- Curso: Programación Orientada a Objetos
- Autor: Diego Daniel Rojas Vilchez
- Año: 2026
- Versión: 1.0

## Objetivo general

Desarrollar un sistema que permita gestionar las citas de
Bienestar Universitario, aplicando los principios y conceptos
fundamentales de la Programación Orientada a Objetos.

## Características principales

### Estudiante

- Consultar servicios disponibles.
- Consultar horarios de atención.
- Reservar citas.
- Cancelar citas.
- Consultar el historial de citas.
- Cambiar contraseña.

### Profesional

- Consultar agenda de atención.
- Consultar citas asignadas.
- Registrar atención.
- Registrar inasistencia.
- Cambiar contraseña.

### Administrador

- Registrar estudiantes.
- Registrar profesionales.
- Registrar servicios.
- Administrar horarios.
- Asignar profesionales a servicios.
- Consultar todas las citas.
- Generar reportes estadísticos.
- Gestionar credenciales.
- Cambiar contraseña.

## Conceptos de POO implementados

| Concepto | Implementación |
|----------|----------------|
| Clases y objetos | Entidades del sistema |
| Encapsulamiento | Atributos privados y propiedades |
| Abstracción | Clase abstracta Usuario |
| Métodos abstractos | obtener_rol() y mostrar_menu() |
| Herencia simple | Estudiante y Profesional |
| Herencia múltiple | Administrador |
| Polimorfismo | Implementaciones de mostrar_menu() |
| Asociación | Estudiante y Cita |
| Agregación | Servicio y Profesional |
| Composición | Agenda y Horario |
| Métodos estáticos | Clase Terminal |
| Métodos de clase | Restauración de citas |
| Excepciones | Validación de operaciones |

## Tecnologías utilizadas

- Python 3.14
- Visual Studio Code
- JSON
- unittest
- hashlib
- secrets
- hmac
- getpass
- pathlib
- datetime

No requiere instalar librerías externas.

## Estructura del proyecto

    Bienestar_UNSCH/
    |
    |-- datos/
    |-- gestores/
    |-- interfaces/
    |-- modelos/
    |-- tests/
    |-- utilidades/
    |
    |-- configurar_credenciales.py
    |-- main.py
    |-- README.md
    |-- .gitignore

## Instalación y ejecución

1. Descargar o clonar el repositorio.
2. Abrir la carpeta en Visual Studio Code.
3. Verificar la instalación de Python:

       py --version

4. Configurar las credenciales de demostración:

       py configurar_credenciales.py

5. Ejecutar el sistema:

       py main.py

## Usuarios de demostración

| Rol | ID | Contraseña de prueba |
|-----|----|----------------------|
| Estudiante | U001 | Estudiante123 |
| Estudiante | U004 | Estudiante123 |
| Profesional | U002 | Profesional123 |
| Profesional | U005 | Profesional123 |
| Profesional | U006 | Profesional123 |
| Administrador | U003 | Admin12345 |

Estas credenciales son exclusivamente para una instalación
académica de demostración.

## Persistencia de datos

El sistema utiliza archivos JSON para conservar la información
entre ejecuciones.

- sistema.json: usuarios, servicios, horarios y citas.
- credenciales.json: hashes y salts de contraseñas.

Los datos del sistema se guardan al salir normalmente del
programa. Las credenciales se guardan cuando son registradas
o modificadas.

## Seguridad

- Autenticación mediante ID y contraseña.
- Contraseñas ocultas durante su ingreso.
- Hash mediante PBKDF2-HMAC-SHA256.
- Salt aleatorio por credencial.
- Validación de roles.
- Tres intentos de autenticación por acceso al menú.
- Cambio de contraseñas.

## Pruebas automatizadas

El sistema cuenta con 44 pruebas automatizadas desarrolladas
mediante unittest.

| Módulo | Pruebas |
|--------|---------|
| Usuarios y POO | 9 |
| Horarios y agendas | 9 |
| Gestión de citas | 10 |
| Autenticación | 9 |
| Persistencia | 7 |
| Total | 44 |

Para ejecutar las pruebas:

    py -m unittest discover -s tests -v

Resultado obtenido durante el desarrollo:

    Ran 44 tests in 1.642s

    OK

## Limitaciones

- Interfaz exclusivamente de consola.
- Almacenamiento local mediante JSON.
- No admite múltiples usuarios simultáneos.
- Los horarios iniciales no se renuevan automáticamente.
- El límite de intentos se reinicia al regresar al menú.
- No está diseñado para almacenar datos clínicos reales.

## Estado del proyecto

Versión académica funcional con 44 pruebas automatizadas
aprobadas.

## Autor

Diego Daniel Rojas Vilchez

Universidad Nacional de San Cristóbal de Huamanga

Ingeniería de Sistemas - 2026
