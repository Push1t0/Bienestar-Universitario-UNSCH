
import unittest
import tempfile
import json

from pathlib import Path

from gestores.gestor_autenticacion import GestorAutenticacion


class TestAutenticacion(unittest.TestCase):

    def setUp(self):

        self.temporal = tempfile.TemporaryDirectory()

        self.addCleanup(self.temporal.cleanup)

        self.archivo = (
            Path(self.temporal.name)
            / "credenciales.json"
        )

        self.autenticacion = GestorAutenticacion(
            self.archivo
        )

        self.autenticacion.registrar_credenciales(
            "U001",
            "Estudiante123"
        )

    def test_contrasena_correcta(self):

        self.assertTrue(
            self.autenticacion.autenticar(
                "U001", "Estudiante123"
            )
        )

    def test_contrasena_incorrecta(self):

        self.assertFalse(
            self.autenticacion.autenticar(
                "U001", "Incorrecta123"
            )
        )

    def test_usuario_inexistente(self):

        self.assertFalse(
            self.autenticacion.autenticar(
                "U999", "Estudiante123"
            )
        )

    def test_credenciales_duplicadas(self):

        with self.assertRaises(ValueError):

            self.autenticacion.registrar_credenciales(
                "U001", "Estudiante123"
            )

    def test_contrasena_corta(self):

        with self.assertRaises(ValueError):

            self.autenticacion.registrar_credenciales(
                "U002", "123"
            )

    def test_cambiar_contrasena(self):

        self.autenticacion.cambiar_contrasena(
            "U001",
            "Estudiante123",
            "Unsch2026"
        )

        self.assertTrue(
            self.autenticacion.autenticar(
                "U001", "Unsch2026"
            )
        )

        self.assertFalse(
            self.autenticacion.autenticar(
                "U001", "Estudiante123"
            )
        )

    def test_cambio_contrasena_incorrecta(self):

        with self.assertRaises(ValueError):

            self.autenticacion.cambiar_contrasena(
                "U001",
                "Incorrecta123",
                "Unsch2026"
            )

    def test_persistencia_credenciales(self):

        nueva_autenticacion = GestorAutenticacion(
            self.archivo
        )

        self.assertTrue(
            nueva_autenticacion.autenticar(
                "U001", "Estudiante123"
            )
        )

    def test_contrasena_no_visible(self):

        with open(
            self.archivo, "r", encoding="utf-8"
        ) as archivo:

            contenido = json.load(archivo)

        self.assertNotIn(
            "Estudiante123",
            json.dumps(contenido)
        )

        self.assertIn("hash", contenido["U001"])
        self.assertIn("salt", contenido["U001"])


if __name__ == "__main__":
    unittest.main()
