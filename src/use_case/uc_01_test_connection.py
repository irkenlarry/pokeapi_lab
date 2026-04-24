from src.services.pokemon_service import test_connection
from src.utils.exceptions import PokeApiError, PokemonServiceError
from src.utils.helpers import print_use_case_result


def main() -> None:
    # Primer caso de uso: solo probar que la API responde bien.
    try:
        pokemon = test_connection()
    except (PokeApiError, PokemonServiceError) as exc:
        print_use_case_result(
            title="UC 01 - Test de conexion",
            status="ERROR",
            message=str(exc),
        )
        return

    print_use_case_result(
        title="UC 01 - Test de conexion",
        status="OK",
        message="La peticion fue exitosa.",
        details={
            "Nombre": pokemon["name"],
            "Altura": pokemon["height"],
            "Peso": pokemon["weight"],
        },
    )


if __name__ == "__main__":
    # Esto permite correr este caso de uso por separado si quiero probarlo directo.
    main()
