
from modelos.usuario import Usuario
from modelos.estudiante import Estudiante
from modelos.profesional import Profesional
from modelos.administrador import Administrador


class GestorUsuarios:

    def __init__(self):
        self.__usuarios = []

    @property
    def usuarios(self):
        return tuple(self.__usuarios)

    def registrar_usuario(self, usuario):

        if not isinstance(usuario, Usuario):
            raise TypeError("El objeto debe ser un usuario.")

        for registrado in self.__usuarios:

            if registrado.id_usuario == usuario.id_usuario:
                raise ValueError("El ID del usuario ya existe.")

            if registrado.correo.lower() == usuario.correo.lower():
                raise ValueError("El correo ya está registrado.")

            if isinstance(usuario, Estudiante):
                if isinstance(registrado, Estudiante):
                    if registrado.codigo == usuario.codigo:
                        raise ValueError(
                            "El código universitario ya existe."
                        )

            if isinstance(usuario, Profesional):
                if isinstance(registrado, Profesional):
                    if registrado.codigo_profesional == usuario.codigo_profesional:
                        raise ValueError(
                            "El código profesional ya existe."
                        )

        self.__usuarios.append(usuario)

    def buscar_usuario(self, id_usuario):

        for usuario in self.__usuarios:
            if usuario.id_usuario == id_usuario:
                return usuario

        return None

    def obtener_estudiantes(self):

        return [
            usuario for usuario in self.__usuarios
            if isinstance(usuario, Estudiante)
        ]

    def obtener_profesionales(self):

        return [
            usuario for usuario in self.__usuarios
            if isinstance(usuario, Profesional)
        ]

    def obtener_administradores(self):

        return [
            usuario for usuario in self.__usuarios
            if isinstance(usuario, Administrador)
        ]

    def mostrar_usuarios(self):

        print("\n===== USUARIOS REGISTRADOS =====")

        if not self.__usuarios:
            print("No existen usuarios registrados.")
            return

        for usuario in self.__usuarios:
            usuario.mostrar_datos()
            print("----------------------------")
