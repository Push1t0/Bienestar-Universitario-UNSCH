
import unittest

from modelos.usuario import Usuario
from modelos.estudiante import Estudiante
from modelos.profesional import Profesional
from modelos.administrador import Administrador

from gestores.gestor_usuarios import GestorUsuarios
from gestores.generador_reportes import GeneradorReportes


class TestUsuarios(unittest.TestCase):

    def setUp(self):

        self.gestor = GestorUsuarios()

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

        self.administrador = Administrador(
            "A001", "Carlos", "López",
            "carlos@unsch.edu.pe",
            "Administrador"
        )

    def test_registrar_usuario(self):

        self.gestor.registrar_usuario(self.estudiante)

        self.assertEqual(
            len(self.gestor.usuarios), 1
        )

    def test_usuario_duplicado(self):

        self.gestor.registrar_usuario(self.estudiante)

        with self.assertRaises(ValueError):

            self.gestor.registrar_usuario(self.estudiante)

    def test_buscar_usuario(self):

        self.gestor.registrar_usuario(self.estudiante)

        resultado = self.gestor.buscar_usuario("E001")

        self.assertIs(resultado, self.estudiante)

    def test_usuario_inexistente(self):

        resultado = self.gestor.buscar_usuario("E999")

        self.assertIsNone(resultado)

    def test_herencia_simple(self):

        self.assertIsInstance(self.estudiante, Usuario)

        self.assertIsInstance(self.profesional, Usuario)

    def test_herencia_multiple(self):

        self.assertIsInstance(self.administrador, Usuario)

        self.assertIsInstance(
            self.administrador,
            GeneradorReportes
        )

    def test_polimorfismo(self):

        usuarios = [
            self.estudiante,
            self.profesional,
            self.administrador
        ]

        roles = [
            usuario.obtener_rol()
            for usuario in usuarios
        ]

        self.assertEqual(
            roles,
            ["Estudiante", "Profesional", "Administrador"]
        )

    def test_clase_abstracta(self):

        with self.assertRaises(TypeError):

            Usuario(
                "E010", "Prueba",
                "Usuario", "prueba@unsch.edu.pe"
            )

    def test_codigo_universitario_duplicado(self):

        self.gestor.registrar_usuario(self.estudiante)

        otro = Estudiante(
            "E009", "Pedro", "Ramos",
            "pedro@unsch.edu.pe",
            "20260001",
            "Ingeniería Civil"
        )

        with self.assertRaises(ValueError):

            self.gestor.registrar_usuario(otro)


if __name__ == "__main__":
    unittest.main()
