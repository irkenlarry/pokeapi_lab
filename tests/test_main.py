from unittest import TestCase
from unittest.mock import Mock, call, patch

from src import main


class MainTests(TestCase):
    @patch("builtins.print")
    def test_show_menu_marks_pending_use_cases(self, mock_print: Mock) -> None:
        main.show_menu()

        mock_print.assert_has_calls(
            [
                call("\n=== PokeAPI Lab ==="),
                call("1. Probar conexion con PokeAPI"),
                call("2. Obtener detalle de un Pokemon"),
                call("3. Listar pagina de Pokemon [pendiente]"),
                call("4. Validar datos faltantes [pendiente]"),
                call("5. Exportar resumen de Pokemon [pendiente]"),
                call("6. Construir plan de cambios [pendiente]"),
                call("7. Inspeccionar campos de un endpoint"),
                call("0. Finalizar"),
            ]
        )

    @patch("src.main.run_use_case")
    @patch("src.main.show_menu")
    @patch("builtins.print")
    @patch("builtins.input", side_effect=["3", "", "0"])
    def test_main_does_not_run_pending_use_case(
        self,
        mock_input: Mock,
        mock_print: Mock,
        mock_show_menu: Mock,
        mock_run_use_case: Mock,
    ) -> None:
        main.main()

        self.assertEqual(mock_show_menu.call_count, 2)
        self.assertEqual(mock_input.call_count, 3)
        mock_run_use_case.assert_not_called()
        mock_print.assert_any_call(
            "\nListar pagina de Pokemon sigue pendiente de implementacion."
        )
