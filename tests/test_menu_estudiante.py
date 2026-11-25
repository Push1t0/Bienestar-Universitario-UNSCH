
import unittest
from unittest.mock import MagicMock, patch

from interfaces.menu_estudiante import MenuEstudiante


class TestMenuEstudiante(unittest.TestCase):

    def setUp(self):

        self.estudiante = MagicMock()
        self.servicios = MagicMock()
        self.citas = MagicMock()
        self.autenticacion = MagicMock()

        self.menu = MenuEstudiante(
            self.estudiante,
            self.servicios,
            self.citas,
            self.autenticacion
        )

    def verificar_opcion(self, opcion, metodo):

        with (
            patch(
                "interfaces.menu_estudiante.Terminal"
            ) as terminal,
            patch.object(
                self.menu, metodo
            ) as accion
        ):

            terminal.solicitar.side_effect = [
                opcion, "0"
            ]

            self.menu.ejecutar()

            accion.assert_called_once()

    def test_consultar_servicios(self):

        with patch(
            "interfaces.menu_estudiante.Terminal"
        ) as terminal:

            terminal.solicitar.side_effect = [
                "1", "0"
            ]

            self.menu.ejecutar()

            self.servicios.mostrar_servicios.assert_called_once()

    def test_consultar_horarios(self):

        self.verificar_opcion(
            "2", "consultar_horarios"
        )

    def test_reservar_cita(self):

        self.verificar_opcion(
            "3", "reservar_cita"
        )

    def test_consultar_citas(self):

        self.verificar_opcion(
            "4", "consultar_citas"
        )

    def test_cancelar_cita(self):

        self.verificar_opcion(
            "5", "cancelar_cita"
        )

    def test_reprogramar_cita(self):

        self.verificar_opcion(
            "7", "reprogramar_cita"
        )

    def test_cerrar_sesion(self):

        with patch(
            "interfaces.menu_estudiante.Terminal"
        ) as terminal:

            terminal.solicitar.return_value = "0"

            self.menu.ejecutar()

            terminal.solicitar.assert_called_once()

    def test_opcion_invalida(self):

        with patch(
            "interfaces.menu_estudiante.Terminal"
        ) as terminal:

            terminal.solicitar.side_effect = [
                "99", "0"
            ]

            self.menu.ejecutar()

            terminal.error.assert_called_once()


if __name__ == "__main__":
    unittest.main()
