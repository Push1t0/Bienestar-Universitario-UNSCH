
import json

from pathlib import Path
from datetime import date, time

from modelos.estudiante import Estudiante
from modelos.profesional import Profesional
from modelos.administrador import Administrador
from modelos.servicio import Servicio


class GestorPersistencia:

    def __init__(self, archivo=None):

        if archivo is None:

            self.__archivo = (
                Path(__file__).resolve().parent.parent
                / "datos"
                / "sistema.json"
            )

        else:
            self.__archivo = Path(archivo)

    def existe_archivo(self):
        return self.__archivo.exists()

    def guardar(self, gestor_usuarios,
                gestor_servicios, gestor_citas):

        datos = {
            "usuarios": [],
            "servicios": [],
            "horarios": [],
            "citas": []
        }

        # Guardar usuarios

        for usuario in gestor_usuarios.usuarios:

            registro = {
                "id_usuario": usuario.id_usuario,
                "nombre": usuario.nombre,
                "apellido": usuario.apellido,
                "correo": usuario.correo,
                "rol": usuario.obtener_rol()
            }

            if isinstance(usuario, Estudiante):

                registro["codigo"] = usuario.codigo

                registro["escuela_profesional"] = (
                    usuario.escuela_profesional
                )

            elif isinstance(usuario, Profesional):

                registro["especialidad"] = (
                    usuario.especialidad
                )

                registro["codigo_profesional"] = (
                    usuario.codigo_profesional
                )

            elif isinstance(usuario, Administrador):

                registro["cargo"] = usuario.cargo

            datos["usuarios"].append(registro)

        # Guardar servicios

        for servicio in gestor_servicios.servicios:

            datos["servicios"].append({
                "id_servicio": servicio.id_servicio,
                "nombre": servicio.nombre,
                "descripcion": servicio.descripcion,
                "activo": servicio.activo,
                "profesionales": [
                    profesional.id_usuario
                    for profesional in servicio.profesionales
                ]
            })

        # Guardar horarios

        for profesional in gestor_usuarios.obtener_profesionales():

            agenda = gestor_servicios.obtener_agenda(
                profesional.id_usuario
            )

            if agenda is None:
                continue

            for horario in agenda.horarios:

                datos["horarios"].append({
                    "id_horario": horario.id_horario,
                    "id_profesional": profesional.id_usuario,
                    "fecha": horario.fecha.isoformat(),
                    "hora_inicio": horario.hora_inicio.isoformat(),
                    "hora_fin": horario.hora_fin.isoformat()
                })

        # Guardar citas

        for cita in gestor_citas.citas:

            datos["citas"].append({
                "id_cita": cita.id_cita,
                "id_estudiante": cita.estudiante.id_usuario,
                "id_profesional": cita.profesional.id_usuario,
                "id_servicio": cita.servicio.id_servicio,
                "id_horario": cita.horario.id_horario,
                "estado": cita.estado
            })

        # Crear carpeta si no existe

        self.__archivo.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # Guardar primero en un archivo temporal

        temporal = self.__archivo.with_suffix(".tmp")

        with open(temporal, "w", encoding="utf-8") as archivo:

            json.dump(
                datos,
                archivo,
                indent=4,
                ensure_ascii=False
            )

        temporal.replace(self.__archivo)

        print("\nDatos guardados correctamente.")

    def cargar(self, gestor_usuarios,
               gestor_servicios, gestor_citas):

        with open(self.__archivo, "r", encoding="utf-8") as archivo:

            datos = json.load(archivo)

        # Recuperar usuarios

        for registro in datos["usuarios"]:

            rol = registro["rol"]

            if rol == "Estudiante":

                usuario = Estudiante(
                    registro["id_usuario"],
                    registro["nombre"],
                    registro["apellido"],
                    registro["correo"],
                    registro["codigo"],
                    registro["escuela_profesional"]
                )

            elif rol == "Profesional":

                usuario = Profesional(
                    registro["id_usuario"],
                    registro["nombre"],
                    registro["apellido"],
                    registro["correo"],
                    registro["especialidad"],
                    registro["codigo_profesional"]
                )

            elif rol == "Administrador":

                usuario = Administrador(
                    registro["id_usuario"],
                    registro["nombre"],
                    registro["apellido"],
                    registro["correo"],
                    registro["cargo"]
                )

            else:
                raise ValueError("Rol desconocido.")

            gestor_usuarios.registrar_usuario(usuario)

        # Recuperar servicios

        for registro in datos["servicios"]:

            servicio = Servicio(
                registro["id_servicio"],
                registro["nombre"],
                registro["descripcion"]
            )

            if not registro["activo"]:
                servicio.desactivar()

            gestor_servicios.registrar_servicio(servicio)

            for id_profesional in registro["profesionales"]:

                profesional = gestor_usuarios.buscar_usuario(
                    id_profesional
                )

                gestor_servicios.asignar_profesional(
                    servicio.id_servicio,
                    profesional
                )

        # Recuperar horarios

        for registro in datos["horarios"]:

            gestor_servicios.registrar_horario(
                registro["id_profesional"],
                registro["id_horario"],
                date.fromisoformat(registro["fecha"]),
                time.fromisoformat(registro["hora_inicio"]),
                time.fromisoformat(registro["hora_fin"])
            )

        # Recuperar citas

        for registro in datos["citas"]:

            estudiante = gestor_usuarios.buscar_usuario(
                registro["id_estudiante"]
            )

            servicio = gestor_servicios.buscar_servicio(
                registro["id_servicio"]
            )

            agenda = gestor_servicios.obtener_agenda(
                registro["id_profesional"]
            )

            if not isinstance(estudiante, Estudiante):
                raise ValueError("Estudiante no encontrado.")

            if servicio is None or agenda is None:
                raise ValueError("Servicio o agenda no encontrados.")

            horario_elegido = None

            for horario in agenda.horarios:

                if horario.id_horario == registro["id_horario"]:

                    horario_elegido = horario
                    break

            if horario_elegido is None:
                raise ValueError("Horario no encontrado.")

            gestor_citas.restaurar_cita(
                registro["id_cita"],
                estudiante,
                servicio,
                agenda,
                horario_elegido,
                registro["estado"]
            )

        print("\nDatos recuperados correctamente.")
