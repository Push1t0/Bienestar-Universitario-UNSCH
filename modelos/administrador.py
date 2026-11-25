from utilidades.terminal import Terminal
from modelos.usuario import Usuario
from gestores.generador_reportes import GeneradorReportes


class Administrador(Usuario, GeneradorReportes):
 
    def __init__(self, id_usuario, nombre, apellido,
                 correo, cargo):

        self.validar_id(id_usuario, "A")

        super().__init__(id_usuario, nombre, apellido, correo)

        self.__cargo = cargo
        
    @property
    def cargo(self):
        return self.__cargo

    def obtener_rol(self):
        return "Administrador"

    def mostrar_datos(self):
        super().mostrar_datos()
        print(f"Cargo: {self.cargo}")

    def mostrar_menu(self):

        Terminal.encabezado(
            "PANEL DE ADMINISTRACIÓN",
            "Bienestar Universitario UNSCH"
        )

        print(f"Administrador : {self.nombre} {self.apellido}")
        print(f"Cargo         : {self.cargo}")

        Terminal.linea("-")

        Terminal.opcion(1, "Registrar estudiante")
        Terminal.opcion(2, "Registrar profesional")
        Terminal.opcion(3, "Registrar servicio")
        Terminal.opcion(4, "Gestionar horarios")
        Terminal.opcion(5, "Consultar citas")
        Terminal.opcion(6, "Generar reportes")
        Terminal.opcion(7, "Gestionar credenciales")
        Terminal.opcion(8, "Cambiar contraseña")
        Terminal.opcion(0, "Cerrar sesión")

        Terminal.linea()
