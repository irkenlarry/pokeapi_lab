from typing import Any


def print_use_case_result(
    title: str,
    status: str,
    message: str,
    details: dict[str, Any] | None = None,
) -> None:
    # Formato comun para que todos los casos de uso salgan parecido en consola.
    print(f"\n=== {title} ===")
    print(f"Estado: {status}")
    print(f"Mensaje: {message}")

    if not details:
        return

    for key, value in details.items():
        print(f"{key}: {value}")
