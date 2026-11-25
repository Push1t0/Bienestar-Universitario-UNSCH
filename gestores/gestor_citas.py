
from modelos.cita import Cita
from modelos.estudiante import Estudiante
from utilidades.terminal import Terminal
from utilidades.tabla_citas import TablaCitas

class GestorCitas:

    def __init__(self):
        self.__citas = []
        self.__contador = 1

    @property
    def citas(self):
        return tuple(self.__citas)

    def reservar_cita(self, estudiante, servicio,
                      agenda, horario):

        if not isinstance(estudiante, Estudiante):
            raise TypeError(
                "Solo los estudiantes pueden reservar citas."
            )

        for cita in self.__citas:

            if cita.estudiante.id_usuario != estudiante.id_usuario:
                continue

            if cita.estado != "Confirmada":
                continue

            if cita.horario.fecha == horario.fecha:

                if (horario.hora_inicio < cita.horario.hora_fin
                        and horario.hora_fin > cita.horario.hora_inicio):

                    raise ValueError(
                        "El estudiante ya tiene una cita "
                        "en ese horario."
                    )

        id_cita = f"CIT{self.__contador:04d}"

        nueva_cita = Cita(
            id_cita,
            estudiante,
            servicio,
            agenda,
            horario
        )

        self.__citas.append(nueva_cita)
        self.__contador += 1

        return nueva_cita

    def buscar_cita(self, id_cita):

        for cita in self.__citas:
            if cita.id_cita == id_cita:
                return cita

        return None

    def cancelar_cita(self, id_cita, estudiante):

        cita = self.buscar_cita(id_cita)

        if cita is None:
            raise ValueError("La cita no existe.")

        if cita.estudiante.id_usuario != estudiante.id_usuario:
            raise ValueError("La cita no pertenece al estudiante.")

        cita.cancelar()

    def reprogramar_cita(self, id_cita, estudiante,
                         agenda, nuevo_horario):

        if not isinstance(estudiante, Estudiante):
            raise TypeError(
                "Solo los estudiantes pueden reprogramar citas."
            )

        cita = self.buscar_cita(id_cita)

        if cita is None:
            raise ValueError("La cita no existe.")

        if cita.estudiante.id_usuario != estudiante.id_usuario:
            raise ValueError(
                "La cita no pertenece al estudiante."
            )

        # Verificar citas simultáneas

        for otra_cita in self.__citas:

            if otra_cita.id_cita == id_cita:
                continue

            if otra_cita.estudiante.id_usuario != estudiante.id_usuario:
                continue

            if otra_cita.estado != "Confirmada":
                continue

            if otra_cita.horario.fecha == nuevo_horario.fecha:

                if (
                    nuevo_horario.hora_inicio < otra_cita.horario.hora_fin
                    and nuevo_horario.hora_fin > otra_cita.horario.hora_inicio
                ):

                    raise ValueError(
                        "El estudiante ya tiene otra cita "
                        "en ese horario."
                    )

        cita.reprogramar(
            agenda,
            nuevo_horario
        )

        return cita

    def atender_cita(self, id_cita, profesional):

        cita = self.buscar_cita(id_cita)

        if cita is None:
            raise ValueError("La cita no existe.")

        if cita.profesional.id_usuario != profesional.id_usuario:
            raise ValueError("La cita no pertenece al profesional.")

        cita.atender()

    def registrar_inasistencia(self, id_cita, profesional):

        cita = self.buscar_cita(id_cita)

        if cita is None:
            raise ValueError("La cita no existe.")

        if cita.profesional.id_usuario != profesional.id_usuario:
            raise ValueError("La cita no pertenece al profesional.")

        cita.registrar_inasistencia()

    def obtener_citas_estudiante(self, id_estudiante):

        return [
            cita for cita in self.__citas
            if cita.estudiante.id_usuario == id_estudiante
        ]

    def obtener_citas_profesional(self, id_profesional):

        return [
            cita for cita in self.__citas
            if cita.profesional.id_usuario == id_profesional
        ]
 
    def mostrar_citas(self):

        Terminal.encabezado(
            "REGISTRO GENERAL DE CITAS"
        )

        TablaCitas.mostrar(self.__citas)

    def restaurar_cita(self, id_cita, estudiante,
                       servicio, agenda, horario, estado):

        if self.buscar_cita(id_cita) is not None:
            raise ValueError("La cita ya existe.")

        numero = int(id_cita.removeprefix("CIT"))

        cita = Cita.restaurar(
            id_cita,
            estudiante,
            servicio,
            agenda,
            horario,
            estado
        )

        self.__citas.append(cita)

        self.__contador = max(
            self.__contador,
            numero + 1
        )

        return cita
