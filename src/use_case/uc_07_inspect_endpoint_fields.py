from src.services.api_inspection_service import inspect_endpoint_fields
from src.utils.exceptions import ApiInspectionError, PokeApiError
from src.utils.file_export import export_api_field_report
from src.utils.helpers import print_use_case_result


def main() -> None:
    endpoint = input(
        "Ingresa el endpoint de PokeAPI a inspeccionar (ejemplo: pokemon/pikachu): "
    ).strip()

    try:
        report = inspect_endpoint_fields(endpoint)
        exported_file_path = export_api_field_report(report)
    except (PokeApiError, ApiInspectionError) as exc:
        print_use_case_result(
            title="UC 07 - Inspeccionar campos del endpoint",
            status="ERROR",
            message=str(exc),
        )
        return

    print_use_case_result(
        title="UC 07 - Inspeccionar campos del endpoint",
        status="OK",
        message="Reporte generado correctamente.",
        details={
            "Endpoint": report["endpoint"],
            "Campos simples": len(report["simple_fields"]),
            "Campos lista": len(report["list_fields"]),
            "Campos diccionario": len(report["dict_fields"]),
            "Archivo generado": str(exported_file_path),
        },
    )
