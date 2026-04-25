from src.clients.pokeapi_client import get
from src.models.contracts import ApiFieldInspectionReport
from src.utils.exceptions import (
    ApiInspectionNotFoundError,
    ApiInspectionServiceError,
    ApiInspectionValidationError,
)


def inspect_endpoint_fields(endpoint: str) -> ApiFieldInspectionReport:
    normalized_endpoint = endpoint.strip().lstrip("/")
    if not normalized_endpoint:
        raise ApiInspectionValidationError("Debes ingresar un endpoint para inspeccionar.")

    response = get(normalized_endpoint)

    if response.status_code == 404:
        raise ApiInspectionNotFoundError(
            f"No se encontro el endpoint o recurso '{normalized_endpoint}'."
        )

    if response.status_code != 200:
        raise ApiInspectionServiceError(
            f"PokeAPI devolvio un estado inesperado: {response.status_code}."
        )

    try:
        data = response.json()
    except ValueError as exc:
        raise ApiInspectionServiceError(
            "La respuesta del endpoint no se pudo convertir a JSON."
        ) from exc

    if not isinstance(data, dict):
        raise ApiInspectionServiceError(
            "El endpoint no devolvio un objeto JSON en el nivel superior."
        )

    simple_fields: list[str] = []
    list_fields: list[str] = []
    dict_fields: list[str] = []
    other_fields: list[str] = []

    for field_name, field_value in data.items():
        field_description = f"{field_name} ({type(field_value).__name__})"

        if isinstance(field_value, list):
            list_fields.append(field_description)
            continue

        if isinstance(field_value, dict):
            dict_fields.append(field_description)
            continue

        if field_value is None or isinstance(field_value, (str, int, float, bool)):
            simple_fields.append(field_description)
            continue

        other_fields.append(field_description)

    return {
        "endpoint": normalized_endpoint,
        "total_fields": len(data),
        "simple_fields": simple_fields,
        "list_fields": list_fields,
        "dict_fields": dict_fields,
        "other_fields": other_fields,
    }
