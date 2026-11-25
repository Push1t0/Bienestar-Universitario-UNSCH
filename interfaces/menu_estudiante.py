from interfaces.menu_cuenta import MenuCuenta
from utilidades.terminal import Terminal
from utilidades.tabla_citas import TablaCitas

class MenuEstudiante:

    def __init__(self, estudiante, gestor_servicios, gestor_citas, autenticacion):
        self.__estudiante = estudiante
        self.__gestor_servicios = gestor_servicios
        self.__gestor_citas = gestor_citas
        self.__menu_cuenta = MenuCuenta(estudiante, autenticacion)


    def ejecutar(self):

        while True:
            Terminal.limpiar()
            self.__estudiante.mostrar_menu()

            opcion = Terminal.solicitar("Seleccione una opción: ")

            try:

                if opcion == "1":
                    self.__gestor_servicios.mostrar_servicios()

                elif opcion == "2":
                    self.consultar_horarios()

                elif opcion == "3":
                    self.reservar_cita()

                elif opcion == "4":
                    self.consultar_citas()

                elif opcion == "5":
                    self.cancelar_cita()

                elif opcion == "6":
                    self.__menu_cuenta.cambiar_contrasena()

                elif opcion == "0":
                    print("\nSesión cerrada.")
                    break

                else:
                    Terminal.error("Opción inválida.")

            except (ValueError, TypeError) as error:
                Terminal.error(str(error))

            Terminal.pausa()

    def consultar_citas(self):

        citas = self.__gestor_citas.obtener_citas_estudiante(
            self.__estudiante.id_usuario
        )

        Terminal.encabezado(
            "MIS CITAS",
            f"{self.__estudiante.nombre} "
            f"{self.__estudiante.apellido}"
        )

        TablaCitas.mostrar(citas)

    def reservar_cita(self):

        self.__gestor_servicios.mostrar_servicios()

        id_servicio = input(
            "ID del servicio: "
        ).strip().upper()

        servicio = self.__gestor_servicios.buscar_servicio(
            id_servicio
        )

        if servicio is None or not servicio.activo:
            raise ValueError("Servicio no disponible.")

        print("\n===== PROFESIONALES =====")

        if not servicio.profesionales:
            print("No existen profesionales asignados.")
            return

        for profesional in servicio.profesionales:

            print(
                f"[{profesional.id_usuario}] "
                f"{profesional.nombre} {profesional.apellido}"
            )

        id_profesional = input(
            "ID del profesional: "
        ).strip().upper()

        agenda = self.__gestor_servicios.obtener_agenda(
            id_profesional
        )

        if agenda is None:
            raise ValueError("No existe la agenda.")

        if agenda.profesional not in servicio.profesionales:
            raise ValueError(
                "El profesional no pertenece al servicio."
            )

        horarios = agenda.obtener_disponibles()

        if not horarios:
            print("No existen horarios disponibles.")
            return

        print("\n===== HORARIOS =====")

        for horario in horarios:

            horario.mostrar_datos()
            print("----------------------------")

        id_horario = input(
            "ID del horario: "
        ).strip().upper()

        horario_elegido = None

        for horario in horarios:

            if horario.id_horario == id_horario:
                horario_elegido = horario
                break

        if horario_elegido is None:
            raise ValueError("Horario no encontrado.")

        confirmacion = input(
            "\n¿Confirmar reserva? (S/N): "
        ).strip().upper()

        if confirmacion != "S":
            print("Reserva no realizada.")
            return

        cita = self.__gestor_citas.reservar_cita(
            self.__estudiante,
            servicio,
            agenda,
            horario_elegido
        )

        print("\n===== CITA REGISTRADA CON ÉXITO =====")

        cita.mostrar_datos()

    def consultar_citas(self):

        citas = self.__gestor_citas.obtener_citas_estudiante(
            self.__estudiante.id_usuario
        )

        print("\n===== MIS CITAS =====")

        if not citas:
            print("No tiene citas registradas.")
            return

        for cita in citas:

            cita.mostrar_datos()
            print("----------------------------")

    def cancelar_cita(self):

        self.consultar_citas()

        id_cita = input(
            "\nCódigo de la cita: "
        ).strip().upper()

        confirmacion = input(
            "¿Cancelar la cita? (S/N): "
        ).strip().upper()

        if confirmacion != "S":
            return

        self.__gestor_citas.cancelar_cita(
            id_cita,
            self.__estudiante
        )

        print("\nCita cancelada correctamente.")
