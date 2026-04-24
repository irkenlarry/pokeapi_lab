from unittest import TestCase
from unittest.mock import Mock, patch

from src.use_case import (
    uc_01_test_connection,
    uc_02_get_pokemon_detail,
    uc_07_inspect_endpoint_fields,
)
from src.utils.exceptions import (
    ApiInspectionValidationError,
    PokeApiClientError,
    PokemonValidationError,
)


class UseCaseTests(TestCase):
    @patch("src.use_case.uc_01_test_connection.print_use_case_result")
    @patch("src.use_case.uc_01_test_connection.test_connection")
    def test_uc_01_prints_success_result(
        self,
        mock_test_connection: Mock,
        mock_print_use_case_result: Mock,
    ) -> None:
        mock_test_connection.return_value = {
            "name": "pikachu",
            "height": 4,
            "weight": 60,
        }

        uc_01_test_connection.main()

        mock_print_use_case_result.assert_called_once_with(
            title="UC 01 - Test de conexion",
            status="OK",
            message="La peticion fue exitosa.",
            details={
                "Nombre": "pikachu",
                "Altura": 4,
                "Peso": 60,
            },
        )

    @patch("src.use_case.uc_01_test_connection.print_use_case_result")
    @patch(
        "src.use_case.uc_01_test_connection.test_connection",
        side_effect=PokeApiClientError("boom"),
    )
    def test_uc_01_prints_error_result(
        self,
        mock_test_connection: Mock,
        mock_print_use_case_result: Mock,
    ) -> None:
        uc_01_test_connection.main()

        mock_test_connection.assert_called_once()
        mock_print_use_case_result.assert_called_once_with(
            title="UC 01 - Test de conexion",
            status="ERROR",
            message="boom",
        )

    @patch("src.use_case.uc_02_get_pokemon_detail.print_use_case_result")
    @patch("src.use_case.uc_02_get_pokemon_detail.get_pokemon_detail")
    @patch("builtins.input", return_value="pikachu")
    def test_uc_02_prints_success_result(
        self,
        mock_input: Mock,
        mock_get_pokemon_detail: Mock,
        mock_print_use_case_result: Mock,
    ) -> None:
        mock_get_pokemon_detail.return_value = {
            "name": "pikachu",
            "height": 4,
            "weight": 60,
            "base_experience": 112,
            "types": ["electric"],
        }

        uc_02_get_pokemon_detail.main()

        mock_input.assert_called_once()
        mock_print_use_case_result.assert_called_once_with(
            title="UC 02 - Detalle de Pokemon",
            status="OK",
            message="Pokemon encontrado correctamente.",
            details={
                "Nombre": "pikachu",
                "Altura": 4,
                "Peso": 60,
                "Experiencia base": 112,
                "Tipos": "electric",
            },
        )

    @patch("src.use_case.uc_02_get_pokemon_detail.print_use_case_result")
    @patch(
        "src.use_case.uc_02_get_pokemon_detail.get_pokemon_detail",
        side_effect=PokemonValidationError("entrada invalida"),
    )
    @patch("builtins.input", return_value="")
    def test_uc_02_prints_error_result(
        self,
        mock_input: Mock,
        mock_get_pokemon_detail: Mock,
        mock_print_use_case_result: Mock,
    ) -> None:
        uc_02_get_pokemon_detail.main()

        mock_input.assert_called_once()
        mock_get_pokemon_detail.assert_called_once_with("")
        mock_print_use_case_result.assert_called_once_with(
            title="UC 02 - Detalle de Pokemon",
            status="ERROR",
            message="entrada invalida",
        )

    @patch("src.use_case.uc_07_inspect_endpoint_fields.print_use_case_result")
    @patch("src.use_case.uc_07_inspect_endpoint_fields.export_api_field_report")
    @patch("src.use_case.uc_07_inspect_endpoint_fields.inspect_endpoint_fields")
    @patch("builtins.input", return_value="pokemon/pikachu")
    def test_uc_07_generates_report_and_prints_success_result(
        self,
        mock_input: Mock,
        mock_inspect_endpoint_fields: Mock,
        mock_export_api_field_report: Mock,
        mock_print_use_case_result: Mock,
    ) -> None:
        mock_inspect_endpoint_fields.return_value = {
            "endpoint": "pokemon/pikachu",
            "total_fields": 4,
            "simple_fields": ["name (str)", "height (int)"],
            "list_fields": ["abilities (list)"],
            "dict_fields": ["sprites (dict)"],
            "other_fields": [],
        }
        mock_export_api_field_report.return_value = "data/output/report.log"

        uc_07_inspect_endpoint_fields.main()

        mock_input.assert_called_once()
        mock_inspect_endpoint_fields.assert_called_once_with("pokemon/pikachu")
        mock_export_api_field_report.assert_called_once()
        mock_print_use_case_result.assert_called_once_with(
            title="UC 07 - Inspeccionar campos del endpoint",
            status="OK",
            message="Reporte generado correctamente.",
            details={
                "Endpoint": "pokemon/pikachu",
                "Campos simples": 2,
                "Campos lista": 1,
                "Campos diccionario": 1,
                "Archivo generado": "data/output/report.log",
            },
        )

    @patch("src.use_case.uc_07_inspect_endpoint_fields.print_use_case_result")
    @patch(
        "src.use_case.uc_07_inspect_endpoint_fields.inspect_endpoint_fields",
        side_effect=ApiInspectionValidationError("endpoint invalido"),
    )
    @patch("builtins.input", return_value="")
    def test_uc_07_prints_error_result(
        self,
        mock_input: Mock,
        mock_inspect_endpoint_fields: Mock,
        mock_print_use_case_result: Mock,
    ) -> None:
        uc_07_inspect_endpoint_fields.main()

        mock_input.assert_called_once()
        mock_inspect_endpoint_fields.assert_called_once_with("")
        mock_print_use_case_result.assert_called_once_with(
            title="UC 07 - Inspeccionar campos del endpoint",
            status="ERROR",
            message="endpoint invalido",
        )
