from utilidades.terminal import Terminal
from modelos.usuario import Usuario


class Profesional(Usuario):

    def __init__(self, id_usuario, nombre, apellido,
                 correo, especialidad, codigo_profesional):

        self.validar_id(id_usuario, "P")

        super().__init__(id_usuario, nombre, apellido, correo)

        self.__especialidad = especialidad
        self.__codigo_profesional = codigo_profesional

    @property
    def especialidad(self):
        return self.__especialidad

    @property
    def codigo_profesional(self):
        return self.__codigo_profesional

    def obtener_rol(self):
        return "Profesional"

    def mostrar_datos(self):
        super().mostrar_datos()
        print(f"Especialidad: {self.especialidad}")
        print(f"Código profesional: {self.codigo_profesional}")

    def mostrar_menu(self):

        Terminal.encabezado(
            "PANEL DEL PROFESIONAL",
            "Bienestar Universitario UNSCH"
        )

        print(f"Profesional  : {self.nombre} {self.apellido}")
        print(f"Especialidad : {self.especialidad}")
        print(f"Código       : {self.codigo_profesional}")

        Terminal.linea("-")

        Terminal.opcion(1, "Consultar agenda")
        Terminal.opcion(2, "Consultar citas asignadas")
        Terminal.opcion(3, "Registrar atención")
        Terminal.opcion(4, "Registrar inasistencia")
        Terminal.opcion(5, "Cambiar contraseña")
        Terminal.opcion(0, "Cerrar sesión")

        Terminal.linea()

