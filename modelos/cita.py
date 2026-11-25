
class Cita:

    def __init__(self, id_cita, estudiante,
                 servicio, agenda, horario):

        if not servicio.activo:
            raise ValueError("El servicio está inactivo.")

        if agenda.profesional not in servicio.profesionales:
            raise ValueError(
                "El profesional no pertenece al servicio."
            )

        if horario not in agenda.horarios:
            raise ValueError(
                "El horario no pertenece a la agenda."
            )

        horario.reservar()

        self.__id_cita = id_cita
        self.__estudiante = estudiante
        self.__servicio = servicio
        self.__profesional = agenda.profesional
        self.__horario = horario
        self.__estado = "Confirmada"

    @property
    def id_cita(self):
        return self.__id_cita

    @property
    def estudiante(self):
        return self.__estudiante

    @property
    def profesional(self):
        return self.__profesional

    @property
    def servicio(self):
        return self.__servicio

    @property
    def horario(self):
        return self.__horario

    @property
    def estado(self):
        return self.__estado

    def cancelar(self):

        if self.__estado != "Confirmada":
            raise ValueError("La cita no puede cancelarse.")

        self.__estado = "Cancelada"
        self.__horario.liberar()

    def atender(self):

        if self.__estado != "Confirmada":
            raise ValueError("La cita no puede atenderse.")

        if self.horario.es_futuro():
            raise ValueError("La cita todavía no ha iniciado.")

        self.__estado = "Atendida"

    def registrar_inasistencia(self):

        if self.__estado != "Confirmada":
            raise ValueError("Operación no permitida.")

        if self.horario.es_futuro():
            raise ValueError("La cita todavía no ha iniciado.")

        self.__estado = "No asistió"

    def reprogramar(self, agenda, nuevo_horario):

        if self.__estado != "Confirmada":
            raise ValueError(
                "Solo se pueden reprogramar citas confirmadas."
            )

        if not self.__horario.es_futuro():
            raise ValueError(
                "La cita ya ha iniciado."
            )

        if agenda.profesional is not self.__profesional:
            raise ValueError(
                "El horario debe pertenecer al mismo profesional."
            )

        if nuevo_horario not in agenda.horarios:
            raise ValueError(
                "El horario no pertenece a la agenda."
            )

        if nuevo_horario is self.__horario:
            raise ValueError(
                "Debe seleccionar un horario diferente."
            )

        # Reservar primero el nuevo horario
        nuevo_horario.reservar()

        # Liberar el horario anterior
        self.__horario.liberar()

        # Actualizar la cita
        self.__horario = nuevo_horario

    def mostrar_datos(self):

        print(f"Código de cita: {self.id_cita}")

        print(
            f"Estudiante: {self.estudiante.nombre} "
            f"{self.estudiante.apellido}"
        )

        print(f"Servicio: {self.servicio.nombre}")

        print(
            f"Profesional: {self.profesional.nombre} "
            f"{self.profesional.apellido}"
        )

        print(
            f"Fecha: {self.horario.fecha.strftime('%d/%m/%Y')}"
        )

        print(
            f"Hora: {self.horario.hora_inicio.strftime('%H:%M')}"
        )

        print(f"Estado: {self.estado}")

    @classmethod
    def restaurar(cls, id_cita, estudiante,
                  servicio, agenda, horario, estado):

        estados_validos = (
            "Confirmada",
            "Cancelada",
            "Atendida",
            "No asistió"
        )

        if estado not in estados_validos:
            raise ValueError("Estado de cita inválido.")

        if agenda.profesional not in servicio.profesionales:
            raise ValueError("Profesional no asignado al servicio.")

        if horario not in agenda.horarios:
            raise ValueError("Horario no encontrado en la agenda.")

        cita = cls.__new__(cls)

        cita.__id_cita = id_cita
        cita.__estudiante = estudiante
        cita.__servicio = servicio
        cita.__profesional = agenda.profesional
        cita.__horario = horario
        cita.__estado = estado

        if estado != "Cancelada":

            if not horario.disponible:
                raise ValueError("Horario ocupado por otra cita.")

            horario.restaurar_ocupacion()

        return cita
