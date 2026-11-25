from utilidades.terminal import Terminal
from modelos.usuario import Usuario


class Estudiante(Usuario):

    def __init__(self, id_usuario, nombre, apellido,
                 correo, codigo, escuela_profesional):

        self.validar_id(id_usuario, "E")

        super().__init__(id_usuario, nombre, apellido, correo)

        self.__codigo = codigo
        self.__escuela_profesional = escuela_profesional

    @property
    def codigo(self):
        return self.__codigo

    @property
    def escuela_profesional(self):
        return self.__escuela_profesional

    def obtener_rol(self):
        return "Estudiante"

    def mostrar_datos(self):
        super().mostrar_datos()
        print(f"Código: {self.codigo}")
        print(f"Escuela: {self.escuela_profesional}")
 
    def mostrar_menu(self):

        Terminal.encabezado(
            "PANEL DEL ESTUDIANTE",
            "Bienestar Universitario UNSCH"
        )

        print(f"Estudiante : {self.nombre} {self.apellido}")
        print(f"Código     : {self.codigo}")
        print(f"Escuela    : {self.escuela_profesional}")

        Terminal.linea("-")

        Terminal.opcion(1, "Consultar servicios")
        Terminal.opcion(2, "Consultar horarios")
        Terminal.opcion(3, "Reservar cita")
        Terminal.opcion(4, "Consultar mis citas")
        Terminal.opcion(5, "Cancelar cita")
        Terminal.opcion(6, "Cambiar contraseña")
        Terminal.opcion(7, "Reprogramar cita")
        Terminal.opcion(0, "Cerrar sesión")

        Terminal.linea()


