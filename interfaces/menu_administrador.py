from getpass import getpass
from interfaces.menu_cuenta import MenuCuenta
from datetime import datetime

from modelos.estudiante import Estudiante
from modelos.profesional import Profesional
from modelos.servicio import Servicio
from utilidades.terminal import Terminal

class MenuAdministrador:

    def __init__(self, administrador, gestor_usuarios,
                 gestor_servicios, gestor_citas,
                 autenticacion):

        self.__administrador = administrador
        self.__gestor_usuarios = gestor_usuarios
        self.__gestor_servicios = gestor_servicios
        self.__gestor_citas = gestor_citas
        self.__autenticacion = autenticacion

        self.__menu_cuenta = MenuCuenta(
            administrador,
            autenticacion
        )
   
    def ejecutar(self):

        while True:

            Terminal.limpiar()

            self.__administrador.mostrar_menu()

            opcion = Terminal.solicitar(
                "Seleccione una opción: "
            )

            try:

                if opcion == "1":
                    self.registrar_estudiante()

                elif opcion == "2":
                    self.registrar_profesional()

                elif opcion == "3":
                    self.registrar_servicio()

                elif opcion == "4":
                    self.gestionar_horarios()

                elif opcion == "5":
                    self.__gestor_citas.mostrar_citas()

                elif opcion == "6":
                    self.__administrador.generar_reporte(
                        self.__gestor_citas.citas
                    )

                elif opcion == "7":
                    self.gestionar_credenciales()

                elif opcion == "8":
                    self.__menu_cuenta.cambiar_contrasena()

                elif opcion == "0":
                    Terminal.exito("Sesión cerrada.")
                    break

                else:
                    Terminal.error("Opción inválida.")

            except (ValueError, TypeError) as error:
                Terminal.error(str(error))

            Terminal.pausa()

    def registrar_estudiante(self):

        Terminal.encabezado(
            "REGISTRAR ESTUDIANTE"
        )

        id_usuario = self.__gestor_usuarios.generar_id(
            Estudiante
        )

        Terminal.informacion(
            f"ID generado automáticamente: {id_usuario}"
        )

        nombre = input("Nombre: ").strip()
        apellido = input("Apellido: ").strip()
        correo = input("Correo: ").strip()
        codigo = input("Código universitario: ").strip()
        escuela = input("Escuela profesional: ").strip()

        if not all([
            nombre, apellido,
            correo, codigo, escuela
        ]):
            raise ValueError(
                "Todos los campos son obligatorios."
            )

        estudiante = Estudiante(
            id_usuario,
            nombre,
            apellido,
            correo,
            codigo,
            escuela
        )

        self.__gestor_usuarios.registrar_usuario(
            estudiante
        )

        Terminal.exito(
            "Estudiante registrado correctamente."
        )

        Terminal.informacion(
            f"ID asignado: {estudiante.id_usuario}"
        )

        Terminal.advertencia(
            "Recuerde asignar las credenciales al estudiante."
        )

    def registrar_profesional(self):

        Terminal.encabezado(
            "REGISTRAR PROFESIONAL"
        )

        id_usuario = self.__gestor_usuarios.generar_id(
            Profesional
        )

        Terminal.informacion(
            f"ID generado automáticamente: {id_usuario}"
        )

        nombre = input("Nombre: ").strip()
        apellido = input("Apellido: ").strip()
        correo = input("Correo: ").strip()
        especialidad = input("Especialidad: ").strip()
        codigo = input("Código profesional: ").strip()

        if not all([
            nombre, apellido, correo,
            especialidad, codigo
        ]):
            raise ValueError(
                "Todos los campos son obligatorios."
            )

        profesional = Profesional(
            id_usuario,
            nombre,
            apellido,
            correo,
            especialidad,
            codigo
        )

        self.__gestor_usuarios.registrar_usuario(
            profesional
        )

        Terminal.exito(
            "Profesional registrado correctamente."
        )

        Terminal.informacion(
            f"ID asignado: {profesional.id_usuario}"
        )

        Terminal.advertencia(
            "Recuerde asignar las credenciales al profesional."
        )

    def registrar_servicio(self):

        print("\n===== REGISTRAR SERVICIO =====")

        id_servicio = input("ID del servicio: ").strip().upper()
        nombre = input("Nombre: ").strip()
        descripcion = input("Descripción: ").strip()

        if not all([id_servicio, nombre, descripcion]):
            raise ValueError("Todos los campos son obligatorios.")

        servicio = Servicio(
            id_servicio,
            nombre,
            descripcion
        )

        self.__gestor_servicios.registrar_servicio(servicio)

        print("\nServicio registrado correctamente.")

    def gestionar_horarios(self):

        while True:

            print("\n===== GESTIÓN DE HORARIOS =====")
            print("1. Asignar profesional a un servicio")
            print("2. Registrar horario")
            print("3. Consultar agenda")
            print("0. Regresar")

            opcion = input("Seleccione una opción: ").strip()

            try:

                if opcion == "1":
                    self.asignar_profesional()

                elif opcion == "2":
                    self.registrar_horario()

                elif opcion == "3":
                    self.consultar_agenda()

                elif opcion == "0":
                    break

                else:
                    print("Opción inválida.")

            except (ValueError, TypeError) as error:
                print(f"\nError: {error}")

    def mostrar_profesionales(self):

        print("\n===== PROFESIONALES REGISTRADOS =====")

        profesionales = (
            self.__gestor_usuarios.obtener_profesionales()
        )

        for profesional in profesionales:

            print(
                f"[{profesional.id_usuario}] "
                f"{profesional.nombre} {profesional.apellido} "
                f"- {profesional.especialidad}"
            )

    def asignar_profesional(self):

        self.__gestor_servicios.mostrar_servicios()

        id_servicio = input(
            "ID del servicio: "
        ).strip().upper()

        self.mostrar_profesionales()

        id_profesional = input(
            "ID del profesional: "
        ).strip().upper()

        profesional = self.__gestor_usuarios.buscar_usuario(
            id_profesional
        )

        if not isinstance(profesional, Profesional):
            raise ValueError("Profesional no encontrado.")

        servicio = self.__gestor_servicios.buscar_servicio(
            id_servicio
        )

        if servicio is None:
            raise ValueError("Servicio no encontrado.")

        if profesional in servicio.profesionales:
            raise ValueError("El profesional ya está asignado.")

        self.__gestor_servicios.asignar_profesional(
            id_servicio,
            profesional
        )

        print("\nProfesional asignado correctamente.")

    def registrar_horario(self):

        self.mostrar_profesionales()

        id_profesional = input(
            "ID del profesional: "
        ).strip().upper()

        id_horario = input(
            "ID del horario: "
        ).strip().upper()

        if not id_horario:
            raise ValueError("El ID del horario es obligatorio.")

        fecha = datetime.strptime(
            input("Fecha (DD/MM/AAAA): "),
            "%d/%m/%Y"
        ).date()

        hora_inicio = datetime.strptime(
            input("Hora de inicio (HH:MM): "),
            "%H:%M"
        ).time()

        hora_fin = datetime.strptime(
            input("Hora de fin (HH:MM): "),
            "%H:%M"
        ).time()

        if datetime.combine(fecha, hora_inicio) <= datetime.now():
            raise ValueError("No se permiten horarios pasados.")

        self.__gestor_servicios.registrar_horario(
            id_profesional,
            id_horario,
            fecha,
            hora_inicio,
            hora_fin
        )

        print("\nHorario registrado correctamente.")

    def consultar_agenda(self):

        self.mostrar_profesionales()

        id_profesional = input(
            "ID del profesional: "
        ).strip().upper()

        agenda = self.__gestor_servicios.obtener_agenda(
            id_profesional
        )

        if agenda is None:
            raise ValueError("El profesional no tiene agenda.")

        agenda.mostrar_agenda()

    
    def gestionar_credenciales(self):

        print("\n===== GESTIÓN DE CREDENCIALES =====")

        pendientes = []

        for usuario in self.__gestor_usuarios.usuarios:

            if not self.__autenticacion.tiene_credenciales(
                usuario.id_usuario
            ):
                pendientes.append(usuario)

        if not pendientes:
            print("Todos los usuarios tienen credenciales.")
            return

        print("\nUsuarios sin credenciales:\n")

        for usuario in pendientes:

            print(
                f"[{usuario.id_usuario}] "
                f"{usuario.nombre} {usuario.apellido} "
                f"- {usuario.obtener_rol()}"
            )

        id_usuario = input(
            "\nID del usuario: "
        ).strip().upper()

        usuario = self.__gestor_usuarios.buscar_usuario(
            id_usuario
        )

        if usuario is None:
            raise ValueError("El usuario no existe.")

        if self.__autenticacion.tiene_credenciales(id_usuario):
            raise ValueError(
                "El usuario ya tiene credenciales."
            )

        contrasena = getpass("Asignar contraseña: ")

        confirmacion = getpass("Confirmar contraseña: ")

        if contrasena != confirmacion:
            raise ValueError("Las contraseñas no coinciden.")

        self.__autenticacion.registrar_credenciales(
            id_usuario,
            contrasena
        )

        print("\nCredenciales asignadas correctamente.")
