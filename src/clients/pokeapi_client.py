import requests

from src.config.settings import POKEAPI_BASE_URL, REQUEST_TIMEOUT
from src.utils.exceptions import PokeApiClientError, PokeApiTimeoutError


def get(endpoint: str) -> requests.Response:
    # Quito el slash inicial por si mando algo como "/pokemon/pikachu".
    endpoint = endpoint.lstrip("/")
    # Aqui se arma la URL completa usando la base configurada en settings.
    url = f"{POKEAPI_BASE_URL}/{endpoint}"
    # De momento solo necesito GET para probar conexion y consultas simples.
    try:
        return requests.get(url, timeout=REQUEST_TIMEOUT)
    except requests.Timeout as exc:
        raise PokeApiTimeoutError("La peticion a PokeAPI tardo demasiado.") from exc
    except requests.RequestException as exc:
        raise PokeApiClientError(f"No se pudo conectar con PokeAPI: {exc}") from exc
