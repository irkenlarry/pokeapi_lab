from src.services.pokemon_service import get_pokemon_detail
from src.utils.exceptions import PokeApiError, PokemonServiceError
from src.utils.helpers import print_use_case_result


def main() -> None:
    pokemon_name_or_id = input("Ingresa el nombre o ID del Pokemon: ").strip()

    try:
        pokemon = get_pokemon_detail(pokemon_name_or_id)
    except (PokeApiError, PokemonServiceError) as exc:
        print_use_case_result(
            title="UC 02 - Detalle de Pokemon",
            status="ERROR",
            message=str(exc),
        )
        return

    print_use_case_result(
        title="UC 02 - Detalle de Pokemon",
        status="OK",
        message="Pokemon encontrado correctamente.",
        details={
            "Nombre": pokemon["name"],
            "Altura": pokemon["height"],
            "Peso": pokemon["weight"],
            "Experiencia base": pokemon["base_experience"],
            "Tipos": ", ".join(pokemon["types"]) if pokemon["types"] else "Sin tipos",
        },
    )
