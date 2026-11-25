
from getpass import getpass


class MenuCuenta:

    def __init__(self, usuario, autenticacion):

        self.__usuario = usuario
        self.__autenticacion = autenticacion

    def cambiar_contrasena(self):

        print("\n===== CAMBIAR CONTRASEÑA =====")

        actual = getpass("Contraseña actual: ")

        nueva = getpass("Nueva contraseña: ")

        confirmacion = getpass(
            "Confirmar nueva contraseña: "
        )

        if nueva != confirmacion:
            raise ValueError("Las contraseñas no coinciden.")

        if actual == nueva:
            raise ValueError(
                "La nueva contraseña debe ser diferente."
            )

        self.__autenticacion.cambiar_contrasena(
            self.__usuario.id_usuario,
            actual,
            nueva
        )

        print("\nContraseña actualizada correctamente.")
