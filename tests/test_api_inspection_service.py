from unittest import TestCase
from unittest.mock import Mock, patch

from src.services.api_inspection_service import inspect_endpoint_fields
from src.utils.exceptions import (
    ApiInspectionNotFoundError,
    ApiInspectionServiceError,
    ApiInspectionValidationError,
)


class ApiInspectionServiceTests(TestCase):
    @patch("src.services.api_inspection_service.get")
    def test_inspect_endpoint_fields_classifies_top_level_fields(
        self,
        mock_get: Mock,
    ) -> None:
        response = Mock(status_code=200)
        response.json.return_value = {
            "name": "pikachu",
            "height": 4,
            "abilities": [],
            "sprites": {},
            "is_default": True,
        }
        mock_get.return_value = response

        result = inspect_endpoint_fields("pokemon/pikachu")

        self.assertEqual(result["endpoint"], "pokemon/pikachu")
        self.assertEqual(result["total_fields"], 5)
        self.assertEqual(
            result["simple_fields"],
            ["name (str)", "height (int)", "is_default (bool)"],
        )
        self.assertEqual(result["list_fields"], ["abilities (list)"])
        self.assertEqual(result["dict_fields"], ["sprites (dict)"])
        self.assertEqual(result["other_fields"], [])

    def test_inspect_endpoint_fields_validates_empty_endpoint(self) -> None:
        with self.assertRaises(ApiInspectionValidationError):
            inspect_endpoint_fields("   ")

    @patch("src.services.api_inspection_service.get")
    def test_inspect_endpoint_fields_raises_not_found(self, mock_get: Mock) -> None:
        mock_get.return_value = Mock(status_code=404)

        with self.assertRaises(ApiInspectionNotFoundError):
            inspect_endpoint_fields("pokemon/missingno")

    @patch("src.services.api_inspection_service.get")
    def test_inspect_endpoint_fields_raises_error_for_non_dict_json(
        self,
        mock_get: Mock,
    ) -> None:
        response = Mock(status_code=200)
        response.json.return_value = []
        mock_get.return_value = response

        with self.assertRaises(ApiInspectionServiceError):
            inspect_endpoint_fields("pokemon")
