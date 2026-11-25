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
            "E001", "Juan", "Pérez",
            "juan@unsch.edu.pe",
            "20260001",
            "Ingeniería de Sistemas"
        )

        self.profesional = Profesional(
            "P001", "María", "García",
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
            "P001",
            "HOR001",
            fecha,
            time(8, 0),
            time(8, 30)
        )

        self.agenda = self.servicios.obtener_agenda(
            "P001"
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

        estudiante = usuarios.buscar_usuario("E001")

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

        agenda = servicios.obtener_agenda("P001")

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

        estudiante = usuarios.buscar_usuario("E001")

        servicio = servicios.buscar_servicio("SER001")

        agenda = servicios.obtener_agenda("P001")

        nueva_cita = citas.reservar_cita(
            estudiante,
            servicio,
            agenda,
            agenda.horarios[0]
        )

        self.assertEqual(
            nueva_cita.id_cita, "CIT0002"
        )

    def test_recuperar_cita_reprogramada(self):

        agenda = self.servicios.obtener_agenda("P001")

        horario_anterior = self.cita.horario

        nuevo_horario = agenda.agregar_horario(
            "HOR999",
            horario_anterior.fecha + timedelta(days=1),
            horario_anterior.hora_inicio,
            horario_anterior.hora_fin
        )

        id_original = self.cita.id_cita

        self.citas.reprogramar_cita(
            id_original,
            self.estudiante,
            agenda,
            nuevo_horario
        )

        usuarios, servicios, citas = (
            self.guardar_y_cargar()
        )

        cita_recuperada = citas.buscar_cita(
            id_original
        )

        self.assertIsNotNone(cita_recuperada)

        self.assertEqual(
            cita_recuperada.id_cita,
            id_original
        )

        self.assertEqual(
            cita_recuperada.horario.id_horario,
            "HOR999"
        )

        self.assertEqual(
            cita_recuperada.estado,
            "Confirmada"
        )

    def test_recuperar_horario_anterior_liberado(self):

        agenda = self.servicios.obtener_agenda("P001")

        horario_anterior = self.cita.horario

        id_anterior = horario_anterior.id_horario

        nuevo_horario = agenda.agregar_horario(
            "HOR999",
            horario_anterior.fecha + timedelta(days=1),
            horario_anterior.hora_inicio,
            horario_anterior.hora_fin
        )

        self.citas.reprogramar_cita(
            self.cita.id_cita,
            self.estudiante,
            agenda,
            nuevo_horario
        )

        usuarios, servicios, citas = (
            self.guardar_y_cargar()
        )

        agenda_recuperada = servicios.obtener_agenda(
            "P001"
        )

        horario_recuperado = next(
            horario
            for horario in agenda_recuperada.horarios
            if horario.id_horario == id_anterior
        )

        self.assertTrue(
            horario_recuperado.disponible
        )

    def test_recuperar_nuevo_horario_ocupado(self):

        agenda = self.servicios.obtener_agenda("P001")

        horario_anterior = self.cita.horario

        nuevo_horario = agenda.agregar_horario(
            "HOR999",
            horario_anterior.fecha + timedelta(days=1),
            horario_anterior.hora_inicio,
            horario_anterior.hora_fin
        )

        self.citas.reprogramar_cita(
            self.cita.id_cita,
            self.estudiante,
            agenda,
            nuevo_horario
        )

        usuarios, servicios, citas = (
            self.guardar_y_cargar()
        )

        agenda_recuperada = servicios.obtener_agenda(
            "P001"
        )

        horario_recuperado = next(
            horario
            for horario in agenda_recuperada.horarios
            if horario.id_horario == "HOR999"
        )

        self.assertFalse(
            horario_recuperado.disponible
        )

if __name__ == "__main__":
    unittest.main()
