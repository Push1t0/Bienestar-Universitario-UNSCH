
import unittest

from modelos.estudiante import Estudiante
from modelos.profesional import Profesional
from modelos.administrador import Administrador
from modelos.usuario import Usuario

from gestores.gestor_usuarios import GestorUsuarios


class TestGeneracionID(unittest.TestCase):

    def setUp(self):

        self.gestor = GestorUsuarios()

    def registrar_estudiante(self, identificador):

        estudiante = Estudiante(
            identificador,
            "Juan",
            "Pérez",
            f"{identificador}@unsch.edu.pe",
            identificador[1:],
            "Ingeniería de Sistemas"
        )

        self.gestor.registrar_usuario(estudiante)

        return estudiante

    def registrar_profesional(self, identificador):

        profesional = Profesional(
            identificador,
            "María",
            "García",
            f"{identificador}@unsch.edu.pe",
            "Psicología",
            f"PRO{identificador[1:]}"
        )

        self.gestor.registrar_usuario(profesional)

        return profesional

    def test_primer_id_estudiante(self):

        self.assertEqual(
            self.gestor.generar_id(Estudiante),
            "E001"
        )

    def test_primer_id_profesional(self):

        self.assertEqual(
            self.gestor.generar_id(Profesional),
            "P001"
        )

    def test_primer_id_administrador(self):

        self.assertEqual(
            self.gestor.generar_id(Administrador),
            "A001"
        )

    def test_id_estudiante_consecutivo(self):

        self.registrar_estudiante("E001")

        self.assertEqual(
            self.gestor.generar_id(Estudiante),
            "E002"
        )

    def test_id_profesional_consecutivo(self):

        self.registrar_profesional("P001")

        self.assertEqual(
            self.gestor.generar_id(Profesional),
            "P002"
        )

    def test_id_administrador_consecutivo(self):

        administrador = Administrador(
            "A001",
            "Carlos",
            "López",
            "carlos@unsch.edu.pe",
            "Administrador"
        )

        self.gestor.registrar_usuario(administrador)

        self.assertEqual(
            self.gestor.generar_id(Administrador),
            "A002"
        )

    def test_numeracion_independiente(self):

        self.registrar_estudiante("E010")
        self.registrar_profesional("P005")

        self.assertEqual(
            self.gestor.generar_id(Estudiante),
            "E011"
        )

        self.assertEqual(
            self.gestor.generar_id(Profesional),
            "P006"
        )

        self.assertEqual(
            self.gestor.generar_id(Administrador),
            "A001"
        )

    def test_identificadores_no_consecutivos(self):

        self.registrar_estudiante("E001")
        self.registrar_estudiante("E005")
        self.registrar_estudiante("E003")

        self.assertEqual(
            self.gestor.generar_id(Estudiante),
            "E006"
        )

    def test_superar_999_usuarios(self):

        self.registrar_estudiante("E999")

        self.assertEqual(
            self.gestor.generar_id(Estudiante),
            "E1000"
        )

    def test_tipo_usuario_invalido(self):

        with self.assertRaises(ValueError):

            self.gestor.generar_id(Usuario)


if __name__ == "__main__":
    unittest.main()
