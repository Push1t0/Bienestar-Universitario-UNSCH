
from getpass import getpass

from modelos.estudiante import Estudiante
from modelos.profesional import Profesional
from modelos.administrador import Administrador

from interfaces.menu_estudiante import MenuEstudiante
from interfaces.menu_profesional import MenuProfesional
from interfaces.menu_administrador import MenuAdministrador

from utilidades.terminal import Terminal


class MenuPrincipal:

    def __init__(self, gestor_usuarios,
                 gestor_servicios, gestor_citas,
                 autenticacion):

        self.__gestor_usuarios = gestor_usuarios
        self.__gestor_servicios = gestor_servicios
        self.__gestor_citas = gestor_citas
        self.__autenticacion = autenticacion

    def ejecutar(self):

        while True:

            Terminal.limpiar()

            Terminal.encabezado(
                "UNIVERSIDAD NACIONAL DE SAN CRISTÓBAL DE HUAMANGA",
                "BIENESTAR UNIVERSITARIO - SISTEMA DE CITAS"
            )

            Terminal.opcion(1, "Ingresar como estudiante")
            Terminal.opcion(2, "Ingresar como profesional")
            Terminal.opcion(3, "Ingresar como administrador")
            Terminal.opcion(0, "Salir del sistema")

            Terminal.linea()

            opcion = Terminal.solicitar(
                "Seleccione una opción: "
            )

            if opcion == "1":
                self.iniciar_sesion(Estudiante)

            elif opcion == "2":
                self.iniciar_sesion(Profesional)

            elif opcion == "3":
                self.iniciar_sesion(Administrador)

            elif opcion == "0":

                Terminal.exito(
                    "Gracias por utilizar el sistema."
                )

                break

            else:

                Terminal.error("Opción inválida.")
                Terminal.pausa()

    def iniciar_sesion(self, tipo_usuario):

        Terminal.limpiar()

        Terminal.encabezado(
            "INICIO DE SESIÓN",
            tipo_usuario.__name__.upper()
        )

        Terminal.informacion(
            "Ingrese 0 como ID para regresar."
        )

        for intento in range(3):

            id_usuario = Terminal.solicitar(
                "ID de usuario: "
            ).upper()

            if id_usuario == "0":
                return

            contrasena = getpass(
                f"{Terminal.AMARILLO}"
                f"Contraseña: {Terminal.RESET}"
            )

            usuario = self.__gestor_usuarios.buscar_usuario(
                id_usuario
            )

            if (
                isinstance(usuario, tipo_usuario)
                and self.__autenticacion.autenticar(
                    id_usuario, contrasena
                )
            ):

                Terminal.exito(
                    f"Bienvenido(a), {usuario.nombre}."
                )

                Terminal.pausa()

                self.abrir_menu(usuario)

                return

            Terminal.error("Credenciales incorrectas.")

            Terminal.advertencia(
                f"Intentos restantes: {2 - intento}"
            )

        Terminal.error("Límite de intentos alcanzado.")

        Terminal.pausa()

    def abrir_menu(self, usuario):

        if isinstance(usuario, Estudiante):

            menu = MenuEstudiante(
                usuario,
                self.__gestor_servicios,
                self.__gestor_citas,
                self.__autenticacion
            )

        elif isinstance(usuario, Profesional):

            menu = MenuProfesional(
                usuario,
                self.__gestor_servicios,
                self.__gestor_citas,
                self.__autenticacion
            )

        elif isinstance(usuario, Administrador):

            menu = MenuAdministrador(
                usuario,
                self.__gestor_usuarios,
                self.__gestor_servicios,
                self.__gestor_citas,
                self.__autenticacion
            )

        else:

            Terminal.error("Tipo de usuario no reconocido.")

            Terminal.pausa()

            return

        menu.ejecutar()
