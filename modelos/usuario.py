import re
from abc import ABC, abstractmethod

class Usuario(ABC):

    def __init__(self, id_usuario, nombre, apellido, correo):
        self.__id_usuario = id_usuario
        self.__nombre = nombre
        self.__apellido = apellido
        self.__correo = correo

    @property
    def id_usuario(self):
        return self.__id_usuario

    @property
    def nombre(self):
        return self.__nombre

    @property
    def apellido(self):
        return self.__apellido

    @property
    def correo(self):
        return self.__correo

    def mostrar_datos(self):
        print(f"ID: {self.id_usuario}")
        print(f"Nombre: {self.nombre} {self.apellido}")
        print(f"Correo: {self.correo}")
        print(f"Rol: {self.obtener_rol()}")

    @abstractmethod
    def obtener_rol(self):
        pass

    @abstractmethod
    def mostrar_menu(self):
        pass

    @staticmethod
    def validar_id(id_usuario, prefijo):

        patron = rf"{prefijo}[0-9]{{3,}}"

        if not isinstance(id_usuario, str):
            raise ValueError("El ID debe ser una cadena de texto.")

        if not re.fullmatch(patron, id_usuario):
            raise ValueError(
                f"El ID debe comenzar con '{prefijo}' "
                f"seguido de al menos tres dígitos. "
                f"Ejemplo: {prefijo}001"
            )
