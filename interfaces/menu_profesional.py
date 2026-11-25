from interfaces.menu_cuenta import MenuCuenta
from utilidades.terminal import Terminal
from utilidades.tabla_citas import TablaCitas

class MenuProfesional:

    def __init__(self, profesional, gestor_servicios, gestor_citas, autenticacion):
        self.__profesional = profesional
        self.__gestor_servicios = gestor_servicios
        self.__gestor_citas = gestor_citas

        self.__menu_cuenta = MenuCuenta(profesional, autenticacion)

    
    def ejecutar(self):

        while True:

            Terminal.limpiar()

            self.__profesional.mostrar_menu()

            opcion = Terminal.solicitar(
                "Seleccione una opción: "
            )

            try:

                if opcion == "1":
                    self.consultar_agenda()

                elif opcion == "2":
                    self.consultar_citas()

                elif opcion == "3":
                    self.registrar_atencion()

                elif opcion == "4":
                    self.registrar_inasistencia()

                elif opcion == "5":
                    self.__menu_cuenta.cambiar_contrasena()

                elif opcion == "0":
                    Terminal.exito("Sesión cerrada.")
                    break

                else:
                    Terminal.error("Opción inválida.")

            except (ValueError, TypeError) as error:
                Terminal.error(str(error))

            Terminal.pausa()

    def consultar_agenda(self):

        agenda = self.__gestor_servicios.obtener_agenda(
            self.__profesional.id_usuario
        )

        if agenda is None:
            print("No tiene una agenda registrada.")
            return

        agenda.mostrar_agenda()
 
    def consultar_citas(self):

        citas = self.__gestor_citas.obtener_citas_profesional(
            self.__profesional.id_usuario
        )

        Terminal.encabezado(
            "CITAS ASIGNADAS",
            f"{self.__profesional.nombre} "
            f"{self.__profesional.apellido}"
        )

        TablaCitas.mostrar(citas)

    def registrar_atencion(self):

        self.consultar_citas()

        id_cita = input(
            "Código de la cita: "
        ).strip().upper()

        self.__gestor_citas.atender_cita(
            id_cita,
            self.__profesional
        )

        print("\nAtención registrada correctamente.")

    def registrar_inasistencia(self):

        self.consultar_citas()

        id_cita = input(
            "Código de la cita: "
        ).strip().upper()

        self.__gestor_citas.registrar_inasistencia(
            id_cita,
            self.__profesional
        )

        print("\nInasistencia registrada correctamente.")
