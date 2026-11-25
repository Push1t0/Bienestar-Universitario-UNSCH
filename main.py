from gestores.gestor_autenticacion import GestorAutenticacion
from gestores.gestor_persistencia import GestorPersistencia
from datetime import date, time, timedelta

from modelos.estudiante import Estudiante
from modelos.profesional import Profesional
from modelos.administrador import Administrador
from modelos.servicio import Servicio

from gestores.gestor_usuarios import GestorUsuarios
from gestores.gestor_servicios import GestorServicios
from gestores.gestor_citas import GestorCitas

from interfaces.menu_principal import MenuPrincipal


def cargar_datos_iniciales(gestor_usuarios, gestor_servicios):

    # Estudiantes

    estudiante1 = Estudiante(
        "U001", "Juan", "Pérez",
        "juan@unsch.edu.pe",
        "20260001",
        "Ingeniería de Sistemas"
    )

    estudiante2 = Estudiante(
        "U004", "Ana", "Torres",
        "ana@unsch.edu.pe",
        "20260002",
        "Enfermería"
    )

    # Profesionales

    profesional1 = Profesional(
        "U002", "María", "García",
        "maria@unsch.edu.pe",
        "Psicología",
        "PRO001"
    )

    profesional2 = Profesional(
        "U005", "Luis", "Mendoza",
        "luis@unsch.edu.pe",
        "Medicina general",
        "PRO002"
    )

    profesional3 = Profesional(
        "U006", "Laura", "Flores",
        "laura@unsch.edu.pe",
        "Odontología",
        "PRO003"
    )

    # Administrador

    administrador = Administrador(
        "U003", "Carlos", "López",
        "carlos@unsch.edu.pe",
        "Administrador de Bienestar"
    )

    # Registro de usuarios

    usuarios = [
        estudiante1,
        estudiante2,
        profesional1,
        profesional2,
        profesional3,
        administrador
    ]

    for usuario in usuarios:
        gestor_usuarios.registrar_usuario(usuario)

    # Servicios

    psicologia = Servicio(
        "SER001",
        "Psicología",
        "Atención y orientación psicológica"
    )

    medicina = Servicio(
        "SER002",
        "Medicina general",
        "Consultas médicas generales"
    )

    odontologia = Servicio(
        "SER003",
        "Odontología",
        "Atención y salud bucal"
    )

    servicios = [
        psicologia,
        medicina,
        odontologia
    ]

    for servicio in servicios:
        gestor_servicios.registrar_servicio(servicio)

    # Asignación de profesionales

    gestor_servicios.asignar_profesional(
        "SER001", profesional1
    )

    gestor_servicios.asignar_profesional(
        "SER002", profesional2
    )

    gestor_servicios.asignar_profesional(
        "SER003", profesional3
    )

    # Horarios iniciales

    fecha = date.today() + timedelta(days=1)

    contador = 1

    profesionales = [
        profesional1,
        profesional2,
        profesional3
    ]

    for profesional in profesionales:

        horarios = [
            (time(8, 0), time(8, 30)),
            (time(8, 30), time(9, 0)),
            (time(9, 0), time(9, 30)),
            (time(9, 30), time(10, 0))
        ]

        for inicio, fin in horarios:

            id_horario = f"HOR{contador:03d}"

            gestor_servicios.registrar_horario(
                profesional.id_usuario,
                id_horario,
                fecha,
                inicio,
                fin
            )

            contador += 1


def main():

    gestor_usuarios = GestorUsuarios()
    gestor_servicios = GestorServicios()
    gestor_citas = GestorCitas()

    persistencia = GestorPersistencia()

    try:

        autenticacion = GestorAutenticacion()

        if persistencia.existe_archivo():

            persistencia.cargar(
                gestor_usuarios,
                gestor_servicios,
                gestor_citas
            )

        else:

            cargar_datos_iniciales(
                gestor_usuarios,
                gestor_servicios
            )

            print("\nDatos iniciales cargados.")

    except (OSError, ValueError, KeyError, TypeError) as error:

        print(f"\nError al cargar los datos: {error}")
        print("Los archivos originales no serán sobrescritos.")

        return

    sistema = MenuPrincipal(
        gestor_usuarios,
        gestor_servicios,
        gestor_citas,
        autenticacion
    )

    sistema.ejecutar()

    try:

        persistencia.guardar(
            gestor_usuarios,
            gestor_servicios,
            gestor_citas
        )

    except OSError as error:

        print(f"\nError al guardar los datos: {error}")


if __name__ == "__main__":
    main()
