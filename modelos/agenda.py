from utilidades.terminal import Terminal
from modelos.horario import Horario

class Agenda:

    def __init__(self, profesional):
        self.__profesional = profesional
        self.__horarios = []

    @property
    def profesional(self):
        return self.__profesional

    @property
    def horarios(self):
        return tuple(self.__horarios)

    def agregar_horario(self, id_horario, fecha,
                        hora_inicio, hora_fin):

        nuevo_horario = Horario(
            id_horario,
            fecha,
            hora_inicio,
            hora_fin
        )

        for horario in self.__horarios:

            if horario.id_horario == id_horario:
                raise ValueError("El ID del horario ya existe.")

            if horario.fecha == fecha:

                if (hora_inicio < horario.hora_fin
                        and hora_fin > horario.hora_inicio):

                    raise ValueError(
                        "El horario coincide con otro registrado."
                    )

        self.__horarios.append(nuevo_horario)

        return nuevo_horario

    def obtener_disponibles(self):
        return [
            horario for horario in self.__horarios
            if horario.disponible and horario.es_futuro()
        ]
  
    def mostrar_agenda(self):

        Terminal.encabezado(
            "AGENDA DE ATENCIÓN",
            f"{self.profesional.nombre} "
            f"{self.profesional.apellido}"
        )

        if not self.__horarios:

            Terminal.advertencia(
                "No existen horarios registrados."
            )

            return

        filas = []

        for horario in self.__horarios:

            if not horario.es_futuro():
                estado = "Finalizado"

            elif horario.disponible:
                estado = "Disponible"

            else:
                estado = "Ocupado"

            filas.append([
                horario.id_horario,
                horario.fecha.strftime("%d/%m/%Y"),
                horario.hora_inicio.strftime("%H:%M"),
                horario.hora_fin.strftime("%H:%M"),
                estado
            ])

        Terminal.tabla(
            ["ID", "Fecha", "Inicio", "Fin", "Estado"],
            filas
        )

        Terminal.informacion(
            f"Total de horarios: {len(self.__horarios)}"
        )

        Terminal.informacion(
            f"Disponibles: {len(self.obtener_disponibles())}"
        )
