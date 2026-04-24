from unittest import TestCase
from unittest.mock import Mock, patch

import requests

from src.clients.pokeapi_client import get
from src.config.settings import POKEAPI_BASE_URL, REQUEST_TIMEOUT
from src.utils.exceptions import PokeApiClientError, PokeApiTimeoutError


class PokeApiClientTests(TestCase):
    @patch("src.clients.pokeapi_client.requests.get")
    def test_get_builds_url_and_uses_timeout(self, mock_get: Mock) -> None:
        response = Mock()
        mock_get.return_value = response

        result = get("/pokemon/pikachu")

        self.assertIs(result, response)
        mock_get.assert_called_once_with(
            f"{POKEAPI_BASE_URL}/pokemon/pikachu",
            timeout=REQUEST_TIMEOUT,
        )

    @patch("src.clients.pokeapi_client.requests.get", side_effect=requests.Timeout)
    def test_get_raises_timeout_error(self, mock_get: Mock) -> None:
        with self.assertRaises(PokeApiTimeoutError):
            get("pokemon/pikachu")

        mock_get.assert_called_once()

    @patch(
        "src.clients.pokeapi_client.requests.get",
        side_effect=requests.RequestException("network down"),
    )
    def test_get_raises_client_error(self, mock_get: Mock) -> None:
        with self.assertRaises(PokeApiClientError):
            get("pokemon/pikachu")

        mock_get.assert_called_once()
