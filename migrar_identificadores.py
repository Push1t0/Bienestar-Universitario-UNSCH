
import json
import re

from pathlib import Path


class MigradorIdentificadores:

    PREFIJOS = {
        "Estudiante": "E",
        "Profesional": "P",
        "Administrador": "A"
    }

    def __init__(self):

        carpeta = Path(__file__).resolve().parent / "datos"

        self.__archivo_sistema = carpeta / "sistema.json"

        self.__archivo_credenciales = (
            carpeta / "credenciales.json"
        )

        self.__equivalencias = {}

    def leer_json(self, archivo):

        with open(archivo, "r", encoding="utf-8") as contenido:
            return json.load(contenido)

    def preparar_json(self, archivo, datos):

        temporal = archivo.with_suffix(".tmp")

        with open(temporal, "w", encoding="utf-8") as contenido:

            json.dump(
                datos,
                contenido,
                indent=4,
                ensure_ascii=False
            )

        return temporal

    def generar_identificadores(self, usuarios):

        self.__equivalencias.clear()

        contadores = {
            "Estudiante": 1,
            "Profesional": 1,
            "Administrador": 1
        }

        utilizados = set()
        anteriores = set()

        # Conservar los ID que ya tienen el formato correcto.

        for usuario in usuarios:

            anterior = usuario["id_usuario"]
            rol = usuario["rol"]

            if anterior in anteriores:
                raise ValueError("Existen ID duplicados.")

            anteriores.add(anterior)

            if rol not in self.PREFIJOS:
                raise ValueError(f"Rol desconocido: {rol}")

            prefijo = self.PREFIJOS[rol]

            if re.fullmatch(
                rf"{prefijo}[0-9]{{3,}}", anterior
            ):

                self.__equivalencias[anterior] = anterior

                utilizados.add(anterior)

        # Generar los nuevos ID.

        for usuario in usuarios:

            anterior = usuario["id_usuario"]
            rol = usuario["rol"]

            if anterior in self.__equivalencias:
                continue

            prefijo = self.PREFIJOS[rol]

            while True:

                numero = contadores[rol]

                nuevo = f"{prefijo}{numero:03d}"

                contadores[rol] += 1

                if nuevo not in utilizados:
                    break

            self.__equivalencias[anterior] = nuevo

            utilizados.add(nuevo)

    def convertir_id(self, id_anterior):

        if id_anterior not in self.__equivalencias:

            raise ValueError(
                f"Referencia desconocida: {id_anterior}"
            )

        return self.__equivalencias[id_anterior]

    def migrar_sistema(self, sistema):

        # Actualizar usuarios.

        for usuario in sistema["usuarios"]:

            usuario["id_usuario"] = self.convertir_id(
                usuario["id_usuario"]
            )

        # Actualizar profesionales de cada servicio.

        for servicio in sistema["servicios"]:

            servicio["profesionales"] = [
                self.convertir_id(id_profesional)
                for id_profesional in servicio["profesionales"]
            ]

        # Actualizar horarios.

        for horario in sistema["horarios"]:

            horario["id_profesional"] = self.convertir_id(
                horario["id_profesional"]
            )

        # Actualizar citas.

        for cita in sistema["citas"]:

            cita["id_estudiante"] = self.convertir_id(
                cita["id_estudiante"]
            )

            cita["id_profesional"] = self.convertir_id(
                cita["id_profesional"]
            )

    def migrar_credenciales(self, credenciales):

        nuevas_credenciales = {}

        for id_anterior, registro in credenciales.items():

            # Ignorar la cuenta ficticia de prueba PRUEBA001.

            if id_anterior not in self.__equivalencias:

                print(
                    f"Credencial sin usuario omitida: "
                    f"{id_anterior}"
                )

                continue

            nuevo_id = self.convertir_id(id_anterior)

            nuevas_credenciales[nuevo_id] = registro

        return nuevas_credenciales

    def ejecutar(self):

        sistema = self.leer_json(
            self.__archivo_sistema
        )

        credenciales = self.leer_json(
            self.__archivo_credenciales
        )

        self.generar_identificadores(
            sistema["usuarios"]
        )

        self.migrar_sistema(sistema)

        nuevas_credenciales = self.migrar_credenciales(
            credenciales
        )

        temporal_sistema = self.preparar_json(
            self.__archivo_sistema,
            sistema
        )

        temporal_credenciales = self.preparar_json(
            self.__archivo_credenciales,
            nuevas_credenciales
        )

        temporal_sistema.replace(
            self.__archivo_sistema
        )

        temporal_credenciales.replace(
            self.__archivo_credenciales
        )

        print("\n===== MIGRACIÓN DE IDENTIFICADORES =====\n")

        for anterior, nuevo in self.__equivalencias.items():

            print(f"{anterior} -> {nuevo}")

        print("\nMigración realizada correctamente.")
        print("Las contraseñas y citas se han conservado.")


if __name__ == "__main__":

    migrador = MigradorIdentificadores()

    try:
        migrador.ejecutar()

    except (OSError, ValueError, KeyError, TypeError) as error:

        print(f"\nError durante la migración: {error}")

        print("Verifique los archivos de respaldo.")
