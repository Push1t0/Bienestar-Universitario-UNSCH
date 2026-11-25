
from utilidades.terminal import Terminal


class TablaCitas:

    @staticmethod
    def mostrar(citas):

        if not citas:
            Terminal.advertencia(
                "No existen citas registradas."
            )
            return

        encabezados = [
            "Código",
            "Estudiante",
            "Servicio",
            "Profesional",
            "Fecha",
            "Hora",
            "Estado"
        ]

        filas = []

        for cita in citas:

            filas.append([
                cita.id_cita,
                f"{cita.estudiante.nombre} {cita.estudiante.apellido}",
                cita.servicio.nombre,
                f"{cita.profesional.nombre} {cita.profesional.apellido}",
                cita.horario.fecha.strftime("%d/%m/%Y"),
                cita.horario.hora_inicio.strftime("%H:%M"),
                cita.estado
            ])

        Terminal.tabla(encabezados, filas)

        Terminal.informacion(
            f"Total de citas: {len(citas)}"
        )
