
import unittest

from datetime import date, time, timedelta

from modelos.estudiante import Estudiante
from modelos.profesional import Profesional
from modelos.servicio import Servicio
from modelos.agenda import Agenda

from gestores.gestor_citas import GestorCitas


class TestCitas(unittest.TestCase):

    def setUp(self):

        self.gestor = GestorCitas()

        self.estudiante = Estudiante(
            "U001", "Juan", "Pérez",
            "juan@unsch.edu.pe",
            "20260001",
            "Ingeniería de Sistemas"
        )

        self.otro_estudiante = Estudiante(
            "U004", "Ana", "Torres",
            "ana@unsch.edu.pe",
            "20260002",
            "Enfermería"
        )

        self.profesional = Profesional(
            "U002", "María", "García",
            "maria@unsch.edu.pe",
            "Psicología",
            "PRO001"
        )

        self.servicio = Servicio(
            "SER001",
            "Psicología",
            "Orientación psicológica"
        )

        self.servicio.agregar_profesional(
            self.profesional
        )

        self.agenda = Agenda(self.profesional)

        fecha = date.today() + timedelta(days=1)

        self.horario = self.agenda.agregar_horario(
            "HOR001",
            fecha,
            time(8, 0),
            time(8, 30)
        )

        self.horario2 = self.agenda.agregar_horario(
            "HOR002",
            fecha,
            time(8, 30),
            time(9, 0)
        )

    def crear_cita(self):

        return self.gestor.reservar_cita(
            self.estudiante,
            self.servicio,
            self.agenda,
            self.horario
        )

    def test_reservar_cita(self):

        cita = self.crear_cita()

        self.assertEqual(cita.estado, "Confirmada")

        self.assertFalse(self.horario.disponible)

    def test_reserva_duplicada(self):

        self.crear_cita()

        with self.assertRaises(ValueError):

            self.crear_cita()

    def test_otro_estudiante_horario_ocupado(self):

        self.crear_cita()

        with self.assertRaises(ValueError):

            self.gestor.reservar_cita(
                self.otro_estudiante,
                self.servicio,
                self.agenda,
                self.horario
            )

    def test_cancelar_cita(self):

        cita = self.crear_cita()

        self.gestor.cancelar_cita(
            cita.id_cita,
            self.estudiante
        )

        self.assertEqual(cita.estado, "Cancelada")

        self.assertTrue(self.horario.disponible)

    def test_cancelar_cita_ajena(self):

        cita = self.crear_cita()

        with self.assertRaises(ValueError):

            self.gestor.cancelar_cita(
                cita.id_cita,
                self.otro_estudiante
            )

    def test_servicio_inactivo(self):

        self.servicio.desactivar()

        with self.assertRaises(ValueError):

            self.crear_cita()

    def test_identificadores_unicos(self):

        cita1 = self.crear_cita()

        cita2 = self.gestor.reservar_cita(
            self.estudiante,
            self.servicio,
            self.agenda,
            self.horario2
        )

        self.assertNotEqual(
            cita1.id_cita,
            cita2.id_cita
        )

    def test_atender_cita_anticipadamente(self):

        cita = self.crear_cita()

        with self.assertRaises(ValueError):

            self.gestor.atender_cita(
                cita.id_cita,
                self.profesional
            )

    def test_consultar_historial(self):

        self.crear_cita()

        citas = self.gestor.obtener_citas_estudiante(
            self.estudiante.id_usuario
        )

        self.assertEqual(len(citas), 1)

    def test_reservar_horario_liberado(self):

        cita = self.crear_cita()

        self.gestor.cancelar_cita(
            cita.id_cita,
            self.estudiante
        )

        nueva_cita = self.gestor.reservar_cita(
            self.otro_estudiante,
            self.servicio,
            self.agenda,
            self.horario
        )

        self.assertEqual(
            nueva_cita.estado,
            "Confirmada"
        )

        self.assertFalse(self.horario.disponible)


if __name__ == "__main__":
    unittest.main()
