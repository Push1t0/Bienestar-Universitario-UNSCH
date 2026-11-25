import unittest

from datetime import date, time, timedelta

from unittest.mock import patch
from modelos.estudiante import Estudiante
from modelos.profesional import Profesional
from modelos.servicio import Servicio
from modelos.agenda import Agenda

from gestores.gestor_citas import GestorCitas


class TestReprogramacion(unittest.TestCase):

    def setUp(self):

        self.gestor = GestorCitas()

        self.estudiante = Estudiante(
            "E001", "Juan", "Pérez",
            "juan@unsch.edu.pe",
            "20260001",
            "Ingeniería de Sistemas"
        )

        self.otro_estudiante = Estudiante(
            "E002", "Ana", "Torres",
            "ana@unsch.edu.pe",
            "20260002",
            "Enfermería"
        )

        self.profesional = Profesional(
            "P001", "María", "García",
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

        self.fecha = date.today() + timedelta(days=1)

        self.horario1 = self.agenda.agregar_horario(
            "HOR001",
            self.fecha,
            time(8, 0),
            time(8, 30)
        )

        self.horario2 = self.agenda.agregar_horario(
            "HOR002",
            self.fecha,
            time(8, 30),
            time(9, 0)
        )

        self.horario3 = self.agenda.agregar_horario(
            "HOR003",
            self.fecha + timedelta(days=1),
            time(9, 0),
            time(9, 30)
        )

        self.cita = self.gestor.reservar_cita(
            self.estudiante,
            self.servicio,
            self.agenda,
            self.horario1
        )

    def reprogramar(self, horario):

        return self.gestor.reprogramar_cita(
            self.cita.id_cita,
            self.estudiante,
            self.agenda,
            horario
        )

    def test_reprogramacion_exitosa(self):

        cita = self.reprogramar(self.horario2)

        self.assertIs(cita.horario, self.horario2)

    def test_conservar_id_cita(self):

        id_original = self.cita.id_cita

        cita = self.reprogramar(self.horario2)

        self.assertEqual(cita.id_cita, id_original)

    def test_liberar_horario_anterior(self):

        self.reprogramar(self.horario2)

        self.assertTrue(self.horario1.disponible)

    def test_ocupar_nuevo_horario(self):

        self.reprogramar(self.horario2)

        self.assertFalse(self.horario2.disponible)

    def test_conservar_estado_confirmado(self):

        self.reprogramar(self.horario2)

        self.assertEqual(
            self.cita.estado,
            "Confirmada"
        )

    def test_reprogramar_otra_fecha(self):

        self.reprogramar(self.horario3)

        self.assertEqual(
            self.cita.horario.fecha,
            self.fecha + timedelta(days=1)
        )

    def test_reprogramar_cita_ajena(self):

        with self.assertRaises(ValueError):

            self.gestor.reprogramar_cita(
                self.cita.id_cita,
                self.otro_estudiante,
                self.agenda,
                self.horario2
            )

    def test_reprogramar_cita_cancelada(self):

        self.gestor.cancelar_cita(
            self.cita.id_cita,
            self.estudiante
        )

        with self.assertRaises(ValueError):

            self.reprogramar(self.horario2)

    def test_reprogramar_mismo_horario(self):

        with self.assertRaises(ValueError):

            self.reprogramar(self.horario1)

    def test_reprogramar_horario_ocupado(self):

        self.gestor.reservar_cita(
            self.otro_estudiante,
            self.servicio,
            self.agenda,
            self.horario2
        )

        with self.assertRaises(ValueError):

            self.reprogramar(self.horario2)

        # La cita original debe permanecer intacta.

        self.assertIs(
            self.cita.horario,
            self.horario1
        )

        self.assertFalse(
            self.horario1.disponible
        )

    def test_reprogramar_horario_pasado(self):

        horario_pasado = self.agenda.agregar_horario(
            "HOR004",
            date.today() - timedelta(days=1),
            time(8, 0),
            time(8, 30)
        )

        with self.assertRaises(ValueError):

            self.reprogramar(horario_pasado)

    def test_reprogramar_cita_inexistente(self):

        with self.assertRaises(ValueError):

            self.gestor.reprogramar_cita(
                "CIT9999",
                self.estudiante,
                self.agenda,
                self.horario2
            )

    def test_reprogramar_otro_profesional(self):

        otro_profesional = Profesional(
            "P002", "Luis", "Mendoza",
            "luis@unsch.edu.pe",
            "Psicología",
            "PRO002"
        )

        otra_agenda = Agenda(otro_profesional)

        otro_horario = otra_agenda.agregar_horario(
            "HOR005",
            self.fecha,
            time(10, 0),
            time(10, 30)
        )

        with self.assertRaises(ValueError):

            self.gestor.reprogramar_cita(
                self.cita.id_cita,
                self.estudiante,
                otra_agenda,
                otro_horario
            )

    def test_conflicto_con_otra_cita(self):

        otro_profesional = Profesional(
            "P002", "Luis", "Mendoza",
            "luis@unsch.edu.pe",
            "Medicina general",
            "PRO002"
        )

        otro_servicio = Servicio(
            "SER002",
            "Medicina general",
            "Consulta médica"
        )

        otro_servicio.agregar_profesional(
            otro_profesional
        )

        otra_agenda = Agenda(otro_profesional)

        otro_horario = otra_agenda.agregar_horario(
            "HOR006",
            self.fecha,
            time(8, 30),
            time(9, 0)
        )

        self.gestor.reservar_cita(
            self.estudiante,
            otro_servicio,
            otra_agenda,
            otro_horario
        )

        with self.assertRaises(ValueError):

            self.reprogramar(self.horario2)

        self.assertIs(
            self.cita.horario,
            self.horario1
        )

        self.assertTrue(
            self.horario2.disponible
        )

    def test_no_duplicar_cita(self):

        self.reprogramar(self.horario2)

        self.assertEqual(
            len(self.gestor.citas),
            1
        )

    def test_cancelar_cita_reprogramada(self):

        self.reprogramar(self.horario2)

        self.gestor.cancelar_cita(
            self.cita.id_cita,
            self.estudiante
        )

        self.assertEqual(
            self.cita.estado,
            "Cancelada"
        )

        self.assertTrue(self.horario2.disponible)

        self.assertTrue(self.horario1.disponible)

    def test_reprogramar_cita_ya_iniciada(self):

        with patch.object(
            type(self.horario1),
            "es_futuro",
            return_value=False
        ):

            with self.assertRaises(ValueError):

                self.reprogramar(self.horario2)

        self.assertIs(
            self.cita.horario,
            self.horario1
        )

        self.assertFalse(self.horario1.disponible)
        self.assertTrue(self.horario2.disponible)

    def test_reprogramacion_multiple(self):

        self.reprogramar(self.horario2)

        self.reprogramar(self.horario3)

        self.assertIs(
            self.cita.horario,
            self.horario3
        )

        self.assertTrue(self.horario1.disponible)
        self.assertTrue(self.horario2.disponible)
        self.assertFalse(self.horario3.disponible)

    def test_conservar_estudiante(self):

        self.reprogramar(self.horario2)

        self.assertIs(
            self.cita.estudiante,
            self.estudiante
        )

    def test_conservar_profesional(self):

        self.reprogramar(self.horario2)

        self.assertIs(
            self.cita.profesional,
            self.profesional
        )

    def test_conservar_servicio(self):

        self.reprogramar(self.horario2)

        self.assertIs(
            self.cita.servicio,
            self.servicio
        )

if __name__ == "__main__":
    unittest.main()
