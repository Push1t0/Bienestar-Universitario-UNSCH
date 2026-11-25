
class Servicio:

    def __init__(self, id_servicio, nombre, descripcion):
        self.__id_servicio = id_servicio
        self.__nombre = nombre
        self.__descripcion = descripcion
        self.__activo = True
        self.__profesionales = []

    @property
    def id_servicio(self):
        return self.__id_servicio

    @property
    def nombre(self):
        return self.__nombre

    @property
    def descripcion(self):
        return self.__descripcion

    @property
    def activo(self):
        return self.__activo

    @property
    def profesionales(self):
        return tuple(self.__profesionales)

    def agregar_profesional(self, profesional):
        for registrado in self.__profesionales:
            if registrado.id_usuario == profesional.id_usuario:
                return False

        self.__profesionales.append(profesional)
        return True

    def activar(self):
        self.__activo = True

    def desactivar(self):
        self.__activo = False

    def mostrar_datos(self):
        print(f"ID del servicio: {self.id_servicio}")
        print(f"Servicio: {self.nombre}")
        print(f"Descripción: {self.descripcion}")
        print(f"Estado: {'Activo' if self.activo else 'Inactivo'}")
        print(f"Profesionales: {len(self.profesionales)}")
