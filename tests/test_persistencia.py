
import unittest
import tempfile

from pathlib import Path
from datetime import date, time, timedelta

from modelos.estudiante import Estudiante
from modelos.profesional import Profesional
from modelos.servicio import Servicio

from gestores.gestor_usuarios import GestorUsuarios
from gestores.gestor_servicios import GestorServicios
from gestores.gestor_citas import GestorCitas
from gestores.gestor_persistencia import GestorPersistencia


class TestPersistencia(unittest.TestCase):

    def setUp(self):

        self.temporal = tempfile.TemporaryDirectory()

        self.addCleanup(self.temporal.cleanup)

        self.archivo = (
            Path(self.temporal.name)
            / "sistema.json"
        )

        self.persistencia = GestorPersistencia(
            self.archivo
        )

        self.usuarios = GestorUsuarios()
        self.servicios = GestorServicios()
        self.citas = GestorCitas()

        self.estudiante = Estudiante(
            "U001", "Juan", "Pérez",
            "juan@unsch.edu.pe",
            "20260001",
            "Ingeniería de Sistemas"
        )

        self.profesional = Profesional(
            "U002", "María", "García",
            "maria@unsch.edu.pe",
            "Psicología",
            "PRO001"
        )

        self.usuarios.registrar_usuario(
            self.estudiante
        )

        self.usuarios.registrar_usuario(
            self.profesional
        )

        self.servicio = Servicio(
            "SER001",
            "Psicología",
            "Orientación psicológica"
        )

        self.servicios.registrar_servicio(
            self.servicio
        )

        self.servicios.asignar_profesional(
            "SER001",
            self.profesional
        )

        fecha = date.today() + timedelta(days=1)

        self.horario = self.servicios.registrar_horario(
            "U002",
            "HOR001",
            fecha,
            time(8, 0),
            time(8, 30)
        )

        self.agenda = self.servicios.obtener_agenda(
            "U002"
        )

        self.cita = self.citas.reservar_cita(
            self.estudiante,
            self.servicio,
            self.agenda,
            self.horario
        )

    def guardar_y_cargar(self):

        self.persistencia.guardar(
            self.usuarios,
            self.servicios,
            self.citas
        )

        usuarios = GestorUsuarios()
        servicios = GestorServicios()
        citas = GestorCitas()

        self.persistencia.cargar(
            usuarios,
            servicios,
            citas
        )

        return usuarios, servicios, citas

    def test_crear_archivo_json(self):

        self.persistencia.guardar(
            self.usuarios,
            self.servicios,
            self.citas
        )

        self.assertTrue(self.archivo.exists())

    def test_recuperar_usuarios(self):

        usuarios, servicios, citas = (
            self.guardar_y_cargar()
        )

        estudiante = usuarios.buscar_usuario("U001")

        self.assertIsInstance(
            estudiante, Estudiante
        )

        self.assertEqual(estudiante.nombre, "Juan")

    def test_recuperar_servicios(self):

        usuarios, servicios, citas = (
            self.guardar_y_cargar()
        )

        servicio = servicios.buscar_servicio(
            "SER001"
        )

        self.assertEqual(servicio.nombre, "Psicología")

        self.assertEqual(
            len(servicio.profesionales), 1
        )

    def test_recuperar_citas(self):

        usuarios, servicios, citas = (
            self.guardar_y_cargar()
        )

        cita = citas.buscar_cita("CIT0001")

        self.assertIsNotNone(cita)

        self.assertEqual(
            cita.estado, "Confirmada"
        )

    def test_recuperar_horario_ocupado(self):

        usuarios, servicios, citas = (
            self.guardar_y_cargar()
        )

        agenda = servicios.obtener_agenda("U002")

        self.assertFalse(
            agenda.horarios[0].disponible
        )

    def test_recuperar_cita_cancelada(self):

        self.citas.cancelar_cita(
            self.cita.id_cita,
            self.estudiante
        )

        usuarios, servicios, citas = (
            self.guardar_y_cargar()
        )

        cita = citas.buscar_cita("CIT0001")

        self.assertEqual(
            cita.estado, "Cancelada"
        )

        self.assertTrue(
            cita.horario.disponible
        )

    def test_contador_de_citas(self):

        self.citas.cancelar_cita(
            self.cita.id_cita,
            self.estudiante
        )

        usuarios, servicios, citas = (
            self.guardar_y_cargar()
        )

        estudiante = usuarios.buscar_usuario("U001")

        servicio = servicios.buscar_servicio("SER001")

        agenda = servicios.obtener_agenda("U002")

        nueva_cita = citas.reservar_cita(
            estudiante,
            servicio,
            agenda,
            agenda.horarios[0]
        )

        self.assertEqual(
            nueva_cita.id_cita, "CIT0002"
        )


if __name__ == "__main__":
    unittest.main()
