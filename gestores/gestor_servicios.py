
from modelos.servicio import Servicio
from modelos.profesional import Profesional
from modelos.agenda import Agenda


class GestorServicios:

    def __init__(self):
        self.__servicios = []
        self.__agendas = {}

    @property
    def servicios(self):
        return tuple(self.__servicios)

    def registrar_servicio(self, servicio):

        if not isinstance(servicio, Servicio):
            raise TypeError("El objeto debe ser un servicio.")

        for registrado in self.__servicios:

            if registrado.id_servicio == servicio.id_servicio:
                raise ValueError("El ID del servicio ya existe.")

            if registrado.nombre.lower() == servicio.nombre.lower():
                raise ValueError("El servicio ya está registrado.")

        self.__servicios.append(servicio)

    def buscar_servicio(self, id_servicio):

        for servicio in self.__servicios:
            if servicio.id_servicio == id_servicio:
                return servicio

        return None

    def asignar_profesional(self, id_servicio, profesional):

        servicio = self.buscar_servicio(id_servicio)

        if servicio is None:
            raise ValueError("El servicio no existe.")

        if not isinstance(profesional, Profesional):
            raise TypeError("El usuario no es un profesional.")

        servicio.agregar_profesional(profesional)

        if profesional.id_usuario not in self.__agendas:

            self.__agendas[profesional.id_usuario] = Agenda(
                profesional
            )

    def obtener_agenda(self, id_profesional):

        return self.__agendas.get(id_profesional)

    def registrar_horario(self, id_profesional,
                          id_horario, fecha,
                          hora_inicio, hora_fin):

        agenda = self.obtener_agenda(id_profesional)

        if agenda is None:
            raise ValueError("El profesional no tiene una agenda.")

        for agenda_registrada in self.__agendas.values():
            for horario in agenda_registrada.horarios:

                if horario.id_horario == id_horario:
                    raise ValueError("El ID del horario ya existe.")

        return agenda.agregar_horario(
            id_horario,
            fecha,
            hora_inicio,
            hora_fin
        )

    def obtener_servicios_activos(self):

        return [
            servicio for servicio in self.__servicios
            if servicio.activo
        ]

    def mostrar_servicios(self):

        print("\n===== SERVICIOS DISPONIBLES =====")

        servicios = self.obtener_servicios_activos()

        if not servicios:
            print("No existen servicios disponibles.")
            return

        for servicio in servicios:
            servicio.mostrar_datos()
            print("----------------------------")
