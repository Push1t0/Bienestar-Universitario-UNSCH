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

            opcion = Terminal.solicitar(
                "Seleccione una opción: "
            )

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

                elif opcion == "7":
                    self.reprogramar_cita()

                elif opcion == "0":
                    Terminal.exito("Sesión cerrada.")
                    break

                else:
                    Terminal.error("Opción inválida.")

            except (ValueError, TypeError) as error:
                Terminal.error(str(error))

            Terminal.pausa()

    def consultar_horarios(self):

        Terminal.encabezado(
            "CONSULTAR HORARIOS DISPONIBLES"
        )

        self.__gestor_servicios.mostrar_servicios()

        id_servicio = input(
            "ID del servicio: "
        ).strip().upper()

        servicio = self.__gestor_servicios.buscar_servicio(
            id_servicio
        )

        if servicio is None:
            raise ValueError("El servicio no existe.")

        if not servicio.activo:
            raise ValueError("El servicio no está disponible.")

        if not servicio.profesionales:

            Terminal.advertencia(
                "No existen profesionales asignados."
            )

            return

        for profesional in servicio.profesionales:

            Terminal.encabezado(
                f"{profesional.nombre} {profesional.apellido}",
                profesional.especialidad
            )

            agenda = self.__gestor_servicios.obtener_agenda(
                profesional.id_usuario
            )

            if agenda is None:

                Terminal.advertencia(
                    "El profesional no tiene una agenda."
                )

                continue

            horarios = agenda.obtener_disponibles()

            if not horarios:

                Terminal.advertencia(
                    "No existen horarios disponibles."
                )

                continue

            filas = []

            for horario in horarios:

                filas.append([
                    horario.id_horario,
                    horario.fecha.strftime("%d/%m/%Y"),
                    horario.hora_inicio.strftime("%H:%M"),
                    horario.hora_fin.strftime("%H:%M")
                ])

            Terminal.tabla(
                ["ID", "Fecha", "Inicio", "Fin"],
                filas
            )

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

    def reprogramar_cita(self):

        Terminal.encabezado(
            "REPROGRAMAR CITA"
        )

        citas = [
            cita for cita in
            self.__gestor_citas.obtener_citas_estudiante(
                self.__estudiante.id_usuario
            )
            if cita.estado == "Confirmada"
            and cita.horario.es_futuro()
        ]

        if not citas:

            Terminal.advertencia(
                "No tiene citas disponibles para reprogramar."
            )

            return

        TablaCitas.mostrar(citas)

        id_cita = Terminal.solicitar(
            "Código de la cita: "
        ).upper()

        cita_elegida = None

        for cita in citas:

            if cita.id_cita == id_cita:
                cita_elegida = cita
                break

        if cita_elegida is None:
            raise ValueError("Cita no encontrada.")

        agenda = self.__gestor_servicios.obtener_agenda(
            cita_elegida.profesional.id_usuario
        )

        if agenda is None:
            raise ValueError("Agenda no encontrada.")

        horarios = agenda.obtener_disponibles()

        if not horarios:

            Terminal.advertencia(
                "No existen nuevos horarios disponibles."
            )

            return

        Terminal.encabezado(
            "NUEVOS HORARIOS DISPONIBLES"
        )

        filas = []

        for horario in horarios:

            filas.append([
                horario.id_horario,
                horario.fecha.strftime("%d/%m/%Y"),
                horario.hora_inicio.strftime("%H:%M"),
                horario.hora_fin.strftime("%H:%M")
            ])

        Terminal.tabla(
            ["ID", "Fecha", "Inicio", "Fin"],
            filas
        )

        id_horario = Terminal.solicitar(
            "Seleccione el nuevo horario: "
        ).upper()

        nuevo_horario = None

        for horario in horarios:

            if horario.id_horario == id_horario:

                nuevo_horario = horario
                break

        if nuevo_horario is None:
            raise ValueError("Horario no encontrado.")

        Terminal.encabezado(
            "CONFIRMAR REPROGRAMACIÓN"
        )

        anterior = cita_elegida.horario

        Terminal.tabla(
            ["Detalle", "Horario anterior", "Nuevo horario"],
            [
                [
                    "Fecha",
                    anterior.fecha.strftime("%d/%m/%Y"),
                    nuevo_horario.fecha.strftime("%d/%m/%Y")
                ],
                [
                    "Hora",
                    anterior.hora_inicio.strftime("%H:%M"),
                    nuevo_horario.hora_inicio.strftime("%H:%M")
                ]
            ]
        )

        confirmacion = Terminal.solicitar(
            "¿Confirmar reprogramación? (S/N): "
        ).upper()

        if confirmacion != "S":

            Terminal.informacion(
                "Reprogramación no realizada."
            )

            return

        cita_actualizada = (
            self.__gestor_citas.reprogramar_cita(
                id_cita,
                self.__estudiante,
                agenda,
                nuevo_horario
            )
        )

        Terminal.exito(
            "Cita reprogramada correctamente."
        )

        TablaCitas.mostrar([cita_actualizada])
