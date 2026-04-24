from unittest import TestCase
from unittest.mock import Mock, patch

from src.services.pokemon_service import get_pokemon_detail, test_connection
from src.utils.exceptions import (
    PokemonNotFoundError,
    PokemonServiceError,
    PokemonValidationError,
)


class PokemonServiceTests(TestCase):
    @patch("src.services.pokemon_service.get")
    def test_get_pokemon_detail_returns_normalized_data(self, mock_get: Mock) -> None:
        response = Mock(status_code=200)
        response.json.return_value = {
            "name": "pikachu",
            "height": 4,
            "weight": 60,
            "base_experience": 112,
            "types": [
                {"type": {"name": "electric"}},
            ],
        }
        mock_get.return_value = response

        result = get_pokemon_detail("Pikachu")

        self.assertEqual(
            result,
            {
                "name": "pikachu",
                "height": 4,
                "weight": 60,
                "base_experience": 112,
                "types": ["electric"],
            },
        )
        mock_get.assert_called_once_with("pokemon/pikachu")

    def test_get_pokemon_detail_validates_empty_input(self) -> None:
        with self.assertRaises(PokemonValidationError):
            get_pokemon_detail("   ")

    @patch("src.services.pokemon_service.get")
    def test_get_pokemon_detail_raises_not_found_for_404(self, mock_get: Mock) -> None:
        mock_get.return_value = Mock(status_code=404)

        with self.assertRaises(PokemonNotFoundError):
            get_pokemon_detail("missingno")

    @patch("src.services.pokemon_service.get")
    def test_get_pokemon_detail_raises_service_error_for_unexpected_status(
        self,
        mock_get: Mock,
    ) -> None:
        mock_get.return_value = Mock(status_code=500)

        with self.assertRaises(PokemonServiceError):
            get_pokemon_detail("pikachu")

    @patch("src.services.pokemon_service.get_pokemon_detail")
    def test_test_connection_uses_pikachu(self, mock_get_pokemon_detail: Mock) -> None:
        mock_get_pokemon_detail.return_value = {"name": "pikachu"}

        result = test_connection()

        self.assertEqual(result, {"name": "pikachu"})
        mock_get_pokemon_detail.assert_called_once_with("pikachu")
