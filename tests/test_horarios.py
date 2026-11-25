
import unittest

from datetime import date, time, timedelta

from modelos.horario import Horario
from modelos.agenda import Agenda
from modelos.profesional import Profesional


class TestHorarios(unittest.TestCase):

    def setUp(self):

        self.fecha = date.today() + timedelta(days=1)

        self.profesional = Profesional(
            "U002", "María", "García",
            "maria@unsch.edu.pe",
            "Psicología",
            "PRO001"
        )

        self.agenda = Agenda(self.profesional)

        self.horario = self.agenda.agregar_horario(
            "HOR001",
            self.fecha,
            time(8, 0),
            time(8, 30)
        )

    def test_horario_disponible(self):

        self.assertTrue(self.horario.disponible)

    def test_reservar_horario(self):

        self.horario.reservar()

        self.assertFalse(self.horario.disponible)

    def test_reservar_horario_ocupado(self):

        self.horario.reservar()

        with self.assertRaises(ValueError):

            self.horario.reservar()

    def test_liberar_horario(self):

        self.horario.reservar()

        self.horario.liberar()

        self.assertTrue(self.horario.disponible)

    def test_horas_invalidas(self):

        with self.assertRaises(ValueError):

            Horario(
                "HOR002",
                self.fecha,
                time(10, 0),
                time(9, 0)
            )

    def test_horario_pasado(self):

        ayer = date.today() - timedelta(days=1)

        horario = Horario(
            "HOR002",
            ayer,
            time(8, 0),
            time(8, 30)
        )

        with self.assertRaises(ValueError):

            horario.reservar()

    def test_horarios_superpuestos(self):

        with self.assertRaises(ValueError):

            self.agenda.agregar_horario(
                "HOR002",
                self.fecha,
                time(8, 15),
                time(8, 45)
            )

    def test_horarios_consecutivos(self):

        self.agenda.agregar_horario(
            "HOR002",
            self.fecha,
            time(8, 30),
            time(9, 0)
        )

        self.assertEqual(
            len(self.agenda.horarios), 2
        )

    def test_composicion(self):

        self.assertIsInstance(
            self.agenda.horarios[0],
            Horario
        )

        self.assertIs(
            self.agenda.horarios[0],
            self.horario
        )


if __name__ == "__main__":
    unittest.main()
