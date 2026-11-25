
from utilidades.terminal import Terminal
from utilidades.tabla_citas import TablaCitas


class GeneradorReportes:

    def generar_reporte(self, citas):

        Terminal.encabezado(
            "REPORTE GENERAL DE BIENESTAR",
            "Estadísticas de citas"
        )

        total = len(citas)

        confirmadas = 0
        canceladas = 0
        atendidas = 0
        inasistencias = 0

        for cita in citas:

            if cita.estado == "Confirmada":
                confirmadas += 1

            elif cita.estado == "Cancelada":
                canceladas += 1

            elif cita.estado == "Atendida":
                atendidas += 1

            elif cita.estado == "No asistió":
                inasistencias += 1

        Terminal.tabla(
            ["Indicador", "Cantidad"],
            [
                ["Total de citas", total],
                ["Confirmadas", confirmadas],
                ["Canceladas", canceladas],
                ["Atendidas", atendidas],
                ["Inasistencias", inasistencias]
            ]
        )

        if total > 0:

            porcentaje_atencion = atendidas / total * 100

            porcentaje_cancelacion = canceladas / total * 100

            Terminal.informacion(
                f"Citas atendidas: {porcentaje_atencion:.2f}%"
            )

            Terminal.informacion(
                f"Citas canceladas: {porcentaje_cancelacion:.2f}%"
            )

        self.reporte_por_servicio(citas)

        Terminal.encabezado(
            "DETALLE GENERAL DE CITAS"
        )

        TablaCitas.mostrar(citas)

    def reporte_por_servicio(self, citas):

        Terminal.encabezado(
            "ESTADÍSTICAS POR SERVICIO"
        )

        servicios = {}

        for cita in citas:

            nombre = cita.servicio.nombre

            if nombre not in servicios:
                servicios[nombre] = 0

            servicios[nombre] += 1

        if not servicios:

            Terminal.advertencia(
                "No existen datos para generar estadísticas."
            )

            return

        filas = []

        for nombre, cantidad in servicios.items():

            filas.append([
                nombre,
                cantidad
            ])

        Terminal.tabla(
            ["Servicio", "Citas registradas"],
            filas
        )
