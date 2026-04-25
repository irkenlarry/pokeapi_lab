from typing import Any

from src.clients.pokeapi_client import get
from src.models.contracts import PokemonDetail
from src.utils.exceptions import (
    PokemonNotFoundError,
    PokemonServiceError,
    PokemonValidationError,
)


def test_connection() -> PokemonDetail:
    # Uso Pikachu como muestra fija para validar que la API responde.
    return get_pokemon_detail("pikachu")


def get_pokemon_detail(name_or_id: str) -> PokemonDetail:
    normalized_value = name_or_id.strip().lower()
    if not normalized_value:
        raise PokemonValidationError("Debes ingresar un nombre o ID de Pokemon.")

    response = get(f"pokemon/{normalized_value}")

    if response.status_code == 404:
        raise PokemonNotFoundError(
            f"No se encontro el Pokemon '{name_or_id.strip() or normalized_value}'."
        )

    if response.status_code != 200:
        raise PokemonServiceError(
            f"PokeAPI devolvio un estado inesperado: {response.status_code}."
        )

    return _build_pokemon_detail(response.json())


def _build_pokemon_detail(data: dict[str, Any]) -> PokemonDetail:
    pokemon_types = [item["type"]["name"] for item in data.get("types", [])]

    return {
        "name": data["name"],
        "height": data["height"],
        "weight": data["weight"],
        "base_experience": data.get("base_experience"),
        "types": pokemon_types,
    }
