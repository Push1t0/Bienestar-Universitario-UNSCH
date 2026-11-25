
import hashlib
import secrets
import hmac
import json

from pathlib import Path


class GestorAutenticacion:

    def __init__(self, archivo=None):

        if archivo is None:

            self.__archivo = (
                Path(__file__).resolve().parent.parent
                / "datos"
                / "credenciales.json"
            )

        else:
            self.__archivo = Path(archivo)

        self.__credenciales = {}

        self.cargar()

    def __generar_hash(self, contrasena, salt):

        return hashlib.pbkdf2_hmac(
            "sha256",
            contrasena.encode("utf-8"),
            bytes.fromhex(salt),
            600000
        ).hex()

    def tiene_credenciales(self, id_usuario):

        return id_usuario in self.__credenciales

    def registrar_credenciales(self, id_usuario, contrasena):

        if self.tiene_credenciales(id_usuario):
            raise ValueError("El usuario ya tiene credenciales.")

        if len(contrasena) < 8:
            raise ValueError(
                "La contraseña debe tener al menos 8 caracteres."
            )

        salt = secrets.token_hex(16)

        hash_contrasena = self.__generar_hash(
            contrasena,
            salt
        )

        self.__credenciales[id_usuario] = {
            "salt": salt,
            "hash": hash_contrasena
        }

        self.guardar()

    def autenticar(self, id_usuario, contrasena):

        registro = self.__credenciales.get(id_usuario)

        if registro is None:
            return False

        hash_ingresado = self.__generar_hash(
            contrasena,
            registro["salt"]
        )

        return hmac.compare_digest(
            hash_ingresado,
            registro["hash"]
        )

    def cambiar_contrasena(self, id_usuario,
                           contrasena_actual,
                           nueva_contrasena):

        if not self.autenticar(
            id_usuario,
            contrasena_actual
        ):
            raise ValueError("Contraseña actual incorrecta.")

        if len(nueva_contrasena) < 8:
            raise ValueError(
                "La contraseña debe tener al menos 8 caracteres."
            )

        salt = secrets.token_hex(16)

        self.__credenciales[id_usuario] = {
            "salt": salt,
            "hash": self.__generar_hash(
                nueva_contrasena,
                salt
            )
        }

        self.guardar()

    def guardar(self):

        self.__archivo.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        temporal = self.__archivo.with_suffix(".tmp")

        with open(temporal, "w", encoding="utf-8") as archivo:

            json.dump(
                self.__credenciales,
                archivo,
                indent=4
            )

        temporal.replace(self.__archivo)

    def cargar(self):

        if self.__archivo.exists():

            with open(
                self.__archivo,
                "r",
                encoding="utf-8"
            ) as archivo:

                self.__credenciales = json.load(archivo)
