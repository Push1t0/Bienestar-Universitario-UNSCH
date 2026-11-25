
from datetime import datetime


class Horario:

    def __init__(self, id_horario, fecha, hora_inicio, hora_fin):

        if hora_inicio >= hora_fin:
            raise ValueError(
                "La hora de inicio debe ser menor a la hora de fin."
            )

        self.__id_horario = id_horario
        self.__fecha = fecha
        self.__hora_inicio = hora_inicio
        self.__hora_fin = hora_fin
        self.__disponible = True

    @property
    def id_horario(self):
        return self.__id_horario

    @property
    def fecha(self):
        return self.__fecha

    @property
    def hora_inicio(self):
        return self.__hora_inicio

    @property
    def hora_fin(self):
        return self.__hora_fin

    @property
    def disponible(self):
        return self.__disponible

    def es_futuro(self):
        inicio = datetime.combine(
            self.fecha, self.hora_inicio
        )

        return inicio > datetime.now()

    def reservar(self):

        if not self.__disponible:
            raise ValueError("El horario ya está ocupado.")

        if not self.es_futuro():
            raise ValueError("No se puede reservar un horario pasado.")

        self.__disponible = False

    def liberar(self):
        self.__disponible = True

    def mostrar_datos(self):
        print(f"ID del horario: {self.id_horario}")
        print(f"Fecha: {self.fecha.strftime('%d/%m/%Y')}")
        print(f"Inicio: {self.hora_inicio.strftime('%H:%M')}")
        print(f"Fin: {self.hora_fin.strftime('%H:%M')}")

        estado = (
            "Disponible"
            if self.disponible and self.es_futuro()
            else "No disponible"
        )

        print(f"Estado: {estado}")

    def restaurar_ocupacion(self):
        self.__disponible = False
