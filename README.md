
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
- Versión: 1.3.1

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
- Reprogramar citas.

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
| Métodos estáticos | Usuario.validar_id() y Terminal.limpiar() |
| Métodos de clase | Cita.restaurar() y métodos de Terminal |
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
| Estudiante | E001 | Estudiante123 |
| Estudiante | E002 | Estudiante123 |
| Profesional | P001 | Profesional123 |
| Profesional | P002 | Profesional123 |
| Profesional | P003 | Profesional123 |
| Administrador | A001 | Admin12345 |

Estas credenciales corresponden a una instalación nueva
del sistema y son exclusivamente para fines académicos.

## Identificadores por rol

El sistema utiliza identificadores diferenciados según
el tipo de usuario.

| Rol | Prefijo | Ejemplo |
|-----|---------|---------|
| Estudiante | E | E001 |
| Profesional | P | P001 |
| Administrador | A | A001 |

Los identificadores deben contener el prefijo correspondiente
al rol, seguido de al menos tres dígitos.

La validación se realiza mediante un método estático
de la clase Usuario, reutilizado por sus clases hijas.

El sistema también verifica que no existan identificadores
duplicados.

### Generación automática de identificadores

El sistema genera automáticamente los identificadores
de los usuarios según su rol:

- Estudiantes: E001, E002, E003...
- Profesionales: P001, P002, P003...
- Administradores: A001, A002, A003...

La numeración es independiente para cada rol y se calcula
a partir del mayor identificador registrado.

Esta funcionalidad se encuentra centralizada en el método
generar_id() de la clase GestorUsuarios.

El registro interactivo de nuevos administradores
no está habilitado.

### Reprogramación de citas

El estudiante puede modificar la fecha y hora de una
cita confirmada sin necesidad de cancelarla.

Características:

- Conservación del identificador original de la cita.
- Conservación del estudiante, servicio y profesional.
- Liberación automática del horario anterior.
- Reserva automática del nuevo horario.
- Validación de disponibilidad.
- Prevención de citas simultáneas.
- Restricción de citas canceladas o iniciadas.
- Confirmación antes de realizar la reprogramación.
- Persistencia de los cambios mediante archivos JSON.

La reprogramación se realiza dentro de la agenda
del mismo profesional.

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

El sistema cuenta con 106 pruebas automatizadas
desarrolladas mediante unittest.

| Módulo | Pruebas |
|--------|---------|
| Usuarios y POO | 9 |
| Horarios y agendas | 9 |
| Gestión de citas | 10 |
| Autenticación | 9 |
| Persistencia | 10 |
| Identificadores por rol | 12 |
| Generación automática de ID | 10 |
| Reprogramación de citas | 21 |
| Menú del estudiante | 8 |
| Menú del profesional | 4 |
| Menú del administrador | 4 |
| **Total** | **106** |

Para ejecutar las pruebas:

    py -m unittest discover -s tests -v

Resultado obtenido:

    Ran 106 tests in 1.650s

    OK

## Limitaciones

- Interfaz exclusivamente de consola.
- Almacenamiento local mediante JSON.
- No admite múltiples usuarios simultáneos.
- Los horarios iniciales no se renuevan automáticamente.
- El límite de intentos se reinicia al regresar al menú.
- No está diseñado para almacenar datos clínicos reales.

## Estado del proyecto

Versión académica 1.3.1 funcional.

- Desarrollado completamente en Python.
- Arquitectura modular orientada a objetos.
- Interfaz interactiva de consola.
- Autenticación y control de acceso por roles.
- Confirmación automática de citas.
- Persistencia de datos mediante JSON.
- 106 pruebas automatizadas aprobadas.
- Sin dependencias externas.
- Control de versiones mediante Git y GitHub.

## Historial de versiones

### Versión 1.3.1

- Corrección de la consulta de horarios del estudiante.
- Eliminación de métodos duplicados.
- Revisión del menú del profesional.
- Revisión del menú del administrador.
- Incorporación de 16 pruebas automatizadas de interfaz.
- Validación de las opciones de los menús.
- 106 pruebas automatizadas aprobadas.
- Mejoras de estabilidad del sistema.

### Versión 1.3

- Implementación de la reprogramación de citas.
- Nueva opción en el panel del estudiante.
- Validación de propiedad y estado de las citas.
- Prevención de conflictos de horarios.
- Liberación automática de horarios anteriores.
- Conservación de los datos originales de la cita.
- Persistencia de las citas reprogramadas.
- Incorporación de 24 nuevas pruebas automatizadas.
- 90 pruebas automatizadas aprobadas.

### Versión 1.2

- Generación automática de identificadores.
- Numeración independiente según el rol.
- Simplificación del registro de estudiantes.
- Simplificación del registro de profesionales.
- Continuidad de la numeración entre ejecuciones.
- Incorporación de 10 nuevas pruebas automatizadas.

### Versión 1.1

- Identificadores exclusivos según el rol del usuario.
- Validación de identificadores mediante herencia.
- Migración de usuarios y credenciales existentes.
- Conservación de citas y horarios.
- Incorporación de 12 nuevas pruebas automatizadas.
- Actualización de la documentación.

### Versión 1.0

- Implementación inicial del sistema.
- Gestión de usuarios, servicios, horarios y citas.
- Autenticación mediante contraseñas.
- Persistencia de datos mediante JSON.
- Interfaz interactiva de consola.
- Reportes estadísticos.
- 44 pruebas automatizadas aprobadas.

## Autor

Diego Daniel Rojas Vilchez

Universidad Nacional de San Cristóbal de Huamanga

Ingeniería de Sistemas - 2026
